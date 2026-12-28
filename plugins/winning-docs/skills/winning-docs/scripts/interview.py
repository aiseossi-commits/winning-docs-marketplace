#!/usr/bin/env python3
"""문서·수신처별 진행 검사. 인수 문서ID 수신처ID 동작.
표준입력 시간순 JSON 배열. 한 발화는 [사용자|도우미, 원문, 판단목록].
판단은 [문서ID, 수신처ID, 단계, 종류, 발췌]. 발화·범위·단계별 최종 판단 하나.
복수 요청은 모든 범위를 한 기록에 포함. 위임은 대상이 드러나는 문장 전체로 발췌.
공통위임은 명시된 각 범위에 동일 문장으로 기록. 발화의 의미와 실제 대상은 별도 확인.
"""

import argparse
import json
import sys
import unicodedata


STAGES = ("목표", "설득", "해법", "구성", "지면", "마감")
REQUIRED = {"구성": 3, "집필": 4, "제작": 5, "마감": 6}
KINDS = {"도우미": ("질문",), "사용자": ("지정", "답변", "위임", "공통위임", "재개")}


def canonical(text):
    return unicodedata.normalize("NFC", text)


def nonblank(value):
    return isinstance(value, str) and any(ch.isprintable() and not ch.isspace() for ch in value)


def valid_id(value):
    return nonblank(value) and value == value.strip() and value.isprintable() and not any(c in value for c in "*?")


def check_grants(updates):
    """한 위임 구절을 잘라 다른 범위까지 승인하는 실수를 차단한다."""
    grants = {}
    for key, entries in updates.items():
        for kind, quote in entries.values():
            if kind in ("위임", "공통위임"):
                grants.setdefault((kind, quote.strip()), set()).add(key)
    for (kind, quote), targets in grants.items():
        if kind == "공통위임":
            if len(targets) < 2:
                raise ValueError("공통위임은 실제로 함께 위임된 범위를 같은 발화에 모두 기록하세요.")
        elif len(targets) != 1:
            raise ValueError("개별 위임을 다른 범위에 적용할 수 없습니다.")
        for (other, text), others in grants.items():
            if targets != others and (quote in text or text in quote):
                raise ValueError("위임 발췌가 다른 대상과 겹칩니다. 대상·결정이 명시된 문장 전체를 대조하세요.")


def first_missing(turns, document, recipient, action):
    """직접 발췌의 의미는 호출자가 분류하며, 출처·순서·범위는 여기서 검증한다."""
    if not valid_id(document) or not valid_id(recipient) or action not in REQUIRED:
        raise ValueError("문서ID, 수신처ID 또는 동작이 올바르지 않습니다.")
    if not isinstance(turns, list):
        raise ValueError("입력은 시간순 발화의 JSON 배열이어야 합니다.")
    scope = (canonical(document), canonical(recipient))
    scopes = {}
    for turn in turns:
        if not isinstance(turn, list) or len(turn) != 3:
            raise ValueError("각 발화는 발화자, 발화원문, 판단목록의 배열이어야 합니다.")
        speaker, original, events = turn
        if not nonblank(speaker) or speaker not in KINDS or not nonblank(original) or not isinstance(events, list):
            raise ValueError("발화자, 발화원문 또는 판단목록이 올바르지 않습니다.")
        # 한 발화의 새 결정은 이전 발화의 변경을 먼저 반영한 뒤 단계 순으로 적용한다.
        updates = {}
        for event in events:
            if not isinstance(event, list) or len(event) != 5 or not all(nonblank(value) for value in event):
                raise ValueError("각 판단은 비어 있지 않은 문자열 다섯 개의 배열이어야 합니다.")
            doc, receiver, stage, kind, quote = event
            if not valid_id(doc) or not valid_id(receiver) or stage not in STAGES or kind not in KINDS[speaker]:
                raise ValueError("판단의 ID, 단계 또는 발화자별 종류가 올바르지 않습니다.")
            if canonical(quote) not in canonical(original):
                raise ValueError("발췌는 해당 발화원문의 정확한 일부여야 합니다.")
            key = (canonical(doc), canonical(receiver))
            index = STAGES.index(stage)
            next_value = (kind, canonical(quote))
            earlier = updates.setdefault(key, {}).get(index)
            if earlier and earlier != next_value:
                raise ValueError("같은 발화·문서·수신처·단계에는 최종 결정 하나만 기록하세요.")
            updates[key][index] = next_value
        check_grants(updates)
        for key, entries in updates.items():
            decisions, questions = scopes.setdefault(key, ([None] * len(STAGES), set()))
            for index, decision in sorted(entries.items()):
                kind, _ = decision
                if kind == "질문":
                    # 도우미의 중복 질문은 사용자의 결정·위임을 취소할 수 없다.
                    if decisions[index] is None and all(decisions[:index]):
                        questions.add(index)
                    continue
                if kind == "답변" and index not in questions:
                    raise ValueError("답변에는 같은 범위·단계에서 열린 질문이 필요합니다.")
                if kind == "재개" or (decisions[index] is not None and decisions[index] != decision):
                    decisions[index:] = [None] * (len(STAGES) - index)
                    questions.difference_update(range(index, len(STAGES)))
                if kind != "재개":
                    decisions[index] = decision
                    questions.discard(index)
    decisions = scopes.get(scope, ([None] * len(STAGES), set()))[0]
    return next((stage for stage, decision in zip(STAGES[:REQUIRED[action]], decisions) if decision is None), None)


class KoreanFormatter(argparse.HelpFormatter):
    def _format_usage(self, usage, actions, groups, prefix=None):
        return super()._format_usage(usage, actions, groups, prefix or "사용법: ")


class KoreanParser(argparse.ArgumentParser):
    def error(self, message):
        self.print_usage(sys.stderr)
        self.exit(2, "오류: 인자와 입력 형식을 확인하세요.\n")


def main(argv=None):
    parser = KoreanParser(
        description="표준입력의 시간순 JSON 발화 배열에서 해당 문서와 수신처의 진행 조건을 확인합니다.",
        formatter_class=KoreanFormatter,
        add_help=False,
    )
    parser._positionals.title = "위치 인자"
    parser._optionals.title = "선택 인자"
    parser.add_argument("document", metavar="문서ID", help="정확히 일치하는 문서 식별자")
    parser.add_argument("recipient", metavar="수신처ID", help="정확히 일치하는 수신처 식별자")
    parser.add_argument("action", metavar="동작", help="구성, 집필, 제작, 마감 중 하나")
    parser.add_argument("-h", "--help", action="help", help="도움말을 표시하고 종료합니다.")
    args = parser.parse_args(argv)
    try:
        missing = first_missing(json.load(sys.stdin), args.document, args.recipient, args.action)
    except (ValueError, UnicodeError, OSError, RecursionError) as error:
        print("오류: 입력을 확인하세요. " + (str(error) if type(error) is ValueError else "JSON 배열을 읽을 수 없습니다."), file=sys.stderr)
        return 2
    if missing is not None:
        print("대기 " + missing)
        return 1
    print("진행 " + args.action)
    return 0


if __name__ == "__main__":
    sys.exit(main())

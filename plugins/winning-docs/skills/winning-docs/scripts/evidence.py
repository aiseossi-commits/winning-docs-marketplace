#!/usr/bin/env python3
"""도우미가 답변 전 실행. 인수는 적용할 유형들. 표준입력 JSON은 [답변, {유형: [항목순 발췌]}].
인수 없이 실행하면 유형별 항목 순서 출력. 적용 범위와 발췌의 의미·진위는 별도 심사. 같은 문장도 항목별 구절 분리.
"""
import json
import re
import sys
import unicodedata

FIELDS = {
    "개조식": ("첫 항목", "별도 줄의 다음 항목"),
    "출처": ("확인 기관·기록명", "원문 대조 범위"),
    "검산": ("원장 대조 항목", "같은 기준의 계산법"),
    "주체": ("우리 역할·한계", "다른 주체의 행동"),
    "반론": ("기각 사유", "해소 여부 판정"),
    "추천": ("기존 방식", "달라질 행동", "근거"),
    "효과": ("개입 전·미개입 상태", "조치 성공·실제 지속", "대상별 수량·측정법"),
    "전망": ("단가 유지 가정", "전환율 유지 가정"),
}
BLANK = re.compile(r"^(?:(?:확인)?(?:기관명?|기록명?|출처|자료)(?:은|는|가|이)?)?(?:미확인|미정|없음|확인\s*필요|확인\s*예정|추후\s*확인|미상|공란|보류|미기재|TBD|N/?A|TODO|미입력)(?:입니다|임)?$", re.I)


def missing(types, data):
    if not types or len(set(types)) != len(types) or not set(types) <= FIELDS.keys():
        raise ValueError
    if not isinstance(data, list) or len(data) != 2:
        raise ValueError
    answer, evidence = data
    if not isinstance(answer, str) or not answer.strip() or not isinstance(evidence, dict) or set(evidence) - set(types):
        raise ValueError
    answer = unicodedata.normalize("NFC", answer)
    result = []
    for kind in types:
        fields = FIELDS[kind]
        quotes = evidence.get(kind, [])
        if not isinstance(quotes, list) or len(quotes) > len(fields):
            raise ValueError
        seen = set()
        for i, label in enumerate(fields):
            q = quotes[i] if i < len(quotes) else ""
            if not isinstance(q, str):
                raise ValueError
            q = unicodedata.normalize("NFC", q.strip())
            content = re.sub(r"^[^:：\n]{1,12}[:：]\s*", "", q)
            core = "".join(ch for ch in content if ch.isalnum())
            if not core or BLANK.fullmatch(core) or q not in answer or q in seen:
                result.append(f"{kind} · {label}")
            elif kind == "개조식":
                lines = [line for line in answer.splitlines() if line.strip()]
                if not any(q in line and (i == 0 or any(quotes[0].strip() in prev for prev in lines[:n]))
                           for n, line in enumerate(lines)):
                    result.append(f"{kind} · {label}")
            seen.add(q)
    return result


def main(types):
    if not types:
        for key, fields in FIELDS.items():
            print(key, " / ".join(fields))
        return 0
    try:
        gaps = missing(types, json.load(sys.stdin))
    except (ValueError, UnicodeError, OSError, RecursionError):
        print("입력 오류 · 유형과 발췌 형식 재검", file=sys.stderr)
        return 2
    if gaps:
        print("보완", ", ".join(gaps))
        return 1
    print("발췌 대조 완료")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

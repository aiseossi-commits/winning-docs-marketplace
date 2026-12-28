# 위닝독스 · Winning Docs

[Claude에 설치하기](#설치) · [English](#english) · [MIT](LICENSE)

**제안서에 다른 팀 이름을 넣어도 말이 되나요?**

그렇다면 읽는 사람에게 가장 중요한 답이 빠졌을 수 있습니다. **왜 이 제안인가? 왜 우리인가?**

위닝독스는 사업계획서·제안서·지원서를 쓸 때 이 두 답을 함께 찾는 Claude 스킬입니다. 상대가 중요하게 여기는 것부터 살피고, 내 경험과 실적 중 무엇을 앞에 놓을지 근거와 함께 제안합니다.

## 운전은 내가, 길 안내는 위닝독스가

**한 번에 한 가지씩, 아직 정하지 않은 것만 묻습니다.** 추천과 근거를 먼저 보고 직접 고르거나, 원하는 단계만 맡길 수 있습니다. 여러 곳에 보낼 때도 수신처별로 따로 결정합니다.

이미 정한 내용은 그대로 이어갑니다. 초안까지 한 번에 받으려면 방향과 구성까지 맡겨 주세요. 어느 단계까지 맡겨도 대안 비교와 근거 검토는 계속합니다.

| 단계 | 위닝독스가 하는 일 | 내가 정할 일 |
| --- | --- | --- |
| 목적 | 자료에서 상대가 내릴 결정과 얻을 이익을 찾습니다. | 이 문서를 읽은 상대가 무엇을 해주면 좋을까? |
| 설득 | 추천하는 방향과 이유를 먼저 보여주고 대안을 비교합니다. | 상대가 실제로 중요하게 여기는 건 뭘까? |
| 근거 | 주장에 맞는 실적을 찾고 확인이 필요한 부분을 표시합니다. | 내가 직접 해낸 일과 입증할 수 있는 범위는 어디까지일까? |
| 수정 | 합의한 목표를 유지하며 막힌 대목의 해결책을 다시 제안합니다. | 무엇을 살리고 어디서부터 다시 쓸까? |

**추천이 맞으면 그대로, 빗나가면 그 자리에서 방향을 바꾸세요.** 선택지에 없는 생각도 직접 입력할 수 있습니다. 목표는 맞고 해법만 어색하다면 그 부분만 짚어 주세요. 같은 자료로도 다른 접근을 비교할 수 있습니다.

## 설치

**Claude 일반 채팅**

1. [Claude 플러그인](https://claude.ai/plugins)에서 **추가 → 마켓플레이스 추가 → 저장소에서 추가** 선택
2. 아래 주소를 붙여 넣고 **자동으로 동기화**를 켠 뒤 **동기화** 선택

   ```text
   https://github.com/aiseossi-commits/winning-docs-marketplace
   ```

3. **Winning docs → 추가** 선택
4. 새 채팅에서 `/` 입력 후 `winning-docs` 검색·선택

**첫 대화**에는 공고나 초안, 메모 중 있는 것부터 첨부하세요. 이어서 고칠 때는 같은 대화에서 피드백을 남기세요. 새 대화에서 다시 시작한다면 직전본과 이미 결정한 사항을 함께 보내세요.

<details>
<summary>Claude Code에서만 설치하려면 · Claude Code CLI</summary>

터미널에서 아래 명령을 실행하세요. 이 명령은 Claude Code용입니다. 일반 채팅에서 쓰려면 위 절차를 따라 주세요.

```sh
claude plugin install winning-docs --marketplace https://github.com/aiseossi-commits/winning-docs-marketplace.git
```

</details>

[철학과 여섯 원칙](plugins/winning-docs/skills/winning-docs/SKILL.md) · [한국어 윤문](plugins/winning-docs/skills/winning-docs/references/polish-ko.md) · [문서 디자인](plugins/winning-docs/skills/winning-docs/references/design.md) · [Claude 공식 안내](https://claude.com/docs/plugins/overview)

## English

**Could another team put its name on your proposal and leave the rest unchanged?**

Winning Docs is a Korean-first Claude skill for proposals, business plans and grant applications. It helps you answer two questions from the reader’s perspective. **Why this proposal? Why your team?**

Winning Docs asks about one open decision at a time, with a recommendation and alternatives. Delegate as much as you like for each recipient. To get a draft in one pass, explicitly delegate the direction and outline too. Bring a brief or a rough draft. Tell Claude what the reader cares about, what you can prove and where the draft misses the point. If the goal still holds, keep it and ask for a different approach to just that section. The skill includes editing and layout guidance tailored to Korean documents.

**Install in Claude Chat**

1. Open [Plugins](https://claude.ai/plugins) → **Add → Add marketplace** and choose the repository option.
2. Paste `https://github.com/aiseossi-commits/winning-docs-marketplace`, enable **Sync automatically** and select **Sync**.
3. Add **Winning docs**. In a new chat, type `/` and select `winning-docs`.

## 라이선스 · License

[MIT](LICENSE) · 무료 사용, 수정, 상업적 이용, 재배포 가능. 사본이나 상당 부분을 배포할 때는 저작권 표시와 라이선스 문구를 함께 포함하세요. Claude 서비스의 요금과 사용 한도는 별도입니다.

Free to use, modify and redistribute under the [MIT License](LICENSE). Claude service fees and usage limits apply separately.

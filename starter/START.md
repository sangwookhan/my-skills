# 시작하기

새 컴퓨터나 새 프로젝트에서 이 작업 방식을 시작하는 방법이다. AI를 따로 학습시키지 않는다. AI는 새 챗마다 파일을 읽으므로 **파일이 정확하면 된다.**

## 한눈에 보기

```mermaid
flowchart TD
    I["아이디어만 있을 때: 가정 검증, 시제품"] -.-> R["요구사항 문서"]
    R --> P["Story로 나누기"]
    P --> U1{{"사용자: 결정, 목록 승인"}}
    U1 --> T["티켓"]
    T --> N["next: 다음 Story 추천"]
    N --> U2{{"사용자: Story 고르기"}}
    U2 --> S["start: 조사, 질문, 명세"]
    S --> U3{{"사용자: 결정, 구현 승인"}}
    U3 --> B["build: Slice마다 구현, 검사, 별도 검토"]
    B --> F["finish: 시연"]
    F --> U4{{"사용자: 수락, 병합 승인"}}
    U4 --> M["병합, 정리, 배운 점"]
    M -->|새 챗| N
```

육각형이 사용자가 답할 때다. 나머지는 AI가 이어서 한다. `next`부터 병합까지는 `sw-storyline`이 진행하고, 요구사항을 나누는 단계는 아래 3번의 프롬프트로 한다.

## 1. 설치한다

프로젝트는 Git 저장소여야 한다.

```sh
git clone https://github.com/sangwookhan/my-skills.git
cd my-skills
./install.sh <프로젝트 폴더>
```

이미 있는 파일은 덮어쓰지 않고 "건너뜀"이라고 알려준다. 그 파일은 직접 합친다. 기존 `AGENTS.md`가 있으면 `starter/AGENTS.md`의 내용을 옮겨 적는다.

| 파일 | 역할 |
|---|---|
| `AGENTS.md`, `CLAUDE.md` | AI가 자동으로 읽는 안내 |
| `WORKFLOW.md` | 전체 구조와 원칙 |
| `PROJECT.md` | 이 프로젝트의 명령, 작업 목록, 보호 영역, 권한. **시작 전에 채운다** |
| `.agents/skills/` | skill 원본. `.claude/skills/`는 그곳을 가리키는 링크다 |
| `templates/` | 작업 명세와 검토 양식 |
| `TOOLS.md` | 외부 도구를 쓸 때만 읽는다 |

## 2. AI가 이해했는지 확인한다

프로젝트 폴더에서 새 챗을 열고 붙여넣는다.

```text
AGENTS.md, WORKFLOW.md, PROJECT.md와 sw-storyline, sw-plan-decisions skill을 읽어라.
저장소를 조사해 PROJECT.md에서 확인할 수 있는 칸을 채우고, 모르는 것만 한 번에 물어라.
그다음 이 워크플로우를 네 말로 열 줄 안에 설명하라: 단계, 내가 답할 때, 네가 정할 것, 금지된 것.
PROJECT.md 말고는 고치지 마라. 티켓 생성, 커밋, push도 하지 마라.
```

설명에 아래가 모두 있으면 다음으로 간다. 빠졌으면 해당 파일을 다시 읽게 한다.

- 되돌리기 어려운 결정은 먼저 묻고, 쉽게 고칠 수 있는 것은 AI가 정해 끝에 보여준다.
- 사용자는 시작할 때 결정과 승인을, 끝에 수락과 병합 승인을 한다.
- 승인 없이 구현, push, 병합을 하지 않는다.

`PROJECT.md`에서 보호 영역과 권한은 직접 읽고 확인한다. 맞으면 설치한 파일을 커밋한다.

## 아이디어만 있을 때

요구사항이 있으면 3번으로 간다. 새 사업이나 서비스처럼 만들 가치가 있는지부터 봐야 할 때만 쓴다. [pm-skills](https://github.com/phuryn/pm-skills)를 설치한다. 문서만 읽고 골랐으며 **실행해 보지 않았다.**

```sh
# Claude Code
claude plugin marketplace add phuryn/pm-skills
claude plugin install pm-product-discovery@pm-skills

# Codex
codex plugin marketplace add phuryn/pm-skills
codex plugin add pm-product-discovery@pm-skills
```

새 챗을 열고 붙여넣는다. 두 도구에서 똑같이 쓴다.

```text
pm-product-discovery skill로 다음 아이디어를 검토하라: <아이디어>

1. 아이디어 후보를 넓혀라.
2. 후보마다 맞아야만 성립하는 가정을 찾아라.
3. 틀리면 치명적이고 아직 모르는 가정부터 순서를 매겨라.
4. 위험한 가정마다 가장 싸고 빠른 확인 방법과 성공 기준을 정하라.

단계마다 멈추고, 질문은 권장안과 함께 한 번에 모아서 물어라.
사실, 추측, 모르는 것을 구분하라. 듣기 좋은 말은 하지 마라.
결과는 plans/discovery.md에 적어라. 코드는 만들지 마라.
```

확인할 가정이 정해지면 시제품을 만든다.

```text
plans/discovery.md의 1순위 가정만 확인할 시제품을 prototype/에 HTML로 만들어라.
가짜 데이터를 쓰고, 로그인과 서버는 만들지 마라.
사용자에게 보여줄 때 관찰할 것과 물어볼 것 5개도 plans/discovery.md에 적어라.
```

**시제품은 실제 사용자에게 보여준다.** AI와 논의한 것만으로는 수요가 있다는 증거가 되지 않는다. 결과를 보고 계속할지, 바꿀지, 그만둘지 정한다. 계속하면 `plans/discovery.md`를 요구사항 문서로 삼아 3번으로 간다. 시제품 코드는 제품에 옮기지 않는다.

| 더 필요할 때 | 도구 | Codex |
|---|---|---|
| 시장 조사, 사업 모델과 가격 | pm-skills의 `pm-market-research`, `pm-product-strategy` | 됨 |
| 방향을 냉정하게 반박받기 | gstack의 `office-hours`. 설치 전에 `TOOLS.md`를 읽는다 | 됨 |
| 재무 모델, 투자 유치 | [BMAD](https://github.com/bmad-code-org/BMAD-METHOD)의 Founder | 됨 |
| 다듬은 화면 시제품 | [Claude Design](https://claude.com/design) | 별도 서비스 |
| 로그인과 데이터가 있는 시제품 | [Lovable](https://lovable.dev) | 별도 서비스 |

## 3. 요구사항을 티켓으로 나눈다

이미 티켓이 있으면 건너뛴다. 새 챗을 열고 붙여넣는다.

```text
AGENTS.md, WORKFLOW.md, PROJECT.md와 sw-plan-decisions skill을 읽어라.
요구사항: <문서 경로나 링크>

1. 요구사항과 지금 코드를 읽고 plans/requirements.md에 정리하라: 사용자 문제, 요구 목록과 원문 위치, 이미 있는 것, 제외할 것.
2. 빠진 내용, 서로 부딪히는 내용, 네가 추측한 내용을 따로 적어라. 추측을 요구사항으로 쓰지 마라.
3. sw-plan-decisions로 결정을 나누고, 내가 먼저 정할 것만 권장안과 함께 한 번에 물어라.
4. 내 답을 반영해 Story 목록을 표로 보여라: 사용자가 얻는 결과, 합격 기준, 해당하는 요구, 먼저 끝나야 할 Story, 권장 순서.
   Story는 사용자가 직접 시험할 수 있는 크기로 나눈다. 화면, 서버, 저장을 따로 나누지 마라.
   어느 Story에도 들어가지 않은 요구가 있으면 알려라.
5. 내가 승인한 Story만 PROJECT.md의 작업 목록에 티켓으로 만들어라. 같은 티켓이 있는지 먼저 확인하라.
6. 순서와 이유를 plans/next.md에 적고 멈춰라. 제품 코드는 고치지 마라.
```

사용자는 두 번 답한다: 3번의 결정과 5번의 목록 승인. 목록에서는 **빠진 요구가 없는지**와 **첫 Story가 작은지**를 먼저 본다. 전체를 자세히 정하지 않아도 된다. 자세한 명세는 Story마다 `start`에서 쓴다.

## 4. 작은 Story 하나로 시험한다

새 챗에서 부른다. Codex에서는 `/` 대신 `$`를 붙인다.

```text
/sw-storyline start <티켓>
```

티켓이 없으면 만들고 싶은 것을 한두 문장으로 적는다.

```text
/sw-storyline <누가 언제 불편한지, 무엇을 원하는지>
```

그다음에는 그 챗에서 묻는 것에만 답한다. 끝나면 `plans/<작업>/00-story.md`의 "관찰"과 "배운 점"을 보고 `PROJECT.md`를 고친다.

## 자주 쓰는 명령

| 명령 | 하는 일 |
|---|---|
| `/sw-storyline` | 아무도 하지 않는 다음 순서의 Story를 시작한다. 정해 둔 것이 없으면 추천한다 |
| `/sw-storyline <티켓>` | 그 Story를 시작하거나, 멈춘 챗의 Story를 이어받는다 |
| `/sw-storyline status` | 지금 상황만 보여준다 |
| `/sw-storyline clean` | 남은 작업 폴더와 브랜치를 정리한다. 지우기 전에 묻는다 |
| `/sw-storyline triage` | 접수된 문제를 모아 등록할지 정한다. 새 챗에서 부른다 |

- 모바일 앱을 스토어에 올릴 때는 새 챗에서 `/sw-release`를 부른다. 처음에는 `/sw-release setup`으로 스토어를 연결한다.
- Story 하나에 챗 하나를 쓴다. 챗이 끊기면 새 챗에서 `/sw-storyline <티켓>`을 부른다.
- 지금 상황은 `plans/status.md`, 다음 할 일은 `plans/next.md`에서 본다.

## 외부 도구

gstack, pstack, Ralph는 **없어도 된다.** 위의 시험이 끝난 뒤 필요할 때만 `TOOLS.md`를 읽고 하나씩 설치한다. 세 도구를 함께 실행해 본 적은 없다.

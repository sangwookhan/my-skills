# 시작하기

새 컴퓨터나 새 프로젝트에서 이 작업 방식을 시작하는 방법이다. AI를 따로 학습시키지 않는다. AI는 새 챗마다 파일을 읽으므로 **파일이 정확하면 된다.**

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

## 3. 작은 Story 하나로 시험한다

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
| `/sw-storyline` | 멈춘 곳부터 잇거나 다음 Story를 추천한다 |
| `/sw-storyline status` | 지금 상황만 보여준다 |
| `/sw-storyline clean` | 남은 작업 폴더와 브랜치를 정리한다. 지우기 전에 묻는다 |

- Story 하나에 챗 하나를 쓴다. 챗이 끊기면 새 챗에서 `/sw-storyline`을 다시 부른다.
- 지금 상황은 `plans/status.md`, 다음 할 일은 `plans/next.md`에서 본다.

## 아직 없는 것

요구사항 문서를 여러 Story로 나누고 티켓을 만드는 단계는 없다. 먼저 티켓을 만들어 두거나 만들 것을 한 가지씩 시작한다.

## 외부 도구

gstack, pstack, Ralph는 **없어도 된다.** 위의 시험이 끝난 뒤 필요할 때만 `TOOLS.md`를 읽고 하나씩 설치한다. 세 도구를 함께 실행해 본 적은 없다.

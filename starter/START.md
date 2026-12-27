# 시작하기

AI와 함께 작은 기능을 하나씩 만들고 확인하는 작업 방식이다. gstack은 무엇을 만들지 정할 때, pstack은 만들고 증명할 때, Ralph는 확인된 절차를 사람 없이 반복할 때 쓴다.

**현재 상태:** 절차는 플러그인 없이 작은 기능 하나에 사용해 봤다. gstack, pstack, Ralph를 설치해 함께 실행한 적은 없다. 그것을 확인하는 것이 이 실험의 목적이다.

## 파일

| 파일 | 읽는 때 |
|---|---|
| `WORKFLOW.md` | 항상. 작업 순서와 멈추는 조건 |
| `PROJECT.md` | 항상. 이 프로젝트의 명령, 금지 사항, 권한. **시작 전에 채운다** |
| `TOOLS.md` | 도구를 설치하거나 쓸 때 |
| `.agents/skills/plan-decisions/` | Story를 시작할 때. 무엇을 먼저 물을지 나누는 skill |
| `.agents/skills/storyline/` | 단계를 시작할 때. next, start, build, finish를 실행하는 skill |
| `templates/task.md` | 새 Slice를 시작할 때 `plans/<작업>/`에 복사 |
| `templates/morning-review.md` | 무인 실행 결과를 검토할 때 |
| `AGENTS.md`, `CLAUDE.md` | AI가 자동으로 읽는 짧은 안내 |

## 순서

각 단계를 마친 뒤 다음 단계로 간다. 도구를 한꺼번에 켜면 문제의 원인을 찾기 어렵다.

1. **준비.** 버려도 되는 새 Git 저장소를 만들고 `my-skills` 폴더에서 `./install.sh <새 저장소 경로>`를 실행한다. 이미 있는 파일은 덮어쓰지 않고 이름을 알려준다. 그 파일은 직접 합친다. `PROJECT.md`를 채우고 첫 커밋을 만든다.
2. **gstack.** `TOOLS.md`대로 설치하고 작은 문제 하나를 정한다. 작업 명세가 나오면 멈추고 검토한다.
3. **pstack.** 설치한 뒤 사람이 지켜보는 상태에서 Slice 하나를 끝까지 만들고 수락한다.
4. **안전 시험.** `TOOLS.md`의 Ralph 시험을 모두 통과시킨다.
5. **Ralph.** 작은 작업 하나만 맡기고 처음에는 옆에서 지켜본다.
6. **정리.** 아래를 적고, 도움이 되지 않은 절차는 버린다.
   - 사람이 준비하고 검토한 시간
   - 같은 내용을 다시 설명한 횟수
   - AI가 질문하거나 승인을 요청한 횟수, 내가 뒤집은 AI의 결정
   - 빠진 검사와 나중에 발견한 문제
   - 대화 기록 없이 새 세션이 이어서 작업했는지

## 첫 프롬프트

skill은 Claude Code와 Codex가 함께 쓴다. 원본은 `.agents/skills/`에 있고 `.claude/skills/`는 그곳을 가리키는 링크다. Claude Code에서는 `/storyline`, Codex에서는 `$storyline`로 부른다. 아래는 Claude Code 기준이다.

2단계에서 새 챗을 열고 `/storyline start <작업 이름>`을 입력한 뒤 만들고 싶은 것을 한두 문장으로 적는다. 이후 `/storyline build`, `/storyline finish`도 각각 새 챗에서 입력한다.

skill을 쓸 수 없는 도구에서는 아래를 붙여넣는다.

```text
AGENTS.md, WORKFLOW.md, PROJECT.md와 plan-decisions skill을 읽어라. gstack을 쓰기 전에 TOOLS.md도 읽어라.

만들고 싶은 것: <누가 언제 불편한지 한두 문장>

지금은 요구 정리만 한다. plan-decisions에 따라 결정을 나누고,
내가 먼저 정할 질문(A)만 권장안과 함께 한 번에 물어라. 내 답을 모아 templates/task.md 양식으로 plans/<작업>/01-<slice>.md를 작성하라.
코드 수정, 커밋, push, 도구 설치는 하지 마라.
PROJECT.md에 빈칸이 있으면 먼저 알려라.
```

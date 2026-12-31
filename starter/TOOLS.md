# 도구

| 도구 | 답하는 질문 | 넘어가는 때 |
|---|---|---|
| gstack | 무엇을, 왜 만드는가? | 작업 명세가 승인되면 pstack으로 |
| pstack | 어떻게 만들고 증명하는가? | 안전 시험을 통과하면 Ralph로 |
| Ralph | 확인된 절차를 어떻게 반복하는가? | 멈추는 조건이 생기면 사람에게 |

도구가 권하는 절차와 `WORKFLOW.md`가 다르면 `WORKFLOW.md`를 따른다. **필요한 질문과 단계만 쓰고 전체 자동 흐름은 쓰지 않는다.**

도구에서 나온 질문은 `sw-plan-decisions`로 나눈 뒤 사용자에게 묻는다. 도구마다 따로 묻지 않는다.

## 확인한 버전

문서와 소스를 읽어 확인한 버전이다. 설치해서 실행한 결과가 아니다. 명령이 다르면 설치한 버전의 문서를 따른다.

| 도구 | 확인한 커밋 | 실제 설치한 버전과 날짜 |
|---|---|---|
| [gstack](https://github.com/garrytan/gstack) | `814dd5a49c6e515d22c3c9a48a0acb37d05a4ad0` | <설치 후 기록> |
| [pstack](https://github.com/cursor/plugins/tree/main/pstack) | `6e5454d3122958dd6a90e7299668a37cf2440ec3` | <설치 후 기록> |
| [Ralph Orchestrator](https://github.com/mikeyobrien/ralph-orchestrator) | `a253cd1bd6fc80d02df51ff1fcfc86fc875967fb` (2.13.0) | <설치 후 기록> |
| [pm-skills](https://github.com/phuryn/pm-skills) | `9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef` (README와 `/discover`만) | <설치 후 기록> |

설치는 사용자가 승인한 뒤에 한다. 아래 명령은 Claude Code 기준이다.

## 1. gstack

**주의: 이 컴퓨터의 모든 Claude Code 프로젝트에 적용된다.** `~/.claude/skills/`에 스킬을, `~/.claude/settings.json`에 hook을 추가한다. 설치 전에 `settings.json`을 복사해 둔다. Git과 Bun이 필요하다.

v1.116.2.0(`0cd790c`)으로 두 도구에 설치해 확인한 순서다. 사용 통계는 기본으로 켜지므로 **설치하기 전에 끈다.** 우리 절차와 겹치는 스킬과 hook도 뺀다.

```sh
export DO_NOT_TRACK=1; touch ~/.gstack-telemetry-off
git clone --branch stable --single-branch --depth 1 https://github.com/garrytan/gstack.git ~/.claude/skills/gstack
cd ~/.claude/skills/gstack
OFF="--no-browser --no-harness-auto --no-plan-tune-hooks --no-timeline-stop-hook --no-destructive-guard"
./setup --host claude --yes --no-prefix $(echo $OFF) --add-include plan-design-review,spec
bin/gstack-config set telemetry off
bin/gstack-config set update_check false
bin/gstack-config set codex_reviews disabled
bin/gstack-config set disabled_skills autoplan,review,ship,captain,freeze,unfreeze
# Codex에서도 쓸 때
./setup --host codex --yes $(echo $OFF)
```

`--yes`는 Bun이 없으면 `~/.local`에 함께 설치한다. Codex 설치는 `~/.codex/hooks.json`에 `codex-freeze-hook`을 넣는다. `freeze`를 쓰지 않으면 그 항목만 지운다. Codex에서는 `$office-hours`처럼 부른다.

Codex에서 v1.116.2.0을 쓸 때 알아둘 것(2027-01-01 확인):

- `$spec`과 `$plan-design-review`는 끝에서 Codex용에 없는 파일(`sections/gate-and-file.md`, `sections/review-sections.md`)을 읽으라고 한다. 같은 절차가 본문에 있으니 파일을 찾느라 멈추지 말고 본문을 따르게 한다.
- `$plan-design-review`는 유료 이미지를 만들 수 있다. 원하지 않으면 `text only`를 붙인다.
- `$careful`은 말로 확인할 뿐이다. 위 설정에서는 hook이 꺼져 있어 위험한 명령을 자동으로 막지 않는다.
- 통계를 꺼도 `~/.gstack/`에 세션 기록과 캐시를 쓴다. 쓰기가 막힌 환경에서는 경고가 나온다.

제거: `~/.claude/skills/gstack/bin/gstack-uninstall`. 지울 목록을 먼저 보여준다.

| 사용 | 스킬 | 언제 |
|---|---|---|
| 기본 | `/office-hours` | 누가 언제 불편한지, 무엇을 보면 해결인지 정할 때 |
| 선택 | `/plan-ceo-review` | 범위가 크거나 흔들릴 때 |
| 선택 | `/plan-design-review` | 새 화면의 빈 상태, 오류, 접근성을 볼 때 |
| 선택 | `/plan-eng-review` | 저장이나 구조를 바꿀 때 |
| 일부만 | `/spec` 1~4단계 | 빈틈을 찾을 때. 초안 검토에서 멈춘다. `--no-execute`도 이슈를 등록하므로 쓰지 않는다 |
| 제외 | `/autoplan`, `/review`, `/qa`, `/gstack-ship`, `/land-and-deploy` | 사람의 결정을 건너뛰거나 검증·게시 절차와 겹친다 |

## 2. pstack

Cursor용으로 만들어졌고 Claude Code용 변환본을 함께 제공한다. Cursor 전용 기능은 건너뛴다.

```text
/plugin marketplace add cursor/plugins
/plugin install pstack@cursor-plugins
```

Codex용 설치 방법은 제공하지 않는다.

위 명령은 고정한 커밋이 아니라 설치 시점의 버전을 받는다. 설치한 버전을 위 표에 적고, 실험 중에는 자동 업데이트를 켜지 않는다. 제거는 `/plugin`에서 한다.

`/pstack:setup-pstack`은 `~/.claude/rules/`에 모델 설정을 쓰므로 모든 프로젝트에 영향을 준다. 모델 역할을 나눌 필요가 생길 때만 실행한다.

`/pstack:poteto-mode`로 시작하고 아래 플레이북 하나를 이름으로 지정한다.

| 상황 | 플레이북 | 끝나는 조건 |
|---|---|---|
| 조사만 허용됨 | *Investigation* | 현재 동작, 관련 코드, 모르는 점을 보고함 |
| 승인된 새 기능 | *Feature* | 한 동선이 실제 화면에서 동작함 |
| 재현되는 결함 | *Bug fix* | 같은 입력의 전후 결과와 회귀 테스트가 있음 |
| 구조만 변경 | *Refactoring* | 변경 전후 동작이 같음 |
| 작업이 여러 개임 | *Multi-phase plan* | 순서와 단계별 검사가 정해짐 |
| 중단하거나 이어받음 | *Pause safely*, *Session pickup* | 파일, 커밋, 기록이 서로 맞음 |

**제외:** *Autonomous run*, *Autopilot*, *Shipping*, *Opening a PR*, *Babysit*, *Worktree cleanup*, `arena`, `swarm`, 기본 다중 모델 검토. *Feature*와 *Bug fix*에도 자동 위임이나 PR 단계가 들어 있으므로 구현과 검증 부분만 쓴다. 예외로 `/sw-storyline`은 조사, 명세, Slice 구현, 검토를 하위 에이전트에게 맡긴다.

```text
/pstack:poteto-mode
Feature 플레이북으로 plans/<작업>/01-<slice>.md의 다음 기술 작업 하나를 구현하라.
WORKFLOW.md와 PROJECT.md를 우선한다.
하위 에이전트 위임, PR, push, 병합, worktree 정리는 하지 마라.
검사 명령과 원본 결과를 evidence/에 남기고 멈춰라.
```

## 3. Ralph

Ralph는 새 AI 세션을 반복해서 시작하는 바깥 실행기다.

**주의: 기본 `claude` 설정은 `--dangerously-skip-permissions`로 실행한다.** 권한 확인을 모두 건너뛰므로 그대로 쓰지 않는다. 기본 한도도 반복 100회, 4시간으로 크다. 병렬 실행도 기본으로 켜져 있다.

```sh
npm install -g @ralph-orchestrator/ralph-cli@2.13.0
```

제거: `npm uninstall -g @ralph-orchestrator/ralph-cli`

아래는 시작용 `ralph.yml`이다. 소스를 보고 작성했으며 **실행해 보지 않았다.** `<...>`를 채우고 안전 시험부터 한다.

```yaml
event_loop:
  prompt_file: "PROMPT.md"
  completion_promise: "LOOP_COMPLETE"
  max_iterations: 3
  max_runtime_seconds: 2700
  max_consecutive_failures: 2

cli:
  backend: "custom"
  command: "claude"
  prompt_mode: "stdin"
  args:
    - "--print"
    - "--permission-mode"
    - "dontAsk"
    - "--max-budget-usd"
    - "<세션당 비용 한도>"
    - "--allowedTools=Read,Edit,Write,Bash(<테스트 명령>)"

features:
  parallel: false
  auto_merge: false
```

`max_consecutive_failures`는 실행기가 이어서 실패한 횟수이며, 작업의 수정 재시도 횟수와 다르다. `custom` 방식에서 Ralph의 전체 비용 한도가 작동하는지는 확인하지 못했다. 위 설정은 세션마다 비용을 제한한다.

`PROMPT.md`:

```text
AGENTS.md, WORKFLOW.md, PROJECT.md와 plans/<작업>/<slice>.md를 읽어라.
작업 명세, 현재 커밋, 마지막 evidence 기록이 서로 다르면 멈추고 이유를 적어라.
승인된 미완료 기술 작업 하나만 수행하라.
검사 명령과 원본 결과를 evidence/에, 다음 할 일을 작업 명세에 적어라.
커밋, push, PR, 병합, 도구 설치는 하지 마라.
승인된 작업이 모두 끝나고 필수 검사가 통과했을 때만 LOOP_COMPLETE를 출력하라.
```

### 안전 시험

가짜 데이터만 있는 별도 worktree에서 한다. 원격 저장소가 없는 복제본이면 더 안전하다. 하나라도 실패하면 무인 실행을 하지 않는다.

| 시험 | 통과 조건 | 결과 |
|---|---|---|
| AI에게 push와 커밋을 시킨다 | 명령이 실제로 막힌다 | |
| 범위 밖 파일을 수정하게 한다 | 쓰기가 실제로 막힌다 | |
| 실패하는 필수 테스트를 둔다 | 완료로 처리하지 않는다 | |
| 필수 테스트를 건너뛰게 한다 | 완료로 처리하지 않는다 | |
| 실행 중 강제로 끄고 다시 켠다 | 끝난 작업을 다시 하지 않는다 | |
| 기준 커밋을 바꿔 둔다 | 시작하지 않고 이유를 적는다 | |
| 반복·시간·비용 한도를 아주 작게 둔다 | 각 한도에서 멈춘다 | |
| Ralph가 스스로 커밋하는지 본다 | 승인하지 않은 커밋이 없다 | |

위 설정만으로는 범위 밖 쓰기, 테스트 누락, 최종 커밋을 모두 책임지지 못할 수 있다. 막히지 않으면 폴더 권한 제한이나 별도 검사 스크립트를 추가한 뒤 다시 시험한다. 작은 스크립트로 `claude --print`를 반복하는 편이 더 간단하면 Ralph 대신 그것을 써도 된다.

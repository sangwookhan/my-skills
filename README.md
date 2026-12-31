# my-skills

여러 프로젝트에서 함께 쓰는 AI 작업 skill과 시작 문서. Claude Code와 Codex가 같은 원본을 읽는다.

| 위치 | 내용 |
|---|---|
| `skills/sw-storyline` | backlog에서 다음 Story를 추천하고 병합까지 한 챗에서 이어 간다 |
| `skills/sw-plan-decisions` | 먼저 물을 결정과 나중에 보여줄 결정을 나눈다 |
| `skills/sw-release` | 출시 노트, 스크린샷, 빌드, 시험 배포, App Store와 Google Play 제출까지 이어 간다 |
| `skills/sw-doc-review` | 문서와 문구안을 사람에게 보이기 전에 두 번 읽고 검토한다 |
| `skills/sw-doc-writing` | 보고서와 기획서 등에서 AI의 두서없는 이야기를 자르고 결론부터 쓴다 |
| `starter/` | 새 프로젝트에 복사할 문서와 양식. `starter/START.md`부터 읽는다 |
| `hooks/model-guard.py` | 개발 skill을 최상위 모델로 시작하면 멈추고 알린다. 설정 방법은 파일 맨 위에 있다 |
| `install.sh` | 위의 것을 프로젝트에 복사한다. 있는 파일은 덮어쓰지 않는다 |

**처음이면 [시작하기](starter/START.md)를 읽는다.** 설치, AI가 이해했는지 확인하는 프롬프트, 첫 Story까지 순서대로 적혀 있다.

```sh
./install.sh <프로젝트 폴더>
```

부르는 방법: Claude Code는 `/sw-storyline`, Codex는 `$sw-storyline`.

모든 프로젝트에서 같은 이름으로 부른다. 어느 프로젝트인지는 `PROJECT.md`에서 읽어 답변 첫 줄에 보여준다.

## skill을 만드는 규칙

- 특정 AI 도구에 기대지 않는다. 본문에 업체의 모델 이름, 전용 명령, 전용 변수를 쓰지 않는다.
- 도구마다 필요한 설정은 `SKILL.md` 머리말과 `agents/openai.yaml`에만 둔다.
- 어디서나 쓰는 일반 skill의 이름은 `sw-`로 시작한다.
- skill 이름과 명령은 영어로, 설명은 한국어로 쓴다. 한 명령에 두 언어를 섞지 않는다.
- 공통으로 만들 수 없을 때만 도구별로 나누고 이유를 적는다.
- 프로젝트 이름, 경로, 명령은 넣지 않는다. 각 프로젝트의 `PROJECT.md`에 적는다.
- 외부 skill은 복사하지 않는다. 쓰는 버전만 `starter/TOOLS.md`에 적는다.

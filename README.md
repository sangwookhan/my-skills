# my-skills

여러 프로젝트에서 함께 쓰는 AI 작업 skill과 시작 문서. Claude Code와 Codex가 같은 원본을 읽는다.

| 위치 | 내용 |
|---|---|
| `skills/story` | Story를 기획, 시작, 중간, 끝으로 진행한다 |
| `skills/plan-decisions` | 먼저 물을 결정과 나중에 보여줄 결정을 나눈다 |
| `starter/` | 새 프로젝트에 복사할 문서와 양식. `starter/START.md`부터 읽는다 |
| `install.sh` | 위의 것을 프로젝트에 복사한다. 있는 파일은 덮어쓰지 않는다 |

```sh
./install.sh <프로젝트 폴더>
```

부르는 방법: Claude Code는 `/story`, Codex는 `$story`.

## skill을 만드는 규칙

- 특정 AI 도구에 기대지 않는다. 본문에 업체의 모델 이름, 전용 명령, 전용 변수를 쓰지 않는다.
- 도구마다 필요한 설정은 `SKILL.md` 머리말과 `agents/openai.yaml`에만 둔다.
- 공통으로 만들 수 없을 때만 도구별로 나누고 이유를 적는다.
- 프로젝트 이름, 경로, 명령은 넣지 않는다. 각 프로젝트의 `PROJECT.md`에 적는다.
- 외부 skill은 복사하지 않는다. 쓰는 버전만 `starter/TOOLS.md`에 적는다.

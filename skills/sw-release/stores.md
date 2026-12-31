# 스토어 연결과 업로드

올리는 방법은 둘이다. **기본은 직접 올리기**이고 키가 필요 없다. `PROJECT.md`의 "출시"에 플랫폼마다 어느 쪽인지 적는다. 이미 쓰던 절차 문서가 있으면 그 절차를 따른다.

| 방법 | AI | 사용자 |
|---|---|---|
| **직접 올리기** (기본) | 노트, 스크린샷, 서명한 빌드를 준비하고 올릴 곳을 열어 준다 | Xcode Organizer나 Play Console에서 올리고 제출한다 |
| **자동 올리기** (선택) | `fastlane`으로 올리기와 제출까지 한다 | 처음 한 번 스토어 키를 만든다 |

자동 올리기는 **사용자가 원할 때만** 쓴다. 키를 만들라고 먼저 요구하지 않는다. `fastlane` 설치도 승인받는다.

## 비밀 값

- 키와 비밀번호를 채팅에 적게 하거나 화면에 출력하지 않는다. 사용자가 파일로 저장하고 AI는 경로만 받는다. 있는지와 권한(본인만 읽기, `600`)만 확인한다.
- 키 파일은 저장소 밖에 둔다. `.env`는 Git에서 제외한다. 커밋하기 전에 키가 섞이지 않았는지 확인한다.
- 스토어 비밀번호와 2단계 인증 번호는 받지 않는다.

## setup

1. 출시 폴더를 만들고 `templates/ExportOptions.plist`를 복사한다.
2. iPhone은 이 컴퓨터의 Xcode → Settings → Accounts에 사용자가 로그인했는지 본다. 로그인이 없으면 archive는 되지만 스토어용 export가 `No Accounts`로 실패한다. 업로드 없이 export까지 해 보고 확인한다.
3. 사용자에게 스토어 웹에서 볼 것을 한 번에 묻는다: 공개된 마지막 버전, 가장 큰 빌드 번호, 등록 언어, 내부 테스터가 있는지.
4. `PROJECT.md`에 "출시"를 적는다: 앱 ID, 올리는 방법, 빌드 명령, 버전 규칙, 등록 언어, 장면 목록과 기기, 문구와 스크린샷 폴더, 출시 폴더, 공개 출시 노트의 위치, 공개 방식.

## 직접 올리기

**iPhone**

Organizer의 버튼은 사용자가 누른다. AI는 화면을 조작하지 않고, 그러기 위한 권한도 요구하지 않는다.

1. AI: 아래 "iPhone 빌드"로 archive를 만들고 버전, 앱 ID, 기준 커밋을 확인한다. 이름에 버전을 넣는다. 예: `<앱> <버전>.xcarchive`
2. AI: 첫 승인을 받은 뒤 `open <archive 경로>`로 Organizer를 열고, **고를 archive의 이름**을 알려준다. 비슷한 이름의 옛 버전이 있으면 고르지 말라고 함께 알린다.
3. 사용자: **Validate App** → 통과하면 **Distribute App → App Store Connect → Upload**.
   - "TestFlight Internal Only"는 고르지 않는다. 그 빌드는 정식 출시에 쓸 수 없다.
   - "Manage Version and Build Number"가 나오면 켜 둔다. archive의 빌드 번호와 올라간 번호가 달라도 정상이다.
   - 오류가 나오면 문구를 그대로 챗에 붙여 넣는다.
4. 사용자: 업로드가 끝났다고 알린다. AI는 App Store Connect의 TestFlight에서 볼 것과 테스트할 내용의 글을 준다. 사용자가 알려준 빌드 번호를 기록한다.
5. 제출 승인 뒤 사용자: 버전에 시험한 빌드를 연결하고, 노트를 붙여 넣고, 공개 방식을 고르고 심사에 제출한다.

**Android**
1. `.aab`를 만들고 파일이 있는 폴더를 알려준다.
2. 사용자: Play Console의 내부 테스트에 올리고 노트를 붙여 넣는다.
3. 제출 승인 뒤 사용자: 같은 빌드를 프로덕션으로 승격하고 공개 비율을 정한다.

사용자가 할 일은 단계마다 짧은 목록 하나로 주고, 붙여 넣을 글은 언어별로 그대로 복사할 수 있게 준다. 스토어 상태는 사용자가 알려준 것을 적고, AI가 확인한 것처럼 쓰지 않는다.

## 자동 올리기 (선택)

`templates/Fastfile`과 `templates/env.example`(→ `.env`)을 출시 폴더의 `fastlane/`에 복사해 채우고, 쓰기로 한 플랫폼만 아래처럼 연결한다. 화면은 바뀔 수 있으므로 공식 문서를 확인하고 한 단계씩 안내한다. 연결한 뒤 `status` lane으로 확인한다. 명령이 다르면 `fastlane action <이름>`을 따른다.

지금 스토어의 문구와 이미지를 내려받아 문구 폴더의 시작점으로 삼는다. 이미 있는 파일은 덮어쓰지 않는다. **내려받기 전의 빈 폴더로 올리지 않는다.**

**App Store (키 하나)**
1. App Store Connect → 사용자 및 액세스 → 통합 → App Store Connect API → 팀 키
2. 역할은 **앱 관리(App Manager)**. 더 큰 권한은 필요할 때만 쓴다.
3. `.p8` 파일을 받는다. **한 번만 받을 수 있다.** 키 ID와 Issuer ID를 `.env`에 적는다.
4. 서명은 Xcode 로그인을 그대로 쓴다. 키로 서명까지 하려면 더 큰 권한이 필요하므로 권하지 않는다.
5. TestFlight에 내부 테스터 그룹이 있고 자동 배포가 켜져 있는지 본다.

**Google Play (서비스 계정)**
1. Google Cloud에서 프로젝트를 고르고 Google Play Android Developer API를 켠다.
2. 서비스 계정을 만들고 JSON 키를 받는다. Cloud 역할은 주지 않는다.
3. Play Console → 사용자 및 권한에서 그 이메일을 초대하고 **이 앱에만** 권한을 준다: 앱 정보 보기, 테스트 트랙 출시, 프로덕션 출시, 스토어 등록정보 관리.
4. 권한이 적용되는 데 시간이 걸릴 수 있다. 바로 실패하면 나중에 다시 해 본다.
5. 내부 테스트 트랙에 테스터 목록이 있는지 본다.

키를 만들 수 없거나 만들고 싶지 않으면 직접 올리기로 한다.

## 폴더

| 내용 | App Store | Google Play |
|---|---|---|
| 출시 노트 | `<문구>/<언어>/release_notes.txt` | `<문구>/<언어>/changelogs/<versionCode>.txt` |
| 설명 | `<문구>/<언어>/description.txt` 등 | `<문구>/<언어>/full_description.txt` 등 |
| 스크린샷 | `<스크린샷>/<언어>/*.png`. 크기로 기기를 알아본다 | `<문구>/<언어>/images/phoneScreenshots/*.png` |

스크린샷은 이름 순서로 올라간다. 언어 코드는 스토어에 등록된 것을 쓴다. 예: 한국어는 App Store가 `ko`, Google Play가 `ko-KR`.

## iPhone 빌드

직접 올리기에서는 빌드 번호를 Xcode가 올릴 때 정하므로 아래 명령에서 `CURRENT_PROJECT_VERSION`을 뺀다. 자동 올리기에서는 이 버전의 TestFlight 최대값에 1을 더해 넘긴다. `status`는 가장 최근에 올린 하나만 보여주므로, 번호를 순서대로 올리지 않았으면 TestFlight 목록에서 최대값을 확인한다. 어느 쪽이든 프로젝트 파일은 바꾸지 않는다.

```sh
xcodebuild archive -project <프로젝트> -scheme <스킴> -destination 'generic/platform=iOS' \
  -archivePath <결과>/App.xcarchive -allowProvisioningUpdates CURRENT_PROJECT_VERSION=<빌드 번호>
xcodebuild -exportArchive -archivePath <결과>/App.xcarchive -exportPath <결과>/ipa \
  -exportOptionsPlist ExportOptions.plist -allowProvisioningUpdates
```

ipa를 풀어 앱과 확장의 ID, 버전, 빌드 번호가 맞는지, 배포용으로 서명됐는지 본다.

## Android 빌드

서명 값은 같은 셸에서만 불러오고 출력하지 않는다. 만든 `.aab`를 `jarsigner -verify`로 확인하고, 서명 인증서가 업로드 키의 것인지 본다. `versionCode`와 `versionName`은 빌드 결과에서 다시 읽는다.

## 자동으로 올리는 명령

출시 폴더에서 실행한다.

| 단계 | 명령 | 바뀌는 것 |
|---|---|---|
| prepare | `fastlane ios status` / `fastlane android status` | 없음 |
| beta | `fastlane ios beta ipa:<경로> notes:<파일>` | TestFlight 내부 테스터에게 배포 |
| beta | `fastlane android beta aab:<경로>` | 내부 테스트 트랙에 출시 |
| submit | `fastlane ios submit version:<버전> build:<번호> approved:<버전>` | 심사 제출. 통과해도 사용자가 공개한다 |
| submit | `fastlane android submit version:<버전> code:<번호> rollout:0.2 approved:<버전>` | 심사 제출. **통과하면 자동으로 공개될 수 있다.** 비율은 `0.2`(20%)처럼 적는다. 전체 공개는 따로 승인받고 `rollout:full` |

- 스크린샷을 바꿀 때만 iPhone은 `screenshots:true`, Android는 `listing:true`를 붙인다. iPhone은 지금 스토어의 스크린샷을 **모두 지우고** 다시 올리므로 전체 묶음이 폴더에 있는지 먼저 확인한다.
- Android의 `listing:true`는 설명까지 올린다. 내려받은 것과 비교해 의도한 것만 바뀌었는지 본다.
- Android 공개 비율을 늘리거나 멈추는 것도 승인받고 한다.
- 상태를 모를 때는 다시 올리지 말고 `status`부터 본다. 업로드가 끊겼어도 올라가 있을 수 있다.

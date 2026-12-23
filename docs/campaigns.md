# App Store 캠페인 링크 (App Analytics)

사이트의 App Store 링크에는 App Analytics 캠페인 파라미터를 붙여, 앱 분석(획득 › 캠페인)에서 어느 페이지·위치에서 받았는지 본다. 시작 2026-10-13.

형식: `<App Store 주소>?pt=129567498&ct=<캠페인>&mt=8` (HTML 속성 안에서는 `&amp;`)

- `pt=129567498`: Team Cumulus provider token. 모든 앱 공통.
- 주소는 앱 판매 국가에 맞춘다. 한국 전용 앱은 반드시 `/kr/app/id…` (국가 없는 주소는 웹에서 미국 스토어로 열려 404). 여러 나라에 파는 앱(Lifestamp)의 영어 페이지는 `/app/id…`.
- JSON-LD(`sameAs`·`installUrl`·`downloadUrl`)에는 캠페인 없는 정식 주소를 쓴다.
- 캠페인 데이터는 앱별로 나뉘므로 ct에 앱 이름을 넣지 않는다.
- 캠페인 귀속은 링크를 누르고 24시간 안의 다운로드, 기기 분석 공유에 동의한 사용자만.

## 캠페인 토큰 (ct)

| ct | 위치 | 적용 페이지 |
|---|---|---|
| `web-landing-hero` | 랜딩 상단 버튼 | weatherfit, redday, onlumi, lifory |
| `web-landing-howto` | 랜딩 "설치/사용 방법"의 앱 이름 링크 | weatherfit, redday, lifory |
| `web-landing-bottom` | 랜딩 하단 버튼 | weatherfit, redday, onlumi, lifory |
| `web-landing-en-hero` / `-howto` / `-bottom` | 영어 랜딩(`/<app>/en/`) 같은 위치 | onlumi(hero·bottom), lifory |
| `web-en-cleanup-app` | 영어 검색 페이지 `/pixder/en/iphone-photo-cleanup/`의 설치 버튼 | pixder |
| `web-support` / `web-support-en` | 지원 페이지 상단 App Store 링크 | weatherfit, redday, onlumi(+en) |
| `web-llms` | /llms.txt 앱 항목 (AI 검색·에이전트 경유) | 전 앱 |
| `web-hub` | 허브(/) 앱 카드의 "App Store에서 보기" | 출시된 앱 |

SNS 설치 바로가기(2026-12-19, `tools/golinks/build.py`가 만든다. apps.json을 바꾸면 다시 실행):

| 주소 | 하는 일 | ct |
|---|---|---|
| `/go/<slug>/` | 아이폰 → App Store, 안드로이드 → Google Play로 바로 이동. 그 기기용 앱이 없거나 PC면 버튼 표시. `?c=<ct>`로 캠페인 변경(`sns-threads`면 Play utm_source=threads) | 기본 `sns-instagram` |
| `/ig/` | 인스타그램 프로필 링크용 앱 모음. 설치 버튼이 기기에 맞는 스토어로 간다 | `sns-instagram-bio` |
| `/geumseul/invite/` | 금슬 파트너 초대 페이지의 설치 버튼(초대 코드는 # 뒤라 스토어로 보내지 않음) | `share-invite` (Play: utm_source=geumseul, utm_medium=invite) |
| 사이트 페이지 → `/go/<slug>/?c=web-…` | 검색 유입 페이지의 설치 버튼(예: web-2027-seollal-hero) | Play: utm_source=cumulus.team, utm_medium=web |

`/go/` Play referrer의 source·medium은 ct 접두어로 정한다: `web-`→cumulus.team·web, `sns-<곳>`→<곳>·social, `share-`→<앱>·share, `app-`·`xpromo-`→<앱>·app, `community-<곳>`→<곳>·community, `qr-`→qr·offline, 그 밖과 c 없음→instagram·social. campaign은 항상 ct. 두 페이지 모두 noindex이고 sitemap에 넣지 않는다.

여러 나라에 파는 앱(영어 페이지의 주소가 `/app/id…`인 앱)의 `/go/`는 폰 언어가 한국어가 아니면 국가 자동 주소와 영어 화면을 쓴다(2026-12-23). 한국 전용 앱은 항상 `/kr/`.

예약(사이트 밖에서 쓸 때): `sns-instagram`, `sns-threads`, `sns-x`, `community-<이름>`, `qr-offline`.

앱 안에서 쓰는 것:

| ct | 위치 | 적용 앱 |
|---|---|---|
| `app-share` | 앱의 "친구에게 알려주기" 공유 링크 | redday |
| `app-share` | Android 빨간날 공유 링크는 `/go/redday/?c=app-share`(2.0 다음 빌드부터) | redday |
| `app-crosspromo` | 다른 Cumulus 앱 설정의 "팀 커뮬러스의 다른 앱" 행 (빨간날 1.0.8부터 → 출퇴근날씨). Android는 Play 직링크 referrer `utm_source=<출발 앱>&utm_medium=app&utm_campaign=app-crosspromo` | weatherfit |
| `share-holiday` | 빨간날 달력 '다음 연휴' 카드의 "연휴 자랑하기" 텍스트 공유 → `/go/redday/?c=share-holiday` | redday |
| `app-redday` | 빨간날 '다음 연휴' 카드의 연차 순위 링크 → `/redday/2027-leave-plan/?c=app-redday`(페이지 방문 표시만, 페이지 안 설치 버튼은 web-… 그대로) | 사이트 |
| `sns-instagram-story` | 인스타 스토리 링크 스티커 | weatherfit |

## 고칠 때

- weatherfit 랜딩은 `weatherfit/build_landing.py`의 `PT`·`app_link(ct)`로 만든다(index.html 직접 수정 금지).
- 랜딩 상단 배지(hero)·하단 버튼(bottom)·허브·llms.txt 링크는 `tools/appstore/appstore_lib.py`·`render.py`가 만든다(`store_link`, apps.json의 pages[].storeUrl·ct). 본문 안 링크(howto)는 HTML의 `href`를 직접 고친다. 새 버튼을 추가하면 위 표에 ct를 먼저 적는다.
- 링크를 바꾸면 `curl -s -o /dev/null -w "%{http_code}" -L "<주소>"`로 200인지 확인한다(출시 전 앱은 404).
- 분석: 출퇴근날씨는 weather-fit 저장소 `scripts/app-analytics.mjs`(Analytics Reports API). 다른 앱은 App Store Connect 앱 분석 콘솔, 또는 같은 스크립트를 앱 ID·리포트 요청 ID만 바꿔 쓴다.

## Google Play (Android)

형식: `https://play.google.com/store/apps/details?id=<패키지>&referrer=<URL 인코딩한 UTM>`
예: `…?id=com.cumulus.weatherfit&referrer=utm_source%3Dcumulus.team%26utm_medium%3Dweb%26utm_campaign%3Dweb-landing-hero`

- `utm_source=cumulus.team`, `utm_medium=web`, `utm_campaign=<위 ct 표와 같은 값>` — iOS와 같은 위치는 같은 이름을 써서 플랫폼끼리 비교한다. 사이트 밖은 `utm_source=<instagram 등>&utm_medium=social|community|qr`.
- referrer 값 전체를 한 번 URL 인코딩한다(`=`→`%3D`, `&`→`%26`). HTML 속성 안에서 `id=…&referrer=` 사이의 `&`는 `&amp;`.
- 보는 곳: Play Console › 통계 › 스토어 등록정보 획득(UTM 캠페인별 방문·설치) / Firebase Analytics 첫 사용자 소스·캠페인(앱 SDK가 Play Install Referrer로 읽음).
- 허브(/)·/apps.json·llms.txt의 Google Play 링크는 `tools/appstore/apps.json`의 `play`(packageId·status)로 `render.py`가 만든다(`appstore_lib.play_link(app, ct)`, ct는 `web-hub`·`web-llms`). 2026-11-05 사용자 결정으로 출퇴근날씨·빨간날·kindly의 안드로이드 테스트(status `testing`) 링크를 허브에 "Google Play 베타 테스트 참여"로 내보내고(2026-11-27부터 메타 줄에 "안드로이드 베타 테스트 중" 추가),  테스트 중인 앱의 Play 페이지는 테스터로 등록된 Google 계정으로 로그인하지 않으면 404다(curl도 404). 정식 출시하면 status를 `live`로 바꾼다(문구가 "Google Play에서 보기"로 바뀜).
- 2026-11-27부터 status `testing`인 앱의 Play 링크(허브·llms.txt·`play_link`)는 스토어 주소 대신 비공개 테스트 참여 주소 `https://play.google.com/apps/testing/<패키지>`다(`appstore_lib.play_testing_url`; referrer를 받지 않아 UTM 없음, /apps.json에는 `playTestingUrl`로도 나간다). 출시(`live`)하면 다시 캠페인 링크가 된다.
- 2026-12-18: 빨간날·kindly·Lifestamp·거닐다 Google Play 정식 출시 반영(status `live`, 안드로이드 10 이상). status `live`인 앱은 render.py가 랜딩 히어로(App Store 배지 옆 "Google Play에서 받기", ct `web-landing-hero`)와 하단 CTA 아래(ct `web-landing-bottom`)에도 Play 링크를 낸다. 출퇴근날씨는 템플릿이 직접 그리므로 제외. 본문 FAQ의 Play 링크는 ct `web-landing-faq`.
- weatherfit 랜딩은 `build_landing.py`가 apps.json의 play.status를 읽어 testing이면 "Google Play 베타 테스트 참여" 버튼과 테스터 등록 안내(contact@cumulus.team)를, live면 "Google Play에서 보기" 캠페인 버튼을 내보낸다. 출시하면 status만 live로 바꾸고 FAQ·hero meta·apps.json fit/llms의 "테스트 중" 문구를 같이 고친다.

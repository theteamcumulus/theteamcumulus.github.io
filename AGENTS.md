# cumulus.team (GitHub Pages)

Team Cumulus 공식 사이트. 팀 project_id: SITE.

## 배포
- main에 push하면 GitHub Pages가 바로 빌드·배포한다. push = 운영 반영이다.
- App Store의 지원 URL·개인정보 URL이 이 사이트를 가리킨다. 기존 경로(/<app>/, /<app>/support/, /<app>/privacy/, /sandtime/ 리다이렉트)를 지우거나 옮기지 않는다.

## 구조
- 앱 폴더: redday, weatherfit, lifestamp, kindly, pixder, pulsie(펄시, HEALTH), walk(거닐다, WALK). 한국어가 기본이고 일부는 en/ 하위에 영어판이 있다(pulsie·walk는 한국어만). onlumi는 kindly로 넘기는 리다이렉트. sandtime·lifory는 lifestamp로 넘기는 리다이렉트(lifory/img에 옛 OG·아이콘 사본).
- weatherfit/index.html은 weatherfit/build_landing.py로 생성한다. 직접 고치지 말고 스크립트를 고친 뒤 `python3 weatherfit/build_landing.py`를 저장소 루트에서 실행한다.
- App Store 정보(앱 헤더·정보 띠·새로운 기능·정보 표·JSON-LD·허브 앱 목록)와 llms.txt·/apps.json은 tools/appstore/apps.json에서 생성한다. 랜딩의 `<!-- appstore:*:start/end -->` 사이와 llms.txt는 직접 고치지 않는다. 갱신: `python3 tools/appstore/sync.py && python3 tools/appstore/render.py`(저장소 루트). 본문 FAQ를 고치면 render만 다시 실행하면 FAQPage JSON-LD가 따라온다. Google Play 링크는 앱의 `play` 객체(packageId, status: testing|live)로 허브·/apps.json·llms.txt에만 나간다(docs/campaigns.md "Google Play" 참고).
- 안드로이드 전용 앱(App Store에 없는 앱, 2026-12-05 노래번호 /songbook/)은 tools/appstore/apps.json의 `androidApps`에 둔다. render.py가 허브의 '안드로이드 전용 앱' 구역(`appstore:hub-android`), 랜딩의 JSON-LD(`appstore:android-ld`, 본문 FAQ에서 FAQPage 생성), /apps.json(`platform: android`), llms.txt·llms-full.txt, sitemap 이미지를 만든다. 랜딩 본문(songbook/index.html)은 손으로 고친다. 노래번호는 광고·인앱 결제가 있어 'iPhone 앱은 모두 광고 없음' 문구와 섞이지 않게 한다. sync.py는 이 목록을 건드리지 않는다.
- 개발자 표기는 Team Cumulus만 쓴다. App Store 개발자 페이지는 조직 계정(Team Cumulus, id6845878740)으로 바뀌어 링크를 쓴다(2026-12-23 사용자 결정, tools/appstore/apps.json의 site.appStoreDeveloper·sameAs). 개인 이름이 나오던 옛 개발자 페이지 URL은 쓰지 않는다. 사업자 정보(상호·대표자·사업자등록번호·이메일)는 2026-10-28 사용자 결정으로 공개한다: 원본은 tools/appstore/apps.json의 site(representative·businessNumber), 허브 푸터·_layouts/default.html 푸터·팀 개인정보 처리방침(/privacy/, /en/privacy/)·Organization JSON-LD·llms.txt에 나온다. 사업장 주소는 공개하지 않는다. 앱이 실제 지원 언어와 스토어 언어 표기가 다르면 tools/appstore/apps.json의 languageOverride로 맞춘다(출퇴근날씨: KO).
- 팀 로고(2026-11-17 교체): 원본은 벡터가 아닌 PNG이며 마케팅 저장소 `ad/brand/team-logo-source.png`에 있다. assets/의 logo-512.png·logo-168.png·apple-touch-icon.png·favicon-96.png·favicon-32.png는 `python3 ad/brand/make_logo.py assets`로 만든다. 파비콘만 구름이 꽉 차게 잘라 쓴다.
- 지우지 않는 파일: CNAME, BingSiteAuth.xml, naver*.html, google*.html(Search Console), 67671e*.txt, fb31c6d1*.txt(IndexNow 키)(검색엔진 소유 확인용).
- 앱 아이콘은 <app>/img/<app>-app-icon.png(icon-512.png 사본, render.py가 만듦)를 쓴다. 이미지 검색·AI가 앱별 아이콘을 구분하게 하려는 것. sitemap.xml 이미지 항목도 render.py가 만든다.
- 배포 후 검색엔진에 갱신 알림: `python3 tools/indexnow.py`(IndexNow, Bing 등).
- 지원·개인정보(.md) 페이지는 _layouts/default.html을 쓴다. 새 .md 페이지에는 front matter로 app, app_name, description(고유, 160자 이하), image(앱 아이콘), 영어판이면 lang: en·locale: en_US, ko/en 쌍이 있으면 alternates(ko·en)를 넣는다.

- SNS 설치 바로가기 /go/<slug>/·/ig/(인스타 프로필 링크)는 `python3 tools/golinks/build.py`로 만든다(직접 고치지 않음, docs/campaigns.md 참고).

- /pixder/en/iphone-photo-cleanup/ (영어 검색 페이지)은 `python3 tools/pixder_seo/build.py`로 만든다. 직접 고치지 않는다.

## 변경 시 같이 고칠 것
- 페이지를 추가·변경하면 sitemap.xml lastmod, llms.txt의 해당 앱 항목, 페이지 JSON-LD를 함께 맞춘다.
- 사이트에 나가지 않아야 할 파일(스크립트, 템플릿, 문서)은 _config.yml의 exclude에 추가한다.

## Git
- 커밋 메시지는 `<app>: 변경 내용` 형식(예: `weatherfit: App Store 출시 반영`). 공통 변경은 `site:`.
- 개인정보 처리방침·결제 관련 문구의 의미가 바뀌면 push 전에 사용자에게 확인한다.

#!/usr/bin/env python3
"""출퇴근날씨 랜딩 페이지 생성기: 본문 FAQ와 JSON-LD FAQ를 같은 데이터에서 만들어 문장이 항상 같게 유지한다.

  python3 weatherfit/build_landing.py   # 저장소 루트에서 실행 → weatherfit/index.html
  (tools/appstore/render.py가 마지막에 이 스크립트를 실행한다. App Store 정보는 tools/appstore/apps.json에서 온다.)

App Store 헤더·정보 띠·새로운 기능·정보 표·JSON-LD MobileApplication은 tools/appstore/appstore_lib.py가 만든다.
앱 기능이 바뀌면 FAQS·FEATURES를, 페이지를 고치면 apps.json의 weatherfit 페이지 modified를 함께 고친다.
"""
import html
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools' / 'appstore'))
import appstore_lib as AS  # noqa: E402

OUT = Path(__file__).resolve().parent / 'index.html'
APP = 'https://apps.apple.com/kr/app/id6819701703'
# App Analytics 캠페인 링크: pt = 팀 provider token(App Store Connect › 앱 분석 › 캠페인 링크 생성), ct = 위치별 캠페인.
# 토큰 목록과 분석 방법은 weather-fit 저장소 docs/analytics/acquisition.md. JSON-LD에는 캠페인 없는 APP을 쓴다.
PT = '129567498'
CAMPAIGN_BASE = APP  # 국가(/kr) 필수: 국가 없는 주소는 웹에서 미국 스토어로 열려 404 (한국 전용 앱)


def app_link(ct):
    return f'{CAMPAIGN_BASE}?pt={PT}&amp;ct={ct}&amp;mt=8' if PT else APP


BASE = 'https://cumulus.team/weatherfit/'
DATA = AS.load()
WF = AS.app_by_slug(DATA, 'weatherfit')
PAGE = WF['pages'][0]

# Google Play (Android). apps.json의 play.status가 testing이면 비공개 테스트 참여 링크(2026-11-27 사용자 요청),
# live면 캠페인 링크(referrer에 UTM, utm_campaign=<App Store ct와 같은 값>), play가 없으면 버튼을 내보내지 않는다.
# 정식 출시 때 status를 live로 바꾸고 FAQ "해외나 안드로이드…"·hero meta·apps.json fit/llms의 "테스트 중" 문구도 같이 고친다.
PLAY_TESTING = AS.play_testing(WF)
PLAY_BETA_NOTE = ('안드로이드는 Google Play 비공개 테스트 중이에요. 테스터로 등록된 Google 계정으로 위 버튼을 눌러 '
                  "'테스터 되기'를 누르면 Play 스토어에서 설치할 수 있어요. 등록은 Google 계정 이메일을 "
                  '<a href="mailto:contact@cumulus.team">contact@cumulus.team</a>으로 보내 주세요.')


def play_cta(ct, label_live, label_testing, style=''):
    link = AS.play_link(WF, ct)
    if not link:
        return ''
    label = label_testing if PLAY_TESTING else label_live
    return f'\n      <a class="cta cta-play"{style} href="{link}" rel="noopener">{label}</a>'


def play_note():
    return f'\n      <p class="meta play-note">{PLAY_BETA_NOTE}</p>' if PLAY_TESTING else ''

FAQS = [
    ("앱을 열지 않고 위젯으로 출근 옷차림을 볼 수 있나요?",
     "네. 출퇴근날씨는 홈 화면 위젯에서 바로 체감과 옷차림을 보도록 만든 앱입니다. 작은 위젯은 다가오는 시간대 하나의 기온·체감·옷차림·강수확률을 보여주며, 출근 전에는 출근길, 그다음 점심, 퇴근길 순서로 바뀌고 퇴근 뒤에는 다음 날 출근길이 나옵니다(위젯 편집에서 특정 시간대나 지금 날씨로 고정할 수 있습니다). 중간 위젯은 출근·점심·퇴근의 기온과 체감을, 큰 위젯은 하루 옷차림과 '아침 겉옷은 벗어 두세요' 같은 안내까지 보여줍니다. 앱과 같은 출퇴근 시간, 집·직장 위치, 쉬는 날 문구를 따르며 iOS 17 이상에서 쓸 수 있습니다."),
    ("위젯은 앱을 열지 않아도 갱신되나요?",
     "네. 처음 한 번 앱을 열어 위치를 허용하면, 그 뒤로는 위젯이 기상청 예보를 직접 받아 약 30분마다 스스로 갱신합니다. iOS가 배터리 상황에 따라 갱신을 늦출 수 있어, 바로 최신 날씨가 필요하면 위젯의 새로고침 버튼(↻)을 누르세요. 집·직장을 정해 두면 그 위치의 날씨를, 정하지 않았으면 마지막으로 앱을 연 위치의 날씨를 보여줍니다."),
    ("위젯은 어떻게 추가하나요?",
     "홈 화면 빈 곳을 길게 눌러 편집 → 위젯 추가에서 '출퇴근날씨'를 찾아 작은·중간·큰 크기 중 하나를 고르세요. 작은 위젯을 길게 눌러 '위젯 편집'을 고르면 보여줄 시간대를 바꿀 수 있습니다."),
    ("출근길 날씨와 퇴근길 날씨를 한 번에 볼 수 있는 앱이 있나요?",
     "출퇴근날씨는 출근(기본 오전 8시)·점심(12시)·퇴근(오후 6시) 세 시간대의 기온, 체감, 강수확률, 바람, 자외선을 한 화면에 보여주는 아이폰 날씨 앱입니다. 대한민국 기상청 단기예보와 초단기실황을 바탕으로 하며, 퇴근 시각이 지나면 자동으로 내일 출퇴근 날씨로 바뀝니다. 같은 내용을 홈 화면 위젯에서도 앱을 열지 않고 볼 수 있습니다."),
    ("출퇴근날씨는 어떤 앱인가요?",
     "직장인이 밖에 나서는 세 순간의 날씨를 '내가 느끼는 체감'과 옷차림으로, 앱을 열지 않아도 홈 화면 위젯에서 알려주는 아이폰 앱입니다. 체감은 '출근길 사우나', '트렌치코트 시즌', '걷고 싶은 날'처럼 10단계 문구로 보여주고(비·눈 오는 날, 월요일·금요일엔 그에 어울리는 문구가 섞여요), 우산·마스크 같은 준비물도 알려줍니다. 무료이며 광고와 회원가입이 없습니다."),
    ("같은 기온이라도 나는 더 춥게 느끼는데, 내 체감에 맞출 수 있나요?",
     "네. '지금 내 체감은?'에서 실제로 느끼는 단계를 고르면 그때의 온도·습도·바람·비·자외선을 함께 기록해 나만의 기준을 학습합니다. 추위를 많이 타거나 습하면 유독 덥게 느끼는 사람도 기록이 쌓일수록 시간대별 체감과 옷차림이 내 기준으로 보정됩니다. 기록은 기기에만 저장됩니다."),
    ("일교차가 큰 날 출근 옷차림은 어떻게 추천하나요?",
     "아침에 한 번 입고 나가 하루를 보낸다는 기준으로, 출근·점심·퇴근 세 시간대의 내 체감 중 가장 쌀쌀한 때에 맞춘 하루 옷차림을 추천합니다. 일교차가 8도 이상이면 겹쳐 입기를, 비가 오는 시간대가 있으면 우산을 챙기라고 알려주고, 점심·퇴근 카드에는 '아침 겉옷은 벗어 두세요', '겉옷 다시 챙겨 입으세요'처럼 그때 할 일을 보여줍니다. 상단 현재 날씨에는 지금과 가장 가까운 시간대의 옷차림이 나옵니다."),
    ("출근 시간이 8시가 아니어도 되나요?",
     "네. '내 출퇴근 시간'에서 출근(오전 5시~10시 30분), 점심(오전 11시~오후 2시 30분), 퇴근(오후 3시~10시) 시각을 30분 단위로 바꿀 수 있습니다. 바꾼 시각은 시간대 카드와 홈 화면 위젯에 바로 반영되고, 내일 날씨로 넘어가는 시점도 퇴근 시각을 따릅니다."),
    ("집과 직장 날씨를 따로 볼 수 있나요?",
     "네. '내 장소'에서 집과 직장을 현재 위치나 주소로 정하면 출근은 집, 점심과 퇴근은 직장 위치의 기상청 예보를 보여줍니다. 주말·공휴일에는 모든 시간대가 집 기준이고, 정하지 않으면 현재 위치를 씁니다. 홈 화면 위젯에도 '집 마포구', '직장 강남구'처럼 표시됩니다."),
    ("주말이나 공휴일에는 어떻게 보이나요?",
     "토요일·일요일과 공휴일·대체공휴일에는 출근·퇴근 대신 '느긋한 아침 · 한가한 점심 · 저녁 나들이'로 바뀌고, 체감 문구도 '피크닉하기 좋은 날', '쉬는 날 날씨 최고'처럼 쉬는 날 톤으로 나옵니다. 공휴일 정보는 한국천문연구원 특일 정보(공공데이터포털) 기준으로 2026~2027년을 담고 있으며, 임시공휴일은 앱 업데이트 없이 반영할 수 있습니다."),
    ("출근 전날 밤에 내일 날씨를 알려주나요?",
     "네. '저녁 9시 출근 날씨 알림'을 켜면 출근하는 날 전날 밤 9시에 내일 출근길 기온과 체감, 하루 옷차림, 점심·퇴근길 기온, 일교차·우산 안내를 한 번에 알려줍니다. 다음날이 주말·공휴일이면 보내지 않으며, 기본값은 꺼짐입니다. 알림은 기기 안에서 예약되는 로컬 알림입니다."),
    ("지금 기온이 기상청 발표와 같은가요?",
     "상단 현재 날씨는 기상청 초단기실황(매시 정시 관측)을 쓰며, 정시 관측이 나오는 대로(보통 정시 5분쯤) 반영합니다. 아직 이번 시각 자료가 없으면 직전 관측을 보여주고, 앱을 켜 둔 채로 있어도 10분이 지나면 알아서 새로 받습니다. 햇빛이 없는 시간엔 자외선, 비 올 확률이 없으면 강수확률을 숨겨 화면을 단순하게 유지하고, 자외선이 강하면 날씨 설명에 햇볕 안내를 덧붙입니다."),
    ("무료인가요? 개인정보는 어떻게 다루나요?",
     "무료이며 광고와 회원가입이 없습니다. 위치는 날씨를 조회하는 데에만 쓰이고, 체감 기록과 집·직장 위치는 기기에만 저장됩니다. 앱 개선을 위해 익명 오류 정보와 사용 통계만 수집하며 광고 식별자(IDFA)는 쓰지 않습니다."),
    ("해외나 안드로이드에서도 쓸 수 있나요?",
     "기상청 예보는 대한민국 위치에서만 제공되므로 국내에서만 쓸 수 있습니다. 정식 출시는 iPhone이고, 안드로이드 버전은 Google Play 비공개 테스트 중입니다. "
     "테스터로 등록된 Google 계정으로 https://play.google.com/apps/testing/com.cumulus.weatherfit 을 열어 '테스터 되기'를 누르면 Play 스토어에서 설치할 수 있고, "
     "테스터 등록은 Google 계정 이메일을 contact@cumulus.team으로 보내 주시면 됩니다. 안드로이드 버전도 홈 화면 위젯(2칸·4칸)과 저녁 알림을 지원합니다."),
]

FEATURES = [
    ("앱 열지 않고 위젯으로", "홈 화면 위젯에 출근길 체감과 옷차림이 떠 있어요. 위젯이 기상청 예보를 직접 받아 약 30분마다 스스로 갱신하고, ↻ 버튼으로 바로 새로 받아요."),
    ("다가오는 시간대로 자동 전환", "작은 위젯은 출근 전 출근길 → 점심 → 퇴근길 → 내일 출근길 순서로 알아서 바뀌어요. 위젯 편집에서 시간대나 현재 날씨로 고정할 수도 있어요."),
    ("큰 위젯에 하루 옷차림", "가장 쌀쌀한 때 기준 옷차림, 일교차 큰 날 겹쳐 입기, '아침 겉옷은 벗어 두세요', 비 오는 시간대 우산 안내까지."),
    ("중간 위젯에 세 번의 외출", "출근·점심·퇴근의 기온·체감·강수확률을 한 줄로. 퇴근 뒤엔 내일 날씨로."),
    ("내 출퇴근 시간", "출근·점심·퇴근 시각을 30분 단위로 바꾸면 카드와 위젯이 그대로 따라와요."),
    ("집·직장 위치", "출근은 집, 점심·퇴근은 직장 날씨. 주소 검색이나 현재 위치로 설정해요. 위젯에도 '집 마포구'처럼 표시돼요."),
    ("내 체감 학습", "“지금 내 체감은?”에 답하면 온도·습도·바람·비·자외선별로 내 기준을 학습해 보정해요. 위젯 체감과 옷차림도 내 기준으로."),
    ("주말·공휴일 쉬는 날 모드", "“느긋한 아침 · 한가한 점심 · 저녁 나들이”와 쉬는 날 문구로 바뀌어요."),
    ("저녁 9시 출근 날씨 알림", "출근하는 날 전날 밤 9시, 내일 출근길 날씨와 하루 옷차림을 알림으로 요약해 드려요."),
    ("체감 10단계 문구", "“트렌치코트 시즌”, “걷고 싶은 날”, “빗소리 좋은 날”, “날씨까지 불금”처럼 날씨·요일에 어울리는 문구."),
]

SHOTS = [
    ("screen-01.jpg", "홈 화면에 올린 출퇴근날씨 위젯: 작은 위젯 출근길 오전 8시 12° '바람이 상쾌해요', 자켓·가디건·스타킹, 큰 위젯 오늘의 외출", "앱 열지 않고 출근 옷차림 확인"),
    ("screen-02.jpg", "작은 위젯이 07:40 출근길, 09:10 점심, 13:10 퇴근길, 19:10 내일 출근길로 바뀌는 모습", "지금 필요한 시간대로 알아서 바뀌어요"),
    ("screen-03.jpg", "큰 위젯의 하루 옷차림('일교차 9° · 겹쳐 입기 · 퇴근길 우산 챙기기', '아침 겉옷은 벗어 두세요')과 중간 위젯의 세 시간대", "겉옷 벗을 때도 위젯이 알려줘요"),
    ("screen-04.jpg", "내 출퇴근 시간 설정: 출근 오전 8:00, 점심 오후 12:00, 퇴근 오후 6:00을 30분 단위로 조절", "내 출퇴근 시간에 위젯도 맞춰서"),
    ("screen-05.jpg", "'지금 내 체감은?'에서 '선선'을 골라 기록한 화면, 내 기준 체감", "답할수록 나에게 맞춰져요"),
    ("screen-06.jpg", "저녁 9시 출근 날씨 알림 켜짐과 다음 알림 시각", "출근 전날 밤 9시 내일 옷차림 알림"),
]

PRIVACY_LINK = ' 자세한 내용은 <a href="/weatherfit/privacy/">개인정보 처리방침</a>을 보세요.'

SHOT_LIST = [(f'/weatherfit/img/{f}', alt, cap) for f, alt, cap in SHOTS]
ld = AS.ld_graph(WF, PAGE, DATA, SHOT_LIST, FAQS, extra={"featureList": [f"{t}: {d}" for t, d in FEATURES]})
AS_BLOCKS = AS.blocks(WF, PAGE, DATA, SHOT_LIST)
AS_BLOCKS['head'] = AS.block_head(WF, PAGE, ld)

esc = html.escape
features_html = "\n".join(f"          <li><strong>{esc(t)}</strong>{esc(d)}</li>" for t, d in FEATURES)
faq_html = "\n".join(
    f'        <details{" open" if i == 0 else ""}><summary>{esc(q)}</summary>\n'
    f'          <p>{esc(a)}{PRIVACY_LINK if q.startswith("무료") else ""}</p></details>'
    for i, (q, a) in enumerate(FAQS))

TEMPLATE = Path(__file__).resolve().parent / 'landing.template.html'
page = (TEMPLATE.read_text()
        .replace('{{APP_HOWTO}}', app_link('web-landing-howto'))
        .replace('{{APP_BOTTOM}}', app_link('web-landing-bottom'))
        .replace('{{PLAY_HERO}}', play_cta('web-landing-hero', 'Google Play에서 보기', 'Google Play 베타 테스트 참여'))
        .replace('{{PLAY_BOTTOM}}', play_cta('web-landing-bottom', 'Google Play에서 출퇴근날씨 보기', 'Google Play 베타 테스트 참여') + play_note())
        .replace('{{BASE}}', BASE)
        .replace('{{FEATURES}}', features_html).replace('{{FAQ}}', faq_html))
for key, html_block in AS_BLOCKS.items():  # 상단 배지는 AS_HERO가 ct=web-landing-hero로 만든다
    page = page.replace('{{AS_' + key.upper() + '}}', html_block)
if '{{' in page:
    raise SystemExit('채우지 못한 자리표시자: ' + page[page.index('{{'):page.index('{{') + 40])
OUT.write_text(page)
print(f'{OUT.name}: {len(FAQS)} FAQ, {len(page)} chars')

"""빨간날 2027 검색 유입 페이지 생성기.

- /redday/2027-seollal/ : 2027 설날 연휴
- /redday/2027-chuseok/ : 2027 추석 연휴
- /redday/2027-leave-plan/ : 2027 연차 효율 순위
공휴일 표는 redday/holidays-2027/(우주항공청 2027 월력요항 기준)과 같다. 연휴 길이는 코드로 계산한다.
실행: python3 tools/redday_seo/build.py  (출력 파일은 손으로 고치지 않는다)
"""
import datetime as dt, html, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
D = dt.date
H = {  # 2027 공휴일(대체공휴일 포함 24일)
    D(2027,1,1):'신정', D(2027,2,6):'설날 연휴', D(2027,2,7):'설날', D(2027,2,8):'설날 연휴', D(2027,2,9):'대체공휴일(설날)',
    D(2027,3,1):'삼일절', D(2027,5,1):'노동절', D(2027,5,3):'대체공휴일(노동절)', D(2027,5,5):'어린이날', D(2027,5,13):'부처님오신날',
    D(2027,6,6):'현충일', D(2027,7,17):'제헌절', D(2027,7,19):'대체공휴일(제헌절)', D(2027,8,15):'광복절', D(2027,8,16):'대체공휴일(광복절)',
    D(2027,9,14):'추석 연휴', D(2027,9,15):'추석', D(2027,9,16):'추석 연휴', D(2027,10,3):'개천절', D(2027,10,4):'대체공휴일(개천절)',
    D(2027,10,9):'한글날', D(2027,10,11):'대체공휴일(한글날)', D(2027,12,25):'성탄절', D(2027,12,27):'대체공휴일(성탄절)',
}
assert len(H) == 24
WD = '월화수목금토일'

def off(d, leave=()):
    return d.weekday() >= 5 or d in H or d in leave or (d.year == 2028 and d == D(2028,1,1))

def span(leave):
    """연차 날짜들을 포함해 이어지는 쉬는 기간(시작, 끝, 일수)."""
    s = e = min(leave)
    while off(s - dt.timedelta(1), leave): s -= dt.timedelta(1)
    while off(e + dt.timedelta(1), leave): e += dt.timedelta(1)
    assert all(off(s + dt.timedelta(i), leave) for i in range((e - s).days + 1))
    return s, e, (e - s).days + 1

def base_span(day):
    s = e = day
    while off(s - dt.timedelta(1)): s -= dt.timedelta(1)
    while off(e + dt.timedelta(1)): e += dt.timedelta(1)
    return s, e, (e - s).days + 1

def f(d): return f'{d.month}/{d.day}({WD[d.weekday()]})'
def fl(d): return f'{d.month}월 {d.day}일({WD[d.weekday()]})'
def dates(a, b): return [a + dt.timedelta(i) for i in range((b - a).days + 1)]
def e(s): return html.escape(s, quote=True)

def plan(leave, label):
    leave = tuple(leave); s, end, n = span(leave)
    return {'label': label, 'leave': leave, 's': s, 'e': end, 'n': n}

def plan_html(p):
    lv = ', '.join(f(x) for x in p['leave'])
    return (f'<li><div><strong>{e(p["label"])}</strong><small>연차 {len(p["leave"])}일 · {e(lv)}</small></div>'
            f'<b>{p["n"]}<small>일</small></b><span class="memo">{f(p["s"])} ~ {f(p["e"])}</span></li>')

def days_table(a, b):
    rows = []
    for d in dates(a, b):
        name = H.get(d, '토요일' if d.weekday() == 5 else '일요일' if d.weekday() == 6 else '평일(출근)')
        cls = ' class="sub"' if d in H else (' class="wk"' if d.weekday() < 5 else '')
        rows.append(f'<tr{cls}><td>{fl(d)}</td><td>{e(name)}</td></tr>')
    return '<div class="table-wrap"><table><thead><tr><th>날짜</th><th>구분</th></tr></thead><tbody>' + ''.join(rows) + '</tbody></table></div>'

STYLE = re.search(r'<style>(.*?)</style>', (ROOT / 'redday/holidays-2027/index.html').read_text(), re.S).group(1)
STYLE += """
    .bridge li div { display:grid; gap:2px; }
    .more { list-style:none; padding:0; margin:0; display:grid; gap:10px; }
    .more a { display:block; background:var(--soft); border-radius:12px; padding:14px 16px; font-weight:700; text-decoration:none; }
"""

LINKS = [('/redday/holidays-2027/', '2027년 공휴일·대체공휴일 전체 표'), ('/redday/2027-seollal/', '2027 설날 연휴와 연차 붙이는 법'),
         ('/redday/2027-chuseok/', '2027 추석 연휴와 연차 붙이는 법'), ('/redday/2027-leave-plan/', '2027 연차 효율 순위')]

def page(slug, title, h1, desc, lead, stats, body, faq, crumb):
    url = f'https://cumulus.team/redday/{slug}/'
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'WebPage', '@id': url + '#page', 'url': url, 'name': h1, 'inLanguage': 'ko',
         'about': {'@id': 'https://cumulus.team/redday/#app'}, 'publisher': {'@id': 'https://cumulus.team/#org'}, 'dateModified': '2026-12-19'},
        {'@type': 'FAQPage', '@id': url + '#faq', 'mainEntity': [
            {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]}]}
    st = ''.join(f'<div><dt>{e(k)}</dt><dd>{v}<small>{u}</small></dd></div>' for k, v, u in stats)
    more = ''.join(f'<li><a href="{h}">{e(t)}</a></li>' for h, t in LINKS if h != f'/redday/{slug}/')
    fq = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in faq)
    return f"""---
layout: null
permalink: /redday/{slug}/
---
<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(title)}</title>
  <meta name="description" content="{e(desc)}">
  <link rel="canonical" href="{url}">
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
  <meta name="theme-color" content="#DC2F33">
  <link rel="icon" type="image/png" sizes="32x32" href="/redday/img/favicon-32.png">
  <link rel="apple-touch-icon" href="/redday/img/apple-touch-icon.png">
  <meta property="og:type" content="article">
  <meta property="og:locale" content="ko_KR">
  <meta property="og:site_name" content="빨간날">
  <meta property="og:title" content="{e(h1)}">
  <meta property="og:description" content="{e(desc)}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="https://cumulus.team/redday/img/og.png">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="apple-itunes-app" content="app-id=6819717732">
  <script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=2)}
  </script>
  <style>{STYLE}</style>
</head>
<body>
  <header class="hero">
    <div class="wrap">
      <p class="crumb"><a href="/redday/">빨간날</a> › <a href="/redday/holidays-2027/">2027 공휴일</a> › {e(crumb)}</p>
      <p class="year" aria-hidden="true">2027</p>
      <h1>{e(h1)}</h1>
      <p class="lead">{e(lead)}</p>
      <a class="cta" href="/go/redday/?c=web-{slug}-hero">공휴일엔 쉬는 알람, 빨간날 받기</a>
    </div>
    <div class="band"><dl class="stats wrap">{st}</dl></div>
  </header>
  <main class="wrap">
{body}
    <section aria-labelledby="faq-h"><h2 id="faq-h">자주 묻는 질문</h2>{fq}</section>
    <section aria-labelledby="more-h"><h2 id="more-h">2027 휴일 더 보기</h2><ul class="more">{more}</ul></section>
  </main>
  <section class="app" aria-labelledby="app-h">
    <div class="wrap app-box">
      <img src="/redday/img/redday-app-icon.png" alt="" width="96" height="96" loading="lazy">
      <div>
        <h2 id="app-h">연휴 전날 알람, 끄지 않아도 돼요</h2>
        <p>빨간날은 주말·공휴일·대체공휴일·내 연차에는 울리지 않고 평일에만 울리는 알람 앱이에요. 2027년 공휴일이 모두 들어 있고, 연차는 날짜만 고르면 됩니다. 무료 · 광고 없음 · 아이폰 iOS 26 이상 · 안드로이드 10 이상.</p>
        <a class="cta" href="/go/redday/?c=web-{slug}-bottom">빨간날 무료로 받기 (아이폰·안드로이드)</a>
      </div>
    </div>
  </section>
  <footer class="wrap">기준: 우주항공청 2027년 월력요항(2026년 6월 발표). 임시공휴일은 지정되면 반영합니다. 회사마다 휴무 규정이 다를 수 있어요.<br>빨간날 · 만든 곳 Team Cumulus · 문의 contact@cumulus.team · <a href="/redday/">빨간날 소개</a> · <a href="/redday/privacy/">개인정보 처리방침</a></footer>
</body>
</html>
"""

def holiday_page(slug, name, core, plans, extra_title, extra_html, faq_extra):
    s, en, n = base_span(core)
    best = max(plans, key=lambda p: (p['n'], -len(p['leave'])))
    ps = ''.join(plan_html(p) for p in plans)
    body = f"""    <section aria-labelledby="t-h"><h2 id="t-h">2027 {name} 연휴 날짜</h2><p>연차 없이 {f(s)}부터 {f(en)}까지 {n}일 쉽니다. {name} 당일은 {fl(core)}입니다.</p>{days_table(s - dt.timedelta(1), en + dt.timedelta(1))}</section>
    <section aria-labelledby="p-h"><h2 id="p-h">연차 붙이면 며칠 쉴까</h2><p>연차 일수별로 가장 길게 이어지는 조합을 계산했습니다.</p><ul class="bridge">{ps}</ul></section>
{f'    <section aria-labelledby="x-h"><h2 id="x-h">{e(extra_title)}</h2>{extra_html}</section>' if extra_html else ''}"""
    faq = [(f'2027년 {name} 연휴는 며칠인가요?', f'{fl(s)}부터 {fl(en)}까지 {n}일입니다.'),
           (f'2027년 {name}에 연차를 쓰면 최대 며칠 쉬나요?', f'연차 {len(best["leave"])}일({", ".join(fl(x) for x in best["leave"])})을 쓰면 {fl(best["s"])}부터 {fl(best["e"])}까지 {best["n"]}일 쉴 수 있습니다.')] + faq_extra + [
           ('연휴 전날 알람을 끄지 않아도 되나요?', "빨간날 앱에서 알람마다 '빨간 날에는 쉬기'를 켜 두면 주말·공휴일·대체공휴일과 등록한 연차에는 울리지 않습니다. 아이폰과 안드로이드에서 무료로 쓸 수 있습니다.")]
    return page(slug, f'2027 {name} 연휴 며칠? 연차 붙이면 최장 {best["n"]}일 - 빨간날',
                f'2027년 {name} 연휴, 연차 붙이면 최장 {best["n"]}일',
                f'2027년 {name} 연휴는 {f(s)}~{f(en)} {n}일입니다. 연차 {len(best["leave"])}일을 붙이면 {best["n"]}일까지 쉴 수 있어요. 날짜별 표와 연차 조합을 정리했습니다.',
                f'{name} 연휴는 {n}일. 연차를 어디에 붙이면 가장 길게 쉬는지 날짜로 계산했습니다.',
                [('기본 연휴', n, '일'), ('최장 연휴', best['n'], '일'), ('필요한 연차', len(best['leave']), '일'), (f'{name} 당일', f'{core.month}/{core.day}', '')],
                body, faq, f'{name} 연휴')

def main():
    out = {}
    sl = [plan([D(2027,2,5)], '앞에 하루'), plan([D(2027,2,10)], '뒤에 하루'),
          plan([D(2027,2,10), D(2027,2,11), D(2027,2,12)], '뒤에 사흘'),
          plan([D(2027,2,5), D(2027,2,10), D(2027,2,11), D(2027,2,12)], '앞에 하루 + 뒤에 사흘')]
    out['2027-seollal'] = holiday_page('2027-seollal', '설날', D(2027,2,7), sl, '', '',
        [('2027년 설날 대체공휴일은 언제인가요?', '설날 당일 2월 7일이 일요일이라 2월 9일(화)이 대체공휴일입니다.')])
    ch = [plan([D(2027,9,13)], '앞에 하루'), plan([D(2027,9,17)], '뒤에 하루'), plan([D(2027,9,13), D(2027,9,17)], '앞뒤로 하루씩')]
    oc = plan([D(2027,10,5), D(2027,10,6), D(2027,10,7), D(2027,10,8)], '개천절~한글날 사이 나흘')
    extra = f'<p>추석 뒤 10월에는 개천절 대체공휴일(10/4)과 한글날 대체공휴일(10/11)이 있습니다. 그 사이 평일 나흘에 연차를 쓰면 {f(oc["s"])}부터 {f(oc["e"])}까지 {oc["n"]}일을 쉽니다.</p><ul class="bridge">{plan_html(oc)}</ul>'
    out['2027-chuseok'] = holiday_page('2027-chuseok', '추석', D(2027,9,15), ch, '10월 연휴도 이어서', extra,
        [('2027년 10월에도 긴 연휴가 있나요?', f'개천절(10/3)과 한글날(10/9)이 주말과 겹쳐 10월 4일·11일이 대체공휴일입니다. 10월 5~8일 연차 4일을 쓰면 {oc["n"]}일을 쉽니다.')])
    lp = [plan([D(2027,2,10), D(2027,2,11), D(2027,2,12)], '설 연휴 뒤'), plan([D(2027,5,4)], '노동절~어린이날 사이'),
          plan([D(2027,5,14)], '부처님오신날 다음 날'), plan([D(2027,5,4), D(2027,5,6), D(2027,5,7)], '5월 첫 주 전체'),
          plan([D(2027,7,20), D(2027,7,21), D(2027,7,22), D(2027,7,23)], '제헌절 연휴 뒤 여름휴가'),
          plan([D(2027,8,17), D(2027,8,18), D(2027,8,19), D(2027,8,20)], '광복절 연휴 뒤 여름휴가'),
          plan([D(2027,9,13), D(2027,9,17)], '추석 앞뒤'), plan([D(2027,10,5), D(2027,10,6), D(2027,10,7), D(2027,10,8)], '개천절~한글날 사이'),
          plan([D(2027,12,28), D(2027,12,29), D(2027,12,30), D(2027,12,31)], '연말')]
    for p in lp: p['ratio'] = p['n'] / len(p['leave'])
    lp.sort(key=lambda p: (-p['ratio'], -p['n']))
    rows = ''.join(f'<tr><td>{i+1}</td><td>{e(p["label"])}<small>{", ".join(f(x) for x in p["leave"])}</small></td><td>{len(p["leave"])}일</td><td>{p["n"]}일<small>{f(p["s"])} ~ {f(p["e"])}</small></td><td>{p["ratio"]:.1f}배</td></tr>' for i, p in enumerate(lp))
    top = lp[0]
    body = f"""    <section aria-labelledby="r-h"><h2 id="r-h">연차 효율 순위</h2><p>연차 하루로 며칠을 쉬는지(쉬는 날 ÷ 연차) 높은 순서입니다.</p><div class="table-wrap"><table><thead><tr><th>순위</th><th>언제</th><th>연차</th><th>쉬는 기간</th><th>효율</th></tr></thead><tbody>{rows}</tbody></table></div><p class="legend">5월은 '노동절~어린이날 사이'와 '5월 첫 주 전체' 중 하나만 고르세요. 노동절(5/1)은 직장에 따라 쉬지 않을 수 있습니다.</p></section>
    <section aria-labelledby="h-h"><h2 id="h-h">연차 15일로 짜 보는 2027</h2><p>설 뒤(3일) · 5월 첫 주(3일) · 추석 앞뒤(2일) · 개천절~한글날 사이(4일)에 연차 12일을 쓰면 9~10일짜리 연휴를 네 번 쉽니다. 남은 3일은 여름휴가나 개인 일정에 쓰고, 연차가 16일이면 연말 나흘(12/28~31)까지 붙여 9일을 한 번 더 쉴 수 있어요.</p></section>"""
    faq = [('2027년 연차 효율이 가장 좋은 날은 언제인가요?', f'{top["label"]}({", ".join(fl(x) for x in top["leave"])})입니다. 연차 {len(top["leave"])}일로 {top["n"]}일을 쉽니다.'),
           ('2027년 대체공휴일은 몇 번인가요?', '설날·노동절·제헌절·광복절·개천절·한글날·성탄절, 모두 7번입니다.'),
           ('연차 날에도 알람이 울리지 않게 할 수 있나요?', '빨간날 앱의 쉬는 날 탭에 연차를 하루 또는 기간으로 등록하면 그날은 알람이 울리지 않습니다.')]
    out['2027-leave-plan'] = page('2027-leave-plan', f'2027 연차 효율 순위: 연차 {len(top["leave"])}일로 {top["n"]}일 쉬는 날 - 빨간날',
        '2027년 연차, 어디에 쓰면 가장 오래 쉴까', '2027년 연차를 공휴일·대체공휴일 사이에 붙였을 때 며칠을 쉬는지 효율 순으로 정리했습니다. 설·5월·추석·10월·연말 조합 포함.',
        '공휴일 사이에 연차를 붙였을 때 며칠을 쉬는지 날짜로 계산해 순위를 매겼습니다.',
        [('비교한 조합', len(lp), '개'), ('최고 효율', f'{top["ratio"]:.0f}', '배'), ('대체공휴일', 7, '일'), ('9일 이상 연휴', sum(p['n'] >= 9 for p in lp), '번')],
        body, faq, '연차 효율 순위')
    for slug, t in out.items():
        p = ROOT / 'redday' / slug / 'index.html'; p.parent.mkdir(exist_ok=True); p.write_text(t)
    print('redday seo:', ', '.join(out))
    for p in sl + ch + [oc] + lp: print(f'  {p["label"]}: 연차 {len(p["leave"])} → {p["n"]}일 {f(p["s"])}~{f(p["e"])}')

if __name__ == '__main__':
    main()

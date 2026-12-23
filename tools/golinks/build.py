"""SNS 설치 바로가기 페이지 생성 (2026-12-19).

- /go/<slug>/ : 기기를 보고 바로 스토어로 보낸다. 아이폰 → App Store(pt·ct 캠페인), 안드로이드 → Google Play(referrer utm).
  그 기기용 앱이 없거나 PC면 버튼과 랜딩 링크를 보여 준다. ?c=<ct>로 캠페인 이름을 바꿀 수 있다(기본 sns-instagram). web-로 시작하면 사이트 유입(utm_source=cumulus.team, utm_medium=web)으로 센다.
  여러 나라에 파는 앱은 폰 언어가 한국어가 아니면 국가 자동 App Store 주소와 영어 화면으로 바뀐다(2026-12-23).
- /ig/ : 인스타그램 프로필 링크용 앱 모음. 각 앱의 설치 버튼이 기기에 맞는 스토어로 바로 간다(ct sns-instagram-bio).
원본은 tools/appstore/apps.json. 저장소 루트에서 `python3 tools/golinks/build.py`.
"""
import html
import json
import os
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PLAY = 'https://play.google.com/store/apps/details?id='
DEFAULT_CT = 'sns-instagram'
BIO_CT = 'sns-instagram-bio'
DEV_URL = ''
# 프로필 페이지 순서: 최근 출시·홍보 중인 앱 먼저.
ORDER = ['geumseul', 'songbook', 'weatherfit', 'redday', 'lifestamp', 'pixder', 'kindly', 'walk', 'pulsie']


def load_apps():
    with open(os.path.join(ROOT, 'tools/appstore/apps.json'), encoding='utf-8') as f:
        data = json.load(f)
    pt = data['site']['pt']
    global DEV_URL
    DEV_URL = data['site'].get('appStoreDeveloper', '')
    apps = {}
    for a in data['apps']:
        play = a.get('play') or {}
        # 여러 나라에 파는 앱은 영어 페이지의 국가 없는 주소(/app/id…)를 쓴다. 한국 전용 앱은 없음(None).
        world = next((p['storeUrl'] for p in a['pages'] if p.get('lang') == 'en' and '/kr/' not in p['storeUrl']), None)
        apps[a['slug']] = {
            'slug': a['slug'], 'name': a['name']['ko'], 'sub': (a.get('subtitle') or {}).get('ko', ''),
            'ios': a['pages'][0]['storeUrl'] if a.get('status') == 'live' else None,
            'android': play['packageId'] if play.get('status') == 'live' else None,
            'world': world if a.get('status') == 'live' else None,
            'name_en': a['name'].get('en', a['name']['ko']), 'sub_en': (a.get('subtitle') or {}).get('en', ''),
        }
    for a in data.get('androidApps', []):
        apps[a['slug']] = {'slug': a['slug'], 'name': a['name']['ko'], 'sub': (a.get('subtitle') or {}).get('ko', ''),
                           'ios': None, 'android': a['packageId']}
    return pt, [apps[s] for s in ORDER if s in apps]


STYLE = """
    :root { --bg:#F6F4EF; --card:#fff; --text:#1B1B1F; --sub:#5C5C66; --line:#E4E1DA; --ink:#1B1B1F; }
    * { box-sizing:border-box; }
    html,body { margin:0; background:var(--bg); color:var(--text); }
    body { font-family:-apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Pretendard","Noto Sans KR",sans-serif; line-height:1.5; -webkit-text-size-adjust:100%; }
    main { max-width:480px; margin:0 auto; padding:32px 20px 40px; }
    .btn { display:flex; align-items:center; justify-content:center; min-height:48px; border-radius:24px; font-size:16px; font-weight:700; text-decoration:none; padding:10px 18px; }
    .primary { background:var(--ink); color:#fff; }
    .secondary { border:1.5px solid var(--ink); color:var(--ink); }
    .btn:active { opacity:.7; }
    .btn:focus-visible, a:focus-visible { outline:3px solid #2F6FEB; outline-offset:2px; }
    .note { color:var(--sub); font-size:14px; }
"""

JS_DETECT = "var ua=navigator.userAgent||'';var isIOS=/iPhone|iPad|iPod/.test(ua)||(/Macintosh/.test(ua)&&navigator.maxTouchPoints>1);var isAndroid=/Android/.test(ua);"


def go_page(app, pt):
    e = html.escape
    ios = app['ios'] or ''
    pkg = app['android'] or ''
    buttons = []
    if ios:
        buttons.append(f'<a class="btn primary" id="ios" href="{e(ios)}?pt={pt}&amp;ct={DEFAULT_CT}&amp;mt=8">App Store에서 받기</a>')
    if pkg:
        ref = quote(f'utm_source=instagram&utm_medium=social&utm_campaign={DEFAULT_CT}', safe='')
        buttons.append(f'<a class="btn {"secondary" if ios else "primary"}" id="android" href="{PLAY}{pkg}&amp;referrer={ref}">Google Play에서 받기</a>')
    world = app.get('world') or ''
    # 폰 언어가 한국어가 아니면 국가 자동 주소와 영어 화면을 쓴다(한국 전용 앱은 그대로).
    pick_world = f"var en=!/^ko/i.test(navigator.language||'');if(en)ios={json.dumps(world)};" if world else 'var en=false;'
    texts = {'h1': app.get('name_en'), '.lead': app.get('sub_en'), '#ios': 'Download on the App Store', '#android': 'Get it on Google Play',
             '#about': 'About the app', '.note': 'If the store didn’t open, tap a button above.'}
    to_en = ''
    if world:
        to_en = (f"if(g.en){{document.documentElement.lang='en';document.title={json.dumps('Get ' + app['name_en'])};"
                 f"var t={json.dumps(texts, ensure_ascii=False)};for(var q in t){{var n=document.querySelector(q);if(n)n.textContent=t[q];}}"
                 f"document.getElementById('about').href='/{app['slug']}/en/';}}")
    only = ''
    if not ios:
        only = '<p class="note">지금은 안드로이드 앱만 있어요. 아이폰 앱은 준비 중이에요.</p>'
    elif not pkg:
        only = '<p class="note">지금은 아이폰 앱만 있어요.</p>'
    return f"""<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(app['name'])} 설치 바로가기</title>
  <meta name="robots" content="noindex, follow">
  <link rel="canonical" href="https://cumulus.team/{app['slug']}/">
  <meta property="og:title" content="{e(app['name'])} · {e(app['sub'])}">
  <meta property="og:image" content="https://cumulus.team/{app['slug']}/img/{app['slug']}-app-icon.png">
  <script>
  (function(){{{JS_DETECT}
    var m=/[?&]c=([a-z0-9-]{{1,40}})(&|$)/.exec(location.search);var ct=m?m[1]:'{DEFAULT_CT}';
    var src='instagram',med='social',k;
    if(/^web-/.test(ct)){{src='cumulus.team';med='web';}}
    else if(k=/^sns-([a-z]+)/.exec(ct)){{src=k[1];}}
    else if(/^share-/.test(ct)){{src='{app['slug']}';med='share';}}
    else if(/^(app|xpromo)-/.test(ct)){{src='{app['slug']}';med='app';}}
    else if(k=/^community-([a-z0-9]+)/.exec(ct)){{src=k[1];med='community';}}
    else if(/^qr-/.test(ct)){{src='qr';med='offline';}}
    var ios={json.dumps(ios)}, pkg={json.dumps(pkg)};{pick_world}
    var iosUrl=ios?ios+'?pt={pt}&ct='+ct+'&mt=8':'';
    var playUrl=pkg?'{PLAY}'+pkg+'&referrer='+encodeURIComponent('utm_source='+src+'&utm_medium='+med+'&utm_campaign='+ct):'';
    window.__go={{ios:iosUrl,play:playUrl,en:en}};
    if(isIOS&&iosUrl){{location.replace(iosUrl);}}else if(isAndroid&&playUrl){{location.replace(playUrl);}}
  }})();
  </script>
  <style>{STYLE}
    .icon {{ width:80px; height:80px; border-radius:18px; display:block; }}
    h1 {{ font-size:24px; margin:16px 0 4px; }}
    .lead {{ color:var(--sub); margin:0 0 24px; }}
    .stack {{ display:grid; gap:12px; }}
  </style>
</head>
<body>
<main>
  <img class="icon" src="/{app['slug']}/img/{app['slug']}-app-icon.png" alt="" width="80" height="80">
  <h1>{e(app['name'])}</h1>
  <p class="lead">{e(app['sub'])}</p>
  <div class="stack">
    {chr(10).join('    ' + b for b in buttons).strip()}
    <a class="btn secondary" id="about" href="/{app['slug']}/">앱 소개 보기</a>
  </div>
  {only}
  <p class="note">스토어로 넘어가지 않으면 위 버튼을 눌러 주세요.</p>
</main>
<script>
(function(){{var g=window.__go||{{}};var a=document.getElementById('ios'),b=document.getElementById('android');
if(a&&g.ios)a.href=g.ios;if(b&&g.play)b.href=g.play;{to_en}}})();
</script>
</body>
</html>
"""


def bio_page(apps, pt):
    e = html.escape
    ref = quote(f'utm_source=instagram&utm_medium=social&utm_campaign={BIO_CT}', safe='')
    items = []
    for a in apps:
        ios = f'{a["ios"]}?pt={pt}&amp;ct={BIO_CT}&amp;mt=8' if a['ios'] else ''
        play = f'{PLAY}{a["android"]}&amp;referrer={ref}' if a['android'] else ''
        plat = ' · '.join(p for p, ok in (('iPhone', ios), ('Android', play)) if ok)
        items.append(f"""    <li class="app" data-ios="{ios}" data-play="{play}">
      <img src="/{a['slug']}/img/{a['slug']}-app-icon.png" alt="" width="56" height="56" loading="lazy">
      <div class="txt"><a class="name" href="/{a['slug']}/">{e(a['name'])}</a><span class="sub">{e(a['sub'])}</span><span class="plat">{plat}</span></div>
      <a class="get" href="{ios or play}">설치</a>
    </li>""")
    return f"""<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Team Cumulus 앱 설치 바로가기</title>
  <meta name="description" content="Team Cumulus 앱을 아이폰·안드로이드 스토어에서 바로 설치하세요.">
  <meta name="robots" content="noindex, follow">
  <link rel="canonical" href="https://cumulus.team/">
  <meta property="og:title" content="Team Cumulus 앱 설치 바로가기">
  <meta property="og:image" content="https://cumulus.team/assets/logo-512.png">
  <link rel="icon" href="/assets/favicon-32.png">
  <style>{STYLE}
    header {{ display:flex; align-items:center; gap:12px; margin-bottom:20px; }}
    header img {{ width:48px; height:48px; }}
    h1 {{ font-size:20px; margin:0; }}
    header p {{ margin:0; color:var(--sub); font-size:14px; }}
    ul {{ list-style:none; margin:0; padding:0; display:grid; gap:10px; }}
    .app {{ display:flex; align-items:center; gap:12px; background:var(--card); border:1px solid var(--line); border-radius:16px; padding:12px; }}
    .app img {{ width:56px; height:56px; border-radius:13px; flex:0 0 56px; }}
    .txt {{ flex:1; min-width:0; display:flex; flex-direction:column; }}
    .name {{ font-weight:700; color:var(--text); text-decoration:none; font-size:16px; }}
    .sub {{ color:var(--sub); font-size:13px; overflow:hidden; text-overflow:ellipsis; white-space:nowrap; }}
    .plat {{ color:var(--sub); font-size:12px; }}
    .get {{ flex:0 0 auto; background:var(--ink); color:#fff; text-decoration:none; font-weight:700; font-size:15px; border-radius:18px; padding:8px 16px; min-width:64px; text-align:center; }}
    .get.none {{ background:transparent; color:var(--sub); border:1px solid var(--line); font-weight:600; font-size:13px; }}
    footer {{ margin-top:24px; }}
    footer a {{ color:var(--sub); font-size:14px; }}
  </style>
</head>
<body>
<main>
  <header>
    <img src="/assets/logo-168.png" alt="" width="48" height="48">
    <div><h1>Team Cumulus 앱</h1><p>설치를 누르면 내 폰의 스토어로 바로 가요.</p></div>
  </header>
  <ul>
{chr(10).join(items)}
  </ul>
  <footer>{f'<a href="{DEV_URL}?pt={pt}&amp;ct={BIO_CT}&amp;mt=8">App Store에서 Team Cumulus 앱 모두 보기</a> · ' if DEV_URL else ''}<a href="/">cumulus.team 전체 보기</a></footer>
</main>
<script>
(function(){{{JS_DETECT}
  var list=document.querySelectorAll('.app');
  for(var i=0;i<list.length;i++){{var li=list[i],a=li.querySelector('.get'),ios=li.getAttribute('data-ios'),play=li.getAttribute('data-play');
    if(isIOS){{if(ios)a.href=ios;else{{a.href=li.querySelector('.name').getAttribute('href');a.textContent='안드로이드 전용';a.className='get none';}}}}
    else if(isAndroid){{if(play)a.href=play;else{{a.href=li.querySelector('.name').getAttribute('href');a.textContent='아이폰 전용';a.className='get none';}}}}
  }}
}})();
</script>
</body>
</html>
"""


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf-8') as f:
        f.write(text)


def main():
    pt, apps = load_apps()
    for a in apps:
        write(f'go/{a["slug"]}/index.html', go_page(a, pt))
    write('ig/index.html', bio_page(apps, pt))
    print('go:', ', '.join(a['slug'] for a in apps), '+ ig')


if __name__ == '__main__':
    main()

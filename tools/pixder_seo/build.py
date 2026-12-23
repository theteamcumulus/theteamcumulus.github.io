"""영어 검색 페이지 /pixder/en/iphone-photo-cleanup/ 생성. 저장소 루트에서 `python3 tools/pixder_seo/build.py`.
FAQ 본문과 FAQPage JSON-LD를 같은 목록에서 만들어 어긋나지 않게 한다."""
import html, json, pathlib

URL = 'https://cumulus.team/pixder/en/iphone-photo-cleanup/'
TITLE = 'How to Clean Up iPhone Photos and Free Up Storage'
DESC = ('Clean up iPhone photos step by step: merge duplicates, clear screenshots, go month by month, '
        'and empty Recently Deleted so the space actually comes back.')
DATE = '2026-12-23'


def ios(pos):
    return f'https://apps.apple.com/app/id6821498179?pt=129567498&ct=web-en-cleanup-{pos}&mt=8'


def play(pos):
    return ('https://play.google.com/store/apps/details?id=com.cumulus.pixder&referrer='
            f'utm_source%3Dcumulus.team%26utm_medium%3Dweb%26utm_campaign%3Dweb-en-cleanup-{pos}')


FAQ = [
    ("I deleted photos. Why didn't my iPhone storage change?",
     "Deleted photos sit in Recently Deleted for 30 days and keep using space until then. To get the space back sooner, "
     "delete them from that album too. After that they can't be recovered."),
    ("If I delete a photo on my iPhone, is it deleted from iCloud?",
     "Yes, if you use iCloud Photos. Deleting on one device removes the photo from iCloud and from your other devices "
     "signed in to the same Apple Account. Copy anything you want to keep somewhere else first."),
    ("Can Pixder find duplicate photos?",
     "No. The Photos app already does that in its Duplicates collection. Pixder is for the photos only you can judge, "
     "one at a time."),
    ("Does swiping left in Pixder delete the photo?",
     "No. It only marks the photo. You review everything you marked, then confirm once more in the iOS dialog before "
     "anything is deleted."),
    ("Does Pixder upload my photos?",
     "No. Photos are read on your device only to show them to you. The app collects anonymous error reports and usage "
     "statistics, and doesn't use the advertising identifier."),
]

STEPS = [
    ("merge", "Merge duplicates first",
     "<p>This is the least work for the most certain result, and the Photos app does it for you.</p>"
     "<p class='path'>Photos › Collections › Utilities › Duplicates</p>"
     "<p>Tap <b>Merge</b> on a set, or select several sets at once. The best-quality version stays in your library and the "
     "other copies move to Recently Deleted. If you don't see Duplicates, your iPhone hasn't found any.</p>"),
    ("screenshots", "Clear out screenshots",
     "<p>Old tickets, maps and receipts are quick to judge, so this is a good warm-up. Go through them in one sitting and "
     "keep only what you'd look for again.</p>"),
    ("month", "Then go one month at a time",
     "<p>“Clean up 8,000 photos” never gets started. “Clean up last March” does. Pick a month, finish it, stop. "
     "Months with a trip or a holiday usually have the most near-identical shots.</p>"),
    ("empty", "Empty Recently Deleted",
     "<p>This is the step people miss. Until you do it, the photos you deleted still take up space.</p>"
     "<p class='path'>Photos › Collections › Utilities › Recently Deleted</p>"
     "<p>Look through it once more, then tap <b>Select</b> and delete. This can't be undone.</p>"),
]


def badge(pos):
    return (f'<div class="get"><a href="{html.escape(ios(pos))}"><img src="/assets/appstore-badge-en.svg" width="150" height="50" '
            f'alt="Download Pixder on the App Store"></a><a class="play" href="{html.escape(play(pos))}">Get it on Google Play</a></div>')


def main():
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Article', 'headline': TITLE, 'description': DESC, 'inLanguage': 'en', 'mainEntityOfPage': URL,
         'datePublished': DATE, 'dateModified': DATE, 'image': 'https://cumulus.team/pixder/img/og-en.png',
         'author': {'@type': 'Organization', '@id': 'https://cumulus.team/#org', 'name': 'Team Cumulus', 'url': 'https://cumulus.team/'},
         'publisher': {'@id': 'https://cumulus.team/#org'}, 'about': {'@id': 'https://cumulus.team/pixder/#app'}},
        {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]},
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Pixder', 'item': 'https://cumulus.team/pixder/en/'},
            {'@type': 'ListItem', 'position': 2, 'name': TITLE, 'item': URL}]}]}
    steps = '\n'.join(f'<li id="{i}"><h2>{t}</h2>{b}</li>' for i, t, b in STEPS)
    faq = '\n'.join(f'<details><summary>{html.escape(q, quote=False)}</summary><p>{html.escape(a, quote=False)}</p></details>' for q, a in FAQ)
    page = f'''---
layout: null
permalink: /pixder/en/iphone-photo-cleanup/
---
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITLE} | Pixder</title>
<meta name="description" content="{DESC}">
<link rel="canonical" href="{URL}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#4B25D9">
<meta name="apple-itunes-app" content="app-id=6821498179">
<link rel="icon" type="image/png" sizes="32x32" href="/pixder/img/favicon-32.png">
<meta property="og:type" content="article">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="{DESC}">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="https://cumulus.team/pixder/img/og-en.png">
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=1)}
</script>
<style>
:root{{--brand:#4B25D9;--ink:#1d1d1f;--sub:#5f6368;--bg:#fff;--soft:#f5f4fb;--line:#e6e4ef}}
@media (prefers-color-scheme:dark){{:root{{--brand:#A998FF;--ink:#f2f2f4;--sub:#b4b4bb;--bg:#111113;--soft:#1c1b22;--line:#2c2b33}}}}
*{{box-sizing:border-box}}
body{{margin:0;font:17px/1.65 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;color:var(--ink);background:var(--bg)}}
a{{color:var(--brand)}} :focus-visible{{outline:3px solid var(--brand);outline-offset:3px}}
.wrap{{max-width:720px;margin:0 auto;padding:0 20px}}
header{{padding:28px 0 8px}} header .home{{font-weight:700;text-decoration:none}}
h1{{font-size:clamp(32px,6vw,48px);line-height:1.12;letter-spacing:-.02em;margin:28px 0 16px;text-wrap:balance}}
.lead{{font-size:20px;line-height:1.5;color:var(--sub);margin:0 0 20px}}
.toc{{padding:0;margin:0 0 12px;list-style:none;border-top:1px solid var(--line)}}
.toc a{{display:block;padding:11px 0;border-bottom:1px solid var(--line);text-decoration:none}}
ol.steps{{list-style:none;counter-reset:s;padding:0;margin:0}}
ol.steps li{{counter-increment:s;padding:32px 0 12px;border-bottom:1px solid var(--line)}}
h2{{font-size:26px;line-height:1.25;margin:0 0 10px;text-wrap:balance}}
ol.steps h2::before{{content:counter(s) ". ";color:var(--brand)}}
.path{{background:var(--soft);border-radius:10px;padding:12px 16px;font-weight:600}}
.app{{background:var(--soft);border-radius:20px;padding:28px;margin:44px 0;display:grid;grid-template-columns:1fr 190px;gap:28px;align-items:center}}
.app img.shot{{width:100%;height:auto;border-radius:18px;border:1px solid var(--line);display:block}}
.app ul{{padding-left:1.2em;margin:12px 0}} .small{{font-size:15px;color:var(--sub)}}
.get{{display:flex;flex-wrap:wrap;gap:12px;align-items:center;margin-top:16px}} .get img{{display:block}}
.play{{display:inline-flex;align-items:center;height:50px;padding:0 16px;border:1px solid currentColor;border-radius:9px;font-weight:600;text-decoration:none;color:var(--ink)}}
details{{border-bottom:1px solid var(--line);padding:14px 0}} summary{{font-weight:700;cursor:pointer}} details p{{margin:10px 0 0}}
footer{{padding:36px 0 56px;font-size:15px;color:var(--sub)}}
@media (max-width:600px){{.app{{grid-template-columns:1fr;padding:22px}} .app .pic{{max-width:210px}}}}
</style>
</head>
<body>
<header><div class="wrap"><a class="home" href="/pixder/en/">Pixder</a></div></header>
<main class="wrap">
<h1>{TITLE}</h1>
<p class="lead">Do it in this order: merge duplicates, clear screenshots, go month by month, then empty Recently Deleted. The last step is the one that gives you the space back.</p>
<ul class="toc">{''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t, _ in STEPS)}</ul>
<p class="small"><b>Before you start:</b> with iCloud Photos on, deleting a photo here deletes it from iCloud and your other devices too.</p>
<ol class="steps">
{steps}
</ol>
<section class="app" aria-labelledby="h-app">
<div><h2 id="h-app">For steps 2 and 3, try swiping</h2>
<p>We make Pixder, a photo cleaner that shows one photo at a time. Pick your screenshots or a single month and swipe.</p>
<ul><li>Left marks a photo for deletion</li><li>Right keeps it</li><li>Up adds it to Favorites</li></ul>
<p>Nothing is deleted while you swipe. You review your picks at the end, and Pixder remembers where you stopped.</p>
<p class="small">iPhone with iOS 17 or later, Android 11 or later. No ads, no sign-up. Pixder doesn't detect duplicates and can't empty Recently Deleted for you.</p>
{badge('app')}</div>
<div class="pic"><img class="shot" src="/pixder/img/en/screen-01.jpg" width="600" height="1304" loading="lazy" alt="Pixder showing one photo being swiped left, with an X symbol"></div>
</section>
<section aria-labelledby="h-icloud"><h2 id="h-icloud">Rather keep everything?</h2>
<p>If you use iCloud Photos, your iPhone can keep smaller versions on the device and the originals in iCloud. In Settings, tap your name, then iCloud › Photos, and check that <b>Optimize iPhone Storage</b> is on. It uses your iCloud storage instead.</p></section>
<section aria-labelledby="h-faq"><h2 id="h-faq" style="margin-top:44px">Questions</h2>
{faq}
</section>
</main>
<footer><div class="wrap"><p>Photos app steps checked against Apple Support on December 23, 2026 (<a href="https://support.apple.com/en-us/104967">delete, recover and merge photos</a>, <a href="https://support.apple.com/en-us/105061">iCloud Photos storage</a>). Menu names can differ on older iOS versions.</p>
<p><a href="/pixder/en/">About Pixder</a> · <a href="/pixder/en/support/">Support</a> · <a href="/pixder/en/privacy/">Privacy</a> · <a href="/">Team Cumulus</a></p></div></footer>
</body>
</html>
'''
    out = pathlib.Path(__file__).resolve().parents[2] / 'pixder/en/iphone-photo-cleanup/index.html'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page)
    print(out, len(TITLE), len(DESC))


main()

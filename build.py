# Raj Tries · the link-in-bio page: every free app on one page (served at https://rajmans123-netizen.github.io/).
# Edit apps.json (add the new app at the top of its section, move "new": true to it), then: python3 build.py -> index.html
import json, html
D = json.load(open('apps.json')); BY = {a['id']: a for s in D['sections'] for a in s['apps']}; N = len(BY)
SITE = 'https://rajmans123-netizen.github.io/'
e = html.escape

def card(a):
    k = e(f"{a['name']} {a['desc']} {a.get('tags', '')}".lower())
    badge = '<span class="new">NEW</span>' if a.get('new') else ''
    cta = 'Get for Mac' if a.get('mac') else 'Open'
    return f'''<a class="card" href="{e(a['url'])}" data-k="{k}">
  <img class="ic" src="{e(a['icon'])}" alt="" width="52" height="52" loading="lazy">
  <span class="tx"><span class="nm">{e(a['name'])}{badge}</span><span class="ds">{e(a['desc'])}</span></span>
  <span class="go">{cta}</span>
</a>'''

def tile(a):
    return f'''<a class="tile" href="{e(a['url'])}"><img src="{e(a['icon'])}" alt="" width="60" height="60"><span>{e(a['name'])}</span></a>'''

secs = '\n'.join(f'<section class="sec"><h2>{e(s["title"])}</h2>\n' + '\n'.join(card(a) for a in s['apps']) + '\n</section>' for s in D['sections'])
tiles = '\n'.join(tile(BY[i]) for i in D['top'])
CONTACT = (D.get('contact') or '').strip()
collab = f'<p class="collab">For brand collabs: <a href="mailto:{e(CONTACT)}">{e(CONTACT)}</a></p>' if CONTACT else ''

page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Raj's free apps · Raj Tries</title>
<meta name="description" content="{N} free apps for everyday Indian problems: PDF forms, exact KB, veg check, Zomato fees and more. No sign-up, nothing uploaded.">
<meta name="theme-color" content="#F6F4EE">
<meta property="og:title" content="Raj's free apps">
<meta property="og:description" content="{N} free apps for everyday Indian problems. No sign-up, nothing uploaded.">
<meta property="og:image" content="{SITE}share.png">
<meta property="og:url" content="{SITE}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="avatar.jpg">
<link rel="apple-touch-icon" href="avatar.jpg">
<style>
:root {{ --bg: #F6F4EE; --card: #fff; --ink: #16181D; --sub: #5E6169; --line: #E8E4DA; --acc: #E4610F; --acc2: #FCE9DA; }}
* {{ box-sizing: border-box; }}
[hidden] {{ display: none !important; }}
html {{ color-scheme: light; -webkit-text-size-adjust: 100%; }}
body {{ margin: 0; background: var(--bg); color: var(--ink); font: 16px/1.45 -apple-system, BlinkMacSystemFont, "SF Pro Text", "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; -webkit-font-smoothing: antialiased; }}
.wrap {{ max-width: 560px; margin: 0 auto; padding: max(28px, env(safe-area-inset-top)) 16px 56px; }}
header {{ text-align: center; }}
.av {{ width: 96px; height: 96px; border-radius: 50%; border: 4px solid #fff; box-shadow: 0 6px 22px rgba(22,24,29,.14); object-fit: cover; }}
h1 {{ margin: 12px 0 2px; font-size: 26px; line-height: 1.15; letter-spacing: -.02em; font-weight: 800; }}
.handle {{ color: var(--sub); text-decoration: none; font-weight: 600; font-size: 15px; }}
.tag {{ margin: 10px auto 0; max-width: 400px; font-size: 17px; font-weight: 600; letter-spacing: -.01em; }}
.chips {{ display: flex; flex-wrap: wrap; justify-content: center; gap: 6px; margin: 14px 0 0; padding: 0; list-style: none; }}
.chips li {{ background: #fff; border: 1px solid var(--line); border-radius: 999px; padding: 5px 10px; font-size: 12.5px; font-weight: 600; color: #34363C; }}
.chips li b {{ color: var(--acc); }}
.btns {{ display: flex; gap: 10px; justify-content: center; margin: 18px 0 0; }}
.btn {{ display: inline-flex; align-items: center; gap: 8px; border: 0; border-radius: 999px; padding: 12px 20px; font: inherit; font-weight: 700; font-size: 15px; text-decoration: none; cursor: pointer; }}
.btn.pri {{ background: var(--acc); color: #fff; box-shadow: 0 6px 16px rgba(228,97,15,.28); }}
.btn.ghost {{ background: #fff; color: var(--ink); border: 1px solid var(--line); }}
.btn svg {{ width: 18px; height: 18px; }}
.search {{ position: relative; margin: 26px 0 6px; }}
.search input {{ width: 100%; border: 1px solid var(--line); background: #fff; border-radius: 16px; padding: 14px 14px 14px 44px; font: inherit; font-size: 16px; color: var(--ink); outline: none; }}
.search input:focus {{ border-color: var(--acc); box-shadow: 0 0 0 4px var(--acc2); }}
.search svg {{ position: absolute; left: 15px; top: 50%; width: 18px; height: 18px; transform: translateY(-50%); color: #8A8D94; }}
h2 {{ margin: 26px 4px 10px; font-size: 13px; letter-spacing: .08em; text-transform: uppercase; color: var(--sub); font-weight: 800; }}
.tiles {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; }}
.tile {{ display: flex; flex-direction: column; align-items: center; gap: 8px; padding: 16px 6px 14px; background: var(--card); border: 1px solid var(--line); border-radius: 20px; text-decoration: none; color: var(--ink); font-weight: 700; font-size: 14px; text-align: center; transition: transform .12s; }}
.tile img {{ width: 60px; height: 60px; border-radius: 14px; }}
.card {{ display: flex; align-items: center; gap: 14px; padding: 13px 14px; margin: 0 0 10px; background: var(--card); border: 1px solid var(--line); border-radius: 20px; text-decoration: none; color: inherit; transition: transform .12s, box-shadow .12s; }}
.tile:active, .card:active {{ transform: scale(.98); }}
@media (hover: hover) {{ .card:hover, .tile:hover {{ box-shadow: 0 8px 24px rgba(22,24,29,.08); }} }}
.ic {{ width: 52px; height: 52px; border-radius: 13px; flex: none; }}
.tx {{ flex: 1; min-width: 0; }}
.nm {{ display: flex; align-items: center; gap: 8px; font-weight: 800; font-size: 17px; letter-spacing: -.01em; }}
.ds {{ display: block; margin-top: 2px; color: var(--sub); font-size: 14px; line-height: 1.35; }}
.new {{ background: var(--acc); color: #fff; font-size: 10.5px; font-weight: 800; letter-spacing: .06em; padding: 3px 7px; border-radius: 6px; }}
.go {{ flex: none; background: var(--acc2); color: #B9470A; font-weight: 800; font-size: 13px; padding: 8px 12px; border-radius: 999px; white-space: nowrap; }}
.empty {{ display: none; text-align: center; color: var(--sub); padding: 24px 8px; }}
footer {{ margin-top: 30px; text-align: center; color: var(--sub); font-size: 14px; }}
footer .how {{ background: #fff; border: 1px solid var(--line); border-radius: 20px; padding: 16px 18px; text-align: left; color: var(--ink); }}
footer .how b {{ display: block; margin-bottom: 4px; }}
footer .by {{ margin-top: 18px; }}
footer .collab {{ margin-top: 16px; font-weight: 700; color: var(--ink); }}
footer .collab a {{ color: var(--acc); }}
footer a {{ color: inherit; }}
.toast {{ position: fixed; left: 50%; bottom: 28px; transform: translate(-50%, 20px); opacity: 0; background: var(--ink); color: #fff; padding: 10px 16px; border-radius: 12px; font-size: 14px; font-weight: 600; transition: .2s; pointer-events: none; }}
.toast.on {{ opacity: 1; transform: translate(-50%, 0); }}
.searching .top {{ display: none; }}
</style>
</head>
<body>
<div class="wrap">
<header>
  <img class="av" src="avatar.jpg" alt="Raj Shah" width="96" height="96">
  <h1>Raj's free apps</h1>
  <a class="handle" href="https://www.instagram.com/raj_triess/">@raj_triess</a>
  <p class="tag">I build free apps for everyday Indian problems.</p>
  <ul class="chips"><li><b>{N}</b> free apps</li><li>No sign-up</li><li>Nothing uploaded</li></ul>
  <div class="btns">
    <a class="btn pri" href="https://www.instagram.com/raj_triess/"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.4" cy="6.6" r="1" fill="currentColor" stroke="none"/></svg>Follow</a>
    <button class="btn ghost" id="share" type="button"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 15V3M7 8l5-5 5 5M5 13v6a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-6"/></svg>Share</button>
  </div>
</header>

<div class="search"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>
<input id="q" type="search" placeholder="Search: form, KB, Zomato, veg…" autocomplete="off" aria-label="Search apps"></div>

<section class="top"><h2>Most used</h2><div class="tiles">
{tiles}
</div></section>

{secs}
<p class="empty" id="empty">No app for that yet. Comment your idea on my latest reel and I might build it!</p>

<footer>
  <div class="how"><b>Saw an app in a reel?</b>Comment the keyword from the reel and I'll DM you the link, or just find it here.</div>
  {collab}<p class="by">Made by Raj Shah in Pune · built with Claude<br>Everything runs on your phone or laptop.</p>
</footer>
</div>
<div class="toast" id="toast">Link copied</div>
<script>
const q = document.getElementById('q'), cards = [...document.querySelectorAll('.card')], secs = [...document.querySelectorAll('.sec')], empty = document.getElementById('empty');
q.addEventListener('input', () => {{
  const t = q.value.trim().toLowerCase().split(/\\s+/).filter(Boolean);
  document.body.classList.toggle('searching', t.length > 0);
  let shown = 0;
  for (const c of cards) {{ const ok = t.every(w => c.dataset.k.includes(w)); c.hidden = !ok; shown += ok; }}
  for (const s of secs) s.hidden = !s.querySelector('.card:not([hidden])');
  empty.style.display = shown ? 'none' : 'block';
}});
document.getElementById('share').addEventListener('click', async () => {{
  const data = {{ title: "Raj's free apps", text: '{N} free apps for everyday Indian problems', url: location.href }};
  try {{ if (navigator.share) {{ await navigator.share(data); return; }} }} catch (e) {{ if (e && e.name === 'AbortError') return; }}
  try {{ await navigator.clipboard.writeText(location.href); }} catch (e) {{ const i = document.createElement('input'); i.value = location.href; document.body.appendChild(i); i.select(); document.execCommand('copy'); i.remove(); }}
  const t = document.getElementById('toast'); t.classList.add('on'); setTimeout(() => t.classList.remove('on'), 1600);
}});
</script>
</body>
</html>
'''
open('index.html', 'w').write(page); print('index.html', N, 'apps')

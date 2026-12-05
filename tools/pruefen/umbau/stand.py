# PRÜFSTAND (Umbau auf Barba, 5.12.2026): Die Seiten kommen vom Staging, wie sie veröffentlicht sind; der Code kommt aus dem Repo.
# So läuft die ganze Website mit dem neuen Unterbau, bevor in Webflow ein Zeichen geändert ist:
#   – jede Seiten-Anfrage (auch die von Barba) bekommt das veröffentlichte HTML, in dem Website-Head, -Footer und Seiten-Code durch die Fassungen
#     aus webflow/ ersetzt und die Website-Skripte entfernt sind (tools/webflow.py, umbauen)
#   – Anfragen an jsDelivr für den Stand «LOKAL» bekommen die gebauten Dateien aus dem Repo
# Mit echt=True läuft dagegen alles, wie es veröffentlicht ist (Live oder Staging nach dem Umschalten).
import asyncio, io, os, re, sys, json
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(ROOT, 'tools')); import webflow
STAGING = 'https://hugo-portfolio-daa8a9.webflow.io'; LIVE = 'https://hugosophian.studio'
ZW = os.environ.get('HS_ZWISCHEN', '/home/claude/ist/staging2')   # veröffentlichtes HTML, einmal geholt
SEITEN = [l.strip() for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'seiten.txt')) if l.strip()]
GER = {'handy': dict(viewport={'width': 393, 'height': 729}, device_scale_factor=2, has_touch=True, is_mobile=True), 'pc': dict(viewport={'width': 1440, 'height': 900}, device_scale_factor=1)}
FEST = "(function(){var s=7;Math.random=function(){s=(s*16807)%2147483647;return (s-1)/2147483646};})();"
def name(p): return (p.strip('/') or 'start').replace('/', '__')
_html = {}
def seite(pf):
    n = name(pf)
    if n not in _html: _html[n] = webflow.umbauen(io.open(os.path.join(ZW, n + '.html'), encoding='utf-8').read(), n)
    return _html[n]
async def browser(p, webkit=False):
    if webkit: return await p.webkit.launch(proxy={'server': os.environ['HTTPS_PROXY']})
    return await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--ignore-certificate-errors'], proxy={'server': os.environ['HTTPS_PROXY']})
async def kontext(b, geraet, echt=False, fest=True, reduziert=False, webkit=False):
    g = dict(GER[geraet])
    if webkit: g['ignore_https_errors'] = True
    if reduziert: g['reduced_motion'] = 'reduce'
    ctx = await b.new_context(**g)
    if fest: await ctx.add_init_script(FEST)
    if echt: return ctx
    pfade = set(SEITEN)
    async def r(route):
        q = route.request; u = q.url.split('#')[0].split('?')[0]
        if u.startswith(STAGING) and q.method == 'GET' and q.resource_type in ('document', 'xhr', 'fetch'):
            pf = u[len(STAGING):].rstrip('/') or '/'
            if pf in pfade: await route.fulfill(status=200, content_type='text/html; charset=utf-8', body=seite(pf)); return
        m = re.match(r'https://cdn\.jsdelivr\.net/gh/hugosophian/hugosophian-studio@LOKAL/([\w.-]+)$', u)
        if m:
            p_ = os.path.join(ROOT, m.group(1))
            if os.path.exists(p_): await route.fulfill(status=200, content_type='application/javascript; charset=utf-8', headers={'Access-Control-Allow-Origin': '*'}, body=open(p_, 'rb').read()); return
            await route.fulfill(status=404, body=''); return
        await route.continue_()
    await ctx.route('**/*', r)
    return ctx
async def seite_auf(ctx, pf, basis=STAGING, warten=0):
    pg = await ctx.new_page(); pg.fehler = []
    pg.on('pageerror', lambda e: pg.fehler.append(str(e)[:200]))
    pg.on('console', lambda m: pg.fehler.append('konsole: ' + m.text[:200]) if m.type == 'error' and 'favicon' not in m.text else None)
    await pg.goto(basis + pf, wait_until='load', timeout=90000)
    if warten: await pg.wait_for_timeout(warten)
    return pg
ZAHL = "(function(){var z=window.hs&&hs.zahl?hs.zahl():{};z.pfad=location.pathname;z.titel=document.title;z.container=document.querySelectorAll('[data-barba=container]').length;z.klassen=document.documentElement.className;return z})()"

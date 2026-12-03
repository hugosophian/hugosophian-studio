# Vorladen aus der Galerie, Teil 1: pgWarm auf einer Galerie-Seite aufrufen, danach die Projektseite öffnen und vergleichen.
#   Erwartet: alles Vorgeladene braucht die Projektseite auch (daneben = 0); Titelbild scharf, alle kleinen und die ersten 4 scharfen sind dabei.
# Aufruf: warmtest2.py <Kopf-Datei oder 'netz'> <Basis-Adresse> Seiten…
import asyncio, sys, re, html, urllib.request
from playwright.async_api import async_playwright
HEAD, ST, PAGES = sys.argv[1], sys.argv[2].rstrip('/'), sys.argv[3:]
ALT = open('/home/claude/aktest/par/kopf-neu7.txt', encoding='utf-8').read()
NEU = None if HEAD == 'netz' else open(HEAD, encoding='utf-8').read().replace('@@MV@@', 'lokal')
def srcs(page):
    t = urllib.request.urlopen(urllib.request.Request(ST + '/' + page, headers={'User-Agent': 'Mozilla/5.0'})).read().decode('utf-8')
    hero = re.search(r'<img\b[^>]*pg-hero-img[^>]*>', t); h = html.unescape(re.search(r'\bsrc="([^"]+)"', hero.group(0)).group(1)) if hero and 'src="' in hero.group(0) else ''
    return h, [html.unescape(re.search(r'\bsrc="([^"]+)"', x).group(1)) for x in re.findall(r'<img\b[^>]*pg-img[^>]*>', t) if 'src="' in x]
PAGEJS = """(function(){var o={tiles:[],bg:[]};[].forEach.call(document.querySelectorAll('[data-pg] .pg-list .pg-item'),function(it){var im=it.querySelector('.pg-img'),f=it.querySelector('.pg-frame');if(!im)return;o.tiles.push(im.currentSrc||'');var m=/url\\("(.+?)"\\)/.exec(f.style.backgroundImage||'');o.bg.push(m?m[1]:'')});
 var h=document.querySelector('.pg-hero-img'),hm=document.querySelector('.pg-hero-media');o.hero=h?h.currentSrc:'';var m=hm&&/url\\("(.+?)"\\)/.exec(hm.style.backgroundImage||'');o.herobg=m?m[1]:'';return o})()"""
async def one(b, page, W, H, dpr, dev, tot):
    ctx = await b.new_context(viewport={'width': W, 'height': H}, has_touch=dev == 'handy', is_mobile=dev == 'handy', device_scale_factor=dpr)
    pg = await ctx.new_page()
    if NEU:
        async def handle(route):
            r = await route.fetch(); body = await r.text()
            await route.fulfill(response=r, body=body.replace(ALT, NEU) if ALT in body else body)
        await pg.route(lambda u: u.startswith(ST) and '.' not in u.split('/')[-1].split('?')[0], handle)
    hero, tiles = srcs(page)
    await pg.goto(ST + '/creator', wait_until='domcontentloaded'); await pg.wait_for_timeout(2000)
    if not await pg.evaluate('!!window.pgWarm'): print(page, dev, 'KEIN pgWarm'); await ctx.close(); return
    await pg.evaluate('([h,t]) => window.pgWarm(h, t)', [hero, tiles]); await pg.wait_for_timeout(6500)
    warm = await pg.evaluate("(window.pgWarmed||[]).map(function(i){return [i.src,i.naturalWidth]})")
    wok = set(u for u, n in warm if n > 0)
    await pg.goto(ST + '/' + page, wait_until='load'); await pg.wait_for_timeout(4000); o = await pg.evaluate(PAGEJS)
    need = set(o['tiles'] + o['bg'] + [o['hero'], o['herobg']]) - {''}
    daneben = [u.split('/')[-1][-30:] for u in wok if u not in need]
    minis = [u for u in o['bg'] if u]; first = [u for u in o['tiles'][:4] if u]
    ok = not daneben and (not o['hero'] or o['hero'] in wok) and all(u in wok for u in minis) and all(u in wok for u in first)
    tot.append(ok)
    print('%-42s %-5s | vorgeladen %2d, geladen %2d | daneben %d %s | Titelbild scharf dabei %s | kleine dabei %d/%d | erste scharfe dabei %d/%d | %s' % (
        page[-42:], dev, len(warm), len(wok), len(daneben), daneben[:2], (o['hero'] in wok) if o['hero'] else '–', sum(1 for u in minis if u in wok), len(minis), sum(1 for u in first if u in wok), len(first), 'OK' if ok else 'ABWEICHUNG'))
    await ctx.close()
async def main():
    tot = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        for page in PAGES:
            await one(b, page, 393, 729, 3, 'handy', tot); await one(b, page, 1440, 900, 2, 'pc', tot)
        await b.close()
    print('Zusammen: %d von %d ohne Abweichung' % (sum(tot), len(tot)))
asyncio.run(main())

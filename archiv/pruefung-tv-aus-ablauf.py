# TV-Aus, ganzer Ablauf in echter Zeit: Auslöser → Maske zu → Seite «aus» → Wechsel auf die nächste Seite; dazu Zurück mit dem Pfeil.
#   python3 fl.py <handy|pc> [neu]      BASE=… für Staging
import asyncio, json, os, sys
from playwright.async_api import async_playwright
DEV = sys.argv[1]; NEW = len(sys.argv) > 2 and sys.argv[2] == 'neu'
BASE = os.environ.get('BASE', 'https://hugosophian.studio'); REPO = '/home/claude/hugosophian-studio'
W, H = (393, 713) if DEV == 'handy' else (1440, 900)
MENU = "(function(){var o=document.querySelector('[data-menu-open]');if(o)o.click();})()"
def link(test): return "[].filter.call(document.querySelectorAll('[data-menu-panel] a[href], .menu-panel a[href]'),function(a){%s})[0]" % test
STUDIO = link("try{return (new URL(a.getAttribute('href'),location.href).pathname.replace(/\\/$/,'')||'/')==='/'}catch(e){return false}")
ZURGAL = link("return /zur galerie/i.test(a.textContent)")
GO = "[].filter.call(document.querySelectorAll('[data-hp] .hp-info-go'),function(a){var r=a.getBoundingClientRect();return r.width>0&&r.left>=0&&r.right<=innerWidth&&r.top>=0&&r.bottom<=innerHeight&&getComputedStyle(a).visibility!=='hidden'})[0]"
CASES = [('home-werkstatt', '/', 10000, 0, ['about'], GO, '/alchemist'), ('galerie-zurueck', '/creator', 8000, 0, [], "document.querySelector('.lib-bottom .ps-label')", '/'),
         ('galerie-studio', '/creator', 8000, 0, ['menu'], STUDIO, '/'), ('projekt-galerie', '/creator-projects/kids-kicks', 5000, 1400, ['menu'], ZURGAL, '/creator'),
         ('projekt-studio', '/creator-projects/kids-kicks', 5000, 1400, ['menu'], STUDIO, '/'), ('lang-studio', '/mechanic', 5000, 1400, ['menu'], STUDIO, '/'),
         ('kurz-studio', '/alchemist-kurz', 9000, 0, ['menu'], STUDIO, '/'), ('wahl-studio', '/alchemist', 5000, 0, ['menu'], STUDIO, '/')]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        mob = DEV == 'handy'
        for name, path, wait, scroll, steps, trig, ziel in CASES:
            ctx = await b.new_context(viewport={'width': W, 'height': H}, is_mobile=mob and name.startswith('home'), has_touch=mob, device_scale_factor=1)
            pg = await ctx.new_page(); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)[:140]))
            if NEW:
                async def route(r):
                    u = r.request.url
                    for f in ('home.min.js', 'galerie.min.js', 'galerie-menue.min.js'):
                        if u.endswith('/' + f) and 'jsdelivr' in u:
                            await r.fulfill(body=open(os.path.join(REPO, f), encoding='utf-8').read(), headers={'content-type': 'application/javascript; charset=utf-8', 'access-control-allow-origin': '*'}); return
                    await r.continue_()
                await pg.route('**/*', route)
                await pg.add_init_script("""(function(){var d=Object.getOwnPropertyDescriptor(HTMLScriptElement.prototype,'integrity');if(d&&d.set)Object.defineProperty(HTMLScriptElement.prototype,'integrity',{get:d.get,set:function(){},configurable:true});})()""")
            await pg.goto(BASE + path, wait_until='load'); await pg.wait_for_timeout(wait)
            if scroll: await pg.evaluate("window.scrollTo(0, %d)" % scroll); await pg.wait_for_timeout(800)
            for s in steps:
                if s == 'menu': await pg.evaluate(MENU); await pg.wait_for_timeout(1800)
                if s == 'about':
                    if mob: await pg.touchscreen.tap(W // 2, int(H * .45)); await pg.wait_for_timeout(3200)
                    else: await pg.mouse.move(180, 450); await pg.wait_for_timeout(2200)
            await pg.evaluate("(%s).click()" % trig)
            await pg.wait_for_timeout(120)
            mid = await pg.evaluate("(function(){var R=document.documentElement,b=document.querySelectorAll('.hp-crt > .hp-crt-bar');return [R.classList.contains('hp-crt-on')?1:0,R.classList.contains('menu-open')?1:0,b.length,getComputedStyle(document.body).opacity,getComputedStyle(document.body).transform]})()")
            await pg.wait_for_timeout(330)
            aus = None
            try: aus = await pg.evaluate("(function(){var R=document.documentElement;return [R.classList.contains('hp-crt-on')?1:0,R.classList.contains('menu-open')?1:0,getComputedStyle(document.body).opacity,getComputedStyle(R).backgroundColor]})()")
            except Exception as e: aus = 'schon weiter'
            await pg.wait_for_timeout(3500)
            url = pg.url.replace(BASE, '') or '/'
            ok = (url.rstrip('/') or '/') == ziel
            # Zurück mit dem Pfeil: die alte Seite muss wieder sichtbar sein (Maske weg, nicht mehr «aus»)
            back = None
            try:
                await pg.go_back(wait_until='commit'); await pg.wait_for_timeout(2500)
                back = await pg.evaluate("(function(){var R=document.documentElement;return [location.pathname,R.classList.contains('hp-crt-on')?1:0,document.querySelectorAll('.hp-crt').length,getComputedStyle(document.body).opacity,R.classList.contains('menu-open')?1:0]})()")
            except Exception as e: back = 'Fehler ' + str(e)[:80]
            print('%-18s %s  bei 120 ms [aus, Menü offen, Flächen, body-Deckkraft, body-transform] %s | bei 450 ms [aus, Menü, Deckkraft, Rand] %s | Ziel %s %s | zurück [Pfad, aus, Maske, Deckkraft, Menü] %s | Fehler %s' % (name, 'OK ' if ok else 'NEIN', mid, aus, url, '✓' if ok else '(erwartet ' + ziel + ')', back, errs[:2]))
            await ctx.close()
        await b.close()
asyncio.run(main())

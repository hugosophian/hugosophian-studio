# Schärfe des Fotos nach dem Andocken (Hugo 2.12., 13:13): Live (mit Andock-Welle) gegen neue Datei (nur Aufprall).
# Handy 393 × 713, 3-fache Bildschirmdichte, 4 gemeldete Kerne wie ein iPhone, Effekt-Fläche fest 2-fach (?hp-q=2 = das Höchste, was ein iPhone heute bekommt).
#   python3 dockscharf.py [neu]
import asyncio, io, os, sys
import numpy as np
from PIL import Image
from playwright.async_api import async_playwright
NEW = len(sys.argv) > 1 and sys.argv[1] == 'neu'; REPO = '/home/claude/hugosophian-studio'
def sharp(png):
    a = np.asarray(Image.open(io.BytesIO(png)).convert('L'), dtype=np.float32); h, w = a.shape
    r = a[int(h * .25):int(h * .62), int(w * .12):int(w * .88)]
    lap = r[1:-1, 1:-1] * 4 - r[:-2, 1:-1] - r[2:, 1:-1] - r[1:-1, :-2] - r[1:-1, 2:]
    return float(lap.var())
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        ctx = await b.new_context(viewport={'width': 393, 'height': 713}, is_mobile=True, has_touch=True, device_scale_factor=3)
        pg = await ctx.new_page()
        await pg.add_init_script("Object.defineProperty(Navigator.prototype,'hardwareConcurrency',{get:function(){return 4}});window.__dock=0;setInterval(function(){var R=document.documentElement;if(R&&!window.__dock&&R.classList.contains('hp-on')&&!R.classList.contains('hp-ldpre'))window.__dock=performance.now()},16);")
        if NEW:
            async def route(r):
                if r.request.url.endswith('/home.min.js') and 'jsdelivr' in r.request.url:
                    await r.fulfill(body=open(os.path.join(REPO, 'home.min.js'), encoding='utf-8').read(), headers={'content-type': 'application/javascript; charset=utf-8', 'access-control-allow-origin': '*'}); return
                await r.continue_()
            await pg.route('**/*', route)
            await pg.add_init_script("(function(){var d=Object.getOwnPropertyDescriptor(HTMLScriptElement.prototype,'integrity');if(d&&d.set)Object.defineProperty(HTMLScriptElement.prototype,'integrity',{get:d.get,set:function(){},configurable:true});})()")
        await pg.goto('https://hugosophian.studio/?hp-q=2', wait_until='commit')
        rows = []
        for i in range(60):
            png = await pg.screenshot()
            st = await pg.evaluate("[performance.now(), window.__dock||0, document.querySelectorAll('.hp-fx').length + ((function(){var c=document.querySelector('.hp-ripple');return c&&c.parentNode&&/hp-slide/.test(c.parentNode.className)?1:0})())]")
            rows.append((st[0], st[1], st[2], sharp(png)))
            if st[1] and st[0] - st[1] > 9000: break
            await pg.wait_for_timeout(250)
        dock = rows[-1][1]; end = np.median([r[3] for r in rows if r[0] - dock > 7500])
        print('NEU (nur Aufprall)' if NEW else 'LIVE (mit Andock-Welle)', '· angedockt bei %.1f s · Schärfe am Ende (Foto selbst) = 100 %%' % (dock / 1000))
        for t, d, fx, s in rows:
            if d and t >= d - 300: print('   %+5.1f s nach dem Andocken: Schärfe %3.0f %%  Effekt-Fläche %s' % ((t - d) / 1000, 100 * s / end, 'an' if fx else 'aus'))
        await b.close()
asyncio.run(main())

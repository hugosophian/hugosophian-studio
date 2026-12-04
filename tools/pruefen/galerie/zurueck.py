# Nach leichtem Zoom zurück auf 100 %: ist das Bild wieder genau das Ruhebild? Lokaler Bau über Staging. Aufruf: zurueck.py [pc|handy] [staging]
import asyncio, io, re, hashlib, base64, sys
from playwright.async_api import async_playwright
from PIL import Image, ImageFilter, ImageStat, ImageChops
REPO='/home/claude/hugosophian-studio/'
def sri(f): return 'sha384-' + base64.b64encode(hashlib.sha384(open(REPO + f, 'rb').read()).digest()).decode()
DEV = sys.argv[1] if len(sys.argv) > 1 else 'pc'; LOKAL = 'staging' not in sys.argv
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        ctx = await (b.new_context(viewport={'width': 1440, 'height': 900}, device_scale_factor=2) if DEV == 'pc' else b.new_context(viewport={'width': 393, 'height': 729}, has_touch=True, is_mobile=True, device_scale_factor=3))
        pg = await ctx.new_page(); errs = []
        await pg.add_init_script("(function(){var s=20261204;Math.random=function(){s=(Math.imul(s,1664525)+1013904223)>>>0;return s/4294967296}})();")
        pg.on('pageerror', lambda e: errs.append(str(e)[:150]))
        imgs = []
        pg.on('requestfinished', lambda r: imgs.append(r.url) if r.resource_type == 'image' else None)
        if LOKAL:
            async def doc(route):
                r = await route.fetch(); t = await r.text(); k = t.find("F='galerie.min.js'")
                m = re.search(r"I='(sha384-[^']+)'", t[k:k + 300]); t = t.replace(m.group(1), sri('galerie.min.js'))
                await route.fulfill(response=r, body=t)
            await pg.route(lambda u: u.rstrip('/').endswith('/creator'), doc)
            async def js(route): await route.fulfill(status=200, content_type='application/javascript', headers={'access-control-allow-origin': '*'}, body=open(REPO + 'galerie.min.js', encoding='utf-8').read())
            await pg.route(re.compile(r'galerie\.min\.js'), js)
        await pg.goto('https://hugo-portfolio-daa8a9.webflow.io/creator', wait_until='domcontentloaded', timeout=60000); await pg.wait_for_timeout(11000)
        vw, vh = (1440, 900) if DEV == 'pc' else (393, 729)
        await pg.mouse.move(vw / 2, vh / 2); await pg.wait_for_timeout(1500)
        ref = None
        async def state(label, wait=2200):
            nonlocal ref
            await pg.wait_for_timeout(wait)
            im = Image.open(io.BytesIO(await pg.screenshot())).convert('L')
            e = ImageStat.Stat(im.filter(ImageFilter.FIND_EDGES)).mean[0]
            h = await pg.evaluate("document.querySelector('.gx-hint').textContent.trim()")
            d = ImageStat.Stat(ImageChops.difference(im, ref)).mean[0] if ref else 0
            if ref is None: ref = im
            print('%-30s Hinweis «%s» | Kanten %.2f | Abstand zum Ruhebild %.2f' % (label, h, e, d), flush=True); return im
        a = await state('Ruhe'); a.save('zur-%s-0.png' % DEV); n0 = len(imgs)
        a2 = await state('Ruhe, 2 s später')
        await pg.keyboard.down('Control')
        for step in (-2, -3, 3, -8, 6, 4, 3, 5):
            await pg.mouse.wheel(0, step); tot = locals().get('tot', 0) - step
            im = await state('Ctrl+Rad %+d, Zoom %.3f' % (step, __import__('math').exp(tot * .01))); im.save('zur-%s-%+d.png' % (DEV, step))
        await pg.keyboard.up('Control')
        vers = {}
        for u in imgs[n0:]:
            m = re.search(r'-p-(\d+)\.', u); k = m.group(1) if m else 'Original'; vers[k] = vers.get(k, 0) + 1
        print('nach dem Ruhebild nachgeladene Bilder:', vers)
        print('Fehler:', errs[:2]); await ctx.close(); await b.close()
asyncio.run(main())

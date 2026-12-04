# Zoomstufen fest, gleiche Anordnung: Schärfe je Stufe, danach «ins Schwarze» tippen und prüfen, ob wieder genau das Ruhebild steht.
# Aufruf: zoomfest.py [pc|handy] [staging]   (ohne «staging»: lokaler Bau über Staging)
import asyncio, io, re, hashlib, base64, sys, math
from playwright.async_api import async_playwright
from PIL import Image, ImageFilter, ImageStat, ImageChops
REPO='/home/claude/hugosophian-studio/'
def sri(f): return 'sha384-' + base64.b64encode(hashlib.sha384(open(REPO + f, 'rb').read()).digest()).decode()
DEV = sys.argv[1] if len(sys.argv) > 1 else 'pc'; LOKAL = 'staging' not in sys.argv
D = 2 if DEV == 'pc' else 3
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        ctx = await (b.new_context(viewport={'width': 1440, 'height': 900}, device_scale_factor=2) if DEV == 'pc' else b.new_context(viewport={'width': 393, 'height': 729}, has_touch=True, is_mobile=True, device_scale_factor=3))
        pg = await ctx.new_page(); errs = []; imgs = []
        await pg.add_init_script("(function(){var s=20261204;Math.random=function(){s=(Math.imul(s,1664525)+1013904223)>>>0;return s/4294967296}})();")
        pg.on('pageerror', lambda e: errs.append(str(e)[:150]))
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
        async def state(label, wait=3000, save=None):
            nonlocal ref
            await pg.wait_for_timeout(wait)
            rgb = Image.open(io.BytesIO(await pg.screenshot())); im = rgb.convert('L')
            if save: rgb.convert('RGB').save(save)
            e = ImageStat.Stat(im.filter(ImageFilter.FIND_EDGES)).mean[0]
            h = await pg.evaluate("document.querySelector('.gx-hint').textContent.trim()")
            d = ImageStat.Stat(ImageChops.difference(im, ref)).mean[0] if ref else 0
            if ref is None: ref = im
            print('%-34s Hinweis «%s» | Kanten %.2f | Abstand zum Ruhebild %.2f' % (label, h, e, d), flush=True); return im
        async def zoom_to(z, cur):   # Ctrl + Rad: deltaY kommt in der Seite durch die Bildschirmdichte geteilt an
            dy = -(math.log(z) - math.log(cur)) / 0.01 * D
            await pg.keyboard.down('Control'); await pg.mouse.wheel(0, dy); await pg.keyboard.up('Control')
        async def black(im):   # ruhige schwarze Stelle suchen (CSS-Punkte), weg von Rand, Hinweis und Menü
            W, H = im.size; best = None
            for y in range(int(H * .12), int(H * .8), 30):
                for x in range(int(W * .1), int(W * .9), 30):
                    if abs(y - H * .5) < H * .06: continue
                    box = im.crop((x - 45, y - 45, x + 45, y + 45))
                    if box.getextrema()[1] < 6: return x / D, y / D
            return None
        await state('Ruhe 100 %', save='zf-%s-%s-100.png' % (DEV, 'neu' if LOKAL else 'st'))
        cur = 1.0
        for z in (1.01, 1.03, 1.2, 2.0):
            await zoom_to(z, cur); cur = z
            im = await state('Zoom %d %%' % round(z * 100), save=('zf-%s-%s-%d.png' % (DEV, 'neu' if LOKAL else 'st', round(z * 100))) if z in (1.03, 2.0) else None)
        pt = await black(im); print('  Tipp ins Schwarze bei', pt)
        if pt:
            if DEV == 'pc': await pg.mouse.click(*pt); await pg.mouse.move(vw / 2, vh / 2)
            else: await pg.touchscreen.tap(*pt)
            await state('nach «Drück ins Schwarze»', wait=4500); cur = 1.0
        for z in (0.97, 0.6):
            await zoom_to(z, cur); cur = z
            im = await state('Zoom %d %%' % round(z * 100))
        pt = await black(im); print('  Tipp ins Schwarze bei', pt)
        if pt:
            if DEV == 'pc': await pg.mouse.click(*pt); await pg.mouse.move(vw / 2, vh / 2)
            else: await pg.touchscreen.tap(*pt)
            await state('nach «Drück ins Schwarze»', wait=4500)
        vers = {}
        for u in imgs:
            m = re.search(r'-p-(\d+)\.', u); k = m.group(1) if m else ('Original' if 'website-files' in u else None)
            if k: vers[k] = vers.get(k, 0) + 1
        print('geladene Bildversionen insgesamt:', vers); print('Fehler:', errs[:2]); await ctx.close(); await b.close()
asyncio.run(main())

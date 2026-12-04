# Galerie-Hinweis: alte Technik (live) gegen neue (lokaler Bau). Aufruf: hinweis.py <alt|neu> [handy|pc]
import asyncio, re, sys, hashlib, base64, io
from playwright.async_api import async_playwright
from PIL import Image
MODE = sys.argv[1]; DEV = sys.argv[2] if len(sys.argv) > 2 else 'handy'
W, H, dpr, mob = {'handy': (393, 729, 3, True), 'pc': (1440, 900, 2, False)}[DEV]
REPO = '/home/claude/hugosophian-studio/'; BASE = 'https://hugosophian.studio'
def sri(f): return 'sha384-' + base64.b64encode(hashlib.sha384(open(REPO + f, 'rb').read()).digest()).decode()
FR = """(function(){window.__f=[];var l=performance.now();(function g(n){window.__f.push(n-l);l=n;requestAnimationFrame(g)})(l)})()"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        ctx = await b.new_context(viewport={'width': W, 'height': H}, has_touch=mob, is_mobile=mob, device_scale_factor=dpr)
        pg = await ctx.new_page(); errs = []; note = []
        if MODE == 'neu':
            async def doc(route):
                r = await route.fetch(); t = await r.text()
                m = re.search(r"I\s*=\s*'(sha384-[^']+)'", t[t.find('galerie.min.js') - 400:t.find('galerie.min.js') + 400]) if 'galerie.min.js' in t else None
                if m: t = t.replace(m.group(1), sri('galerie.min.js')); note.append('Prüfsumme ersetzt')
                else: note.append('LADER NICHT GEFUNDEN')
                await route.fulfill(response=r, body=t)
            await pg.route(lambda u: u.rstrip('/').endswith('/creator'), doc)
            async def js(route): await route.fulfill(status=200, content_type='application/javascript', headers={'access-control-allow-origin': '*'}, body=open(REPO + 'galerie.min.js', encoding='utf-8').read())
            await pg.route(re.compile(r'galerie\.min\.js'), js)
        pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
        await pg.goto(BASE + '/creator', wait_until='load'); await pg.wait_for_timeout(7000)
        info = await pg.evaluate("""(function(){var h=document.querySelector('.gx-hint');if(!h)return null;var r=h.getBoundingClientRect(),c=h.querySelector('canvas');return {rect:[Math.round(r.left),Math.round(r.top),Math.round(r.width),Math.round(r.height)],canvas:c?[c.width,c.height,c.style.width,c.style.height]:null,spans:h.querySelectorAll('span').length,op:getComputedStyle(h).opacity,ready:document.documentElement.className.indexOf('gx-ready')>-1}})()""")
        print(MODE, DEV, note, info, flush=True)
        r = info['rect']; clip = {'x': 0, 'y': max(0, r[1] - 30), 'width': W, 'height': r[3] + 60}
        async def strip(name):
            im = Image.open(io.BytesIO(await pg.screenshot(clip=clip))).convert('RGB'); im.save('%s-%s-%s.png' % (MODE, DEV, name)); return im
        await strip('0ruhe')
        cdp = await ctx.new_cdp_session(pg); await cdp.send('Emulation.setCPUThrottlingRate', {'rate': 4})
        await pg.evaluate(FR); await pg.wait_for_timeout(600)
        base = await pg.evaluate("(function(){var f=window.__f.slice(5);window.__f=[];return [f.length,Math.round(Math.max.apply(null,f)),f.filter(function(x){return x>25}).length]})()")
        # hineinzoomen (Taste +): Hinweis schreibt sich um
        await pg.keyboard.press('+'); 
        shots = []
        for k in range(6):
            await pg.wait_for_timeout(110); shots.append(Image.open(io.BytesIO(await pg.screenshot(clip=clip))).convert('RGB'))
        await pg.wait_for_timeout(1100)
        z = await pg.evaluate("(function(){var f=window.__f;window.__f=[];return [f.length,Math.round(Math.max.apply(null,f)),f.filter(function(x){return x>25}).length,Math.round(f.reduce(function(a,b){return a+b},0))]})()")
        await strip('2gezoomt')
        # herauszoomen (Taste -)
        await pg.keyboard.press('-'); await pg.wait_for_timeout(1800)
        o = await pg.evaluate("(function(){var f=window.__f;window.__f=[];return [f.length,Math.round(Math.max.apply(null,f)),f.filter(function(x){return x>25}).length,Math.round(f.reduce(function(a,b){return a+b},0))]})()")
        await strip('3zurueck')
        sheet = Image.new('RGB', (shots[0].size[0], shots[0].size[1] * len(shots)), 'black')
        for k, s in enumerate(shots): sheet.paste(s, (0, k * s.size[1]))
        sheet.save('%s-%s-1wechsel.png' % (MODE, DEV))
        txt = await pg.evaluate("(function(){var h=document.querySelector('.gx-hint');return [h.textContent.trim().slice(0,60),h.querySelectorAll('span').length,h.querySelectorAll('canvas').length]})()")
        print('  Ruhe (4x gebremst): %d Bilder, längstes %d ms, über 25 ms: %d' % tuple(base))
        print('  Hineinzoomen + Umschreiben: %d Bilder in %d ms, längstes %d ms, über 25 ms: %d' % (z[0], z[3], z[1], z[2]))
        print('  Herauszoomen + Umschreiben: %d Bilder in %d ms, längstes %d ms, über 25 ms: %d' % (o[0], o[3], o[1], o[2]))
        print('  Text am Ende:', txt, '| Fehler:', errs[:3], flush=True)
        await ctx.close(); await b.close()
asyncio.run(main())

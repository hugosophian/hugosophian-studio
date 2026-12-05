# Umbau des Titelbilds auf der echten Projektseite: Sieht die Seite nach dem Bildflug (umgebaut) gleich aus wie direkt geladen (nicht umgebaut)?
# Auch nach einer Änderung der Fenstergrösse? Öffnet die Grossansicht noch? Mit lokalem vt-zurueck.min.js an Stelle des registrierten.
import asyncio, io, os, sys, re, json
from playwright.async_api import async_playwright
from PIL import Image, ImageChops
S = 'https://hugo-portfolio-daa8a9.webflow.io'; REPO = '/home/claude/hugosophian-studio/'; LOKAL = 'lokal' in sys.argv
PJ = ([a for a in sys.argv[1:] if a not in ('lokal', 'pc')] or ['kuota'])[0]; PC = 'pc' in sys.argv
VW, VH, D = (1440, 900, 1) if PC else (393, 729, 2)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--ignore-certificate-errors'], proxy={'server': os.environ['HTTPS_PROXY']})
        kw = dict(viewport={'width': VW, 'height': VH}, device_scale_factor=D)
        if not PC: kw.update(has_touch=True, is_mobile=True)
        ctx = await b.new_context(**kw); pg = await ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:140]))
        if LOKAL:
            js = io.open(REPO + 'vt-zurueck.min.js', encoding='utf-8').read()
            async def doc(route):
                if route.request.resource_type != 'document': await route.continue_(); return
                r = await route.fetch(); h = await r.text()
                h = re.sub(r'<script[^>]*src="[^"]*seitenuebergaengezurueck[^"]*"[^>]*></script>', '', h).replace('<head>', '<head><script>' + js + '</script>', 1)
                await route.fulfill(response=r, body=h)
            await ctx.route(re.compile(re.escape(S) + r'/.*'), doc)
        await pg.goto(S + '/creator', wait_until='domcontentloaded', timeout=90000); await pg.wait_for_timeout(7000)
        await pg.evaluate("(function(s){var a=document.querySelector('a.lib-card[href*=\"'+s+'\"]');a.focus()})('%s')" % PJ); await pg.wait_for_timeout(900); await pg.keyboard.press('Enter'); await pg.wait_for_timeout(2600)
        go = await pg.evaluate("(function(){var a=document.querySelector('.lib-pv-go');var r=a.getBoundingClientRect();return {x:r.left+r.width/2,y:r.top+r.height/2,href:a.href}})()")
        if PC: await pg.mouse.click(go['x'], go['y'])
        else: await pg.touchscreen.tap(go['x'], go['y'])
        await pg.wait_for_timeout(6000)
        st = await pg.evaluate("(function(){var m=document.querySelector('.pg-hero-media'),q=m.querySelector('img'),a=q.getBoundingClientRect(),b=m.getBoundingClientRect(),c=getComputedStyle(m);return {bild:[Math.round(a.left),Math.round(a.top),Math.round(a.width),Math.round(a.height)],kasten:[Math.round(b.left),Math.round(b.top),Math.round(b.width),Math.round(b.height)],stil:q.getAttribute('style'),kastenStil:m.getAttribute('style'),overflow:c.overflow,grund:c.backgroundColor+' '+c.backgroundImage.slice(0,20),el:window.hsVT&&window.hsVT.el&&window.hsVT.el.tagName,nat:[q.naturalWidth,q.naturalHeight]}})()")
        print(PJ, 'Computer' if PC else 'Handy', '| nach dem Bildflug:', json.dumps(st, ensure_ascii=False))
        async def bild(seite): return Image.open(io.BytesIO(await seite.screenshot())).convert('RGB')
        umg = await bild(pg)
        # dieselbe Seite direkt geladen (kein Umbau)
        pg2 = await ctx.new_page(); await pg2.goto(go['href'], wait_until='load', timeout=90000); await pg2.wait_for_timeout(5000)
        st2 = await pg2.evaluate("(function(){var q=document.querySelector('.pg-hero-media img');return q.getAttribute('style')})()"); dir_ = await bild(pg2)
        def vergleich(a, b_, name):
            kb = st['kasten']; box = (kb[0] * D, max(0, kb[1]) * D, (kb[0] + kb[2]) * D, min(VH, kb[1] + kb[3]) * D)
            d = ImageChops.difference(a.crop(box), b_.crop(box)).convert('L'); h = d.histogram(); n = (box[2] - box[0]) * (box[3] - box[1])
            print('   %s: im Kasten des Titelbilds %.1f %% der Pixel um mehr als 8 von 255 anders, grösste Abweichung %d, Mittel %.2f' % (name, 100 * sum(h[9:]) / n, max(i for i, v in enumerate(h) if v), sum(i * v for i, v in enumerate(h)) / n))
        print('   direkt geladen, Stil des Bilds:', st2); vergleich(umg, dir_, 'umgebaut gegen direkt geladen')
        # Fenstergrösse ändern
        for (w, h) in (((340, 700), (430, 900)) if not PC else ((1100, 700), (1800, 800))):
            await pg.set_viewport_size({'width': w, 'height': h}); await pg2.set_viewport_size({'width': w, 'height': h}); await pg.wait_for_timeout(1200); await pg2.wait_for_timeout(300)
            r1 = await pg.evaluate("(function(){var m=document.querySelector('.pg-hero-media'),q=m.querySelector('img'),a=q.getBoundingClientRect(),b=m.getBoundingClientRect(),r=q.naturalWidth/q.naturalHeight,sw=Math.max(b.width,1.16*b.height*r);return [Math.round(a.width),Math.round(a.height),Math.round(sw),Math.round(sw/r),Math.round(a.left+a.width/2-b.left-b.width/2),Math.round(a.top+a.height/2-b.top-b.height/2)]})()")
            st['kasten'] = await pg.evaluate("(function(){var b=document.querySelector('.pg-hero-media').getBoundingClientRect();return [Math.round(b.left),Math.round(b.top),Math.round(b.width),Math.round(b.height)]})()")
            VHs = h; a1 = await bild(pg); a2 = await bild(pg2)
            kb = st['kasten']; box = (kb[0] * D, max(0, kb[1]) * D, (kb[0] + kb[2]) * D, min(h, kb[1] + kb[3]) * D)
            d = ImageChops.difference(a1.crop(box), a2.crop(box)).convert('L'); hi = d.histogram(); n = (box[2] - box[0]) * (box[3] - box[1])
            print('   Fenster %d×%d: Bild %d×%d, erwartet %d×%d, Mitte gegen Kastenmitte versetzt (%d, %d) | gegen direkt geladen: %.1f %% Pixel anders, Mittel %.2f' % (w, h, r1[0], r1[1], r1[2], r1[3], r1[4], r1[5], 100 * sum(hi[9:]) / n, sum(i * v for i, v in enumerate(hi)) / n))
        await pg.set_viewport_size({'width': VW, 'height': VH}); await pg.wait_for_timeout(600)
        # Grossansicht
        kb = await pg.evaluate("(function(){var b=document.querySelector('.pg-hero-media').getBoundingClientRect();return [b.left+b.width/2,b.top+Math.min(b.height,innerHeight)/2]})()")
        if PC: await pg.mouse.click(kb[0], kb[1])
        else: await pg.touchscreen.tap(kb[0], kb[1])
        await pg.wait_for_timeout(1500)
        print('   Grossansicht nach Tipp aufs Titelbild offen:', await pg.evaluate("!!document.querySelector('.pg-lightbox.is-open')"), '| Fehler:', errs or 'keine')
        umg.resize((VW // (2 if PC else 1), VH // (2 if PC else 1))).save('/tmp/umbau-echt-a.png'); dir_.resize((VW // (2 if PC else 1), VH // (2 if PC else 1))).save('/tmp/umbau-echt-b.png')
        await b.close()
asyncio.run(main())

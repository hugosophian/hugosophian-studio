# Ort und Grösse des Titelbild-Kastens auf Projektseiten (Staging), mehrere Fenstergrössen: stimmt die Formel aus galerie.js?
import asyncio, os, sys, json
from playwright.async_api import async_playwright
S = 'https://hugo-portfolio-daa8a9.webflow.io'
GR = [(393, 729, 1), (430, 932, 1), (375, 667, 1), (360, 780, 1), (767, 1000, 1), (768, 1024, 0), (1024, 768, 0), (1440, 900, 0), (1920, 1080, 0), (1280, 640, 0)]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--ignore-certificate-errors'], proxy={'server': os.environ['HTTPS_PROXY']})
        ctx = await b.new_context(viewport={'width': 393, 'height': 729}, device_scale_factor=2, has_touch=True, is_mobile=True); pg = await ctx.new_page()
        await pg.goto(S + '/creator', wait_until='domcontentloaded', timeout=90000); await pg.wait_for_timeout(6000)
        links = await pg.evaluate("[].map.call(document.querySelectorAll('a.lib-card'),function(a){return new URL(a.href).pathname})")
        print(len(links), 'Karten:', links)
        await ctx.close()
        pick = [l for l in links if any(k in l for k in ('kuota', 'celio', 'trash'))][:3]
        for (w, h, mob) in GR:
            kw = dict(viewport={'width': w, 'height': h}, device_scale_factor=1)
            if mob: kw.update(has_touch=True, is_mobile=True)
            ctx = await b.new_context(**kw)
            for l in pick[:(3 if (w, h) in ((393, 729), (1440, 900)) else 1)]:
                pg = await ctx.new_page(); await pg.goto(S + l, wait_until='load', timeout=90000); await pg.wait_for_timeout(2500)
                st = await pg.evaluate("""(function(){var m=document.querySelector('.pg-hero-media'),q=m.querySelector('img'),a=q.getBoundingClientRect(),b=m.getBoundingClientRect(),c=getComputedStyle(q),k=getComputedStyle(m),h=document.querySelector('.pg-hero'),hr=h&&h.getBoundingClientRect();
                function r(x){return [+(x.left).toFixed(2),+(x.top).toFixed(2),+(x.width).toFixed(2),+(x.height).toFixed(2)]}
                return {kasten:r(b),bild:r(a),fit:c.objectFit+' '+c.objectPosition,over:k.overflow,nat:(q.naturalWidth/q.naturalHeight).toFixed(3),hero:hr&&r(hr),iw:innerWidth,ih:innerHeight,cw:document.documentElement.clientWidth,bg:getComputedStyle(document.body).backgroundColor,sy:scrollY,rad:k.borderRadius}})()""")
                m = st['iw'] < 768; ew = (1 if m else .336) * st['iw']; eh = 1.25 * st['iw'] if m else st['ih']
                print('%4d×%-4d %-28s Kasten %s | Formel 0,0,%.2f,%.2f | Bild %s %s | hero %s | cw %s bg %s over %s rad %s nat %s' % (w, h, l.split('/')[-1][:28], st['kasten'], ew, eh, st['bild'], st['fit'], st['hero'], st['cw'], st['bg'], st['over'], st['rad'], st['nat']))
                await pg.close()
            await ctx.close()
        await b.close()
asyncio.run(main())

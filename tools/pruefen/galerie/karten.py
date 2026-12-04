# Karten in Ruhe: live gegen Staging, Handy 3-fache Dichte. Wie scharf, welche Dateien, welche Auflösung hat die Zeichenfläche?
import asyncio, io
from playwright.async_api import async_playwright
from PIL import Image, ImageFilter, ImageStat
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        out = []
        for name, base in (('live', 'https://hugosophian.studio'), ('staging', 'https://hugo-portfolio-daa8a9.webflow.io')):
            ctx = await b.new_context(viewport={'width': 393, 'height': 729}, has_touch=True, is_mobile=True, device_scale_factor=3)
            pg = await ctx.new_page(); reqs = []
            pg.on('requestfinished', lambda r: reqs.append(r.url) if r.resource_type == 'image' else None)
            await pg.goto(base + '/creator', wait_until='domcontentloaded', timeout=60000); await pg.wait_for_timeout(10000)
            info = await pg.evaluate("""(function(){var c=document.querySelector('canvas.gx-canvas');var imgs=[].map.call(document.querySelectorAll('img.lib-img'),function(i){return i.naturalWidth});
              return {canvas:c?[c.width,c.height,c.style.width,c.style.height]:null,dpr:devicePixelRatio,karten:imgs.length,breiten:imgs.reduce(function(a,w){a[w]=(a[w]||0)+1;return a},{}),lader:(document.documentElement.innerHTML.match(/V='([0-9a-f]{7})[0-9a-f]{33}',F='galerie.min.js'/)||[])[1]}})()""")
            im = Image.open(io.BytesIO(await pg.screenshot())).convert('RGB'); im.save('karten-%s.png' % name)
            e = ImageStat.Stat(im.convert('L').filter(ImageFilter.FIND_EDGES)).mean[0]
            import re
            vers = {}
            for u in reqs:
                m = re.search(r'-p-(\d+)\.', u); k = m.group(1) if m else ('orig' if 'website-files' in u else 'andere'); vers[k] = vers.get(k, 0) + 1
            print(name, info, '| geladene Bilder nach Version:', vers, '| Kanten gesamt %.2f' % e, flush=True)
            out.append(im); await ctx.close()
        w, h = out[0].size; s = 0.5
        both = Image.new('RGB', (int(w*s)*2+10, int(h*s)), 'white'); both.paste(out[0].resize((int(w*s), int(h*s))), (0, 0)); both.paste(out[1].resize((int(w*s), int(h*s))), (int(w*s)+10, 0)); both.save('karten-vergleich.png')
        await b.close()
asyncio.run(main())

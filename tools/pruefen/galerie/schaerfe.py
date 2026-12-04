# Wie scharf wirkt das Vorschau-Bild am Handy (3-fache Dichte) je nach Datei? 1080er, 1600er, 2000er, Original, alle auf 354 px Breite gezeigt.
import asyncio, io
from playwright.async_api import async_playwright
from PIL import Image, ImageFilter, ImageStat
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        ctx = await b.new_context(viewport={'width': 393, 'height': 729}, has_touch=True, is_mobile=True, device_scale_factor=3)
        pg = await ctx.new_page()
        await pg.goto('https://hugo-portfolio-daa8a9.webflow.io/creator', wait_until='domcontentloaded', timeout=60000); await pg.wait_for_timeout(6000)
        cards = await pg.evaluate("""[].map.call(document.querySelectorAll('a.lib-card'),function(a){var i=a.querySelector('img.lib-img');return [a.getAttribute('href').split('/').pop(), i&&(i.getAttribute('data-orig')||i.getAttribute('src'))]}).filter(function(x){return x[1]})""")
        pick = [c for c in cards if 'kuota' in c[0] or 'koga' in c[0] or 'kids' in c[0]][:3] or cards[:3]
        for name, orig in pick:
            urls = await pg.evaluate("(function(o){return [800,1080,1600,2000,2600].map(function(n){return [n, window.pgLib?window.pgLib(o,n*0.99):o]}).concat([['Original',o]])})(%r)" % orig)
            await pg.set_content('<body style="margin:0;background:#fff">' + ''.join('<img data-k="%s" src="%s" style="display:block;width:354px;height:auto;margin:0 0 6px">' % (k, u) for k, u in urls) + '</body>')
            await pg.wait_for_timeout(5000)
            info = await pg.evaluate("[].map.call(document.images,function(i){var r=i.getBoundingClientRect();return [i.dataset.k,i.naturalWidth,Math.round(r.top+scrollY),Math.round(r.height),i.currentSrc.split('/').pop().slice(-28)]})")
            im = Image.open(io.BytesIO(await pg.screenshot(full_page=True))).convert('L'); res = []
            for k, nw, top, hh, src in info:
                if not nw: res.append('%s: fehlt' % k); continue
                c = im.crop((30, top * 3 + 30, 354 * 3 - 30, (top + hh) * 3 - 30))
                e = ImageStat.Stat(c.filter(ImageFilter.FIND_EDGES)).mean[0]
                l = ImageStat.Stat(c.filter(ImageFilter.Kernel((3, 3), (0, -1, 0, -1, 4, -1, 0, -1, 0), 1, 128))).stddev[0]
                res.append('%s (%d px): Kanten %.2f, Feinzeichnung %.2f' % (k, nw, e, l))
            print(name); [print('   ', r) for r in res]
            if name == pick[0][0]: Image.open(io.BytesIO(await pg.screenshot(full_page=True))).save('schaerfe-%s.png' % name[:12])
        await ctx.close(); await b.close()
asyncio.run(main())

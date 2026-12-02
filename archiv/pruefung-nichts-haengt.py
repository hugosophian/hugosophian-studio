# Bleibt nach dem Scrollen irgendwo ein Bild unsichtbar? Alle Projektseiten, Handy und Computer.
import asyncio, json, sys
from playwright.async_api import async_playwright
MODE = sys.argv[1]
BASE = 'https://hugo-portfolio-daa8a9.webflow.io' if MODE == 'staging' else 'https://hugosophian.studio'
PAGES = sys.argv[2:]
CHK = """(function(){var root=document.querySelector('[data-pg]'),bad=0,nah=0,vis=0;if(!root)return [0,0,0];
  [].forEach.call(root.querySelectorAll('.pg-list .pg-item'),function(it){if(it.classList.contains('is-far'))return;var im=it.querySelector('.pg-img');if(!im)return;nah++;
    var ok=im.complete&&im.naturalWidth&&im.getAttribute('src');if(ok&&(!im.classList.contains('is-loaded')||parseFloat(getComputedStyle(im).opacity)<0.99))bad++;if(ok)vis++;});
  var h=root.querySelector('.pg-hero-img');if(h&&h.complete&&h.naturalWidth&&parseFloat(getComputedStyle(h).opacity)<0.99)bad++;return [nah,vis,bad];})()"""
async def main():
    tot = [0, 0, 0]; errs = 0; n = 0
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        for W, H, dev in ((393, 713, 'handy'), (1440, 900, 'pc')):
            ctx = await b.new_context(viewport={'width': W, 'height': H}, has_touch=dev == 'handy', device_scale_factor=1)
            for path in PAGES:
                pg = await ctx.new_page(); e = []; pg.on('pageerror', lambda x: e.append(str(x)[:120]))
                await pg.goto(BASE + path, wait_until='load'); await pg.wait_for_timeout(1500)
                total = await pg.evaluate('document.documentElement.scrollHeight'); worst = 0; stops = 0
                ys = list(range(0, total, 300)) + list(range(total, -1, -700)) + [total // 2, 0, total]
                for i, y in enumerate(ys):
                    await pg.evaluate('window.scrollTo(0,%d)' % max(0, y)); await pg.wait_for_timeout(70)
                    if i % 9 == 8 or i >= len(ys) - 3:
                        await pg.wait_for_timeout(2300); r = await pg.evaluate(CHK); stops += 1; worst = max(worst, r[2]); tot[0] += r[0]; tot[1] += r[1]; tot[2] += r[2]
                n += 1; errs += len(e)
                if worst or e: print('!!', dev, path, 'unsichtbar geblieben:', worst, 'Fehler:', e[:2], flush=True)
                await pg.close()
            await ctx.close()
        await b.close()
    print('%s: %d Seiten-Ansichten, an den Haltepunkten %d Kacheln in der Nähe, %d mit fertigem Bild, davon unsichtbar geblieben: %d | JavaScript-Fehler: %d' % (MODE, n, tot[0], tot[1], tot[2], errs))
asyncio.run(main())

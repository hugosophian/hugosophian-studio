# /mechanic: Wie viel wird beim Start geladen? Live gegen Staging, Handy und Computer (frischer Besuch, 6 s nach «load», ohne Scrollen).
import asyncio
from playwright.async_api import async_playwright
SITES={'live':'https://hugosophian.studio','staging':'https://hugo-portfolio-daa8a9.webflow.io'}
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        for W, H, dev in ((393, 713, 'handy'), (1440, 900, 'pc')):
            for site in ('live', 'staging'):
                ctx = await b.new_context(viewport={'width': W, 'height': H}, has_touch=dev == 'handy', is_mobile=dev == 'handy', device_scale_factor=1)
                pg = await ctx.new_page(); cdp = await ctx.new_cdp_session(pg); await cdp.send('Network.enable'); tot = {'n': 0, 'b': 0, 'img': 0}; typ = {}
                cdp.on('Network.responseReceived', lambda e: typ.__setitem__(e['requestId'], e.get('type')))
                def fin(e):
                    tot['n'] += 1; tot['b'] += e.get('encodedDataLength', 0)
                    if typ.get(e['requestId']) == 'Image': tot['img'] += e.get('encodedDataLength', 0)
                cdp.on('Network.loadingFinished', fin)
                await pg.goto(SITES[site] + '/mechanic', wait_until='load'); await pg.wait_for_timeout(6000)
                print('%-5s %-7s Anfragen %3d | gesamt %.2f MB | davon Bilder %.2f MB' % (dev, site, tot['n'], tot['b'] / 1e6, tot['img'] / 1e6))
                await ctx.close()
        await b.close()
asyncio.run(main())

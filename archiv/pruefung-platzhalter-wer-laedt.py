# /mechanic: Wer lädt die zwei Platzhalter-Fotos (IMG_3274.JPG, IMG_3273.JPG), die nie gezeigt werden? Und wann?
import asyncio, json, sys, time
from playwright.async_api import async_playwright
BASE = 'https://hugo-portfolio-daa8a9.webflow.io' if (len(sys.argv) > 1 and sys.argv[1] == 'staging') else 'https://hugosophian.studio'
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        for W, H, dev in ((393, 713, 'handy'), (1440, 900, 'pc')):
            ctx = await b.new_context(viewport={'width': W, 'height': H}, has_touch=dev == 'handy', device_scale_factor=1)
            pg = await ctx.new_page(); cdp = await ctx.new_cdp_session(pg); await cdp.send('Network.enable'); log = []; t0 = time.time(); state = {'y': -1}
            def on(e):
                u = e['request']['url']
                if 'IMG_3274' in u or 'IMG_3273' in u:
                    ini = e.get('initiator', {}); st = ini.get('stack', {}).get('callFrames', [])
                    log.append((round(time.time() - t0, 2), state['y'], u.split('_')[-1], ini.get('type'), [(f.get('functionName') or '?') + '@' + f.get('url', '').split('/')[-1][-34:] + ':' + str(f.get('lineNumber')) for f in st[:4]]))
            cdp.on('Network.requestWillBeSent', on)
            done = {}
            cdp.on('Network.loadingFinished', lambda e: done.__setitem__(e['requestId'], e.get('encodedDataLength')))
            await pg.goto(BASE + '/mechanic', wait_until='load'); state['y'] = 0; await pg.wait_for_timeout(3000)
            total = await pg.evaluate('document.documentElement.scrollHeight')
            for y in range(0, total, 400):
                state['y'] = y; await pg.evaluate('window.scrollTo(0,%d)' % y); await pg.wait_for_timeout(250)
            info = await pg.evaluate("""[].map.call(document.querySelectorAll('img.w-dyn-bind-empty'),function(i){var r=i.getBoundingClientRect(),p=i.closest('.w-dyn-item');return {src:(i.getAttribute('src')||'').split('_').pop(),klasse:i.className,loading:i.loading,display:getComputedStyle(i).display,complete:i.complete,nat:i.naturalWidth,karte:p?(p.querySelector('h1,h2,h3,h4,[class*=name]')||{}).textContent:''}})""")
            print('==', dev, '| Anfragen an die Platzhalter:', len(log))
            for l in log: print('   nach %.2f s, Scroll %s px: %s  Auslöser: %s %s' % l)
            for i in info: print('   Element:', json.dumps(i, ensure_ascii=False)[:230])
            await ctx.close()
        await b.close()
asyncio.run(main())

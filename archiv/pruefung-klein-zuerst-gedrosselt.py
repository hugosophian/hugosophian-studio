# Erster Besuch mit langsamer Leitung, leerer Speicher: alter Kopf (Staging) gegen neuen Kopf (lokal eingesetzt).
# Aufruf: drossel2.py alt|neu kB/s scrollstart(s, 0 = nicht scrollen) [Seite]
import asyncio, sys, re
from playwright.async_api import async_playwright
VAR, KB, SCROLL = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
PAGE = sys.argv[4] if len(sys.argv) > 4 else 'creator-projects/trash-art-book'
DEV = sys.argv[5] if len(sys.argv) > 5 else 'handy'
URL = 'https://hugo-portfolio-daa8a9.webflow.io/' + PAGE
ALT = open('/home/claude/aktest/par/kopf-neu7.txt', encoding='utf-8').read()
NEU = open('/home/claude/aktest/par/kopf-neu8-vorlage.txt', encoding='utf-8').read().replace('@@MV@@', 'lokal')
TOOL = open('/home/claude/hugosophian-studio/messen.js', encoding='utf-8').read()
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        W, H, dpr = (393, 729, 3) if DEV == 'handy' else (1440, 900, 2)
        ctx = await b.new_context(viewport={'width': W, 'height': H}, has_touch=DEV == 'handy', is_mobile=DEV == 'handy', device_scale_factor=dpr)
        pg = await ctx.new_page(); cdp = await ctx.new_cdp_session(pg); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
        async def doc(route):
            r = await route.fetch(); body = await r.text(); assert ALT in body
            await route.fulfill(response=r, body=body.replace(ALT, NEU) if VAR == 'neu' else body)
        if VAR != 'netz': await pg.route(lambda u: u.split('?')[0].rstrip('/') == URL, doc)
        async def tool(route): await route.fulfill(status=200, content_type='application/javascript; charset=utf-8', body=TOOL)
        if VAR != 'netz': await pg.route(re.compile(r'/messen\.js$'), tool)
        await cdp.send('Network.enable'); await cdp.send('Network.setCacheDisabled', {'cacheDisabled': True})
        await cdp.send('Network.emulateNetworkConditions', {'offline': False, 'latency': 60, 'downloadThroughput': KB * 1000, 'uploadThroughput': 300000})
        reqs = {}; done = {}; fail = {}
        cdp.on('Network.requestWillBeSent', lambda e: reqs.__setitem__(e['requestId'], (e['request']['url'], e.get('type'), e['timestamp'])))
        cdp.on('Network.loadingFinished', lambda e: done.__setitem__(e['requestId'], e))
        cdp.on('Network.loadingFailed', lambda e: fail.__setitem__(e['requestId'], e.get('errorText', '') + (' ' + e.get('blockedReason', '') if e.get('blockedReason') else '')))
        await pg.goto(URL + '?messen', wait_until='commit')
        if SCROLL:
            await pg.wait_for_timeout(int(SCROLL * 1000))
            Hh = await pg.evaluate('document.documentElement.scrollHeight'); y = 0
            while y < Hh - H:       # rund 1000 px pro Sekunde, wie Hugo
                y += 50; await pg.evaluate('window.scrollTo(0,%d)' % y); await pg.wait_for_timeout(50)
            await pg.wait_for_timeout(3000)
        else:
            await pg.wait_for_timeout(22000)
        rep = await pg.evaluate('window.pgBericht ? window.pgBericht() : null')
        t0 = min(v[2] for v in reqs.values())
        img = [(round(done[r]['timestamp'] - t0, 2) if r in done else None, round(v[2] - t0, 2), round(done[r]['encodedDataLength'] / 1000) if r in done else None, v[0].split('/')[-1][-34:], fail.get(r)) for r, v in reqs.items() if v[1] == 'Image']
        print('== %s | %d kB/s | Scroll ab %s s | %s | %s' % (VAR, KB, SCROLL or '–', PAGE, DEV))
        print('Bild-Anfragen %d · fertig %d · fehlgeschlagen %d · zusammen %d kB | Fehler: %s' % (len(img), sum(1 for i in img if i[0] is not None), sum(1 for i in img if i[4]), sum(i[2] or 0 for i in img), errs[:3]))
        print('fehlgeschlagen:', [(i[3], i[4]) for i in img if i[4]][:6])
        if rep:
            keep = [l for l in rep.split('\n') if l.startswith(('Galerie', 'Titelbild', 'Zu spät', 'Beim Hereinkommen', 'Fertig geladen', 'More Projects', 'Kleinere Version')) or re.match(r'\s+\d\d\s', l)]
            print('\n'.join(l[:150] for l in keep[:30]))
        await b.close()
asyncio.run(main())

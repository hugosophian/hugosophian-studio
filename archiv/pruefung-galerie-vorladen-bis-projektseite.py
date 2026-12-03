# Galerie-Seiten ohne Eingriff: lädt die Galerie mit der neuen Prüfsumme, läuft sie, gibt es Fehler? Aufruf: galnetz.py <Basis> [klick]
import asyncio, sys
from playwright.async_api import async_playwright
ST = sys.argv[1].rstrip('/'); KLICK = len(sys.argv) > 2
async def one(b, page, W, H, dpr, dev):
    ctx = await b.new_context(viewport={'width': W, 'height': H}, has_touch=dev == 'handy', is_mobile=dev == 'handy', device_scale_factor=dpr)
    pg = await ctx.new_page(); errs = []; js = []; imgs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:160])); pg.on('console', lambda m: errs.append('console: ' + m.text[:160]) if m.type == 'error' and 'ERR_BLOCKED_BY_ORB' not in m.text and 'Failed to load resource' not in m.text else None)
    pg.on('response', lambda r: js.append((r.status, r.url.split('@')[-1][:20] if '@' in r.url else r.url[-40:])) if 'galerie.min.js' in r.url else None)
    pg.on('request', lambda r: imgs.append(r.url) if r.resource_type == 'image' and 'website-files.com' in r.url else None)
    await pg.goto(ST + '/' + page, wait_until='load'); await pg.wait_for_timeout(6000)
    st = await pg.evaluate("(function(){var a=document.querySelectorAll('a.lib-card');return {cards:a.length,warm:typeof window.pgWarm,cv:!!document.querySelector('canvas'),href:a[0]?a[0].href:''}})()")
    line = '%-11s %-5s | galerie.min.js %s | Karten %d · Fläche %s · pgWarm %s | Fehler %s' % (page, dev, js, st['cards'], st['cv'], st['warm'], errs[:3])
    if KLICK:
        n0 = len(imgs); how = ''
        for i in range(st['cards']):
            await pg.evaluate("document.querySelectorAll('a.lib-card')[%d].click()" % i); await pg.wait_for_timeout(350)
            if await pg.evaluate("!!document.querySelector('.is-pv')"): how = 'Karte %d' % i; break
        await pg.wait_for_timeout(7000)
        warmed = await pg.evaluate("(window.pgWarmed||[]).map(function(i){return [i.src,i.naturalWidth]})")
        href = await pg.evaluate("(function(){var c=document.querySelectorAll('a.lib-card')[%d];return c&&c.origin===location.origin?c.href:''})()" % i)
        orig = [u for u in imgs[n0:] if '6a8405b1b45c89314355eedd' in u]
        line += ' | geöffnet: %s → %s | vorgeladen %d, geladen %d | CMS-Originale angefragt %d' % (how, href[-34:], len(warmed), sum(1 for w in warmed if w[1] > 0), len(orig))
        if href and warmed:      # Projektseite öffnen: kommen die vorgeladenen Dateien aus dem Speicher?
            cdp = await ctx.new_cdp_session(pg); await cdp.send('Network.enable'); ids = {}; cached = set(); size = {}
            cdp.on('Network.requestWillBeSent', lambda e: ids.__setitem__(e['requestId'], e['request']['url']))
            cdp.on('Network.requestServedFromCache', lambda e: cached.add(e['requestId']))
            cdp.on('Network.loadingFinished', lambda e: size.__setitem__(e['requestId'], e['encodedDataLength']))
            await pg.goto(href, wait_until='load'); await pg.wait_for_timeout(4000)
            wok = set(w[0] for w in warmed if w[1] > 0)
            hit = set(u for i, u in ids.items() if u in wok and (i in cached or size.get(i, 1) == 0))
            asked = set(u for u in ids.values() if u in wok)
            hero = await pg.evaluate("(function(){var h=document.querySelector('.pg-hero-img');return h?[h.currentSrc,h.complete&&h.naturalWidth>0]:['',false]})()")
            line += ' | Projektseite: %d von %d vorgeladenen gebraucht, davon aus dem Speicher %d (ohne Netz-Anfrage %d) | Titelbild vorgeladen %s' % (len(asked) + len(wok - asked), len(wok), len(hit), len(wok - asked), hero[0] in wok)
    print(line); await ctx.close()
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        for page in (sys.argv[3:] or ['creator', 'singer', 'model-2027']):
            await one(b, page, 393, 729, 3, 'handy'); await one(b, page, 1440, 900, 2, 'pc')
        await b.close()
asyncio.run(main())

# Staging, echtes Netz: ?messen lädt messen.js von jsDelivr; ohne ?messen wird nichts geholt.
import asyncio, sys
from playwright.async_api import async_playwright
ST = 'https://hugo-portfolio-daa8a9.webflow.io/'
PAGES = sys.argv[1:] or ['creator-projects/trash-art-book']
async def run(b, page, W, H, dpr, dev, q):
    ctx = await b.new_context(viewport={'width': W, 'height': H}, has_touch=dev == 'handy', is_mobile=dev == 'handy', device_scale_factor=dpr)
    pg = await ctx.new_page(); errs = []; reqs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:160])); pg.on('request', lambda r: reqs.append(r.url) if 'messen' in r.url.split('?')[0] or 'jsdelivr.net/gh/hugosophian' in r.url else None)
    await pg.goto(ST + page + q, wait_until='load'); await pg.wait_for_timeout(3000)
    Hh = await pg.evaluate('document.documentElement.scrollHeight'); y = 0
    while y < Hh - H: y += int(H * 0.5); await pg.evaluate('window.scrollTo(0,%d)' % y); await pg.wait_for_timeout(120)
    await pg.wait_for_timeout(500)
    rep = await pg.evaluate('window.pgBericht ? window.pgBericht() : null'); pgm = await pg.evaluate('typeof window.pgM')
    bar = await pg.evaluate("(function(){var b=[].filter.call(document.body.children,function(e){return e.textContent.indexOf('MESSEN')===0})[0];return b?b.textContent:null})()")
    await ctx.close(); return rep, pgm, bar, errs, [r for r in reqs if 'messen.js' in r]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        for page in PAGES:
            for W, H, dpr, dev in ((393, 713, 3, 'handy'), (1440, 900, 2, 'pc')):
                for q in ('', '?messen', '?messen=abc1234', '?x=messen'):
                    rep, pgm, bar, errs, reqs = await run(b, page, W, H, dpr, dev, q)
                    late = [l for l in (rep or '').split('\n') if l.startswith('Zu spät')]
                    print(page, dev, repr(q).ljust(18), '| pgM', pgm, '| messen.js geholt:', [r.split('@')[1][:12] for r in reqs], '| Bericht', len(rep or ''), late, '| Fehler', errs[:2])
                    if q == '?messen': print('   Anzeige:', (bar or '').replace('\n', ' | ')[:240])
        await b.close()
asyncio.run(main())

import asyncio, sys
from playwright.async_api import async_playwright
PAGE = sys.argv[1]; DEV = sys.argv[2] if len(sys.argv) > 2 else 'pc'
ST = 'https://hugo-portfolio-daa8a9.webflow.io'
ALT = open('/home/claude/aktest/par/kopf-neu6.txt', encoding='utf-8').read(); NEU = open('/home/claude/aktest/par/kopf-neu7-vorlage.txt', encoding='utf-8').read().replace('@@MV@@', 'lokal')
async def run(b, variant):
    W, H, dpr = (393, 729, 3) if DEV == 'handy' else (1440, 900, 2)
    ctx = await b.new_context(viewport={'width': W, 'height': H}, has_touch=DEV == 'handy', is_mobile=DEV == 'handy', device_scale_factor=dpr)
    pg = await ctx.new_page(); out = []
    pg.on('response', lambda r: out.append((r.status, int(r.headers.get('content-length', 0)) // 1000, r.url.split('/')[-1][-52:], '6a8405b1' in r.url)) if r.request.resource_type == 'image' and 'website-files.com' in r.url else None)
    pg.on('requestfailed', lambda r: out.append(('FAIL', 0, r.url.split('/')[-1][-52:], '6a8405b1' in r.url)) if r.resource_type == 'image' else None)
    async def handle(route):
        r = await route.fetch(); body = await r.text()
        await route.fulfill(response=r, body=body.replace(ALT, NEU) if variant == 'neu' else body)
    url = ST + '/' + PAGE
    await pg.route(lambda u: u.split('?')[0].rstrip('/') == url, handle)
    await pg.goto(url, wait_until='load'); await pg.wait_for_timeout(2500)
    Hh = await pg.evaluate('document.documentElement.scrollHeight'); y = 0
    while y < Hh: y += 500; await pg.evaluate('window.scrollTo(0,%d)' % y); await pg.wait_for_timeout(100)
    await pg.wait_for_timeout(2500); await ctx.close(); return out
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        for v in ('alt', 'neu'):
            o = await run(b, v); print('==', v, PAGE, DEV, '| Summe kB', sum(x[1] for x in o if x[0] == 200))
            for x in o: print('   ', x[0], str(x[1]).rjust(5), 'CMS ' if x[3] else 'Asset', x[2])
        await b.close()
asyncio.run(main())

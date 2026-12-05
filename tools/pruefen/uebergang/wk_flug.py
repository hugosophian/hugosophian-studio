# Hinflug in WebKit (Motor von Safari) auf dem veröffentlichten Staging, mit Mess-Anzeige: Wie lang sind die Hänger je Projekt?
# Aufruf: wk_flug.py <projekt-teil> [halten] [chrome] [n=3]
import asyncio, io, os, sys, json, re
from playwright.async_api import async_playwright
S = 'https://hugo-portfolio-daa8a9.webflow.io'; PJ = sys.argv[1]; HALT = 'halten' in sys.argv; CH = 'chrome' in sys.argv
N = int(([a[2:] for a in sys.argv if a.startswith('n=')] or ['3'])[0])
WRAP = io.open('/home/claude/hugosophian-studio/vt-halten.min.js', encoding='utf-8').read()
async def lauf(p):
    b = await (p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--ignore-certificate-errors'], proxy={'server': os.environ['HTTPS_PROXY']}) if CH else p.webkit.launch(proxy={'server': os.environ['HTTPS_PROXY']}))
    ctx = await b.new_context(viewport={'width': 393, 'height': 729}, device_scale_factor=2, has_touch=True, is_mobile=True, ignore_https_errors=True); pg = await ctx.new_page()
    if HALT:   # Versuch «Halten» vorn in den Head der Projektseite legen; immer an (Zähler vorab auf gerade Zahl)
        async def doc(route):
            if route.request.resource_type != 'document' or '-projects/' not in route.request.url: await route.continue_(); return
            r = await route.fetch(); h = await r.text(); await route.fulfill(response=r, body=h.replace('<head>', '<head><script>try{sessionStorage.setItem("hs-halt",0)}catch(e){}</script><script>' + WRAP + '</script>', 1))
        await ctx.route(re.compile(re.escape(S) + r'/.*'), doc)
    await pg.goto(S + '/creator?flugmessen', wait_until='domcontentloaded', timeout=90000); await pg.wait_for_timeout(8000)
    await pg.evaluate("(function(s){var a=document.querySelector('a.lib-card[href*=\"'+s+'\"]');a.focus()})('%s')" % PJ); await pg.wait_for_timeout(900); await pg.keyboard.press('Enter'); await pg.wait_for_timeout(2600)
    go = await pg.evaluate("(function(){var a=document.querySelector('.lib-pv-go');var r=a.getBoundingClientRect();return {x:r.left+r.width/2,y:r.top+r.height/2,offen:document.querySelector('[data-lib]').classList.contains('is-pv')}})()")
    await pg.touchscreen.tap(go['x'], go['y']); await pg.wait_for_timeout(4500)
    z = json.loads(await pg.evaluate("sessionStorage.getItem('hs-mess')||'[]'")); h = await pg.evaluate("window.hsHalt")
    print('  ', [x for x in z if x.startswith('PRO')][-1:], '| hsHalt', h, '| Kacheln', await pg.evaluate("document.querySelectorAll('.pg-item').length"), '| angeordnet', await pg.evaluate("!!document.querySelector('.pg-list.is-placed')"))
    await b.close()
async def main():
    async with async_playwright() as p:
        print('Chrome' if CH else 'WebKit', PJ, 'HALTEN' if HALT else 'wie bisher')
        for i in range(N): await lauf(p)
asyncio.run(main())

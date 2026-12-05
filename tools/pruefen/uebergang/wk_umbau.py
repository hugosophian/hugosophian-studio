# Umbau auf der echten Projektseite in WebKit (lokales vt-zurueck.min.js an Stelle des registrierten): passiert er, stimmt die Grösse, Fehler?
import asyncio, io, os, re, sys, json
from playwright.async_api import async_playwright
S = 'https://hugo-portfolio-daa8a9.webflow.io'; REPO = '/home/claude/hugosophian-studio/'; LOKAL = 'lokal' in sys.argv
async def main():
    async with async_playwright() as p:
        b = await p.webkit.launch(proxy={'server': os.environ['HTTPS_PROXY']})
        for PJ in ('kuota', 'club-celio'):
            ctx = await b.new_context(viewport={'width': 393, 'height': 729}, device_scale_factor=2, has_touch=True, is_mobile=True, ignore_https_errors=True); pg = await ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:140]))
            if LOKAL:
                js = io.open(REPO + 'vt-zurueck.min.js', encoding='utf-8').read()
                async def doc(route):
                    if route.request.resource_type != 'document': await route.continue_(); return
                    r = await route.fetch(); h = await r.text()
                    await route.fulfill(response=r, body=re.sub(r'<script[^>]*src="[^"]*seitenuebergaengezurueck[^"]*"[^>]*></script>', '', h).replace('<head>', '<head><script>' + js + '</script>', 1))
                await ctx.route(re.compile(re.escape(S) + r'/.*'), doc)
            await pg.goto(S + '/creator?flugmessen', wait_until='domcontentloaded', timeout=90000); await pg.wait_for_timeout(8000)
            await pg.evaluate("(function(s){var a=document.querySelector('a.lib-card[href*=\"'+s+'\"]');a.focus()})('%s')" % PJ); await pg.wait_for_timeout(900); await pg.keyboard.press('Enter'); await pg.wait_for_timeout(2600)
            go = await pg.evaluate("(function(){var a=document.querySelector('.lib-pv-go');var r=a.getBoundingClientRect();return {x:r.left+r.width/2,y:r.top+r.height/2}})()")
            await pg.touchscreen.tap(go['x'], go['y']); await pg.wait_for_timeout(6000)
            st = await pg.evaluate("(function(){var m=document.querySelector('.pg-hero-media'),q=m.querySelector('img'),a=q.getBoundingClientRect(),b=m.getBoundingClientRect(),r=q.naturalWidth/q.naturalHeight,sw=Math.max(b.width,1.16*b.height*r);return {bild:[Math.round(a.left),Math.round(a.top),Math.round(a.width),Math.round(a.height)],erwartet:[Math.round(sw),Math.round(sw/r)],kasten:[Math.round(b.width),Math.round(b.height)],grund:getComputedStyle(m).backgroundColor+' '+getComputedStyle(m).backgroundImage.slice(0,12),el:window.hsVT&&window.hsVT.el&&window.hsVT.el.tagName,mess:JSON.parse(sessionStorage.getItem('hs-mess')||'[]').slice(-1)}})()")
            print('WebKit', PJ, json.dumps(st, ensure_ascii=False), '| Fehler:', errs or 'keine')
            await ctx.close()
        await b.close()
asyncio.run(main())

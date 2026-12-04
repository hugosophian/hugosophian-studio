import asyncio
from playwright.async_api import async_playwright
ST = """(function(){var p=document.querySelector('.lib-pv-panel'),w=document.querySelector('.gx-pv-scroll'),b=document.querySelector('.lib-pv .hs-sbar'),t=document.querySelector('.lib-pv-text');function r(e){if(!e)return null;var q=e.getBoundingClientRect();return [Math.round(q.left),Math.round(q.top),Math.round(q.width),Math.round(q.height)]}
 var m=document.querySelector('.lib-pv-media img');return {name:document.querySelector('.lib-pv-name').textContent,text:[Math.round(t.scrollTop),t.scrollHeight,t.clientHeight],huelle:!!w,unten:w?w.style.getPropertyValue('--pv-fade'):null,bild:r(m),datei:m?m.naturalWidth:0,link:r(document.querySelector('.lib-pv-open')),leiste:b?b.className:null,flaecheScroll:[p.scrollTop,p.scrollHeight,p.clientHeight]}})()"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        for devn, W, H, mob, dpr in (('Handy', 393, 729, True, 3), ('Computer', 1440, 900, False, 2)):
            ctx = await b.new_context(viewport={'width': W, 'height': H}, has_touch=mob, is_mobile=mob, device_scale_factor=dpr)
            pg = await ctx.new_page(); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)[:150]))
            await pg.goto('https://hugo-portfolio-daa8a9.webflow.io/creator', wait_until='domcontentloaded', timeout=60000); await pg.wait_for_timeout(9000)
            v = await pg.evaluate("(document.documentElement.innerHTML.match(/V='([0-9a-f]{7})[0-9a-f]{33}',F='galerie.min.js'/)||[])[1]")
            res = []
            for gy in (.42, .3, .6, .2, .5, .12, .68):
                for gx in (.5, .25, .75, .1, .9):
                    if mob: await pg.touchscreen.tap(W * gx, H * gy)
                    else: await pg.mouse.click(W * gx, H * gy)
                    await pg.wait_for_timeout(1800)
                    if await pg.evaluate("!!document.querySelector('[data-lib]') && document.querySelector('[data-lib]').classList.contains('is-pv')"):
                        st = await pg.evaluate(ST); res.append(st)
                        await pg.evaluate("document.querySelector('.lib-pv').click()"); await pg.wait_for_timeout(1500)
                    if len(res) >= 3: break
                if len(res) >= 3: break
            print(devn, 'Staging lädt', v, '| Fehler', errs[:2])
            for st in res: print('   ', st)
            await ctx.close()
        await b.close()
asyncio.run(main())

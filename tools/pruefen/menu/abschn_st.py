import asyncio
from playwright.async_api import async_playwright
BASE='https://hugo-portfolio-daa8a9.webflow.io'
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        for devn, W, H, mob, dpr in (('Handy', 393, 729, True, 3), ('Computer', 1440, 900, False, 2)):
            ctx = await b.new_context(viewport={'width': W, 'height': H}, has_touch=mob, is_mobile=mob, device_scale_factor=dpr)
            pg = await ctx.new_page(); await pg.goto(BASE + '/mechanic', wait_until='load'); await pg.wait_for_timeout(3000)
            ls = await pg.evaluate("[].map.call(document.querySelectorAll('.menu-panel a[href]'),function(a,i){return [i,a.textContent.trim(),a.getAttribute('href')]}).filter(function(x){return x[2].charAt(0)==='#'})")
            res = []
            for i, txt, h in ls:
                await pg.evaluate('window.scrollTo(0,0)'); await pg.wait_for_timeout(400)
                await pg.evaluate("document.querySelector('[data-menu-open]').click()"); await pg.wait_for_timeout(900)
                await pg.evaluate("document.querySelectorAll('.menu-panel a[href]')[%d].click()" % i); await pg.wait_for_timeout(2800)
                r = await pg.evaluate("(function(){var t=document.getElementById(%r);return [Math.round(scrollY),t?Math.round(t.getBoundingClientRect().top):null,document.documentElement.classList.contains('menu-open')]})()" % h[1:])
                res.append('«%s» %s px' % (txt, r[1]) + (' MENÜ OFFEN' if r[2] else ''))
            print(devn, 'Staging /mechanic, Abschnitt nach dem Tippen so weit vom oberen Rand:', ' · '.join(res), flush=True)
            await ctx.close()
        await b.close()
asyncio.run(main())

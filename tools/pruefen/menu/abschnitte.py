import asyncio, sys, json
from playwright.async_api import async_playwright
BASE = sys.argv[1]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        for devn, W, H, mob, dpr in (('Handy', 393, 729, True, 3), ('Computer', 1440, 900, False, 2)):
            ctx = await b.new_context(viewport={'width': W, 'height': H}, has_touch=mob, is_mobile=mob, device_scale_factor=dpr)
            pg = await ctx.new_page(); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)[:120]))
            await pg.goto(BASE + '/mechanic', wait_until='load'); await pg.wait_for_timeout(3000)
            links = await pg.evaluate("""[].map.call(document.querySelectorAll('.menu-panel a, .menu-panel button, .menu-panel [role=button]'),function(a,i){var h=a.getAttribute('href'),id=h&&h.indexOf('#')>-1?h.split('#')[1]:'';var t=id?document.getElementById(id):null;return {i:i,tag:a.tagName,txt:a.textContent.trim().slice(0,24),href:h,cls:(a.className+'').slice(0,40),data:[].map.call(a.attributes,function(x){return x.name}).filter(function(n){return n.indexOf('data-')===0}).join(','),ziel:t?Math.round(t.getBoundingClientRect().top+scrollY):null}})""")
            if devn == 'Handy':
                for l in links: print('  ', l)
                print('   Abschnitte mit id:', await pg.evaluate("[].map.call(document.querySelectorAll('section[id], div[id]'),function(e){return e.id+'@'+Math.round(e.getBoundingClientRect().top+scrollY)}).filter(function(s){return !/^w-/.test(s)}).slice(0,30)"))
            for l in links:
                if not l['href'] or '#' not in l['href'] or l['href'].startswith('http') and 'mechanic' not in l['href']: continue
                await pg.evaluate('window.scrollTo(0,0)'); await pg.wait_for_timeout(300)
                await pg.evaluate("document.querySelector('[data-menu-open]').click()"); await pg.wait_for_timeout(900)
                await pg.evaluate("document.querySelectorAll('.menu-panel a, .menu-panel button, .menu-panel [role=button]')[%d].click()" % l['i']); await pg.wait_for_timeout(2600)
                y = await pg.evaluate('Math.round(scrollY)'); op = await pg.evaluate("document.documentElement.classList.contains('menu-open')")
                print('%-8s «%s» href=%s Ziel bei %s → gescrollt auf %s, Menü offen %s, Adresse %s' % (devn, l['txt'], l['href'], l['ziel'], y, op, pg.url.replace(BASE, '')), flush=True)
            print(devn, 'Fehler:', errs[:3])
            await ctx.close()
        await b.close()
asyncio.run(main())

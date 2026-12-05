# ZIEHEN IN DER GALERIE (5.12.2026): Bildtakt, während ein Finger die Galerie 3 s lang zieht. Einmal nach frischem Laden, einmal nach der Ankunft
# über die Startseite (Tipp auf den Bereich, «Galerie öffnen», Fernseher, Knall), wie in Hugos Aufnahmen 20:44 und 20:50.
# Der Test-Chrome rechnet ohne Grafikkarte: Die Zahlen sind kein iPhone-Wert, aber beide Wege müssen gleich schnell sein.
# Aufruf: ziehen.py <staging|lokal> [webkit]
import asyncio, os, sys
from playwright.async_api import async_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import stand
A = sys.argv[1]; WK = 'webkit' in sys.argv
TAKT = """(function(){window.__t=[];var l=0;(function f(t){if(l)window.__t.push(t-l);l=t;window.__f=requestAnimationFrame(f)})(0);return 1})()"""
LESEN = """(function(){cancelAnimationFrame(window.__f);var a=window.__t.slice().sort(function(x,y){return x-y}),n=a.length,h=document.querySelector('.gx-hint'),c=h&&h.querySelector('canvas');
return {bilder:n,median:Math.round(a[n>>1]||0),p95:Math.round(a[Math.floor(n*.95)]||0),laengster:Math.round(a[n-1]||0),ueber50:a.filter(function(x){return x>50}).length,hinweisHoehe:h?Math.round(h.getBoundingClientRect().height):null,hinweisFlaeche:c?c.width+'x'+c.height:null}})()"""
async def ziehen(pg):
    cdp = await pg.context.new_cdp_session(pg) if not WK else None
    await pg.evaluate(TAKT)
    if cdp:
        await cdp.send('Input.dispatchTouchEvent', {'type': 'touchStart', 'touchPoints': [{'x': 200, 'y': 420}]})
        for i in range(180):   # 3 s, alle 16 ms ein Schritt, in einer Acht über die Fläche
            import math
            x = 200 + 120 * math.sin(i / 28.0); y = 420 + 160 * math.sin(i / 14.0)
            await cdp.send('Input.dispatchTouchEvent', {'type': 'touchMove', 'touchPoints': [{'x': x, 'y': y}]}); await asyncio.sleep(0.016)
        await cdp.send('Input.dispatchTouchEvent', {'type': 'touchEnd', 'touchPoints': []})
    else: await pg.wait_for_timeout(3000)
    return await pg.evaluate(LESEN)
async def main():
    async with async_playwright() as p:
        b = await stand.browser(p, WK)
        for weg in ('frisch geladen', 'über die Startseite'):
            ctx = await stand.kontext(b, 'handy', echt=A != 'lokal', webkit=WK)
            if weg == 'frisch geladen': pg = await stand.seite_auf(ctx, '/creator', stand.STAGING, 9000)
            else:
                pg = await stand.seite_auf(ctx, '/?start=creator', stand.STAGING, 8000)
                await pg.locator('[data-hp] .hp-stage').first.tap(); await pg.wait_for_timeout(2500)
                await pg.locator('.hp-info-btns a.hp-info-go').first.tap(); await pg.wait_for_timeout(9000)
            r = await ziehen(pg)
            print('%-20s %s' % (weg, r)); await ctx.close()
        await b.close()
asyncio.run(main())

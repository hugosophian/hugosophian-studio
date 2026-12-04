# MenueWeich 1.15.0: Abläufe rund um den Zoom. Aufruf: zoom_ablauf.py <Basis> [lokal|echt]
#   1 Abschnitts-Knöpfe auf /mechanic: Menü zu, Zoom zurück, Abschnitt oben
#   2 Link auf eine andere Seite: Seitenwechsel erst, wenn Unschärfe und Zoom zurück sind (Wartezeit = --menu-bg-dur)
#   3 Schnell zu und wieder auf: Endzustand stimmt
#   4 Bildschirm dreht sich bei offenem Menü: Schleier deckt wieder alles
#   5 Öffnen mit der Tastatur (Enter), Schliessen mit Esc
import asyncio, re, sys, os
from playwright.async_api import async_playwright
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
BASE = sys.argv[1]; LOCAL = len(sys.argv) > 2 and sys.argv[2] == 'lokal'
MIN = open(os.path.join(REPO, 'menue-weich.min.js'), encoding='utf-8').read()
ALT = open(os.path.join(REPO, 'archiv', 'website-footer-2026-12-04-menue-zoom-vorher.html'), encoding='utf-8').read().rstrip('\n')
NEU = open(os.environ.get('FOOTER_NEU', os.path.join(REPO, 'archiv', 'website-footer-2026-12-04-menue-zoom-nachher.html')), encoding='utf-8').read().rstrip('\n') if LOCAL else ''
ST = """(function(){var R=document.documentElement,b=document.body,c=getComputedStyle(b),v=document.querySelector('.mw-veil'),r=v.getBoundingClientRect();
 return {open:R.classList.contains('menu-open'),sc:Math.round(b.getBoundingClientRect().width*1000/b.offsetWidth)/1000,fil:c.filter,op:+(+getComputedStyle(v).opacity).toFixed(2),v:[Math.round(r.left),Math.round(r.top),Math.round(r.width),Math.round(r.height)],iw:innerWidth,ih:innerHeight,y:Math.round(scrollY),sh:R.scrollHeight,ms:+getComputedStyle(R).getPropertyValue('--menu-scale')}})()"""
async def page(b, W, H, mob, dpr, path, wait=3000):
    ctx = await b.new_context(viewport={'width': W, 'height': H}, has_touch=mob, is_mobile=mob, device_scale_factor=dpr)
    pg = await ctx.new_page(); pg.errs = []
    pg.on('pageerror', lambda e: pg.errs.append(str(e)[:120]))
    if LOCAL:
        async def js(route): await route.fulfill(status=200, content_type='application/javascript', body=MIN)
        await pg.route(re.compile(r'menueweich-'), js)
        async def doc(route):
            if route.request.resource_type != 'document': return await route.continue_()
            r = await route.fetch(); t = await r.text(); await route.fulfill(response=r, body=t.replace(ALT, NEU))
        await pg.route(re.compile(re.escape(BASE)), doc)
    await pg.goto(BASE + path, wait_until='load'); await pg.wait_for_timeout(wait)
    return ctx, pg
OPEN = "document.querySelector('[data-menu-open]').click()"; CLOSE = "document.querySelector('[data-menu-close]').click()"
async def main():
    ok = True
    async with async_playwright() as p:
        kw = {}; px = os.environ.get('HTTPS_PROXY')
        if px: kw['proxy'] = {'server': px}
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--ignore-certificate-errors'], **kw)
        for devn, W, H, mob, dpr in (('Handy', 393, 729, True, 3), ('Computer', 1440, 900, False, 2)):
            # 1 Abschnitts-Knöpfe
            ctx, pg = await page(b, W, H, mob, dpr, '/mechanic')
            ls = await pg.evaluate("[].map.call(document.querySelectorAll('.menu-panel a[href]'),function(a,i){return [i,a.textContent.trim(),a.getAttribute('href')]}).filter(function(x){return x[2].charAt(0)==='#'})")
            res = []; good = len(ls) > 0
            for i, txt, h in ls:
                await pg.evaluate('window.scrollTo(0,0)'); await pg.wait_for_timeout(400)
                await pg.evaluate(OPEN); await pg.wait_for_timeout(900)
                await pg.evaluate("document.querySelectorAll('.menu-panel a[href]')[%d].click()" % i); await pg.wait_for_timeout(300); m = await pg.evaluate(ST); await pg.wait_for_timeout(3300)
                r = await pg.evaluate("(function(){var t=document.getElementById(%r);return t?Math.round(t.getBoundingClientRect().top):null})()" % h[1:]); s = await pg.evaluate(ST)
                atend = s['y'] + s['ih'] >= s['sh'] - 2   # letzter Abschnitt: die Seite ist zu Ende, weiter geht es nicht
                fine = r is not None and (abs(r) <= 2 or (atend and r > 0)) and not s['open'] and s['sc'] == 1 and s['op'] == 0 and s['v'][3] == 0 and m['y'] == 0   # m: 0,3 s nach dem Tippen steht die Seite noch
                good = good and fine; res.append('«%s» %s px%s' % (txt, r, '' if fine else ' FEHLT ' + str(s)))
            print('%-8s 1 Abschnitts-Knöpfe: %s | %s | %s' % (devn, 'OK' if good else 'FEHLT', ' · '.join(res), pg.errs or 'keine Fehler'), flush=True); ok = ok and good and not pg.errs
            await ctx.close()
            # 2 Link auf andere Seite: wann beginnt der Wechsel, und wie weit sind Zoom und Schleier dann zurück
            ctx, pg = await page(b, W, H, mob, dpr, '/mechanic')
            link = await pg.evaluate("(function(){var a=[].filter.call(document.querySelectorAll('.menu-panel a[href]'),function(a){try{var u=new URL(a.href,location.href);return u.origin===location.origin&&!a.target&&u.pathname.replace(/\\/$/,'')!==location.pathname.replace(/\\/$/,'')&&u.pathname!=='/'}catch(e){return false}})[0];if(!a)return null;a.setAttribute('data-t','1');return [a.textContent.trim(),a.getAttribute('href')]})()")
            if link:
                await pg.evaluate(OPEN); await pg.wait_for_timeout(1000)
                await pg.evaluate("""(function(){window.__t0=0;var b=document.body;addEventListener('beforeunload',function(){try{sessionStorage.setItem('mwT',JSON.stringify([Math.round(performance.now()-window.__t0),Math.round(b.getBoundingClientRect().width*1000/b.offsetWidth)/1000,getComputedStyle(document.querySelector('.mw-veil')).opacity]))}catch(e){}});window.__t0=performance.now();document.querySelector('[data-t]').click()})()""")
                try: await pg.wait_for_url(re.compile(re.escape(link[1].split('#')[0])), timeout=8000)
                except Exception: pass
                await pg.wait_for_timeout(600)
                t = await pg.evaluate("(function(){try{return JSON.parse(sessionStorage.getItem('mwT'))}catch(e){return null}})()")
                good = bool(t) and 620 <= t[0] <= 800 and t[1] <= 1.003 and float(t[2]) <= 0.05   # beforeunload = der Augenblick, in dem der Wechsel beginnt (im Test-Chrome startet der Übergang am Computer bis 60 ms nach dem Klick)
                print('%-8s 2 Link «%s» → %s: %s | Wechsel beginnt nach %s ms, Zoom dann %s, Schleier %s | jetzt %s' % (devn, link[0], link[1], 'OK' if good else 'FEHLT', t and t[0], t and t[1], t and t[2], pg.url.replace(BASE, '')), flush=True); ok = ok and good
            else: print(devn, '2 kein passender Link im Menü von /mechanic', flush=True)
            await ctx.close()
            # 3 Schnell zu und wieder auf
            ctx, pg = await page(b, W, H, mob, dpr, '/mechanic')
            await pg.evaluate('window.scrollTo(0,900)'); await pg.wait_for_timeout(700)
            await pg.evaluate(OPEN); await pg.wait_for_timeout(900); await pg.evaluate(CLOSE); await pg.wait_for_timeout(200); mid = await pg.evaluate(ST)
            # Sprung beim Wieder-Öffnen: Lage des body direkt vor und direkt nach dem Klick (gleicher Augenblick, also ohne Bewegung dazwischen)
            jump = await pg.evaluate("(function(){var b=document.body,a=b.getBoundingClientRect();document.querySelector('[data-menu-open]').click();var c=b.getBoundingClientRect();return [Math.round((c.left-a.left)*10)/10,Math.round((c.top-a.top)*10)/10]})()")
            await pg.wait_for_timeout(1100); o = await pg.evaluate(ST)
            await pg.wait_for_timeout(900); o2 = await pg.evaluate(ST)   # der Zeitgeber vom ersten Schliessen darf den Schleier nicht mehr einklappen
            await pg.evaluate(CLOSE); await pg.wait_for_timeout(1100); c = await pg.evaluate(ST)
            good = o['open'] and abs(o['sc'] - o['ms']) < 0.002 and o['op'] == 1 and o['v'][3] >= o['ih'] and o2['v'] == o['v'] and o2['op'] == 1 and not c['open'] and c['sc'] == 1 and c['v'][3] == 0 and c['y'] == 900 and not pg.errs and abs(jump[0]) <= (3 if mob else 1) and abs(jump[1]) <= (3 if mob else 1)   # Handy: der Test-Chrome meldet innerWidth grösser, solange die Seite vergrössert ist (Rest 1 bis 2 px); ohne die z-Korrektur im Footer waren es 18 px
            print('%-8s 3 Schnell zu und wieder auf: %s | unterwegs Zoom %s, Schleier %s, Sprung beim Wieder-Öffnen %s px | wieder offen Zoom %s (soll %s), Schleier %s %s, 0,9 s später %s | zu: Zoom %s, Schleier-Höhe %s, gescrollt %s' % (devn, 'OK' if good else 'FEHLT', mid['sc'], mid['op'], jump, o['sc'], o['ms'], o['op'], o['v'], o2['v'], c['sc'], c['v'][3], c['y']), flush=True); ok = ok and good
            await ctx.close()
            # 4 Drehen / Fenstergrösse bei offenem Menü
            ctx, pg = await page(b, W, H, mob, dpr, '/mechanic')
            await pg.evaluate('window.scrollTo(0,900)'); await pg.wait_for_timeout(700)
            await pg.evaluate(OPEN); await pg.wait_for_timeout(1000)
            await pg.set_viewport_size({'width': H, 'height': W} if mob else {'width': 1100, 'height': 700}); await pg.wait_for_timeout(900); o = await pg.evaluate(ST)
            cw = await pg.evaluate('document.documentElement.clientWidth')   # Breite des Bildschirms (innerWidth meldet der Test-Chrome am Handy grösser, solange die Seite vergrössert ist)
            good = o['open'] and o['v'][0] <= 0 and o['v'][0] + o['v'][2] >= cw and o['v'][1] <= 0 and o['v'][1] + o['v'][3] >= (W if mob else 700) and o['op'] == 1
            await pg.evaluate(CLOSE); await pg.wait_for_timeout(1100); c = await pg.evaluate(ST); good = good and c['sc'] == 1 and c['v'][3] == 0 and not pg.errs
            print('%-8s 4 Bildschirm gedreht/verkleinert bei offenem Menü: %s | Bildschirm %sx%s, Schleier %s, Zoom %s | danach zu: Zoom %s' % (devn, 'OK' if good else 'FEHLT', o['iw'], o['ih'], o['v'], o['sc'], c['sc']), flush=True); ok = ok and good
            await ctx.close()
            # 5 Tastatur
            ctx, pg = await page(b, W, H, mob, dpr, '/mechanic')
            await pg.evaluate("document.querySelector('[data-menu-open]').focus()"); await pg.keyboard.press('Enter'); await pg.wait_for_timeout(1000); o = await pg.evaluate(ST)
            foc = await pg.evaluate("!!document.activeElement.closest('.menu-panel')")
            await pg.keyboard.press('Escape'); await pg.wait_for_timeout(1100); c = await pg.evaluate(ST)
            good = o['open'] and abs(o['sc'] - o['ms']) < 0.002 and o['op'] == 1 and foc and not c['open'] and c['sc'] == 1 and c['v'][3] == 0 and not pg.errs
            print('%-8s 5 Tastatur (Enter öffnet, Esc schliesst): %s | offen Zoom %s, Fokus im Menü %s | zu Zoom %s' % (devn, 'OK' if good else 'FEHLT', o['sc'], foc, c['sc']), flush=True); ok = ok and good
            await ctx.close()
        await b.close()
    print('ALLES OK' if ok else 'NICHT ALLES OK')
asyncio.run(main())

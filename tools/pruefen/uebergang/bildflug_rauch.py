# Rauchtest zum neuen Bildflug (lokaler Stand über Staging): früher Tipp (Foto fliegt noch in die Vorschau), Schliessen, Escape im Flug, Doppeltipp
import asyncio, io, os, sys, re, json, hashlib, base64
from playwright.async_api import async_playwright
S = 'https://hugo-portfolio-daa8a9.webflow.io'; REPO = '/home/claude/hugosophian-studio/'
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--ignore-certificate-errors', '--enable-features=BackForwardCache'], ignore_default_args=['--disable-back-forward-cache'], proxy={'server': os.environ['HTTPS_PROXY']})
        js = io.open(REPO + 'galerie.min.js', encoding='utf-8').read(); sri = 'sha384-' + base64.b64encode(hashlib.sha384(js.encode('utf-8')).digest()).decode()
        async def neu():
            ctx = await b.new_context(viewport={'width': 393, 'height': 729}, device_scale_factor=2, has_touch=True, is_mobile=True); pg = await ctx.new_page(); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
            async def doc(route):
                if route.request.resource_type != 'document': await route.continue_(); return
                r = await route.fetch(); h = await r.text()
                for n in ('seitenuebergaengezurueck', 'uebergangmessenstaging'): h = re.sub(r'<script[^>]*src="[^"]*' + n + r'[^"]*"[^>]*></script>', '', h)
                for n in ('vt-zurueck.min.js', 'vt-messen.min.js'): h = h.replace('<head>', '<head><script>' + io.open(REPO + n, encoding='utf-8').read() + '</script>', 1)
                k = h.find("F='galerie.min.js'")
                if k > -1: m = re.search(r"I='(sha384-[^']+)'", h[k:k + 300]); h = h.replace(m.group(1), sri)
                await route.fulfill(response=r, body=h)
            await ctx.route(re.compile(re.escape(S) + r'/.*'), doc)
            async def gj(route): await route.fulfill(status=200, content_type='application/javascript', headers={'access-control-allow-origin': '*'}, body=js)
            await ctx.route(re.compile(r'galerie\.min\.js'), gj)
            await pg.goto(S + '/creator?flugmessen', wait_until='domcontentloaded', timeout=90000); await pg.wait_for_timeout(7500)
            return ctx, pg, errs
        ST = "(function(){var i=document.querySelector('.lib-pv-media img');return {seite:location.pathname,pv:!!document.querySelector('[data-lib].is-pv'),pvIn:!!document.querySelector('[data-lib].is-pv-in'),kasten:!!document.querySelector('.gx-flug'),weiss:!!document.querySelector('.gx-flug-weiss'),versteckt:i?i.classList.contains('is-flug'):null,wartet:i?i.classList.contains('is-wait'):null}})()"
        async def auf(pg, warte):
            await pg.evaluate("document.querySelector('a.lib-card[href*=\"kuota\"]').focus()"); await pg.wait_for_timeout(600); await pg.keyboard.press('Enter'); await pg.wait_for_timeout(warte)
            return await pg.evaluate("(function(){var a=document.querySelector('.lib-pv-go'),r=a.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]})()")
        # 1. früher Tipp: 650 ms nach dem Öffnen (Foto fliegt noch in die Vorschau, is-wait)
        ctx, pg, errs = await neu(); xy = await auf(pg, 650)
        print('1. früher Tipp, Stand davor:', await pg.evaluate(ST)); await pg.touchscreen.tap(*xy); await pg.wait_for_timeout(150)
        try: print('   150 ms danach:', await pg.evaluate(ST))
        except Exception as e: print('   150 ms danach: Seite wechselt schon')
        await pg.wait_for_url(re.compile('-projects/'), timeout=30000); await pg.wait_for_timeout(2500)
        print('   Projektseite:', await pg.evaluate("({k:document.documentElement.className.split(' ').filter(function(c){return /^hs-/.test(c)}).join(' '),vt:window.hsVT})"))
        await pg.go_back(wait_until='commit'); await pg.wait_for_timeout(2500); print('   zurück:', await pg.evaluate(ST), '| Mess:', json.loads(await pg.evaluate("sessionStorage.getItem('hs-mess')"))[-2:], '| Fehler:', errs or 'keine'); await ctx.close()
        # 2. Vorschau schliessen mit Escape und über den Knopf
        ctx, pg, errs = await neu(); xy = await auf(pg, 2400); await pg.keyboard.press('Escape'); await pg.wait_for_timeout(1500); print('2. nach Escape:', await pg.evaluate(ST))
        xy = await auf(pg, 2400); await pg.evaluate("document.querySelector('.lib-pv-close').click()"); await pg.wait_for_timeout(1500); print('   nach Schliessen-Knopf:', await pg.evaluate(ST), '| Fehler:', errs or 'keine')
        # 3. Escape und zweiter Tipp während des Flugs
        xy = await auf(pg, 2400); await pg.touchscreen.tap(*xy); await pg.wait_for_timeout(250); await pg.keyboard.press('Escape'); await pg.touchscreen.tap(*xy); await pg.wait_for_timeout(200)
        try: print('3. im Flug nach Escape und zweitem Tipp:', await pg.evaluate(ST), 'Kästen:', await pg.evaluate("document.querySelectorAll('.gx-flug').length"))
        except Exception as e: print('3.', str(e)[:80])
        await pg.wait_for_url(re.compile('-projects/'), timeout=30000); await pg.wait_for_timeout(2000); await pg.go_back(wait_until='commit'); await pg.wait_for_timeout(2500)
        print('   zurück:', await pg.evaluate(ST))
        # 4. gleich noch einmal hin und zurück (zweiter Flug aus derselben Vorschau)
        xy = await pg.evaluate("(function(){var a=document.querySelector('.lib-pv-go'),r=a.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]})()")
        await pg.touchscreen.tap(*xy); await pg.wait_for_url(re.compile('-projects/'), timeout=30000); await pg.wait_for_timeout(2000); await pg.go_back(wait_until='commit'); await pg.wait_for_timeout(2500)
        print('4. zweite Runde, zurück:', await pg.evaluate(ST)); await pg.keyboard.press('Escape'); await pg.wait_for_timeout(1500); print('   danach Escape:', await pg.evaluate(ST), '| Mess:', json.loads(await pg.evaluate("sessionStorage.getItem('hs-mess')"))[-4:], '| Fehler:', errs or 'keine')
        await b.close()
asyncio.run(main())

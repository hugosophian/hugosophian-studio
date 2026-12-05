# BILDFLUG auf der Galerie-Seite (galerie.js «BILDFLUG», seit 5.12.2026, 13:45): hin, Übergabe an die Projektseite, zurück.
# Aufruf: bildflug.py <Basis> [lokal] [pc] [wk] [ruhig] [projekt=kuota] [rate=0.25] [seite=/creator] [halt=1500]
#   lokal  = galerie.min.js, vt-zurueck.min.js und vt-messen.min.js aus dem Repo über die Seiten der Basis legen (vor dem Veröffentlichen)
#   pc     = Computer 1440×900, sonst Handy 393×729 · wk = Test-WebKit statt Test-Chrome · ruhig = «Bewegung reduzieren»
#   nach   = so viele Sekunden (Echtzeit) läuft die Bildreihe des Hinflugs nach der Landung weiter (mit halt=0: das Überblenden in die Projektseite)
#   rate   = Zeitlupe für alle Animationen (nur Chrome) · halt = die Projektseite kommt … ms verspätet (so lässt sich der gelandete Stand ablichten)
# Prüft: 1. Bildreihe des Hinflugs · 2. Deckung: gelandetes Bild auf der Galerie-Seite gegen das Titelbild der Projektseite (derselbe Ausschnitt?)
#        3. Bildreihe des Rückflugs (Galerie aus dem Speicher) · 4. Endstand (Flug-Kasten weg, Foto der Vorschau wieder da) · 5. Mess-Zeilen, Fehler.
# Bildreihen: /tmp/bildflug-{handy|pc}-{hin|zurueck}.png, Deckung: /tmp/bildflug-{handy|pc}-deckung.png (links gelandet, Mitte Projektseite, rechts Unterschied)
import asyncio, io, os, sys, re, json, hashlib, base64, time
from playwright.async_api import async_playwright
from PIL import Image, ImageChops
BASIS = [a for a in sys.argv[1:] if a.startswith('http')][0].rstrip('/'); REPO = '/home/claude/hugosophian-studio/'
def opt(n, d): return ([a[len(n) + 1:] for a in sys.argv if a.startswith(n + '=')] or [d])[0]
PC = 'pc' in sys.argv; WK = 'wk' in sys.argv; LOKAL = 'lokal' in sys.argv; RUHIG = 'ruhig' in sys.argv
PJ = opt('projekt', 'kuota'); RATE = float(opt('rate', '1')); NACH = float(opt('nach', '0.04')); SEITE = opt('seite', '/creator'); HALT = int(opt('halt', '1500'))
VW, VH, D = (1440, 900, 1) if PC else (393, 729, 2); NAME = 'pc' if PC else 'handy'
async def main():
    async with async_playwright() as p:
        if WK: b = await p.webkit.launch(proxy={'server': os.environ['HTTPS_PROXY']})
        else: b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--ignore-certificate-errors', '--enable-features=BackForwardCache'], ignore_default_args=['--disable-back-forward-cache'], proxy={'server': os.environ['HTTPS_PROXY']})
        kw = dict(viewport={'width': VW, 'height': VH}, device_scale_factor=D, ignore_https_errors=True)
        if not PC: kw.update(has_touch=True, is_mobile=not WK)
        if RUHIG: kw.update(reduced_motion='reduce')
        ctx = await b.new_context(**kw); pg = await ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)[:200])); pg.on('console', lambda m: errs.append('Konsole: ' + m.text[:200]) if m.type == 'error' else None)
        halt = {'an': False}
        js = io.open(REPO + 'galerie.min.js', encoding='utf-8').read(); sri = 'sha384-' + base64.b64encode(hashlib.sha384(js.encode('utf-8')).digest()).decode()
        async def doc(route):
            if route.request.resource_type != 'document': await route.continue_(); return
            if halt['an'] and ('-projects/' in route.request.url or '/model/' in route.request.url): await asyncio.sleep(HALT / 1000)
            if not LOKAL: await route.continue_(); return
            r = await route.fetch(); h = await r.text()
            for n in ('seitenuebergaengezurueck', 'uebergangmessenstaging'): h = re.sub(r'<script[^>]*src="[^"]*' + n + r'[^"]*"[^>]*></script>', '', h)
            for n in ('vt-zurueck.min.js', 'vt-messen.min.js'): h = h.replace('<head>', '<head><script>' + io.open(REPO + n, encoding='utf-8').read() + '</script>', 1)
            k = h.find("F='galerie.min.js'")
            if k > -1: m = re.search(r"I='(sha384-[^']+)'", h[k:k + 300]); h = h.replace(m.group(1), sri)
            await route.fulfill(response=r, body=h)
        await ctx.route(re.compile(re.escape(BASIS) + r'/.*'), doc)
        if LOKAL:
            async def gj(route): await route.fulfill(status=200, content_type='application/javascript', headers={'access-control-allow-origin': '*'}, body=js)
            await ctx.route(re.compile(r'galerie\.min\.js'), gj)
        await pg.goto(BASIS + SEITE + '?flugmessen', wait_until='domcontentloaded', timeout=90000); await pg.wait_for_timeout(7500)
        await pg.evaluate("(function(s){var a=document.querySelector('a.lib-card[href*=\"'+s+'\"]');a.focus()})('%s')" % PJ); await pg.wait_for_timeout(800); await pg.keyboard.press('Enter'); await pg.wait_for_timeout(2600)
        go = await pg.evaluate("(function(){var a=document.querySelector('.lib-pv-go'),r=a.getBoundingClientRect(),i=document.querySelector('.lib-pv-media img'),q=i.getBoundingClientRect();return {x:r.left+r.width/2,y:r.top+r.height/2,href:a.href,foto:[q.left,q.top,q.width,q.height]}})()")
        print('Vorschau offen, Foto bei', [round(v, 1) for v in go['foto']], '→', go['href'])
        cdp = None
        if not WK and RATE != 1:
            cdp = await ctx.new_cdp_session(pg); await cdp.send('Animation.enable'); await cdp.send('Animation.setPlaybackRate', {'playbackRate': RATE})
        if not WK and cdp is None: cdp = await ctx.new_cdp_session(pg)
        async def shot(seite):   # Chrome: direkt über CDP (page.screenshot wartet während eines laufenden Seitenwechsels)
            if cdp is not None and seite is pg: return Image.open(io.BytesIO(base64.b64decode((await cdp.send('Page.captureScreenshot', {'format': 'png'}))['data']))).convert('RGB')
            return Image.open(io.BytesIO(await seite.screenshot())).convert('RGB')
        async def reihe(seite, dauer, n):
            out = []; t0 = time.time()
            for i in range(n):
                ziel = t0 + i * dauer / (n - 1); w = ziel - time.time()
                if w > 0: await asyncio.sleep(w)
                try: out.append((round((time.time() - t0) * 1000), await shot(seite)))
                except Exception as e: out.append((round((time.time() - t0) * 1000), None))
            return out
        def blatt(fr, datei):
            fr = [f for f in fr if f[1] is not None]; k = 3 if PC else 2; w, h = fr[0][1].width // k // (1 if PC else D) * (1 if PC else 1), 0
            th = [f[1].resize((VW // (4 if PC else 2), VH // (4 if PC else 2))) for f in fr]; w, h = th[0].size; sp = min(len(th), 10); zl = (len(th) + sp - 1) // sp
            s = Image.new('RGB', (sp * (w + 4), zl * (h + 4)), (255, 0, 0))
            for i, t in enumerate(th): s.paste(t, ((i % sp) * (w + 4), (i // sp) * (h + 4)))
            s.save(datei); return [f[0] for f in fr]
        # ---- HIN ----
        halt['an'] = True
        if PC: await pg.mouse.click(go['x'], go['y'])
        else: await pg.touchscreen.tap(go['x'], go['y'])
        flugzeit = 0.9 / RATE
        fr = await reihe(pg, flugzeit + NACH / RATE, 20 if NACH < .2 else 30)
        print('HIN, Bildreihe bei ms:', blatt(fr, '/tmp/bildflug-%s-hin.png' % NAME))
        if NACH >= .2 and HALT == 0:   # bleibt das Bild beim Überblenden in die Projektseite ruhig? Feld: Titelbild ohne die obersten 100 px (Mess-Anzeige)
            ok = [f for f in fr if f[1] is not None]; q = ok[-1][1].width / VW; m = window_heroOrt = (0, int(100 * q), int((VW if not PC else .336 * VW) * q), int((1.25 * VW if not PC else VH) * q)); ende = ok[-1][1].crop(m)
            def ab(im): h = ImageChops.difference(im.crop(m), ende).convert('L').histogram(); return sum(i * v for i, v in enumerate(h)) / max(1, sum(h))
            lz = flugzeit * 1000
            print('   Bild im Feld des Titelbilds gegen den Endstand der Projektseite, mittlere Abweichung (0 bis 255) je Bild ab der Landung:', ' '.join('%d:%.1f' % (f[0], ab(f[1])) for f in ok if f[0] >= lz - 20))
        JS_ST = "(function(){var b=document.querySelector('.gx-flug'),i=b&&b.querySelector('img'),w=document.querySelector('.gx-flug-weiss');function r(e){var x=e.getBoundingClientRect();return [+x.left.toFixed(2),+x.top.toFixed(2),+x.width.toFixed(2),+x.height.toFixed(2)]}return {seite:location.pathname,kasten:b&&r(b),foto:i&&r(i),weiss:w&&getComputedStyle(w).opacity,hsVT:window.hsVT,flug:sessionStorage.getItem('hs-flug'),versteckt:!!document.querySelector('.lib-pv-media img.is-flug')}})()"
        if cdp is not None: st = json.loads((await cdp.send('Runtime.evaluate', {'expression': 'JSON.stringify(' + JS_ST + ')', 'returnByValue': True}))['result']['value'])   # über CDP: page.evaluate wartet während des Seitenwechsels
        else: st = await pg.evaluate(JS_ST)
        print('gelandet (Projektseite kommt %d ms verspätet):' % HALT, json.dumps(st, ensure_ascii=False))
        gelandet = fr[-1][1]   # letztes Bild der Reihe: gelandet, die Projektseite ist noch nicht da (Abfragen über evaluate warten in dieser Lage bis zur neuen Seite)
        await pg.wait_for_url(re.compile('-projects/|/model/'), timeout=60000); halt['an'] = False
        await pg.wait_for_timeout(int(1200 / RATE) + 2500)
        if cdp: await cdp.send('Animation.setPlaybackRate', {'playbackRate': 1})
        pr = await pg.evaluate("""(function(){var m=document.querySelector('.pg-hero-media'),q=m.querySelector('img'),a=q.getBoundingClientRect(),b=m.getBoundingClientRect();
          function r(x){return [+x.left.toFixed(2),+x.top.toFixed(2),+x.width.toFixed(2),+x.height.toFixed(2)]}
          var o={seite:location.pathname,kasten:r(b),bild:r(a),klassen:document.documentElement.className.split(' ').filter(function(c){return /^hs-/.test(c)}).join(' '),hsVT:window.hsVT,grund:m.style.backgroundImage.slice(-40),grundGroesse:m.style.backgroundSize,heroOp:getComputedStyle(document.querySelector('.pg-hero')).opacity,heroTf:getComputedStyle(document.querySelector('.pg-hero')).transform,sy:scrollY};
          return o})()""")
        print('Projektseite:', json.dumps(pr, ensure_ascii=False))
        # Deckung: Titelbild der Projektseite mit dem hereingeflogenen Bild als Hintergrund (scharfes Foto für das Ablichten unsichtbar) gegen den gelandeten Stand
        await pg.add_style_tag(content='.pg-hero-img{opacity:0!important;transition:none!important}#hsm{display:none!important}'); await pg.wait_for_timeout(300)
        nur_grund = await shot(pg)
        await pg.evaluate("document.querySelectorAll('style').forEach(function(s){if(s.textContent.indexOf('pg-hero-img{opacity:0!important')>-1)s.remove()})"); await pg.wait_for_timeout(600)
        mit_foto = await shot(pg)
        Dq = gelandet.width / VW   # Dichte der Bildschirmfotos (über CDP 1, über page.screenshot die des Geräts)
        kb = pr['kasten']; box = (int(kb[0] * Dq), int((max(0, kb[1]) + 40) * Dq), int((kb[0] + kb[2]) * Dq), int(min(VH, kb[1] + kb[3]) * Dq))   # ohne den Streifen der Mess-Anzeige oben
        def vgl(a, c, name):
            d = ImageChops.difference(a.crop(box), c.crop(box)).convert('L'); h = d.histogram(); n = (box[2] - box[0]) * (box[3] - box[1])
            print('   Deckung %s: %.2f %% der Pixel um mehr als 12 von 255 anders, Mittel %.2f, grösste Abweichung %d' % (name, 100 * sum(h[13:]) / n, sum(i * v for i, v in enumerate(h)) / n, max(i for i, v in enumerate(h) if v)))
            return d
        print('   Vergleichsfeld (Gerätepixel):', box, 'Bildgrösse', gelandet.size, nur_grund.size)
        d1 = vgl(gelandet, nur_grund, 'gelandet gegen Titelbild mit hereingeflogenem Bild'); vgl(gelandet, mit_foto, 'gelandet gegen Titelbild mit scharfem Foto')
        kl = (VW // (2 if PC else 1), VH // (2 if PC else 1)); s = Image.new('RGB', (3 * kl[0] + 20, kl[1]), (255, 0, 0)); x = 0
        dd = Image.new('L', gelandet.size, 0); dd.paste(d1.point(lambda v: min(255, v * 6)), (box[0], box[1]))
        for im in (gelandet, nur_grund, dd.convert('RGB')): s.paste(im.resize(kl), (x, 0)); x += kl[0] + 10
        s.save('/tmp/bildflug-%s-deckung.png' % NAME)
        # ---- ZURÜCK ----
        if cdp: await cdp.send('Animation.setPlaybackRate', {'playbackRate': RATE})
        nav = asyncio.ensure_future(pg.go_back(wait_until='commit', timeout=60000))
        fr = await reihe(pg, flugzeit + 0.45, 22)
        try: await nav
        except Exception as e: print('go_back:', str(e)[:120])
        print('ZURÜCK, Bildreihe bei ms:', blatt(fr, '/tmp/bildflug-%s-zurueck.png' % NAME))
        await pg.wait_for_timeout(int(600 / RATE) + 1200)
        en = await pg.evaluate("(function(){var i=document.querySelector('.lib-pv-media img');return {seite:location.pathname,kasten:!!document.querySelector('.gx-flug'),weiss:!!document.querySelector('.gx-flug-weiss'),fotoVersteckt:i?i.classList.contains('is-flug'):null,vorschauOffen:!!document.querySelector('[data-lib].is-pv-in'),nav:(performance.getEntriesByType('navigation')[0]||{}).type}})()")
        print('Endstand Galerie:', json.dumps(en, ensure_ascii=False))
        (await shot(pg)).resize((VW // (2 if PC else 1), VH // (2 if PC else 1))).save('/tmp/bildflug-%s-ende.png' % NAME)
        ms = await pg.evaluate("sessionStorage.getItem('hs-mess')")
        print('Mess-Zeilen:'); [print('   ', z) for z in json.loads(ms or '[]')]
        print('Fehler:', errs or 'keine')
        await b.close()
asyncio.run(main())

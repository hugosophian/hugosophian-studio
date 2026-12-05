# Übergang Galerie → Projektseite und zurück (Bild fliegt ins Titelbild): läuft der Seitenübergang (View Transition) oder wird nur eingeblendet?
# Aufruf: flug.py <Basis> [?messen] [pc] [frueh] [netz] [ruhig] [seite=/singer]
#   frueh = «Galerie öffnen» schon 0.35 s nach dem Antippen der Karte (Vorschau geht noch auf) · netz = gedrosselt (1.6 Mbit/s, 150 ms)
#   ruhig = «Bewegung reduzieren»
# Gemessen wird auf der Zielseite im Ereignis pagereveal: gab es einen Übergang, lief er an (ready) oder wurde er übersprungen, welche Teile flogen.
import asyncio, io, os, sys, json
from playwright.async_api import async_playwright
from PIL import Image
BASIS = [a for a in sys.argv[1:] if a.startswith('http')][0].rstrip('/'); Q = ([a for a in sys.argv if a.startswith('?')] or [''])[0]
PC = 'pc' in sys.argv; FRUEH = 'frueh' in sys.argv; NETZ = 'netz' in sys.argv; RUHIG = 'ruhig' in sys.argv
SEITE = ([a[6:] for a in sys.argv if a.startswith('seite=')] or ['/creator'])[0]
VW, VH, D = (1440, 900, 2) if PC else (393, 729, 3)
INIT = """(function(){var L=[];try{L=JSON.parse(sessionStorage.getItem('__flug')||'[]')}catch(e){}
function save(){try{sessionStorage.setItem('__flug',JSON.stringify(L))}catch(e){}}
addEventListener('pagereveal',function(e){var v=e.viewTransition,r={seite:location.pathname,host:location.host,vt:!!v,nav:(performance.getEntriesByType('navigation')[0]||{}).type,t0:Math.round(performance.now())};L.push(r);save();
 if(!v)return;
 v.ready.then(function(){r.lief=true;r.teile=document.getAnimations().map(function(a){return a.effect&&a.effect.pseudoElement}).filter(Boolean).filter(function(x,i,s){return s.indexOf(x)===i});
   var im=document.querySelector('[data-pg] .pg-hero-img');r.titelbild=im?(im.naturalWidth?'geladen '+im.naturalWidth:'noch nicht geladen'):'–';r.klassen=document.documentElement.className.split(' ').filter(function(c){return /^hs-/.test(c)}).join(' ');save()},function(){r.lief=false;save()});
 v.finished.then(function(){r.dauer=Math.round(performance.now()-r.t0);save()},function(){})});
addEventListener('pageswap',function(e){L.push({seite:location.pathname,weg:true,vt:!!e.viewTransition,nach:e.activation?e.activation.entry.url:null});save()});
addEventListener('pageshow',function(e){if(e.persisted){L.push({seite:location.pathname,ausSpeicher:true});save()}})})();"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--ignore-certificate-errors', '--enable-features=BackForwardCache'], ignore_default_args=['--disable-back-forward-cache'], proxy={'server': os.environ['HTTPS_PROXY']})
        kw = dict(viewport={'width': VW, 'height': VH}, device_scale_factor=D)
        if not PC: kw.update(has_touch=True, is_mobile=True)
        if RUHIG: kw.update(reduced_motion='reduce')
        ctx = await b.new_context(**kw); pg = await ctx.new_page(); errs = []
        await ctx.add_init_script(INIT)
        pg.on('pageerror', lambda e: errs.append(str(e)[:160]))
        if NETZ:
            cdp = await ctx.new_cdp_session(pg); await cdp.send('Network.enable')
            await cdp.send('Network.emulateNetworkConditions', {'offline': False, 'latency': 150, 'downloadThroughput': 200000, 'uploadThroughput': 93750})
        if 'lokal' in sys.argv:   # Website-Head und galerie.min.js aus dem Repo über die Seiten der Basis legen (vor dem Veröffentlichen prüfen)
            import re, hashlib, base64
            REPO = '/home/claude/hugosophian-studio/'
            kopf = io.open(REPO + [a[5:] for a in sys.argv if a.startswith('kopf=')][0], encoding='utf-8').read()
            js = io.open(REPO + 'galerie.min.js', encoding='utf-8').read(); sri = 'sha384-' + base64.b64encode(hashlib.sha384(js.encode('utf-8')).digest()).decode()
            async def doc(route):
                if route.request.resource_type != 'document': await route.continue_(); return
                r = await route.fetch(); h = await r.text()
                x = h.find('<!-- Schrift Oswald Studio früh laden'); y = h.find('</script>', h.find('window.pgK = {', x)) + 9 if x > -1 else -1
                if x > -1 and y > 8: h = h[:x] + kopf + h[y:]
                for oh in [a[5:] for a in sys.argv if a.startswith('ohne=')]:   # ohne=teil1,teil2: registrierte Website-Skripte herausnehmen, deren Adresse den Teil enthält (um eine neue Fassung an ihrer Stelle zu prüfen)
                    for n in oh.split(','): h = re.sub(r'<script[^>]*src="[^"]*' + re.escape(n) + r'[^"]*"[^>]*></script>', '', h)
                for sk in [a[7:] for a in sys.argv if a.startswith('skript=')]:   # skript=a.min.js,b.min.js: noch nicht registrierte Website-Skripte vorn in den Head legen
                    for n in sk.split(','): h = h.replace('<head>', '<head><script>' + io.open(REPO + n, encoding='utf-8').read() + '</script>', 1)
                k = h.find("F='galerie.min.js'")
                if k > -1: m = re.search(r"I='(sha384-[^']+)'", h[k:k + 300]); h = h.replace(m.group(1), sri)
                await route.fulfill(response=r, body=h)
            await ctx.route(re.compile(re.escape(BASIS) + r'/.*'), doc)
            async def gj(route): await route.fulfill(status=200, content_type='application/javascript', headers={'access-control-allow-origin': '*'}, body=js)
            await ctx.route(re.compile(r'galerie\.min\.js'), gj)
        await pg.goto(BASIS + SEITE + Q, wait_until='domcontentloaded', timeout=90000); await pg.wait_for_timeout(11000 if NETZ else 6500)
        im = Image.open(io.BytesIO(await pg.screenshot())).convert('L'); W, H = im.size; px = im.load(); ziel = None
        for y in range(int(H * .3), int(H * .7), 9):
            for x in range(int(W * .25), int(W * .75), 9):
                if all(px[x + dx, y + dy] > 60 for dx in (-12, 0, 12) for dy in (-12, 0, 12)): ziel = (x / D, y / D); break
            if ziel: break
        if PC: await pg.mouse.click(*ziel)
        else: await pg.touchscreen.tap(*ziel)
        await pg.wait_for_timeout(350 if FRUEH else 1800)
        go = await pg.evaluate("(function(){var a=document.querySelector('.lib-pv-go');if(!a)return null;var r=a.getBoundingClientRect(),i=document.querySelector('.lib-pv-media img');return {href:a.href,x:r.left+r.width/2,y:r.top+r.height/2,offen:document.querySelector('[data-lib]').className,bild:i?[i.naturalWidth,(i.currentSrc||i.src).slice(-24)]:null}})()")
        print('== %s%s%s | %s%s%s%s | Vorschau: %s' % (BASIS.split('//')[1], SEITE, Q, 'Computer' if PC else 'Handy', ' · früh' if FRUEH else '', ' · gedrosselt' if NETZ else '', ' · Bewegung reduziert' if RUHIG else '', go and (go['href'], go['bild'])))
        if not go: await b.close(); return
        RATE = float(([a[5:] for a in sys.argv if a.startswith('rate=')] or ['0.12'])[0]); N = 22
        from PIL import ImageDraw
        async def bogen(was, start):
            c = await ctx.new_cdp_session(pg); await c.send('Animation.enable'); await c.send('Animation.setPlaybackRate', {'playbackRate': RATE})
            await start(); t = asyncio.get_event_loop().time(); bilder = []
            for k in range(N):
                try: s = await pg.screenshot(timeout=4000); bilder.append(((asyncio.get_event_loop().time() - t) * RATE, Image.open(io.BytesIO(s)).convert('RGB').resize((VW * 2 // 3 if not PC else 360, VH * 2 // 3 if not PC else 225))))
                except Exception as e: bilder.append(((asyncio.get_event_loop().time() - t) * RATE, None))
                await pg.wait_for_timeout(max(0, 1.5 / RATE / N * 1000 - 250))
            bw, bh = bilder[0][1].size if bilder[0][1] else (262, 486)
            S = Image.new('RGB', (bw * 11, (bh + 16) * 2), 'white'); d = ImageDraw.Draw(S)
            for k, (ts, im2) in enumerate(bilder):
                x, y = (k % 11) * bw, (k // 11) * (bh + 16)
                if im2: S.paste(im2, (x, y + 16))
                d.text((x + 3, y + 2), '%.2f s' % ts, fill='red')
            name = '/tmp/zeitlupe-%s-%s.png' % ('pc' if PC else 'handy', was); S.save(name); print('   Bogen:', name)
            await c.send('Animation.setPlaybackRate', {'playbackRate': 1}); await pg.wait_for_timeout(1500)
        async def hin():
            if PC: await pg.mouse.click(go['x'], go['y'])
            else: await pg.touchscreen.tap(go['x'], go['y'])
        await bogen('hin', hin)
        if 'scroll' in sys.argv: await pg.evaluate("window.scrollTo(0, 260)"); await pg.wait_for_timeout(600)
        async def zur(): await pg.evaluate("setTimeout(function(){history.back()},0)")
        await bogen('zurueck', zur)
        print('   danach:', pg.url.split('//')[1][:50], await pg.evaluate("(function(){var r=document.querySelector('[data-lib]');return r?r.className:'–'})()"), '| Fehler:', errs or 'keine')
        await b.close()
asyncio.run(main())

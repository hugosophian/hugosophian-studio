# Galerie: klein zuerst, dann von selbst scharf – misst erste Ansicht, Nachladen, Überblenden und die Bildschirmdichte.
# Aufruf: scharf.py [handy|pc] [staging|lokal] [dichte] [mini500] [netz] [singer|model]
#   staging = die Seite, wie sie auf Staging liegt · lokal = galerie.min.js aus dem Repo über die Staging-Seite gelegt
#   dichte  = Start mit Bildschirmdichte 1, danach die echte Dichte bei gleicher Fenstergrösse (bleibt die Fläche unscharf?)
#   mini500 = Website-Head so, als lüden die Karten die 500er (nur nötig, solange der Head auf Staging das noch nicht tut)
#   netz    = gedrosselte Leitung (4 Mbit/s herunter, 100 ms Laufzeit), sonst die volle des Testrechners
import asyncio, io, re, hashlib, base64, sys, os, json
from playwright.async_api import async_playwright
from PIL import Image, ImageFilter, ImageStat
import numpy as np
REPO = '/home/claude/hugosophian-studio/'
PFAD = '/singer' if 'singer' in sys.argv else '/model-2027' if 'model' in sys.argv else '/creator'
URL = 'https://hugo-portfolio-daa8a9.webflow.io' + PFAD
MINI = 'mini500' in sys.argv; NETZ = 'netz' in sys.argv
DEV = 'pc' if 'pc' in sys.argv else 'handy'; LOKAL = 'lokal' in sys.argv; DICHTE = 'dichte' in sys.argv
VW, VH, D = (1440, 900, 2) if DEV == 'pc' else (393, 729, 3)
def sri(f): return 'sha384-' + base64.b64encode(hashlib.sha384(open(REPO + f, 'rb').read()).digest()).decode()
INIT = """(function(){var s=20261204;Math.random=function(){s=(Math.imul(s,1664525)+1013904223)>>>0;return s/4294967296};
 window.__t={};new MutationObserver(function(ms){ms.forEach(function(m){[].forEach.call(m.removedNodes,function(n){if(n.classList&&n.classList.contains('gx-dot')&&!window.__t.knall)window.__t.knall=performance.now()})})}).observe(document,{childList:true,subtree:true})})();"""
def kanten(im):
    a = np.asarray(im.convert('L'), dtype=np.float32); ws = []
    for y in range(0, a.shape[0], 7):
        r = a[y]; dark = r < 6
        for x in range(8, a.shape[1] - 18):
            if dark[x-6:x].all() and r[x+10:x+16].min() > 40:
                seg = r[x-2:x+16]; lo, hi = seg.min(), seg[-6:].mean(); p = (seg - lo) / (hi - lo + 1e-6)
                ws.append(int(np.argmax(p > 0.9)) - int(np.argmax(p > 0.1)))
    ws = np.array(ws); return (100 * float((ws <= 1).mean()) if len(ws) else 0), len(ws)
def fein(im): return ImageStat.Stat(im.convert('L').filter(ImageFilter.FIND_EDGES)).mean[0]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--ignore-certificate-errors'], proxy={'server': os.environ['HTTPS_PROXY']})
        kw = dict(viewport={'width': VW, 'height': VH}, device_scale_factor=1 if DICHTE else D)
        if DEV == 'handy': kw.update(has_touch=True, is_mobile=True)
        ctx = await b.new_context(**kw); pg = await ctx.new_page(); errs = []; reqs = []
        await pg.add_init_script(INIT)
        pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
        pg.on('console', lambda m: errs.append('console: ' + m.text[:160]) if m.type == 'error' else None)
        pg.on('response', lambda r: reqs.append((r.url, int(r.headers.get('content-length') or 0), r.status)) if r.request.resource_type == 'image' else None)
        if LOKAL or MINI:
            async def doc(route):
                r = await route.fetch(); t = await r.text(); k = t.find("F='galerie.min.js'")
                if LOKAL: m = re.search(r"I='(sha384-[^']+)'", t[k:k + 300]); t = t.replace(m.group(1), sri('galerie.min.js'))
                if MINI:
                    a = "return version(u, need || (MOBILE.matches"; assert t.count(a) == 1; t = t.replace(a, "return version(u, need || 500 || (MOBILE.matches")
                await route.fulfill(response=r, body=t)
            await pg.route(lambda u: u.rstrip('/').endswith(PFAD), doc)
        if LOKAL:
            async def js(route): await route.fulfill(status=200, content_type='application/javascript', headers={'access-control-allow-origin': '*'}, body=open(REPO + 'galerie.min.js', encoding='utf-8').read())
            await pg.route(re.compile(r'galerie\.min\.js'), js)
        if NETZ:
            cdp0 = await ctx.new_cdp_session(pg); await cdp0.send('Network.enable')
            await cdp0.send('Network.emulateNetworkConditions', {'offline': False, 'latency': 100, 'downloadThroughput': 500000, 'uploadThroughput': 375000})
        await pg.goto(URL, wait_until='domcontentloaded', timeout=60000)
        name = '%s-%s%s%s%s%s' % (DEV, 'lokal' if LOKAL else 'staging', '-dichte' if DICHTE else '', '-mini500' if MINI else '', '-netz' if NETZ else '', PFAD.replace('/', '-') if PFAD != '/creator' else '')
        if DICHTE:
            await pg.wait_for_timeout(6500)
            print(name, '| nach dem Start:', await pg.evaluate("[devicePixelRatio, document.querySelector('.gx-canvas').width, document.querySelector('.gx-canvas').height]"))
            cdp = await ctx.new_cdp_session(pg)
            await cdp.send('Emulation.setDeviceMetricsOverride', {'width': VW, 'height': VH, 'deviceScaleFactor': D, 'mobile': DEV == 'handy'})
            await pg.evaluate("new Promise(function(r){requestAnimationFrame(function(){requestAnimationFrame(r)})})"); await pg.wait_for_timeout(600)
            print(name, '| nach dem Wechsel auf Dichte %d (2 gezeichnete Bilder später):' % D, await pg.evaluate("[devicePixelRatio, document.querySelector('.gx-canvas').width, document.querySelector('.gx-canvas').height]"))
            r = await cdp.send('Page.captureScreenshot', {'format': 'png'}); im = Image.open(io.BytesIO(base64.b64decode(r['data'])))
            h, n = kanten(im); print(name, '| harte Kartenkanten %.0f %% (%d Kanten), Bild %s' % (h, n, im.size)); print('Fehler:', errs or 'keine'); await b.close(); return
        # Ablauf nach dem Knall: Feinzeichnung des ganzen Bilds über die Zeit (blendet es weich?)
        await pg.wait_for_function("window.__t && window.__t.knall", timeout=30000)
        reihe = []
        for i in range(34):
            t = await pg.evaluate("performance.now() - window.__t.knall"); im = Image.open(io.BytesIO(await pg.screenshot())); reihe.append((t, fein(im), im))
            await pg.wait_for_timeout(60)
        await pg.wait_for_timeout(1500)
        im = Image.open(io.BytesIO(await pg.screenshot())); im.save('/tmp/galerie-%s.png' % name)
        h, n = kanten(im)
        d = await pg.evaluate("""(function(){var c=document.querySelector('.gx-canvas'),k=window.__t.knall;
          var m={};performance.getEntriesByType('mark').forEach(function(e){if(!(e.name in m))m[e.name]=Math.round(e.startTime)});
          var rs=performance.getEntriesByType('resource').filter(function(e){return /\\.(webp|jpe?g|png|avif)/i.test(e.name)}).map(function(e){return [e.name.split('/').pop().slice(-34),Math.round(e.startTime),Math.round(e.responseEnd)]});
          return {knall:Math.round(k),cv:[c.width,c.height],dpr:devicePixelRatio,marks:m,rs:rs}})()""")
        k = d['knall']
        vor = [r for r in d['rs'] if r[2] <= k]; nach = [r for r in d['rs'] if r[2] > k]
        gr = {}
        for u, cl, st in reqs: gr[u.split('/')[-1][-34:]] = (cl, st)
        def summe(rs): return sum(gr.get(r[0], (0, 0))[0] for r in rs)
        print('== %s | Fläche %s bei Dichte %s | Fehler: %s' % (name, d['cv'], d['dpr'], errs or 'keine'))
        print('   erste Ansicht (Knall beginnt): %d ms nach Seitenstart | bis dahin %d Bilddateien, %d kB' % (k, len(vor), summe(vor) / 1024))
        print('   danach geladen: %d Dateien, %d kB | Antworten ohne 200: %s' % (len(nach), summe(nach) / 1024, [(u[-30:], s) for u, c, s in reqs if s != 200] or 'keine'))
        if nach: print('   Nachladen: erste Datei fertig %d ms, letzte %d ms nach dem Knall | Reihenfolge: %s' % (min(r[2] for r in nach) - k, max(r[2] for r in nach) - k, ' · '.join(re.sub(r'-p-(\d+)\.\w+$', r' [\1]', r[0])[-22:] for r in sorted(nach, key=lambda r: r[1]))))
        if d['marks']: print('   Zeitmarken (ms nach dem Knall): ' + ', '.join('%s %+d' % (n_, v - d['marks'].get('gx-knall', k)) for n_, v in sorted(d['marks'].items(), key=lambda x: x[1])))
        print('   Ruhebild: harte Kartenkanten %.0f %% (%d Kanten), Feinzeichnung %.2f' % (h, n, fein(im)))
        print('   Feinzeichnung über die Zeit (ms nach Knall: Wert): ' + ' '.join('%d:%.2f' % (t, f) for t, f, _ in reihe[::2]))
        json.dump({'reihe': [(t, f) for t, f, _ in reihe], 'd': d}, open('/tmp/galerie-%s.json' % name, 'w'))
        await b.close()
asyncio.run(main())

# Galerie, klein zuerst → scharf: Überblenden beim Zoomen, Vorschau, «Bewegung reduzieren», andere Galerie-Seiten, Umsortieren.
# Aufruf: scharf_ablauf.py [handy|pc] [staging|lokal] [klein] zoom | vorschau | ruhig | seiten | sortieren   (klein = kleines Computer-Fenster, damit die Aufnahmen beim Überblenden dicht genug folgen)
import asyncio, io, re, hashlib, base64, sys, os
from playwright.async_api import async_playwright
from PIL import Image, ImageFilter, ImageStat
REPO = '/home/claude/hugosophian-studio/'; BASE = 'https://hugo-portfolio-daa8a9.webflow.io'
DEV = 'pc' if 'pc' in sys.argv else 'handy'; LOKAL = 'lokal' in sys.argv; WAS = [a for a in sys.argv if a in ('zoom', 'vorschau', 'ruhig', 'seiten', 'sortieren')][0]
VW, VH, D = (1440, 900, 2) if DEV == 'pc' else (393, 729, 3)
if 'klein' in sys.argv: VW, VH, D = 820, 560, 2   # kleines Computer-Fenster: malt schneller, die Aufnahmen folgen dichter
def sri(f): return 'sha384-' + base64.b64encode(hashlib.sha384(open(REPO + f, 'rb').read()).digest()).decode()
INIT = """(function(){var s=20261204;Math.random=function(){s=(Math.imul(s,1664525)+1013904223)>>>0;return s/4294967296};
 window.__t={};new MutationObserver(function(ms){ms.forEach(function(m){[].forEach.call(m.removedNodes,function(n){if(n.classList&&n.classList.contains('gx-dot'))window.__t.knall=performance.now()})})}).observe(document,{childList:true,subtree:true})})();"""
def fein(png, mitte=False):
    im = Image.open(io.BytesIO(png)).convert('L')
    if mitte: W, H = im.size; im = im.crop((int(W * .2), int(H * .25), int(W * .8), int(H * .75)))   # nur die Bildmitte: dort liegt die Schärfe beim Zoomen
    return ImageStat.Stat(im.filter(ImageFilter.FIND_EDGES)).mean[0]
async def seite(p, pfad, bremse=0, reduce=False):
    b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--ignore-certificate-errors'], proxy={'server': os.environ['HTTPS_PROXY']})
    kw = dict(viewport={'width': VW, 'height': VH}, device_scale_factor=D)
    if DEV == 'handy': kw.update(has_touch=True, is_mobile=True)
    if reduce: kw.update(reduced_motion='reduce')
    ctx = await b.new_context(**kw); pg = await ctx.new_page(); pg.errs = []; pg.imgs = []
    await pg.add_init_script(INIT)
    pg.on('pageerror', lambda e: pg.errs.append(str(e)[:200]))
    pg.on('console', lambda m: pg.errs.append('console: ' + m.text[:160]) if m.type == 'error' and 'Failed to load resource' not in m.text else None)
    pg.on('requestfinished', lambda r: pg.imgs.append(r.url.split('/')[-1][-30:]) if r.resource_type == 'image' else None)
    if LOKAL:
        async def doc(route):
            r = await route.fetch(); t = await r.text(); k = t.find("F='galerie.min.js'")
            m = re.search(r"I='(sha384-[^']+)'", t[k:k + 300]); t = t.replace(m.group(1), sri('galerie.min.js'))
            await route.fulfill(response=r, body=t)
        await pg.route(lambda u: u.rstrip('/').endswith(pfad), doc)
        async def js(route): await route.fulfill(status=200, content_type='application/javascript', headers={'access-control-allow-origin': '*'}, body=open(REPO + 'galerie.min.js', encoding='utf-8').read())
        await pg.route(re.compile(r'galerie\.min\.js'), js)
    if bremse:
        frei = [0]
        async def spaet(route):   # alle grossen Dateien erst ab einem gemeinsamen Zeitpunkt durchlassen (bremse Sekunden nach der ersten Anfrage)
            loop = asyncio.get_event_loop()
            if not frei[0]: frei[0] = loop.time() + bremse
            await asyncio.sleep(max(0, frei[0] - loop.time())); await route.continue_()
        await pg.route(re.compile(r'-p-(1600|2000|2600)\.'), spaet)
    await pg.goto(BASE + pfad, wait_until='domcontentloaded', timeout=60000)
    if reduce: await pg.wait_for_function("document.querySelector('[data-lib].is-in')", timeout=30000); await pg.evaluate("window.__t.knall = window.__t.knall || performance.now()")   # ohne Bewegung gibt es keinen Lichtpunkt, der verschwindet
    else: await pg.wait_for_function("window.__t && window.__t.knall", timeout=30000)
    return b, pg
async def main():
    async with async_playwright() as p:
        name = '%s-%s' % (DEV, 'lokal' if LOKAL else 'staging')
        if WAS == 'zoom':   # scharfe Versionen kommen 7 s verspätet, vorher wird hineingezoomt: blendet es weich?
            b, pg = await seite(p, '/creator', bremse=7)
            await pg.wait_for_timeout(3200)
            import math
            # eine Karte in die Bildmitte ziehen (am Handy liegt die Schärfe beim Zoomen in der Mitte)
            im = Image.open(io.BytesIO(await pg.screenshot())).convert('L'); W, H = im.size; px = im.load(); best = None
            for y in range(int(H * .15), int(H * .85), 12):
                for x in range(int(W * .1), int(W * .9), 12):
                    if all(px[x + dx, y + dy] > 50 for dx in (-30, 0, 30) for dy in (-30, 0, 30)):
                        d = math.hypot(x - W / 2, y - H / 2)
                        if best is None or d < best[0]: best = (d, x / D, y / D)
            if best and best[0] > 20 * D:
                await pg.mouse.move(best[1], best[2]); await pg.mouse.down()
                for i in range(1, 9): await pg.mouse.move(best[1] + (VW / 2 - best[1]) * i / 8, best[2] + (VH / 2 - best[2]) * i / 8); await pg.wait_for_timeout(30)
                await pg.wait_for_timeout(250); await pg.mouse.up(); await pg.wait_for_timeout(900)
            await pg.mouse.move(VW / 2, VH / 2)
            mitte = Image.open(io.BytesIO(await pg.screenshot())).convert('L').getpixel((int(VW * D / 2), int(VH * D / 2)))
            await pg.keyboard.down('Control'); await pg.mouse.wheel(0, -math.log(2.4) / 0.01 * D); await pg.keyboard.up('Control')   # Zoom 240 % (Ctrl + Rad, wie zoomfest.py)
            reihe = []
            for i in range(160):
                t = await pg.evaluate("performance.now() - window.__t.knall"); reihe.append((t, fein(await pg.screenshot(clip={'x': VW * .35, 'y': VH * .35, 'width': VW * .3, 'height': VH * .3})))); await pg.wait_for_timeout(5)
                if t > 10500: break
            v = [f for t, f in reihe]; lo, hi = min(v[3:]), max(v); st = max(abs(v[i + 1] - v[i]) for i in range(3, len(v) - 1))
            print('== %s Zoom 240 %%, scharfe Versionen 7 s verspätet | Karte in der Mitte (Helligkeit %s) | Fehler: %s' % (name, mitte, pg.errs or 'keine'))
            print('   Feinzeichnung Bildmitte (ms nach Knall: Wert): ' + ' '.join('%d:%.2f' % x for x in reihe if 6900 < x[0] < 9200))
            print('   tiefster Wert %.2f → höchster %.2f | grösster Schritt zwischen zwei Aufnahmen %.2f (%.0f %% des Anstiegs)' % (lo, hi, st, 100 * st / max(1e-6, hi - lo)))
            m = await pg.evaluate("(function(){var m={};performance.getEntriesByType('mark').forEach(function(e){if(!(e.name in m))m[e.name]=Math.round(e.startTime-window.__t.knall)});return m})()"); print('   Zeitmarken:', m, '| grosse Dateien fertig (ms nach Knall):', await pg.evaluate("performance.getEntriesByType('resource').filter(function(e){return /-p-(1600|2000|2600)\\./.test(e.name)}).map(function(e){return Math.round(e.responseEnd-window.__t.knall)})"))
            await pg.screenshot(path='/tmp/galerie-%s-zoom.png' % name); await b.close()
        elif WAS == 'vorschau':   # Karte antippen, sobald alles scharf ist: öffnet die Vorschau gleich mit der grossen Datei?
            b, pg = await seite(p, '/creator'); await pg.wait_for_timeout(6500)
            pt = await pg.evaluate("(function(){var a=document.querySelectorAll('.lib-item a.lib-card');return a.length})()")
            im = Image.open(io.BytesIO(await pg.screenshot())).convert('L'); W, H = im.size; px = im.load(); ziel = None
            for y in range(int(H * .3), int(H * .7), 9):
                for x in range(int(W * .25), int(W * .75), 9):
                    if all(px[x + dx, y + dy] > 60 for dx in (-12, 0, 12) for dy in (-12, 0, 12)): ziel = (x / D, y / D); break
                if ziel: break
            if DEV == 'handy': await pg.touchscreen.tap(*ziel)
            else: await pg.mouse.click(*ziel)
            folge = []
            for i in range(8):
                await pg.wait_for_timeout(150 if i else 60)
                folge.append(await pg.evaluate("(function(){var i=document.querySelector('.lib-pv img');return i?[(i.currentSrc||i.src).split('/').pop().slice(-26),i.naturalWidth,document.querySelector('[data-lib]').classList.contains('is-pv')]:null})()"))
            print('== %s Vorschau (Tipp bei %s) | Karten %d | Fehler: %s' % (name, ziel, pt, pg.errs or 'keine'))
            print('   Bild in der Vorschau über 1.1 s: ' + ' → '.join('%s (%s px)%s' % (f[0], f[1], '' if f[2] else ' [zu]') if f else 'keins' for f in folge))
            await pg.screenshot(path='/tmp/galerie-%s-vorschau.png' % name); await b.close()
        elif WAS == 'ruhig':
            b, pg = await seite(p, '/creator', reduce=True); await pg.wait_for_timeout(5000)
            m = await pg.evaluate("(function(){var m={};performance.getEntriesByType('mark').forEach(function(e){if(!(e.name in m))m[e.name]=Math.round(e.startTime-window.__t.knall)});var c=document.querySelector('.gx-canvas');return [m,c.width,c.height,document.querySelector('[data-lib]').className]})()")
            print('== %s «Bewegung reduzieren» | Fehler: %s | %s | 1600er geladen: %d | Feinzeichnung %.2f' % (name, pg.errs or 'keine', m, sum('-p-1600' in u for u in pg.imgs), fein(await pg.screenshot()))); await b.close()
        elif WAS == 'seiten':
            for pfad in ('/singer', '/model-2027'):
                b, pg = await seite(p, pfad); await pg.wait_for_timeout(6000)
                m = await pg.evaluate("(function(){var m={};performance.getEntriesByType('mark').forEach(function(e){if(!(e.name in m))m[e.name]=Math.round(e.startTime-window.__t.knall)});var c=document.querySelector('.gx-canvas');return [m,c.width,c.height]})()")
                print('== %s %s | Fehler: %s | %s | Bilddateien: %s' % (name, pfad, pg.errs or 'keine', m, ' · '.join(re.sub(r'^.*?(-p-\d+\.\w+)$', r'\1', u) if '-p-' in u else u[-14:] for u in pg.imgs)))
                await pg.screenshot(path='/tmp/galerie-%s%s.png' % (name, pfad.replace('/', '-'))); await b.close()
        elif WAS == 'sortieren':
            b, pg = await seite(p, '/creator'); await pg.wait_for_timeout(5500)
            k0 = await pg.evaluate("window.__t.knall"); n0 = len(pg.imgs)
            info = await pg.evaluate("(function(){var b=document.querySelector('.lib-sort');if(!b)return 'kein Knopf';b.click();var o=document.querySelectorAll('.lib-sort-list [data-cat], .lib-sort-list a, .lib-sort-list li, .lib-sort-list div');return [].map.call(o,function(e){return e.textContent.trim().slice(0,18)}).slice(0,12)})()")
            await pg.wait_for_timeout(700)
            gek = await pg.evaluate("(function(){var o=[].filter.call(document.querySelectorAll('.lib-sort-list *'),function(e){return e.children.length===0&&e.textContent.trim()});var e=o[1]||o[0];if(!e)return null;e.click();return e.textContent.trim()})()")
            await pg.wait_for_timeout(6500)
            k1 = await pg.evaluate("window.__t.knall")
            print('== %s Umsortieren | Auswahl: %s → gewählt «%s» | neuer Knall: %s | danach geladen: %s | Fehler: %s' % (name, info, gek, 'ja' if k1 != k0 else 'nein', pg.imgs[n0:] or 'nichts', pg.errs or 'keine'))
            await pg.screenshot(path='/tmp/galerie-%s-sortiert.png' % name); await b.close()
asyncio.run(main())

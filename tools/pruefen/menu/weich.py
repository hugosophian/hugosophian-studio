# MenueWeich 1.16.0: nur Unschärfe (Schleier), kein Zoom; eine Cubic-Kurve für Unschärfe und Knöpfe.
# Aufruf: weich.py <Basis> [lokal|echt] [Seiten]
#   lokal = archiv/website-footer-2026-12-04-menue-ohne-zoom-nachher.html und menue-weich.min.js werden über die Seite von <Basis> gelegt
#   echt  = prüft, was <Basis> wirklich ausliefert
# Je Seite, Handy und Computer: body wird nie angefasst (kein Filter, kein Zoom, Seite und fest stehende Elemente bleiben, wo sie sind),
# Schleier deckt den Bildschirm und bleibt in der Seite, Stärke der Unschärfe, Verlauf von Schleier und Knöpfen Bild für Bild gegen die
# Cubic-Kurve, keine Fehler. Dazu auf /mechanic: Abschnitts-Knöpfe (gleiten sofort, landen genau), Seitenwechsel, Tastatur, «Bewegung reduzieren».
# Bildzeiten sind im Test-Chrome unruhig: der Verlauf zeigt die Form der Kurve, kein Ruckeln am iPhone.
import asyncio, re, sys, io, os
from playwright.async_api import async_playwright
from PIL import Image, ImageFilter, ImageStat
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
BASE = sys.argv[1]; LOCAL = len(sys.argv) > 2 and sys.argv[2] == 'lokal'
PAGES = ['/', '/creator', '/singer', '/alchemist-kurz', '/mechanic', '/mechanic#ende', '/creator-projects/kuota-bike-design', '/alchemist-projects/kuota-bike-design#ende']
if len(sys.argv) > 3: PAGES = [p for p in sys.argv[3].split(',') if p]
MIN = open(os.path.join(REPO, 'menue-weich.min.js'), encoding='utf-8').read()
ALT = open(os.path.join(REPO, 'archiv', 'website-footer-2026-12-04-menue-zoom-nachher.html'), encoding='utf-8').read().rstrip('\n')
NEU = open(os.path.join(REPO, 'archiv', 'website-footer-2026-12-04-menue-ohne-zoom-nachher.html'), encoding='utf-8').read().rstrip('\n')
CUBIC = 'cubic-bezier(0.65, 0, 0.35, 1)'
ST = """(function(){var R=document.documentElement,b=document.body,c=getComputedStyle(b),v=document.querySelector('.mw-veil'),k=document.querySelector('.menu-toggle-wrap'),p=document.querySelector('.menu-panel');
 var r=v.getBoundingClientRect(),vc=getComputedStyle(v),br=b.getBoundingClientRect(),f=p.firstElementChild;
 var fx=[].map.call(document.querySelectorAll('[data-fx]'),function(e){var q=e.getBoundingClientRect();return [Math.round(q.left),Math.round(q.top),Math.round(q.width),Math.round(q.height)]});
 return {open:R.classList.contains('menu-open'),fil:c.filter,sc:c.scale,tf:c.transform,wc:c.willChange,box:[Math.round(br.left*10)/10,Math.round(br.top*10)/10,Math.round(br.width*10)/10],sw:R.scrollWidth,sh:R.scrollHeight,ih:R.clientHeight,cw:R.clientWidth,y:Math.round(scrollY),
  v:[Math.round(r.left),Math.round(r.top),Math.round(r.width),Math.round(r.height)],op:+(+vc.opacity).toFixed(3),bf:vc.backdropFilter||vc.webkitBackdropFilter,vt:vc.transitionTimingFunction+' '+vc.transitionDuration,z:vc.zIndex,kz:getComputedStyle(k).zIndex,pz:getComputedStyle(p).zIndex,
  bt:getComputedStyle(f).transitionTimingFunction+' '+getComputedStyle(f).transitionDuration,kt:getComputedStyle(k).transitionTimingFunction.split('), ')[0]+')',next:b.nextElementSibling&&b.nextElementSibling.className,fx:fx,pd:getComputedStyle(p).display}})()"""
MARK = """(function(){var n=0,all=document.body.getElementsByTagName('*');for(var i=0;i<all.length;i++){var e=all[i],c=getComputedStyle(e);if(c.position!=='fixed'||c.display==='none')continue;e.setAttribute('data-fx',n++)}return n})()"""
# Verlauf je Bildzeit: Deckkraft des Schleiers, Deckkraft des ersten Knopfs, Lage des body
REC = """(function(ms){return new Promise(function(done){var b=document.body,v=document.querySelector('.mw-veil'),f=document.querySelector('.menu-panel').firstElementChild,t0=performance.now(),out=[];
 (function g(){var t=performance.now()-t0,r=b.getBoundingClientRect();out.push([Math.round(t),+(+getComputedStyle(v).opacity).toFixed(4),+(+getComputedStyle(f).opacity).toFixed(4),r.width/b.offsetWidth]);if(t<ms)requestAnimationFrame(g);else done(out)})()})})"""
def edges(im): return ImageStat.Stat(im.convert('L').filter(ImageFilter.FIND_EDGES)).mean[0]
async def shot(pg): return Image.open(io.BytesIO(await pg.screenshot())).convert('RGB')
def soll(ms, dur):   # cubic-bezier(.65,0,.35,1)
    x = min(1.0, max(0.0, ms / dur)); lo, hi = 0.0, 1.0
    for _ in range(50):
        t = (lo + hi) / 2
        if 3 * (1 - t) ** 2 * t * .65 + 3 * (1 - t) * t * t * .35 + t ** 3 < x: lo = t
        else: hi = t
    t = (lo + hi) / 2; return 3 * (1 - t) * t * t + t ** 3
def kurve(rec, i, dur, closing=False):   # grösste Abweichung von der Sollkurve bei bestem Startzeitpunkt (Uhr des Test-Browsers: −100 bis +250 ms)
    best = (9.0, 0)
    for d in range(-100, 255, 5):
        w = max(abs(((1 - r[i]) if closing else r[i]) - soll(r[0] - d, dur)) for r in rec)
        if w < best[0]: best = (w, d)
    return best
async def page(b, devn, W, H, mob, dpr, url, reduce=False):
    ctx = await b.new_context(viewport={'width': W, 'height': H}, has_touch=mob, is_mobile=mob, device_scale_factor=dpr, reduced_motion='reduce' if reduce else 'no-preference')
    pg = await ctx.new_page(); pg.errs = []; pg.ver = []; pg.swapped = []
    pg.on('pageerror', lambda e: pg.errs.append(str(e)[:140]))
    pg.on('console', lambda m: pg.errs.append('Konsole: ' + m.text[:120]) if m.type == 'error' and 'net::' not in m.text and 'Failed to load resource' not in m.text and 'Access to fetch' not in m.text else None)
    pg.on('request', lambda r: pg.ver.append(re.search(r'menueweich-([0-9.]+)\.js', r.url).group(1)) if 'menueweich-' in r.url else None)
    if LOCAL:
        async def js(route): await route.fulfill(status=200, content_type='application/javascript', body=MIN)
        await pg.route(re.compile(r'menueweich-'), js)
        async def doc(route):
            if route.request.resource_type != 'document': return await route.continue_()
            r = await route.fetch(); t = await r.text()
            if ALT in t: t = t.replace(ALT, NEU); pg.swapped.append(1)
            await route.fulfill(response=r, body=t)
        await pg.route(re.compile(re.escape(BASE)), doc)
    await pg.goto(BASE + url, wait_until='load'); await pg.wait_for_timeout(6500 if url in ('/', '/creator', '/singer', '/model-2027', '/alchemist-kurz') else 3000)
    if LOCAL and not pg.swapped: raise Exception('Footer nicht ersetzt: der Stand von 16:03 steht nicht in der Seite')
    return ctx, pg
OPEN = "document.querySelector('[data-menu-open]').click()"; CLOSE = "document.querySelector('[data-menu-close]').click()"
async def one(b, devn, W, H, mob, dpr, path):
    end = path.endswith('#ende'); url = path.replace('#ende', '')
    ctx, pg = await page(b, devn, W, H, mob, dpr, url)
    sh0 = await pg.evaluate('document.documentElement.scrollHeight')
    if sh0 > H * 1.5: await pg.evaluate('window.scrollTo(0, %d)' % (sh0 if end else 700)); await pg.wait_for_timeout(1200)
    nfx = await pg.evaluate(MARK); z = await pg.evaluate(ST); A = await shot(pg)
    await pg.evaluate(OPEN); ro = await pg.evaluate(REC + '(950)'); o = await pg.evaluate(ST); B = await shot(pg)
    if devn == 'Handy' and url in ('/mechanic', '/creator') and not end: B.save('weich-%s-%s.png' % (url.strip('/'), 'lokal' if LOCAL else 'echt'))
    if devn == 'Computer' and url == '/mechanic' and not end: B.save('weich-mechanic-pc-%s.png' % ('lokal' if LOCAL else 'echt'))
    await pg.evaluate(CLOSE); rc = await pg.evaluate(REC + '(950)'); await pg.wait_for_timeout(300); c = await pg.evaluate(ST); C = await shot(pg)
    v = o['v']; kv = kurve(ro, 1, 650); kb = kurve(ro, 2, 500); cv = kurve(rc, 1, 650, True); cb = kurve(rc, 2, 500, True)
    still = max(abs(r[3] - 1) for r in ro + rc)
    conds = {
        'offen': o['open'], 'body unberührt': all(s['fil'] == 'none' and s['sc'] == 'none' and s['tf'] == 'none' and s['wc'] == 'auto' for s in (z, o, c)) and still < 0.0005,
        'body am selben Platz': o['box'] == z['box'] and c['box'] == z['box'], 'Seite gleich gross (offen)': o['sw'] == z['sw'] and o['sh'] == z['sh'],
        'feste Elemente bleiben (offen)': o['fx'] == z['fx'] and c['fx'] == z['fx'], 'Scroll-Stelle gleich': o['y'] == z['y'] and c['y'] == z['y'],
        'Schleier deckt Bildschirm': v[0] <= 0 and v[0] + v[2] >= o['cw'] and v[1] <= (0 if o['y'] < 120 else -119) and v[1] + v[3] >= o['ih'] + (119 if o['y'] + o['ih'] + 120 <= z['sh'] else 0) - 0.5,
        'Schleier in der Seite': v[1] + o['y'] + v[3] <= o['sh'] + 0.5, 'voll da': o['op'] == 1, 'Unschärfe 18 px': 'blur(18px)' in (o['bf'] or ''),
        'Kurve Schleier': kv[0] < 0.08 and cv[0] < 0.08 and CUBIC in o['vt'] and '0.65s' in o['vt'], 'Kurve Knöpfe': kb[0] < 0.08 and cb[0] < 0.08 and CUBIC in o['bt'] and CUBIC in c['bt'] and '0.5s' in o['bt'],
        'Kurve Menü-Knopf': o['kt'] == CUBIC and c['kt'] == CUBIC, 'Ebene = Knopf': o['z'] == o['kz'] and int(o['pz']) > int(o['z']), 'gleich nach body': o['next'] == 'mw-veil',
        'zu': not c['open'] and c['op'] == 0 and c['v'][3] == 0 and c['pd'] == 'none', 'Seite wieder gleich': c['sw'] == z['sw'] and c['sh'] == z['sh'],
        'Bild unscharf': edges(B) < edges(A) * 0.8 or edges(A) < 2.2, 'Bild wieder wie vorher': abs(edges(C) - edges(A)) < edges(A) * 0.12 or url in ('/', '/alchemist-kurz'), 'fehlerfrei': not pg.errs}
    bad = [k for k in conds if not conds[k]]
    print('%-8s %-42s %s | MenueWeich %s | Schleier ±%.1f %% auf, ±%.1f %% zu | Knöpfe ±%.1f %% auf, ±%.1f %% zu | %s | Seite %dx%d | Schleier %s, gescrollt %d | fest: %d | Kanten %.1f/%.1f/%.1f | %s' % (
        devn, path, 'OK ' if not bad else 'FEHLT ' + str(bad), (pg.ver[:1] or ['?'])[0] + (' (lokal ersetzt)' if LOCAL else ''), kv[0] * 100, cv[0] * 100, kb[0] * 100, cb[0] * 100, o['bf'], z['sw'], z['sh'], o['v'], o['y'], nfx, edges(A), edges(B), edges(C), 'Fehler ' + str(pg.errs[:2]) if pg.errs else 'keine Fehler'), flush=True)
    await ctx.close(); return not bad
async def ablauf(b, devn, W, H, mob, dpr):
    ok = True
    # 1 Abschnitts-Knöpfe: gleiten sofort, landen genau
    ctx, pg = await page(b, devn, W, H, mob, dpr, '/mechanic')
    ls = await pg.evaluate("[].map.call(document.querySelectorAll('.menu-panel a[href]'),function(a,i){return [i,a.textContent.trim(),a.getAttribute('href')]}).filter(function(x){return x[2].charAt(0)==='#'})")
    res = []; good = len(ls) > 0
    for i, txt, h in ls:
        await pg.evaluate('window.scrollTo(0,0)'); await pg.wait_for_timeout(500)
        await pg.evaluate(OPEN); await pg.wait_for_timeout(900)
        await pg.evaluate("document.querySelectorAll('.menu-panel a[href]')[%d].click()" % i); await pg.wait_for_timeout(350); y1 = await pg.evaluate('Math.round(scrollY)'); await pg.wait_for_timeout(3000)
        r = await pg.evaluate("(function(){var t=document.getElementById(%r);return t?Math.round(t.getBoundingClientRect().top):null})()" % h[1:]); s = await pg.evaluate(ST)
        atend = s['y'] + s['ih'] >= s['sh'] - 2
        fine = r is not None and (abs(r) <= 1 or (atend and r > 0)) and not s['open'] and s['op'] == 0 and s['v'][3] == 0 and y1 > 0
        good = good and fine; res.append('«%s» %s px (nach 0,35 s schon %d px gerollt)%s' % (txt, r, y1, '' if fine else ' FEHLT'))
    print('%-8s Abschnitts-Knöpfe: %s | %s | %s' % (devn, 'OK' if good else 'FEHLT', ' · '.join(res), pg.errs or 'keine Fehler'), flush=True); ok = ok and good and not pg.errs
    # 2 Link auf eine andere Seite: Wechsel beginnt, wenn die Unschärfe weg ist
    await pg.evaluate('window.scrollTo(0,0)'); await pg.wait_for_timeout(400)
    link = await pg.evaluate("(function(){var a=[].filter.call(document.querySelectorAll('.menu-panel a[href]'),function(a){try{var u=new URL(a.href,location.href);return u.origin===location.origin&&!a.target&&u.pathname.replace(/\\/$/,'')!==location.pathname.replace(/\\/$/,'')&&u.pathname!=='/'}catch(e){return false}})[0];if(!a)return null;a.setAttribute('data-t','1');return [a.textContent.trim(),a.getAttribute('href')]})()")
    if link:
        await pg.evaluate(OPEN); await pg.wait_for_timeout(1000)
        await pg.evaluate("""(function(){addEventListener('beforeunload',function(){try{sessionStorage.setItem('mwT',JSON.stringify([Math.round(performance.now()-window.__t0),getComputedStyle(document.querySelector('.mw-veil')).opacity]))}catch(e){}});window.__t0=performance.now();document.querySelector('[data-t]').click()})()""")
        try: await pg.wait_for_url(re.compile(re.escape(link[1].split('#')[0])), timeout=8000)
        except Exception: pass
        await pg.wait_for_timeout(600)
        t = await pg.evaluate("(function(){try{return JSON.parse(sessionStorage.getItem('mwT'))}catch(e){return null}})()")
        good = bool(t) and 620 <= t[0] <= 800 and float(t[1]) <= 0.05
        print('%-8s Link «%s»: %s | Wechsel beginnt nach %s ms, Schleier dann %s | jetzt %s' % (devn, link[0], 'OK' if good else 'FEHLT', t and t[0], t and t[1], pg.url.replace(BASE, '')), flush=True); ok = ok and good
    await ctx.close()
    # 3 Tastatur und schnell zu/auf
    ctx, pg = await page(b, devn, W, H, mob, dpr, '/mechanic')
    await pg.evaluate("document.querySelector('[data-menu-open]').focus()"); await pg.keyboard.press('Enter'); await pg.wait_for_timeout(1000); o = await pg.evaluate(ST)
    foc = await pg.evaluate("!!document.activeElement.closest('.menu-panel')")
    await pg.keyboard.press('Escape'); await pg.wait_for_timeout(200); await pg.evaluate(OPEN); await pg.wait_for_timeout(1900); o2 = await pg.evaluate(ST)
    await pg.evaluate(CLOSE); await pg.wait_for_timeout(1100); c = await pg.evaluate(ST)
    good = o['open'] and o['op'] == 1 and foc and o2['open'] and o2['op'] == 1 and o2['v'][3] >= o2['ih'] and not c['open'] and c['v'][3] == 0 and not pg.errs
    print('%-8s Tastatur, schnell zu und wieder auf: %s | Fokus im Menü %s, wieder offen Schleier %s %s, danach zu Höhe %s' % (devn, 'OK' if good else 'FEHLT', foc, o2['op'], o2['v'], c['v'][3]), flush=True); ok = ok and good
    await ctx.close()
    # 4 Bewegung reduzieren
    ctx, pg = await page(b, devn, W, H, mob, dpr, '/mechanic', reduce=True)
    await pg.evaluate(OPEN); r = await pg.evaluate(REC + '(200)'); o = await pg.evaluate(ST); await pg.evaluate(CLOSE); await pg.wait_for_timeout(400); c = await pg.evaluate(ST)
    good = o['open'] and r[1][1] == 1 and r[1][2] == 1 and o['fil'] == 'none' and o['sc'] == 'none' and not c['open'] and c['op'] == 0 and c['v'][3] == 0 and not pg.errs
    print('%-8s «Bewegung reduzieren»: %s | Schleier und Knöpfe im ersten Bild da: %s/%s' % (devn, 'OK' if good else 'FEHLT', r[1][1], r[1][2]), flush=True); ok = ok and good
    await ctx.close(); return ok
async def main():
    ok = True
    async with async_playwright() as p:
        kw = {}; px = os.environ.get('HTTPS_PROXY')
        if px: kw['proxy'] = {'server': px}
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--ignore-certificate-errors'], **kw)
        for devn, W, H, mob, dpr in (('Handy', 393, 729, True, 3), ('Computer', 1440, 900, False, 2)):
            for path in PAGES:
                if path == 'ablauf': continue
                for tryn in range(3):
                    try: ok = (await one(b, devn, W, H, mob, dpr, path)) and ok; break
                    except Exception as e:
                        if tryn == 2: print(devn, path, 'ABBRUCH', str(e)[:200], flush=True); ok = False
            if len(sys.argv) <= 3 or 'ablauf' in PAGES:
                try: ok = (await ablauf(b, devn, W, H, mob, dpr)) and ok
                except Exception as e: print(devn, 'Ablauf ABBRUCH', str(e)[:300], flush=True); ok = False
        await b.close()
    print('ALLES OK' if ok else 'NICHT ALLES OK')
asyncio.run(main())

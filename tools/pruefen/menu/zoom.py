# MenueWeich 1.15.0: Schleier (Unschärfe) + Zoom am body, sanfter Start. Aufruf: zoom.py <Basis> [lokal|echt] [Seiten] [reduziert]
#   lokal = neuer Footer-Block und menue-weich.min.js aus dem Repo werden über die Seite von <Basis> gelegt (vor dem Veröffentlichen)
#   echt  = prüft, was <Basis> wirklich ausliefert (nach dem Veröffentlichen)
# Geprüft wird je Seite, Handy und Computer: kein Filter am body, Zoom-Stärke, sanfter Start (Verlauf Bild für Bild), Schleier deckt den
# Bildschirm, Seite nach dem Schliessen wieder gleich gross, fest stehende Elemente wieder am alten Platz, Scroll-Stelle gleich, keine Fehler.
# Bildzeiten sind im Test-Chrome unruhig: der Verlauf zeigt die Form der Kurve, kein Ruckeln am iPhone.
import asyncio, re, sys, io, os
from playwright.async_api import async_playwright
from PIL import Image, ImageFilter, ImageStat
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
BASE = sys.argv[1]; LOCAL = len(sys.argv) > 2 and sys.argv[2] == 'lokal'
REDUCE = 'reduziert' in sys.argv
PAGES = ['/', '/creator', '/singer', '/model-2027', '/alchemist', '/alchemist-kurz', '/mechanic', '/mechanic#ende', '/creator-projects/trash-art-book', '/creator-projects/kuota-bike-design#ende', '/alchemist-projects/kuota-bike-design']
if len(sys.argv) > 3 and sys.argv[3] not in ('reduziert', '-'): PAGES = sys.argv[3].split(',')
MIN = open(os.path.join(REPO, 'menue-weich.min.js'), encoding='utf-8').read()
ALT = open(os.path.join(REPO, 'archiv', 'website-footer-2026-12-04-menue-zoom-vorher.html'), encoding='utf-8').read().rstrip('\n')
NEU_PFAD = os.environ.get('FOOTER_NEU', os.path.join(REPO, 'archiv', 'website-footer-2026-12-04-menue-zoom-nachher.html'))
NEU = open(NEU_PFAD, encoding='utf-8').read().rstrip('\n') if LOCAL else ''
ST = """(function(){var R=document.documentElement,b=document.body,c=getComputedStyle(b),v=document.querySelector('.mw-veil'),k=document.querySelector('.menu-toggle-wrap'),p=document.querySelector('.menu-panel');
 var r=v?v.getBoundingClientRect():null,vc=v?getComputedStyle(v):null,br=b.getBoundingClientRect();
 var fx=[].map.call(document.querySelectorAll('[data-fx]'),function(e){var q=e.getBoundingClientRect();return [Math.round(q.left),Math.round(q.top),Math.round(q.width),Math.round(q.height)]});
 return {open:R.classList.contains('menu-open'),fil:c.filter,sc:c.scale,sw:R.scrollWidth,sh:R.scrollHeight,iw:innerWidth,ih:R.clientHeight,cw:R.clientWidth,y:Math.round(scrollY),
  bw:Math.round(br.width*1000/b.offsetWidth)/1000,ms:getComputedStyle(R).getPropertyValue('--menu-scale').trim(),
  v:r?[Math.round(r.left),Math.round(r.top),Math.round(r.width),Math.round(r.height)]:null,op:vc?+(+vc.opacity).toFixed(3):null,bf:vc?(vc.backdropFilter||vc.webkitBackdropFilter):null,z:vc?vc.zIndex:null,kz:k?getComputedStyle(k).zIndex:null,pz:p?getComputedStyle(p).zIndex:null,
  next:b.nextElementSibling&&b.nextElementSibling.className,fx:fx,far:matchMedia('(pointer:coarse)').matches,pd:p?getComputedStyle(p).display:null}})()"""
MARK = """(function(){var n=0,all=document.body.getElementsByTagName('*'),out=[];for(var i=0;i<all.length;i++){var e=all[i],c=getComputedStyle(e);if(c.position!=='fixed'||c.display==='none')continue;e.setAttribute('data-fx',n++);out.push((e.className&&e.className.baseVal===undefined?e.className:e.tagName).toString().slice(0,30))}return out})()"""
# Verlauf: jede Bildzeit die tatsächliche Vergrösserung des body (aus seinem Kasten) und die Deckkraft des Schleiers
REC = """(function(ms){return new Promise(function(done){var b=document.body,v=document.querySelector('.mw-veil'),t0=performance.now(),out=[];
 (function f(){var t=performance.now()-t0;out.push([Math.round(t),Math.round(b.getBoundingClientRect().width*10000/b.offsetWidth)/10000,v?+(+getComputedStyle(v).opacity).toFixed(4):-1]);if(t<ms)requestAnimationFrame(f);else done(out)})()})})"""
def edges(im): return ImageStat.Stat(im.convert('L').filter(ImageFilter.FIND_EDGES)).mean[0]
async def shot(pg): return Image.open(io.BytesIO(await pg.screenshot())).convert('RGB')
def at(rec, ms, i):   # Wert zur Zeit ms (nächstes Bild)
    return min(rec, key=lambda r: abs(r[0] - ms))[i]
def soll(ms, dur=650.0, x1=.65, y1=0.0, x2=.35, y2=1.0):   # Sollkurve cubic-bezier(.65,0,.35,1) über 650 ms
    x = min(1.0, max(0.0, ms / dur)); lo, hi = 0.0, 1.0
    for _ in range(50):
        t = (lo + hi) / 2
        if 3 * (1 - t) ** 2 * t * x1 + 3 * (1 - t) * t * t * x2 + t ** 3 < x: lo = t
        else: hi = t
    t = (lo + hi) / 2
    return 3 * (1 - t) ** 2 * t * y1 + 3 * (1 - t) * t * t * y2 + t ** 3
def kurve(rec, span, closing=False):
    # Form der Kurve: grösste Abweichung von der Sollkurve, wenn man ihren Start auf den besten Zeitpunkt legt. Im Test-Chrome beginnt der
    # Übergang je nach Bildzeit bis 250 ms nach dem Klick (ein Bild dauert am Computer bis 90 ms); das ist die Uhr des Test-Browsers.
    # Bis 100 ms davor ist auch möglich: Klick und Aufzeichnung sind zwei Aufrufe, auf schweren Seiten liegt Zeit dazwischen.
    best = (9.0, 0)
    for d in range(-100, 255, 5):
        w = 0.0
        for t, sc, _ in rec:
            p = (sc - 1) / span if span else 0
            if closing: p = 1 - p
            w = max(w, abs(p - soll(t - d)))
        if w < best[0]: best = (w, d)
    return best
async def one(b, devn, W, H, mob, dpr, path):
    ctx = await b.new_context(viewport={'width': W, 'height': H}, has_touch=mob, is_mobile=mob, device_scale_factor=dpr, reduced_motion='reduce' if REDUCE else 'no-preference')
    pg = await ctx.new_page(); errs = []; ver = []; swapped = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:140]))
    pg.on('console', lambda m: errs.append('Konsole: ' + m.text[:120]) if m.type == 'error' and 'net::' not in m.text and 'Failed to load resource' not in m.text and 'Access to fetch' not in m.text else None)
    pg.on('request', lambda r: ver.append(r.url.split('%2F')[-1]) if 'menueweich' in r.url else None)
    if LOCAL:
        async def js(route): await route.fulfill(status=200, content_type='application/javascript', body=MIN)
        await pg.route(re.compile(r'menueweich-'), js)
        async def doc(route):
            if route.request.resource_type != 'document': return await route.continue_()
            r = await route.fetch(); t = await r.text()
            if ALT in t: t = t.replace(ALT, NEU); swapped.append(1)
            await route.fulfill(response=r, body=t)
        await pg.route(re.compile(re.escape(BASE)), doc)
    end = path.endswith('#ende'); url = path.replace('#ende', '')
    await pg.goto(BASE + url, wait_until='load'); await pg.wait_for_timeout(6500 if url in ('/', '/creator', '/singer', '/model-2027', '/alchemist-kurz') else 3000)
    if LOCAL and not swapped: print(devn, path, 'FOOTER NICHT ERSETZT (alter Block nicht gefunden)'); await ctx.close(); return False
    sh0 = await pg.evaluate('document.documentElement.scrollHeight')
    long = sh0 > H * 1.5
    if long: await pg.evaluate('window.scrollTo(0, %d)' % (sh0 if end else 700)); await pg.wait_for_timeout(1200)
    if not await pg.evaluate("!!document.querySelector('[data-menu-open]')"): print(devn, path, 'kein Menü-Knopf'); await ctx.close(); return True
    fxn = await pg.evaluate(MARK)
    z = await pg.evaluate(ST); A = await shot(pg)
    await pg.evaluate("document.querySelector('[data-menu-open]').click()")
    ro = await pg.evaluate(REC + '(1000)'); o = await pg.evaluate(ST); B = await shot(pg)
    if devn == 'Handy' and url in ('/mechanic', '/creator') and not REDUCE: B.save('zoom-%s%s-%s.png' % (url.strip('/'), '-ende' if end else '', 'lokal' if LOCAL else 'echt'))
    if devn == 'Computer' and url == '/mechanic' and not end and not REDUCE: B.save('zoom-mechanic-pc-%s.png' % ('lokal' if LOCAL else 'echt'))
    await pg.evaluate("document.querySelector('[data-menu-close]').click()")
    rc = await pg.evaluate(REC + '(1000)'); await pg.wait_for_timeout(300); c = await pg.evaluate(ST); C = await shot(pg)
    want = float(o['ms'] or 0); v = o['v'] or [0, 0, 0, 0]
    span = want - 1
    def prog(rec, ms, closing=False):
        s = at(rec, ms, 1); p = (s - 1) / span if span else 0
        return (1 - p) if closing else p
    grow = o['sh'] - z['sh']
    if REDUCE:
        conds = {'offen': o['open'], 'kein Filter': o['fil'] == 'none', 'kein Zoom': o['sc'] == 'none' and o['bw'] == 1, 'Unschärfe sofort': ro[1][2] == 1 and o['op'] == 1,
                 'zu': not c['open'] and c['op'] == 0 and c['v'][3] == 0, 'Seite wieder gleich': c['sw'] == z['sw'] and c['sh'] == z['sh'], 'fehlerfrei': not errs}
    else:
        conds = {
            'offen': o['open'], 'kein Filter am body': o['fil'] == 'none',
            'Zoom-Stärke': abs(o['bw'] - want) < 0.002 and want > 1.02,
            'sanfter Start': prog(ro, 83) < 0.06, 'Kurve beim Öffnen': kurve(ro, span)[0] < 0.08, 'fertig': prog(ro, 900) > 0.985,
            'Schleier läuft mit': max(abs(r[2] - (r[1] - 1) / span) for r in ro) < 0.12,
            'schliesst sanft': prog(rc, 83, True) < 0.06 and prog(rc, 900, True) > 0.985, 'Kurve beim Schliessen': kurve(rc, span, True)[0] < 0.08,
            'Schleier deckt Bildschirm': v[0] <= 0 and v[0] + v[2] >= o['cw'] and v[1] <= (0 if o['y'] < 120 else -119) and v[1] + v[3] >= o['ih'] + (119 if (o['far'] or o['y'] + o['ih'] + 120 <= z['sh']) else 0) - 0.5,
            'Schleier am Seitenende': (v[1] + v[3] >= o['ih'] + 119) if o['far'] else (v[1] + o['y'] + v[3] <= o['sh']),
            'voll da': o['op'] == 1, 'Unschärfe': 'blur(10px)' in (o['bf'] or ''), 'Ebene = Knopf': o['z'] == o['kz'] and int(o['pz']) > int(o['z']),
            'gleich nach body': o['next'] == 'mw-veil', 'zu': not c['open'] and c['op'] == 0 and c['v'][3] == 0 and c['sc'] in ('none', '1'),
            'Seite wieder gleich': c['sw'] == z['sw'] and c['sh'] == z['sh'], 'Scroll-Stelle gleich': c['y'] == z['y'] and o['y'] == z['y'],
            'feste Elemente zurück': c['fx'] == z['fx'], 'Menü weg': c['pd'] == 'none',
            'Bild unscharf': edges(B) < edges(A) * 0.8 or edges(A) < 2.2, 'Bild wieder wie vorher': abs(edges(C) - edges(A)) < edges(A) * 0.12 or url in ('/', '/alchemist-kurz'), 'fehlerfrei': not errs}
    bad = [k for k in conds if not conds[k]]
    print('%-8s %-42s %s | %s | Zoom %.3f (soll %s) | Start 83 ms %4.1f %%, Kurve ±%.1f %% (Start +%d ms, %d Bilder) | zu 83 ms %4.1f %%, ±%.1f %% (+%d ms) | Seite %dx%d, offen +%d px | Schleier %s, gescrollt %d | fest: %s | Kanten %.1f/%.1f/%.1f | %s' % (
        devn, path + (' (reduziert)' if REDUCE else ''), 'OK ' if not bad else 'FEHLT ' + str(bad), (ver[:1] or ['?'])[0][:22], o['bw'], o['ms'], prog(ro, 83) * 100, kurve(ro, span)[0] * 100, kurve(ro, span)[1], len(ro), prog(rc, 83, True) * 100, kurve(rc, span, True)[0] * 100, kurve(rc, span, True)[1],
        z['sw'], z['sh'], grow, o['v'], o['y'], ','.join(fxn) or '–', edges(A), edges(B), edges(C), 'Fehler ' + str(errs[:2]) if errs else 'keine Fehler'), flush=True)
    await ctx.close(); return not bad
async def main():
    ok = True
    async with async_playwright() as p:
        kw = {}; px = os.environ.get('HTTPS_PROXY')
        if px: kw['proxy'] = {'server': px}
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--ignore-certificate-errors'], **kw)
        for devn, W, H, mob, dpr in (('Handy', 393, 729, True, 3), ('Computer', 1440, 900, False, 2)):
            for path in PAGES:
                for tryn in range(3):
                    try: ok = (await one(b, devn, W, H, mob, dpr, path)) and ok; break
                    except Exception as e:
                        if tryn == 2: print(devn, path, 'ABBRUCH', str(e)[:200], flush=True); ok = False
        await b.close()
    print('ALLES OK' if ok else 'NICHT ALLES OK')
asyncio.run(main())

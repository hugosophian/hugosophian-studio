#!/usr/bin/env python3
"""Automatische Prüfung der Homepage (home.js) vor jeder Veröffentlichung.

Aufruf (im Repo-Ordner):   python3 tests/run.py            prüfen
                           python3 tests/run.py --update   Vergleichsbilder neu setzen (nach gewollten Änderungen)

Was geprüft wird (Handy 390 × 780, doppelte Auflösung, fester Zufall, virtuelle Uhr = jedes Mal genau gleich):
  1. keine JavaScript-Fehler, beide Shader übersetzen
  2. Andocken: Effekt-Leinwand sitzt direkt im Bild (keine Kopie), jedes Foto wird nur einmal hochgeladen
  3. Wischen: kein neuer Textur-Upload pro Bild (Bildtexturen)
  4. Tippen öffnet About, Schliessen: weisse Seite springt nicht zurück (kein Blitz)
  5. Bildvergleich mit Gitterbild (Andocken, Welle): Falten, Linien, Doppelkanten fallen als Abweichung auf
  6. Computer (1440 × 900, Maus): beim Wechsel der offenen Spalte läuft kein Foto kurz zurück, das Foto deckt seine Fläche
  7. Bildtakt mit 4-fach gebremster CPU (Hinweis, kein Abbruch)
  8. TV-Aus: schwarze Maske geht zu, die Seite darunter bleibt unberührt; den Code gibt es nur noch einmal (Unterbau kern.js, hs.crt)
Die Testseite lädt seit dem Umbau auf Barba.js (5.12.2026) den Unterbau (kern.js) und darin home.js als Modul «start».
Braucht: pip install playwright pillow numpy  ·  Chrome unter /usr/bin/google-chrome (oder Umgebungsvariable CHROME)
"""
import asyncio, functools, http.server, math, os, socketserver, sys, threading
import numpy as np
from PIL import Image
from playwright.async_api import async_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = os.path.join(ROOT, 'tests', 'baseline')
OUT = os.path.join(ROOT, 'tests', 'out')
UPDATE = '--update' in sys.argv
CHROME = os.environ.get('CHROME', '/usr/bin/google-chrome')
TOL = 2.5   # mittlere Abweichung pro Pixel (0–255), ab der ein Bild als verändert gilt

INIT = """(function(){var s=12345;Math.random=function(){s=(s*16807)%2147483647;return (s-1)/2147483646;};
window.__up=0;window.__copy=0;window.__sh=[];
var T=WebGLRenderingContext.prototype.texImage2D;WebGLRenderingContext.prototype.texImage2D=function(){window.__up++;return T.apply(this,arguments)};
var G=WebGLRenderingContext.prototype.getShaderParameter;WebGLRenderingContext.prototype.getShaderParameter=function(x,p){var r=G.apply(this,arguments);if(p===this.COMPILE_STATUS)window.__sh.push(!!r);return r};
var D=CanvasRenderingContext2D.prototype.drawImage;CanvasRenderingContext2D.prototype.drawImage=function(a){if(a&&a.className==='hp-ripple')window.__copy++;return D.apply(this,arguments)};})()"""

results = []
def check(name, ok, info=''):
    results.append((name, ok, info))
    print(('OK   ' if ok else 'FEHLER ') + name + (('  ·  ' + info) if info else ''))

# Seit dem Umbau auf Barba.js holt die Startseite die Galerie über den Unterbau (hs.vorladen). Der Unterbau nimmt nur Seiten an, die es gibt:
# Darum antwortet der Test-Server auf die Adressen der Bereiche mit einer kleinen Seite (Element «Seite» ohne eigenes Skript).
BEREICH = ('<!DOCTYPE html><html><head><title>Bereich</title></head><body><div data-barba="container" data-barba-namespace="probe">'
           '<section data-lib><a class="lib-card" href="/x"><img class="lib-img" src="/tests/fixtures/img/alch.jpg" alt=""></a></section></div></body></html>').encode()
def serve():
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
        def do_GET(self):
            if self.path.split('?')[0].rstrip('/') in ('/creator', '/singer', '/model-2027', '/alchemist', '/mechanic'):
                self.send_response(200); self.send_header('Content-Type', 'text/html; charset=utf-8'); self.send_header('Content-Length', str(len(BEREICH))); self.end_headers(); self.wfile.write(BEREICH); return
            return super().do_GET()
    h = functools.partial(Q, directory=ROOT)
    s = socketserver.TCPServer(('127.0.0.1', 0), h)
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s, s.server_address[1]

def compare(name, path):
    os.makedirs(BASE, exist_ok=True)
    ref = os.path.join(BASE, name + '.png')
    if UPDATE or not os.path.exists(ref):
        Image.open(path).save(ref); check('Bild ' + name, True, 'Vergleichsbild gesetzt'); return
    a = np.asarray(Image.open(path).convert('L'), float); b = np.asarray(Image.open(ref).convert('L'), float)
    if a.shape != b.shape: check('Bild ' + name, False, 'andere Grösse'); return
    d = np.abs(a - b).mean()
    check('Bild ' + name, d <= TOL, 'Abweichung %.2f (Grenze %.1f) – bei gewollter Änderung: --update' % (d, TOL))

async def frames(pg, ms):   # virtuelle Uhr in Bildschritten vorstellen
    for _ in range(int(ms / 16)):
        await pg.clock.run_for(16)

async def main():
    os.makedirs(OUT, exist_ok=True)
    srv, port = serve()
    url = 'http://127.0.0.1:%d/tests/fixtures/homepage.html' % port
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME, args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        ctx = await b.new_context(viewport={'width': 390, 'height': 780}, is_mobile=True, has_touch=True, device_scale_factor=2)
        pg = await ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.add_init_script(INIT)
        await pg.clock.install(time=0); await pg.clock.pause_at(1000)   # Uhr steht, bis die Prüfung sie vorstellt
        # 2.12.2026: Die Andock-Welle ist beim Laden aus (CONFIG.ldWave, Hugo 13:13). Ihr Code bleibt; ?hp-dock=1 schaltet sie für diese Prüfungen ein.
        await pg.goto(url + '?hp-dock=1'); await pg.wait_for_timeout(3000)   # Bilder laden und entpacken (echte Zeit, Uhr steht)
        await frames(pg, 1800)
        sh = await pg.evaluate('__sh'); check('Shader übersetzen', len(sh) >= 2 and all(sh), str(sh))
        # Andocken
        par = None
        for k, t in enumerate((800, 250, 450)):
            await frames(pg, t)
            path = os.path.join(OUT, 'andocken-%d.png' % k); await pg.screenshot(path=path); compare('andocken-%d' % k, path)
            pk = await pg.evaluate("(()=>{var c=document.querySelector('.hp-ripple');return c&&c.parentNode?c.parentNode.className:'-'})()")
            if 'hp-slide' in pk: par = pk
        check('Andocken: Leinwand direkt im Bild', par is not None and 'hp-slide' in par, str(par))
        up0, cp0 = await pg.evaluate('[__up,__copy]')
        nimg = await pg.evaluate("document.querySelectorAll('.hp-slide img').length")
        check('Andocken: Uploads nur einmal je Foto', up0 <= nimg + 3, 'Uploads %d bei %d Fotos, Kopien %d' % (up0, nimg, cp0))   # Bildtexturen: jedes Foto einmal (20:54), sonst wenige
        await frames(pg, 5500)
        # Welle beim Wischen
        # Finger im Takt der virtuellen Uhr (Ereignisse direkt in der Seite – so jedes Mal genau gleich)
        await pg.evaluate("""window.__t=function(tp,x,y){var el=document.elementFromPoint(x,y)||document.body,o={bubbles:true,cancelable:true,composed:true};
          var pm={touchStart:'pointerdown',touchMove:'pointermove',touchEnd:'pointerup'}[tp],tm={touchStart:'touchstart',touchMove:'touchmove',touchEnd:'touchend'}[tp];
          var tg=window.__tg||(window.__tg=el);if(tp==='touchStart')window.__tg=tg=el;
          var t=new Touch({identifier:1,target:tg,clientX:x,clientY:y}),L=tp==='touchEnd'?[]:[t];
          tg.dispatchEvent(new TouchEvent(tm,Object.assign({touches:L,targetTouches:L,changedTouches:[t]},o)));
          tg.dispatchEvent(new PointerEvent(pm,Object.assign({pointerId:1,pointerType:'touch',isPrimary:true,clientX:x,clientY:y,button:0,buttons:tp==='touchEnd'?0:1},o)));};0""")
        last = [0, 0]
        async def touch(tp, pts):
            if pts: last[0], last[1] = pts[0]['x'], pts[0]['y']
            await pg.evaluate("__t('%s',%d,%d)" % (tp, last[0], last[1]))
        u1 = await pg.evaluate('__up')
        await touch('touchStart', [{'x': 120, 'y': 500}])
        for i in range(1, 25):
            await touch('touchMove', [{'x': 120 + 6 * i, 'y': 500 - 9 * i}]); await frames(pg, 16)
        path = os.path.join(OUT, 'welle.png'); await pg.screenshot(path=path); compare('welle', path)
        u2 = await pg.evaluate('__up')
        check('Wischen: kein Upload pro Bild', u2 - u1 <= 2, '%d Uploads in 24 Bildern' % (u2 - u1))
        await touch('touchEnd', []); await frames(pg, 6500)
        # Tippen → About, Schliessen ohne Blitz
        await touch('touchStart', [{'x': 200, 'y': 350}]); await frames(pg, 48); await touch('touchEnd', [])
        await frames(pg, 2000)
        isinfo = await pg.evaluate("document.querySelector('[data-hp]').classList.contains('is-info')")
        check('Tippen öffnet About', isinfo)
        await pg.keyboard.press('Escape')
        jumped = False; seen = 0
        for _ in range(140):
            await frames(pg, 16)
            x = await pg.evaluate("Math.round(document.querySelector('.hp-info-bg').getBoundingClientRect().left)")
            seen = max(seen, x)
            if seen >= 380 and x < 380: jumped = True
        check('Schliessen ohne Blitz', not jumped and seen >= 380, 'weisse Seite zuletzt bei %d px' % x)
        check('keine JavaScript-Fehler', not errs, '; '.join(errs)[:300])
        await b.close()

        # Handy, Bewegung Bild für Bild (30.11., nachts – Hugos Aufnahmen vom iPhone): Loslassen ohne Satz, Schriftzug nie schwarz über dem Foto,
        # Galerie wird erst in Ruhe vorgeladen. Ohne requestIdleCallback, wie auf dem iPhone.
        b = await p.chromium.launch(executable_path=CHROME, args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        ctx = await b.new_context(viewport={'width': 390, 'height': 780}, is_mobile=True, has_touch=True, device_scale_factor=2)
        pg = await ctx.new_page(); herr = []
        pg.on('pageerror', lambda e: herr.append(str(e)))
        await pg.add_init_script(INIT)
        await pg.add_init_script("""try{delete window.requestIdleCallback}catch(e){};window.requestIdleCallback=undefined;window.__parse=[];
          (function(){var P=DOMParser.prototype.parseFromString;DOMParser.prototype.parseFromString=function(){window.__parse.push(performance.now());return P.apply(this,arguments)};})();
          window.__lq=0;(function(){function g(proto,p){var d=Object.getOwnPropertyDescriptor(proto,p);if(!d||!d.get)return;Object.defineProperty(proto,p,{get:function(){window.__lq++;return d.get.call(this)},set:d.set,configurable:true});}
            ['offsetLeft','offsetWidth','offsetHeight'].forEach(function(p){g(HTMLElement.prototype,p)});['clientWidth','clientHeight'].forEach(function(p){g(Element.prototype,p)});})();
          window.__p=function(k,x,y,win){var el=win?window:(document.elementFromPoint(x,y)||document.body);
            el.dispatchEvent(new PointerEvent(k,{bubbles:true,cancelable:true,composed:true,pointerId:7,pointerType:'touch',isPrimary:true,button:0,buttons:k==='pointerup'?0:1,clientX:x,clientY:y}));};
          window.__s=function(){var r=document.querySelector('[data-hp]'),v=[].filter.call(r.querySelectorAll('.hp-slide'),function(s){return s.classList.contains('is-vis')});
            var top=Math.min.apply(0,v.map(function(s){return s.getBoundingClientRect().top})),m=v[0].querySelector('.hp-media'),t=getComputedStyle(m).transform;
            var br=r.querySelector('.hp-brand'),pn=r.querySelector('.hp-info-panel');
            return [top,t&&t!=='none'?+t.split('(')[1].split(',')[0]:1,br&&br.classList.contains('hp-on-white')?1:0,br?br.getBoundingClientRect().left:0,pn?pn.getBoundingClientRect().left:999,performance.now()];};""")
        await pg.clock.install(time=0); await pg.clock.pause_at(1000)
        await pg.goto(url); await pg.wait_for_timeout(3000)
        await frames(pg, 6000)
        seq = []
        async def fr(n):
            for _ in range(n):
                await pg.clock.run_for(16); seq.append(await pg.evaluate('__s()'))
        await pg.evaluate("__p('pointerdown',200,520)"); await fr(2)
        for i in range(1, 11):
            await pg.evaluate("__p('pointermove',200,%d,1)" % (520 - 17 * i)); await fr(1)
        await pg.evaluate("__p('pointerup',200,350,1)"); k0 = len(seq); await pg.evaluate('__lq=0'); await fr(110); lq1 = await pg.evaluate('__lq')
        pos = [q[0] for q in seq]; vel = [pos[i] - pos[i - 1] for i in range(1, len(pos))]
        # nur bis das obere Bild verschwindet (danach misst top das nächste Bild)
        end = next((i for i in range(k0, len(vel)) if abs(vel[i]) > 300), len(vel))
        acc = [abs(vel[i] - vel[i - 1]) for i in range(k0 - 1, min(end, k0 + 14))]
        zs = [abs(seq[i][1] - seq[i - 1][1]) for i in range(k0, min(end, k0 + 14))]
        check('Handy: Loslassen ohne Satz', bool(acc) and max(acc) <= 8 and max(zs) <= 0.012 and abs(pos[-1]) < 1,
              'grösster Ruck %.1f px je Bild² (Grenze 8, früher 31), grösster Zoom-Schritt %.4f (Grenze 0.012, früher 0.033)' % (max(acc) if acc else -1, max(zs) if zs else -1))
        # Textfläche auf dem zweiten Bild (Galerie-Bereich) öffnen
        await frames(pg, 1500)
        seq = []; t_open = (await pg.evaluate('performance.now()'))
        await pg.evaluate("__p('pointerdown',200,380)"); await fr(2); await pg.evaluate("__p('pointerup',200,380,1)"); await fr(3); await pg.evaluate('__lq=0'); await fr(257); lq2 = await pg.evaluate('__lq')
        isinfo = await pg.evaluate("document.querySelector('[data-hp]').classList.contains('is-info')")
        early = [q for q in seq if q[2] and q[4] > q[3] + 0.5]
        check('Handy: Schriftzug nie schwarz über dem Foto', isinfo and not early and seq[-1][2] == 1, 'offen %s, zu früh dunkel in %d Bildern, am Ende dunkel %s' % (isinfo, len(early), seq[-1][2] == 1))
        ps = [x - t_open for x in (await pg.evaluate('__parse')) if x >= t_open]
        check('Handy: Galerie wird erst in Ruhe vorgeladen', len(ps) >= 1 and min(ps) >= 1500, 'gelesen %s ms nach dem Tippen (Seite geht 1500 ms auf; früher nach rund 100 ms)' % ', '.join('%d' % x for x in ps))
        # 1.12.: Im Takt fragt die Seite am Handy keine Grössen mehr ab (früher in jedem Bild Breite und Höhe der Bühne, beim Öffnen dazu die Lage des Schriftzugs)
        check('Handy: im Takt keine Abfrage der Grösse', lq1 <= 20 and lq2 <= 50, 'nach dem Loslassen %d Abfragen in 110 Bildern (Grenze 20), beim Öffnen %d in 257 Bildern (Grenze 50)' % (lq1, lq2))
        # 2.12.2026, TV-Aus als Maske (Hugo 10:29): Zwei schwarze Flächen gehen von oben und unten zu, die Seite darunter bleibt bis zum Schluss
        # unberührt (kein Stauchen, kein Ausblenden) und geht erst auf «aus», wenn sie ganz verdeckt ist. Die Textfläche ist hier noch offen;
        # «Galerie öffnen» löst das Abschalten aus. Die Animationen werden angehalten und von Hand auf einen Zeitpunkt gestellt.
        tv = await pg.evaluate("""(function(){var R=document.documentElement,b=document.body,H=innerHeight,before=new Set(document.getAnimations());
          var a=[].filter.call(document.querySelectorAll('[data-hp] .hp-info-go'),function(x){var r=x.getBoundingClientRect();return r.width>0&&r.left>=0&&r.right<=innerWidth&&r.top>=0&&r.bottom<=H})[0];
          if(!a)return null; a.click();
          var as=document.getAnimations().filter(function(x){return !before.has(x)}); as.forEach(function(x){x.pause()}); window.__tv=as;
          var bars=document.querySelectorAll('.hp-crt > .hp-crt-bar');
          function st(t){as.forEach(function(x){x.currentTime=t});var cs=getComputedStyle(b);return [bars.length===2?Math.round(bars[0].getBoundingClientRect().height):-1,bars.length===2?Math.round(H-bars[1].getBoundingClientRect().top):-1,cs.transform,cs.opacity,R.classList.contains('hp-crt-on')?1:0];}
          return {H:H,n:bars.length,s:[st(0),st(110),st(176),st(219)]};})()""")
        ok_tv = bool(tv) and tv['n'] == 2
        if ok_tv:
            S = tv['s']; half = tv['H'] / 2
            ok_tv = (S[0][0] == 0 and S[0][1] == 0 and S[0][0] < S[1][0] < S[2][0] < S[3][0] and S[0][1] < S[1][1] < S[2][1] < S[3][1] and S[3][0] >= half - 4 and S[3][1] >= half - 4
                     and all(q[2] == 'none' and q[3] == '1' and q[4] == 0 for q in S))
        await pg.evaluate("window.__tv && window.__tv.forEach(function(x){try{x.finish()}catch(e){}})"); await pg.wait_for_timeout(250)
        # (Seit dem Umbau schreibt Barba die neue Adresse sofort in den Verlauf; ob die Seite noch steht, zeigt darum der Abschnitt [data-hp] selbst.)
        off = await pg.evaluate("[document.documentElement.classList.contains('hp-crt-on'), getComputedStyle(document.body).opacity, document.querySelector('[data-hp]') ? 'homepage.html' : 'weg']")
        check('TV-Aus: Maske geht zu, Seite bleibt unberührt', ok_tv and off[0] and off[1] == '0' and off[2].endswith('homepage.html'),
              'Flächen %s, Höhen oben/unten bei 0/110/176/219 ms: %s, body währenddessen unverändert: %s, danach aus: %s' % (tv and tv['n'], tv and [(q[0], q[1]) for q in tv['s']], tv and all(q[2] == 'none' and q[3] == '1' for q in tv['s']), off))
        # 2.12.2026 (Hugo 13:13): Beim Andocken nur noch der Aufprall (das Bild federt), keine Welle – die Effekt-Fläche bleibt aus,
        # das Foto steht sofort selbst da (scharf). Frische Seite ohne Schalter, in kleinen Schritten bis zum Andocken.
        pg2 = await ctx.new_page(); err2 = []
        pg2.on('pageerror', lambda e: err2.append(str(e)))
        await pg2.add_init_script(INIT)
        await pg2.clock.install(time=0); await pg2.clock.pause_at(1000)
        await pg2.goto(url); await pg2.wait_for_timeout(3000)
        hit = None; fx_on = 0; steps = 0
        for i in range(160):
            await frames(pg2, 50); steps += 1
            st2 = await pg2.evaluate("""(()=>{var R=document.documentElement,r=document.querySelector('[data-hp]'),c=document.querySelector('.hp-ripple'),f=document.querySelectorAll('.hp-fx').length;
              return [R.classList.contains('hp-ldpre')?1:0, r&&r.classList.contains('hp-dock-hit')?1:0, (c&&c.parentNode&&/hp-slide/.test(c.parentNode.className)?1:0)+f]})()""")
            if hit is None and st2[0] == 0: hit = (i, st2[1])
            if hit is not None: fx_on += st2[2]
            if hit is not None and i - hit[0] >= 30: break
        check('Laden: nach dem Andocken nur der Aufprall, keine Effekt-Fläche', hit is not None and hit[1] == 1 and fx_on == 0 and not err2,
              'angedockt nach %s Schritten, Aufprall läuft: %s, Effekt-Fläche im Bild in den 1.5 s danach: %d-mal, Fehler %s' % (hit and hit[0], hit and hit[1], fx_on, err2[:1]))
        await pg2.close()
        # Seit dem Umbau auf Barba.js (5.12.2026) gibt es den Fernseher nur noch einmal: im Unterbau (src/kern/20-crt.js → hs.crt).
        def hat(datei): return 'function crtOff' in open(os.path.join(ROOT, datei), encoding='utf-8').read()
        check('TV-Aus: nur noch eine Fassung (Unterbau)', hat('kern.js') and not hat('home.js') and not hat('galerie.js'), 'kern.js: hs.crt')
        check('Handy (Bewegung): keine JavaScript-Fehler', not herr, '; '.join(herr)[:300])
        await b.close()

        # Computer (1440 × 900, Maus): Beim Wechsel der offenen Spalte darf kein Foto kurz zurücklaufen (Hugo 30.11.: «ruckelt wie zwei mal»)
        b = await p.chromium.launch(executable_path=CHROME, args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        ctx = await b.new_context(viewport={'width': 1440, 'height': 900})
        pg = await ctx.new_page(); derr = []
        pg.on('pageerror', lambda e: derr.append(str(e)))
        await pg.add_init_script(INIT)
        await pg.clock.install(time=0); await pg.clock.pause_at(1000)
        await pg.goto(url + '?hp-welle=0&hp-schrift=0'); await pg.wait_for_timeout(3000)
        await frames(pg, 6000)
        GEO = """[].map.call(document.querySelectorAll('.hp-slide'),function(s){var e=s.getBoundingClientRect(),i=s.querySelector('img').getBoundingClientRect(),m=s.querySelector('img').parentNode.getBoundingClientRect();return [e.left,e.width,i.left,i.right,m.left,m.right]})"""
        async def hover(i):
            g = await pg.evaluate(GEO); x = g[i][0] + g[i][1] * .5
            await pg.mouse.move(x - 6, 440); await pg.mouse.move(x, 450, steps=2)
        n = len(await pg.evaluate(GEO)); back = 0.0; gap = 0.0; moved = 0.0
        if n >= 2:
            await hover(0); await frames(pg, 2400)
            for a_, b_ in [(0, 1), (1, 0), (n - 1, 0), (0, n - 1)]:
                await hover(a_); await frames(pg, 2400); await hover(b_)
                prev = await pg.evaluate(GEO); pos = [0.0] * n; neg = [0.0] * n
                for _ in range(70):
                    await pg.clock.run_for(16); g = await pg.evaluate(GEO)
                    for i in range(n):
                        d = g[i][2] - prev[i][2]
                        if d > .25: pos[i] += d
                        if d < -.25: neg[i] -= d
                        gap = max(gap, g[i][2] - g[i][4], g[i][5] - g[i][3])
                    prev = g
                back = max(back, max(min(pos[i], neg[i]) for i in range(n))); moved = max(moved, max(max(pos[i], neg[i]) for i in range(n)))
        check('Computer: Foto läuft beim Wechsel nicht zurück', n >= 2 and moved > 20 and back <= 1.0 and gap <= .6 and not derr, 'Spalten %d, Rücklauf %.1f px, Lücke am Fotorand %.2f px %s' % (n, back, gap, '; '.join(derr)[:200]))
        await b.close()

        # Bildtakt mit gebremster CPU (echte Zeit, nur Hinweis)
        b = await p.chromium.launch(executable_path=CHROME, args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader'])
        ctx = await b.new_context(viewport={'width': 390, 'height': 780}, is_mobile=True, has_touch=True)
        pg = await ctx.new_page(); cdp = await ctx.new_cdp_session(pg)
        await cdp.send('Emulation.setCPUThrottlingRate', {'rate': 4})
        await pg.goto(url); await pg.wait_for_timeout(9000)
        ms = await pg.evaluate("""new Promise(r=>{var t=[],l=performance.now();function f(n){t.push(n-l);l=n;if(t.length<90)requestAnimationFrame(f);else r(t)}requestAnimationFrame(f)})""")
        ms = sorted(ms); p95 = ms[int(len(ms) * .95)]
        print('HINWEIS Bildtakt in Ruhe (CPU ×4): Median %.0f ms, 95 %% %.0f ms' % (ms[len(ms) // 2], p95))
        await b.close()
    srv.shutdown()
    bad = [r for r in results if not r[1]]
    print('\n%d von %d Prüfungen bestanden' % (len(results) - len(bad), len(results)))
    sys.exit(1 if bad else 0)

asyncio.run(main())

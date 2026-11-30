#!/usr/bin/env python3
"""Prüfung der kurzen Alchemist-Seite am Handy: Schieben und Neigen des Bildes mit dem Finger ohne Ruck.

Aufruf (im Repo-Ordner):   python3 tests/kurz_finger.py

Handy-Ansicht (390 × 780), Takt von Hand (16.67 ms je Bild, eigene Uhr). Ablauf: Finger schiebt das Bild schnell nach unten, lässt los,
schiebt gleich darauf nach oben (Richtungswechsel), lässt los. Danach: Finger auflegen, stillhalten, seitlich wandern, loslassen (Tilt).
Gemessen wird die Lage der vordersten Ebene Bild für Bild.
  1. Das Tempo springt nicht, weder beim Loslassen noch beim Ansetzen (Grenze 5 px je Bild; bis 30.11.2026 sprang es beim Loslassen von 15 auf 43)
  2. Kein Knick beim Richtungswechsel: die Beschleunigung springt nicht (Grenze 1 px je Bild²; mit einer Stufe 1.9)
  3. Auflegen allein bewegt das Bild nicht (kein Sprung zum Finger)
  4. Tilt: seitliches Wandern des Fingers neigt das Bild mit (mindestens 2 px), ohne Sprung im Tempo, und es kehrt nach dem Loslassen zurück
  5. Beim Schieben mit dem Finger wechselt keine Klasse am Wurzel-Element (sonst rechnet der Browser den Stil aller Elemente neu)
  6. Berührung ohne Umweg: zwei Randstreifen (nur sie dürfen eine Berührung ablehnen), auf der Szene ist nichts auswählbar
Braucht: pip install playwright · Chrome unter /usr/bin/google-chrome (oder Umgebungsvariable CHROME) · Internet (Staging-Seite)
"""
import asyncio, os, sys
from playwright.async_api import async_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHROME = os.environ.get('CHROME', '/usr/bin/google-chrome')
RUN = """()=>{let VT=window.__VT;const q=window.__q;const ly=[...document.querySelectorAll('.ak-layer')],L=ly[ly.length-1];
  const root=document.querySelector('[data-ak]'),c0=root.className;let cls=0;
  const m=e=>{const s=e.style.transform.match(/translate3d\\(([-\\d.]+)px,\\s*([-\\d.]+)px/);return s?[+s[1],+s[2]]:[0,0]};
  const ev=(type,x,y)=>{const t=document.elementFromPoint(x,y)||document.body;const e=new PointerEvent(type,{bubbles:true,cancelable:true,pointerType:'touch',pointerId:7,clientX:x,clientY:y,isPrimary:true,button:0});Object.defineProperty(e,'timeStamp',{value:VT});t.dispatchEvent(e)};
  const Y=[],X=[];const step=()=>{VT+=16.667;window.__VT=VT;const c=q.splice(0);c.forEach(f=>{try{f(VT)}catch(e){}});const a=m(L);Y.push(a[1]);X.push(a[0]);if(root.className!==c0)cls++};
  for(let i=0;i<40;i++)step(); const b=Y.length;
  ev('pointerdown',60,250);step();for(let i=1;i<=10;i++){ev('pointermove',60,250+27*i);step()}ev('pointerup',60,520);step();
  for(let i=0;i<12;i++)step();
  ev('pointerdown',60,520);step();for(let i=1;i<=10;i++){ev('pointermove',60,520-27*i);step()}ev('pointerup',60,250);step();
  for(let i=0;i<120;i++)step();
  const t0=Y.length-b; ev('pointerdown',300,250);for(let i=0;i<6;i++)step();
  const t1=Y.length-b; for(let i=1;i<=12;i++){ev('pointermove',300-15*i,250);step()}for(let i=0;i<12;i++)step();
  ev('pointerup',120,250);step();for(let i=0;i<90;i++)step();
  return {Y:Y.slice(b-1),X:X.slice(b-1),t0,t1,cls}}"""
bad = []
def check(name, ok, info=''):
    print(('OK   ' if ok else 'FEHLER ') + name + ('  ·  ' + info if info else ''))
    if not ok: bad.append(name)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME, args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        pg = await (await b.new_context(viewport={'width': 390, 'height': 780}, device_scale_factor=1, is_mobile=True, has_touch=True)).new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.route('**/alchemist-kurz.min.js', lambda r: r.fulfill(path=os.path.join(ROOT, 'alchemist-kurz.js'), headers={'access-control-allow-origin': '*', 'content-type': 'application/javascript'}))
        await pg.add_init_script("Object.defineProperty(HTMLScriptElement.prototype,'integrity',{set(v){},get(){return ''}});try{sessionStorage.setItem('ak-seen','1')}catch(e){}")
        await pg.goto('https://hugo-portfolio-daa8a9.webflow.io/alchemist-kurz'); await pg.wait_for_timeout(8000)
        await pg.evaluate("()=>{const real=performance.now.bind(performance);window.__VT=real()+300;const q=window.__q=[];window.requestAnimationFrame=f=>{q.push(f);return q.length};performance.now=()=>window.__VT}")
        await pg.wait_for_timeout(250)
        E = await pg.evaluate("[document.querySelectorAll('[data-ak] > .ak-edge').length, getComputedStyle(document.querySelector('[data-ak]')).userSelect]")
        R = await pg.evaluate(RUN); await b.close()
    Y, X, t0, t1 = R['Y'], R['X'], R['t0'], R['t1']
    v = [Y[i] - Y[i - 1] for i in range(1, t0)]; a = [v[i] - v[i - 1] for i in range(1, len(v))]; j = [a[i] - a[i - 1] for i in range(1, len(a))]
    check('Tempo springt nicht beim Loslassen und Ansetzen', max(abs(x) for x in a) <= 5 and max(abs(x) for x in v) > 10, 'grösste Änderung %.1f px je Bild' % max(abs(x) for x in a))
    check('kein Knick beim Richtungswechsel', max(abs(x) for x in j) <= 1, 'grösster Sprung der Beschleunigung %.1f px je Bild²' % max(abs(x) for x in j))
    hold = max(abs(X[i] - X[t0]) for i in range(t0, t1 + 1))
    check('Auflegen allein bewegt das Bild nicht', hold <= .3, 'Bewegung in 0.1 s: %.1f px' % hold)
    tilt = max(abs(X[i] - X[t0]) for i in range(t1, min(len(X), t1 + 40))); vx = [X[i] - X[i - 1] for i in range(t0, len(X))]; jx = max(abs(vx[i] - vx[i - 1]) for i in range(1, len(vx))); back = abs(X[-1] - X[t0])
    check('Tilt: Bild neigt sich mit dem Finger, weich, und kehrt zurück', tilt >= 2 and jx <= .3 and back <= 1.5, 'Neigung %.1f px, grösster Sprung im Tempo %.2f, Rest nach 1.5 s %.1f px' % (tilt, jx, back))
    check('kein Klassenwechsel am Wurzel-Element beim Schieben', R['cls'] == 0, '%d Bilder mit anderer Klasse' % R['cls'])
    check('Berührung ohne Umweg: Randstreifen da, nichts auswählbar', E == [2, 'none'], str(E))
    check('keine JavaScript-Fehler', not errs, '; '.join(errs)[:160])
    print('\n%s' % ('alle Prüfungen bestanden' if not bad else '%d Prüfungen fehlgeschlagen' % len(bad))); sys.exit(1 if bad else 0)
asyncio.run(main())

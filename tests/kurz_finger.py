#!/usr/bin/env python3
"""Prüfung der kurzen Alchemist-Seite am Handy: Schieben des Bildes mit dem Finger ohne Ruck beim Loslassen.

Aufruf (im Repo-Ordner):   python3 tests/kurz_finger.py

Handy-Ansicht (390 × 780), Takt von Hand (16.67 ms je Bild, eigene Uhr): Der Finger schiebt das Bild dreimal hintereinander schnell
nach unten und lässt los. Gemessen wird das Tempo der vordersten Ebene Bild für Bild.
  1. Beim Loslassen und beim Ansetzen springt das Tempo nicht (Grenze 4 px je Bild; bis 30.11.2026 sprang es beim Loslassen von 15 auf 43)
  2. Der Weg bleibt, wie er war (rund 3300 px bei diesem Ablauf)
  3. Auflegen und Loslassen schieben das Bild nicht zur Seite (kein Sprung zum Finger, kein Zurückgleiten)
  4. Beim Schieben mit dem Finger wechselt keine Klasse am Wurzel-Element (sonst rechnet der Browser den Stil aller Elemente neu)
Braucht: pip install playwright · Chrome unter /usr/bin/google-chrome (oder Umgebungsvariable CHROME) · Internet (Staging-Seite)
"""
import asyncio, os, sys
from playwright.async_api import async_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHROME = os.environ.get('CHROME', '/usr/bin/google-chrome')
RUN = """()=>{let VT=window.__VT;const q=window.__q;
  const ly=[...document.querySelectorAll('.ak-layer')],L=ly[ly.length-1];
  const m=e=>{const s=e.style.transform.match(/translate3d\\(([-\\d.]+)px,\\s*([-\\d.]+)px/);return s?[+s[1],+s[2]]:[0,0]};
  const ev=(type,x,y)=>{const t=document.elementFromPoint(x,y)||document.body;const e=new PointerEvent(type,{bubbles:true,cancelable:true,pointerType:'touch',pointerId:7,clientX:x,clientY:y,isPrimary:true,button:0});Object.defineProperty(e,'timeStamp',{value:VT});t.dispatchEvent(e)};
  const root=document.querySelector('[data-ak]'),c0=root.className;let cls=0;
  const out=[],xs=[];const step=()=>{VT+=16.667;window.__VT=VT;const c=q.splice(0);c.forEach(f=>{try{f(VT)}catch(e){}});const a=m(L);out.push(a[1]);xs.push(a[0]);if(root.className!==c0)cls++};
  for(let i=0;i<40;i++)step(); const base=out.length;
  for(let n=0;n<3;n++){ev('pointerdown',60,250);step();for(let i=1;i<=10;i++){ev('pointermove',60,250+27*i);step()}ev('pointerup',60,520);step();for(let i=0;i<24;i++)step()}
  for(let i=0;i<70;i++)step(); return {y:out.slice(base-1),x:xs.slice(base-1),cls}}"""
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
        R = await pg.evaluate(RUN); await b.close(); o = R['y']; x = R['x']
    v = [o[i] - o[i - 1] for i in range(1, len(o))]; jump = max(abs(v[i] - v[i - 1]) for i in range(1, len(v))); way = o[-1] - o[0]
    ok1 = jump <= 4; ok2 = 2900 <= way <= 3700 and not errs
    print(('OK   ' if ok1 else 'FEHLER ') + 'Tempo springt nicht beim Loslassen und Ansetzen  ·  grösster Sprung %.1f px je Bild' % jump)
    print(('OK   ' if ok2 else 'FEHLER ') + 'Weg wie bisher, keine Fehler  ·  %.0f px %s' % (way, '; '.join(errs)[:120]))
    side = max(abs(x[i + 12] - x[i]) for i in range(len(x) - 12)); ok3 = side <= .6; ok4 = R['cls'] == 0
    print(('OK   ' if ok3 else 'FEHLER ') + 'Auflegen und Loslassen schieben das Bild nicht zur Seite  ·  grösste Bewegung in 0.2 s: %.1f px' % side)
    print(('OK   ' if ok4 else 'FEHLER ') + 'kein Klassenwechsel am Wurzel-Element beim Schieben  ·  %d Bilder mit anderer Klasse' % R['cls'])
    sys.exit(0 if ok1 and ok2 and ok3 and ok4 else 1)
asyncio.run(main())

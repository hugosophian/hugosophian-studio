#!/usr/bin/env python3
"""Prüfung der kurzen Alchemist-Seite am Computer: die Szene auf EINER Grafikfläche (glBuild/glDraw in alchemist-kurz.js).

Aufruf (im Repo-Ordner):   python3 tests/kurz_gl.py

Geprüft wird mit der Staging-Seite und der Datei alchemist-kurz.js aus diesem Ordner (1440 × 900, doppelte Auflösung):
  1. Computer: Grafikfläche da, normaler Aufbau unsichtbar, keine JavaScript-Fehler; nach Fenster-Änderung wieder genau eine Fläche
  2. Jede Fläche liegt dort, wo der Browser das Element hinlegt (Vergleich mit getBoundingClientRect, Grenze 0.35 px) – in Ruhe und im Flug
  3. Der Speicher der Leinwände ist nach dem Laden frei (die Bilder liegen auf der Grafikkarte)
  4. Grafikfläche geht verloren (wie in Safari nach langer Pause): Szene wird neu gemalt, wieder genau eine Fläche, keine Fehler
  5. ?ak-gl=0 (Computer und Handy): keine Grafikfläche, normaler Aufbau sichtbar · Handy ohne Schalter: Grafikfläche da (Standard seit 30.11.2026)
Braucht: pip install playwright · Chrome unter /usr/bin/google-chrome (oder Umgebungsvariable CHROME) · Internet (Staging-Seite)
"""
import asyncio, os, sys
from playwright.async_api import async_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHROME = os.environ.get('CHROME', '/usr/bin/google-chrome')
URL = 'https://hugo-portfolio-daa8a9.webflow.io/alchemist-kurz'
bad = []
def check(name, ok, info=''):
    print(('OK   ' if ok else 'FEHLER ') + name + ('  ·  ' + info if info else ''))
    if not ok: bad.append(name)
async def page(p, ctxargs):
    b = await p.chromium.launch(executable_path=CHROME, args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = await (await b.new_context(**ctxargs)).new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.route('**/alchemist-kurz.min.js', lambda r: r.fulfill(path=os.path.join(ROOT, 'alchemist-kurz.js'), headers={'access-control-allow-origin': '*', 'content-type': 'application/javascript'}))
    await pg.add_init_script("Object.defineProperty(HTMLScriptElement.prototype,'integrity',{set(v){},get(){return ''}});try{sessionStorage.setItem('ak-seen','1')}catch(e){}")
    return b, pg, errs
STATE = "()=>{const w=document.querySelector('.ak-world'),g=document.querySelectorAll('.ak-gl');let mp=0;w&&w.querySelectorAll('canvas').forEach(c=>mp+=c.width*c.height/1e6);return [w?getComputedStyle(w).opacity:null,g.length,g.length?g[0].width:0,Math.round(mp*10)/10]}"
async def main():
    async with async_playwright() as p:
        b, pg, errs = await page(p, {'viewport': {'width': 1440, 'height': 900}, 'device_scale_factor': 2})
        await pg.goto(URL + '#ak-test'); await pg.wait_for_timeout(7000)
        st = await pg.evaluate(STATE); info = await pg.evaluate('window.__akGLInfo||null')
        check('Computer: Grafikfläche da, Aufbau unsichtbar', st[0] == '0' and st[1] == 1 and st[2] > 0 and info is not None, str(st) + ' ' + str(info))
        for name, call in [('Ruhe', '__akSeek(1)'), ('Flug 60 %', '__akSeek(.6)'), ('Flug 20 %', '__akSeek(.2)')]:
            await pg.evaluate(call); await pg.wait_for_timeout(2600 if name == 'Ruhe' else 300)
            await pg.evaluate("document.getAnimations().forEach(a=>{try{if(a instanceof CSSAnimation){a.pause();a.currentTime=a.currentTime}}catch(e){}})")   # sonst läuft z. B. der Flügelschlag zwischen Malen und Nachmessen weiter
            await pg.evaluate(call)
            n = 0; worst = 0
            for l in await pg.evaluate('__akGLL()'):
                if not l['on']: continue
                m, w, h, r = l['m'], l['w'], l['h'], l['r']
                xs = [m[4], m[4] + m[0] * w, m[4] + m[2] * h, m[4] + m[0] * w + m[2] * h]; ys = [m[5], m[5] + m[1] * w, m[5] + m[3] * h, m[5] + m[1] * w + m[3] * h]
                d = max(abs(min(xs) - r[0]), abs(min(ys) - r[1]), abs(max(xs) - min(xs) - r[2]), abs(max(ys) - min(ys) - r[3])); n += 1; worst = max(worst, d)
            check('Lage aller Flächen wie im Browser (' + name + ')', n > 10 and worst <= .35, '%d Flächen, grösste Abweichung %.2f px' % (n, worst))
        await pg.set_viewport_size({'width': 1200, 'height': 800}); await pg.wait_for_timeout(2500)
        st = await pg.evaluate(STATE); check('Fenster geändert: wieder genau eine Fläche', st[0] == '0' and st[1] == 1, str(st))
        check('Speicher der Leinwände frei', st[3] < 4, '%.1f Megapixel noch in Leinwänden' % st[3])
        await pg.evaluate("(()=>{const c=document.querySelector('.ak-gl'),g=c.getContext('webgl2')||c.getContext('webgl');g.getExtension('WEBGL_lose_context').loseContext()})()")
        await pg.wait_for_timeout(3500); st = await pg.evaluate(STATE); moved = await pg.evaluate("(async()=>{const c=document.querySelector('.ak-gl');if(!c)return -1;const g=c.getContext('webgl2')||c.getContext('webgl');return g&&!g.isContextLost()?1:0})()")
        check('Grafikfläche verloren: neu gemalt, wieder eine Fläche', st[0] == '0' and st[1] == 1 and moved == 1, str(st) + ' Kontext ' + str(moved))
        check('Computer: keine JavaScript-Fehler', not errs, '; '.join(errs)[:200]); await b.close()
        b, pg, errs = await page(p, {'viewport': {'width': 1440, 'height': 900}, 'device_scale_factor': 2})
        await pg.goto(URL + '?ak-gl=0'); await pg.wait_for_timeout(5000); st = await pg.evaluate(STATE)
        check('?ak-gl=0: normaler Aufbau', st[0] == '1' and st[1] == 0 and not errs, str(st) + ' ' + '; '.join(errs)[:120]); await b.close()
        b, pg, errs = await page(p, {'viewport': {'width': 390, 'height': 780}, 'device_scale_factor': 3, 'is_mobile': True, 'has_touch': True})
        await pg.goto(URL + '?ak-gl=0'); await pg.wait_for_timeout(5000); st = await pg.evaluate(STATE)
        check('Handy mit ?ak-gl=0: normaler Aufbau, keine Fehler', st[0] == '1' and st[1] == 0 and st[3] > 5 and not errs, str(st) + ' ' + '; '.join(errs)[:120]); await b.close()
        b, pg, errs = await page(p, {'viewport': {'width': 390, 'height': 780}, 'device_scale_factor': 3, 'is_mobile': True, 'has_touch': True})
        await pg.goto(URL); await pg.wait_for_timeout(6000); st = await pg.evaluate(STATE)
        check('Handy: Grafikfläche da, Speicher frei, keine Fehler', st[0] == '0' and st[1] == 1 and 390 <= st[2] <= 780 and st[3] < 4 and not errs, str(st) + ' ' + '; '.join(errs)[:120]); await b.close()
    print('\n%s' % ('alle Prüfungen bestanden' if not bad else '%d Prüfungen fehlgeschlagen' % len(bad))); sys.exit(1 if bad else 0)
asyncio.run(main())

# TV-Schliessen Bild für Bild messen (Hugo 2.12.2026): klappt genau das zusammen, was man sieht?
#   python3 crt.py <fall> <handy|pc> <ordner> [neu]
# Ablauf: Seite laden, Zustand herstellen (Menü offen, About offen …), Bild S0 machen, Auslöser klicken, alle Animationen anhalten und
# von Hand auf 0, 20, 40 … ms stellen, je ein Bild. Vergleich mit dem Idealbild: S0 mit genau der Stauchung dieses Zeitpunkts auf Schwarz,
# aufgehellt wie die weisse Fläche. Abweichung 0 = es klappt genau das Sichtbare. «neu» setzt die Dateien aus dem Repo auf die Live-Adressen.
import asyncio, io, json, os, sys
import numpy as np
from PIL import Image
from playwright.async_api import async_playwright

CASE, DEV, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
NEW = len(sys.argv) > 4 and sys.argv[4] == 'neu'
EXTRA = sys.argv[5] if len(sys.argv) > 5 else ''
BASE = os.environ.get('BASE', 'https://hugosophian.studio')
REPO = '/home/claude/hugosophian-studio'
W, H = (393, 713) if DEV == 'handy' else (1440, 900)
A = 220.0

MENU = "(function(){var o=document.querySelector('[data-menu-open]');if(o)o.click();})()"
def link(test): return "[].filter.call(document.querySelectorAll('[data-menu-panel] a[href], .menu-panel a[href]'),function(a){%s})[0]" % test
STUDIO = link("try{return (new URL(a.getAttribute('href'),location.href).pathname.replace(/\\/$/,'')||'/')==='/'}catch(e){return false}")
ZURGAL = link("return /zur galerie/i.test(a.textContent)")
GO = "[].filter.call(document.querySelectorAll('[data-hp] .hp-info-go'),function(a){var r=a.getBoundingClientRect();return r.width>0&&r.left>=0&&r.right<=innerWidth&&r.top>=0&&r.bottom<=innerHeight&&getComputedStyle(a).visibility!=='hidden'})[0]"
CASES = {
  # name: (Pfad, Wartezeit nach Laden, Scroll, Schritte, Auslöser)
  'home-werkstatt': ('/', 10000, 0, ['about'], GO),
  'galerie-zurueck': ('/creator', 8000, 0, [], "document.querySelector('.lib-bottom .ps-label')"),
  'galerie-studio': ('/creator', 8000, 0, ['menu'], STUDIO),
  'projekt-galerie': ('/creator-projects/kids-kicks', 5000, 1400, ['menu'], ZURGAL),
  'projekt-studio': ('/creator-projects/kids-kicks', 5000, 1400, ['menu'], STUDIO),
  'lang-studio': ('/mechanic', 5000, 1400, ['menu'], STUDIO),
  'kurz-studio': ('/alchemist-kurz', 9000, 0, ['menu'], STUDIO),
  'wahl-studio': ('/alchemist', 5000, 0, ['menu'], STUDIO),
  'alchprojekt-studio': ('/alchemist-projects/kuota-bike-design', 5000, 1400, ['menu'], STUDIO),
}
INIT = """(function(){
  var st=window.setTimeout; window.setTimeout=function(fn,ms){ if(window.__hold&&ms>60){(window.__held=window.__held||[]).push(ms);return 0;} return st.apply(this,arguments); };
  var o=Document.prototype.startViewTransition; if(o) Document.prototype.startViewTransition=function(){ var t=o.apply(this,arguments); window.__vt=t; return t; };
})()"""

def cb(x1, y1, x2, y2, x):
    lo, hi = 0.0, 1.0
    for _ in range(40):
        t = (lo + hi) / 2; bx = 3 * (1 - t) ** 2 * t * x1 + 3 * (1 - t) * t * t * x2 + t ** 3
        if bx < x: lo = t
        else: hi = t
    t = (lo + hi) / 2
    return 3 * (1 - t) ** 2 * t * y1 + 3 * (1 - t) * t * t * y2 + t ** 3

def state(t):
    p = min(1.0, max(0.0, t / A)); e = cb(.55, 0, .9, .4, p)
    if e <= .8:
        f = e / .8; return 1 + .04 * f, 1 + (.02 - 1) * f, 1.0, .9 * f
    g = (e - .8) / .2; return 1.04 + .01 * g, .02 + (.004 - .02) * g, 1 - g, .9 * (1 - g)

def ideal(s0, t):
    # alt (Stauchen): S0 gestaucht auf Schwarz, aufgehellt. neu (Maske, Hugo 2.12., 10:29): S0 bleibt stehen, schwarz ausserhalb des offenen Streifens.
    sx, sy, op, wo = state(t); h, w = s0.shape[:2]
    if NEW:
        e = cb(.55, 0, .9, .4, min(1.0, max(0.0, t / A)))
        bar = (.98 * e / .8) if e <= .8 else (.98 + .02 * (e - .8) / .2)      # scaleY der schwarzen Flächen (je halbe Höhe + 1 px)
        cut = int(round((h / 2 + 1) * bar)); out = s0.astype(np.float32) / 255.0
        out[:cut] = 0; out[h - cut:] = 0
        nh = max(1, int(round(h * sy))); y0 = (h - nh) // 2
        a, b2 = max(y0, cut), min(y0 + nh, h - cut)
        if b2 > a: out[a:b2, :] = 1 - (1 - out[a:b2, :]) * (1 - wo)
        return (out * 255).astype(np.uint8)
    nw, nh = max(1, int(round(w * sx))), max(1, int(round(h * sy)))
    im = np.asarray(Image.fromarray(s0).resize((nw, nh), Image.BILINEAR), dtype=np.float32) / 255.0
    out = np.zeros((h, w, 3), dtype=np.float32)
    y0 = (h - nh) // 2; x0 = (w - nw) // 2
    ys, ye = max(0, y0), min(h, y0 + nh); xs, xe = max(0, x0), min(w, x0 + nw)
    out[ys:ye, xs:xe] = im[ys - y0:ye - y0, xs - x0:xe - x0] * op
    out[ys:ye, :] = 1 - (1 - out[ys:ye, :]) * (1 - wo)      # weisse Fläche, Mischmodus «screen», klappt mit
    return (out * 255).astype(np.uint8)

async def shot(pg):
    return np.asarray(Image.open(io.BytesIO(await pg.screenshot())).convert('RGB'))

async def main():
    os.makedirs(OUT, exist_ok=True)
    path, wait, scroll, steps, trig = CASES[CASE]
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        mob = DEV == 'handy'
        # Handy-Breite ohne «is_mobile»: Der Handy-Nachbau von Chrome vergrössert bei offenem Menü (body 1.127-fach) sein Layout-Fenster auf
        # 418 × 759 und legt das Standbild der View Transition in dieser Grösse an – das Menü steht darin anders als auf dem Bildschirm.
        # Ein echtes Gerät hat dieses Verhalten so nicht; mit MOB=1 lässt es sich nachstellen.
        emu = mob and (os.environ.get('MOB') == '1' or CASE.startswith('home'))
        ctx = await b.new_context(viewport={'width': W, 'height': H}, is_mobile=emu, has_touch=mob, device_scale_factor=1)
        pg = await ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)[:160]))
        await pg.add_init_script(INIT)
        st = {'loaded': False, 'nav': []}
        async def route(r):
            rq = r.request
            if st['loaded'] and rq.is_navigation_request() and rq.frame == pg.main_frame:
                st['nav'].append(rq.url.replace(BASE, '')); await r.abort('aborted'); return
            if NEW:
                u = rq.url
                for f in ('home.min.js', 'galerie.min.js', 'galerie-menue.min.js'):
                    if u.endswith('/' + f) and 'jsdelivr' in u:
                        await r.fulfill(body=open(os.path.join(REPO, f), encoding='utf-8').read(), headers={'content-type': 'application/javascript; charset=utf-8', 'access-control-allow-origin': '*'}); return
            await r.continue_()
        await pg.route('**/*', route)
        if NEW:   # Prüfsumme im Lader passt nicht zur neuen Datei → integrity entfernen
            await pg.add_init_script("""(function(){var d=Object.getOwnPropertyDescriptor(HTMLScriptElement.prototype,'integrity');if(d&&d.set)Object.defineProperty(HTMLScriptElement.prototype,'integrity',{get:d.get,set:function(){},configurable:true});
              var sa=Element.prototype.setAttribute;Element.prototype.setAttribute=function(k,v){if(this.tagName==='SCRIPT'&&k==='integrity')return;return sa.apply(this,arguments)};})()""")
        await pg.goto(BASE + path + EXTRA, wait_until='load'); await pg.wait_for_timeout(wait); st['loaded'] = True
        if scroll:
            await pg.evaluate("window.scrollTo(0, Math.min(%d, document.documentElement.scrollHeight - innerHeight))" % scroll); await pg.wait_for_timeout(900)
        for s in steps:
            if s == 'menu': await pg.evaluate(MENU); await pg.wait_for_timeout(1800)
            if s == 'about':
                if mob: await pg.touchscreen.tap(W // 2, int(H * .45)); await pg.wait_for_timeout(3200)
                else: await pg.mouse.move(180, 450); await pg.wait_for_timeout(2200)
        has = await pg.evaluate("!!(%s)" % trig)
        if not has: print(CASE, DEV, 'AUSLÖSER NICHT GEFUNDEN'); await b.close(); return
        sA = await shot(pg); s0 = await shot(pg)
        noise = float(np.abs(sA.astype(np.float32) - s0.astype(np.float32)).mean())
        info = await pg.evaluate("""(async function(){
          var el=%s, before=new Set(document.getAnimations());
          window.__hold=true; window.__vt=null;
          el.click();
          void getComputedStyle(document.body).opacity;
          var mode='dom';
          if(window.__vt){ mode='vt'; try{ await window.__vt.ready; }catch(e){ mode='vt-skip: '+String(e&&e.message||e).slice(0,140); } }
          var all=document.getAnimations(); all.forEach(function(a){ try{a.pause()}catch(e){} });
          window.__as=all.filter(function(a){return !before.has(a)});
          return {mode:mode, neu:window.__as.length, alle:all.length, was:window.__as.map(function(a){var e=a.effect,t=e&&e.target;return (e&&e.pseudoElement?e.pseudoElement:(t?(t.tagName.toLowerCase()+'.'+String(t.className&&t.className.baseVal===undefined?t.className:'').split(' ')[0]):'?'))+':'+(a.transitionProperty||a.animationName||a.id||'waapi')+':'+Math.round(e.getComputedTiming().duration)}).slice(0,24)};
        })()""" % trig)
        times = [0, 20, 40, 60, 80, 100, 120, 140, 160, 180, 200, 215]
        frames = []; rows = []
        for t in times:
            await pg.evaluate("(function(t){window.__as.forEach(function(a){try{a.currentTime=t}catch(e){}});})(%d)" % t)
            await pg.wait_for_timeout(60)
            f = await shot(pg); frames.append(f)
            idl = ideal(s0, t)
            d = float(np.abs(f.astype(np.float32) - idl.astype(np.float32)).mean())
            rows.append((t, d, float(f.mean())))
        if os.environ.get('DUMP'):
            Image.fromarray(s0).save(os.path.join(OUT, 'dump-s0.png')); Image.fromarray(frames[0]).save(os.path.join(OUT, 'dump-f0.png')); Image.fromarray(frames[4]).save(os.path.join(OUT, 'dump-f80.png'))
            print('   Fenster:', await pg.evaluate("JSON.stringify({inner:[innerWidth,innerHeight],client:[document.documentElement.clientWidth,document.documentElement.clientHeight],vv:window.visualViewport?[visualViewport.width,visualViewport.height,visualViewport.scale,visualViewport.offsetTop]:null,ox:document.documentElement.style.getPropertyValue('--hp-crt-ox'),oy:document.documentElement.style.getPropertyValue('--hp-crt-oy'),grp:(function(){try{var g=getComputedStyle(document.documentElement,'::view-transition-group(hp-crt-fx)');return [g.width,g.height,g.transform]}catch(e){return String(e)}})(),root:(function(){try{var g=getComputedStyle(document.documentElement,'::view-transition-group(root)');return [g.width,g.height,g.transform]}catch(e){return String(e)}})(),old:(function(){try{var g=getComputedStyle(document.documentElement,'::view-transition-old(root)');return [g.width,g.height,g.transform,g.transformOrigin]}catch(e){return String(e)}})()})"))
        jump = float(np.abs(frames[0].astype(np.float32) - s0.astype(np.float32)).mean())
        early = [d for t, d, _ in rows if 20 <= t <= 140]
        res = {'fall': CASE, 'gerät': DEV, 'neu': NEW, 'modus': info['mode'], 'animationen': info['neu'], 'rauschen': round(noise, 2), 'sprung_im_ersten_bild': round(jump, 2),
               'helligkeit_vorher': round(float(s0.mean()), 1), 'helligkeit_erstes_bild': round(rows[0][2], 1),
               'abweichung_20_140': round(sum(early) / len(early), 2), 'abweichung_max': round(max(early), 2), 'je_bild': [(t, round(d, 1)) for t, d, _ in rows], 'ziel': st['nav'][:2], 'fehler': errs[:3]}
        print(json.dumps(res, ensure_ascii=False))
        if os.environ.get('WAS'): print('   ', info['was'])
        # Streifen: S0, dann Bilder (oben echt, unten ideal)
        pick = [0, 2, 4, 6, 8, 10]; tw = 180 if mob else 300; th = int(tw * H / W)
        sheet = Image.new('RGB', ((len(pick) + 1) * (tw + 4), th * 2 + 4), (200, 0, 0))
        sheet.paste(Image.fromarray(s0).resize((tw, th)), (0, 0)); sheet.paste(Image.fromarray(s0).resize((tw, th)), (0, th + 4))
        for i, k in enumerate(pick):
            sheet.paste(Image.fromarray(frames[k]).resize((tw, th)), ((i + 1) * (tw + 4), 0))
            sheet.paste(Image.fromarray(ideal(s0, times[k])).resize((tw, th)), ((i + 1) * (tw + 4), th + 4))
        sheet.save(os.path.join(OUT, '%s-%s-%s.jpg' % (CASE, DEV, 'neu' if NEW else 'alt')), quality=85)
        await b.close()
asyncio.run(main())

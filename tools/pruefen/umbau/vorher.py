# VORHER-BILDER aller Seiten (Umbau auf Barba, Hugo 5.12.2026, 14:42): hält den heutigen Stand fest, damit «optisch gleich» später messbar ist.
# Aufruf: vorher.py <Basis> <Zielordner> [nur=/creator,/mechanic]
# 1. findet alle Seiten: folgt von den Hauptseiten aus allen Links der Basis (auch Links auf hugosophian.studio, als Pfad der Basis gelesen)
# 2. lichtet jede Seite ab, Handy 393×729 und Computer 1440×900: «oben» (Fenster nach dem Einschwingen) und «ganz» (ganze Seite, verkleinert)
# 3. schreibt seiten.json: je Seite Titel, Webflow-Seitenkennung, geladene Skripte, Zeichenflächen, Höhe, Fehler der Konsole
import asyncio, io, os, sys, re, json, time
from playwright.async_api import async_playwright
from PIL import Image
BASIS = sys.argv[1].rstrip('/'); ZIEL = sys.argv[2].rstrip('/'); NUR = ([a[4:].split(',') for a in sys.argv if a.startswith('nur=')] or [None])[0]
START = ['/', '/creator', '/singer', '/model-2027', '/mechanic', '/alchemist', '/alchemist-kurz']
LANG = re.compile(r'^/($|creator$|singer$|model-2027$|alchemist-kurz$)')   # Seiten mit langem Auftritt: länger einschwingen lassen
GERAETE = {'handy': dict(viewport={'width': 393, 'height': 729}, device_scale_factor=2, has_touch=True, is_mobile=True), 'pc': dict(viewport={'width': 1440, 'height': 900}, device_scale_factor=1)}
def name(p): return (p.strip('/') or 'start').replace('/', '__')
async def main():
    os.makedirs(ZIEL, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--ignore-certificate-errors'], proxy={'server': os.environ['HTTPS_PROXY']})
        # ---- 1. Seiten finden ----
        ctx = await b.new_context(**GERAETE['pc']); seiten = list(START); gesehen = set(START); i = 0; tot = {}
        if NUR: seiten = NUR
        while i < len(seiten) and not NUR:
            pfad = seiten[i]; i += 1
            pg = await ctx.new_page()
            try:
                r = await pg.goto(BASIS + pfad, wait_until='domcontentloaded', timeout=60000); await pg.wait_for_timeout(3500)
                if r and r.status >= 400: tot[pfad] = r.status; await pg.close(); continue
                links = await pg.evaluate("[].map.call(document.querySelectorAll('a[href]'),function(a){try{var u=new URL(a.href,location.href);return u.hostname+'|'+u.pathname}catch(e){return ''}})")
            except Exception as e: tot[pfad] = str(e)[:60]; await pg.close(); continue
            await pg.close()
            for l in links:
                if '|' not in l: continue
                h, q = l.split('|', 1); q = q.rstrip('/') or '/'
                if h not in (BASIS.split('//')[1], 'hugosophian.studio', 'www.hugosophian.studio'): continue
                if q in gesehen or re.search(r'\.(pdf|jpg|png|webp|zip)$', q): continue
                gesehen.add(q); seiten.append(q)
        await ctx.close()
        seiten = [s for s in seiten if s not in tot]
        print(len(seiten), 'Seiten:', ' '.join(seiten)); print('nicht erreichbar:', tot or 'keine', flush=True)
        # ---- 2. und 3. ablichten ----
        daten = {}; sem = asyncio.Semaphore(4)
        async def eine(ctx, g, pfad):
            async with sem:
                pg = await ctx.new_page(); err = []
                pg.on('pageerror', lambda e: err.append(str(e)[:160]))
                try:
                    await pg.goto(BASIS + pfad, wait_until='load', timeout=90000); await pg.wait_for_timeout(11000 if LANG.search(pfad) else 4500)
                    oben = Image.open(io.BytesIO(await pg.screenshot())).convert('RGB'); oben.save('%s/%s-%s-oben.jpg' % (ZIEL, name(pfad), g), quality=88)
                    info = await pg.evaluate("""(function(){var c=[].map.call(document.querySelectorAll('canvas'),function(x){var t='?';try{t=x.getContext('webgl2')?'webgl2':x.getContext('webgl')?'webgl':'2d'}catch(e){}return x.width+'x'+x.height});
                      return {titel:document.title,wf:document.documentElement.getAttribute('data-wf-page'),skripte:[].map.call(document.scripts,function(s){return s.src?s.src.replace(/^https?:\\/\\/[^/]+\\//,'').replace(/.*%2F/,'').replace(/@[0-9a-f]{40}/,'').slice(-60):('inline:'+s.textContent.length)}),
                      flaechen:c,hoehe:document.documentElement.scrollHeight,html:document.documentElement.className.slice(0,200),body:(document.body.firstElementChild||{}).className||'',kinder:[].map.call(document.body.children,function(e){return e.tagName.toLowerCase()+(e.className&&e.className.baseVal===undefined?'.'+String(e.className).split(' ')[0]:'')}).slice(0,14)}})()""")
                    h = info['hoehe']; vh = GERAETE[g]['viewport']['height']
                    if h > vh * 1.2:   # ganze Seite: einmal hinunter rollen (lädt nach), dann ablichten
                        y = 0
                        while y < h: y += vh; await pg.evaluate('window.scrollTo(0,%d)' % y); await pg.wait_for_timeout(280)
                        await pg.evaluate('window.scrollTo(0,0)'); await pg.wait_for_timeout(900)
                        ganz = Image.open(io.BytesIO(await pg.screenshot(full_page=True))).convert('RGB'); b_ = 393 if g == 'handy' else 1000
                        ganz.resize((b_, max(1, round(ganz.height * b_ / ganz.width)))).save('%s/%s-%s-ganz.jpg' % (ZIEL, name(pfad), g), quality=74)
                    info['fehler'] = err; daten.setdefault(pfad, {})[g] = info
                except Exception as e: daten.setdefault(pfad, {})[g] = {'fehler': [str(e)[:160]]}
                await pg.close()
        for g in GERAETE:
            ctx = await b.new_context(**GERAETE[g]); t0 = time.time()
            await asyncio.gather(*[eine(ctx, g, s) for s in seiten]); await ctx.close(); print(g, 'fertig nach %d s' % (time.time() - t0), flush=True)
        json.dump({'basis': BASIS, 'zeit': time.strftime('%Y-%m-%d %H:%M'), 'seiten': daten}, io.open(ZIEL + '/seiten.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        await b.close()
asyncio.run(main())

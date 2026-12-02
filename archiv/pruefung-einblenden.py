# Bilder weich einblenden statt leer → plötzlich da (Hugo 2.12.2026, 15:30): Prüfung.
# Aufruf: fade.py <live|lokal|staging> [seiten…]   lokal = Live-HTML mit dem neuen Head-Block (kopf-neu2.txt), ohne zu veröffentlichen
import asyncio, json, sys, re
from playwright.async_api import async_playwright
MODE = sys.argv[1]
BASE = 'https://hugo-portfolio-daa8a9.webflow.io' if MODE == 'staging' else 'https://hugosophian.studio'
PAGES = sys.argv[2:] or ['/creator-projects/trash-art-book', '/model/2026', '/creator-projects/kids-kicks']
OLD = open('archiv/website-head-2026-12-02-vorher.html', encoding='utf-8').read().rstrip('\n'); NEW = open('archiv/website-head-2026-12-02-nachher.html', encoding='utf-8').read().rstrip('\n')
SNAP = """(function(){var root=document.querySelector('[data-pg]'),out=[];if(!root)return out;var vh=innerHeight;
  [].forEach.call(root.querySelectorAll('.pg-list .pg-item'),function(it,k){if(it.classList.contains('is-far'))return;var im=it.querySelector('.pg-img');if(!im)return;var r=it.getBoundingClientRect();
    out.push([k,r.bottom>0&&r.top<vh?1:0,+parseFloat(getComputedStyle(im).opacity).toFixed(2),im.classList.contains('is-loaded')?1:0,im.complete&&im.naturalWidth?1:0,im.getAttribute('src')?1:0]);});return out;})()"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        for W, H, dev in ((393, 713, 'handy'), (1440, 900, 'pc')):
            ctx = await b.new_context(viewport={'width': W, 'height': H}, has_touch=dev == 'handy', device_scale_factor=1)
            if MODE == 'lokal':
                async def handle(route):
                    r = await route.fetch(); t = await r.text()
                    if OLD in t: t = t.replace(OLD, NEW, 1)
                    else: print('!! alter Block nicht gefunden', route.request.url)
                    await route.fulfill(response=r, body=t)
                await ctx.route(lambda u: u.rstrip('/').startswith(BASE + '/') and not re.search(r'\.(js|css|webp|png|jpg|woff2?)(\?|$)', u), handle)
            for path in PAGES:
                pg = await ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:140]))
                cdp = await ctx.new_cdp_session(pg)
                await pg.goto(BASE + path, wait_until='load'); await pg.wait_for_timeout(2500)
                total = await pg.evaluate('document.documentElement.scrollHeight')
                # 1) alles einmal langsam durchscrollen (lädt alle Bilder), zurück nach oben
                for y in range(0, total, 350):
                    await pg.evaluate('window.scrollTo(0,%d)' % y); await pg.wait_for_timeout(120)
                await pg.wait_for_timeout(2500)
                for y in range(total, -1, -350):
                    await pg.evaluate('window.scrollTo(0,%d)' % max(0, y)); await pg.wait_for_timeout(60)
                await pg.wait_for_timeout(2500)
                # 2) normales Scrollen (40 px pro Bild, rund 2400 px/s): ist auf dem Bildschirm je ein Bild nicht voll sichtbar?
                await cdp.send('Emulation.setCPUThrottlingRate', {'rate': 4})
                res = await pg.evaluate("""(async function(total,SNAP){var bad=0,frames=0,minOp=1,stuck=0;function snap(){return eval(SNAP)}
                  for(var dir=0;dir<2;dir++){var y=dir?total:0;while(dir?y>0:y<total-innerHeight){y+=dir?-40:40;window.scrollTo(0,y);await new Promise(function(r){requestAnimationFrame(function(){requestAnimationFrame(r)})});
                    frames++;snap().forEach(function(a){if(a[1]&&a[4]&&a[2]<0.99){bad++;minOp=Math.min(minOp,a[2])}});}
                    await new Promise(function(r){setTimeout(r,1600)});}
                  return {frames:frames,bad:bad,minOp:minOp};})(%d,%s)""" % (total, json.dumps(SNAP)))
                # 3) Sprung: von unten 3 Bildschirme nach oben, Deckkraft der sichtbaren Bilder über die Zeit
                await pg.evaluate('window.scrollTo(0,%d)' % (total - H)); await pg.wait_for_timeout(1800)
                jump = await pg.evaluate("""(async function(SNAP,H){function snap(){return eval(SNAP)}var t0=performance.now(),rows=[];window.scrollTo(0,Math.max(0,pageYOffset-3.2*H));
                  while(performance.now()-t0<2600){await new Promise(function(r){requestAnimationFrame(r)});var s=snap().filter(function(a){return a[1]});rows.push([Math.round(performance.now()-t0),s.map(function(a){return a[2]})]);}
                  var last=snap();return {rows:rows,ende:last};})(%s,%d)""" % (json.dumps(SNAP), H))
                rows = jump['rows']; first = rows[1][1] if len(rows) > 1 else []; full = next((t for t, o in rows if o and min(o) >= 0.99), None)
                mid = [(t, round(min(o), 2)) for t, o in rows if o][::max(1, len(rows) // 7)][:7]
                stuck = sum(1 for a in jump['ende'] if a[4] and a[5] and not a[3])
                await cdp.send('Emulation.setCPUThrottlingRate', {'rate': 1})
                print('%-7s %-5s %-36s normales Scrollen: %4d Bilder, davon mit nicht voll sichtbarem Bild auf dem Schirm: %3d | Sprung zurück: Deckkraft sofort %s, voll nach %s ms, Verlauf %s | hängen geblieben: %d | Fehler: %d' % (
                    MODE, dev, path, res['frames'], res['bad'], first, full, mid, stuck, len(errs)), flush=True)
                for e in errs[:2]: print('   FEHLER', e)
                await pg.close()
            await ctx.close()
        await b.close()
asyncio.run(main())

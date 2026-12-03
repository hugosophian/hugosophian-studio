# «Immer da»: Kopf von gestern (neu4, auf Staging) gegen neuen Kopf (neu5, lokal eingesetzt). Handy und Computer.
import asyncio, json, sys, re
from playwright.async_api import async_playwright
PAGES = sys.argv[1:] or ['creator-projects/trash-art-book', 'alchemist-projects/kuota-bike-design', 'creator-projects/kids-kicks']
ST = 'https://hugo-portfolio-daa8a9.webflow.io'
ALT = open('/home/claude/aktest/par/kopf-neu4.txt', encoding='utf-8').read(); NEU = open('/home/claude/aktest/par/kopf-neu5.txt', encoding='utf-8').read()
INIT = """(function(){window.__dec={kachel:0,titel:0}; var d=HTMLImageElement.prototype.decode; HTMLImageElement.prototype.decode=function(){ if(this.classList.contains('pg-hero-img')) window.__dec.titel++; else if(this.classList.contains('pg-img')) window.__dec.kachel++; return d.apply(this,arguments); };})()"""
SNAP = """(function(){var vh=innerHeight, out={inview:0,dim:0,nophoto:0,far:document.querySelectorAll('[data-pg] .pg-item.is-far').length};
 [].forEach.call(document.querySelectorAll('[data-pg] .pg-list.is-placed > .pg-item'),function(it){var r=it.getBoundingClientRect(); if(r.bottom<=0||r.top>=vh||getComputedStyle(it).display==='none'&&false) return;
   out.inview++; var cs=getComputedStyle(it); if(cs.display==='none'||+cs.opacity<0.99) out.dim++;
   var im=it.querySelector('.pg-img'); if(im && !(im.complete&&im.naturalWidth>0&&im.classList.contains('is-loaded'))) out.nophoto++;});
 return out})()"""
RECTS = """(function(){var root=document.querySelector('[data-pg]'), R=root&&root.__pgR?root.__pgR():[]; return R.map(function(r){return [+r.x.toFixed(1),+r.y.toFixed(1),+r.w.toFixed(1),+r.h.toFixed(1)]}).concat([[document.documentElement.scrollHeight,0,0,0]])})()"""
async def run(b, variant, page, W, H, dpr, dev):
    ctx = await b.new_context(viewport={'width': W, 'height': H}, has_touch=dev == 'handy', is_mobile=dev == 'handy', device_scale_factor=dpr)
    pg = await ctx.new_page(); await pg.add_init_script(INIT); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:140]))
    async def handle(route):
        r = await route.fetch(); body = await r.text(); assert ALT in body
        await route.fulfill(response=r, body=body.replace(ALT, NEU) if variant == 'neu' else body)
    await pg.route(lambda u: u.rstrip('/') == (ST + '/' + page), handle)
    await pg.goto(ST + '/' + page, wait_until='load'); await pg.wait_for_timeout(3000)
    first = await pg.evaluate(SNAP)
    total = await pg.evaluate('document.documentElement.scrollHeight'); y = 0; acc = {'schritte': 0, 'dim': 0, 'nophoto': 0, 'far': 0}
    while y < total - H:                       # schnelles Scrollen: 0,6 Bildschirme alle 90 ms
        y += int(H * 0.6); await pg.evaluate('window.scrollTo(0,%d)' % y); await pg.wait_for_timeout(90)
        s = await pg.evaluate(SNAP); acc['schritte'] += 1; acc['dim'] += 1 if s['dim'] else 0; acc['nophoto'] += 1 if s['nophoto'] else 0; acc['far'] = max(acc['far'], s['far'])
        total = await pg.evaluate('document.documentElement.scrollHeight')
    rects = await pg.evaluate(RECTS)
    await pg.wait_for_timeout(1200)
    await pg.evaluate("window.scrollTo(0, document.querySelector('[data-pg] .pg-list').getBoundingClientRect().top + pageYOffset - 40)"); await pg.wait_for_timeout(120); back = await pg.evaluate(SNAP)     # Sprung zurück zum Anfang der Galerie, 0,12 s später
    await pg.evaluate('window.scrollTo(0,0)'); await pg.wait_for_timeout(300)
    hero = await pg.evaluate("(function(){var i=document.querySelector('[data-pg] .pg-hero-img');return i?[i.decoding,i.complete&&i.naturalWidth>0,i.classList.contains('is-loaded'),getComputedStyle(i).opacity]:null})()")
    dec = await pg.evaluate('window.__dec'); cls = await pg.evaluate("document.documentElement.className")
    tile = await pg.evaluate("(function(){var i=document.querySelector('[data-pg] .pg-list .pg-img');return i?[i.decoding,getComputedStyle(i.closest('.pg-item')).transform]:null})()")
    lb = await pg.evaluate("(function(){var root=document.querySelector('[data-pg]'); if(!root||!root.__pgOpen) return null; root.__pgOpen(2); return 1})()"); await pg.wait_for_timeout(900)
    lbs = await pg.evaluate("[].map.call(document.querySelectorAll('.pg-lb-slide img'),function(i){return i.complete&&i.naturalWidth>0})")
    await ctx.close()
    return {'first': first, 'acc': acc, 'back': back, 'hero': hero, 'dec': dec, 'errs': errs, 'rects': rects, 'cls': 'pg-always' in cls, 'tile': tile, 'lb': lbs}
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        for page in PAGES:
            for W, H, dpr, dev in ((393, 713, 3, 'handy'), (1440, 900, 2, 'pc')):
                A = await run(b, 'alt', page, W, H, dpr, dev); N = await run(b, 'neu', page, W, H, dpr, dev)
                n = min(len(A['rects']), len(N['rects'])); dmax = max([max(abs(A['rects'][i][k] - N['rects'][i][k]) for k in range(4)) for i in range(n)] or [0])
                print('==', page, dev, '| Kacheln', len(A['rects']), len(N['rects']), '| Lage-Abweichung %.1f px' % dmax)
                for name, r in (('gestern', A), ('neu', N)):
                    print('   %-7s Schritte %2d: mit durchsichtiger/versteckter Kachel im Bild %2d, mit Kachel ohne fertiges Foto %2d, grösste Zahl versteckter %2d | nach Sprung nach oben: im Bild %d, durchsichtig %d, ohne Foto %d | Titelbild %s | ausgepackt im Voraus: %s | pg-always %s | Kachel %s | Grossansicht %s | Fehler %s' % (
                        name, r['acc']['schritte'], r['acc']['dim'], r['acc']['nophoto'], r['acc']['far'], r['back']['inview'], r['back']['dim'], r['back']['nophoto'], r['hero'], r['dec'], r['cls'], r['tile'], r['lb'], r['errs'][:1]))
        await b.close()
asyncio.run(main())

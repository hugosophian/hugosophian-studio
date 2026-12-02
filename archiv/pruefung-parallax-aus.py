# Parallax auf den Projektseiten aus (Hugo 2.12.2026, 14:22/14:33): Prüfung vorher/nachher.
# Aufruf: par.py <modus> [seiten…]   modus: live | lokal (Live-HTML mit den drei Änderungen, ohne zu veröffentlichen) | lokal2 (zusätzlich ohne Tempo-Suche) | staging
import asyncio, json, sys, re
from playwright.async_api import async_playwright
MODE = sys.argv[1]
BASE = 'https://hugo-portfolio-daa8a9.webflow.io' if MODE == 'staging' else 'https://hugosophian.studio'
PAGES = sys.argv[2:] or ['/creator-projects/trash-art-book', '/creator-projects/kids-kicks', '/model/casual', '/alchemist-projects/kuota-bike-design', '/singer-projects/favorites']
ED = [("    heroSpeed: .12,     // Parallax des Titelbilds\n", "    heroSpeed: .12,     // Parallax des Titelbilds\n    parallax: false,\n"),
      ("var c = reduce.matches ? 1 : 1 / (1 + lo + span / 2)", "var c = (reduce.matches || !PG.parallax) ? 1 : 1 / (1 + lo + span / 2)"),
      ("still = reduce.matches;", "still = reduce.matches || !PG.parallax;")]
ED2 = [("for (var push = 0; push < 40; push++) {", "for (var push = (reduce.matches || !PG.parallax) ? 99 : 0; push < 40; push++) {")]
STATE = """(function(){var root=document.querySelector('[data-pg]');if(!root)return null;var list=root.querySelector('.pg-list');
  var items=list?[].slice.call(list.querySelectorAll('.pg-item')):[];var hero=root.querySelector('.pg-hero-img');
  function ty(el){var m=/translate3d\\(([-\\d.]+)px,\\s*([-\\d.]+)px/.exec(el&&el.style.transform||'');return m?parseFloat(m[2]):0}
  return {placed:!!(list&&list.classList.contains('is-placed')),pending:!!(list&&list.classList.contains('is-pending')),h:list?list.offsetHeight:0,
    hero:hero?hero.style.transform||'':'',
    items:items.map(function(it){var f=it.querySelector('.pg-frame'),im=it.querySelector('.pg-img'),sh=it.querySelector('.pg-shadow');
      return {l:parseFloat(it.style.left)||0,t:parseFloat(it.style.top)||0,w:parseFloat(it.style.width)||0,fh:f?f.offsetHeight:0,z:it.style.zIndex,far:it.classList.contains('is-far'),
        dy:ty(it),img:im?im.style.transform||'':'',sh:sh?sh.style.transform||'':''}})};})()"""
async def main():
    out = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        for W, H, dev in ((393, 713, 'handy'), (1440, 900, 'pc')):
            ctx = await b.new_context(viewport={'width': W, 'height': H}, has_touch=dev == 'handy', device_scale_factor=1)
            if MODE.startswith('lokal'):
                async def handle(route):
                    r = await route.fetch(); t = await r.text(); n = 0
                    for a, c in ED + (ED2 if MODE == 'lokal2' else []):
                        if a in t: t = t.replace(a, c, 1); n += 1
                    if n != len(ED) + (len(ED2) if MODE == 'lokal2' else 0): print('!! nur', n, 'Ersetzungen in', route.request.url)
                    await route.fulfill(response=r, body=t)
                await ctx.route(lambda u: u.rstrip('/').startswith(BASE + '/') and '/cdn' not in u and not re.search(r'\.(js|css|webp|png|jpg|woff2?)(\?|$)', u), handle)
            for path in PAGES:
                pg = await ctx.new_page(); errs = []
                pg.on('pageerror', lambda e: errs.append(str(e)[:120]))
                await pg.goto(BASE + path, wait_until='load')
                for _ in range(40):
                    st = await pg.evaluate(STATE)
                    if st and st['placed'] and not st['pending']: break
                    await pg.wait_for_timeout(250)
                await pg.wait_for_timeout(600)
                st0 = await pg.evaluate(STATE)
                await pg.screenshot(path='/home/claude/aktest/par/%s-%s-%s-oben.png' % (MODE, dev, path.strip('/').replace('/', '_')))
                total = await pg.evaluate('document.documentElement.scrollHeight'); mx = 0; imgT = set(); heroT = set(); shT = {}
                ys = list(range(0, max(1, total - H), max(120, H // 3)))
                for y in ys:
                    await pg.evaluate('window.scrollTo(0,%d)' % y); await pg.wait_for_timeout(90)
                    s = await pg.evaluate(STATE); heroT.add(s['hero'])
                    for k, it in enumerate(s['items']):
                        if it['far']: continue
                        mx = max(mx, abs(it['dy'])); imgT.add(it['img']); shT.setdefault(k, set()).add(it['sh'])
                # zweites Bild in die Bildschirmmitte, Bildschirmfoto
                if len(st0['items']) > 1:
                    it = st0['items'][1]; lt = await pg.evaluate("(function(){var l=document.querySelector('[data-pg] .pg-list');return l.getBoundingClientRect().top+scrollY})()")
                    await pg.evaluate('window.scrollTo(0,%d)' % max(0, lt + it['t'] + it['fh'] / 2 - H / 2)); await pg.wait_for_timeout(900)
                    await pg.screenshot(path='/home/claude/aktest/par/%s-%s-%s-mitte.png' % (MODE, dev, path.strip('/').replace('/', '_')))
                out[dev + ' ' + path] = {'items': [[i['l'], i['t'], i['w'], i['fh'], i['z']] for i in st0['items']], 'h': st0['h'], 'maxDy': mx, 'img': sorted(imgT)[:4], 'nImg': len(imgT),
                                         'hero': sorted(heroT)[:3], 'nHero': len(heroT), 'schattenBewegt': sum(1 for v in shT.values() if len(v) > 1), 'fehler': errs, 'seite': total}
                print('%-6s %-5s %-44s Kacheln %2d  Listenhöhe %6d  grösste Verschiebung %6.1f px  Bild-Transforms %2d  Titelbild-Transforms %2d  Schatten bewegt %2d  Fehler %d' % (
                    MODE, dev, path, len(st0['items']), st0['h'], mx, len(imgT), len(heroT), out[dev + ' ' + path]['schattenBewegt'], len(errs)), flush=True)
                await pg.close()
            await ctx.close()
        await b.close()
    json.dump(out, open('/home/claude/aktest/par/%s.json' % MODE, 'w'))
asyncio.run(main())

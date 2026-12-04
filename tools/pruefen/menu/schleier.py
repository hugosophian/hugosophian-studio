# MenueWeich 1.14.0: Schleier über dem sichtbaren Teil, Seite unberührt. Aufruf: schleier.py <Basis> [lokal] [Seiten]
import asyncio, re, sys, io
from playwright.async_api import async_playwright
from PIL import Image, ImageFilter, ImageStat
BASE = sys.argv[1]; LOCAL = len(sys.argv) > 2 and sys.argv[2] == 'lokal'
MIN = open('/home/claude/hugosophian-studio/menue-weich.min.js', encoding='utf-8').read()
PAGES = ['/', '/creator', '/singer', '/model-2027', '/alchemist', '/alchemist-kurz', '/mechanic', '/creator-projects/trash-art-book', '/alchemist-projects/kuota-bike-design', '/404x']
if len(sys.argv) > 3: PAGES = sys.argv[3].split(',')
ST = """(function(){var R=document.documentElement,b=document.body,c=getComputedStyle(b),v=document.querySelector('.mw-veil'),k=document.querySelector('.menu-toggle-wrap'),p=document.querySelector('.menu-panel');
 var r=v?v.getBoundingClientRect():null,vc=v?getComputedStyle(v):null;
 return {open:R.classList.contains('menu-open'),fil:c.filter,sc:c.scale,sw:R.scrollWidth,sh:R.scrollHeight,iw:innerWidth,ih:innerHeight,cw:R.clientWidth,y:Math.round(scrollY),
  v:r?[Math.round(r.left),Math.round(r.top),Math.round(r.width),Math.round(r.height)]:null,op:vc?+(+vc.opacity).toFixed(3):null,bf:vc?(vc.backdropFilter||vc.webkitBackdropFilter):null,z:vc?vc.zIndex:null,kz:k?getComputedStyle(k).zIndex:null,pz:p?getComputedStyle(p).zIndex:null,
  next:b.nextElementSibling&&b.nextElementSibling.className}})()"""
def edges(im): return ImageStat.Stat(im.convert('L').filter(ImageFilter.FIND_EDGES)).mean[0]
async def shot(pg): return Image.open(io.BytesIO(await pg.screenshot())).convert('RGB')
async def one(b, devn, W, H, mob, dpr, path):
    ctx = await b.new_context(viewport={'width': W, 'height': H}, has_touch=mob, is_mobile=mob, device_scale_factor=dpr)
    pg = await ctx.new_page(); errs = []; ver = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:120]))
    pg.on('request', lambda r: ver.append(r.url.split('%2F')[-1]) if 'menueweich' in r.url else None)
    if LOCAL:
        async def js(route): await route.fulfill(status=200, content_type='application/javascript', body=MIN)
        await pg.route(re.compile(r'menueweich-'), js)
    await pg.goto(BASE + path, wait_until='load'); await pg.wait_for_timeout(6500 if path in ('/', '/creator', '/singer', '/model-2027', '/alchemist-kurz') else 2500)
    long = path == '/mechanic' or 'projects' in path
    if long: await pg.evaluate('window.scrollTo(0, 700)'); await pg.wait_for_timeout(600)
    if not await pg.evaluate("!!document.querySelector('[data-menu-open]')"): print(devn, path, 'kein Menü-Knopf'); await ctx.close(); return
    z = await pg.evaluate(ST); A = await shot(pg)
    await pg.evaluate("document.querySelector('[data-menu-open]').click()"); await pg.wait_for_timeout(250); m = await pg.evaluate(ST)
    await pg.wait_for_timeout(900); o = await pg.evaluate(ST); B = await shot(pg)
    if devn == 'Handy' and path in ('/mechanic', '/creator'): B.save('schleier-%s.png' % path.strip('/'))
    await pg.evaluate("document.querySelector('[data-menu-close]').click()"); await pg.wait_for_timeout(300); cm = await pg.evaluate(ST)
    await pg.wait_for_timeout(1100); c = await pg.evaluate(ST); C = await shot(pg)
    v = o['v'] or [0, 0, 0, 0]
    conds = {
        'offen': o['open'], 'Seite ohne Filter': o['fil'] == 'none', 'Seite ohne Zoom': o['sc'] == 'none',
        'Seite nicht grösser': o['sw'] == z['sw'] and o['sh'] == z['sh'] and m['sw'] == z['sw'] and m['sh'] == z['sh'],
        'Schleier deckt Bildschirm': v[0] <= 0 and v[0] + v[2] >= o['cw'] and v[1] <= (0 if not long else -150) and v[1] + v[3] >= o['ih'] + (150 if long and o['y'] + o['ih'] + 200 <= o['sh'] else 0) - 0.5,
        'Schleier in der Seite': v[1] + o['y'] >= 0 and v[1] + o['y'] + v[3] <= o['sh'],
        'voll da': o['op'] == 1, 'unterwegs': 0 < m['op'] < 1, 'Unschärfe': 'blur(10px)' in (o['bf'] or ''), 'Ebene = Knopf': o['z'] == o['kz'] and int(o['pz']) > int(o['z']),
        'gleich nach body': o['next'] == 'mw-veil', 'zu': not c['open'] and c['op'] == 0 and c['v'][3] == 0, 'beim Schliessen': 0 < cm['op'] < 1,
        'Bild unscharf': edges(B) < edges(A) * 0.8, 'Bild wieder wie vorher': abs(edges(C) - edges(A)) < edges(A) * 0.12, 'fehlerfrei': not errs}
    bad = [k for k in conds if not conds[k]]
    print('%-8s %-38s %s | %s | Seite %dx%d → offen %dx%d | Schleier %s (Bildschirm %dx%d, gescrollt %d) | Kanten zu %.1f, offen %.1f, wieder zu %.1f | %s%s' % (
        devn, path, 'OK ' if not bad else 'FEHLT ' + str(bad), (ver[:1] or ['?'])[0], z['sw'], z['sh'], o['sw'], o['sh'], o['v'], o['cw'], o['ih'], o['y'], edges(A), edges(B), edges(C), 'Fehler ' + str(errs[:2]) if errs else 'keine Fehler', ''), flush=True)
    await ctx.close()
async def links(b, devn, W, H, mob, dpr):
    ctx = await b.new_context(viewport={'width': W, 'height': H}, has_touch=mob, is_mobile=mob, device_scale_factor=dpr)
    pg = await ctx.new_page()
    if LOCAL:
        async def js(route): await route.fulfill(status=200, content_type='application/javascript', body=MIN)
        await pg.route(re.compile(r'menueweich-'), js)
    await pg.goto(BASE + '/mechanic', wait_until='load'); await pg.wait_for_timeout(3000)
    ls = await pg.evaluate("[].map.call(document.querySelectorAll('.menu-panel a[href]'),function(a,i){var h=a.getAttribute('href');return [i,a.textContent.trim(),h]}).filter(function(x){return x[2].charAt(0)==='#'})")
    res = []
    for i, txt, h in ls:
        await pg.evaluate('window.scrollTo(0,0)'); await pg.wait_for_timeout(400)
        await pg.evaluate("document.querySelector('[data-menu-open]').click()"); await pg.wait_for_timeout(900)
        await pg.evaluate("document.querySelectorAll('.menu-panel a[href]')[%d].click()" % i); await pg.wait_for_timeout(2800)
        r = await pg.evaluate("(function(){var t=document.getElementById(%r);return [Math.round(scrollY),t?Math.round(t.getBoundingClientRect().top):null,document.documentElement.classList.contains('menu-open'),location.hash]})()" % h[1:])
        res.append('«%s» → Abschnitt %s px vom oberen Rand (gescrollt %d)%s' % (txt, r[1], r[0], ', MENÜ NOCH OFFEN' if r[2] else ''))
    print(devn, '/mechanic Abschnitts-Knöpfe:', ' · '.join(res), flush=True)
    await ctx.close()
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        for devn, W, H, mob, dpr in (('Handy', 393, 729, True, 3), ('Computer', 1440, 900, False, 2)):
            for path in PAGES:
                for tryn in range(3):
                    try: await one(b, devn, W, H, mob, dpr, path); break
                    except Exception as e:
                        if tryn == 2: print(devn, path, 'ABBRUCH', str(e)[:140], flush=True)
                        await asyncio.sleep(3)
            if len(sys.argv) <= 3:
                for tryn in range(3):
                    try: await links(b, devn, W, H, mob, dpr); break
                    except Exception as e:
                        if tryn == 2: print(devn, 'Links ABBRUCH', str(e)[:140], flush=True)
                        await asyncio.sleep(3)
        await b.close()
asyncio.run(main())

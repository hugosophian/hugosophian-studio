# Schnelle Leitung: neuer Kopf (lokal eingesetzt) gegen Staging-Stand. Lage der Kacheln, alles geladen, Titelbild, Grossansicht, Cover, Fehler.
import asyncio, sys, re
from playwright.async_api import async_playwright
PAGES = sys.argv[1:] or ['creator-projects/trash-art-book', 'creator-projects/kids-kicks', 'singer-projects/favorites', 'alchemist-projects/koga-miyata-custom', 'model/2026']
ST = 'https://hugo-portfolio-daa8a9.webflow.io'
ALT = open('/home/claude/aktest/par/kopf-neu7.txt', encoding='utf-8').read(); NEU = open('/home/claude/aktest/par/kopf-neu8-vorlage.txt', encoding='utf-8').read().replace('@@MV@@', 'lokal')
STATE = """(function(){var root=document.querySelector('[data-pg]'),o={pg:!!root,n:0,ok:0,shown:0,vers:{}};
 [].forEach.call(document.querySelectorAll('[data-pg] .pg-list .pg-item .pg-img'),function(im){o.n++; if(im.complete&&im.naturalWidth>0)o.ok++; if(im.classList.contains('is-loaded'))o.shown++; var v=(/-p-(\\d+)\\./.exec(im.currentSrc||'')||[0,'orig'])[1]; o.vers[v]=(o.vers[v]||0)+1;});
 o.R=root&&root.__pgR?root.__pgR().map(function(r){return [+r.x.toFixed(1),+r.y.toFixed(1),+r.w.toFixed(1),+r.h.toFixed(1)]}):[];
 var h=document.querySelector('.pg-hero-img'); o.hero=h?[h.complete&&h.naturalWidth>0,h.classList.contains('is-loaded'),h.naturalWidth,(/-p-(\\d+)\\./.exec(h.currentSrc||'')||[0,'orig'])[1]]:null;
 var c=[].slice.call(document.querySelectorAll('[data-ps] .ps-img')); o.cov=[c.length,c.filter(function(im){return im.complete&&im.naturalWidth>0}).length]; o.covV={}; c.forEach(function(im){var v=(/-p-(\\d+)\\./.exec(im.currentSrc||im.getAttribute('src')||'')||[0,'orig'])[1]; o.covV[v]=(o.covV[v]||0)+1;});
 o.H=document.documentElement.scrollHeight; return o})()"""
DIM = "(function(){var vh=innerHeight,n=0;[].forEach.call(document.querySelectorAll('[data-pg] .pg-list.is-placed > .pg-item'),function(it){var r=it.getBoundingClientRect(),cs=getComputedStyle(it),im=it.querySelector('.pg-img');if(cs.display==='none'||(r.bottom>0&&r.top<vh&&(+cs.opacity<0.99||(im&&!(im.complete&&im.naturalWidth>0)))))n++});return n})()"
async def run(b, variant, page, W, H, dpr, dev):
    ctx = await b.new_context(viewport={'width': W, 'height': H}, has_touch=dev == 'handy', is_mobile=dev == 'handy', device_scale_factor=dpr)
    pg = await ctx.new_page(); errs = []; kb = [0]; nimg = [0]; orig = [0]
    pg.on('pageerror', lambda e: errs.append(str(e)[:160]))
    def resp(r):
        if r.request.resource_type == 'image' and 'website-files.com' in r.url and r.status == 200:
            nimg[0] += 1; kb[0] += int(r.headers.get('content-length', 0)) // 1000
            if '6a8405b1b45c89314355eedd' in r.url: orig[0] += 1
    pg.on('response', resp)
    async def handle(route):
        r = await route.fetch(); body = await r.text(); assert ALT in body
        await route.fulfill(response=r, body=body.replace(ALT, NEU) if variant == 'neu' else body)
    url = ST + '/' + page
    await pg.route(lambda u: u.split('?')[0].rstrip('/') == url, handle)
    await pg.goto(url, wait_until='load'); await pg.wait_for_timeout(3000)
    st = await pg.evaluate(STATE); y = 0; dim = 0; steps = 0
    while y < st['H'] - H:
        y += int(H * 0.6); await pg.evaluate('window.scrollTo(0,%d)' % y); await pg.wait_for_timeout(90); dim += 1 if await pg.evaluate(DIM) else 0; steps += 1
    await pg.wait_for_timeout(2500); end = await pg.evaluate(STATE); lb = None
    if end['pg'] and end['n']:
        try:
            await pg.evaluate("(function(){var r=document.querySelector('[data-pg]'); r.__pgOpen(r.querySelector('.pg-hero-img')?1:0)})()"); await pg.wait_for_timeout(1500)
            lb = await pg.evaluate("(function(){var s=document.querySelectorAll('.pg-lb-slide img'),a=[];for(var i=0;i<s.length;i++)a.push(s[i].naturalWidth);return a})()")
            await pg.evaluate("(function(){var r=document.querySelector('[data-pg]'); r.__pgOpen(0)})()"); await pg.wait_for_timeout(1200)
            lb = [lb, await pg.evaluate("(function(){var s=document.querySelectorAll('.pg-lb-slide img');return s[1]?s[1].naturalWidth:null})()")]
        except Exception as e: lb = 'FEHLER ' + str(e)[:80]
    await ctx.close()
    return {'st': st, 'end': end, 'dim': dim, 'steps': steps, 'errs': errs, 'kb': kb[0], 'nimg': nimg[0], 'orig': orig[0], 'lb': lb}
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        for page in PAGES:
            for W, H, dpr, dev in ((393, 729, 3, 'handy'), (1440, 900, 2, 'pc')):
                A = await run(b, 'alt', page, W, H, dpr, dev); N = await run(b, 'neu', page, W, H, dpr, dev)
                n = min(len(A['end']['R']), len(N['end']['R'])); dmax = max([max(abs(A['end']['R'][i][k] - N['end']['R'][i][k]) for k in range(4)) for i in range(n)] or [0])
                print('== %s %s | Kacheln %d/%d | Lage-Abweichung %.1f px | Seitenhöhe %d / %d' % (page, dev, len(A['end']['R']), len(N['end']['R']), dmax, A['end']['H'], N['end']['H']))
                for name, r in (('vorher', A), ('neu', N)):
                    e = r['end']
                    print('   %-6s Fotos %d, geladen %d, gezeigt %d, Versionen %s | Titelbild %s | Cover %s %s | Scroll: %d von %d Schritten mit fehlender Kachel | Bilder %d Stück %d kB, davon CMS-Originale %d | Grossansicht %s | Fehler %s' % (
                        name, e['n'], e['ok'], e['shown'], e['vers'], e['hero'], e['cov'], e['covV'], r['dim'], r['steps'], r['nimg'], r['kb'], r['orig'], r['lb'], r['errs'][:2]))
        await b.close()
asyncio.run(main())

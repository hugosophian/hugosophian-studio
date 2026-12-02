# Kleinere Fotos auf den Projektseiten: alter Kopf gegen neuen Kopf (lokal eingesetzt) oder Live gegen Staging.
# Aufruf: klein.py lokal|netz [seiten…]
import asyncio, json, sys, re
from playwright.async_api import async_playwright
MODE = sys.argv[1]; PAGES = sys.argv[2:] or ['creator-projects/trash-art-book', 'creator-projects/tattoo-de-hugo', 'alchemist-projects/kuota-bike-design', 'creator-projects/kids-kicks', 'model/2026']
ST = 'https://hugo-portfolio-daa8a9.webflow.io'; LV = 'https://hugosophian.studio'
ALT = open('/home/claude/aktest/par/kopf-alt4.txt', encoding='utf-8').read(); NEU = open('/home/claude/aktest/par/kopf-neu4.txt', encoding='utf-8').read()
STATE = """(function(){var its=[].slice.call(document.querySelectorAll('[data-pg] .pg-list .pg-item'));
 return its.map(function(it){var im=it.querySelector('.pg-img'),r=it.getBoundingClientRect();
  return {x:+r.left.toFixed(1),y:+(r.top+window.pageYOffset).toFixed(1),w:+r.width.toFixed(1),h:+r.height.toFixed(1),
   cur:im?(im.currentSrc||'').split('/').pop().slice(-34):null,nat:im?im.naturalWidth:0,ok:im?im.complete&&im.naturalWidth>0:null,
   loaded:im?im.classList.contains('is-loaded'):null,full:im?(im.getAttribute('data-full')||'').slice(-22):null,far:it.classList.contains('is-far')}})})()"""
async def run(b, variant, page, W, H, dpr, dev):
    ctx = await b.new_context(viewport={'width': W, 'height': H}, has_touch=dev == 'handy', is_mobile=dev == 'handy', device_scale_factor=dpr)
    pg = await ctx.new_page(); cdp = await ctx.new_cdp_session(pg); await cdp.send('Network.enable')
    errs = []; req = {}; fin = {}
    pg.on('pageerror', lambda e: errs.append('pageerror ' + str(e)[:140]))
    def resp(e):
        u = e['response']['url']
        if 'website-files.com' in u and re.search(r'\.(webp|jpe?g|png)(\?|$)', u, re.I): req[e['requestId']] = (u, e['response']['status'])
    cdp.on('Network.responseReceived', resp); cdp.on('Network.loadingFinished', lambda e: fin.__setitem__(e['requestId'], e.get('encodedDataLength', 0)))
    base = ST if (MODE == 'lokal' or variant == 'neu') else LV
    if MODE == 'lokal':
        async def handle(route):
            r = await route.fetch(); body = await r.text()
            if variant == 'neu':
                assert ALT in body; body = body.replace(ALT, NEU)
            await route.fulfill(response=r, body=body)
        await pg.route(lambda u: u.rstrip('/') == (base + '/' + page), handle)
    await pg.goto(base + '/' + page, wait_until='load'); await pg.wait_for_timeout(2500)
    start = await pg.evaluate(STATE)
    arrive = sum(fin.get(k, 0) for k in req)
    total = await pg.evaluate('document.documentElement.scrollHeight'); y = 0
    while y < total:
        y += int(H * 0.8); await pg.evaluate('window.scrollTo(0,%d)' % y); await pg.wait_for_timeout(260)
        total = await pg.evaluate('document.documentElement.scrollHeight')
    await pg.wait_for_timeout(1800)
    end = await pg.evaluate(STATE)
    # zurück nach oben: sind die ersten wieder da?
    await pg.evaluate('window.scrollTo(0,0)'); await pg.wait_for_timeout(1500)
    top = await pg.evaluate(STATE)
    lb = await pg.evaluate("""(function(){var root=document.querySelector('[data-pg]'); if(!root||!root.__pgOpen) return null; root.__pgOpen(Math.min(3,document.querySelectorAll('[data-pg] .pg-list .pg-img').length)); return 1})()""")
    await pg.wait_for_timeout(1500)
    lbs = await pg.evaluate("""[].map.call(document.querySelectorAll('.pg-lb-slide img'),function(i){return [(i.currentSrc||'').split('/').pop().slice(-34),i.naturalWidth,i.complete&&i.naturalWidth>0,Math.round(i.getBoundingClientRect().width)]})""")
    imgs = [(u, s, fin.get(k, 0)) for k, (u, s) in req.items()]
    await ctx.close()
    return {'start': start, 'end': end, 'top': top, 'lb': lbs, 'errs': errs, 'imgs': imgs, 'arrive': arrive}
def summ(r):
    cms = [i for i in r['imgs'] if '/6a8405b1b45c89314355eedd/' in i[0]]; var = [i for i in r['imgs'] if re.search(r'-p-\d+\.', i[0])]
    bad = [i for i in r['imgs'] if i[1] >= 400]
    return 'Fotos geladen %d (CMS-Originale %d / %.1f MB, kleinere %d / %.1f MB), Fehler-Antworten %d | bei Ankunft %.1f MB | gesamt %.1f MB' % (len(r['imgs']), len(cms), sum(i[2] for i in cms) / 1e6, len(var), sum(i[2] for i in var) / 1e6, len(bad), r['arrive'] / 1e6, sum(i[2] for i in r['imgs']) / 1e6)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        for page in PAGES:
            for W, H, dpr, dev in ((393, 713, 3, 'handy'), (1440, 900, 2, 'pc')):
                A = await run(b, 'alt', page, W, H, dpr, dev); N = await run(b, 'neu', page, W, H, dpr, dev)
                print('==', page, dev)
                print('   alt:', summ(A)); print('   neu:', summ(N))
                n = min(len(A['end']), len(N['end'])); dmax = max([max(abs(A['end'][i][k] - N['end'][i][k]) for k in 'xywh') for i in range(n)] or [0])
                print('   Kacheln alt/neu %d/%d | grösste Lage-Abweichung %.1f px | am Ende nicht sichtbar geladen (nah): alt %d, neu %d | oben wieder da: alt %d/%d neu %d/%d' % (
                    len(A['end']), len(N['end']), dmax,
                    sum(1 for t in A['end'] if t['ok'] is not None and not t['far'] and not (t['ok'] and t['loaded'])), sum(1 for t in N['end'] if t['ok'] is not None and not t['far'] and not (t['ok'] and t['loaded'])),
                    sum(1 for t in A['top'][:4] if t['ok'] and t['loaded']), min(4, len(A['top'])), sum(1 for t in N['top'][:4] if t['ok'] and t['loaded']), min(4, len(N['top']))))
                nat = sorted(set((t['nat']) for t in N['end'] if t['nat'])); print('   neu: Breiten der gezeigten Dateien:', nat[:12], '| Fehler:', (A['errs'] + N['errs'])[:3])
                fb = [t['cur'] for t in N['end'] + N['top'] if t['cur'] and not re.search(r'-p-\d+\.', t['cur'])]
                print('   neu: Kacheln mit Original (Ausweichweg):', len(set(fb)), '| Fehler-Antworten:', [(u.split('/')[-1][-30:], s) for u, s, _ in N['imgs'] if s >= 400][:6])
                print('   Grossansicht alt:', A['lb']); print('   Grossansicht neu:', N['lb'])
        await b.close()
asyncio.run(main())

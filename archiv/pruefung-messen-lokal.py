# Neuer Kopf (alle Fotos gleich laden, nach dem Laden auspacken, Mess-Haken) lokal eingesetzt + messen.js lokal ausgeliefert.
import asyncio, json, sys, re
from playwright.async_api import async_playwright
PAGES = sys.argv[1:] or ['creator-projects/trash-art-book', 'creator-projects/kids-kicks', 'singer-projects/favorites']
ST = 'https://hugo-portfolio-daa8a9.webflow.io'
ALT = open('/home/claude/aktest/par/kopf-neu5.txt', encoding='utf-8').read(); NEU = open('/home/claude/aktest/par/kopf-neu6.txt', encoding='utf-8').read()
TOOL = open('/home/claude/hugosophian-studio/messen.js', encoding='utf-8').read()
STATE = """(function(){var its=[].slice.call(document.querySelectorAll('[data-pg] .pg-list .pg-item')), o={n:0,src:0,done:0,loaded:0,prio:{}};
 its.forEach(function(it){var im=it.querySelector('.pg-img'); if(!im) return; o.n++; if(im.getAttribute('src')) o.src++; if(im.complete&&im.naturalWidth>0) o.done++; if(im.classList.contains('is-loaded')) o.loaded++; var p=im.getAttribute('fetchpriority'); o.prio[p]=(o.prio[p]||0)+1;});
 var root=document.querySelector('[data-pg]'); o.R=root&&root.__pgR?root.__pgR().map(function(r){return [+r.x.toFixed(1),+r.y.toFixed(1),+r.w.toFixed(1),+r.h.toFixed(1)]}):[]; o.H=document.documentElement.scrollHeight; o.pgM=typeof window.pgM; return o})()"""
DIM = "(function(){var vh=innerHeight,n=0;[].forEach.call(document.querySelectorAll('[data-pg] .pg-list.is-placed > .pg-item'),function(it){var r=it.getBoundingClientRect(),cs=getComputedStyle(it),im=it.querySelector('.pg-img');if(cs.display==='none'||(r.bottom>0&&r.top<vh&&(+cs.opacity<0.99||(im&&!(im.complete&&im.naturalWidth>0)))))n++});return n})()"
async def run(b, variant, page, W, H, dpr, dev, messen):
    ctx = await b.new_context(viewport={'width': W, 'height': H}, has_touch=dev == 'handy', is_mobile=dev == 'handy', device_scale_factor=dpr, permissions=['clipboard-read', 'clipboard-write'])
    pg = await ctx.new_page(); errs = []; tool = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:160])); pg.on('console', lambda m: errs.append('console: ' + m.text[:140]) if m.type == 'error' and 'ERR_BLOCKED_BY_ORB' not in m.text and 'Failed to load resource' not in m.text else None)
    async def handle(route):
        r = await route.fetch(); body = await r.text(); assert ALT in body
        await route.fulfill(response=r, body=body.replace(ALT, NEU) if variant == 'neu' else body)
    url = ST + '/' + page
    await pg.route(lambda u: u.split('?')[0].rstrip('/') == url, handle)
    async def toolroute(route): tool.append(route.request.url); await route.fulfill(status=200, content_type='application/javascript; charset=utf-8', body=TOOL)
    await pg.route(re.compile(r'/messen\.js$'), toolroute)
    await pg.goto(url + ('?messen' if messen else ''), wait_until='load'); await pg.wait_for_timeout(2600)
    st = await pg.evaluate(STATE)
    total = st['H']; y = 0; dim = 0; steps = 0
    while y < total - H:
        y += int(H * 0.6); await pg.evaluate('window.scrollTo(0,%d)' % y); await pg.wait_for_timeout(90); dim += 1 if await pg.evaluate(DIM) else 0; steps += 1
    await pg.wait_for_timeout(600); await pg.evaluate('window.scrollTo(0,0)'); await pg.wait_for_timeout(700)
    end = await pg.evaluate(STATE); rep = None; bar = None; clip = None; order = None
    if messen:
        bar = await pg.evaluate("(function(){var b=[].filter.call(document.body.children,function(e){return e.textContent.indexOf('MESSEN')===0})[0];return b?b.textContent:null})()")
        rep = await pg.evaluate('window.pgBericht ? window.pgBericht() : null')
        order = await pg.evaluate("(function(){var T={},bad=0;(window.pgM||[]).forEach(function(e){if(typeof e[2]!=='number'||e[2]<0||e[1]==='gap')return;var o=T[e[2]]||(T[e[2]]={});if(!(e[1] in o))o[e[1]]=e[0]});for(var k in T){var o=T[k];if(o.load==null||o.show==null||o.show<o.load-1||(o.dec!=null&&(o.dec<o.load-1||o.show<o.dec-1)))bad++}return [Object.keys(T).length,bad]})()")
        try:
            await pg.evaluate("[].filter.call(document.body.children,function(e){return e.textContent.indexOf('MESSEN')===0})[0].click()"); await pg.wait_for_timeout(200)
            await pg.locator('button', has_text='Bericht kopieren').click(); await pg.wait_for_timeout(300)
            clip = await pg.evaluate('navigator.clipboard.readText()')
            await pg.locator('button', has_text='Schliessen').click()
        except Exception as e: clip = 'FEHLER ' + str(e)[:120]
    await ctx.close()
    return {'st': st, 'end': end, 'dim': dim, 'steps': steps, 'errs': errs, 'tool': tool, 'rep': rep, 'bar': bar, 'clip': clip, 'order': order}
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        shown = False
        for page in PAGES:
            for W, H, dpr, dev in ((393, 713, 3, 'handy'), (1440, 900, 2, 'pc')):
                A = await run(b, 'alt', page, W, H, dpr, dev, False); N = await run(b, 'neu', page, W, H, dpr, dev, False); Mx = await run(b, 'neu', page, W, H, dpr, dev, True)
                n = min(len(A['st']['R']), len(N['st']['R'])); dmax = max([max(abs(A['end']['R'][i][k] - N['end']['R'][i][k]) for k in range(4)) for i in range(n)] or [0])
                print('==', page, dev, '| Lage-Abweichung %.1f px | Seitenhöhe %d / %d' % (dmax, A['end']['H'], N['end']['H']))
                for name, r in (('vorher', A), ('neu', N), ('neu+messen', Mx)):
                    s = r['st']
                    print('   %-10s nach 2,6 s ohne Scrollen: Fotos %d, mit Adresse %d, fertig geladen %d, gezeigt %d, Vorrang %s | Scrollen: %d von %d Schritten mit fehlender Kachel | Ende: geladen %d gezeigt %d | pgM %s | messen.js geholt %d | Fehler %s' % (
                        name, s['n'], s['src'], s['done'], s['loaded'], s['prio'], r['dim'], r['steps'], r['end']['done'], r['end']['loaded'], s['pgM'], len(r['tool']), r['errs'][:2]))
                print('   Mess-Anzeige:', (Mx['bar'] or '').replace('\n', ' | ')[:230])
                print('   Marken (Kacheln, davon mit falscher Reihenfolge):', Mx['order'], '| Kopieren gleich Bericht:', (Mx['clip'] or '')[:40] == (Mx['rep'] or '')[:40] and len(Mx['clip'] or '') > 200, '| Länge', len(Mx['rep'] or ''))
                if not shown and dev == 'handy': shown = True; print('--- BERICHT (Handy) ---'); print(Mx['rep']); print('--- ENDE ---')
        await b.close()
asyncio.run(main())

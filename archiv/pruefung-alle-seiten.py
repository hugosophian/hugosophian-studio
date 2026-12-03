# Staging, alle Projektseiten: jede Kachel geladen und sichtbar? Welche Datei? Fehler? Dazu 4 andere Seiten auf Fehler.
import asyncio, re, sys, glob, os, json
from playwright.async_api import async_playwright
ST = 'https://hugo-portfolio-daa8a9.webflow.io'; dev = sys.argv[1]
W, H, dpr = (393, 713, 3) if dev == 'handy' else (1440, 900, 2)
names = sorted(os.path.basename(f)[2:-5] for f in glob.glob('/home/claude/aktest/p23/s_*.html'))
PAGES = [n.replace('_', '/') for n in names if re.match(r'(creator-projects|alchemist-projects|singer-projects|model)_', n)]
OTHER = ['', 'creator', 'mechanic', 'alchemist-kurz', 'singer', 'model-2027', 'alchemist']
STATE = """(function(){return [].map.call(document.querySelectorAll('[data-pg] .pg-list .pg-item'),function(it){var im=it.querySelector('.pg-img');
 return im?{cur:(im.currentSrc||'').split('/').pop(),nat:im.naturalWidth,ok:im.complete&&im.naturalWidth>0,loaded:im.classList.contains('is-loaded'),far:it.classList.contains('is-far'),w:Math.round(it.getBoundingClientRect().width)}:null}).filter(Boolean)})()"""
async def main():
    out = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        for page in PAGES + OTHER:
            ctx = await b.new_context(viewport={'width': W, 'height': H}, has_touch=dev == 'handy', is_mobile=dev == 'handy', device_scale_factor=dpr)
            pg = await ctx.new_page(); cdp = await ctx.new_cdp_session(pg); await cdp.send('Network.enable'); errs = []; failed = []; ids = {}; bytes_ = [0, 0]; fin = {}
            pg.on('pageerror', lambda e: errs.append(str(e)[:120]))
            cdp.on('Network.requestWillBeSent', lambda e: ids.__setitem__(e['requestId'], e['request']['url']))
            def lf(e):
                u = ids.get(e['requestId'], '')
                if 'website-files.com' in u and not e.get('canceled'): failed.append((u.split('/')[-1][-28:], e.get('errorText', '')[:26], e.get('blockedReason')))
            cdp.on('Network.loadingFailed', lf)
            def lfin(e):
                u = ids.get(e['requestId'], '')
                if '/6a8405b1b45c89314355eedd/' in u: bytes_[0] += e.get('encodedDataLength', 0)
                elif re.search(r'-p-\d+\.', u): bytes_[1] += e.get('encodedDataLength', 0)
            cdp.on('Network.loadingFinished', lfin)
            try:
                await pg.goto(ST + '/' + page, wait_until='load', timeout=45000)
            except Exception as e:
                print('%-44s LADEFEHLER %s' % (page, str(e)[:60])); await ctx.close(); continue
            await pg.wait_for_timeout(2200)
            if page in OTHER:
                print('%-44s (andere Seite) Fehler: %s | pgSmall da: %s' % ('/' + page, errs[:2], await pg.evaluate('typeof window.pgSmall'))); await ctx.close(); continue
            total = await pg.evaluate('document.documentElement.scrollHeight'); y = 0; bad_mid = 0
            DIM = "(function(){var vh=innerHeight,n=0;[].forEach.call(document.querySelectorAll('[data-pg] .pg-list.is-placed > .pg-item'),function(it){var r=it.getBoundingClientRect(),cs=getComputedStyle(it);if(cs.display==='none'||(r.bottom>0&&r.top<vh&&+cs.opacity<0.99))n++});return n})()"
            while y < total:
                y += int(H * 0.8); await pg.evaluate('window.scrollTo(0,%d)' % y); await pg.wait_for_timeout(230)
                bad_mid += await pg.evaluate(DIM)
                total = await pg.evaluate('document.documentElement.scrollHeight')
            await pg.wait_for_timeout(1500); end = await pg.evaluate(STATE)
            await pg.evaluate('window.scrollTo(0,0)'); await pg.wait_for_timeout(3200); top = await pg.evaluate(STATE)
            near_bad = sum(1 for t in end if not t['far'] and not (t['ok'] and t['loaded']))
            top_bad = sum(1 for t in top if not t['far'] and not (t['ok'] and t['loaded']))
            var = sum(1 for t in end + top if re.search(r'-p-\d+\.', t['cur'])); orig = sum(1 for t in end + top if t['cur'] and not re.search(r'-p-\d+\.', t['cur']))
            soft = [(t['w'], t['nat']) for t in end + top if t['nat'] and t['nat'] < t['w'] * dpr * 0.98 and re.search(r'-p-\d+\.', t['cur'])]
            print('%-44s Kacheln %2d | versteckt/durchsichtig beim Scrollen ' % (page, len(end)) + str(bad_mid) + ' | unten nicht da %d | oben nicht da %d | kleinere/Original gezeigt %d/%d | zu klein gewählt %d | CMS %.1f MB + kleinere %.1f MB | Fehler %s | fehlgeschlagen %d %s' % (
                near_bad, top_bad, var, orig, len(soft), bytes_[0] / 1e6, bytes_[1] / 1e6, errs[:1], len(failed), failed[:1]))
            await ctx.close()
        await b.close()
asyncio.run(main())

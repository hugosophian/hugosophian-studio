# Bilder nicht laden sehen (Hugo 2.12.2026, 14:22): Galerie → Vorschau → «Galerie öffnen» → Projektseite.
# Misst, wann Titelbild und die ersten 4 Galeriebilder auf der Projektseite fertig sind (ms nach Seitenstart) und ob sie aus dem Zwischenspeicher kommen.
# Aufruf: warm.py <live|staging> <mbit> <verweil_ms> [projekt-pfad] [galerie-pfad] [handy|pc]
import asyncio, json, sys
from playwright.async_api import async_playwright
MODE, MBIT, DWELL = sys.argv[1], float(sys.argv[2]), int(sys.argv[3])
PROJ = sys.argv[4] if len(sys.argv) > 4 else '/creator-projects/trash-art-book'
GAL = sys.argv[5] if len(sys.argv) > 5 else '/creator'
DEV = sys.argv[6] if len(sys.argv) > 6 else 'handy'
BASE = 'https://hugo-portfolio-daa8a9.webflow.io' if MODE == 'staging' else 'https://hugosophian.studio'
INIT = """(function(){if(!/-projects\\/|\\/model\\//.test(location.pathname))return;var t0=performance.now();window.__w={first:[],hero:null,seen:{}};
  function scan(){var root=document.querySelector('[data-pg]');if(!root)return;
    var h=root.querySelector('.pg-hero-img');if(h&&window.__w.hero===null&&h.classList.contains('is-loaded'))window.__w.hero=Math.round(performance.now());
    var im=root.querySelectorAll('.pg-list .pg-img');for(var i=0;i<Math.min(4,im.length);i++){if(!window.__w.seen[i]&&im[i].classList.contains('is-loaded')){window.__w.seen[i]=Math.round(performance.now());}}}
  var iv=setInterval(scan,16);setTimeout(function(){clearInterval(iv)},20000);})();"""
FIX = """(function(){if(location.hostname==='hugosophian.studio')return;function fix(){[].forEach.call(document.querySelectorAll('a[href^="https://hugosophian.studio/"]'),function(a){a.setAttribute('href',a.getAttribute('href').replace('https://hugosophian.studio',''))})}
  var mo=new MutationObserver(fix);mo.observe(document,{childList:true,subtree:true});document.addEventListener('DOMContentLoaded',fix);addEventListener('load',function(){fix();setTimeout(function(){mo.disconnect()},1500)});})();"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        W, H = (393, 713) if DEV == 'handy' else (1440, 900)
        ctx = await b.new_context(viewport={'width': W, 'height': H}, has_touch=DEV == 'handy', device_scale_factor=1)
        await ctx.add_init_script(INIT)
        await ctx.add_init_script(FIX)   # nur für die Messung auf webflow.io: Projekt-Links aus dem CMS zeigen sonst auf die Live-Adresse
        pg = await ctx.new_page(); cdp = await ctx.new_cdp_session(pg)
        pg.on('console', lambda m: print('   KONSOLE', m.type, m.text[:200]) if m.type in ('error', 'warning') and len(sys.argv) > 7 else None)
        pg.on('pageerror', lambda e: print('   SEITENFEHLER', str(e)[:200]))
        await cdp.send('Network.enable')
        log = []; T0 = [0]
        import time
        def ev(kind):
            def f(e):
                log.append((time.time(), kind, e))
            return f
        for k in ('Network.requestWillBeSent', 'Network.responseReceived', 'Network.loadingFinished', 'Network.loadingFailed', 'Network.requestServedFromCache'): cdp.on(k, ev(k.split('.')[1]))
        await cdp.send('Network.emulateNetworkConditions', {'offline': False, 'latency': 60, 'downloadThroughput': MBIT * 1e6 / 8, 'uploadThroughput': 5e6 / 8})
        await pg.goto(BASE + GAL, wait_until='load')
        # warten, bis die Galerie ruhig ist
        for _ in range(80):
            ok = await pg.evaluate("(function(){var r=document.querySelector('[data-lib]');return !!(r&&document.querySelector('a.lib-card'))&&!document.documentElement.classList.contains('lib-loading')})()")
            if ok: break
            await pg.wait_for_timeout(250)
        await pg.wait_for_timeout(9000)
        # Karte des Projekts in die Mitte holen (Fokus), dann in die Mitte tippen
        opened = False
        for attempt in range(4):
            await pg.evaluate("(function(p){var a=[].filter.call(document.querySelectorAll('a.lib-card'),function(x){try{return new URL(x.getAttribute('href'),location.href).pathname===p}catch(e){return false}})[0];if(a){a.focus({preventScroll:true});}return !!a})(%s)" % json.dumps(PROJ))
            await pg.wait_for_timeout(1600)
            if DEV == 'handy': await pg.touchscreen.tap(W // 2, H // 2)
            else: await pg.mouse.click(W // 2, H // 2)
            await pg.wait_for_timeout(500)
            st = await pg.evaluate("(function(){var r=document.querySelector('[data-lib]'),o=document.querySelector('.lib-pv-open');return {pv:!!(r&&r.classList.contains('is-pv')),href:o?o.getAttribute('href'):''}})()")
            if st['pv'] and st['href'] and st['href'].rstrip('/').endswith(PROJ):
                opened = True; break
            if st['pv']:
                await pg.keyboard.press('Escape'); await pg.wait_for_timeout(1200)
        if not opened: print('Vorschau nicht geöffnet', st); await b.close(); return
        await pg.wait_for_timeout(max(0, DWELL - 500))
        tnav = time.time()
        async with pg.expect_navigation(wait_until='commit'):
            await pg.evaluate("document.querySelector('.lib-pv-open').click()")
        await pg.wait_for_timeout(9000)
        r = await pg.evaluate("""(function(){var w=window.__w||{};var root=document.querySelector('[data-pg]');var out={hero:w.hero,first:[],nav:Math.round(performance.getEntriesByType('navigation')[0].responseEnd)};
          var im=root?root.querySelectorAll('.pg-list .pg-img'):[];for(var i=0;i<Math.min(4,im.length);i++){var u=im[i].getAttribute('data-full')||im[i].getAttribute('src');var e=performance.getEntriesByName(u)[0];
            out.first.push({t:(w.seen||{})[i]||null,kb:e?Math.round(e.encodedBodySize/1024):null,netz:e?Math.round(e.transferSize/1024):null,dauer:e?Math.round(e.duration):null});}
          var res=performance.getEntriesByType('resource').filter(function(e){return /\\.(webp|jpe?g|png)/i.test(e.name)});out.bilderGestartet=res.length;out.bilderNetzKb=Math.round(res.reduce(function(a,e){return a+e.transferSize},0)/1024);return out;})()""")
        print('%-7s %-5s %4.0f Mbit Verweilen %4d ms  %-36s Titelbild fertig %5s ms | erste 4 fertig nach: %s ms | aus Netz geladen (kB): %s | Bilder gestartet %d' % (
            MODE, DEV, MBIT, DWELL, PROJ, r['hero'], [x['t'] for x in r['first']], [x['netz'] for x in r['first']], r['bilderGestartet']))
        if len(sys.argv) > 7:
            req = {}
            for t, kind, e in log:
                rid = e.get('requestId')
                if kind == 'requestWillBeSent':
                    u = e['request']['url']
                    if any(x in u for x in ('IMG_7125', 'IMG_7133', 'IMG_7134', 'IMG_7135', 'IMG_7136', 'trash-art-book')): req[rid] = {'u': u.split('/')[-1][-22:], 'start': t - tnav, 'typ': e.get('type'), 'ini': (e.get('initiator') or {}).get('type')}
                elif rid in req:
                    if kind == 'responseReceived': req[rid]['cache'] = e['response'].get('fromDiskCache') or e['response'].get('fromPrefetchCache'); req[rid]['status'] = e['response'].get('status')
                    elif kind == 'requestServedFromCache': req[rid]['mem'] = True
                    elif kind == 'loadingFinished': req[rid]['ende'] = t - tnav; req[rid]['kb'] = round(e.get('encodedDataLength', 0) / 1024)
                    elif kind == 'loadingFailed': req[rid]['fehl'] = (e.get('errorText') or '') + (' abgebrochen' if e.get('canceled') else '') + ' blocked=' + str(e.get('blockedReason')) + ' cors=' + str(e.get('corsErrorStatus')); req[rid]['ende'] = t - tnav
            for r in sorted(req.values(), key=lambda r: r['start']):
                print('   %+7.2f s → %+7.2f s  %-22s %-9s %-7s Cache:%s%s  %s kB  %s' % (r['start'], r.get('ende', float('nan')), r['u'], r.get('typ'), r.get('ini'), r.get('cache'), ' Speicher' if r.get('mem') else '', r.get('kb'), r.get('fehl', '')))
        await b.close()
asyncio.run(main())

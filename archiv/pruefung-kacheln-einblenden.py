# Kacheln blenden beim Hereinkommen weich ein (Hugo 2.12.2026, 16:11). Prüfung.
# Aufruf: ein.py <live|lokal|staging> [seiten…]   lokal = aktuelle Live-Seite mit kopf-neu3.txt statt des Head-Blocks, der gerade live ist (kopf-neu2.txt)
import asyncio, json, sys, re
from playwright.async_api import async_playwright
MODE = sys.argv[1]; BASE = 'https://hugo-portfolio-daa8a9.webflow.io' if MODE == 'staging' else 'https://hugosophian.studio'
PAGES = sys.argv[2:] or ['/creator-projects/trash-art-book', '/model/2026', '/creator-projects/kids-kicks', '/singer-projects/favorites']
CUR = open('archiv/website-head-2026-12-02-nachher.html', encoding='utf-8').read().rstrip('\n'); NEW = open('archiv/website-head-2026-12-02-nachher.html', encoding='utf-8').read().rstrip('\n')
JS = """(async function(speed){var root=document.querySelector('[data-pg]'),list=root&&root.querySelector('.pg-list');if(!list)return null;var items=[].slice.call(list.querySelectorAll('.pg-item'));
  var vh=innerHeight,total=document.documentElement.scrollHeight,y=0,miss=0,frames=0,first={},full={},t0=performance.now(),lowest=1;
  function rect(it){var lt=list.getBoundingClientRect().top,top=lt+parseFloat(it.style.top||0),w=parseFloat(it.style.width||0),f=it.querySelector('.pg-frame'),ar=parseFloat(f&&f.style.aspectRatio)||1;return [top,top+w/ar];}
  function snap(){frames++;items.forEach(function(it,k){var r=rect(it);if(r[0]<vh-2&&r[1]>2){var far=it.classList.contains('is-far'),op=far?0:parseFloat(getComputedStyle(it).opacity),now=performance.now()-t0;
      if(far||!it.classList.contains('is-in'))miss++;if(first[k]===undefined){first[k]=[now,op];}if(op>=0.99&&full[k]===undefined)full[k]=now;}else{delete first[k+'x'];}});}
  for(var dir=0;dir<2;dir++){while(dir?y>0:y<total-vh){y+=dir?-speed:speed;window.scrollTo(0,Math.max(0,y));await new Promise(function(r){requestAnimationFrame(function(){requestAnimationFrame(r)})});snap();}
    await new Promise(function(r){setTimeout(r,1200)});
    items.forEach(function(it){var r=rect(it);if(r[0]<vh-2&&r[1]>2){lowest=Math.min(lowest,it.classList.contains('is-far')?0:parseFloat(getComputedStyle(it).opacity));}});}
  var starts=Object.keys(first).map(function(k){return first[k][1]}),dur=Object.keys(full).map(function(k){return full[k]-first[k][0]});
  var out=items.filter(function(it){var r=rect(it);return !(r[0]<vh&&r[1]>0)&&!it.classList.contains('is-far')&&parseFloat(getComputedStyle(it).opacity)>0.01}).length;
  return {frames:frames,miss:miss,n:starts.length,startMax:Math.max.apply(0,starts.concat([0])),durMax:Math.round(Math.max.apply(0,dur.concat([0]))),durMin:Math.round(Math.min.apply(0,dur.concat([9999]))),lowest:lowest,tiles:items.length,full:Object.keys(full).length};})(%d)"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        for W, H, dev in ((393, 713, 'handy'), (1440, 900, 'pc')):
            ctx = await b.new_context(viewport={'width': W, 'height': H}, has_touch=dev == 'handy', device_scale_factor=1)
            if MODE == 'lokal':
                async def handle(route):
                    r = await route.fetch(); t = await r.text()
                    if CUR in t: t = t.replace(CUR, NEW, 1)
                    else: print('!! Block nicht gefunden', route.request.url)
                    await route.fulfill(response=r, body=t)
                await ctx.route(lambda u: u.rstrip('/').startswith(BASE + '/') and not re.search(r'\.(js|css|webp|png|jpg|woff2?)(\?|$)', u), handle)
            for path in PAGES:
                for speed in [int(x) for x in __import__('os').environ.get('SPEEDS', '10,40').split(',')]:
                    pg = await ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:140]))
                    await pg.goto(BASE + path, wait_until='load'); await pg.wait_for_timeout(2500)
                    r = await pg.evaluate(JS % speed)
                    if not r: print(MODE, dev, path, 'keine Galerie'); await pg.close(); continue
                    print('%-7s %-5s %-34s %2d px/Bild: %4d Bilder | Kachel im Bildschirm ohne «is-in»: %d | Kacheln %d, alle wurden voll sichtbar: %s | Deckkraft beim ersten Erscheinen höchstens %.2f | Einblenden dauerte %d–%d ms | nach dem Halt kleinste Deckkraft im Bildschirm %.2f | Fehler %d' % (
                        MODE, dev, path, speed, r['frames'], r['miss'], r['tiles'], r['full'] == r['n'], r['startMax'], r['durMin'], r['durMax'], r['lowest'], len(errs)), flush=True)
                    for e in errs[:2]: print('   FEHLER', e)
                    await pg.close()
            await ctx.close()
        await b.close()
asyncio.run(main())

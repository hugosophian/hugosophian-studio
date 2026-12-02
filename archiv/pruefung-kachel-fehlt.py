# Springt eine ganze Kachel erst im Bildschirm ins Bild? (Hugo 2.12.2026, 16:11, Aufnahme live)
# Je Bild beim Scrollen: Kacheln, deren Platz im Bildschirm liegt, die aber nicht gezeichnet sind (is-far) oder deren Foto fehlt.
import asyncio, json, sys
from playwright.async_api import async_playwright
MODE = sys.argv[1]; BASE = 'https://hugo-portfolio-daa8a9.webflow.io' if MODE == 'staging' else 'https://hugosophian.studio'
PATH = sys.argv[2] if len(sys.argv) > 2 else '/creator-projects/trash-art-book'
WAIT = int(sys.argv[3]) if len(sys.argv) > 3 else 1500
JS = """(async function(speed){var root=document.querySelector('[data-pg]'),list=root.querySelector('.pg-list'),items=[].slice.call(list.querySelectorAll('.pg-item'));
  var out=[],vh=innerHeight,total=document.documentElement.scrollHeight,y=0,t0=performance.now(),log=[];
  function snap(){var lt=list.getBoundingClientRect().top;items.forEach(function(it,k){var top=lt+parseFloat(it.style.top||0),w=parseFloat(it.style.width||0),f=it.querySelector('.pg-frame'),ar=parseFloat(f&&f.style.aspectRatio)||1,h=w/ar;
      if(top<vh-8&&top+h>8){var far=it.classList.contains('is-far'),im=it.querySelector('.pg-img'),op=im?parseFloat(getComputedStyle(im).opacity):1,ok=im?(im.complete&&im.naturalWidth>0):true;
        if(far||op<0.99||!ok)log.push([Math.round(performance.now()-t0),Math.round(pageYOffset),k,far?1:0,+op.toFixed(2),ok?1:0,Math.round(top)]);}});}
  while(y<total-vh){y+=speed;window.scrollTo(0,y);await new Promise(function(r){requestAnimationFrame(function(){requestAnimationFrame(r)})});snap();}
  return {log:log,frames:Math.round((total-vh)/speed)};})(%d)"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        for W, H, dev in ((393, 713, 'handy'), (1440, 900, 'pc')):
            for speed in (12, 40):
                ctx = await b.new_context(viewport={'width': W, 'height': H}, has_touch=dev == 'handy', device_scale_factor=1)
                pg = await ctx.new_page(); await pg.goto(BASE + PATH, wait_until='load'); await pg.wait_for_timeout(WAIT)
                r = await pg.evaluate(JS % speed); log = r['log']
                far = [x for x in log if x[3]]; noimg = [x for x in log if not x[3] and not x[5]]; fade = [x for x in log if not x[3] and x[5] and x[4] < 0.99]
                print('%-7s %-5s %2d px/Bild, %d Bilder: Kachel im Bildschirm nicht gezeichnet: %d (Kacheln %s) | Foto noch nicht geladen: %d | Foto blendet gerade ein: %d' % (
                    MODE, dev, speed, r['frames'], len(far), sorted({x[2] for x in far}), len(noimg), len(fade)))
                for x in far[:5]: print('     ', x)
                await ctx.close()
        await b.close()
asyncio.run(main())

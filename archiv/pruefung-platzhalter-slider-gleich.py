# /mechanic «Fertige Projekte»: Live gegen Staging – Zustand jeder Karte + Bild des Sliders, Handy und Computer.
import asyncio, json, sys, io
import numpy as np
from PIL import Image
from playwright.async_api import async_playwright
SITES={'live':'https://hugosophian.studio','staging':'https://hugo-portfolio-daa8a9.webflow.io'}
STATE="""[].map.call(document.querySelectorAll('.team-slider_cms_item'),function(c){
  var q=function(s){return c.querySelector(s)}, im=q('.project-slider-image'), b=q('.bas-image-before'), a=q('.bas-image-after-h'), w=q('.bas-wrapper'), inp=q('input[fb-before-after-input]'), h=q('.bas-handle-h'), n=q('.team-slider_card_name');
  var vis=function(e){if(!e)return null;var r=e.getBoundingClientRect(),s=getComputedStyle(e);return s.display!=='none'&&s.visibility!=='hidden'&&+s.opacity>0&&r.width>0&&r.height>0};
  return {name:n?n.textContent.trim():'',bild:im?[im.complete,im.naturalWidth,vis(im)]:null,
    vorher:b?[b.className.indexOf('w-dyn-bind-empty')>=0,!!b.getAttribute('src'),b.naturalWidth,vis(b)]:null,
    nachher:a?[a.className.indexOf('w-dyn-bind-empty')>=0,!!a.getAttribute('src'),a.naturalWidth,vis(a)]:null,
    rahmen:w?[(w.getAttribute('style')||'').replace(/\\s+/g,''),w.hasAttribute('data-fit'),Math.round(w.getBoundingClientRect().width),Math.round(w.getBoundingClientRect().height)]:null,
    regler:inp?[vis(inp),inp.getAttribute('aria-label')]:null,griff:h?[vis(h),getComputedStyle(h).top]:null,
    karte:[Math.round(c.getBoundingClientRect().width),Math.round(c.getBoundingClientRect().height),c.className.replace(/\\s+/g,' ')]}})"""
async def run(b, site, W, H, dev):
    ctx = await b.new_context(viewport={'width': W, 'height': H}, has_touch=dev == 'handy', is_mobile=dev == 'handy', device_scale_factor=1)
    pg = await ctx.new_page(); errs = []; reqs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:160])); pg.on('console', lambda m: errs.append('console: ' + m.text[:160]) if m.type == 'error' else None)
    pg.on('request', lambda r: reqs.append(r.url) if ('IMG_3274' in r.url or 'IMG_3273' in r.url) else None)
    await pg.goto(SITES[site] + '/mechanic', wait_until='load'); await pg.wait_for_timeout(3500)
    comp = pg.locator('.team-slider_component').first
    await comp.evaluate("e=>e.scrollIntoView({block:'center'})"); await pg.wait_for_timeout(2500)
    out = {'zustand': await pg.evaluate(STATE), 'fehler': errs, 'platzhalter_anfragen': len(reqs), 'bilder': []}
    box = await comp.bounding_box(); out['slider'] = [round(box['width']), round(box['height'])] if box else None
    shots = []
    for i in range(4):
        if box: shots.append(await comp.screenshot())
        nxt = pg.locator('.team-slider_component .team-slider_btn_element.is-next').first
        try:
            if await nxt.is_visible(): await nxt.click(timeout=1500)
            else: await pg.evaluate("document.querySelector('.team-slider_component .swiper').swiper.slideNext()")
        except Exception as e:
            try: await pg.evaluate("document.querySelector('.team-slider_component .swiper').swiper.slideNext()")
            except Exception as e2: out['fehler'].append('weiter: ' + str(e2)[:120])
        await pg.wait_for_timeout(1100)
    out['zustand_ende'] = await pg.evaluate(STATE)
    await ctx.close(); return out, shots
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        for W, H, dev in ((393, 713, 'handy'), (1440, 900, 'pc')):
            r = {}
            for site in ('live', 'staging'): r[site] = await run(b, site, W, H, dev)
            L, S = r['live'], r['staging']
            print('==', dev, '| Slider', L[0]['slider'], S[0]['slider'], '| Platzhalter-Anfragen live', L[0]['platzhalter_anfragen'], 'staging', S[0]['platzhalter_anfragen'], '| Fehler live', len(L[0]['fehler']), 'staging', len(S[0]['fehler']))
            for e in S[0]['fehler'][:4]: print('   Fehler staging:', e)
            for e in L[0]['fehler'][:2]: print('   Fehler live:', e)
            for key in ('zustand', 'zustand_ende'):
                for a, c in zip(L[0][key], S[0][key]):
                    d = {k: (a[k], c[k]) for k in a if a[k] != c[k]}
                    print('   %-12s %-14s' % (key, a['name'][:14]), 'gleich' if not d else 'ANDERS: ' + json.dumps(d, ensure_ascii=False)[:300])
            for i, (x, y) in enumerate(zip(L[1], S[1])):
                A = np.asarray(Image.open(io.BytesIO(x)).convert('RGB')).astype(int); B = np.asarray(Image.open(io.BytesIO(y)).convert('RGB')).astype(int)
                if A.shape != B.shape: print('   Bild', i, 'Grösse verschieden', A.shape, B.shape); continue
                diff = np.abs(A - B); print('   Bild %d: Pixel verschieden %.3f %% | grösste Abweichung %d' % (i, 100 * (diff.max(axis=2) > 8).mean(), diff.max()))
                open('/home/claude/aktest/p23/%s-%d-live.png' % (dev, i), 'wb').write(x); open('/home/claude/aktest/p23/%s-%d-staging.png' % (dev, i), 'wb').write(y)
        await b.close()
asyncio.run(main())

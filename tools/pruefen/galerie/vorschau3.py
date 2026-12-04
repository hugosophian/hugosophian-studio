# Vorschau natürlich (ohne Kürzen): Karte mit langem Text suchen, Handy. Lokaler Bau über live.
import asyncio, re, sys, hashlib, base64, io
from playwright.async_api import async_playwright
from PIL import Image
W, H, dpr, mob = (393, 729, 3, True) if len(sys.argv) < 2 else (375, 600, 2, True)
REPO = '/home/claude/hugosophian-studio/'; BASE = 'https://hugosophian.studio'
def sri(f): return 'sha384-' + base64.b64encode(hashlib.sha384(open(REPO + f, 'rb').read()).digest()).decode()
ST = """(function(){var p=document.querySelector('.lib-pv-panel'),w=document.querySelector('.gx-pv-scroll'),n=document.querySelector('.gx-pv-in'),b=document.querySelector('.lib-pv .hs-sbar'),t=document.querySelector('.lib-pv-text');function r(e){if(!e)return null;var q=e.getBoundingClientRect();return [Math.round(q.left),Math.round(q.top),Math.round(q.width),Math.round(q.height)]}
 var m=document.querySelector('.lib-pv-media img');return {name:document.querySelector('.lib-pv-name').textContent,text:[Math.round(n.scrollTop),n.scrollHeight,n.clientHeight],oben:w.style.getPropertyValue('--pv-top'),unten:w.style.getPropertyValue('--pv-fade'),bild:r(m),datei:m?m.naturalWidth:0,titel:r(document.querySelector('.lib-pv-name')),jahr:r(document.querySelector('.lib-pv-year')),link:r(document.querySelector('.lib-pv-open')),textfeld:r(t),lesefeld:r(n),leiste:r(b),on:b?b.className:null,flaeche:r(p),flaecheScroll:[p.scrollTop,p.scrollHeight,p.clientHeight],rahmen:r(document.querySelector('.lib-pv-frame'))}})()"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        ctx = await b.new_context(viewport={'width': W, 'height': H}, has_touch=mob, is_mobile=mob, device_scale_factor=dpr)
        pg = await ctx.new_page(); errs = []
        async def doc(route):
            r = await route.fetch(); t = await r.text(); k = t.find("F='galerie.min.js'")
            m = re.search(r"I='(sha384-[^']+)'", t[k:k + 300]); t = t.replace(m.group(1), sri('galerie.min.js'))
            await route.fulfill(response=r, body=t)
        await pg.route(lambda u: u.rstrip('/').endswith('/creator'), doc)
        async def js(route): await route.fulfill(status=200, content_type='application/javascript', headers={'access-control-allow-origin': '*'}, body=open(REPO + 'galerie.min.js', encoding='utf-8').read())
        await pg.route(re.compile(r'galerie\.min\.js'), js)
        pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
        await pg.goto(BASE + '/creator', wait_until='domcontentloaded', timeout=60000); await pg.wait_for_timeout(9000)
        best = None; seen = []
        for gy in (.42, .3, .6, .2, .5, .12, .68):
            for gx in (.5, .25, .75, .1, .9):
                if not await pg.evaluate("!!document.querySelector('[data-lib]')"): print('weg navigiert'); return
                await pg.touchscreen.tap(W * gx, H * gy); await pg.wait_for_timeout(1800)
                if await pg.evaluate("document.querySelector('[data-lib]').classList.contains('is-pv')"):
                    st = await pg.evaluate(ST); seen.append((st['name'], st['text'][1], st['text'][2]))
                    if st['text'][1] > st['text'][2] + 8: best = st; break
                    await pg.evaluate("document.querySelector('.lib-pv').click()"); await pg.wait_for_timeout(1500)
            if best: break
        print('gesehen:', seen, '| Fehler', errs[:2])
        if not best: await b.close(); return
        print('oben :', best)
        A = Image.open(io.BytesIO(await pg.screenshot())).convert('RGB')
        await pg.evaluate("var p=document.querySelector('.gx-pv-in');p.scrollTop=p.scrollHeight"); await pg.wait_for_timeout(2500)
        print('ende :', await pg.evaluate(ST))
        B = Image.open(io.BytesIO(await pg.screenshot())).convert('RGB')
        w, h = A.size; s = 393 / w; out = Image.new('RGB', (int(w*s)*2+10, int(h*s)), 'white'); out.paste(A.resize((int(w*s), int(h*s))), (0, 0)); out.paste(B.resize((int(w*s), int(h*s))), (int(w*s)+10, 0)); out.save('vorschau3-%d.png' % H)
        await ctx.close(); await b.close()
asyncio.run(main())

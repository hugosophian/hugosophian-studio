# Durchlauf der Mess-Anzeige im Test-Chrome: welche Schritte erscheinen wann, bleibt die Fläche heil?
import asyncio, io, re, hashlib, base64, sys, os
from playwright.async_api import async_playwright
from PIL import Image
import numpy as np
REPO = '/home/claude/hugosophian-studio/'; ECHT = 'echt' in sys.argv
def sri(f): return 'sha384-' + base64.b64encode(hashlib.sha384(open(REPO + f, 'rb').read()).digest()).decode()
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--ignore-certificate-errors'], proxy={'server': os.environ['HTTPS_PROXY']})
        ctx = await b.new_context(viewport={'width': 393, 'height': 653}, device_scale_factor=3, has_touch=True, is_mobile=True); pg = await ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
        if not ECHT:
            async def doc(route):
                r = await route.fetch(); t = await r.text(); k = t.find("F='galerie.min.js'")
                m = re.search(r"I='(sha384-[^']+)'", t[k:k + 300]); t = t.replace(m.group(1), sri('galerie.min.js')); await route.fulfill(response=r, body=t)
            await pg.route(re.compile(r'/creator(\?.*)?$'), doc)
            async def js(route): await route.fulfill(status=200, content_type='application/javascript', headers={'access-control-allow-origin': '*'}, body=open(REPO + 'galerie.min.js', encoding='utf-8').read())
            await pg.route(re.compile(r'galerie\.min\.js'), js)
        await pg.goto('https://hugo-portfolio-daa8a9.webflow.io/creator?messen', wait_until='domcontentloaded')
        Q = "(function(){var e=[].filter.call(document.querySelectorAll('pre'),function(p){return /^SCHRITT/.test(p.textContent)})[0];return e?[Math.round(performance.now()),e.textContent.split('\\n')[0]]:null})()"
        seen = []; 
        for i in range(85):
            await pg.wait_for_timeout(400); r = await pg.evaluate(Q)
            if r and (not seen or seen[-1][1] != r[1]):
                seen.append(r)
                if '4 Fl' in r[1] or 'fertig' in r[1] or (len(seen) == 1): await pg.screenshot(path='/tmp/galerie-lauf-%d.png' % len(seen))
            if r and 'fertig' in r[1]: break
        print('Fehler:', errs or 'keine')
        for t, s in seen: print('  %5.1f s  %s' % (t / 1000, s))
        txt = await pg.evaluate("[].map.call(document.querySelectorAll('pre'),function(p){return p.textContent}).filter(function(t){return /^SCHRITT|canvas\\.gx/.test(t)}).join('\\n=====\\n')")
        print(txt)
        im = Image.open(io.BytesIO(await pg.screenshot())); im.save('/tmp/galerie-lauf-ende.png')
        a = np.asarray(im.convert('L'), dtype=np.float32)
        for lab, x0 in (('A', 6), ('B', 56), ('C', 106), ('D', 156), ('E', 206)):
            r = a[300 * 3 + 6:324 * 3 - 6, x0 * 3 + 3:(x0 + 20) * 3 - 3]; print('   Muster %s am Ende: Wechsel zwischen Nachbarspalten %.0f (einzeln sichtbar ab rund 200)' % (lab, np.abs(np.diff(r, axis=1)).mean()))
        await b.close()
asyncio.run(main())

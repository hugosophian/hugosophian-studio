# Mess-Anzeige der Galerie (?messen) im Test-Chrome ansehen: normaler Start, Start mit falscher Dichte, ohne ?messen. Aufruf: mess_anzeige.py
import asyncio, io, re, hashlib, base64, sys, os
from playwright.async_api import async_playwright
REPO = '/home/claude/hugosophian-studio/'
def sri(f): return 'sha384-' + base64.b64encode(hashlib.sha384(open(REPO + f, 'rb').read()).digest()).decode()
async def lauf(p, name, VW, VH, D, mob, start=None, frage='?messen'):
    b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--ignore-certificate-errors'], proxy={'server': os.environ['HTTPS_PROXY']})
    kw = dict(viewport={'width': VW, 'height': VH}, device_scale_factor=start or D)
    if mob: kw.update(has_touch=True, is_mobile=True)
    ctx = await b.new_context(**kw); pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
    async def doc(route):
        r = await route.fetch(); t = await r.text(); k = t.find("F='galerie.min.js'")
        m = re.search(r"I='(sha384-[^']+)'", t[k:k + 300]); t = t.replace(m.group(1), sri('galerie.min.js')); await route.fulfill(response=r, body=t)
    await pg.route(re.compile(r'/creator(\?.*)?$'), doc)
    async def js(route): await route.fulfill(status=200, content_type='application/javascript', headers={'access-control-allow-origin': '*'}, body=open(REPO + 'galerie.min.js', encoding='utf-8').read())
    await pg.route(re.compile(r'galerie\.min\.js'), js)
    await pg.goto('https://hugo-portfolio-daa8a9.webflow.io/creator' + frage, wait_until='domcontentloaded'); await pg.wait_for_timeout(6500)
    if start:
        cdp = await ctx.new_cdp_session(pg); await cdp.send('Emulation.setDeviceMetricsOverride', {'width': VW, 'height': VH, 'deviceScaleFactor': D, 'mobile': mob})
        r = await cdp.send('Page.captureScreenshot', {'format': 'png'}); await pg.wait_for_timeout(1500)
        r = await cdp.send('Page.captureScreenshot', {'format': 'png'}); open('/tmp/galerie-mess-%s.png' % name, 'wb').write(base64.b64decode(r['data']))
    else: await pg.screenshot(path='/tmp/galerie-mess-%s.png' % name)
    txt = await pg.evaluate("(function(){var e=[].filter.call(document.querySelectorAll('pre'),function(p){return /Galerie @/.test(p.textContent)})[0];return e?e.textContent:null})()")
    print('== %s | Fehler: %s\n%s' % (name, errs or 'keine', txt)); await b.close()
async def main():
    async with async_playwright() as p:
        await lauf(p, 'handy', 393, 729, 3, True)
        await lauf(p, 'handy-dichte', 393, 729, 3, True, start=1)
        await lauf(p, 'handy-ohne', 393, 729, 3, True, frage='')
asyncio.run(main())

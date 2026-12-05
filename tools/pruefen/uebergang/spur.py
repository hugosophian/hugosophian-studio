# Was hält den Hinflug auf? Zeichnet im Test-Chrome (gedrosselter Prozessor) auf, was der Haupt-Faden der Projektseite während des
# Seitenübergangs tut, und listet die langen Brocken (über 20 ms) mit Namen und Quelle.
# Aufruf: spur.py <Basis> [drossel=4] [pc] [seite=/creator] [karte=x,y]
import asyncio, io, os, sys, json
from playwright.async_api import async_playwright
from PIL import Image
BASIS = [a for a in sys.argv[1:] if a.startswith('http')][0].rstrip('/'); PC = 'pc' in sys.argv
DR = float(([a[8:] for a in sys.argv if a.startswith('drossel=')] or ['4'])[0])
VW, VH, D = (1440, 900, 2) if PC else (393, 729, 3)
INIT = "addEventListener('pagereveal',function(e){var v=e.viewTransition;if(!v)return;performance.mark('hs-vt-an');v.finished.then(function(){performance.mark('hs-vt-aus')})});"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--ignore-certificate-errors'], proxy={'server': os.environ['HTTPS_PROXY']})
        kw = dict(viewport={'width': VW, 'height': VH}, device_scale_factor=D)
        if not PC: kw.update(has_touch=True, is_mobile=True)
        ctx = await b.new_context(**kw); pg = await ctx.new_page(); await ctx.add_init_script(INIT)
        await pg.goto(BASIS + '/creator', wait_until='domcontentloaded', timeout=90000); await pg.wait_for_timeout(6500)
        im = Image.open(io.BytesIO(await pg.screenshot())).convert('L'); W, H = im.size; px = im.load(); ziel = None
        K = [a[6:] for a in sys.argv if a.startswith('karte=')]
        if K: ziel = tuple(float(v) for v in K[0].split(','))
        else:
            for y in range(int(H * .3), int(H * .7), 9):
                for x in range(int(W * .25), int(W * .75), 9):
                    if all(px[x + dx, y + dy] > 60 for dx in (-12, 0, 12) for dy in (-12, 0, 12)): ziel = (x / D, y / D); break
                if ziel: break
        PJ = [a[8:] for a in sys.argv if a.startswith('projekt=')]
        if PJ:   # Karte über die Tastatur öffnen (Fokus + Enter), unabhängig davon, wo sie liegt
            await pg.evaluate("(function(s){var a=document.querySelector('a.lib-card[href*=\"'+s+'\"]');a.focus()})('%s')" % PJ[0]); await pg.wait_for_timeout(900); await pg.keyboard.press('Enter')
        elif PC: await pg.mouse.click(*ziel)
        else: await pg.touchscreen.tap(*ziel)
        await pg.wait_for_timeout(2500)
        go = await pg.evaluate("(function(){var a=document.querySelector('.lib-pv-go');if(!a)return null;var r=a.getBoundingClientRect();return {href:a.href,x:r.left+r.width/2,y:r.top+r.height/2}})()")
        if not go: print('keine Vorschau'); await b.close(); return
        cdp = await ctx.new_cdp_session(pg); await cdp.send('Emulation.setCPUThrottlingRate', {'rate': DR})
        await b.start_tracing(page=pg, categories=['devtools.timeline', 'disabled-by-default-devtools.timeline', 'blink.user_timing', 'v8.execute', 'loading', 'disabled-by-default-v8.cpu_profiler'])
        if PC: await pg.mouse.click(go['x'], go['y'])
        else: await pg.touchscreen.tap(go['x'], go['y'])
        await pg.wait_for_timeout(5000)
        raw = await b.stop_tracing(); io.open('/tmp/spur.json', 'wb').write(raw)
        print('==', go['href'].split('/')[-1], '| Drossel', DR, '| Handy' if not PC else '| Computer', '| Spur', len(raw) // 1024, 'kB')
        await b.close()
asyncio.run(main())

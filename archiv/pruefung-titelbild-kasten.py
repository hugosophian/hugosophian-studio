# Titelbild auf den Projektseiten (Staging): Kasten, Zuschnitt, Seitenverhältnis – Handy und Computer.
import asyncio, re, glob, os, json
from playwright.async_api import async_playwright
ST = 'https://hugo-portfolio-daa8a9.webflow.io'
names = sorted(os.path.basename(f)[2:-5] for f in glob.glob('/home/claude/aktest/p23/s_*.html'))
PAGES = [n.replace('_', '/') for n in names if re.match(r'(creator-projects|alchemist-projects|singer-projects|model)_', n)]
JS = """(function(){var m=document.querySelector('[data-pg] .pg-hero-media'), i=document.querySelector('[data-pg] .pg-hero-img'); if(!m||!i) return null;
 var b=m.getBoundingClientRect(), r=i.getBoundingClientRect(), cs=getComputedStyle(i), cm=getComputedStyle(m);
 return {box:[Math.round(b.width),Math.round(b.height)],img:[Math.round(r.width),Math.round(r.height)],nat:[i.naturalWidth,i.naturalHeight],fit:cs.objectFit,pos:cs.objectPosition,wc:cs.willChange,
  bg:cm.backgroundColor,ov:cm.overflow,src:(i.currentSrc||'').split('/').pop().slice(-40),loading:i.getAttribute('loading'),dec:i.decoding,vh:window.innerHeight,vw:window.innerWidth}})()"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        for W, H, dpr, dev in ((393, 713, 3, 'handy'), (430, 932, 3, 'handy gross'), (1440, 900, 2, 'pc'), (1920, 1080, 1, 'pc gross')):
            ctx = await b.new_context(viewport={'width': W, 'height': H}, has_touch=dev.startswith('handy'), is_mobile=dev.startswith('handy'), device_scale_factor=dpr)
            pg = await ctx.new_page(); out = []
            for page in (PAGES if dev in ('handy', 'pc') else PAGES[:3]):
                try:
                    await pg.goto(ST + '/' + page, wait_until='load', timeout=45000); await pg.wait_for_timeout(1500)
                    r = await pg.evaluate(JS)
                except Exception as e:
                    r = None
                if r: out.append((page, r))
            print('==', dev, W, H, 'dpr', dpr)
            for page, r in out:
                ar = r['nat'][0] / r['nat'][1] if r['nat'][1] else 0
                needw = max(r['img'][0], r['img'][1] * ar) * dpr
                print('  %-40s Kasten %4d×%-4d Bild %4d×%-4d fit=%s natürlich %d×%d (%.2f) → nötig %4d px breit | %s' % (page, r['box'][0], r['box'][1], r['img'][0], r['img'][1], r['fit'], r['nat'][0], r['nat'][1], ar, needw, r['src'][-22:]))
            if out: print('  Stil: will-change', out[0][1]['wc'], '| Hintergrund Kasten', out[0][1]['bg'], '| overflow', out[0][1]['ov'], '| loading', out[0][1]['loading'], '| decoding', out[0][1]['dec'], '| Kasten/Fenster: Breite %.3f Höhe %.3f' % (out[0][1]['box'][0] / W, out[0][1]['box'][1] / H))
            await ctx.close()
        await b.close()
asyncio.run(main())

# Kleiner Versuch: Wann fordert Chrome bei einem lazy-Bild noch die erste Adresse an, obwohl sie beim Lesen der Seite getauscht wurde?
import asyncio
from playwright.async_api import async_playwright
A = 'https://cdn.prod.website-files.com/6a8405b1b45c89314355eedd/6afd750b58a4d60a840568df_6999c12ca85b23427efa3903_IMG_7134.webp'
B = 'https://cdn.prod.website-files.com/6992403e102cfd81a327e8b1/6999c12ca85b23427efa3903_IMG_7134-p-1600.webp'
HEAD = """<script>
var mo=new MutationObserver(function(l){l.forEach(function(r){[].forEach.call(r.addedNodes,function(n){if(n.nodeType===1&&n.matches('img.t')){ %s }})})});
mo.observe(document.documentElement,{childList:true,subtree:true});
document.addEventListener('DOMContentLoaded',function(){mo.disconnect(); var im=document.querySelector('img.t'); %s });
</script>"""
def html(swap, dcl, pos): return '<!doctype html><html><head><meta name="viewport" content="width=device-width, initial-scale=1">' + HEAD % (swap, dcl) + '</head><body><div style="height:%dpx"></div><img class="t" loading="lazy" src="%s" style="width:300px"><div style="height:3000px"></div><script src="https://cdn.jsdelivr.net/npm/swiper@8/swiper-bundle.min.js"></script></body></html>' % (pos, A)
CASES = [
 ('1 nur tauschen (setAttribute), Bild weit unten', "n.setAttribute('src','%s')" % B, "", 6000),
 ('2 tauschen, Bild nah (im ersten Bildschirm)', "n.setAttribute('src','%s')" % B, "", 100),
 ('3 tauschen + bei DCL loading entfernen', "n.setAttribute('src','%s')" % B, "im.removeAttribute('loading')", 6000),
 ('4 tauschen + bei DCL src entfernen, 300 ms später wieder setzen', "n.setAttribute('src','%s')" % B, "var s=im.getAttribute('src'); im.removeAttribute('loading'); im.removeAttribute('src'); setTimeout(function(){im.setAttribute('src',s)},300)", 6000),
 ('5 wie 4, aber Bild nah', "n.setAttribute('src','%s')" % B, "var s=im.getAttribute('src'); im.removeAttribute('loading'); im.removeAttribute('src'); setTimeout(function(){im.setAttribute('src',s)},300)", 100),
 ('6 nichts tauschen, bei DCL src entfernen (wie heute), Bild nah', "", "im.removeAttribute('loading'); im.removeAttribute('src')", 100),
 ('7 beim Lesen: loading entfernen UND tauschen, Bild nah', "n.removeAttribute('loading'); n.setAttribute('src','%s')" % B, "", 100),
 ('8 beim Lesen: neues Bild-Element statt des alten, Bild nah', "var c=document.createElement('img'); c.className='t'; c.loading='lazy'; c.style.width='300px'; c.src='%s'; n.replaceWith(c)" % B, "", 100),
]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for name, swap, dcl, pos in CASES:
            ctx = await b.new_context(viewport={'width': 393, 'height': 713}); pg = await ctx.new_page(); reqs = []
            pg.on('request', lambda r: reqs.append('A (voll)' if r.url == A else 'B (klein)') if r.url in (A, B) else None)
            url = 'https://hugo-portfolio-daa8a9.webflow.io/__versuch'
            body = html(swap, dcl, pos)
            await pg.route(url, lambda route: route.fulfill(status=200, content_type='text/html', body=body))
            await pg.goto(url, wait_until='load'); await pg.wait_for_timeout(1500); before = list(reqs)
            await pg.evaluate("document.querySelector('img.t').scrollIntoView()"); await pg.wait_for_timeout(1500)
            cur = await pg.evaluate("(document.querySelector('img.t').currentSrc||'').slice(-22)")
            print('%-62s vor Scrollen: %-22s nach Scrollen: %-28s gezeigt: %s' % (name, before, reqs, cur))
            await ctx.close()
        await b.close()
asyncio.run(main())

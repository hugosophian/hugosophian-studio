# Probe für den Rückflug nach der Ankunft: Läuft eine Web Animation der neuen Seite (aus dem Speicher) schon WÄHREND des Überblendens
# des Seitenwechsels sichtbar mit (neues Seiten-Bild ist «live»), oder steht sie, bis das Überblenden fertig ist? WebKit und Chrome.
import asyncio, io, os, sys
from playwright.async_api import async_playwright
from PIL import Image
K = 4   # Zeitlupe
VT = "@view-transition{navigation:auto}@keyframes hsvi{from{opacity:0}}@keyframes hsvo{to{opacity:0}}::view-transition-old(root){animation:hsvo %.2fs ease both}::view-transition-new(root){animation:hsvi %.2fs ease both}" % (.3 * K, .3 * K)
A = """<!doctype html><meta name=viewport content='width=device-width'><style>""" + VT + """body{margin:0;background:#222;color:#fff;font:20px sans-serif}
#f{position:fixed;left:0;top:0;width:100vw;height:125vw;background:#e00000;transform-origin:0 0;display:none}#w{position:fixed;inset:0;background:#fff;display:none}</style>
<p style='padding:300px 20px'>Galerie <button id=go>los</button></p><div id=w></div><div id=f></div>
<script>window.__log=[];
go.onclick=function(){w.style.display=f.style.display='block';setTimeout(function(){location.href='/__b'},60)};
addEventListener('pagereveal',function(e){__log.push('start, vt='+!!e.viewTransition+' rf='+sessionStorage.getItem('rf'));if(!sessionStorage.getItem('rf'))return;sessionStorage.removeItem('rf');w.style.display=f.style.display='block';
var k=[],i,N=30,t,p;function bez(x){var lo=0,hi=1,t=x,i,v;for(i=0;i<22;i++){t=(lo+hi)/2;v=3*(1-t)*(1-t)*t*.7+3*(1-t)*t*t*.2+t*t*t;if(v<x)lo=t;else hi=t}return 3*(1-t)*t*t+t*t*t}
for(i=0;i<=N;i++){t=i/N;p=1-bez(t);k.push({offset:t,transform:'translate('+(20*(1-p))+'px,'+(24*(1-p))+'px) scale('+(.9+.1*p)+','+(.48+.52*p)+')'})}
f.animate(k,{duration:%d,fill:'both'});w.animate([{opacity:1},{opacity:0}],{duration:%d,delay:%d,fill:'both'})});
addEventListener('pagereveal',function(e){__log.push('pagereveal vt='+!!e.viewTransition)});</script>""" % (900 * K, 550 * K, 250 * K)
B = """<!doctype html><meta name=viewport content='width=device-width'><style>""" + VT + """body{margin:0;background:#fff;font:20px sans-serif}.h{width:100vw;height:125vw;background:#e00000}</style>
<div class=h></div><p style='padding:20px'>Projektseite Text Text Text<br><button id=back onclick='sessionStorage.setItem("rf",1);history.back()'>zurück</button></p>"""
async def lauf(p, motor):
    b = await (p.webkit.launch(proxy={'server': os.environ['HTTPS_PROXY']}) if motor == 'webkit' else p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--ignore-certificate-errors', '--enable-features=BackForwardCache'], ignore_default_args=['--disable-back-forward-cache'], proxy={'server': os.environ['HTTPS_PROXY']}))
    ctx = await b.new_context(viewport={'width': 393, 'height': 729}, ignore_https_errors=True); pg = await ctx.new_page()
    async def a(r): await r.fulfill(status=200, content_type='text/html; charset=utf-8', body=A)
    async def bb(r): await r.fulfill(status=200, content_type='text/html; charset=utf-8', body=B)
    await ctx.route('**/__a', a); await ctx.route('**/__b', bb)
    await pg.goto('https://hugo-portfolio-daa8a9.webflow.io/__a'); await pg.wait_for_timeout(1500)
    await pg.click('#go'); await pg.wait_for_url('**/__b'); await pg.wait_for_timeout(2500)
    await pg.evaluate("setTimeout(function(){sessionStorage.setItem('rf',1);history.back()},0)"); t = asyncio.get_event_loop().time(); F = []
    while asyncio.get_event_loop().time() - t < 1.15 * K:
        try:
            sh = await pg.screenshot(timeout=3000); im = Image.open(io.BytesIO(sh)).convert('RGB'); px = im.load(); y = 0
            while y < im.height and px[100, y][0] > 180 and px[100, y][1] < 90: y += 1   # Unterkante des roten Kastens bei x = 100 (deckend rot)
            yy = 0
            for q in range(im.height - 1, -1, -1):   # unterste Zeile mit Rotstich (auch halb durchsichtig)
                r, g, bl = px[100, q]
                if r - g > 40 and r - bl > 40: yy = q; break
            F.append(((asyncio.get_event_loop().time() - t) / K, y, yy, px[100, 600]))
        except Exception as e: pass
        await pg.wait_for_timeout(60)
    print(motor, await pg.evaluate("window.__log"), await pg.evaluate("location.pathname"))
    print('   Zeit in s (echt) : Unterkante deckend / mit Rotstich / Farbe bei y=600')
    for ts, y, yy, c in F: print('   %.2f : %4d / %4d  %s' % (ts, y, yy, c))
    await b.close()
async def main():
    async with async_playwright() as p:
        for m in ('webkit',): await lauf(p, m)
asyncio.run(main())

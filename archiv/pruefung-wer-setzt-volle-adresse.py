# Wer setzt nach dem Tausch wieder die volle Adresse an ein Bild? (setAttribute und .src abhören, mit Aufrufer)
import asyncio, sys
from playwright.async_api import async_playwright
ST = 'https://hugo-portfolio-daa8a9.webflow.io'; page = 'creator-projects/trash-art-book'
ALT = open('/home/claude/aktest/par/kopf-alt4.txt', encoding='utf-8').read(); NEU = open('/home/claude/aktest/par/kopf-neu4.txt', encoding='utf-8').read()
INIT = """(function(){var t0=performance.now(), n=0;
 function say(how,el,v){ if(String(v).indexOf('/6a8405b1b45c89314355eedd/')<0||String(v).indexOf('IMG_71')<0) return; if(++n>12) return;
   var st=(new Error().stack||'').split('\\n').slice(2,6).map(function(s){return s.trim().replace(/https?:\\/\\/[^ )]*\\//,'')}).join(' < ');
   console.log('SETZT '+(performance.now()-t0).toFixed(0)+' ms '+how+' '+(el.className||el.tagName)+' in Dokument='+document.contains(el)+' | '+String(v).slice(-20)+' | '+st); }
 var sa=Element.prototype.setAttribute; Element.prototype.setAttribute=function(k,v){ if(k==='src'&&this.tagName==='IMG') say('setAttribute',this,v); return sa.apply(this,arguments); };
 var d=Object.getOwnPropertyDescriptor(HTMLImageElement.prototype,'src'); Object.defineProperty(HTMLImageElement.prototype,'src',{get:d.get,set:function(v){ say('.src=',this,v); return d.set.call(this,v); },configurable:true});
 document.addEventListener('DOMContentLoaded',function(){console.log('DCL '+(performance.now()-t0).toFixed(0)+' ms')});})()"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        ctx = await b.new_context(viewport={'width': 393, 'height': 713}, has_touch=True, is_mobile=True, device_scale_factor=3)
        pg = await ctx.new_page(); await pg.add_init_script(INIT); out = []
        pg.on('console', lambda m: out.append(m.text) if m.text.startswith(('SETZT', 'DCL')) else None)
        async def handle(route):
            r = await route.fetch(); body = await r.text(); await route.fulfill(response=r, body=body.replace(ALT, NEU))
        await pg.route(lambda u: u.rstrip('/') == (ST + '/' + page), handle)
        await pg.goto(ST + '/' + page, wait_until='load'); await pg.wait_for_timeout(2500)
        for l in out[:16]: print(l[:560])
        print('Meldungen:', len(out))
        await b.close()
asyncio.run(main())

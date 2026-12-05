# PROBE 1 (vor dem Umbau): Ändert ein umschliessendes Element «Seite» mit display:contents irgendetwas am Layout?
# Jede Seite wird zweimal geladen, wie veröffentlicht (A) und mit der Hülle um alle Designer-Elemente im Body (B).
# Verglichen werden die Kästen aller Elemente (Lage und Grösse) und die Höhe der Seite. Animierte Seiten: Zufall und Uhr fest.
# Aufruf: probe_huelle.py <Ordner mit Staging-HTML> <handy|pc> [seite,seite]
import asyncio, os, re, sys, json
from playwright.async_api import async_playwright
D = sys.argv[1]; G = sys.argv[2]; NUR = sys.argv[3].split(',') if len(sys.argv) > 3 else None
BASIS = 'https://hugo-portfolio-daa8a9.webflow.io'
GER = {'handy': dict(viewport={'width': 393, 'height': 729}, device_scale_factor=2, has_touch=True, is_mobile=True), 'pc': dict(viewport={'width': 1440, 'height': 900}, device_scale_factor=1)}
def pfad(n): return '/' if n == 'start' else '/' + n.replace('__', '/')
def huelle(h):
    m = re.search(r'<body[^>]*>', h); a = m.end()
    b = h.find('<script src="https://d3e54v103j8qbb.cloudfront.net/js/jquery', a)
    assert b > a
    return h[:a] + '<div class="seite" data-barba="container" data-barba-namespace="probe" style="display:contents">' + h[a:b] + '</div>' + h[b:]
FEST = "(function(){var s=7;Math.random=function(){s=(s*16807)%2147483647;return (s-1)/2147483646};})();"
MESS = """(function(){var out=[];function pfad(e){var p=[];while(e&&e!==document.documentElement){if(!(e.classList&&e.classList.contains('seite'))){var i=0,s=e;while((s=s.previousElementSibling))if(!(s.classList&&s.classList.contains('seite')))i++;p.unshift(e.tagName.toLowerCase()+(e.classList&&e.classList[0]?'.'+e.classList[0]:'')+(e.parentElement&&e.parentElement.classList.contains('seite')?'':''))}e=e.parentElement}return p.join('>')}
[].forEach.call(document.querySelectorAll('html *'),function(e){if(/^(SCRIPT|STYLE|LINK|META|TITLE|HEAD|CANVAS)$/.test(e.tagName)||(e.classList&&e.classList.contains('seite')))return;var r=e.getBoundingClientRect();if(!r.width&&!r.height)return;out.push([pfad(e),Math.round(r.left*2)/2,Math.round((r.top+scrollY)*2)/2,Math.round(r.width*2)/2,Math.round(r.height*2)/2])});
return {n:out.length,h:document.documentElement.scrollHeight,bodyKinder:document.body.children.length,k:out}})()"""
async def main():
    namen = NUR or sorted(f[:-5] for f in os.listdir(D))
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--ignore-certificate-errors'], proxy={'server': os.environ['HTTPS_PROXY']})
        sem = asyncio.Semaphore(3); erg = {}
        async def lauf(n, art):
            ctx = await b.new_context(**GER[G]); await ctx.add_init_script(FEST)
            pg = await ctx.new_page(); err = []
            pg.on('pageerror', lambda e: err.append(str(e)[:140]))
            html = open(os.path.join(D, n + '.html'), encoding='utf-8').read()
            if art == 'B': html = huelle(html)
            async def doc(route):
                if route.request.resource_type == 'document' and route.request.url.split('?')[0].rstrip('/') == (BASIS + pfad(n)).rstrip('/'): await route.fulfill(status=200, content_type='text/html; charset=utf-8', body=html)
                else: await route.continue_()
            await pg.route('**/*', doc)
            await pg.goto(BASIS + pfad(n), wait_until='load', timeout=90000)
            await pg.wait_for_timeout(9000 if n in ('start', 'creator', 'singer', 'model-2027', 'alchemist-kurz') else 4500)
            r = await pg.evaluate(MESS); r['fehler'] = err
            await pg.screenshot(path='/home/claude/bau/probe/%s-%s-%s.png' % (n, G, art))
            await ctx.close(); return r
        async def paar(n):
            async with sem:
                try:
                    A = await lauf(n, 'A'); B = await lauf(n, 'B')
                except Exception as e: erg[n] = 'FEHLER ' + str(e)[:120]; return
                ka = {}; kb = {}
                for k in A['k']: ka.setdefault(k[0], []).append(k[1:])
                for k in B['k']: kb.setdefault(k[0], []).append(k[1:])
                ab = 0; bsp = []
                for k in set(ka) | set(kb):
                    if ka.get(k) != kb.get(k):
                        ab += 1
                        if len(bsp) < 3: bsp.append((k[-70:], (ka.get(k) or ['-'])[0], (kb.get(k) or ['-'])[0]))
                erg[n] = dict(elemente=A['n'], elementeB=B['n'], hoehe=(A['h'], B['h']), abweichend=ab, bsp=bsp, fehlerA=A['fehler'][:2], fehlerB=B['fehler'][:2])
        await asyncio.gather(*[paar(n) for n in namen]); await b.close()
    for n in namen:
        e = erg[n]
        if isinstance(e, str): print('%-44s %s' % (n, e)); continue
        print('%-44s Elemente %4d/%4d  Höhe %6d/%6d  abweichend %3d %s %s' % (n, e['elemente'], e['elementeB'], e['hoehe'][0], e['hoehe'][1], e['abweichend'], 'FEHLER A:%s B:%s' % (e['fehlerA'], e['fehlerB']) if e['fehlerA'] or e['fehlerB'] else '', e['bsp'] if e['abweichend'] else ''))
asyncio.run(main())

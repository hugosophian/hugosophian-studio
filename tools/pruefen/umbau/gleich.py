# VORHER-NACHHER in Ruhe (Umbau auf Barba, 5.12.2026): lädt jede Seite von zwei Adressen (z. B. Live = vorher, Staging = nachher) und vergleicht
#   1. Lage und Grösse aller Elemente (das Element «Seite» selbst zählt nicht, es hat keinen Kasten), 2. Seitenhöhe,
#   3. das Bild des ersten Fensters (mittlere Abweichung je Farbwert, 0 bis 255), 4. Fehler in der Konsole.
# Zufall ist fest (Math.random), damit Seiten mit zufälliger Anordnung vergleichbar sind. Laufende Szenen (/alchemist-kurz, Startseite,
# Galerien) schwanken von selbst: Gegenprobe mit zweimal derselben Adresse (A = B).
# Aufruf: gleich.py <A> <B> <handy|pc> [nur=/creator,/mechanic] [bilder=Ordner] [webkit]
import asyncio, io, os, re, sys, json
from playwright.async_api import async_playwright
from PIL import Image, ImageChops, ImageStat
A, B, G = sys.argv[1].rstrip('/'), sys.argv[2].rstrip('/'), sys.argv[3]
NUR = ([a[4:].split(',') for a in sys.argv if a.startswith('nur=')] or [None])[0]
BILDER = ([a[7:] for a in sys.argv if a.startswith('bilder=')] or [None])[0]; WK = 'webkit' in sys.argv
SEITEN = [l.strip() for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'seiten.txt')) if l.strip()]
GER = {'handy': dict(viewport={'width': 393, 'height': 729}, device_scale_factor=2, has_touch=True, is_mobile=True), 'pc': dict(viewport={'width': 1440, 'height': 900}, device_scale_factor=1)}
LANG = re.compile(r'^/($|creator$|singer$|model-2027$|alchemist-kurz$)')
FEST = "(function(){var s=7;Math.random=function(){s=(s*16807)%2147483647;return (s-1)/2147483646};})();"
MESS = """(function(){var out=[];function ohne(e){return e.classList&&e.classList.contains('seite')}
function pfad(e){var p=[];while(e&&e!==document.documentElement){if(!ohne(e)){p.unshift(e.tagName.toLowerCase()+(e.classList&&e.classList[0]?'.'+e.classList[0]:''))}e=e.parentElement}return p.join('>')}
[].forEach.call(document.querySelectorAll('html *'),function(e){if(/^(SCRIPT|STYLE|LINK|META|TITLE|HEAD|CANVAS)$/.test(e.tagName)||ohne(e))return;var r=e.getBoundingClientRect();if(!r.width&&!r.height)return;out.push([pfad(e),Math.round(r.left*2)/2,Math.round((r.top+scrollY)*2)/2,Math.round(r.width*2)/2,Math.round(r.height*2)/2])});
return {n:out.length,h:document.documentElement.scrollHeight,k:out,titel:document.title,ns:document.documentElement.getAttribute('data-hs')||''}})()"""
def name(p): return (p.strip('/') or 'start').replace('/', '__')
async def main():
    seiten = NUR or SEITEN
    if BILDER: os.makedirs(BILDER, exist_ok=True)
    async with async_playwright() as p:
        if WK: b = await p.webkit.launch(proxy={'server': os.environ['HTTPS_PROXY']})
        else: b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--ignore-certificate-errors'], proxy={'server': os.environ['HTTPS_PROXY']})
        ger = dict(GER[G]); 
        if WK: ger['ignore_https_errors'] = True
        sem = asyncio.Semaphore(3); erg = {}
        async def lauf(basis, pf):
            ctx = await b.new_context(**ger); await ctx.add_init_script(FEST)
            pg = await ctx.new_page(); err = []
            pg.on('pageerror', lambda e: err.append(str(e)[:140]))
            await pg.goto(basis + pf, wait_until='load', timeout=90000)
            await pg.wait_for_timeout(9000 if LANG.search(pf) else 4500)
            r = await pg.evaluate(MESS); r['fehler'] = err
            r['bild'] = Image.open(io.BytesIO(await pg.screenshot())).convert('RGB')
            await ctx.close(); return r
        async def paar(pf):
            async with sem:
                try: a = await lauf(A, pf); c = await lauf(B, pf)
                except Exception as e: erg[pf] = 'FEHLER ' + str(e)[:120]; return
                ka = {}; kb = {}
                for k in a['k']: ka.setdefault(k[0], []).append(k[1:])
                for k in c['k']: kb.setdefault(k[0], []).append(k[1:])
                ab = [k for k in set(ka) | set(kb) if ka.get(k) != kb.get(k)]
                d = ImageStat.Stat(ImageChops.difference(a['bild'], c['bild'])).mean; d = sum(d) / 3
                if BILDER:
                    w, h = a['bild'].size; s = Image.new('RGB', (w * 2 + 8, h), (255, 0, 255)); s.paste(a['bild'], (0, 0)); s.paste(c['bild'], (w + 8, 0))
                    s.resize(((w * 2 + 8) // (2 if G == 'handy' else 1), h // (2 if G == 'handy' else 1))).save('%s/%s-%s.jpg' % (BILDER, name(pf), G), quality=80)
                erg[pf] = dict(n=(a['n'], c['n']), h=(a['h'], c['h']), ab=len(ab), bsp=[(k[-60:], (ka.get(k) or ['-'])[0], (kb.get(k) or ['-'])[0]) for k in ab[:2]], bild=d, fa=a['fehler'][:2], fb=c['fehler'][:2], titel=a['titel'] == c['titel'], ns=c['ns'])
        await asyncio.gather(*[paar(s) for s in seiten]); await b.close()
    gut = 0
    for s in seiten:
        e = erg[s]
        if isinstance(e, str): print('%-42s %s' % (s, e)); continue
        ok = e['ab'] == 0 and e['h'][0] == e['h'][1] and e['bild'] <= 2 and not e['fb'] and e['titel']; gut += ok
        print('%-42s %s Elemente %4d/%4d Höhe %6d/%6d abweichend %3d Bild %5.2f %s%s%s' % (s, 'OK ' if ok else '?? ', e['n'][0], e['n'][1], e['h'][0], e['h'][1], e['ab'], e['bild'], ('ns=' + e['ns'] + ' ') if e['ns'] else '', ('FEHLER A:%s B:%s ' % (e['fa'], e['fb'])) if e['fa'] or e['fb'] else '', e['bsp'] if e['ab'] else ''))
    print('%d von %d Seiten ohne jede Abweichung (%s, %s)' % (gut, len(seiten), G, 'WebKit' if WK else 'Chrome'))
asyncio.run(main())

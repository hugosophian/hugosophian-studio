# ANKUNFT (5.12.2026): dieselbe Seite einmal FRISCH GELADEN und einmal ÜBER DEN UNTERBAU ERREICHT (von einer anderen Seite aus, ohne Neuladen).
# Beide müssen in Ruhe gleich dastehen: Lage und Grösse aller Elemente, Seitenhöhe, Bild des ersten Fensters, Konsole.
# Warum es diese Prüfung braucht: gleich.py lädt jede Seite frisch. Was nur beim Wechsel ohne Neuladen schiefgeht, sieht es nicht.
# So blieb am 5.12. unbemerkt, dass der Hinweis hinten in der Galerie nach der Ankunft von der Startseite fehlte und sein Kasten immer
# weiter wuchs (der Stil des gemeinsamen Bausteins hsSchrift war mit der vorigen Seite abgeräumt worden): Hugos Aufnahme 20:44.
# Aufruf: ankunft.py <staging|lokal> <handy|pc> [von=/404] [nur=/creator,/mechanic] [bilder=Ordner] [webkit]
#   von = Seite, von der aus gewechselt wird (für die Seite selbst: /alchemist). Der Wechsel läuft wie ein Menü-Link (hs.geh, Art fade).
import asyncio, io, os, re, sys
from playwright.async_api import async_playwright
from PIL import Image, ImageChops, ImageStat
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import stand
A, G = sys.argv[1], sys.argv[2]
NUR = ([a[4:].split(',') for a in sys.argv if a.startswith('nur=')] or [None])[0]
VON = ([a[4:] for a in sys.argv if a.startswith('von=')] or ['/404'])[0]
BILDER = ([a[7:] for a in sys.argv if a.startswith('bilder=')] or [None])[0]; WK = 'webkit' in sys.argv
LANG = re.compile(r'^/($|creator$|singer$|model-2027$|alchemist-kurz$)')
# wie gleich.py, dazu: Was dem Unterbau gehört (data-hs-fest: Ansage, Mess-Anzeige), zählt nicht zur Seite
MESS = """(function(){var out=[];function ohne(e){return e.classList&&e.classList.contains('seite')}
function pfad(e){var p=[];while(e&&e!==document.documentElement){if(!ohne(e)){p.unshift(e.tagName.toLowerCase()+(e.classList&&e.classList[0]?'.'+e.classList[0]:''))}e=e.parentElement}return p.join('>')}
[].forEach.call(document.querySelectorAll('html *'),function(e){if(/^(SCRIPT|STYLE|LINK|META|TITLE|HEAD|CANVAS)$/.test(e.tagName)||ohne(e)||e.closest('[data-hs-fest]'))return;var r=e.getBoundingClientRect();if(!r.width&&!r.height)return;out.push([pfad(e),Math.round(r.left*2)/2,Math.round((r.top+scrollY)*2)/2,Math.round(r.width*2)/2,Math.round(r.height*2)/2])});
var gross=[].map.call(document.querySelectorAll('canvas'),function(c){return c.width*c.height}).reduce(function(a,b){return Math.max(a,b)},0);
return {n:out.length,h:document.documentElement.scrollHeight,k:out,titel:document.title,ns:document.documentElement.getAttribute('data-hs')||'',flaeche:gross}})()"""
def name(p): return (p.strip('/') or 'start').replace('/', '__')
async def main():
    seiten = NUR or stand.SEITEN
    if BILDER: os.makedirs(BILDER, exist_ok=True)
    async with async_playwright() as p:
        b = await stand.browser(p, WK); sem = asyncio.Semaphore(3); erg = {}
        async def messen(pg):
            r = await pg.evaluate(MESS); r['fehler'] = pg.fehler[:]
            r['bild'] = Image.open(io.BytesIO(await pg.screenshot())).convert('RGB'); return r
        async def paar(pf):
            async with sem:
                ruhe = 9000 if LANG.search(pf) else 4500
                try:
                    ctx = await stand.kontext(b, G, echt=A != 'lokal', webkit=WK)
                    pg = await stand.seite_auf(ctx, pf, stand.STAGING, ruhe); a = await messen(pg); await ctx.close()
                    ctx = await stand.kontext(b, G, echt=A != 'lokal', webkit=WK)
                    von = '/alchemist' if pf == VON else VON
                    pg = await stand.seite_auf(ctx, von, stand.STAGING, 5000); del pg.fehler[:]   # (die Seite /404 meldet ihren eigenen 404 in der Konsole)
                    await pg.evaluate("hs.geh(%r, { art: 'fade' })" % pf)
                    await pg.wait_for_timeout(ruhe + 2500); c = await messen(pg)
                    c['pfad'] = await pg.evaluate('location.pathname'); await ctx.close()
                except Exception as e: erg[pf] = 'FEHLER ' + str(e)[:120]; return
                ka = {}; kb = {}
                for k in a['k']: ka.setdefault(k[0], []).append(k[1:])
                for k in c['k']: kb.setdefault(k[0], []).append(k[1:])
                ab = [k for k in set(ka) | set(kb) if ka.get(k) != kb.get(k)]
                d = sum(ImageStat.Stat(ImageChops.difference(a['bild'], c['bild'])).mean) / 3
                if BILDER:
                    w, h = a['bild'].size; s = Image.new('RGB', (w * 2 + 8, h), (255, 0, 255)); s.paste(a['bild'], (0, 0)); s.paste(c['bild'], (w + 8, 0))
                    s.resize(((w * 2 + 8) // 2, h // 2)).save('%s/ankunft-%s-%s.jpg' % (BILDER, name(pf), G), quality=80)
                erg[pf] = dict(n=(a['n'], c['n']), h=(a['h'], c['h']), ab=len(ab), bsp=[(k[-50:], (ka.get(k) or ['-'])[0], (kb.get(k) or ['-'])[0]) for k in sorted(ab)[:2]], bild=d,
                               fb=c['fehler'][:2], titel=a['titel'] == c['titel'], da=c['pfad'].rstrip('/') == pf.rstrip('/'), fl=(a['flaeche'], c['flaeche']))
        await asyncio.gather(*[paar(s) for s in seiten]); await b.close()
    gut = 0
    for s in seiten:
        e = erg[s]
        if isinstance(e, str): print('%-42s %s' % (s, e)); continue
        ok = e['ab'] == 0 and e['h'][0] == e['h'][1] and e['bild'] <= 2 and not e['fb'] and e['titel'] and e['da']; gut += ok
        print('%-42s %s Elemente %4d/%4d Höhe %6d/%6d abweichend %3d Bild %5.2f grösste Zeichenfläche %.1f/%.1f MP %s%s%s' % (s, 'OK ' if ok else '?? ', e['n'][0], e['n'][1], e['h'][0], e['h'][1], e['ab'], e['bild'],
              e['fl'][0] / 1e6, e['fl'][1] / 1e6, '' if e['da'] else 'NICHT ANGEKOMMEN ', ('FEHLER:%s ' % e['fb']) if e['fb'] else '', str(e['bsp']) if e['bsp'] else ''))
    print('%d von %d Seiten nach der Ankunft über den Unterbau wie frisch geladen (%s, %s, %s)' % (gut, len(seiten), A, G, 'WebKit' if WK else 'Chrome'))
asyncio.run(main())

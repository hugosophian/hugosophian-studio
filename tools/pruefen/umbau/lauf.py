# ABLAUF im Prüfstand: führt Schritte der Reihe nach aus und zeigt nach jedem den Stand (Adresse, Namespace, Zähler, Fehler).
# Aufruf: lauf.py <handy|pc> [webkit] [echt=live|staging] [reduziert] [speicher] <Schritt> <Schritt> …
#   speicher = der Test-Chrome darf Seiten beim Zurück aus seinem Speicher holen (bfcache), wie ein echter Browser (siehe stand.py)
#   auf:/pfad            Seite frisch laden            klick:<css>         Klick auf das erste sichtbare Element
#   tipp:<css>           Fingertipp (Handy)            js:<Ausdruck>       in der Seite ausführen, Ergebnis zeigen
#   warte:<ms>           warten                        zurueck / vor       Verlauf
#   bild:<name>          Bildschirmfoto nach /home/claude/bau/bilder/<name>.jpg
#   taste:<Taste>        Tastendruck (z. B. Escape, Tab)
#   knopfzurueck / knopfvor   Zurück/Vor über den KNOPF des Browsers (nicht history.back()). Nur so greift die Regel von WebKit (Safari, Chrome am
#                        iPhone), die beim Zurück Einträge überspringt, die ohne Tipp in den Verlauf kamen. Im Test-WebKit fahren (Aufruf mit webkit).
import asyncio, io, os, sys, json
from playwright.async_api import async_playwright
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import stand
G = sys.argv[1]; arg = sys.argv[2:]; WK = 'webkit' in arg; RED = 'reduziert' in arg
ECHT = ([a[5:] for a in arg if a.startswith('echt=')] or [None])[0]
schritte = [a for a in arg if ':' in a and not a.startswith('echt=') or a in ('zurueck', 'vor', 'knopfzurueck', 'knopfvor')]
BASIS = stand.LIVE if ECHT == 'live' else stand.STAGING
async def main():
    os.makedirs('/home/claude/bau/bilder', exist_ok=True)
    async with async_playwright() as p:
        b = await stand.browser(p, WK, speicher='speicher' in arg); ctx = await stand.kontext(b, G, echt=bool(ECHT), reduziert=RED, webkit=WK); pg = None
        for s in schritte:
            k, _, v = s.partition(':'); aus = ''
            try:
                if k == 'auf': 
                    if pg: await pg.close()
                    pg = await stand.seite_auf(ctx, v, BASIS)
                elif k == 'klick': await pg.locator(v).first.click(timeout=8000)
                elif k == 'tipp': await pg.locator(v).first.tap(timeout=8000)
                elif k == 'js': aus = json.dumps(await pg.evaluate(v), ensure_ascii=False)[:600]
                elif k == 'warte': await pg.wait_for_timeout(int(v))
                elif k == 'zurueck': await pg.evaluate('history.back()'); await pg.wait_for_timeout(60)      # über den Verlauf der Seite: geht auch, wenn die Seite aus dem Speicher kommt
                elif k == 'vor': await pg.evaluate('history.forward()'); await pg.wait_for_timeout(60)
                elif k == 'taste': await pg.keyboard.press(v)
                elif k in ('knopfzurueck', 'knopfvor'):
                    try: await asyncio.wait_for(pg.go_back(wait_until='commit') if k == 'knopfzurueck' else pg.go_forward(wait_until='commit'), 4)
                    except asyncio.TimeoutError: aus = '(Knopf: keine Rückmeldung vom Browser, weiter)'
                elif k == 'bild':
                    im = Image.open(io.BytesIO(await pg.screenshot())).convert('RGB'); im.resize((im.width // 2, im.height // 2)).save('/home/claude/bau/bilder/%s.jpg' % v, quality=70); aus = 'gespeichert'
            except Exception as e: aus = 'FEHLER ' + str(e).split('\n')[0][:160]
            z = {}
            try: z = await pg.evaluate(stand.ZAHL)
            except Exception as e: z = {'pfad': '?', 'fehler': str(e)[:80]}
            f = pg.fehler[:]; del pg.fehler[:]
            print('%-34s → %s [%s] E%s Z%s B%s O%s F%s | html+%s body+%s stile %s knoten %s flächen %s%s%s%s' % (s[:34], z.get('pfad'), z.get('ns'), z.get('e'), z.get('z'), z.get('b'), z.get('o'), z.get('f'), z.get('html'), z.get('body'), z.get('stile'), z.get('knoten'), z.get('flaechen'),
                  (' HG=' + z['hintergrund']) if z.get('hintergrund') else '', (' :: ' + aus) if aus else '', (' !! ' + ' | '.join(f[:3])) if f else ''))
        await b.close()
asyncio.run(main())

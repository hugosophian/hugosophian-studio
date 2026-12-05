# WÄCHTER FÜR DIE KLEINEN FOTO-VERSIONEN (5.12.2026, Hugo: «Na bitte»).
# Die Seite lädt von jedem CMS-Foto kleinere Versionen (…-p-500.webp bis …-p-3200.webp). Die macht Webflow nur für Fotos im Assets-Panel;
# der Website-Head rechnet die Asset-Adresse aus dem Dateinamen im CMS (Block «KLEINERE FOTOS»). Wird ein Asset gelöscht, lädt an der
# Stelle das Original (nichts geht kaputt, aber die Seite wird schwer und langsam). Dieses Skript merkt das.
# Es liest die Live-Seiten (Startseite, drei Galerien, alle dort verlinkten Projektseiten), sammelt jedes CMS-Foto und fragt die
# Versionen 500, 800, 1080, 1600 an. Vergleich mit dem gemerkten Stand (stand.json):
#   FEHLT  = war beim letzten Stand da und antwortet jetzt nicht mehr mit 200  → Alarm
#   NEU    = Foto oder Version, die der Stand noch nicht kennt (kein Alarm)
# Aufruf: fotos.py            prüfen und berichten (Ende mit Code 1, wenn etwas fehlt)
#         fotos.py merken     den heutigen Stand als stand.json schreiben
#         fotos.py schutz     dazu: Steht jedes Titelbild der Galerien auch als Asset auf seiner Projektseite (Schutz vor «Clean up»)?
import re, sys, json, os, subprocess
from concurrent.futures import ThreadPoolExecutor
BASIS = 'https://hugosophian.studio'; START = ['/', '/creator', '/singer', '/model-2027']
HIER = os.path.dirname(os.path.abspath(__file__)); STAND = os.path.join(HIER, 'stand.json')
STUFEN = [500, 800, 1080, 1600]
CMS = re.compile(r'https://cdn\.prod\.website-files\.com/6a8405b1b45c89314355eedd/(?:[0-9a-f]{24}_)*([0-9a-f]{24}_[^"\s)\'<>]+?)\.(webp|jpe?g|png)(?=["\s)\'<>&]|$)', re.I)
LINK = re.compile(r'(?:href|data-[a-z-]+)="(?:https://hugosophian\.studio)?(/[a-z0-9-]+/[a-z0-9-]+)"')   # Projektseiten: /bereich/projekt, als href oder in einem data-Feld, mit oder ohne Domain
def hol(u):
    return subprocess.run(['curl', '-s', '-L', '-m', '40', u], capture_output=True).stdout.decode('utf-8', 'replace')
def status(u):
    for _ in range(2):
        r = subprocess.run(['curl', '-s', '-m', '30', '-o', '/dev/null', '-w', '%{http_code}', '-r', '0-0', u], capture_output=True).stdout.decode().strip()
        if r in ('200', '206'): return 200
        if r in ('403', '404'): return int(r)
    return int(r or 0)
def asset(m, n): return 'https://cdn.prod.website-files.com/6992403e102cfd81a327e8b1/' + re.sub(r'%(?:25)+', '%', m.group(1)) + '-p-%d.' % n + m.group(2)
def main():
    seiten = {}; fotos = {}
    for p in START: seiten[p] = hol(BASIS + p)
    links = sorted(set(l for t in seiten.values() for l in LINK.findall(t)))
    with ThreadPoolExecutor(6) as ex:
        for p, t in zip(links, ex.map(lambda l: hol(BASIS + l), links)): seiten[p] = t
    for p, t in seiten.items():
        for m in CMS.finditer(t):
            fotos.setdefault(m.group(0), {'m': m, 'seiten': set()})['seiten'].add(p)
    auftraege = [(u, n, asset(f['m'], n)) for u, f in sorted(fotos.items()) for n in STUFEN]
    with ThreadPoolExecutor(12) as ex: antw = list(ex.map(lambda a: status(a[2]), auftraege))
    jetzt = {}
    for (u, n, a), s in zip(auftraege, antw): jetzt.setdefault(u, {})[str(n)] = s
    unklar = [(u, n) for u, d in jetzt.items() for n, s in d.items() if s not in (200, 403, 404)]
    print('Seiten gelesen: %d (davon Projektseiten: %d) · CMS-Fotos: %d · Anfragen: %d' % (len(seiten), len(links), len(fotos), len(auftraege)))
    print('Versionen da: ' + ' · '.join('%d: %d von %d' % (n, sum(1 for d in jetzt.values() if d[str(n)] == 200), len(jetzt)) for n in STUFEN))
    if unklar: print('Ohne klare Antwort (Netz?): %d – Lauf wiederholen, bevor du etwas daraus schliesst' % len(unklar))
    if 'merken' in sys.argv:
        json.dump({u: sorted(int(n) for n, s in d.items() if s == 200) for u, d in sorted(jetzt.items())}, open(STAND, 'w'), indent=0, ensure_ascii=False)
        print('Stand gemerkt:', STAND); return 0
    alt = json.load(open(STAND)) if os.path.exists(STAND) else {}
    fehlt = [(u, n) for u, ns in alt.items() for n in ns if u in jetzt and jetzt[u][str(n)] in (403, 404)]
    weg = [u for u in alt if u not in jetzt]
    neu = [u for u in jetzt if u not in alt]
    ohne = [u for u, d in jetzt.items() if d['500'] != 200]
    print('FEHLT (war da, ist weg): %d · Fotos, die nicht mehr auf der Seite sind: %d · NEU: %d · Fotos ganz ohne kleine Version: %d' % (len(fehlt), len(weg), len(neu), len(ohne)))
    for u, n in fehlt[:40]: print('  FEHLT %d: %s  (Seiten: %s)' % (n, u.split('/')[-1][-60:], ', '.join(sorted(fotos[u]['seiten']))[:80]))
    for u in ohne[:40]: print('  ohne kleine Version: %s  (Seiten: %s)' % (u.split('/')[-1][-60:], ', '.join(sorted(fotos[u]['seiten']))[:80]))
    if 'schutz' in sys.argv:
        # Geschützt ist ein Foto, wenn irgendeine gelesene Seite es auch als Asset zeigt (Adresse mit der Site-Nummer, z. B. die
        # versteckten Bild-Elemente «project image» auf den Projektseiten): Dann gilt das Asset als benutzt, und «Clean up» lässt es stehen.
        alles = '\n'.join(seiten.values()); offen = []
        for u, f in sorted(fotos.items()):
            name = re.sub(r'%(?:25)+', '%', f['m'].group(1))
            if jetzt[u]['500'] == 200 and ('6992403e102cfd81a327e8b1/' + name) not in alles: offen.append((u, f))
        gal = [o for o in offen if o[1]['seiten'] & set(START[1:])]
        print('Schutz: %d von %d Fotos mit kleinen Versionen stehen auf keiner gelesenen Seite als Asset · davon Titelbilder der Galerien: %d' % (len(offen), sum(1 for d in jetzt.values() if d['500'] == 200), len(gal)))
        for u, f in offen[:60]: print('   %s  (Seiten: %s)' % (u.split('/')[-1][-50:], ', '.join(sorted(f['seiten']))[:90]))
    return 1 if fehlt else 0
sys.exit(main())

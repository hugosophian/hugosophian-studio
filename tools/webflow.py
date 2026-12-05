#!/usr/bin/env python3
"""Webflow-Code aus dem Repo (seit dem Umbau auf Barba.js, 5.12.2026).

Die Quelle für allen Code, der in Webflow selbst liegt, ist der Ordner webflow/:
    website-head.html, website-footer.html            Site settings → Custom code
    seite-head-<namespace>.html                       Seite → Custom code → Head (nur Stile); Footer der Seiten ist leer
Im Website-Head stehen Platzhalter für die Commit-Nummer (@@V@@) und die Prüfsummen (@@kern@@, @@home@@ …).

    python3 tools/webflow.py <Commit-Nummer>     schreibt .build/webflow/… mit eingesetzten Werten (Prüfsummen aus .build/sri.txt, vorher: sh tools/build.sh)

Für die Prüfwerkzeuge: fertig(V) liefert alle Blöcke, umbauen(html, name) macht aus einer veröffentlichten Seite die Seite mit dem Code aus dem Repo.
"""
import io, os, re, sys, json, hashlib, base64
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ALT = os.path.join(ROOT, 'archiv', 'umbau-2026-12-05', 'webflow-vorher')
DATEI = {'kern': 'kern', 'home': 'home', 'galerie': 'galerie', 'projekt': 'projekt', 'alchemist': 'alchemist', 'alchemist-kurz': 'alchemist-kurz', 'werkstatt': 'werkstatt', 'wechsel-messen': 'wechsel-messen'}
NS = {'start': 'start', 'creator': 'galerie', 'singer': 'galerie', 'model-2027': 'galerie', 'alchemist': 'alchemist', 'alchemist-kurz': 'alchemist-kurz', 'mechanic': 'werkstatt'}
def lies(*p): return io.open(os.path.join(*p), encoding='utf-8').read()
def sri(datei):
    with open(os.path.join(ROOT, datei), 'rb') as f: return 'sha384-' + base64.b64encode(hashlib.sha384(f.read()).digest()).decode()
def fertig(V):
    kopf = lies(ROOT, 'webflow', 'website-head.html').replace('@@V@@', V)
    for k, d in DATEI.items():
        p = d + '.min.js'
        kopf = kopf.replace('@@%s@@' % k, sri(p) if os.path.exists(os.path.join(ROOT, p)) else 'sha384-FEHLT')
    assert '@@' not in kopf
    out = {'website-head': kopf, 'website-footer': lies(ROOT, 'webflow', 'website-footer.html')}
    for ns in set(NS.values()): out['seite-head-' + ns] = lies(ROOT, 'webflow', 'seite-head-%s.html' % ns)
    return out
_alt = None
def umbauen(html, name, V='LOKAL'):
    """html: veröffentlichte Seite mit dem Code VOR dem Umbau (Website-Skripte, alter Head und Footer). name: start, creator, model__2026 …"""
    global _alt
    if _alt is None: _alt = (lies(ALT, 'website-head.html'), lies(ALT, 'website-footer.html'), json.load(io.open(os.path.join(ALT, 'seiten.json'), encoding='utf-8')))
    ah, af, seiten = _alt; neu = fertig(V); e = seiten[name]
    assert html.count(ah) == 1 and html.count(af) == 1, name + ': alter Website-Code nicht gefunden'
    sh = lies(ALT, e['head']) if 'head' in e else ''; sf = lies(ALT, e['footer']) if 'footer' in e else ''
    nh = neu.get('seite-head-' + NS[name], sh) if name in NS else sh   # Projektseiten: Head bleibt (canonical), Footer wird leer
    assert html.count(ah + sh) == 1 and html.count(af + sf) == 1, name + ': alter Seiten-Code nicht gefunden'
    html = html.replace(ah + sh, neu['website-head'] + nh).replace(af + sf, neu['website-footer'])
    html, n = re.subn(r'<script src="https://cdn\.prod\.website-files\.com/6992403e102cfd81a327e8b1%2F[^"]+"[^>]*></script>', '', html)
    assert n in (14, 15), name + ': %d Website-Skripte' % n
    return html
if __name__ == '__main__':
    V = sys.argv[1]; z = os.path.join(ROOT, '.build', 'webflow'); os.makedirs(z, exist_ok=True)
    for k, t in fertig(V).items(): io.open(os.path.join(z, k + '.html'), 'w', encoding='utf-8').write(t); print('%-32s %6d Zeichen' % (k, len(t)))

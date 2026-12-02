#!/usr/bin/env python3
"""Setzt die gemeinsame Fassung des TV-Aus (src/crt-aus.js) in die drei Dateien ein, die sie brauchen, und prüft, ob alle gleich sind.

    python3 tools/crt-einsetzen.py           einsetzen (zwischen // <crt-aus> und // </crt-aus>)
    python3 tools/crt-einsetzen.py --check   nur prüfen (Rückgabewert 1, wenn eine Kopie abweicht)

Die drei Dateien werden einzeln ausgeliefert (Startseite, Galerie, alle anderen Seiten); darum steht derselbe Code dreimal da.
Geändert wird nur src/crt-aus.js."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ['src/home/10-zur-galerie.js', 'galerie.js', 'galerie-menue.js']
A, B = '// <crt-aus>', '// </crt-aus>'
src = open(os.path.join(ROOT, 'src/crt-aus.js'), encoding='utf-8').read().rstrip('\n').split('\n')
assert src[0].strip() == A and src[-1].strip() == B
bad = 0
for f in FILES:
    p = os.path.join(ROOT, f); s = open(p, encoding='utf-8').read()
    m = re.search(r'^([ \t]*)' + re.escape(A) + r'\n.*?^[ \t]*' + re.escape(B) + r'\n', s, re.S | re.M)
    if not m: print('FEHLT   ', f, '(Marken // <crt-aus> … // </crt-aus> nicht gefunden)'); bad += 1; continue
    ind = m.group(1)
    new = ''.join((ind + l if l else '') + '\n' for l in src)
    if m.group(0) == new: print('gleich  ', f); continue
    if '--check' in sys.argv: print('WEICHT AB', f); bad += 1; continue
    open(p, 'w', encoding='utf-8').write(s[:m.start()] + new + s[m.end():]); print('gesetzt ', f)
sys.exit(1 if bad else 0)

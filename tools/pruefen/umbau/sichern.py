# SICHERN (Umbau auf Barba, 5.12.2026): schneidet aus dem veröffentlichten HTML jeder Seite den Website-Head, den Website-Footer und den
# Seiten-Code (Head und Footer) heraus, wortgleich, und legt sie als Dateien ab. So lässt sich jeder Block zurückschreiben.
# Aufruf: sichern.py <Ordner mit HTML> <Zielordner> <Repo>
import sys, os, re, json, hashlib
D, Z, R = sys.argv[1], sys.argv[2], sys.argv[3]
REG = '<script src="https://cdn.prod.website-files.com/6992403e102cfd81a327e8b1%2F'   # so beginnen die registrierten Website-Skripte
def teile(h):
    kopf = h[h.index('<head>'):h.index('</head>')]; rumpf = h[h.index('<body'):h.rindex('</body>')]
    # Head: Webflows eigener Teil endet mit dem w-mod-Skript (und JSON-LD der Seite); danach Website-Head, Seiten-Head, registrierte Skripte
    a = kopf.index('rel="apple-touch-icon"/>') + len('rel="apple-touch-icon"/>')
    m = re.match(r'\s*<script type="application/ld\+json">.*?</script>', kopf[a:], re.S)
    if m: a += m.end()
    e = kopf.find(REG, a); e = len(kopf) if e < 0 else e
    eigen_kopf = kopf[a:e]
    # Body: nach webflow.js kommt Website-Footer, Seiten-Footer, registrierte Skripte
    w = rumpf.index('</script>', rumpf.index('/js/webflow.')) + 9
    e2 = rumpf.find(REG, w); e2 = len(rumpf) if e2 < 0 else e2
    return eigen_kopf, rumpf[w:e2], re.findall(r'%2F([a-z]+-[0-9.]+)\.js"', kopf[e:] + rumpf[e2:])
alle = {}
for f in sorted(os.listdir(D)): alle[f[:-5]] = teile(open(os.path.join(D, f), encoding='utf-8').read())
# gemeinsamer Anfang = Website-Code (längster gemeinsamer Anfang über alle Seiten)
def gemeinsam(texte):
    p = os.path.commonprefix(texte); return p
kopf_site = gemeinsam([v[0] for v in alle.values()]); fuss_site = gemeinsam([v[1] for v in alle.values()])
# an einer Tag-Grenze enden
def stutz(p):
    i = max(p.rfind('</script>') + 9, p.rfind('</style>') + 8, p.rfind('-->') + 3, p.rfind('/>') + 2, p.rfind('">') + 2 if p.rstrip().endswith('>') else 0)
    return p[:i] if i > 9 else p
kopf_site = stutz(kopf_site); fuss_site = stutz(fuss_site)
open(os.path.join(Z, 'website-head.html'), 'w', encoding='utf-8').write(kopf_site); open(os.path.join(Z, 'website-footer.html'), 'w', encoding='utf-8').write(fuss_site)
liste = {}
for n, (k, f, skripte) in alle.items():
    sk, sf = k[len(kopf_site):], f[len(fuss_site):]
    e = {'skripte': skripte}
    for art, t in (('head', sk), ('footer', sf)):
        if t.strip():
            fp = hashlib.sha1(t.encode()).hexdigest()[:8]; dn = 'seite-%s-%s.html' % (art, fp)
            open(os.path.join(Z, dn), 'w', encoding='utf-8').write(t); e[art] = dn
    liste[n] = e
json.dump(liste, open(os.path.join(Z, 'seiten.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('Website-Head %d Zeichen, Website-Footer %d Zeichen' % (len(kopf_site), len(fuss_site)))
for alt in ('archiv/website-head-2026-12-05-uebergang.html', 'archiv/website-footer-2026-12-04-menue-ohne-zoom-nachher.html'):
    a = open(os.path.join(R, alt), encoding='utf-8').read(); neu = kopf_site if 'head' in alt else fuss_site
    print('  gleich wie %s: %s (Archiv %d Zeichen; ohne Leerraum gleich: %s)' % (alt, a == neu, len(a), a.strip() == neu.strip()))
dateien = {}
for n, e in liste.items():
    for art in ('head', 'footer'):
        if art in e: dateien.setdefault(e[art], []).append(n)
for d, ns in sorted(dateien.items()): print('  %-28s %6d Zeichen  %s' % (d, os.path.getsize(os.path.join(Z, d)), ', '.join(ns) if len(ns) < 4 else '%d Seiten' % len(ns)))
print('  registrierte Skripte je Seite:', sorted(set(tuple(e['skripte']) for e in liste.values()), key=len)[0][:3], '… Anzahl:', sorted(set(len(e['skripte']) for e in liste.values())))

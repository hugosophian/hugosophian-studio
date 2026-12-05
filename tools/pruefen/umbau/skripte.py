# SKRIPT-LISTE für den Umbau auf Barba (Hugo 5.12.2026): Woran hängt jedes Skript, was müsste es beim Verlassen einer Seite stoppen?
# Liest die Quellen im Repo (nicht die verkleinerten Dateien) und zählt: Ereignisse an Fenster und Dokument, Bild-Schleifen, Zeitgeber,
# Zeichenflächen, Beobachter, eigene Stile, Klassen am <html>, Merker im Speicher des Browsers, Namen am Fenster.
# Aufruf: skripte.py [md]   (md = Tabelle in Markdown)
import io, re, sys, os
R = '/home/claude/hugosophian-studio/'
D = [('home.js', 'Startseite'), ('galerie.js', 'Galerien'), ('projekt.js', 'Projektseiten'), ('alchemist-kurz.js', 'Alchemist kurz'),
     ('archiv/website-head-2026-12-05-uebergang.html', 'Website-Head (Staging)'), ('archiv/website-footer-2026-12-04-menue-ohne-zoom-nachher.html', 'Website-Footer'),
     ('menue-weich.js', 'alle Seiten'), ('galerie-menue.js', 'Galerien, Projektseiten'), ('audit-fixes.js', 'alle Seiten'), ('hochformat.js', 'alle Seiten'), ('hochformat-stil.js', 'alle Seiten'),
     ('magnet-knopf.js', 'alle Seiten'), ('vt-head.js', 'alle Seiten'), ('vt-style.js', 'alle Seiten'), ('vt-zurueck.js', 'alle Seiten'),
     ('archiv/webflow-skripte/zurueckposition-1.0.0.js', 'alle Seiten'), ('archiv/webflow-skripte/werkstattmenue-1.0.0.js', 'alle Seiten'),
     ('archiv/webflow-skripte/leuchtring-1.1.0.js', 'alle Seiten'), ('archiv/webflow-skripte/menuetipp-1.1.0.js', 'alle Seiten'), ('archiv/mechanic-head-2026-12-02-nachher.html', '/mechanic (Seiten-Head)')]
def u(xs): return sorted(set(xs))
rows = []
for f, wo in D:
    if not os.path.exists(R + f): rows.append((f, wo, 'FEHLT im Repo')); continue
    s = io.open(R + f, encoding='utf-8').read(); s2 = re.sub(r'/\*.*?\*/', '', s, flags=re.S); s2 = re.sub(r'(^|[^:])//[^\n]*', r'\1', s2)
    fen = u(re.findall(r"(?:window|self)\.addEventListener\(\s*['\"](\w+)", s2) + re.findall(r"(?:^|[;{}(,\s])addEventListener\(\s*['\"](\w+)", s2))
    dok = u(re.findall(r"(?:document|\bd|\bdoc)\.addEventListener\(\s*['\"](\w+)", s2))
    alle = len(re.findall(r"addEventListener\(", s2))
    st = u(re.findall(r"(?:sessionStorage|localStorage|\bS)\.(?:get|set|remove)Item\(\s*['\"]([\w-]+)", s2))
    glob = u(re.findall(r"window\.(\w+)\s*=[^=]", s2))
    kl = u(re.findall(r"(?:documentElement|\bR|\broot|\bhtml)\.classList\.(?:add|toggle|remove)\(\s*['\"]([\w-]+)", s2))
    rows.append((os.path.basename(f), wo, len(s), alle, fen, dok, len(re.findall(r'requestAnimationFrame\(', s2)), len(re.findall(r'set(?:Timeout|Interval)\(', s2)),
                 len(re.findall(r"getContext\(\s*['\"](?:webgl2?|experimental-webgl)", s2)), len(re.findall(r"getContext\(\s*['\"]2d", s2)), len(re.findall(r'new (?:Mutation|Resize|Intersection|Performance)Observer', s2)),
                 len(re.findall(r"createElement\(\s*['\"]style", s2)) + len(re.findall(r'<style', s)), st, glob, kl))
tot = [0] * 6
for r in rows:
    if len(r) == 3: print('| %s | %s | %s |' % r); continue
    n, wo, gr, alle, fen, dok, raf, zt, gl, c2, ob, stil, st, glob, kl = r
    for i, v in enumerate((gr, alle, raf, zt, gl + c2, ob)): tot[i] += v
    print('### %s — %s (%d kB)' % (n, wo, round(gr / 1000)))
    print('- Ereignisse: %d Stellen · am Fenster: %s · am Dokument: %s' % (alle, ', '.join(fen) or '–', ', '.join(dok) or '–'))
    print('- Bild-Schleifen %d · Zeitgeber %d · Zeichenflächen 3D %d, 2D %d · Beobachter %d · eigene Stile %d' % (raf, zt, gl, c2, ob, stil))
    if st: print('- Merker im Speicher: ' + ', '.join(st))
    if glob: print('- Namen am Fenster: ' + ', '.join(glob))
    if kl: print('- Klassen an <html>/Wurzel: ' + ', '.join(kl[:24]) + (' …' if len(kl) > 24 else ''))
print('\nSumme: %d kB Quelltext, %d Stellen mit Ereignissen, %d Bild-Schleifen, %d Zeitgeber, %d Zeichenflächen, %d Beobachter' % (round(tot[0] / 1000), tot[1], tot[2], tot[3], tot[4], tot[5]))

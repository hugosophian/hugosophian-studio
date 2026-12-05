# EINMALIG, Teil 2: neuer Seiten-Code (nur noch Stile, auf die Seite begrenzt mit html[data-hs="…"]; alle Skripte liegen im Repo).
import io, re
R = '/home/claude/hugosophian-studio/'; A = R + 'archiv/umbau-2026-12-05/webflow-vorher/'; Z = R + 'webflow/'
def lies(f): return io.open(A + f, encoding='utf-8').read()
def schreib(f, s): assert '<script' not in s, f; io.open(Z + f, 'w', encoding='utf-8').write(s); print('%-34s %6d Zeichen' % (f, len(s)))
def ers(s, alt, neu, n=1):
    assert s.count(alt) == n, ('nicht genau %d-mal: ' % n) + alt[:90] + ' (%d)' % s.count(alt)
    return s.replace(alt, neu)
def ohne_skripte(s): return re.sub(r'<script\b.*?</script>\s*', '', s, flags=re.S)
HIN = "\n<!-- Seit dem Umbau auf Barba.js (5.12.2026) steht hier nur noch Stil, begrenzt auf diese Seite (html[data-hs=\"%s\"]): Der Unterbau zieht ihn\n     beim Wechsel ohne Neuladen nach, und er darf andere Seiten nicht treffen. Alle Skripte dieser Seite liegen im Repo (%s) und laden über\n     den Website-Head, Block «UNTERBAU LADEN». Stand davor: Repo archiv/umbau-2026-12-05/webflow-vorher/. -->\n"

# ---------- Startseite ----------
s = lies('seite-head-8706e1bd.html'); s = s[:s.index('</style>') + 8]
s = ers(s, '<style>html,body{background:#000}', '<style>html[data-hs="start"],html[data-hs="start"] body{background:#000}')
s = ers(s, "html:not(.hp-on):not(.hp-fail) .menu-toggle-wrap{", 'html[data-hs="start"]:not(.hp-on):not(.hp-fail) .menu-toggle-wrap{')
s = ers(s, ".hs-vt-crt::view-transition-old(root){animation:none;opacity:0}.hs-vt-crt::view-transition-new(root){animation:none}\n", "")
s = ers(s, "Hier bleibt alles schwarz (hp-backin), bis home.js die Bilder einblendet", "Hier bleibt alles schwarz (hp-backin, setzt home.js beim Start), bis home.js die Bilder einblendet")
schreib('seite-head-start.html', s + HIN % ('start', 'home.js') )

# ---------- Galerien ----------
s = ohne_skripte(lies('seite-head-ec687b5b.html'))
s = ers(s, '<style>html,body{background:#000}</style>', '<style>html[data-hs="galerie"],html[data-hs="galerie"] body{background:#000}</style>')
s = ers(s, '<style>html:not(.gx-ready)::after{', '<style>html[data-hs="galerie"]:not(.gx-ready)::after{')
s = ers(s, '@media (prefers-reduced-motion:reduce){html::after{display:none}}', '@media (prefers-reduced-motion:reduce){html[data-hs="galerie"]::after{display:none}}')
s = re.sub(r'<!-- Galerie-Bilder nur so gross laden.*?-->\s*', '', s, count=1, flags=re.S)
s = ers(s, "<!-- Audit 25.11.: Projekte anderer Bereiche (die Liste enthält alle) gar nicht erst laden -->", "<!-- Audit 25.11.: Projekte anderer Bereiche (die Liste enthält alle) laden gar nicht erst und bleiben unsichtbar. Welche das sind, markiert der Website-Head (Block «GALERIE: NUR DIE KARTEN DIESES BEREICHS», gx-other). -->")
schreib('seite-head-galerie.html', s.rstrip() + '\n' + HIN % ('galerie', 'galerie.js'))

# ---------- Auswahl /alchemist ----------
s = ohne_skripte(lies('seite-head-1267bb3f.html')); s = s[:s.index('</style>') + 8]
s = ers(s, "\nhtml,body{background:#fff}\n", '\nhtml[data-hs="alchemist"],html[data-hs="alchemist"] body{background:#fff}\n')
s = ers(s, "html:root .menu-toggle-wrap.menu-toggle-wrap.menu-toggle-wrap.menu-toggle-wrap{visibility:visible!important", 'html[data-hs="alchemist"]:root .menu-toggle-wrap.menu-toggle-wrap.menu-toggle-wrap.menu-toggle-wrap{visibility:visible!important')
s = ers(s, "html:root.al-on:not(.menu-open):not(.al-go):not(.al-vt) .menu-toggle-wrap", 'html[data-hs="alchemist"]:root.al-on:not(.menu-open):not(.al-go):not(.al-vt) .menu-toggle-wrap')
s = ers(s, "@keyframes alCrtIn{from{opacity:0}}\n.hs-vt-crt::view-transition-old(root){animation:none}\n.hs-vt-crt::view-transition-new(root){animation:alCrtIn .7s cubic-bezier(.37,0,.63,1) both}\n", "/* (das Einblenden selbst steht seit 5.12.2026 im Website-Footer, Block «SEITENWECHSEL», Art crt) */\n")
schreib('seite-head-alchemist.html', s + HIN % ('alchemist', 'alchemist.js'))

# ---------- kurze Alchemist-Seite ----------
s = ohne_skripte(lies('seite-head-266c37f9.html')); s = s[:s.index('</style>') + 8]
s = ers(s, '<style>html,body{background:#000}', '<style>html[data-hs="alchemist-kurz"],html[data-hs="alchemist-kurz"] body{background:#000}')
schreib('seite-head-alchemist-kurz.html', s + HIN % ('alchemist-kurz', 'alchemist-kurz.js'))

# ---------- /mechanic ----------
s = ohne_skripte(lies('seite-head-dbcea007.html'))
s = ers(s, "@media (max-width:479px) and (min-aspect-ratio:5/8){.menu-top>.menu-slogan{display:none}}", '@media (max-width:479px) and (min-aspect-ratio:5/8){html[data-hs="werkstatt"] .menu-top>.menu-slogan{display:none}}')
s = ers(s, "<!-- Seite ist auf Deutsch (der Rest der Website ist Englisch) -->", "<!-- Seite ist auf Deutsch (der Rest der Website ist Englisch): lang=\"de\" steht seit 5.12.2026 am Element «Seite» im Designer (Custom attributes); der Unterbau setzt es ans <html>. -->")
f = lies('seite-footer-fc87bddc.html'); st = re.findall(r'<style\b.*?</style>', f, flags=re.S); assert len(st) == 2
k = re.search(r'<!-- =+\s+ACCORDION.*?-->', f, flags=re.S).group(0)
s = s.rstrip() + """

<!-- Slider (Swiper 8) und Vorher/Nachher (Flowbase Booster): Die Dateien lädt seit 5.12.2026 das Skript der Seite (Repo, werkstatt.js).
     Hier werden sie nur früh angefragt, damit sie beim Start schon da sind. -->
<link rel="preload" href="https://cdn.jsdelivr.net/npm/swiper@8/swiper-bundle.min.css" as="style">
<link rel="preload" href="https://cdn.jsdelivr.net/npm/swiper@8/swiper-bundle.min.js" as="script">

<!-- Die zwei Stil-Blöcke unten standen bis 5.12.2026 im Seiten-Footer (zusammen mit den Skripten, die jetzt im Repo liegen). -->
""" + st[0] + '\n\n' + k + '\n' + st[1] + '\n'
schreib('seite-head-werkstatt.html', s + HIN % ('werkstatt', 'werkstatt.js'))

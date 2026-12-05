# EINMALIG (Umbau auf Barba, 5.12.2026): macht aus dem gesicherten Webflow-Code (archiv/umbau-2026-12-05/webflow-vorher/) die neuen Fassungen
# unter webflow/. Jede Ersetzung prüft, dass die alte Stelle genau einmal da ist. Danach ist webflow/ die Quelle; dieses Skript bleibt als Beleg.
import io, re, sys, os
R = '/home/claude/hugosophian-studio/'; A = R + 'archiv/umbau-2026-12-05/webflow-vorher/'; Z = R + 'webflow/'
def lies(f): return io.open(A + f, encoding='utf-8').read()
def schreib(f, s): io.open(Z + f, 'w', encoding='utf-8').write(s); print('%-34s %6d Zeichen' % (f, len(s)))
def ers(s, alt, neu, n=1):
    assert s.count(alt) == n, ('nicht genau %d-mal: ' % n) + alt[:90] + ' (%d)' % s.count(alt)
    return s.replace(alt, neu)
def zwischen(s, a, b, neu, mit_b=False):
    i = s.index(a); j = s.index(b, i); assert s.count(a) == 1, a[:60]
    return s[:i] + neu + s[j + (len(b) if mit_b else 0):]

# ============ WEBSITE-HEAD ============
h = lies('website-head.html')
h = ers(h, "(Startseite, Galerien, Projektseiten, kurze Alchemist-Seite)", "(Unterbau und die Skripte der Seiten)")
LADER = io.open('/home/claude/bau/umbau/lader.html', encoding='utf-8').read()
h = ers(h, '<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>', '<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>\n' + LADER)
h = re.sub(r"<script>\s*document\.documentElement\.classList\.add\('mh-js'\);\s*</script>\s*", '', h, count=1)
h = re.sub(r"<script>\s*document\.documentElement\.classList\.add\('pg-js'\);\s*</script>\s*", '', h, count=1)
assert "classList.add('mh-js')" not in h.replace(LADER, '') and "classList.add('pg-js')" not in h.replace(LADER, '')
h = ers(h, "„MENÜ-KNOPF BEIM SCROLLEN“ im Website-Footer ihn steuert.", "„MENÜ-KNOPF BEIM SCROLLEN“ im Website-Footer ihn steuert. Die Marke mh-js setzt der Block «UNTERBAU LADEN» oben.")
# Kommentar «PROJEKTSEITEN · der frühe Teil»
h = ers(h, """     (hugosophian/hugosophian-studio, projekt.js) und lädt nur auf Seiten mit einer pg-section [data-pg]
     oder ps-section [data-ps] (Block «PROJEKTSEITE LADEN» unten). Vorher stand er hier und im Website-Footer auf jeder Seite.""",
"""     (hugosophian/hugosophian-studio, projekt.js) und lädt nur auf Projektseiten (Element «Seite» mit Namespace projekt;
     Block «UNTERBAU LADEN» oben). Seit dem Umbau auf Barba.js (5.12.2026) ruft der Unterbau diesen Teil auch für jede Seite auf,
     die er ohne Neuladen einsetzt (pgK.neu).""")
# Stil: alte Regeln des Bildflugs im Seitenübergang zwischen zwei Seiten (bis 5.12.2026) heraus; «Ankunft mit Bildflug» neu
h = zwischen(h, "/* Ankunft mit Bildflug: Das neue Titelbild wartet nicht mehr", "[data-pg] .pg-frame.is-video iframe",
"""/* Ankunft mit Bildflug aus der Galerie (Klasse pg-flug am <html>, setzt projekt.js): Das Titelbild steht sofort fertig da, kein eigenes
   Einblenden und Hochfahren. Das hereingeflogene Bild liegt schon im Kasten (Block «NIE LEER ANKOMMEN» unten). */
.pg-flug [data-pg] :is(.pg-hero, .pg-hero-img) { opacity: 1 !important; transition: none !important; }
.pg-flug [data-pg] .pg-hero { transform: none !important; }
""")
# Skript
h = re.sub(r"  var PV = '[0-9a-f]{40}', PI = 'sha384-[^']+', asked = 0;[^\n]*\n", '', h, count=1); assert 'PV' not in h.split('UNTERBAU LADEN')[-1].split('KLEINERE FOTOS')[0]
h = ers(h, "  function libCover(im) { var u = im.getAttribute('src'), s = lib(u); if (s !== u) { im.setAttribute('data-orig', u); im.setAttribute('src', s); } }",
"""  // Adresse eines Fotos. Setzt der Unterbau eine Seite ohne Neuladen ein, hält er die Adressen aller Bilder an (data-hs-src), damit keines
  // in voller Grösse losläuft, bevor dieser Code dran war. Beim frischen Laden steht die Adresse wie immer in src.
  function quelle(im) {
    var u = im.getAttribute('data-hs-src');
    if (u === null) return im.getAttribute('src');
    im.removeAttribute('data-hs-src'); return u;
  }
  function zurueck(im, u) { if (u && !im.getAttribute('src')) im.setAttribute('src', u); }   // Foto ohne kleinere Version: Adresse wieder einsetzen
  function libCover(im) { var u = quelle(im), s = lib(u); if (s !== u) { im.setAttribute('data-orig', u); im.setAttribute('src', s); } else zurueck(im, u); }
  // GALERIE: NUR DIE KARTEN DIESES BEREICHS (Audit 25.11.2026; bis 5.12.2026 im Seiten-Head der drei Galerien). Die Liste enthält die
  // Projekte aller Bereiche: Die fremden laden gar nicht erst (gx-other). Die eigenen laden nur so gross, wie sie gezeigt werden
  // (LIB_SIZES, gleicher Wert wie SIZES in galerie.js).
  var LIB_SIZES = '(max-width: 767px) 60vw, 30vw';
  function libCard(im) {
    var c = im.closest('[data-lib-folder]'), f = c && c.getAttribute('data-lib-folder'), a = im.closest('a[href]'), p = '', ss = im.getAttribute('data-hs-srcset');
    if (ss !== null) im.removeAttribute('data-hs-srcset');
    if (f && a) {
      try { p = new URL(a.getAttribute('href'), location.href).pathname; } catch (e) {}
      if (p.indexOf(f) !== 0) {
        var it = im.closest('.lib-item'); if (it) it.classList.add('gx-other');
        im.loading = 'lazy'; im.removeAttribute('srcset'); im.removeAttribute('src'); im.removeAttribute('data-hs-src'); return;
      }
    }
    if (ss !== null) { im.sizes = LIB_SIZES; im.setAttribute('srcset', ss); } else if (im.getAttribute('srcset')) im.sizes = LIB_SIZES;
    libCover(im);
  }""")
h = ers(h, "(function (q) { F.push(q); load(q.im, q.url, q.k, function () { F.splice(F.indexOf(q), 1); pump(); }); })(Q.splice(j, 1)[0]);",
           "(function (q) { F.push(q); load(q.im, q.url, q.k, function () { var i = F.indexOf(q); if (i > -1) F.splice(i, 1); pump(); }); })(Q.splice(j, 1)[0]);")
h = ers(h, "    var u = im.getAttribute('src'), s = small(u);\n    if (!u) return;", "    var u = quelle(im), s = small(u);\n    if (!u) return;")
h = ers(h, "    var u = im.getAttribute('src');\n    if (!CMS.test(u)) return;\n    im.setAttribute('data-orig', u); im.setAttribute('data-full', small(u)); im.removeAttribute('src');",
           "    var u = quelle(im);\n    if (!CMS.test(u)) { zurueck(im, u); return; }\n    im.setAttribute('data-orig', u); im.setAttribute('data-full', small(u)); im.removeAttribute('src');")
h = ers(h, "(Hugo 5.12.2026): Kommt die Seite aus der Galerie und das Bild fliegt gerade herein, meldet galerie.js dieses Bild an\n    // (sessionStorage hs-flug).",
           "(Hugo 5.12.2026): Kommt die Seite aus der Galerie und das Bild ist gerade hereingeflogen, meldet galerie.js dieses Bild an\n    // (Merker hs-flug im Unterbau, hs.merker).")
h = ers(h, "    try { fl = JSON.parse(sessionStorage.getItem('hs-flug') || 'null'); sessionStorage.removeItem('hs-flug'); } catch (e) {}",
           "    try { var mk = window.hs && window.hs.merker; if (mk) { fl = JSON.parse(mk.getItem('hs-flug') || 'null'); mk.removeItem('hs-flug'); } } catch (e) {}")
h = ers(h, "'100% auto' : 'auto 116%'; flown = 1; }", "'100% auto' : 'auto 116%'; flown = 1; window.pgK.flug = fl; }")
h = ers(h, "    var u = im.getAttribute('src'), b;\n    if (!CMS.test(u)) return;", "    var u = quelle(im), b;\n    if (!CMS.test(u)) { zurueck(im, u); return; }")
h = ers(h, "    if (s !== u) { im.setAttribute('data-orig', u); im.setAttribute('src', s); }\n  }\n  // VORLADEN AUS DER GALERIE", "    if (s !== u) { im.setAttribute('data-orig', u); im.setAttribute('src', s); } else zurueck(im, u);\n  }\n  // VORLADEN AUS DER GALERIE")
h = ers(h, "  if (PG.small && window.MutationObserver) {\n    var each =", "  var fotos = null;   // fotos(Element): die vier Schritte für alle Fotos darin (auch für Seiten, die der Unterbau einsetzt: pgK.neu)\n  if (PG.small && window.MutationObserver) {\n    var each =")
h = ers(h, "        each(n, 'img.pg-img', hold); each(n, 'img.pg-hero-img', heroFirst); each(n, 'img.ps-img', cover); each(n, 'img.lib-img', libCover); each(n, '[data-pg], [data-ps]', project);", "        fotos(n);")
h = ers(h, "    var scan = function (list) {", "    fotos = function (n) { each(n, 'img.pg-img', hold); each(n, 'img.pg-hero-img', heroFirst); each(n, 'img.ps-img', cover); each(n, 'img.lib-img', libCard); };\n    var scan = function (list) {")
h = zwischen(h, "  // PROJEKTSEITE LADEN (Aufräum-Plan Schritt 5, 3.12.2026)", "  window.pgK = {",
"""  // NOTANZEIGE: Kommt projekt.min.js von nirgends (Block «UNTERBAU LADEN»: hs.fehl), zeigt die Seite die Fotos so, wie Webflow sie liefert:
  // ohne Collage und Lightbox, aber nichts bleibt unsichtbar.
  function fehl() {
    if (document.readyState === 'loading') { document.addEventListener('DOMContentLoaded', fehl); return; }
    document.documentElement.classList.remove('pg-js');
    [].forEach.call(document.querySelectorAll('img.pg-img[data-full]'), function (im) { if (!im.getAttribute('src')) im.setAttribute('src', im.getAttribute('data-full')); });
  }
  // Seitenwechsel ohne Neuladen: Was von der alten Seite noch wartet, fällt weg (sonst lüde der Browser Fotos, die niemand mehr sieht).
  function leer() { Q.length = 0; F.length = 0; heroHold = 0; coverNeed = 0; }
""")
h = ers(h, "  window.pgK = { M: M, mark: mark, hold: hold, queue: queue, pump: pump, away: away, shape: shape };   // was projekt.js von hier braucht",
           "  window.pgK = { M: M, mark: mark, hold: hold, queue: queue, pump: pump, away: away, shape: shape, neu: fotos, leer: leer, fehl: fehl };   // was projekt.js und der Unterbau von hier brauchen")
h = ers(h, "  document.addEventListener('DOMContentLoaded', function () { if (document.querySelector('[data-pg], [data-ps]')) project(); });\n", "")
assert 'project(' not in h and 'asked' not in h and 'sessionStorage' not in h
schreib('website-head.html', h)

# ============ WEBSITE-FOOTER ============
f = lies('website-footer.html')
f = ers(f, """     Jeder Link im Menü schliesst es. Schliessen auch mit Esc
     oder Tippen neben die Knöpfe.""", """     Jeder Link im Menü schliesst es. Schliessen auch mit Esc
     oder Tippen neben die Knöpfe.
     Seit dem Umbau auf Barba.js (5.12.2026) laufen die drei Skripte unten als «Dienste»: einmal beim Laden (letzte Zeile dieses
     Blocks) und danach für jede Seite, die der Unterbau einsetzt (hs.dienste). Ereignisse an Fenster und Dokument hängen über hs.an,
     damit sie mit der Seite wieder gehen. Wohin ein Menü-Link führt und wie (Fernseher aus, Ausblenden), steht im Repo: kern.js, Teil 40.""")
f = ers(f, '<script>\n(function () {\n  if (document.querySelector("[data-menu-panel]")) return;', '<script>\nhs.dienst.push(function (wurzel) {\n  if (wurzel.querySelector("[data-menu-panel]")) return;')
f = ers(f, '  document.body.appendChild(wrap);\n  document.body.appendChild(nav);\n})();', '  wurzel.appendChild(wrap);\n  wurzel.appendChild(nav);\n});')
f = ers(f, '(function () {\n  if (window.__menuInit) return;              // nur einmal pro Seite\n  window.__menuInit = true;\n\n  var root    = document.documentElement;\n  var panel   = document.querySelector("[data-menu-panel]");\n  var openBtn = document.querySelector("[data-menu-open]");',
           'hs.dienst.push(function (wurzel) {\n  var root    = document.documentElement;\n  var panel   = wurzel.querySelector("[data-menu-panel]");\n  var openBtn = wurzel.querySelector("[data-menu-open]");')
f = ers(f, '  window.addEventListener("resize", inheritBody);', '  hs.an(window, "resize", inheritBody);')
f = ers(f, '  document.addEventListener("keydown", function (e) {\n    if (!isOpen()) return;', '  hs.an(document, "keydown", function (e) {\n    if (!isOpen()) return;')
f = ers(f, '  // Zurück-Taste im Browser oder Seitenwechsel: Menü zu\n  window.addEventListener("pageshow", function () { closeMenu(false); });\n})();', '});')
f = ers(f, "(function () {\n  var wrap = document.querySelector('.menu-toggle-wrap');\n  var root = document.documentElement;\n  if (!wrap || !root.classList.contains('mh-js')) { root.classList.remove('mh-js'); return; }",
           "hs.dienst.push(function () {\n  var wrap = document.querySelector('.menu-toggle-wrap');\n  var root = document.documentElement;\n  if (!wrap || !root.classList.contains('mh-js')) return;")
n = f.count('window.addEventListener('); f = f.replace('window.addEventListener(', 'hs.an(window, '); print('  Menü-Knopf: %d Fenster-Ereignisse über hs.an' % n)
f = ers(f, "  window.addEventListener('pageshow', function (e) { if (e.persisted) { lastY = window.pageYOffset; } });\n})();".replace('window.addEventListener(', 'hs.an(window, '), "});")
assert 'addEventListener("pageshow"' not in f and '__menuInit' not in f and '})();' not in f
i = f.index('<!-- ============================================================\n     PROJEKT-SLIDER')
f = f[:i] + """<!-- Die drei Dienste oben für die geladene Seite starten (wie bisher am Ende der Seite). Für jede weitere Seite ruft sie der Unterbau. -->
<script>hs.dienste(document.querySelector('[data-barba="container"]') || document.body);</script>

""" + f[i:]
f = ers(f, "nur auf Projektseiten; den Lader findest du im Website-Head (Block «PROJEKTSEITE LADEN»). Vorher stand es hier auf jeder Seite.", "nur auf Projektseiten; den Lader findest du im Website-Head (Block «UNTERBAU LADEN»). Vorher stand es hier auf jeder Seite.")
f = f.rstrip('\n') + '\n\n' + io.open('/home/claude/bau/umbau/seitenwechsel.html', encoding='utf-8').read()
schreib('website-footer.html', f)

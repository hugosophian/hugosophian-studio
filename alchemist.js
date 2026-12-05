/*! hugosophian.studio – alchemist.js */
/* ============================================================
   ALCHEMIST WEICHE (/alchemist) – Verhalten der Auswahl-Seite
   ------------------------------------------------------------
   Oben die kurze, unten die ausführliche Website. Aussehen der Hälften, Texte und Knöpfe liegen im Designer (Klassen al, al-kurz, al-lang,
   al-text, al-time, al-line), die Stile für Einblenden und Übergang im Seiten-Head von /alchemist. Dieses Skript macht nur, was Webflow nicht
   kann: Bildschirmhöhe am iPhone, weiches Einblenden, Übergang beim Klick, Vorladen der zwei Ziele, Slogan im Menü.
   Bis 5.12.2026 stand dieser Code im Seiten-Head und -Footer von /alchemist (Stand davor: archiv/umbau-2026-12-05/webflow-vorher/).
   Seit dem Umbau auf Barba.js ist er ein Modul des Unterbaus (kern.js) und lädt über den Website-Head, Block «UNTERBAU LADEN».

   STELLWERTE */
(window.hs = window.hs || { m: {}, modul: function (n, f) { this.m[n] = f; } }).modul('alchemist', function (S, wurzel, K) {
  'use strict';
  var STELL = {
    slogan:   'Wir machen anders Business, der Mensch zuerst, dann der Rest.',   // oben im Menü; auf den zwei anderen Alchemist-Seiten steht er in Webflow
    gehMs:    1150,   // so lange wächst die gewählte Hälfte, dann wechselt die Seite (Stil: flex-grow 1.1s)
    vorladen: 600     // so lange nach dem Laden holt die Weiche beide Zielseiten in den Speicher
  };
  // Zeitgeber, Bild-Schleifen und Beobachter dieser Seite laufen über den Lebenszyklus S des Unterbaus (kern.js, Teil 10): Wird die Seite
  // verlassen, enden sie von selbst; liegt sie im Hintergrund, ruhen sie. Darum heissen sie hier wie die des Browsers, sind aber die von S.
  var setTimeout = S.zeit, clearTimeout = S.zeitAus, setInterval = S.takt, clearInterval = S.taktAus, requestAnimationFrame = S.bild, cancelAnimationFrame = S.bildAus,
      MutationObserver = S.Beobachter.Mutation, ResizeObserver = S.Beobachter.Resize, IntersectionObserver = S.Beobachter.Intersection;
  var r = wurzel.querySelector('[data-al]'), H = document.documentElement;
  if (!r) return;
  var red = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Höhe fest in Pixeln (Hugo 28.11.2026, 13:24): Leisten und Hinweise des Browsers (z. B. «Seite übersetzen?») ändern die Höhe kurz,
  // dann verschob sich alles. Neu gemessen wird nur, wenn sich die Breite ändert (Drehen).
  var breite = 0;
  function hoehe() { if (innerWidth === breite) return; breite = innerWidth; H.style.setProperty('--al-h', innerHeight + 'px'); }
  hoehe(); S.an(window, 'resize', hoehe);

  // Ankunft mit Seitenübergang (Hugo 13:53: «vom Studio kommend flackert das Menü noch»): Solange der Übergang läuft, zeigt der Browser ein
  // Abbild der Seite. Text und Menü-Knopf bleiben darin unsichtbar (al-vt) und blenden erst danach einmal weich ein.
  if (K.uebergang) {
    H.classList.add('al-vt');
    var frei = function () { requestAnimationFrame(function () { H.classList.remove('al-vt'); }); };
    K.uebergang.then(frei, frei); setTimeout(frei, 2500);
  }
  requestAnimationFrame(function () { requestAnimationFrame(function () { H.classList.add('al-on'); }); });   // weiches Einblenden (Stil im Seiten-Head)

  // Klick auf eine Hälfte. Kurz: die obere Hälfte wächst zum perlweissen Bild, auf /alchemist-kurz geht es nahtlos weiter (gleiche Farbe
  // #f3f1f9) und der Flug startet (Merker ak-fly). Ausführlich: die untere Hälfte wächst zu Weiss, /mechanic blendet danach weich ein
  // (Merker al-in). 28.11.2026 (Hugo 11:02): Beim Klick blendet auch der Menü-Knopf aus (al-go).
  r.addEventListener('click', function (e) {
    var a = e.target.closest('[data-al-go]');
    if (!a || e.metaKey || e.ctrlKey || e.shiftKey || e.button) return;
    e.preventDefault(); e.stopPropagation();
    if (r.classList.contains('is-going')) return;
    var k = a.getAttribute('data-al-go'), u = a.getAttribute('href');
    if (k === 'kurz') S.merker.setItem('ak-fly', '1'); else if (!red) S.merker.setItem('al-in', String(Date.now()));
    if (red) { S.geh(u); return; }
    r.classList.add('is-going', 'go-' + k); H.classList.add('al-go');
    S.tipp();   // Eintrag im Verlauf jetzt, im Tipp (der Wechsel kommt erst, wenn die Hälfte gewachsen ist)
    setTimeout(function () { S.geh(u); }, STELL.gehMs);
  }, true);

  // Zurück auf die Weiche (sie lag im Hintergrund): wieder beide Hälften zeigen
  S.an(window, 'pageshow', function (e) { if (e.persisted) { r.classList.remove('is-going', 'go-kurz', 'go-lang'); H.classList.remove('al-go'); } });

  // Vorladen: Seite und Skript beider Ziele holt der Unterbau, dazu hier die ersten zwei Bilder jeder Zielseite, damit nach dem Klick keine Pause entsteht.
  var warm = false;
  function vorladen() {
    if (warm || !window.hs || !hs.vorladen) return; warm = true;
    var U = [];
    [].forEach.call(r.querySelectorAll('[data-al-go]'), function (a) { var u = a.getAttribute('href'); if (u && u.charAt(0) === '/' && U.indexOf(u) < 0) U.push(u); });
    U.forEach(function (u) {
      hs.vorladen(u).then(function (x) {
        if (!x || !x.html) return;
        var d = new DOMParser().parseFromString(x.html, 'text/html');
        var adr = function (i, n) { return i.getAttribute('data-hs-' + n) || i.getAttribute(n); };   // der Unterbau hält Bild-Adressen in gelesenen Seiten an
        [].slice.call(d.querySelectorAll('img[loading="eager"]'), 0, 2).forEach(function (i) {
          var p = new Image();
          if (i.getAttribute('sizes')) p.sizes = i.getAttribute('sizes');
          if (adr(i, 'srcset')) p.srcset = adr(i, 'srcset');
          p.src = adr(i, 'src');
        });
      });
    });
  }
  S.an(window, 'load', function () { setTimeout(vorladen, STELL.vorladen); });   // (ist die Seite schon geladen, ruft S.an gleich auf)

  // Slogan oben im Menü (Hugo 28.11.2026, 14:23), gleicher Block und gleiche Klassen wie in den Menüs der kurzen und der ausführlichen Seite.
  var p = document.querySelector('[data-menu-panel]');   // (das Menü hängt neben dem Body am <html>, nicht im Element «Seite»)
  if (p && !p.querySelector('.menu-top')) {
    var t = document.createElement('div'); t.className = 'menu-top';
    var q = document.createElement('p'); q.className = 'menu-slogan'; q.textContent = STELL.slogan;
    t.appendChild(q); p.insertBefore(t, p.firstChild);
  }
});

/* ============================================================
   KERN · hugosophian.studio · Unterbau für nahtlose Seitenwechsel (Barba.js)        Version 1.0.1 (6.12.2026)
   Hugo 5.12.2026: «Lass es einmal richtig umbauen» – die ganze Website läuft in EINEM Dokument, Barba tauscht den Inhalt
   des Elements «Seite» (Designer: Klasse seite, data-barba="container", data-barba-namespace). Optisch bleibt alles, wie es war.

   Teile (src/kern/, in Namensreihenfolge zu kern.js zusammengesetzt, tools/build.sh):
     00-barba    Barba.js 2.10.3, unverändert
     10-leben    Lebenszyklus einer Seite: was eine Seite anlegt, räumt der Unterbau beim Verlassen wieder ab
     20-crt      Fernseher aus / an (eine Fassung für alle Seiten)
     30-wechsel  Seitenwechsel: Barba, Übergänge, Kopf der Seite, Rollposition, Fokus
     40-rundum   Kleinteile, die früher einzelne Website-Skripte waren (Menü-Schleier, Menü-Links, Magnet-Knopf, Hochformat …)
     90-start    Start beim ersten Laden

   EINE REGEL FÜR ALLE SEITEN-SKRIPTE (home.js, galerie.js, projekt.js, alchemist-kurz.js, alchemist.js, werkstatt.js):
     hs.modul('namespace', function (S, wurzel, K) { … return { stopp, pause, weiter, bereit }; });
     S       Lebenszyklus (unten): Ereignisse an Fenster und Dokument, Zeitgeber, Bild-Schleifen, Beobachter und Zeichenflächen laufen
             über S und enden von selbst, wenn die Seite verlassen wird. Elemente im Container braucht niemand abzuräumen.
     wurzel  das Element «Seite» dieser Seite
     K       woher man kommt: { von, art, zurueck }
   ============================================================ */
(function () {
  'use strict';
  var hs = window.hs = window.hs || { m: {}, l: [], modul: function (n, f) { hs.m[n] = f; if (hs.da) hs.da(n); } };
  if (hs.kern) return;   // nur einmal
  hs.kern = '1.0.1';
  var R = document.documentElement, D = document;

  // ---------- Was bleibt, wenn eine Seite geht ----------
  // Klassen am <html>, die nicht zu einer Seite gehören (Webflow, Unterbau, Fernseher). Alle anderen setzt eine Seite und sie gehen mit ihr.
  var KLASSE_BLEIBT = /^(w-mod-|hs-|hp-crt-|mh-js$|pg-js$)/;
  // Elemente direkt an <html> oder <body>, die bleiben: Kopf, Body, Skripte und Stile, die Container selbst und alles mit data-hs-fest.
  function bleibt(e) {
    return /^(HEAD|BODY|SCRIPT|STYLE|LINK|NOSCRIPT)$/.test(e.tagName) || e.hasAttribute('data-hs-fest') || e.getAttribute('data-barba') === 'container' ||
      (e.classList && e.classList.contains('w-webflow-badge'));
  }
  function fremde(eltern) { return [].filter.call(eltern.children, function (e) { return !bleibt(e); }); }

  // ---------- Lebenszyklus einer Seite ----------
  function Leben(ns, wurzel) {
    var S = { ns: ns, wurzel: wurzel, aus: false, ruht: false, merker: hs.merker };
    var L = [], Z = {}, T = {}, B = {}, O = [], F = [], A = [], W = [], lager = null;
    var kopfVorher = [].slice.call(D.head.children);

    // Ereignisse an Dingen, die bleiben (Fenster, Dokument, <html>, <body>, Medien-Abfragen). Pause nimmt sie ab, Weiter hängt sie wieder an.
    // «load» und «DOMContentLoaded» sind bei einer Seite, die der Unterbau einsetzt, längst vorbei: Wer darauf wartet, wird gleich danach gerufen.
    S.an = function (z, e, f, o) {
      if (!z || S.aus) return;
      if ((z === window && e === 'load' && D.readyState === 'complete') || (z === D && e === 'DOMContentLoaded' && D.readyState !== 'loading')) { S.zeit(function () { f.call(z, new Event(e)); }, 0); return; }
      L.push([z, e, f, o]); if (!S.ruht) z.addEventListener(e, f, o);
    };
    S.ab = function (z, e, f, o) {
      for (var i = L.length; i--;) if (L[i][0] === z && L[i][1] === e && L[i][2] === f) L.splice(i, 1);
      if (z) z.removeEventListener(e, f, o);
    };
    S.uebernimm = function (liste) { (liste || []).forEach(function (l) { L.push(l); }); };   // Ereignisse, die vor dem Unterbau angehängt wurden (Website-Code)

    // Zeitgeber und Bild-Schleifen: Die Kennung ist die des Browsers (clearTimeout mit fremder Kennung trifft so nie einen eigenen Zeitgeber).
    // Nach dem Stopp läuft nichts mehr; in der Pause wartet der Aufruf, bis es weitergeht.
    function lauf(f, a, bild) {
      if (S.aus || typeof f !== 'function') return;
      if (S.ruht) { W.push([f, a, bild]); return; }
      f.apply(window, a || []);
    }
    S.zeit = function (f, ms) { var a = [].slice.call(arguments, 2), id = window.setTimeout(function () { delete Z[id]; lauf(f, a); }, ms); Z[id] = 1; return id; };
    S.zeitAus = function (id) { window.clearTimeout(id); delete Z[id]; };
    S.takt = function (f, ms) { var a = [].slice.call(arguments, 2), id = window.setInterval(function () { if (!S.ruht) lauf(f, a); }, ms); T[id] = 1; return id; };
    S.taktAus = function (id) { window.clearInterval(id); delete T[id]; };
    S.bild = function (f) { var id = window.requestAnimationFrame(function (t) { delete B[id]; lauf(f, [t], 1); }); B[id] = 1; return id; };
    S.bildAus = function (id) { window.cancelAnimationFrame(id); delete B[id]; };

    // Beobachter: wie die des Browsers, aber vermerkt (beim Stopp getrennt) und in der Pause stumm
    function beob(Kl) {
      if (!Kl) return Kl;
      function N(cb, o) { var b = new Kl(function (x, y) { if (!S.aus && !S.ruht) cb(x, y); }, o); O.push(b); return b; }
      N.prototype = Kl.prototype;
      if (Kl.supportedEntryTypes) N.supportedEntryTypes = Kl.supportedEntryTypes;
      return N;
    }
    S.Beobachter = { Mutation: beob(window.MutationObserver), Resize: beob(window.ResizeObserver), Intersection: beob(window.IntersectionObserver), Performance: beob(window.PerformanceObserver) };

    // Zeichenflächen: vermerkt, damit der Stopp ihren Speicher freigibt (am iPhone ist der knapp; 3D-Flächen gibt es nur wenige zugleich)
    S.neu = function (tag) {
      var e = D.createElement(tag);
      if (String(tag).toLowerCase() === 'canvas') {
        F.push(e);
        var holen = e.getContext;
        e.getContext = function (art) { var k = holen.apply(e, arguments); if (k && /webgl/.test(art)) e.__hs3d = k; return k; };
      }
      return e;
    };
    S.raeum = function (f) { A.push(f); };                    // eigener Abräumer einer Seite
    S.geh = function (href, plan) { hs.geh(href, plan); };    // Seitenwechsel über den Unterbau
    S.tipp = function () { hs.tipp(); };                      // gleich im Klick aufrufen, wenn S.geh erst nach einem Abgang kommt (Verlauf, siehe 30-wechsel.js)

    function leise(f) { try { f(); } catch (e) { if (window.console) console.error('[hs]', e); } }
    function frei(c) {
      leise(function () {
        if (c.__hs3d) { var v = c.__hs3d.getExtension('WEBGL_lose_context'); if (v) v.loseContext(); c.__hs3d = null; }
        c.width = c.height = 0;
      });
    }
    function eigeneStile() { return [].filter.call(D.head.children, function (e) { return e.tagName === 'STYLE' && kopfVorher.indexOf(e) < 0 && !e.hasAttribute('data-hs-fest'); }); }
    // Was die Seite ausserhalb ihres Containers angelegt hat: Elemente an <html> und <body>, Klassen und Stil am <html>, Stil am <body>, eigene Stile
    function auslagern() {
      var l = { html: fremde(R), body: fremde(D.body), stile: eigeneStile(), klassen: [].filter.call(R.classList, function (k) { return !KLASSE_BLEIBT.test(k); }),
        stil: R.getAttribute('style'), bstil: D.body.getAttribute('style') };
      l.html.concat(l.body, l.stile).forEach(function (e) { e.remove(); });
      l.klassen.forEach(function (k) { R.classList.remove(k); });
      R.removeAttribute('style'); D.body.removeAttribute('style');
      return l;
    }
    function einlagern(l) {
      l.stile.forEach(function (e) { D.head.appendChild(e); });
      l.body.forEach(function (e) { D.body.appendChild(e); });
      l.html.forEach(function (e) { R.appendChild(e); });
      l.klassen.forEach(function (k) { R.classList.add(k); });
      if (l.stil) R.setAttribute('style', l.stil);
      if (l.bstil) D.body.setAttribute('style', l.bstil);
    }

    // Seite verlassen: alles endet, alles Eigene ausserhalb des Containers verschwindet.
    // EINE SEITE IM HINTERGRUND ENDET, OHNE DAS DOKUMENT ANZUFASSEN (1.0.1, 6.12.2026, Hugos Aufnahme 06:08: Nach Galerie → Auswahl → Zurück →
    // Zurück → Auswahl → Werkstatt → Zurück → Zurück stand die Galerie ohne Stil und ohne Menü-Knopf da). Von ihr hängt nichts mehr am Dokument,
    // S.ruh hat alles weggelegt (lager). Bis 1.0.0 holte der Stopp das Weggelegte zuerst zurück und räumte danach das ganze Dokument ab.
    // Das traf die Seite, die gerade zu sehen war, sobald ein neuer Weg die Seiten «weiter vorn» im Verlauf abschnitt (30-wechsel.js, alteWeg):
    // Sie verlor ihr Menü, ihre Klassen und ihren Stil am <html> und legte danach nichts mehr davon in den Hintergrund.
    function flaechenIn(e) { return e && e.querySelectorAll ? [].slice.call(e.querySelectorAll('canvas')) : []; }
    S.stopp = function () {
      if (S.aus) return;
      var hinten = S.ruht, l = lager; lager = null;
      A.forEach(leise);
      S.aus = true;
      L.forEach(function (x) { leise(function () { x[0].removeEventListener(x[1], x[2], x[3]); }); }); L = [];
      Object.keys(Z).forEach(function (i) { window.clearTimeout(+i); }); Object.keys(T).forEach(function (i) { window.clearInterval(+i); });
      Object.keys(B).forEach(function (i) { window.cancelAnimationFrame(+i); }); Z = {}; T = {}; B = {}; W = [];
      O.forEach(function (b) { leise(function () { b.disconnect(); }); }); O = [];
      var flaechen = F.concat(flaechenIn(wurzel));
      if (l) l.html.concat(l.body).forEach(function (e) { flaechen = flaechen.concat(flaechenIn(e)); });   // auch Zeichenflächen im Weggelegten geben ihren Speicher frei
      flaechen.forEach(frei); F = [];
      if (!hinten) auslagern();
    };
    // Pause: Die Seite bleibt im Hintergrund erhalten (wie früher im Speicher des Browsers). Nichts läuft, nichts hört zu,
    // ihr Zustand am <html> ist weggelegt. Weiter stellt alles wieder her.
    // Die Seite erfährt beides so, wie es früher der Browser meldete, wenn er eine Seite in seinen Speicher legte und wieder holte:
    // «pagehide» und «pageshow» mit persisted = true, aber nur an ihre eigenen Zuhörer (nicht ans ganze Fenster).
    function melde(name) {
      var e; try { e = new PageTransitionEvent(name, { persisted: true }); } catch (er) { e = new Event(name); try { Object.defineProperty(e, 'persisted', { value: true }); } catch (er2) {} }
      L.slice().forEach(function (l) { if (l[0] === window && l[1] === name) leise(function () { l[2].call(window, e); }); });
    }
    // Was ein Element verliert, wenn es aus dem Dokument genommen wird, und der Speicher des Browsers früher behielt: die Rollposition in seinem
    // Inneren (z. B. das Band «More Projects», offene Listen). Vor der Pause gemerkt, beim Weiter zurückgesetzt.
    var innen = [];
    function merkInnen() {
      innen = [];
      [wurzel].concat(fremde(R), fremde(D.body)).forEach(function (w) {
        if (!w || !w.querySelectorAll) return;
        [w].concat([].slice.call(w.querySelectorAll('*'))).forEach(function (e) { if (e.scrollLeft || e.scrollTop) innen.push([e, e.scrollLeft, e.scrollTop]); });
      });
    }
    S.ruh = function () {
      if (S.aus || S.ruht) return;
      melde('pagehide');
      leise(merkInnen);
      S.ruht = true;
      L.forEach(function (l) { l[0].removeEventListener(l[1], l[2], l[3]); });
      lager = auslagern();
    };
    // davor(): läuft, sobald der Zustand der Seite wieder am Dokument hängt, aber bevor sie etwas hört (z. B. an die alte Rollposition gehen)
    S.weiter = function (davor) {
      if (S.aus || !S.ruht) return;
      S.ruht = false;
      if (lager) einlagern(lager); lager = null;
      innen.forEach(function (r) { leise(function () { if (r[0].scrollTo) r[0].scrollTo({ left: r[1], top: r[2], behavior: 'instant' }); else { r[0].scrollLeft = r[1]; r[0].scrollTop = r[2]; } }); }); innen = [];
      if (davor) leise(davor);
      // ZUERST STEHT DIE SEITE SO DA, WIE SIE VERLASSEN WURDE, DANN ERFÄHRT SIE IHRE RÜCKKEHR (1.0.1, 6.12.2026, Hugos Aufnahme 06:08: Zurück von der
      // kurzen Seite auf die Auswahl /alchemist war ein harter Schnitt, Zurück von der Werkstatt glitt weich). So war es früher mit dem Speicher des
      // Browsers: Die Seite stand im verlassenen Zustand da, und was sie im «pageshow» zurücksetzt, glitt mit ihren Übergängen zurück (z. B. die
      // zwei Hälften der Auswahl, 1.1 s). Ein eben wieder eingesetztes Element hat für WebKit (Safari und Chrome am iPhone) aber noch keinen
      // Ausgangszustand, solange der Browser es nicht einmal berechnet hat: Dann gibt es keinen Übergang, je nach Weg mal so, mal so (im
      // Test-WebKit nachgestellt). Das Lesen der Höhe lässt den Browser den Stand einmal berechnen.
      leise(function () { void wurzel.offsetHeight; });
      // Das Zurücksetzen der Rollposition (davor) löst im Browser ein «scroll» aus, das es früher beim Holen aus dem Speicher nicht gab: Die Seite
      // hielte es für eine Bewegung des Besuchers (z. B. zeigte der Menü-Knopf sich dann am Seitenende). Darum hören ihre «scroll»-Zuhörer am
      // Fenster und am Dokument erst zwei Bilder später wieder zu, wenn dieses eine Ereignis vorbei ist.
      var spaeter = [];
      L.forEach(function (l) { if (l[1] === 'scroll' && (l[0] === window || l[0] === D)) spaeter.push(l); else l[0].addEventListener(l[1], l[2], l[3]); });
      if (spaeter.length) window.requestAnimationFrame(function () { window.requestAnimationFrame(function () {
        if (S.aus || S.ruht) return;
        spaeter.forEach(function (l) { if (L.indexOf(l) > -1) l[0].addEventListener(l[1], l[2], l[3]); });
      }); });
      melde('pageshow');
      var w = W; W = [];
      w.forEach(function (x) { if (x[2]) S.bild(x[0]); else S.zeit.apply(null, [x[0], 0].concat(x[1] || [])); });
    };
    // Zähler für die Mess-Anzeige und den Dauerlauf
    S.zahl = function () { return { e: L.length, z: Object.keys(Z).length + Object.keys(T).length, b: Object.keys(B).length, o: O.length, f: F.length }; };
    return S;
  }
  hs.Leben = Leben;

  // Merker für genau einen Wechsel (früher sessionStorage: hp-return, hp-backin, hs-flug, ak-fly, al-in). Im selben Dokument reicht der Speicher
  // der Seite; nach einem frischen Laden gibt es keinen Merker, wie es sein soll.
  var merk = {};
  hs.merker = {
    getItem: function (k) { return Object.prototype.hasOwnProperty.call(merk, k) ? merk[k] : null; },
    setItem: function (k, v) { merk[k] = String(v); },
    removeItem: function (k) { delete merk[k]; }
  };

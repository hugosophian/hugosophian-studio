// ARCHIV (1.12.2026) – Selbst-Messung der Startseite auf dem echten Gerät. Nicht Teil von home.js.
// So wurde gefunden, dass das Einschreiben von «Galerie öffnen» die Bilder beim Hochspringen des Close-Knopfs verspätet (nicht der Knopf).
// Wieder einsetzen: Datei als src/home/18z-probe.js ablegen (läuft innerhalb von init) und die Schalter an den Stellen einbauen, die
// verglichen werden sollen – eine Variable `var PV = {};` in 03-init.js, dann z. B. `if (PV.noGo) …` in goArm/goIn, `PV.noPop`/`PV.noScale`/
// `PV.bez` in mbPop (dort auch `PV.popT = performance.now()` beim Hochspringen), `PV.noBrand` in applyPanel. Stand mit allen Schaltern:
// Commit a1fc8bdf01c9441f60bb70d7b7f587e73cbcb621. Aufruf: …/?hp-probe=1, rund 100 s nichts berühren, Bildschirmfoto der Tabelle.
// Ergebnisse (iPhone, Chrome): Runde 1 (11:36) normal 3 4 3 · ohne Schrift 1 0 0 · Knopf ohne Grösse 3 4 5 · andere Kurve 4 5 4 · ohne Knopf 4 3 2 ·
// Schriftzug fest 4 4 5 (verspätete Bilder in 0.3 s ab dem Hochspringen). Runde 2 (12:07, ganze Zeit des Einschreibens): normal 6 6 7 ·
// ohne Schrift 0 0 0 · nur Aufsteigen 0 0 0 · nur Farbe+Schein 0 0 0 · ohne Schein 0 0 0 · Ebenen bleiben 10 10 14 · Schein vorgemalt 1 1 1.
    // ---------- Selbst-Messung ?hp-probe=1 (1.12.2026, nur Handy): was bremst, wenn der Close-Knopf hochspringt? ----------
    // Hugos Aufnahmen mit Messanzeige: Bei jedem Öffnen kommen zwei bis drei Bilder verspätet, sobald der Knopf hochspringt – die Seite
    // rechnet dabei unter 1 ms je Bild. Im Test-Browser lässt sich das nicht nachstellen. Mit dem Schalter öffnet und schliesst die Seite
    // die Textfläche von allein, reihum in Varianten (PV), und zählt je Lauf die verspäteten Bilder in den 0.3 s ab dem Hochspringen.
    // Am Ende steht eine Tabelle zum Abfotografieren. Ohne den Schalter passiert hier nichts.
    if (/[?&]hp-probe=1/.test(location.search)) (function () {
      // Runde 1 (11:36, iPhone): nur «ohne Schrift» war glatt (1 0 0 verspätete Bilder; normal 3 4 3, ohne Knopf 4 3 2, Knopf-Varianten und
      // Schriftzug 3 bis 5) – es ist das Einschreiben von «Galerie öffnen», nicht der Knopf. Runde 2: welcher Teil des Einschreibens?
      var V = [['A normal', {}], ['B ohne Schrift', { noGo: 1 }], ['G nur Aufsteigen', { go: 'rise' }], ['H nur Farbe+Schein', { go: 'glow' }], ['I ohne Schein', { go: 'nosh' }], ['J Ebenen bleiben', { go: 'keep' }], ['K Schein vorgemalt', { go: 'pre' }]];
      var ROUNDS = 3, res = V.map(function () { return { late: [], max: [], auf: [] }; });
      var el = document.createElement('pre');
      el.style.cssText = 'position:fixed;left:4px;right:4px;top:34%;z-index:99999;margin:0;padding:6px 8px;font:11px/1.4 ui-monospace,Menlo,monospace;letter-spacing:0;text-transform:none;color:#3f6;background:#000;pointer-events:none;white-space:pre';
      document.body.appendChild(el);
      var fr = [], lastT = 0, rec = false;
      (function loop() { requestAnimationFrame(function (t) { if (rec && lastT) fr.push([t, t - lastT]); lastT = t; loop(); }); })();
      function pad(s, n) { return (s + '                        ').slice(0, n); }
      function show(head) {
        el.textContent = head + '\n' + pad('Variante', 21) + pad('spaet', 9) + pad('groesstes', 10) + 'Knopf' + V.map(function (v, i) {
          var r = res[i]; return '\n' + pad(v[0], 21) + pad(r.late.join(' '), 9) + pad(r.max.join(' '), 10) + r.auf.join(' ');
        }).join('');
      }
      var n = -1, total = V.length * ROUNDS;
      function run() {
        if (n >= total) { PV = {}; show('FERTIG - bitte Bildschirmfoto'); return; }
        if (desk || introOn || busy() || down || Math.abs(tgt() - F) > 0.02) { setTimeout(run, 500); return; }
        var i = n < 0 ? 0 : n % V.length, o = {}, src = V[i][1]; for (var k in src) o[k] = src[k];
        PV = o; fr = []; rec = true; show('Lauf ' + (n + 2) + ' von ' + (total + 1) + ' - bitte nicht beruehren');
        var t0 = performance.now(); openInfo();
        setTimeout(function () {
          // spaet/groesstes: ganze Zeit des Einschreibens (0.65 bis 2.2 s nach dem Öffnen); Knopf: die 0.3 s ab dem Hochspringen (wie Runde 1)
          rec = false; var pop = PV.popT || t0 + CONFIG.infoMs * 0.72, a = 0, m = 0, s = 0;
          fr.forEach(function (f) {
            if (f[0] > t0 + 650 && f[0] <= t0 + 2200) { if (f[1] > 20) a++; if (f[1] > m) m = f[1]; }
            if (f[0] > pop && f[0] <= pop + 300 && f[1] > 20) s++;
          });
          if (n >= 0) { res[i].late.push(a); res[i].max.push(Math.round(m)); res[i].auf.push(s); }
          closeInfo(); PV = {}; n++; setTimeout(run, 2100);
        }, CONFIG.infoMs + 900);
      }
      setTimeout(run, 5000);
    })();

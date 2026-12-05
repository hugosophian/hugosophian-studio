/*! hugosophian.studio – wechsel-messen.js */
/* ============================================================
   MESS-ANZEIGE SEITENWECHSEL  ·  nur zum Prüfen  ·  Version 1.2.0 (5.12.2026)
   ------------------------------------------------------------
   Lädt nur auf der webflow.io-Adresse und nur mit ?wechsel in der Adresse (Website-Head, Block «UNTERBAU LADEN», letzte Zeile).
   Einmal aufrufen genügt, die Anzeige bleibt für diese Sitzung an; ?wechsel=0 schaltet sie wieder aus. Auf hugosophian.studio lädt sie nie.
   Sie zeigt, klein am linken Rand, für die letzten Wechsel:
     von → nach, Art (crt = Fernseher, bild = Bildflug, fade = Überblenden)
     laden   so lange stand die alte Seite unter Deckung, bis die neue da war (ms)
     tausch  so lange brauchte der Tausch selbst (ms; die Seite steht dabei still)
     ab/auf  grösster Abstand zwischen zwei Bildern während des Abgangs und in den STELL.nach ms nach dem Tausch, dahinter wie viele über 50 ms
   und was gerade lebt: E Ereignisse, Z Zeitgeber, B Bild-Schleifen, O Beobachter, F Zeichenflächen der Seite; Knoten und Flächen im Dokument;
   html+/body+ = was neben der Seite am Dokument hängt. Diese Zahlen müssen nach vielen Wechseln gleich bleiben.
   Knopf «30×»: Dauerlauf, 30 Wechsel am Stück über sechs Seiten. Am Ende: Zähler der fünften Runde gegen die erste, Zeiten ebenso.
   1.2.0: Hinter jedem Wechsel steht, ob sein Eintrag im Verlauf im Tipp entstand («Verlauf im Tipp») oder nicht («VERLAUF OHNE TIPP»).
   Ohne Tipp überspringt das iPhone den Eintrag beim Zurück-Knopf (Hugos Aufnahme 5.12., 20:50). Zurück/Vor legen keinen Eintrag an.
   1.1.0: Der Dauerlauf zählt jede Seite erst, wenn ihre Zeitgeber zur Ruhe gekommen sind. Gemessen am veröffentlichten Staging: Eine Projektseite
   hält in den ersten 1.4 bis 2 s je Kachel einen Zeitgeber (Z 11 bis 14, danach 0, bei jedem Besuch gleich). 1.0.0 zählte mitten in dieser Zeit
   und meldete darum «UNGLEICH» (Z10 gegen Z7), obwohl nichts hängen blieb.
   Schwelle «flüssig» (Bauplan 5.12.2026): kein Bildabstand über 50 ms in einer Bewegung, Tausch und Laden unter Deckung höchstens 400 ms,
   Zähler nach 30 Wechseln wie am Anfang, letzte Runde höchstens 20 % langsamer als die erste.

   STELLWERTE */
(function () {
  'use strict';
  var STELL = {
    nach:   1200,   // so lange nach dem Tausch zählt noch zum Auftritt (ms)
    grenze: 50,     // Bildabstand, ab dem ein Bild als zu spät gilt (ms)
    zeilen: 4,      // so viele Wechsel bleiben stehen
    runden: 5,      // Dauerlauf: so oft durch die Strecke (5 × 6 = 30 Wechsel)
    pause:  1500,   // Dauerlauf: so lange bleibt jede Seite mindestens stehen (ms)
    ruhe:   600,    // Dauerlauf: gezählt wird, wenn Zeitgeber und Bild-Schleifen so lange gleich geblieben sind (ms)
    ruheMax: 5000,  // … und spätestens nach dieser Zeit (ms)
    strecke: ['/creator', '/creator-projects/kids-kicks', '/alchemist', '/alchemist-kurz', '/mechanic', '/']
  };
  var hs = window.hs; if (!hs || hs.messAn) return; hs.messAn = true;
  var D = document, el = D.createElement('div'), txt = D.createElement('pre'), knopf = D.createElement('button');
  el.setAttribute('data-hs-fest', '');   // bleibt über jeden Wechsel stehen (der Unterbau räumt sonst alles weg, was neben der Seite hängt)
  el.style.cssText = 'position:fixed;left:4px;top:26%;z-index:2147483646;max-width:92vw;pointer-events:none;font:10px/1.35 ui-monospace,Menlo,monospace;letter-spacing:0;text-transform:none;text-align:left';
  txt.style.cssText = 'margin:0;padding:4px 6px;color:#3f6;background:rgba(0,0,0,.78);white-space:pre-wrap;font:inherit;border-radius:4px';
  knopf.type = 'button'; knopf.textContent = '30×';
  knopf.style.cssText = 'pointer-events:auto;margin-top:3px;padding:3px 8px;font:inherit;color:#000;background:#3f6;border:0;border-radius:4px';
  el.appendChild(txt); el.appendChild(knopf); D.documentElement.appendChild(el);

  // Bildabstände: eine eigene, leichte Schleife merkt sich die letzten Bilder mit Zeit
  var B = [], letzt = 0;
  (function schleife(t) { if (letzt) { B.push([t, t - letzt]); if (B.length > 900) B.splice(0, 300); } letzt = t; window.requestAnimationFrame(schleife); })(0);
  function abstand(von, bis) {
    var max = 0, n = 0;
    for (var i = 0; i < B.length; i++) if (B[i][0] > von && B[i][0] <= bis) { if (B[i][1] > max) max = B[i][1]; if (B[i][1] > STELL.grenze) n++; }
    return Math.round(max) + ' (' + n + '>' + STELL.grenze + ')';
  }
  function kurz(p) { return p.length > 22 ? '…' + p.slice(-21) : p; }
  function zaehler() { var z = hs.zahl ? hs.zahl() : {}; return 'E' + z.e + ' Z' + z.z + ' B' + z.b + ' O' + z.o + ' F' + z.f + ' · Knoten ' + z.knoten + ' · Flächen ' + z.flaechen + ' · html+' + z.html + ' body+' + z.body; }

  var zeilen = [], t0 = 0, lauf = null, kopf = 'WECHSEL @' + String(hs.V || '').slice(0, 7);
  function zeig(extra) { txt.textContent = [kopf].concat(zeilen.slice(-STELL.zeilen), [zaehler()], extra ? [extra] : []).join('\n'); }
  (hs.mess = hs.mess || []).push(function (was, d) {
    if (was === 'abgang') { t0 = performance.now(); return; }
    if (was === 'bereit' || was === 'start') { zeig(); return; }
    if (was !== 'wechsel') return;
    var t2 = performance.now(), tT = t2 - d.tausch, tL = tT - d.laden, eintrag = { von: d.von, nach: d.nach, laden: d.laden, tausch: d.tausch };
    var i = zeilen.push(kurz(d.von) + ' → ' + kurz(d.nach) + ' ' + (d.art || '–') + (d.zurueck ? ' ←' : '') + (d.hintergrund ? ' (Hintergrund)' : '') +
      (lauf || d.tipp == null ? '' : d.tipp ? ' · Verlauf im Tipp' : ' · VERLAUF OHNE TIPP') +
      '\n laden ' + d.laden + ' · tausch ' + d.tausch + ' · ab ' + abstand(t0 || tL, tL) + ' · auf …') - 1;
    zeig();
    window.setTimeout(function () {   // Auftritt abwarten, dann die Bildabstände danach eintragen
      zeilen[i] = zeilen[i].replace('auf …', 'auf ' + abstand(t2 + 20, t2 + STELL.nach));
      zeig(lauf ? lauf.text : '');
      if (lauf) lauf.weiter(eintrag);
    }, STELL.nach + 60);
  });

  // DAUERLAUF: 30 Wechsel am Stück. Verglichen wird je Seite der Strecke: Zähler und Zeit der letzten Runde gegen die erste.
  hs.dauerlauf = function () {
    if (lauf || !hs.geh) return null;
    var n = 0, runde = [], erste = null, fertig, P = new Promise(function (r) { fertig = r; });
    lauf = { text: 'Dauerlauf 0/' + STELL.runden * STELL.strecke.length, weiter: function (e) {
      // erst zählen, wenn die Seite zur Ruhe gekommen ist (siehe 1.1.0 oben)
      var da = performance.now(), alt = '', seit = da;
      (function warte() {
        var z = hs.zahl(), neu = z.z + ' ' + z.b, t = performance.now();
        if (neu !== alt) { alt = neu; seit = t; }
        if (t - seit < STELL.ruhe && t - da < STELL.ruheMax) { window.setTimeout(warte, 150); return; }
        zaehl(e, z, da);
      })();
    } };
    function zaehl(e, z, da) {
      // fest verglichen: Ereignisse, Beobachter, Zeichenflächen, Knoten, Flächen, Anhängsel. Zeitgeber und Bild-Schleifen sind Augenblickswerte (laufen an und ab):
      // sie zählen als gleich, wenn sie um höchstens 2 auseinanderliegen.
      runde.push({ nach: e.nach, ms: e.laden + e.tausch, z: [z.e, z.o, z.f, z.knoten, z.flaechen, z.html, z.body].join(' '), t: [z.z, z.b] });
      n++; lauf.text = 'Dauerlauf ' + n + '/' + STELL.runden * STELL.strecke.length;
      if (runde.length === STELL.strecke.length) {
        if (!erste) erste = runde;
        else if (n === STELL.runden * STELL.strecke.length) {
          var ungleich = [], ms1 = 0, ms2 = 0;
          runde.forEach(function (r, i) {
            var e = erste[i];
            if (r.z !== e.z || Math.abs(r.t[0] - e.t[0]) > 2 || Math.abs(r.t[1] - e.t[1]) > 2) ungleich.push(r.nach + ': ' + e.z + ' (Z' + e.t[0] + ' B' + e.t[1] + ') → ' + r.z + ' (Z' + r.t[0] + ' B' + r.t[1] + ')');
            ms1 += e.ms; ms2 += r.ms;
          });
          var erg = { wechsel: n, zaehlerGleich: !ungleich.length, ungleich: ungleich, msErste: ms1, msLetzte: ms2, langsamer: ms1 ? Math.round((ms2 / ms1 - 1) * 100) : 0 };
          lauf = null; hs.dauerErgebnis = erg;
          zeig('Dauerlauf fertig: ' + n + ' Wechsel · Zähler ' + (erg.zaehlerGleich ? 'gleich' : 'UNGLEICH ' + ungleich.join(' | ')) + ' · Zeit erste Runde ' + ms1 + ' ms, letzte ' + ms2 + ' ms (' + (erg.langsamer > 0 ? '+' : '') + erg.langsamer + ' %)');
          fertig(erg); return;
        }
        runde = [];
      }
      window.setTimeout(schritt, Math.max(0, STELL.pause - (performance.now() - da)));
    }
    function schritt() { hs.geh(STELL.strecke[n % STELL.strecke.length], { art: 'fade' }); }
    zeig(lauf.text); schritt();
    return P;
  };
  knopf.addEventListener('click', function (e) { e.preventDefault(); e.stopPropagation(); hs.dauerlauf(); });
  zeig();
})();

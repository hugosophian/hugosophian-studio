
  // ============================================================
  // 20 · FERNSEHER AUS / AN – eine Fassung für alle Seiten (bis 5.12.2026 stand derselbe Code dreimal: home.js, galerie.js, galerie-menue.js)
  //   hs.crt.aus(fertig, zu)   Bild klappt zu, Blitz, Nadel, Lichtpunkt. zu(): sobald die Maske zu ist. fertig(): sobald der Punkt steht.
  //   hs.crt.punktAus(fertig)  Weg zum Studio: Der Lichtpunkt blendet aus, sobald die Startseite darunter einblendet (kein Warten mehr)
  //   hs.crt.weg()             alles zurücksetzen (die neue Seite ist da)
  //   hs.crt.an()              die Seite blendet aus dem Schwarz ein (Zurück auf eine Seite, die mit dem Fernseher verlassen wurde)
  // Der Lichtpunkt gehört dem Unterbau (data-hs-fest): Er bleibt stehen, während darunter die Seite getauscht wird.
  // ============================================================
  var CRT = { squashMs: 220, lineMs: 440, punktMs: 200 };   // Stellwerte: Zuklappen und Nadel in ms (seit 24.11.2026 unverändert); punktMs: so lange blendet der Lichtpunkt auf dem Weg zum Studio aus
  var reduziert = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  // TV-AUS, Fassung 2 (Hugo 2.12.2026: «überall, wo es eingesetzt wird, perfekt schliessen»).
  //
  // Hugo 2.12., 10:29: «Reicht nicht ein Layer-Mask, das beim Zugehen hinter sich alles schwarz lässt, sodass man nur den Content in der
  // Schliessung sieht, bis alles zusammengeklappt ist?» – Ja. Zwei schwarze Flächen fahren von oben und unten zur Bildmitte zusammen.
  // Die Seite darunter wird dabei nicht angefasst (offenes Menü, Unschärfe, lange Seite – alles bleibt stehen) und geht erst auf «aus»,
  // wenn sie ganz verdeckt ist. Auf jeder Seite gleich, startet sofort, und es bewegen sich nur die zwei Flächen und der Lichteffekt.
  //
  // Vorher wurde der ganze body gestaucht. Auf Seiten, die genau einen Bildschirm hoch sind (Startseite, kurze Alchemist-Seite), sah das
  // richtig aus. Auf langen Seiten (Alchemist ausführlich, Projektseiten) rutschte Inhalt von oben und unten ins Bild, das offene Menü und
  // die Unschärfe verschwanden auf einen Schlag (die weisse Seite blitzte auf), und das iPhone kam mit der grossen Fläche nicht nach
  // (Hugos Aufnahme 2.12., 10:07: Klappen in 3 statt 12 Bildern, danach 4 Bilder Stillstand).
  // Der Lichteffekt (Aufhellen, Blitz, Nadel, Punkt) und die Zeiten sind unverändert; die Farben von Nadel und Punkt sind festgelegt (Hugo 25.11.).
  //
  // Linie spitz zulaufend (links und rechts wie eine Nadel), schillernd, zieht schwungvoll zur Mitte bis zum Knall (Hugo 25.11.).
  // Gezeichnet in 1000 × 20 und auf die Bildschirmbreite gezogen (preserveAspectRatio none).
  var NEEDLE_D = 'M0 10 C 260 9.7, 400 8.6, 455 5.2 C 478 1.2, 522 1.2, 545 5.2 C 600 8.6, 740 9.7, 1000 10 C 740 10.3, 600 11.4, 545 14.8 C 522 18.8, 478 18.8, 455 14.8 C 400 11.4, 260 10.3, 0 10 Z';
  var CORE_D = 'M40 10 C 300 9.85, 420 9.2, 465 7.4 C 484 5.6, 516 5.6, 535 7.4 C 580 9.2, 700 9.85, 960 10 C 700 10.15, 580 10.8, 535 12.6 C 516 14.4, 484 14.4, 465 12.6 C 420 10.8, 300 10.15, 40 10 Z';
  var NEEDLE_SVG = '<svg viewBox="0 0 1000 20" preserveAspectRatio="none" aria-hidden="true"><defs><linearGradient id="hpCrtIri" x1="0" x2="1" y1="0" y2="0">'
    + '<stop offset="0" stop-color="#ff6ad5"/><stop offset=".12" stop-color="#c774e8"/><stop offset=".22" stop-color="#ad8cff"/><stop offset=".32" stop-color="#8795e8"/>'
    + '<stop offset=".42" stop-color="#94d0ff"/><stop offset=".5" stop-color="#ffffff"/><stop offset=".58" stop-color="#94d0ff"/><stop offset=".68" stop-color="#8ff7c8"/>'
    + '<stop offset=".78" stop-color="#fff38a"/><stop offset=".88" stop-color="#ffb86b"/><stop offset="1" stop-color="#ff6ad5"/></linearGradient></defs>'
    + '<path d="' + NEEDLE_D + '" fill="url(#hpCrtIri)"/><path d="' + CORE_D + '" fill="#fff"/></svg>';
  var crtCss = [
    '.hp-crt { position: fixed; inset: 0; z-index: 2147483000; pointer-events: none; }',
    '.hp-crt > i { position: absolute; display: block; opacity: 0; }',
    // Maske: obere und untere schwarze Fläche, je eine halbe Bildhöhe (1 px Überlappung, damit in der Mitte kein Spalt bleibt).
    // Sie wachsen von den Rändern zur Mitte (scaleY 0 → 1).
    '.hp-crt > .hp-crt-bar { left: 0; width: 100%; height: calc(50% + 1px); background: #000; opacity: 1; transform: scaleY(0); }',
    '.hp-crt-top { top: 0; transform-origin: 50% 0; }',
    '.hp-crt-bot { bottom: 0; transform-origin: 50% 100%; }',
    '.hp-crt-line { left: 0; top: 50%; width: 100%; height: 18px; margin-top: -9px; filter: drop-shadow(0 0 4px rgba(255,255,255,.9)) drop-shadow(0 0 16px rgba(190,170,255,.7)); }',
    '.hp-crt-line svg { position: absolute; left: 0; top: 0; width: 100%; height: 100%; overflow: visible; }',
    '.hp-crt-streak { left: -30vw; top: 50%; width: 160vw; height: 90px; margin-top: -45px; background: radial-gradient(ellipse at center, rgba(255,255,255,.9) 0, rgba(225,205,255,.5) 18%, rgba(140,200,255,.14) 45%, rgba(0,0,0,0) 70%); }',
    '.hp-crt-dot { left: 50%; top: 50%; width: 12px; height: 12px; margin: -6px 0 0 -6px; border-radius: 50%; background: #fff;',
    '  box-shadow: 0 0 6px 2px #fff, 0 0 16px 5px rgba(255,110,220,.55), 0 0 30px 10px rgba(120,210,255,.45), 0 0 56px 18px rgba(255,230,120,.22); }',
    '.hp-crt-dot.is-hold { opacity: 1; animation: hpCrtPulse 1.1s ease-in-out infinite, hpCrtHue 2.4s linear infinite; }',
    '@keyframes hpCrtPulse { 50% { transform: scale(.82); } }',
    '@keyframes hpCrtHue { to { filter: hue-rotate(360deg); } }',
    // Weisse Fläche, die das Bild im offenen Streifen aufhellt. Ohne Mischmodus: Weiss mit Deckkraft ergibt über jedem Grund dasselbe
    // wie «screen» (screen mit Weiss ist immer Weiss), kostet aber keine eigene Mischfläche.
    '.hp-crt-wash { left: 0; top: 0; width: 100%; height: 100%; background: #fff; }',
    // «aus» (erst wenn die Maske zu ist): Rand schwarz, alles ausser dem Lichteffekt unsichtbar. opacity statt visibility: Kinder mit
    // visibility: visible blieben sonst stehen (Hugo 25.11., 06:44).
    'html.hp-crt-on { background: #000 !important; }',
    'html.hp-crt-on > :not(head):not(.hp-crt) { opacity: 0 !important; transition: none !important; }',
    'html.hp-crt-back, html.hp-crt-back body { transition: none !important; }'
  ].join('\n');
  var crtFx = null;
  function crtReset() {
    var fx = crtFx; crtFx = null;
    document.documentElement.classList.remove('hp-crt-on');
    if (!fx) return;
    var d = fx.__sanft && !reduziert && fx.children[5];
    if (!d || !d.animate) { fx.remove(); return; }
    // WEG ZUM STUDIO (Hugo 5.12.2026, 20:53: «den Punkt die 200ms wegmachen und direkt den fade ansetzen damit es smooth alles ineinander
    // gleitet»): Die Maske ist sofort weg (die Startseite darunter beginnt im Schwarz), der Lichtpunkt blendet darüber aus, während die
    // Startseite schon einblendet. Er pulsiert dabei weiter; es ändert sich nur seine Deckkraft.
    for (var i = 0; i < 5; i++) fx.children[i].style.display = 'none';
    var weg = function () { fx.remove(); };
    d.animate([{ opacity: 1 }, { opacity: 0 }], { duration: CRT.punktMs, easing: 'ease-out', fill: 'forwards' }).onfinish = weg;
    setTimeout(weg, CRT.punktMs + 300);
  }
  // done: läuft, wenn der Lichtpunkt steht. pre (optional): läuft, sobald die Maske zu und die Seite «aus» ist (z. B. Menü schliessen).
  function crtOff(done, pre) {
    if (crtFx) return;
    if (!document.getElementById('hp-crt-css')) {
      var st = document.createElement('style'); st.id = 'hp-crt-css'; st.textContent = crtCss; document.head.appendChild(st);
    }
    var R = document.documentElement, A = CRT.squashMs, L = CRT.lineMs;
    var fx = crtFx = document.createElement('div'); fx.className = 'hp-crt'; fx.setAttribute('aria-hidden', 'true'); fx.setAttribute('data-hs-fest', '');   // gehört dem Unterbau: bleibt über den Seitenwechsel stehen
    fx.innerHTML = '<i class="hp-crt-wash"></i><i class="hp-crt-bar hp-crt-top"></i><i class="hp-crt-bar hp-crt-bot"></i><i class="hp-crt-streak"></i><i class="hp-crt-line">' + NEEDLE_SVG + '</i><i class="hp-crt-dot"></i>';
    R.appendChild(fx);
    var wash = fx.children[0], top = fx.children[1], bot = fx.children[2], streak = fx.children[3], line = fx.children[4], dotEl = fx.children[5];
    var IN = 'cubic-bezier(.55,0,.9,.4)', SNAP = 'cubic-bezier(.62,0,.98,.55)', OPT = { duration: A, easing: IN, fill: 'forwards' };
    // 1) Die Maske geht zu: Der offene Streifen ist zu jeder Zeit so hoch, wie vorher das gestauchte Bild war (bei 80 % der Zeit noch 2 %).
    var SHUT = [{ transform: 'scaleY(0)' }, { transform: 'scaleY(.98)', offset: .8 }, { transform: 'scaleY(1)' }];
    var sq = top.animate(SHUT, OPT); bot.animate(SHUT, OPT);
    // Aufhellen: die weisse Fläche ist genau so hoch wie der offene Streifen und blendet am Ende selbst aus
    wash.animate([{ transform: 'scaleY(1)', opacity: 0 }, { transform: 'scaleY(.02)', opacity: .9, offset: .8 }, { transform: 'scaleY(.004)', opacity: 0 }], OPT);
    streak.animate([{ opacity: 0 }, { opacity: 0, offset: .65 }, { opacity: 1 }], { duration: A, fill: 'forwards' });
    // 2) Blitz am Horizont: die Nadel leuchtet dick auf, holt kurz Schwung nach aussen und schlägt dann immer schneller
    //    zur Mitte zusammen. Die Farben drängen sich dabei zusammen (Schillern).
    line.animate([
      { opacity: 0, transform: 'scaleX(1) scaleY(2.6)', easing: 'ease-out' },
      { opacity: 1, transform: 'scaleX(1) scaleY(2.6)', offset: .02, easing: 'cubic-bezier(.2,.7,.3,1)' },
      { opacity: 1, transform: 'scaleX(1.06) scaleY(1)', offset: .2, easing: SNAP },
      { opacity: 1, transform: 'scaleX(.03) scaleY(.8)', offset: .94 },
      { opacity: 0, transform: 'scaleX(.002) scaleY(.6)' }   // verschwindet ganz im Punkt
    ], { duration: L, delay: A, fill: 'both' });
    streak.animate([
      { opacity: 1, transform: 'scaleX(1) scaleY(1.8)', easing: 'ease-out' },
      { opacity: .85, transform: 'scaleX(1.05) scaleY(1)', offset: .2, easing: SNAP },
      { opacity: .4, transform: 'scaleX(.04) scaleY(.8)', offset: .9 },
      { opacity: 0, transform: 'scaleX(.02) scaleY(.6)' }
    ], { duration: L, delay: A, fill: 'forwards' });
    // Der Kreis in der Mitte gehört zur Nadel (ihr Rücken läuft in ihn hinein). Er bleibt stehen, während die Nadel in ihn
    // hineinzieht, blitzt beim Ankommen kurz auf und bleibt als Lichtpunkt.
    dotEl.animate([{ opacity: 0, transform: 'scale(1.5)' }, { opacity: 1, transform: 'scale(1.5)', offset: .03 }, { opacity: 1, transform: 'scale(1)', offset: .3 }, { opacity: 1, transform: 'scale(1)', offset: .8 }, { opacity: 1, transform: 'scale(2.1)', offset: .9 }, { opacity: 1, transform: 'scale(1)' }], { duration: L + 120, delay: A, fill: 'both' });
    // Die Maske ist zu: Jetzt erst geht die Seite darunter auf «aus» (unsichtbar, Rand schwarz) – man sieht davon nichts.
    var dark = function () {
      if (crtFx !== fx || R.classList.contains('hp-crt-on')) return;
      R.classList.add('hp-crt-on'); wash.style.display = 'none';
      if (pre) { try { pre(); } catch (er) {} }
    };
    sq.onfinish = dark; setTimeout(dark, A + 80);
    setTimeout(function () {
      if (crtFx !== fx) return;
      dark();
      // 3) Lichtpunkt bleibt, pulsiert und schillert, bis die nächste Seite da ist
      line.style.display = streak.style.display = 'none';
      dotEl.getAnimations().forEach(function (an) { an.cancel(); });
      dotEl.classList.add('is-hold');
      done();
    }, A + L + 120);
  }

  hs.crt = {
    aus: crtOff, weg: crtReset,
    NADEL: NEEDLE_D, KERN: CORE_D,   // die Form der Nadel: Die Galerie zeichnet damit den Knall weiter
    da: function () { return !!crtFx || R.classList.contains('hp-crt-on'); },
    // Weg zum Studio. Bis 5.12.2026 blieb der Punkt hier 200 ms stehen und verschwand dann auf einen Schlag mit dem Seitenwechsel (seit der
    // Fassung 2 vom 2.12. griff der alte Code das falsche Element; das Ausblenden lief nie sichtbar). Jetzt ohne Warten: Der Wechsel beginnt
    // sofort, und der Punkt blendet aus, sobald die Startseite da ist (crtReset oben). Dauert das Laden, pulsiert er so lange weiter.
    punktAus: function (fertig) { if (crtFx) crtFx.__sanft = true; fertig(); },
    // Hugo 30.11.2026, 15:15: Die ganze Seite blendet gemeinsam aus dem Schwarz ein. Ein schwarzer Schleier über allem blendet aus.
    an: function () {
      crtReset();
      if (reduziert || !D.body.animate) return;
      R.classList.add('hp-crt-back');
      var v = D.createElement('div'); v.setAttribute('aria-hidden', 'true'); v.setAttribute('data-hs-fest', '');
      v.style.cssText = 'position:fixed;inset:0;background:#000;z-index:2147483647;pointer-events:none';
      R.appendChild(v);
      var an = v.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 900, easing: 'cubic-bezier(.37,0,.63,1)', fill: 'forwards' });
      an.onfinish = an.oncancel = function () { v.remove(); R.classList.remove('hp-crt-back'); };
    }
  };

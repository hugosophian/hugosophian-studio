/* GEMEINSAMER BAUSTEIN «Schrift schreibt sich ein»  (window.hsSchrift)
   Hugo 4.12.2026, 09:06: «Kannst du die bunte Animation, die jetzt lightweight in Alchemist kurz ist, verwenden … alle Schriften, die sich
   so bewegen, bitte auch vereinheitlichen, damit sie alle gleich sind.»

   Ein Text schreibt sich Buchstabe für Buchstabe ein: von unten aus der Unschärfe, in fliessendem Hirsch-Perlmutt, das sich langsam in die
   Farbe der Schrift setzt. Der alte Text blendet dabei als Ganzes rasch aus. Aussehen und Zeiten sind die des Kastens auf /alchemist-kurz
   (alchemist-kurz.js, «Beschreibung im Kasten»); von dort stammt auch die Technik.

   Warum eine Zeichenfläche und nicht einzelne Buchstaben im Dokument: Jeder Buchstabe als eigenes Element mit Unschärfe, Farbe und Schein
   lässt das iPhone in jedem Bild neu malen. Gemessen auf Hugos iPhone: im Kasten nur rund 12 Bilder/s (27.11.), auf der Startseite 6 bis 7
   verspätete Bilder je Öffnen (1.12.), in der Galerie nur 26 bis 32 statt 60 Bilder/s, während sich der Hinweis einschrieb (4.12.).
   Hier wird jeder Buchstabe beim Wechsel einmal in drei Fassungen vorgemalt (unscharf in Perlmutt, scharf in Perlmutt mit Schein, in der
   Farbe der Schrift). Im Takt werden diese fertigen Bilder nur noch mit wechselnder Deckkraft übereinander gelegt. Das kostet fast nichts.
   (Gleicher Gedanke wie beim Chrome-Team, «Animating a blur»: nicht die Unschärfe animieren, sondern fertige Fassungen überblenden.)
   Wo jeder Buchstabe steht, sagt weiter der Browser: Der Text liegt unsichtbar im Layout.

   Gebrauch:   var s = window.hsSchrift(element);    // element trägt Schrift, Farbe und Schein (text-shadow) aus seinem CSS
               s.set('Neuer Text', true);            // true = einschreiben, false = sofort hinstellen
               s.redraw();                           // nach einer Grössenänderung (passiert sonst von selbst)
   Das Element muss selbst positioniert sein (relative, absolute …): Die Zeichenfläche liegt genau darüber, mit Rand für Schein und Unschärfe.
   Für Vorlese-Programme sorgt, wer den Baustein benutzt (aria-label am Link oder das Element ist ohnehin aria-hidden).
   Diese Datei wird beim Bauen vor die Dateien gesetzt, die sie brauchen (tools/build.sh, Liste GEMEINSAM). */
(function () {
  'use strict';
  if (window.hsSchrift) return;
  var PEARL = ['#96dcf5', '#c3b2fa', '#f8bed7', '#fae4b4', '#a5e8d7'];   // Hirsch-Perlmutt kräftig (Webflow-Sammlung «Hirsch-Perlmutt»)
  var SPEED = 2;   // alle Zeiten unten gelten für Tempo 1 (rund 2 s); 2 = doppelt so schnell (Hugo 27.11., 20:42: «halbiere mal die Zeit der Schreib-Animation»)
  function hex(c) {
    if (c.charAt(0) === 'r') return c.replace(/[^\d,.]/g, '').split(',').slice(0, 3).map(Number);
    c = c.replace('#', ''); return [parseInt(c.substr(0, 2), 16), parseInt(c.substr(2, 2), 16), parseInt(c.substr(4, 2), 16)];
  }
  function mix(c1, c2, t) {
    var a = hex(c1), b = hex(c2);
    return 'rgb(' + Math.round(a[0] + (b[0] - a[0]) * t) + ',' + Math.round(a[1] + (b[1] - a[1]) * t) + ',' + Math.round(a[2] + (b[2] - a[2]) * t) + ')';
  }
  function canvas(w, h, dpr) {
    var c = document.createElement('canvas');
    c.width = Math.max(2, Math.round(w * dpr)); c.height = Math.max(2, Math.round(h * dpr));
    var x = c.getContext('2d'); x.scale(dpr, dpr); c._dpr = dpr;
    return { c: c, x: x };
  }
  function sm(v) { return v <= 0 ? 0 : v >= 1 ? 1 : v * v * (3 - 2 * v); }   // sanft anlaufen, sanft enden
  // Unschärfe: Gemalt wird nur der weiche Schatten eines Buchstabens, der Buchstabe selbst liegt weit ausserhalb des Bildes. Ob ein Browser das
  // so malt, wird einmal ausprobiert (SH). Wenn nicht, wird der Buchstabe stattdessen sehr grob gemalt und beim Auflegen vergrössert: auch unscharf.
  var SH = (function () {
    try {
      var c = document.createElement('canvas'); c.width = c.height = 8; var g = c.getContext('2d'), d, i, a = 0;
      g.beginPath(); g.rect(0, 0, 8, 8); g.clip(); g.font = 'bold 24px sans-serif'; g.shadowColor = '#000'; g.shadowBlur = 2; g.shadowOffsetX = 3000; g.fillText('MMM', -3020, 12);
      d = g.getImageData(0, 0, 8, 8).data; for (i = 3; i < d.length; i += 4) a += d[i];
      return a > 200;
    } catch (e) { return false; }
  })();
  function soft(g, s, x, y, col, blur, k) {
    if (!SH) { g.fillStyle = col; g.fillText(s, x, y); return; }
    g.shadowColor = col; g.shadowBlur = blur * k; g.shadowOffsetX = 3000 * k; g.fillStyle = '#000'; g.fillText(s, x - 3000, y);
    g.shadowOffsetX = 0; g.shadowBlur = 0; g.shadowColor = 'transparent';
  }
  function pearl(l) {   // Perlmutt fliesst von Buchstabe zu Buchstabe weich durch die fünf Farben
    var f = l.k * .5 + l.line * 1.7, a = Math.floor(f);
    return mix(PEARL[a % PEARL.length], PEARL[(a + 1) % PEARL.length], f - a);
  }
  var css = document.createElement('style');
  // data-hs-fest (5.12.2026): Dieser Stil entsteht einmal, wenn das Skript geladen wird, nicht beim Start einer Seite. Der Unterbau räumt beim
  // Verlassen einer Seite alle Stile ab, die während ihres Besuchs in den Kopf kamen. Wurde galerie.js auf der Startseite vorgeladen, ging dieser
  // Stil mit der Startseite weg: Die Zeichenfläche des Hinweises stand dann im Textfluss, ihr Kasten wuchs bei jedem Neuzeichnen (gemessen:
  // 19 px → 14 435 px in 18 s, rund 20 Neuzeichnungen je Sekunde), der Hinweis hinten in der Galerie fehlte und die Galerie ruckelte
  // (Hugos Aufnahmen 20:44 und 20:50: 16 bis 20 statt 60 Bilder je Sekunde beim Ziehen). Mit data-hs-fest bleibt er stehen.
  css.setAttribute('data-hs-fest', '');
  css.textContent = '.hs-sf-l{visibility:hidden}.hs-sf-l .hs-sf-w{white-space:nowrap}.hs-sf-cv{position:absolute;pointer-events:none;max-width:none!important}';
  (document.head || document.documentElement).appendChild(css);

  window.hsSchrift = function (host) {
    var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches,
        lay = document.createElement('span'), cv = document.createElement('canvas'), X = cv.getContext('2d'),
        W = 0, H = 0, D = 1, PAD = 0, T = null, A = null, sn = null, snX = null, raf = 0, now0 = null, ch = [];
    lay.className = 'hs-sf-l'; lay.setAttribute('aria-hidden', 'true');
    cv.className = 'hs-sf-cv'; cv.setAttribute('aria-hidden', 'true');
    host.textContent = ''; host.appendChild(lay); host.appendChild(cv);

    function size() {   // Zeichenfläche so gross wie das Element plus Rand, in Gerätepixeln (bis 3-fach: die Schrift soll so scharf sein wie daneben)
      var w = host.clientWidth, h = host.clientHeight, em = parseFloat(getComputedStyle(host).fontSize) || 16, pad = Math.ceil(em * .7 + 14);
      if (w === W && h === H && pad === PAD) return;
      W = w; H = h; PAD = pad; D = Math.min(window.devicePixelRatio || 1, 3);
      cv.style.left = cv.style.top = -PAD + 'px'; cv.style.width = W + 2 * PAD + 'px'; cv.style.height = H + 2 * PAD + 'px';
      cv.width = Math.max(2, Math.round((W + 2 * PAD) * D)); cv.height = Math.max(2, Math.round((H + 2 * PAD) * D)); X.setTransform(D, 0, 0, D, 0, 0);
    }
    function snap() {   // Abbild der Zeichenfläche: der alte Text, genau wie er gerade dasteht (auch mitten in einem laufenden Einschreiben)
      if (!sn) { sn = document.createElement('canvas'); snX = sn.getContext('2d'); }
      if (sn.width !== cv.width || sn.height !== cv.height) { sn.width = cv.width; sn.height = cv.height; } else snX.clearRect(0, 0, sn.width, sn.height);
      snX.drawImage(cv, 0, 0); sn._w = W + 2 * PAD; sn._h = H + 2 * PAD;
    }
    function layText(txt) {   // der Text als unsichtbare Zeile(n) im Layout: Wörter bleiben zusammen, jeder Buchstabe ist ein eigenes Stück zum Ausmessen
      lay.textContent = ''; ch = [];
      txt.split(/\s+/).forEach(function (w, k) {
        if (!w) return;
        if (k) lay.appendChild(document.createTextNode(' '));
        var ws = document.createElement('span'); ws.className = 'hs-sf-w';
        for (var q = 0; q < w.length; q++) { var c = document.createElement('span'); c.textContent = w.charAt(q); ws.appendChild(c); ch.push(c); }
        lay.appendChild(ws);
      });
    }
    function measure() {   // jeden Buchstaben ausmessen: Wo er steht, sagt der Browser
      var b = host.getBoundingClientRect(), ox = b.left + host.clientLeft - PAD, oy = b.top + host.clientTop - PAD, cs = getComputedStyle(host),
          fs = parseFloat(cs.fontSize) || 15, f = cs.fontStyle + ' ' + cs.fontWeight + ' ' + fs + 'px ' + cs.fontFamily, up = cs.textTransform === 'uppercase',
          Q = { q: [], f: f, col: cs.color, small: [], big: [] }, lines = [], cnt = [], m;
      X.font = f; m = X.measureText('H');
      (cs.textShadow && cs.textShadow !== 'none' ? cs.textShadow.split(/,(?![^(]*\))/) : []).forEach(function (sh) {   // Schein aus dem CSS: kleine Radien je Buchstabe, grosse als eine weiche Ebene
        var c = sh.match(/rgba?\([^)]*\)|#[0-9a-f]{3,8}/i), px = sh.match(/-?[\d.]+px/g);
        if (c && px && px.length > 2) (parseFloat(px[2]) <= 6 ? Q.small : Q.big).push([c[0], parseFloat(px[2])]);
      });
      ch.forEach(function (c) {
        var r = c.getBoundingClientRect(); if (!r.width) return;
        var li, ly = r.top - oy, x = r.left - ox, as = m.fontBoundingBoxAscent || 0, de = m.fontBoundingBoxDescent || 0;
        for (li = 0; li < lines.length; li++) if (Math.abs(lines[li] - ly) < 4) break;
        if (li === lines.length) { lines.push(ly); cnt.push(0); }
        Q.q.push({ s: up ? c.textContent.toUpperCase() : c.textContent, x: x, y: ly, w: r.width, h: r.height, line: li, k: cnt[li]++, em: fs,
          dx: Math.floor(x * D) / D, dy: Math.floor(ly * D) / D,   // auf ganze Gerätepixel gelegt: so bleibt die fertige Schrift scharf
          by: as > 0 ? (r.height - as - de) / 2 + as : r.height * .805 });   // Grundlinie im Feld des Buchstabens
      });
      return Q;
    }
    function atlas(Q, dpr, pad, paint) {   // alle Buchstaben eines Textes in einer Fassung, jeder in seinem eigenen Feld mit Rand für Schein und Unschärfe
      var x = 0, y = 0, rh = 0, mw = Math.floor(2400 / dpr), cells = [], Wd = 2;
      Q.q.forEach(function (l) {
        var cw = Math.ceil((l.w + pad * 2) / 2) * 2, chh = Math.ceil((l.h + pad * 2) / 2) * 2;
        if (x + cw > mw) { x = 0; y += rh; rh = 0; }
        cells.push([x, y, cw, chh]); x += cw; if (x > Wd) Wd = x; if (chh > rh) rh = chh;
      });
      var c = canvas(Wd, y + rh, dpr), g = c.x; g.textBaseline = 'alphabetic'; g.font = Q.f;
      Q.q.forEach(function (l, i) {
        var q = cells[i]; g.save(); g.beginPath(); g.rect(q[0], q[1], q[2], q[3]); g.clip();
        paint(g, l, q[0] + pad + l.x - l.dx, q[1] + pad + l.y - l.dy + l.by, dpr); g.restore();
      });
      return { c: c.c, cells: cells, pad: pad, k: c.c.width / Wd };
    }
    function free(Q) { if (Q) ['F', 'B', 'S', 'G'].forEach(function (k) { if (Q[k]) { (Q[k].c || Q[k]).width = 0; Q[k] = null; } }); }
    function paint(Q, k) {   // eine Fassung vormalen: F Ruhe (Farbe der Schrift mit feinem Schein), G grosser weicher Schein, B unscharf in Perlmutt, S scharf in Perlmutt
      if (!Q || Q[k]) return;
      if (k === 'F') Q.F = atlas(Q, D, 8, function (g, l, x, y, kk) {
        Q.small.forEach(function (sh) { g.shadowColor = sh[0]; g.shadowBlur = sh[1] * kk; g.fillStyle = sh[0]; g.fillText(l.s, x, y); });
        g.shadowBlur = 0; g.shadowColor = 'transparent'; g.fillStyle = Q.col; g.fillText(l.s, x, y);
      });
      else if (k === 'G') {   // der grosse weiche Schein als eine Ebene für den ganzen Text (nur wenn das CSS einen hat)
        if (!Q.big.length || !SH) { Q.G = 0; return; }
        var G = canvas(W + 2 * PAD, H + 2 * PAD, Math.min(D, 1.5)); G.x.textBaseline = 'alphabetic'; G.x.font = Q.f;
        Q.q.forEach(function (l) { Q.big.forEach(function (sh) { soft(G.x, l.s, l.x, l.y + l.by, sh[0], sh[1], G.c._dpr); }); });
        Q.G = G.c;
      }
      else if (k === 'B') Q.B = atlas(Q, SH ? Math.min(D, 1.5) : .3, 12, function (g, l, x, y, kk) { var pc = pearl(l); soft(g, l.s, x, y, pc, 4.5, kk); soft(g, l.s, x, y, pc, 4.5, kk); });
      else if (k === 'S') Q.S = atlas(Q, D, 12, function (g, l, x, y, kk) { var pc = pearl(l); g.shadowColor = pc; g.shadowBlur = .45 * l.em * kk; g.fillStyle = pc; g.fillText(l.s, x, y); g.shadowBlur = 0; g.shadowColor = 'transparent'; });
    }
    function blit(At, i, l, a, dy) {
      if (!At || a <= .004) return;   // noch nicht gemalt (kommt im nächsten Bild) oder unsichtbar
      var q = At.cells[i], k = At.k; X.globalAlpha = a > 1 ? 1 : a;
      X.drawImage(At.c, q[0] * k, q[1] * k, q[2] * k, q[3] * k, l.dx - At.pad, l.dy - At.pad + (dy || 0), q[2], q[3]);
    }
    function draw(now) {
      var Q = T, i, l, t, x, e, sh, cf, p, dy, cw = W + 2 * PAD, chh = H + 2 * PAD;
      if (!Q) return;
      X.globalAlpha = 1; X.clearRect(0, 0, cw, chh);
      if (!A) { paint(Q, 'G'); paint(Q, 'F'); if (Q.G) X.drawImage(Q.G, 0, 0, cw, chh); for (i = 0; i < Q.q.length; i++) blit(Q.F, i, Q.q[i], 1); X.globalAlpha = 1; return; }
      t = (now - A.t0) * SPEED;
      X.globalAlpha = 1 - sm(t / 200); if (X.globalAlpha > .004 && sn) X.drawImage(sn, 0, 0, sn._w, sn._h);   // der alte Text blendet als Ganzes rasch aus, ohne dunkle Unschärfe
      X.globalAlpha = sm((t - 600) / Math.max(1, A.dur - 600)); if (Q.G && X.globalAlpha > .004) X.drawImage(Q.G, 0, 0, cw, chh);
      // Weiche Übergänge (Hugo 27.11., 20:05): Keine Ebene blendet aus, bevor die nächste ganz da ist. Alle Kurven beginnen und enden sanft (sm).
      for (i = 0; i < Q.q.length; i++) {   // neuer Text: von unten aus der Unschärfe, Perlmutt, dann langsam in die Farbe der Schrift
        l = Q.q[i]; x = t - 60 - l.line * 70 - l.k * 18; if (x <= 0) continue;
        if (x >= 1300) { blit(Q.F, i, l, 1); continue; }
        p = Math.min(1, x / 480); e = 1 - Math.pow(1 - p, 3); sh = sm((x - 60) / 420); cf = sm((x - 380) / 900);
        dy = .35 * l.em * (1 - e);
        blit(Q.B, i, l, e * (1 - sm((x - 200) / 380)) * 1.2, dy);   // unscharf: bleibt, bis der scharfe Buchstabe da ist
        blit(Q.S, i, l, e * sh * (1 - sm((cf - .7) / .3)), dy);     // Perlmutt: liegt unter dem fertigen Buchstaben und geht erst ganz am Schluss
        blit(Q.F, i, l, sh * cf, dy);                                // die Farbe der Schrift legt sich langsam darüber: sie mischt sich, statt umzuspringen
      }
      X.globalAlpha = 1;
      if (t >= A.dur) { A = null; Q.need = null; ['B', 'S'].forEach(function (k) { if (Q[k]) { Q[k].c.width = 0; Q[k] = null; } }); draw(now); }   // fertig: Hilfsbilder freigeben, Ruhebild malen
    }
    function frame(now) {
      raf = 0; if (!A || !T) return;
      if (T.need && T.need.length) paint(T, T.need.shift());   // pro Bild eine Fassung: jede ist da, bevor sie gebraucht wird
      if (A.t0 < 0) A.t0 = now;   // die Uhr startet mit diesem Bild (nicht beim Auftrag: ein langes Bild liesse sonst den Anfang aus)
      draw(now);
      if (A) raf = requestAnimationFrame(frame);
    }
    function set(txt, anim) {
      txt = String(txt == null ? '' : txt);
      if (txt === now0 && T) return;
      var O = T, fx = anim && O && !reduce && W > 0, dur = 0;
      now0 = txt;
      if (fx) snap();   // vor allem anderen: So sieht es jetzt aus, das blendet gleich aus
      A = null; layText(txt); size(); T = measure(); free(O);
      if (!fx) { draw(0); return; }
      X.globalAlpha = 1; X.clearRect(0, 0, W + 2 * PAD, H + 2 * PAD); X.drawImage(sn, 0, 0, sn._w, sn._h);   // im Bild des Wechsels steht weiter der alte Text da
      T.need = ['B', 'S', 'F', 'G'];
      T.q.forEach(function (l) { dur = Math.max(dur, 60 + l.line * 70 + l.k * 18 + 1300); });
      A = { t0: -1, dur: dur };
      if (!raf) raf = requestAnimationFrame(frame);
    }
    function redraw() {   // neue Grösse oder Schrift fertig geladen: Text neu ausmessen und ruhig hinmalen
      if (now0 == null) return;
      A = null; free(T); T = null; size(); T = measure(); draw(0);
    }
    if (window.ResizeObserver) new ResizeObserver(function () { if (host.clientWidth !== W || host.clientHeight !== H) redraw(); }).observe(host);
    else window.addEventListener('resize', redraw);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { if (!A) redraw(); });   // vorher stünde der Text in der Ersatzschrift auf der Zeichenfläche
    return { set: set, redraw: redraw, el: cv };
  };
})();

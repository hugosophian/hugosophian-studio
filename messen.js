/* MESS-ANZEIGE für die Projektseiten von hugosophian.studio  (Hugo 3.12.2026: «nicht raten»)
   Lädt nur, wenn ?messen in der Adresse steht (Website-Head, Block «MESSEN»). Ohne ?messen wird diese Datei nie geholt.
   Die Galerie schreibt dann in window.pgM mit, je Zeile [Zeit in ms seit Seitenstart, Ereignis, Kachel oder Wert]:
     init, layout  Galerie gestartet / angeordnet
     mini          die kleine Version ist da und liegt als Hintergrund in der Kachel (Kachel -1 = Titelbild)
     req, done     scharfes Foto ist an der Reihe (bekommt seine Adresse) / Anfrage fertig. Kachel -1 = Titelbild, -2 = Cover «More Projects»
     load          Foto fertig geladen
     dec           Foto im Hintergrund ausgepackt
     pre           Foto beim Näherkommen noch einmal ausgepackt (4. Wert: Dauer in ms; Kachel -1 = Titelbild)
     show          Foto gezeigt
     in / out      Kachel im Bild / wieder draussen (so sieht es der Scroll-Code)
     gap           das Gerät hing: Abstand zwischen zwei Bildern in ms (über 50)
     err           die kleinere Version fehlte, das Original lädt
   Dazu misst diese Datei selbst und unabhängig: wann der Browser eine Kachel im Bild meldet, wie schnell gescrollt wird,
   wann welches Foto aus dem Netz kam.
   Oben steht der Stand live (für Bildschirmaufnahmen). Antippen öffnet den Bericht mit «Kopieren». */
(function () {
  'use strict';
  var M = window.pgM;
  if (!M || window.pgMessen) return;
  window.pgMessen = 1;

  var sec = function (ms) { return (ms / 1000).toFixed(2); };
  var pad = function (v, n) { v = String(v); while (v.length < n) v = ' ' + v; return v; };

  // Zeiten, in denen die Seite nicht sichtbar war (dann hängt nichts, der Browser pausiert nur)
  var hidden = [], hid0 = document.hidden ? 0 : -1;
  document.addEventListener('visibilitychange', function () {
    var n = performance.now();
    if (document.hidden) hid0 = n; else if (hid0 >= 0) { hidden.push([hid0, n]); hid0 = -1; }
  });
  function wasHidden(t, d) { for (var i = 0; i < hidden.length; i++) if (t - d < hidden[i][1] + 300 && t > hidden[i][0]) return true; return hid0 >= 0; }

  // Scroll-Verlauf (höchstens alle 40 ms ein Punkt)
  var path = [];
  window.addEventListener('scroll', function () {
    var n = performance.now();
    if (!path.length || n - path[path.length - 1][0] > 40) path.push([n, window.pageYOffset]);
  }, { passive: true });
  function speed(t) {   // px pro Sekunde rund um den Zeitpunkt t
    var a = null, b = null;
    for (var i = 0; i < path.length; i++) { if (path[i][0] <= t - 60) a = path[i]; if (path[i][0] >= t + 60 && !b) b = path[i]; }
    if (!a) a = path[0]; if (!b) b = path[path.length - 1];
    return a && b && b[0] > a[0] ? Math.round((b[1] - a[1]) / (b[0] - a[0]) * 1000) : 0;
  }

  // Zweite Messung «im Bild»: der Browser meldet es selbst (unabhängig vom Scroll-Code der Galerie)
  var tiles = [], ioIn = [], heroIn = [], heroLoad = -1, psIn = -1, watching = false;
  function watch() {
    if (watching) return;
    var list = document.querySelector('[data-pg] .pg-list.is-placed');
    if (!list || !window.IntersectionObserver) return;
    watching = true;
    tiles = [].slice.call(list.querySelectorAll(':scope > .pg-item'));
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting) return;
        var k = tiles.indexOf(e.target);
        if (k >= 0) (ioIn[k] = ioIn[k] || []).push(e.time); else heroIn.push(e.time);
      });
    });
    tiles.forEach(function (t) { io.observe(t); });
    var hero = document.querySelector('[data-pg] .pg-hero-media'), hi = document.querySelector('[data-pg] .pg-hero-img');
    var ps = document.querySelector('[data-ps]');
    if (ps) new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting && psIn < 0) psIn = e.time; }); }).observe(ps);
    if (hero) io.observe(hero);
    if (hi) { if (hi.complete && hi.naturalWidth) heroLoad = 0; else hi.addEventListener('load', function () { heroLoad = performance.now(); }); }
  }

  function label(k) {   // Nummer, wie sie unter der Kachel steht
    var c = tiles[k] && tiles[k].querySelector('.pg-count');
    return c ? c.textContent.trim().slice(0, 2) : 'V' + (k + 1);
  }

  function collect() {
    var T = [], gaps = [], misc = { err: [], cov: {} };
    M.forEach(function (e) {
      var t = e[0], a = e[1], k = e[2];
      if (a === 'gap') { if (!wasHidden(t, k)) gaps.push([t, k]); return; }
      if (a === 'init' || a === 'layout') { if (!(a in misc)) misc[a] = t; return; }
      if (a === 'err') { misc.err.push([t, String(k).slice(-28)]); return; }
      if (a === 'pre' && k < 0) { misc.pre = (misc.pre || 0) + 1; misc.preMax = Math.max(misc.preMax || 0, e[3]); return; }
      if (k === -2) { (misc.cov[a] = misc.cov[a] || []).push(t); return; }
      var o = T[k] || (T[k] = { ins: [] });
      if (a === 'pre') { o.pre = (o.pre || 0) + 1; o.preMax = Math.max(o.preMax || 0, e[3]); return; }
      if (a === 'in') o.ins.push(t); else if (a !== 'out' && !(a in o)) o[a] = t;
    });
    return { T: T, gaps: gaps, misc: misc };
  }
  function firstIn(o, k) {   // früheste Meldung «im Bild»
    var a = o && o.ins.length ? o.ins[0] : 1e12, b = ioIn[k] && ioIn[k].length ? ioIn[k][0] : 1e12, m = Math.min(a, b);
    return m < 1e12 ? m : -1;
  }
  function nearGap(gaps, t) {   // grösster Hänger im Umkreis von 0,6 s
    var best = 0;
    gaps.forEach(function (g) { if (g[0] > t - 600 && g[0] - g[1] < t + 600 && g[1] > best) best = g[1]; });
    return best;
  }

  function bericht() {
    var d = collect(), L = [], n = tiles.length, late = 0, i;
    var hi = document.querySelector('[data-pg] .pg-hero-img');
    L.push('MESSUNG ' + location.host + location.pathname + ' · ' + new Date().toLocaleString('de-CH'));
    L.push('Gerät: ' + window.innerWidth + '×' + window.innerHeight + ' @' + (window.devicePixelRatio || 1) + ' · ' + (navigator.userAgent.match(/(CriOS|Version|Chrome|Firefox)\/[\d.]+/) || [''])[0] + ' · ' + (navigator.userAgent.match(/(iPhone OS|Mac OS X|Android) [\d_.]+/) || [''])[0]);
    L.push('Gemessen bis ' + sec(performance.now()) + ' s nach Seitenstart. Zeiten in Sekunden seit Seitenstart.');
    L.push('Galerie: gestartet ' + (d.misc.init != null ? sec(d.misc.init) : '–') + ' · angeordnet ' + (d.misc.layout != null ? sec(d.misc.layout) : '–') + ' · Kacheln ' + n);
    var h = d.T[-1] || {}, hl = h.load != null ? h.load : heroLoad > 0 ? heroLoad : -1, hin = heroIn.length ? heroIn[0] : -1;
    L.push('Titelbild: klein ' + (h.mini != null ? sec(h.mini) : '–') + ' · an der Reihe ' + (h.req != null ? sec(h.req) : '–') + ' · scharf geladen ' + (hl >= 0 ? sec(hl) : heroLoad === 0 ? 'beim Start schon da' : 'NOCH NICHT') +
      (hl >= 0 && hin >= 0 ? (hl > hin + 30 ? ' · Wartezeit ' + sec(hl - hin) + ' s' : ' · ohne Wartezeit') : '') + ' · im Bild ' + (heroIn.length ? heroIn.map(sec).join(', ') : '–') + (hi ? ' · ' + hi.naturalWidth + '×' + hi.naturalHeight : '') + (d.misc.pre ? ' · erneut ausgepackt ' + d.misc.pre + '× (längstes ' + d.misc.preMax + ' ms)' : ''));
    L.push('');
    L.push('Kachel   klein   Reihe  geladen  ausgep.  gezeigt  im Bild  Urteil                     Tempo px/s  Hänger nah  erneut ausgep.  Foto');
    var soft = 0, sharp = 0;
    for (i = 0; i < n; i++) {
      var o = d.T[i] || { ins: [] }, im = tiles[i].querySelector('.pg-img'), tin = firstIn(o, i), verdict = '', g = 0;
      if (!im) { L.push(pad(label(i), 4) + '    (Video)' + (tin >= 0 ? '                    ' + pad(sec(tin), 7) : '')); continue; }
      if (tin < 0) verdict = 'noch nie im Bild';
      else if (o.show != null && o.show <= tin + 30) { verdict = 'scharf ' + sec(tin - o.show) + ' s vorher'; sharp++; }
      else if (o.mini != null && o.mini <= tin + 30) { verdict = 'klein da, scharf ' + (o.show != null ? 'nach ' + sec(o.show - tin) + ' s' : 'fehlt noch'); soft++; }
      else { var first = Math.min(o.mini != null ? o.mini : 1e12, o.show != null ? o.show : 1e12); verdict = first < 1e12 ? 'LEER für ' + sec(first - tin) + ' s' : 'LEER, nichts da'; late++; }
      if (tin >= 0) g = nearGap(d.gaps, tin);
      L.push(pad(label(i), 4) + '  ' + pad(o.mini != null ? sec(o.mini) : '–', 7) + '  ' + pad(o.req != null ? sec(o.req) : '–', 7) + '  ' + pad(o.load != null ? sec(o.load) : '–', 7) + '  ' + pad(o.dec != null ? sec(o.dec) : '–', 7) + '  ' + pad(o.show != null ? sec(o.show) : '–', 7) + '  ' + pad(tin >= 0 ? sec(tin) : '–', 7) + '  ' +
        (verdict + '                           ').slice(0, 27) + pad(tin >= 0 ? speed(tin) : '', 10) + '  ' + pad(g ? g + ' ms' : '', 10) + '  ' + pad(o.pre ? o.pre + '× ' + o.preMax + ' ms' : '', 14) + '  ' + im.naturalWidth + '×' + im.naturalHeight + (/-p-\d+\./.test(im.currentSrc || '') ? '' : ' Original'));
    }
    L.push('');
    var ord = [];
    for (i = 0; i < n; i++) if (d.T[i] && d.T[i].load != null) ord.push([d.T[i].load, i]);
    ord.sort(function (a, b) { return a[0] - b[0]; });
    var inOrder = true; for (i = 1; i < ord.length; i++) if (ord[i][1] < ord[i - 1][1] - 1) inOrder = false;   // Nachbarn dürfen tauschen (zwei laden gleichzeitig)
    L.push('Fertig geladen in dieser Reihenfolge: ' + ord.map(function (x) { return label(x[1]); }).join(' ') + (ord.length ? inOrder ? '  → der Reihe nach' : '  → NICHT der Reihe nach' : ''));
    var cv = d.misc.cov, nc = document.querySelectorAll('[data-ps] .ps-img').length;
    if (nc) {
      var cd = (cv.done || []), cr = (cv.req || []), lastDone = cd.length ? Math.max.apply(null, cd) : -1;
      L.push('More Projects: ' + nc + ' Cover · an der Reihe ' + (cr.length ? sec(Math.min.apply(null, cr)) + '–' + sec(Math.max.apply(null, cr)) : '–') + ' · fertig ' + cd.length + ' von ' + nc + (cd.length ? ' (' + sec(Math.min.apply(null, cd)) + '–' + sec(lastDone) + ')' : '') +
        ' · im Bild ' + (psIn >= 0 ? sec(psIn) + (cd.length >= nc ? (lastDone > psIn + 30 ? ' · ZU SPÄT um ' + sec(lastDone - psIn) + ' s' : ' · rechtzeitig') : ' · NOCH NICHT ALLE FERTIG') : '–'));
    }
    L.push('Beim Hereinkommen scharf: ' + sharp + ' · erst klein, dann scharf: ' + soft + ' · leer: ' + late + ' (von ' + n + ' Kacheln)');
    var big = d.gaps.slice().sort(function (a, b) { return b[1] - a[1]; });
    L.push('Hänger (Abstand zwischen zwei Bildern über 50 ms): ' + d.gaps.length + (big.length ? ' · längster ' + big[0][1] + ' ms' : '') + ' · Summe ' + d.gaps.reduce(function (s, g) { return s + g[1]; }, 0) + ' ms');
    d.gaps.forEach(function (g) { if (g[1] >= 80) L.push('  ' + pad(sec(g[0] - g[1]), 7) + '–' + sec(g[0]) + '  ' + pad(g[1], 5) + ' ms'); });
    if (d.misc.err.length) { L.push(''); L.push('Kleinere Version fehlte (Original lädt): ' + d.misc.err.length); d.misc.err.forEach(function (e) { L.push('  ' + sec(e[0]) + '  …' + e[1]); }); }
    L.push('');
    L.push('Fotos aus dem Netz (Beginn–Ende, Grösse wenn bekannt):');
    var res = performance.getEntriesByType ? performance.getEntriesByType('resource') : [];
    for (i = 0; i < n; i++) {
      var img = tiles[i].querySelector('.pg-img'), src = img && img.currentSrc, r = null;
      if (!src) continue;
      for (var j = 0; j < res.length; j++) if (res[j].name === src && (!r || res[j].duration > r.duration)) r = res[j];
      L.push(pad(label(i), 4) + '  ' + (r ? pad(sec(r.startTime), 7) + '–' + sec(r.responseEnd) + (r.duration < 5 ? '  (aus dem Speicher)' : '') + (r.transferSize ? '  ' + Math.round(r.transferSize / 1000) + ' kB' : '') : '   (keine Angabe)'));
    }
    L.push('');
    L.push('Scroll-Verlauf (Zeit: Position in px), ein Punkt je 0,25 s:');
    var row = [], lastT = -1e9;
    path.forEach(function (p) { if (p[0] - lastT >= 250) { row.push(sec(p[0]) + ':' + Math.round(p[1])); lastT = p[0]; } });
    L.push(row.join('  '));
    return L.join('\n');
  }
  window.pgBericht = bericht;

  // ---------- Anzeige ----------
  var bar, sheet;
  function live() {
    watch();
    if (!bar) return;
    var d = collect(), n = 0, l = 0, de = 0, sh = 0, lastK = -1, lastT = -1, i;
    for (i = 0; i < tiles.length; i++) {
      if (!tiles[i].querySelector('.pg-img')) continue;
      n++; var o = d.T[i] || { ins: [] };
      if (o.load != null) l++; if (o.dec != null) de++; if (o.show != null) sh++;
      var ins = (o.ins || []).concat(ioIn[i] || []);
      for (var j = 0; j < ins.length; j++) if (ins[j] > lastT) { lastT = ins[j]; lastK = i; }
    }
    var big = 0, bigT = 0;
    d.gaps.forEach(function (g) { if (g[1] > big) { big = g[1]; bigT = g[0]; } });
    var t3 = 'antippen = Bericht';
    if (lastK >= 0) {
      var q = d.T[lastK] || {}, ok = q.show != null && q.show <= lastT + 30;
      t3 = 'zuletzt im Bild: Kachel ' + label(lastK) + ' (' + sec(lastT) + ') – ' + (ok ? 'scharf seit ' + sec(lastT - q.show) + ' s' : q.mini != null && q.mini <= lastT + 30 ? '<b style="color:#ffd15e">klein da, scharf ' + (q.show != null ? 'nach ' + sec(q.show - lastT) + ' s' : 'fehlt noch') + '</b>' : '<b style="color:#ff6b5e">LEER</b>');
    }
    bar.innerHTML = 'MESSEN ' + sec(performance.now()) + ' s · Fotos ' + l + '/' + n + ' geladen · ' + de + ' ausgepackt · ' + sh + ' gezeigt\n' +
      'Hänger ' + d.gaps.length + (big ? ' · längster ' + big + ' ms bei ' + sec(bigT) : '') + '\n' + t3;
  }
  function open() {
    if (sheet) { sheet.remove(); sheet = null; return; }
    var text = bericht();
    sheet = document.createElement('div');
    sheet.style.cssText = 'position:fixed;inset:0;z-index:2147483647;background:#111;color:#fff;overflow:auto;-webkit-overflow-scrolling:touch;padding:12px;font:11px/1.4 ui-monospace,Menlo,monospace;-webkit-text-size-adjust:none';
    var mk = function (t, fn) { var b = document.createElement('button'); b.textContent = t; b.style.cssText = 'font:600 15px system-ui;padding:10px 16px;margin:0 10px 12px 0;border:0;border-radius:8px;background:#fff;color:#111'; b.addEventListener('click', fn); return b; };
    var pre = document.createElement('textarea');
    pre.value = text; pre.readOnly = true;
    pre.style.cssText = 'display:block;width:100%;height:78vh;background:#111;color:#fff;border:1px solid #444;font:inherit;white-space:pre;overflow:auto;padding:8px;box-sizing:border-box';
    var copy = mk('Bericht kopieren', function () {
      var done = function () { copy.textContent = 'Kopiert ✓'; };
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(done, function () { pre.focus(); pre.select(); });
      else { pre.focus(); pre.select(); try { document.execCommand('copy'); done(); } catch (e) {} }
    });
    sheet.appendChild(copy); sheet.appendChild(mk('Schliessen', open)); sheet.appendChild(pre);
    document.body.appendChild(sheet);
  }
  function start() {
    bar = document.createElement('div');
    bar.style.cssText = 'position:fixed;left:0;right:0;top:0;z-index:2147483646;background:rgba(0,0,0,.8);color:#fff;font:11px/1.35 ui-monospace,Menlo,monospace;padding:4px 8px;white-space:pre-wrap;-webkit-text-size-adjust:none;cursor:pointer';
    bar.addEventListener('click', open);
    document.body.appendChild(bar);
    live(); setInterval(live, 250);
  }
  if (document.body) start(); else document.addEventListener('DOMContentLoaded', start);
})();

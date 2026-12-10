/* PROJEKTSEITE  ·  hugosophian.studio  ·  lädt nur auf Seiten mit einer pg-section [data-pg] oder ps-section [data-ps]
   Bis 3.12.2026 stand dieser Code auf jeder Seite: die Projekt-Galerie im Website-Head, «More Projects» im Website-Footer
   (zusammen rund 54 000 Zeichen). Seit dem Aufräum-Plan Schritt 5 lädt ihn der Website-Head von hier, mit Prüfsumme und
   Ersatzquelle (Block «PROJEKTSEITE LADEN»). Im Head bleibt, was schon laufen muss, während die Seite gelesen wird: kleinere
   Fotos, klein zuerst, die Reihenfolge der scharfen Fotos, das Vorladen aus der Galerie. Von dort kommt hier window.pgK.

   Teil 1  PROJEKT-GALERIE [data-pg]
     Inhalt: CMS „Creator Projects“: Titelbild, Überschrift, Beschreibung, Galerie, Galerie Teil 2, Videos (YouTube-Links, einer pro Zeile).
     Aussehen (Schrift, Farben, Titelbild, Ränder, Schatten, Nummer): pg-Klassen im Designer.
     Hier steht nur, was Webflow nicht kann:
       – Anordnung: pro Projekt eine eigene, immer gleiche Collage (Querformate grösser, Hochformate kleiner, Reihenfolge wie im CMS);
         die Bilder überdecken sich nie
       – Schatten je nach Tiefe
       – Nummer unter jedem Bild (wie in der Lightbox)
       – Lightbox mit allen Bildern des Projekts, startet beim angeklickten Bild
     Werte zum Anpassen stehen unten in PG.
     Parallax (Bilder, Titelbild, Schatten und Bild im Rahmen bewegen sich beim Scrollen) ist seit 2.12.2026 aus und seit 3.12.2026
     entfernt (Hugo: «Parallax ist weg»). Der Stand mit Parallax liegt im Repo: archiv/website-head-2026-12-03-galerie-karten.html.

   Teil 2  PROJEKT-SLIDER «More Projects» [data-ps]  (Beschreibung steht im Website-Footer beim Stil-Block) */
(window.hs = window.hs || { m: {}, modul: function (n, f) { this.m[n] = f; } }).modul('projekt', function (S, wurzel, KX) {
  // MODUL «projekt» (seit dem Umbau auf Barba.js, 5.12.2026): startet für jede Projektseite, die geladen oder vom Unterbau eingesetzt wird
  // (kern.js). S = Lebenszyklus der Seite, wurzel = Element «Seite», KX = woher man kommt ({ von, art, flug, zurueck, roll }).
  // Zeitgeber, Bild-Schleifen und Beobachter dieser Seite laufen über den Lebenszyklus S des Unterbaus (kern.js, Teil 10): Wird die Seite
  // verlassen, enden sie von selbst; liegt sie im Hintergrund, ruhen sie. Darum heissen sie hier wie die des Browsers, sind aber die von S.
  var setTimeout = S.zeit, clearTimeout = S.zeitAus, setInterval = S.takt, clearInterval = S.taktAus, requestAnimationFrame = S.bild, cancelAnimationFrame = S.bildAus,
      MutationObserver = S.Beobachter.Mutation, ResizeObserver = S.Beobachter.Resize, IntersectionObserver = S.Beobachter.Intersection;

  // Ankunft mit Bildflug aus der Galerie: Das Titelbild steht sofort (Klasse pg-flug, Stil im Website-Head). Das hereingeflogene Bild hat
  // der Website-Head schon in den Kasten gelegt (pgK.flug). «bereit» meldet dem Unterbau, wann es gemalt werden kann: so lange bleibt die
  // Galerie mit dem gelandeten Bild stehen (Hugo 5.12.2026: «nie leer ankommen»).
  var flug = window.pgK && window.pgK.flug, bereit = null;
  if (window.pgK) window.pgK.flug = null;
  if (KX.flug && flug) {
    document.documentElement.classList.add('pg-flug');
    bereit = new Promise(function (ok) { var i = new Image(); i.src = flug.u; (i.decode ? i.decode() : Promise.reject()).then(ok, ok); });
  }

  // «More Projects» auf den Alchemist-Projektseiten: nur die genannten Projekte, Links bleiben im selben Ordner (bis 5.12.2026 im Seiten-Footer)
  (function () {
    var folder = location.pathname.replace(/[^/]*\/?$/, '');
    [].forEach.call(wurzel.querySelectorAll('[data-ps][data-ps-projects]'), function (root) {
      var only = root.getAttribute('data-ps-projects').split(',').map(function (x) { return x.trim().toLowerCase(); }).filter(Boolean);
      [].forEach.call(root.querySelectorAll('.ps-track > *'), function (it) {
        var im = it.querySelector('img'), l = it.querySelector('a[href]');
        var nm = im ? (im.getAttribute('alt') || '').trim().toLowerCase() : '';
        if (only.indexOf(nm) === -1) { it.remove(); return; }
        if (l) l.setAttribute('href', folder + l.pathname.replace(/\/$/, '').split('/').pop());
      });
    });
  })();

  // Schliessen-Knopf (#close-btn): zurück zur vorherigen Seite, aber nur wenn sie von dieser Website kommt (Audit 25.11.2026: vorher ging es
  // auch zurück zu Google oder Instagram). Sonst zur Galerie des Bereichs. Bis 5.12.2026 im Seiten-Footer jeder Projektseite, in zwei
  // Fassungen: Die Alchemist-Projekte gehen ohne Vorgänger zur Startseite und nehmen jeden Vorgänger (so war es dort).
  (function () {
    var b = wurzel.querySelector('#close-btn') || document.getElementById('close-btn');
    if (!b) return;
    b.addEventListener('click', function (e) {
      e.preventDefault();
      var p = location.pathname, alch = p.indexOf('/alchemist-projects/') === 0, own = !!KX.von;
      if (!own) { try { own = alch ? !!document.referrer : new URL(document.referrer).origin === location.origin; } catch (er) {} }
      if (own && history.length > 1) { history.back(); return; }
      S.geh(alch ? '/studio' : p.indexOf('/creator-projects/') === 0 ? '/creator' : p.indexOf('/singer-projects/') === 0 ? '/singer' : p.indexOf('/model/') === 0 ? '/model-2027' : '/studio');   // Studio seit 10.12.2026 unter /studio
    });
  })();

  (function () {
    var K = window.pgK;   // kommt aus dem Website-Head; fehlt er, bleibt die Seite, wie Webflow sie liefert
    if (!K) return;
    var PG = {
      // Anordnung (Breiten = Anteil der Galeriebreite, Zahl dahinter = wie oft sie vorkommt)
      desktop: { gap: 3, side: 2.5,                       // sichtbarer Abstand untereinander / nebeneinander in vw
        wide:   [[1, 2], [.8, 3], [.64, 2], [.5, 2], [.44, 1]], // Querformate: gross
        square: [[.66, 2], [.54, 2], [.44, 1]],
        tall:   [[.56, 2], [.46, 3], [.38, 2], [.31, 1]], // Hochformate: kleiner
        speed: [.03, .15],                                // Tiefe: hinterstes bis vorderstes Bild (früher zugleich das Parallax-Tempo)
        shadowBlur: [.5, 2.6], shadowDrop: [.4, 2.4] },   // Schatten hinten / vorne (in vw)
      mobile: { gap: 6, side: 3.5,
        wide:   [[1, 3], [.86, 2], [.72, 2], [.6, 1]],
        square: [[.8, 2], [.66, 2], [.52, 1]],
        tall:   [[.72, 2], [.6, 3], [.47, 3], [.44, 1]],
        speed: [.02, .12],
        shadowBlur: [1.2, 5], shadowDrop: [.8, 4.5] },
      overlap: 0,         // Bilder dürfen sich höchstens so viel der kleineren Bildhöhe überdecken (0 = nie)
      overlapMid: 0,      // dasselbe in der Bildschirmmitte (±20 %)
      extraGap: [.35, 2], // so oft bekommt ein Bild extra Abstand, und bis zu so viel mal den normalen Abstand
      shadowOpacity: [.24, .16], // Deckkraft des Schattens hinten / vorne
      shadowGrow: .06,    // Schatten vorne so viel grösser als das Bild
      maxH: .86,          // Desktop: ein Bild ist höchstens so hoch wie dieser Anteil des Bildschirms
      wideFrom: 1.15,     // ab diesem Seitenverhältnis (Breite / Höhe) Querformat
      tallTo: .87,        // bis zu diesem Seitenverhältnis Hochformat
      draw: [2.5, 1.5],   // so viele Bildschirmhöhen voraus / zurück (in Scroll-Richtung gesehen) wird ein Foto schon ausgepackt
      swipePx: 60         // Lightbox: so weit wischen, dann nächstes Bild
    };
    var MOBILE = window.matchMedia('(max-width: 767px)');
    var M = K.M, mark = K.mark, hold = K.hold, queue = K.queue, pump = K.pump, away = K.away, shape = K.shape;
    // Foto im Voraus auspacken, damit es fertig ist, wenn es in den Bildschirm kommt
    function prime(im, k) {
      if (!im.decode || !im.complete || !im.naturalWidth) return;
      var t = M && performance.now();
      im.decode().then(function () { if (M) M.push([performance.now(), 'pre', k, Math.round(performance.now() - t)]); }, function () {});
    }

    function seeded(str) {
      var h = 2166136261;
      for (var i = 0; i < str.length; i++) { h ^= str.charCodeAt(i); h = Math.imul(h, 16777619); }
      return function () {
        h = (h + 0x6D2B79F5) | 0;
        var t = Math.imul(h ^ (h >>> 15), 1 | h);
        t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
        return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
      };
    }
    function pick(opts, rnd) {
      var sum = 0, i; for (i = 0; i < opts.length; i++) sum += opts[i][1];
      var p = rnd() * sum; for (i = 0; i < opts.length; i++) { p -= opts[i][1]; if (p < 0) return opts[i][0]; }
      return opts[opts.length - 1][0];
    }
    // YouTube-Link → Video-Kachel (Shorts hochkant, sonst 16:9)
    function videoItem(url) {
      var m = url.match(/(?:youtu\.be\/|v=|embed\/|shorts\/|live\/)([\w-]{11})/);
      if (!m) return null;
      var it = document.createElement('div'); it.className = 'pg-item is-video';
      var f = document.createElement('div'); f.className = 'pg-frame is-video';
      var ifr = document.createElement('iframe');
      ifr.src = 'https://www.youtube-nocookie.com/embed/' + m[1] + '?rel=0&playsinline=1';
      ifr.title = 'Video'; ifr.loading = 'lazy';
      ifr.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen'; ifr.allowFullscreen = true;
      f.appendChild(ifr); it.appendChild(f);
      return { id: m[1], el: it, frame: f, ratio: /shorts\//.test(url) ? 9 / 16 : 16 / 9 };
    }

    function init(root) {
      if (root.__pg) return; root.__pg = true;
      mark('init', -1);
      var reduce = window.matchMedia('(prefers-reduced-motion: reduce)');
      var slug = location.pathname.replace(/\/$/, '').split('/').pop() || 'pg';
      var clamp = function (v, a, b) { return Math.max(a, Math.min(b, v)); };
      var pad = function (v) { return (v < 10 ? '0' : '') + v; };

      // ---------- Titelbild ----------
      var heroImg = root.querySelector('.pg-hero-img');
      var heroMedia = root.querySelector('.pg-hero-media');
      if (heroImg) {
        heroImg.loading = 'eager';
        heroImg.setAttribute('fetchpriority', 'high');
        heroImg.sizes = '(max-width: 767px) 100vw, 34vw';
        if (heroImg.complete && heroImg.naturalWidth) { heroImg.classList.add('is-loaded'); mark('load', -1); }
        else heroImg.addEventListener('load', function () { heroImg.classList.add('is-loaded'); mark('load', -1); });
      }
      requestAnimationFrame(function () { requestAnimationFrame(function () { root.classList.add('is-in'); }); });

      // ---------- Galerie: Videos + beide Bilderlisten zu einer Folge ----------
      var lists = [].slice.call(root.querySelectorAll('.pg-list'));
      var list = lists[0];
      if (!list) return;
      var items = [], frames = [], imgs = [], kinds = [], seen = {};
      function addVideo(u) {
        var v = u && videoItem(u);
        if (!v || seen[v.id]) return; seen[v.id] = 1;
        items.push(v.el); frames.push(v.frame); imgs.push(null); kinds.push(v.ratio);
      }
      var vt = root.querySelector('[data-pg-videos]');
      (vt ? vt.textContent : '').split(/[\s,]+/).forEach(addVideo);
      // altes Einzel-Video (Feld „Video“) kommt ebenfalls in die Collage
      [].forEach.call(root.querySelectorAll('.pg-video'), function (v) {
        var f = v.querySelector('iframe');
        if (f) { try { addVideo(decodeURIComponent(f.src)); } catch (e) { addVideo(f.src); } }
        v.remove();
      });
      lists.forEach(function (l) {
        [].slice.call(l.querySelectorAll('.pg-item')).forEach(function (it) {
          var im = it.querySelector('.pg-img[data-full], .pg-img[src]');
          if (!im) { it.remove(); return; }
          if (!im.hasAttribute('data-full')) hold(im);
          items.push(it); frames.push(it.querySelector('.pg-frame')); imgs.push(im); kinds.push(0);
          var k = imgs.length - 1;
          im.removeAttribute('loading');
          im.decoding = 'sync';   // sync: die Kachel wird mit ihrem Foto zusammen gezeichnet, nie erst leer
          im.addEventListener('load', function () { mark('load', k); reveal(k); });   // erst im Hintergrund auspacken, dann zeigen
          queue(im, im.getAttribute('data-full'), k, function () { return far(k); });   // siehe «REIHENFOLGE DER SCHARFEN FOTOS»
        });
      });
      setTimeout(function () {   // Cover einreihen. Erst nach dem Start von «More Projects», das die Cover der anderen Bereiche entfernt.
        var ps = document.querySelector('[data-ps]');
        [].forEach.call(document.querySelectorAll('[data-ps] .ps-img'), function (im) {
          queue(im, '', -2, function () { return away(ps.getBoundingClientRect()) + .995; });
        });
      }, 0);
      items.forEach(function (it) { list.appendChild(it); });
      lists.slice(1).forEach(function (l) { (l.closest('.w-dyn-list') || l).remove(); });
      var wrap = list.closest('.w-dyn-list'); if (wrap) { var e = wrap.querySelector('.w-dyn-empty'); if (e) e.remove(); }
      if (!items.length) { (wrap || list).remove(); }
      list.classList.remove('w-dyn-hide');            // Webflow versteckt die Liste, wenn ein Projekt nur Videos hat
      list.classList.add('is-pending');

      // Schatten und Nummer pro Kachel (Aussehen: Klassen pg-shadow und pg-count im Designer)
      var total = (heroImg ? 1 : 0) + imgs.filter(Boolean).length, no = heroImg ? 1 : 0;
      var shadows = items.map(function (it, k) {
        var s = document.createElement('div'); s.className = 'pg-shadow'; s.setAttribute('aria-hidden', 'true');
        it.insertBefore(s, it.firstChild);
        if (imgs[k]) {
          var c = document.createElement('div'); c.className = 'pg-count';
          c.textContent = pad(++no) + ' / ' + pad(total);
          it.appendChild(c);
        }
        return s;
      });

      // ---------- Anordnung: Collage, pro Projekt fest ----------
      var ratios = [], R = [], above = [], order = [], ready = false, laidW = 0, laidH = 0, P = PG.desktop;
      function layout() {
        var mob = MOBILE.matches; P = mob ? PG.mobile : PG.desktop;
        var W = list.clientWidth, vw = window.innerWidth / 100, vh = window.innerHeight;
        if (!W) return;
        laidW = window.innerWidth; laidH = vh;
        var rnd = seeded(slug + (mob ? '-m' : '-d'));
        var g = P.gap * vw, hg = P.side * vw, last = {}, lo = P.speed[0], span = P.speed[1] - P.speed[0];
        var cnt = list.querySelector('.pg-count'), lh = 0;
        if (cnt) { var cs = getComputedStyle(cnt); lh = cnt.offsetHeight + parseFloat(cs.marginTop || 0); }
        R = [];
        items.forEach(function (it, k) {
          var ar = ratios[k] || 0.8;
          var kind = ar >= PG.wideFrom ? 'wide' : ar <= PG.tallTo ? 'tall' : 'square';
          var opts = P[kind].filter(function (o) { return o[0] !== last[kind]; });
          var f = pick(opts.length ? opts : P[kind], rnd); last[kind] = f;
          var w = f * W, fh = w / ar;
          if (!mob && fh > PG.maxH * vh) { fh = PG.maxH * vh; w = fh * ar; }
          var h = fh + (imgs[k] ? lh : 0);
          var prev = R[k - 1], best = null;
          [0, W - w, (W - w) / 2, rnd() * (W - w), rnd() * (W - w)].forEach(function (x) {
            var y = prev ? prev.y + Math.max(prev.h * 0.18, g) : 0;
            R.forEach(function (p) { if (x < p.x + p.w + hg && x + w > p.x - hg) y = Math.max(y, p.y + p.h + g); });
            var score = y + rnd() * g * 1.5;
            if (prev && Math.abs(x - prev.x) < W * 0.06 && Math.abs(w - prev.w) < W * 0.1) score += g * 3;
            if (prev && W - w > 1 && W - prev.w > 1 && Math.abs(x / (W - w) - prev.x / (W - prev.w)) < 0.3) score += g;
            if (!best || score < best.s) best = { x: x, y: y, s: score };
          });
          if (k && rnd() < PG.extraGap[0]) best.y += rnd() * g * PG.extraGap[1];
          // Tiefe pro Bild, deutlich anders als das Bild davor (früher zugleich das Parallax-Tempo): daraus kommen Schatten und wer vorne liegt
          var s = lo + rnd() * span;
          if (prev && Math.abs(s - prev.s) < span * 0.18) s = lo + ((s - lo + span * 0.5) % span);
          R.push({ x: best.x, y: best.y, w: w, h: h, fh: fh, s: s });
        });
        // wer liegt über wem (gleiche Spalte) – fürs Überholen
        order = R.map(function (r, k) { return k; }).sort(function (a, b) { return R[a].y - R[b].y; });
        above = R.map(function (r, k) {
          var a = [];
          R.forEach(function (p, j) { if (j !== k && r.x < p.x + p.w && r.x + r.w > p.x && p.y + p.h <= r.y + 1) a.push(j); });
          return a;
        });
        var top0 = 1e9, bottom = 0;
        R.forEach(function (r) { top0 = Math.min(top0, r.y); });
        R.forEach(function (r) { r.y -= top0; bottom = Math.max(bottom, r.y + r.h); });
        // Tiefe so wählen, als würden sich die Bilder beim Scrollen noch bewegen (Parallax, seit 2.12.2026 aus, seit 3.12.2026 entfernt):
        // genau diese Rechnung hat jede Collage so angeordnet, wie sie heute ist. Darum bleibt sie, obwohl nichts mehr wandert.
        var lim = 1.2 * vh, steps = 24;
        function tooMuch(k, s) {
          var r = R[k];
          for (var a = 0; a < above[k].length; a++) {
            var p = R[above[k][a]], dc = (r.y + r.fh / 2) - (p.y + p.fh / 2), m = Math.min(p.fh, r.fh);
            for (var i = 0; i <= steps; i++) {
              var cp = -lim - p.fh / 2 + i * (2 * lim + p.fh) / steps, cr = cp + dc;
              if (Math.abs(cp) > vh / 2 + p.fh / 2 || Math.abs(cr) > vh / 2 + r.fh / 2) continue;   // nur was man sieht
              var ov = (p.y + p.fh + p.s * clamp(cp, -lim, lim)) - (r.y + s * clamp(cr, -lim, lim));
              var mid = Math.abs(cp + p.fh / 2) < vh * 0.2;                                      // Überdeckung in der Mitte
              if (ov > (mid ? PG.overlapMid : PG.overlap) * m) return true;
            }
          }
          return false;
        }
        order.forEach(function (k) {
          var r = R[k], want = r.s, cand = [];
          for (var i = 0; i <= 16; i++) cand.push(lo + span * i / 16);
          cand.sort(function (a, b) { return Math.abs(a - want) - Math.abs(b - want); });
          cand.unshift(want);
          // passende Tiefe suchen, möglichst nah am Wunsch; passt keine, das Bild etwas tiefer setzen
          for (var push = 0; push < 40; push++) {
            for (var i = 0; i < cand.length; i++) if (!tooMuch(k, cand[i])) { r.s = cand[i]; push = 99; break; }
            if (push < 99) r.y += g * 0.25;
          }
          r.z = clamp((r.s - lo) / span, 0, 1);
        });
        bottom = 0; R.forEach(function (r) { bottom = Math.max(bottom, r.y + r.h); });
        list.classList.add('is-placed');
        list.style.height = bottom + 'px';
        items.forEach(function (it, k) {
          var r = R[k], st = it.style, sh = shadows[k].style;
          st.left = r.x + 'px'; st.top = r.y + 'px'; st.width = r.w + 'px';
          st.zIndex = 1 + Math.round(r.z * 8);                     // grosse Tiefe = vorne
          st.transform = 'translate3d(0,0.0px,0)';                 // eigene Ebene pro Kachel, wie bisher
          frames[k].style.aspectRatio = String(ratios[k]); frames[k].classList.add('has-ratio');
          sh.height = r.fh + 'px';
          sh.filter = 'blur(' + ((P.shadowBlur[0] + r.z * (P.shadowBlur[1] - P.shadowBlur[0])) * vw).toFixed(1) + 'px)';
          sh.opacity = (PG.shadowOpacity[0] + r.z * (PG.shadowOpacity[1] - PG.shadowOpacity[0])).toFixed(3);
          // Schatten: Licht von oben, nach aussen fallend, vorne etwas grösser als das Bild (steht still)
          var drop = (P.shadowDrop[0] + r.z * (P.shadowDrop[1] - P.shadowDrop[0])) * vw;
          sh.transform = 'translate3d(' + (drop * 0.5 * ((r.x + r.w / 2) / W - 0.5) * 2).toFixed(1) + 'px,' + drop.toFixed(1) + 'px,0) scale(' + (1 + PG.shadowGrow * r.z).toFixed(3) + ')';
          if (imgs[k]) { imgs[k].style.transform = 'none'; imgs[k].sizes = Math.ceil(r.w * 1.08 / vw) + 'vw'; }
        });
        measure(); tick();
        mark('layout', -1);
      }
      Promise.all(items.map(function (it, k) {
        if (kinds[k]) return kinds[k];
        var full = imgs[k].getAttribute('data-full'), o = imgs[k].getAttribute('data-orig') || full;
        return shape(o, [full, o], function (src) { frames[k].style.backgroundImage = 'url(' + JSON.stringify(src) + ')'; mark('mini', k); });
      })).then(function (r) {
        ratios = r; ready = true; layout(); list.classList.remove('is-pending');
        if (KX.zurueck && KX.roll) window.scrollTo(0, KX.roll);   // Zurück im Verlauf: an die Stelle von vorhin, jetzt wo die Collage ihre Höhe hat
      });

      // ---------- Beim Scrollen ----------
      // Die Kacheln stehen still. Beim Scrollen wird nur gewählt, welches scharfe Foto als Nächstes lädt, und Fotos werden im Voraus ausgepackt.
      var listTop = 0, isFar = [], inView = [], heroTop = 0, heroH = 0, heroFar, raf = 0, lastY = 0, up = false;
      function measure() {
        var sy = window.pageYOffset;
        listTop = list.getBoundingClientRect().top + sy;
        if (heroMedia) { var b = heroMedia.getBoundingClientRect(); heroTop = b.top + sy; heroH = b.height; }
      }
      function far(k) {   // für «REIHENFOLGE DER SCHARFEN FOTOS»: Abstand der Kachel zum Bildschirm; 0 = im Bild
        var r = R && R[k]; if (!r) return 1 + k;   // vor dem Anordnen: der Reihe nach
        var vh = window.innerHeight, top = listTop - window.pageYOffset + r.y, bot = top + r.h;
        if (top > vh) return 1 + (top - vh) * (up ? 3 : 1) + k / 100;   // unterhalb: beim Hochscrollen liegt das hinter einem
        if (bot < 0) return 1 - bot * (up ? 1 : 3) + k / 100;           // oberhalb
        return k / 100;
      }
      // Ist ein Foto geladen, wird es erst im Hintergrund ausgepackt und dann gezeigt. Ist die Kachel dabei schon auf dem
      // Bildschirm (langsame Leitung), blendet das Foto weich ein (CSS oben: opacity .8s); ist sie noch ausserhalb, steht es sofort da.
      function reveal(k) {
        var im = imgs[k];
        if (!(im.complete && im.naturalWidth)) return;
        var done = false, show = function () {
          if (done) return; done = true;
          if (!im.getAttribute('src')) return;
          var b = items[k].getBoundingClientRect();
          if (b.bottom < 0 || b.top > window.innerHeight) { im.style.transition = 'none'; im.classList.add('is-loaded'); void im.offsetWidth; im.style.transition = ''; }
          else im.classList.add('is-loaded');
          mark('show', k);
        };
        if (im.decode) im.decode().then(function () { mark('dec', k); show(); }, show); else show();
        setTimeout(show, 1200);
      }
      function tick() {
        raf = 0; pump();   // beim Scrollen neu wählen, welches scharfe Foto dran ist
        var y0 = window.pageYOffset; if (y0 !== lastY) { up = y0 < lastY; lastY = y0; }   // Scroll-Richtung merken
        var vh = window.innerHeight;
        if (heroImg && heroH) {   // Titelbild: kommt es von weit oben zurück, wird es im Voraus ausgepackt und dann mit seinem Kasten zusammen gezeichnet
          var hf = heroTop + heroH - window.pageYOffset < -PG.draw[0] * vh;
          if (hf !== heroFar) { heroFar = hf; if (hf) heroImg.decoding = 'sync'; else prime(heroImg, -1); }
        }
        if (!R.length) return;
        var base = listTop - window.pageYOffset;
        for (var o = 0; o < order.length; o++) {
          var k = order[o], r = R[k];
          // Die Kacheln sind immer da, nichts wird versteckt. Kommt eine in die Nähe, wird nur ihr Foto im Voraus ausgepackt:
          // das iPhone wirft ausgepackte Fotos wieder weg (gemessen 3.12.2026: 2 bis 4 Mal je Kachel, je rund 30 ms).
          var top = base + r.y, bot = top + r.h, im = imgs[k];
          var far = top > PG.draw[up ? 1 : 0] * vh || bot < -PG.draw[up ? 0 : 1] * vh;   // in Scroll-Richtung weiter voraus
          if (far !== isFar[k]) { isFar[k] = far; if (!far && im) prime(im, k); }
          if (M) { var vis = top < vh && bot > 0; if (vis !== !!inView[k]) { inView[k] = vis; mark(vis ? 'in' : 'out', k); } }
        }
      }
      function onScroll() { if (!raf) raf = requestAnimationFrame(tick); }
      S.an(window, 'scroll', onScroll, { passive: true });
      S.an(window, 'resize', function () {
        if (ready && (window.innerWidth !== laidW || (!MOBILE.matches && window.innerHeight !== laidH))) layout();
        else { measure(); onScroll(); }
      });
      S.an(window, 'load', function () { measure(); onScroll(); });
      if (window.ResizeObserver) new ResizeObserver(function () { measure(); onScroll(); }).observe(document.body);

      // ---------- Lightbox (nur Bilder, Videos spielen direkt) ----------
      var lb = root.querySelector('[data-pg-lb]');
      if (!lb) return;
      document.body.appendChild(lb);
      var stage = lb.querySelector('[data-pg-stage]');
      var countEl = lb.querySelector('[data-pg-count]');
      var prevBtn = lb.querySelector('[data-pg-prev]'), nextBtn = lb.querySelector('[data-pg-next]');
      var closeBtn = lb.querySelector('[data-pg-close]');
      var all = [], openers = [];
      if (heroImg) { all.push(heroImg); openers.push(heroMedia || heroImg); }
      imgs.forEach(function (im, k) { if (im) { all.push(im); openers.push(frames[k]); } });
      var n = all.length, cur = 0, opener = null, closeTimer = 0;
      if (!n || !stage) return;

      var track = document.createElement('div'); track.className = 'pg-lb-track';
      var slides = [-1, 0, 1].map(function () {
        var s = document.createElement('div'); s.className = 'pg-lb-slide';
        var im = document.createElement('img'); im.className = 'pg-lb-img'; im.alt = ''; im.decoding = 'async';
        s.appendChild(im); track.appendChild(s); return s;
      });
      stage.innerHTML = ''; stage.appendChild(track);

      function fill(slide, k) {
        var im = slide.firstChild;
        if (k < 0 || k >= n) { im.removeAttribute('src'); im.removeAttribute('srcset'); im.alt = ''; slide.style.visibility = 'hidden'; return; }
        var s = all[k];
        slide.style.visibility = '';
        var srcset = s.getAttribute('srcset');
        if (srcset) { im.srcset = srcset; im.sizes = '(max-width: 767px) 100vw, 86vw'; } else im.removeAttribute('srcset');
        var o = s.getAttribute('data-orig'); if (o) im.setAttribute('data-orig', o); else im.removeAttribute('data-orig');   // fehlt die kleinere Version, lädt das Original
        im.src = s.getAttribute('data-full') || s.getAttribute('src');
        im.alt = s.getAttribute('alt') || '';
      }
      function place(dx, anim) {
        var w = stage.clientWidth || window.innerWidth, gap = w * 0.08;
        track.style.transition = anim ? 'transform .45s cubic-bezier(.455,.03,.515,.955)' : 'none';
        slides.forEach(function (s, j) {
          s.style.transform = 'translate3d(' + ((j - 1) * (w + gap) + dx) + 'px,0,0)';
          s.style.transition = track.style.transition;
        });
      }
      function render() {
        fill(slides[0], cur - 1); fill(slides[1], cur); fill(slides[2], cur + 1);
        place(0, false);
        if (countEl) countEl.textContent = pad(cur + 1) + ' / ' + pad(n);
        if (prevBtn) prevBtn.classList.toggle('is-off', cur === 0);
        if (nextBtn) nextBtn.classList.toggle('is-off', cur === n - 1);
      }
      var busy = false;
      function go(dir) {
        var to = cur + dir;
        if (busy || to < 0 || to >= n) { place(0, true); return; }
        busy = true;
        var w = stage.clientWidth || window.innerWidth, gap = w * 0.08;
        place(-dir * (w + gap), !reduce.matches);
        setTimeout(function () { cur = to; render(); busy = false; }, reduce.matches ? 0 : 460);
      }
      function open(k, from) {
        clearTimeout(closeTimer);
        opener = from || null; cur = k; render();
        var bar = window.innerWidth - document.documentElement.clientWidth;
        if (bar > 0) document.body.style.paddingRight = bar + 'px';
        lb.style.display = 'flex';
        void lb.offsetWidth;
        lb.classList.add('is-open');
        document.documentElement.classList.add('pg-lb-open');
        if (closeBtn) closeBtn.focus({ preventScroll: true });
      }
      function close() {
        lb.classList.remove('is-open');
        document.documentElement.classList.remove('pg-lb-open');
        document.body.style.paddingRight = '';
        closeTimer = setTimeout(function () { lb.style.display = ''; }, reduce.matches ? 0 : 400);
        if (opener) opener.focus({ preventScroll: true });
      }
      openers.forEach(function (el, k) {
        el.setAttribute('role', 'button'); el.setAttribute('tabindex', '0');
        el.setAttribute('aria-label', 'Open image ' + (k + 1) + ' of ' + n);
        el.addEventListener('click', function () { open(k, el); });
        el.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); open(k, el); } });
      });
      function btn(el, fn) {
        if (!el) return;
        el.addEventListener('click', function (e) { e.preventDefault(); fn(); });
        el.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); fn(); } });
      }
      btn(prevBtn, function () { go(-1); });
      btn(nextBtn, function () { go(1); });
      btn(closeBtn, close);
      S.an(document, 'keydown', function (e) {
        if (!lb.classList.contains('is-open')) return;
        if (e.key === 'Escape') { e.preventDefault(); close(); }
        else if (e.key === 'ArrowRight') { e.preventDefault(); go(1); }
        else if (e.key === 'ArrowLeft') { e.preventDefault(); go(-1); }
        else if (e.key === 'Tab') {
          var f = [prevBtn, closeBtn, nextBtn].filter(function (b) { return b && !b.classList.contains('is-off'); });
          var i = f.indexOf(document.activeElement);
          e.preventDefault();
          f[(i + (e.shiftKey ? -1 : 1) + f.length) % f.length].focus();
        }
      });
      var down = false, sx = 0, sy0 = 0, dx = 0, moved = false, lock = '';
      function pt(e) { return e.touches ? e.touches[0] : e; }
      function startDrag(e) {
        if (busy || (e.touches && e.touches.length > 1) || (e.button !== undefined && e.button !== 0)) return;
        var p = pt(e); down = true; moved = false; lock = ''; sx = p.clientX; sy0 = p.clientY; dx = 0;
      }
      function moveDrag(e) {
        if (!down) return;
        var p = pt(e), mx = p.clientX - sx, my = p.clientY - sy0;
        if (!lock && (Math.abs(mx) > 6 || Math.abs(my) > 6)) lock = Math.abs(mx) >= Math.abs(my) ? 'x' : 'y';
        if (lock !== 'x') return;
        if (e.cancelable) e.preventDefault();
        moved = true; dx = mx;
        if ((cur === 0 && dx > 0) || (cur === n - 1 && dx < 0)) dx /= 3;
        place(dx, false);
      }
      function endDrag() {
        if (!down) return; down = false;
        if (lock === 'x' && Math.abs(dx) > PG.swipePx) go(dx < 0 ? 1 : -1);
        else if (moved) place(0, true);
        lock = '';
      }
      stage.addEventListener('touchstart', startDrag, { passive: true });
      stage.addEventListener('touchmove', moveDrag, { passive: false });
      stage.addEventListener('touchend', endDrag);
      stage.addEventListener('touchcancel', endDrag);
      stage.addEventListener('mousedown', function (e) { e.preventDefault(); startDrag(e); });
      S.an(window, 'mousemove', moveDrag);
      S.an(window, 'mouseup', endDrag);
      stage.addEventListener('click', function (e) {
        if (moved) { moved = false; return; }
        var im = slides[1].firstChild.getBoundingClientRect();
        var inside = e.clientX >= im.left && e.clientX <= im.right && e.clientY >= im.top && e.clientY <= im.bottom;
        if (!inside) close(); else go(e.clientX < im.left + im.width / 2 ? -1 : 1);
      });
      var wheelLock = 0;
      stage.addEventListener('wheel', function (e) {
        if (Math.abs(e.deltaX) < Math.abs(e.deltaY) || Math.abs(e.deltaX) < 25) return;
        e.preventDefault();
        var now = Date.now(); if (now - wheelLock < 600) return; wheelLock = now;
        go(e.deltaX > 0 ? 1 : -1);
      }, { passive: false });
      S.an(window, 'resize', function () { if (lb.classList.contains('is-open')) place(0, false); });
      root.__pgOpen = open; root.__pgR = function () { return R; };
    }

    [].forEach.call(wurzel.querySelectorAll('section[data-pg], .pg-section[data-pg]'), init);
  })();

  // ---------------------------------------------------------------------------------------------------------------------
  // Teil 2: PROJEKT-SLIDER «More Projects» (bis 3.12.2026 im Website-Footer). Startet nach der Galerie oben.
  // ---------------------------------------------------------------------------------------------------------------------
  (function () {
    var CONFIG = {
      holdMs: 350,        // so lange halten, bis der Drag-Modus startet
      moveStartPx: 6,     // oder: so weit ziehen, dann startet er sofort
      dragStepPx: 150,    // Mausweg pro Projekt beim Ziehen
      lerp: 0.1,          // Trägheit (kleiner = weicher)
      parallaxPx: 25,     // max. Verschiebung der Bilder beim Ziehen
      wheelSnapMs: 160,   // Pause nach Trackpad-Wischen, dann einrasten
      flickMs: 180,       // Handy: wie weit ein schneller Wisch nachläuft (grösser = weiter)
      touchFollow: 0.4,   // Handy: wie direkt der Streifen dem Finger folgt (1 = sofort, kleiner = weicher)
      snapMs: 550,        // Handy: Dauer des Auslaufens und Einrastens nach dem Loslassen (grösser = weicher)
      darkAt: 0.5         // Seite wird schwarz, wenn „Continue exploring“ diese Bildschirmhöhe erreicht (0.5 = Mitte)
    };

    function init(root) {
      if (root.__ps) return; root.__ps = true;
      var viewport = root.querySelector('.ps-viewport');
      var track = root.querySelector('.ps-track');
      var titlesTrack = root.querySelector('.ps-titles-track');
      var idxSpans = root.querySelectorAll('.ps-index span');   // Reserve, falls Webflow die span-Klassen entfernt
      var curEl = root.querySelector('.ps-current') || idxSpans[0];
      var totEl = root.querySelector('.ps-total') || idxSpans[2];
      var fill = root.querySelector('.ps-progress-fill');
      var cursor = root.querySelector('.ps-cursor');
      if (!viewport || !track) return;

      var items = [].slice.call(track.children);
      // Nur Projekte aus demselben Bereich zeigen (gleicher Ordner wie diese Seite, z. B. /creator-projects/)
      var folder = location.pathname.replace(/[^/]*\/?$/, '');
      items = items.filter(function (it) {
        var l = it.querySelector('a[href]');
        if (!l || l.pathname.replace(/[^/]*\/?$/, '') === folder) return true;
        it.remove(); return false;
      });
      // Titelleiste aus den Projektnamen bauen. Der Name kommt aus dem CMS (Alt-Text des Bildes).
      // Im Designer steht EINE Vorlage (ps-name-item > ps-name), die hier pro Projekt kopiert wird.
      if (titlesTrack && titlesTrack.children.length !== items.length) {
        var tpl = titlesTrack.querySelector('.ps-name-item');
        titlesTrack.innerHTML = '';
        items.forEach(function (it) {
          var im = it.querySelector('img');
          var w = tpl ? tpl.cloneNode(true) : document.createElement('div');
          if (!tpl) { w.className = 'ps-name-item'; w.innerHTML = '<div class="ps-name"></div>'; }
          var t = w.querySelector('.ps-name') || w;
          t.textContent = im ? im.getAttribute('alt') || '' : '';
          titlesTrack.appendChild(w);
        });
      }
      var names = titlesTrack ? [].slice.call(titlesTrack.children) : [];

      // 1) Aktuelles Projekt ausblenden, Liste beim nächsten Projekt beginnen lassen
      var here = location.pathname.replace(/\/$/, '');
      var hit = -1;
      items.forEach(function (it, i) {
        var a = it.querySelector('a[href]');
        if (!a) return;
        var p = a.pathname.replace(/\/$/, '');
        if (p === here) hit = i;
      });
      if (hit > -1) {
        var order = items.slice(hit + 1).concat(items.slice(0, hit));
        var nOrder = names.length === items.length ? names.slice(hit + 1).concat(names.slice(0, hit)) : names;
        items[hit].remove(); if (names[hit] && names.length === items.length) names[hit].remove();
        order.forEach(function (el) { track.appendChild(el); });
        nOrder.forEach(function (el) { if (el.parentNode) titlesTrack.appendChild(el); });
        items = order; names = nOrder;
      }
      var n = items.length;
      if (!n) { root.style.display = 'none'; return; }
      var pad = function (v) { return (v < 10 ? '0' : '') + v; };
      if (totEl) totEl.textContent = pad(n);
      var sepEl = root.querySelector('.ps-sep') || idxSpans[1];
      if (sepEl && !sepEl.textContent.trim()) sepEl.textContent = ' / ';
      var imgs = items.map(function (it) { return it.querySelector('.ps-img'); });
      // Bilder vorab laden und entpacken, damit beim schnellen Wischen nichts nachlädt
      function preload() {
        imgs.forEach(function (im) {
          if (!im) return;
          im.loading = 'eager'; im.decoding = 'async';
          if (im.decode) im.decode().catch(function () {});
        });
      }

      var lastIdx = -1;
      function setIndex(i) {
        if (i === lastIdx) return; lastIdx = i;
        if (curEl) curEl.textContent = pad(i + 1);
      }
      function setProgress(p) { if (fill) fill.style.transform = 'scaleX(' + p + ')'; }

      // Ladebalken beim Klick (wie im Original)
      items.forEach(function (it) {
        var a = it.querySelector('.ps-link');
        if (a) a.addEventListener('click', function () { a.classList.add('is-loading'); });
      });

      var reduce = window.matchMedia('(prefers-reduced-motion: reduce)');

      // ---------- Ziehen (Maus und Finger), Trackpad, Trägheit, Einrasten ----------
      var pos = 0, target = 0, raf = 0, last = 0;
      var down = false, dragging = false, holdTimer = 0, downX = 0, downPos = 0, moved = false;
      var wheelTimer = 0;
      var cx = 0, cy = 0, tx = 0, ty = 0, inside = false;
      var itemW = 1, nameW = 1, curLerp = CONFIG.lerp;
      var spring = false, sv = 0;                    // Handy: Auslaufen mit Fingertempo (Feder, ohne Ruck)
      function measure() { itemW = items[0].offsetWidth || 1; nameW = names[0] ? names[0].offsetWidth : itemW; }
      function clamp(v, a, b) { return Math.max(a, Math.min(b, v)); }

      function render(now) {
        var dt = last ? Math.min(64, now - last) : 16.7; last = now;
        var k = reduce.matches ? 1 : 1 - Math.pow(1 - curLerp, dt / 16.7);
        if (spring && !reduce.matches) {
          // gedämpfte Feder: startet mit dem Tempo des Fingers und läuft weich ins Ziel
          var w = 4.7 / CONFIG.snapMs, steps = Math.ceil(dt / 4), h = dt / steps;
          for (var i = 0; i < steps; i++) { sv += (w * w * (target - pos) - 2 * w * sv) * h; pos += sv * h; }
          if (Math.abs(target - pos) < 0.0005 && Math.abs(sv) < 0.00002) { pos = target; sv = 0; spring = false; }
        } else {
          spring = false;
          var goal = target;
          if (touching && now - tEvt < 50) goal += clamp(tVel * (now - tEvt), -0.15, 0.15);   // Finger vorausberechnen: kein Rattern
          pos += (goal - pos) * k;
        }
        if (!spring && !touching && Math.abs(target - pos) < 0.0005) pos = target;
        track.style.transform = 'translate3d(' + (-pos * itemW) + 'px,0,0)';
        if (titlesTrack) titlesTrack.style.transform = 'translate3d(' + (-pos * nameW) + 'px,0,0)';
        setProgress(n > 1 ? pos / (n - 1) : 1);
        setIndex(Math.round(target));
        cx += (tx - cx) * k * 1.6; cy += (ty - cy) * k * 1.6;
        if (cursor) cursor.style.transform = 'translate3d(' + cx + 'px,' + cy + 'px,0) translate(-50%,-50%)';
        applyParallax();
        var busy = pos !== target || spring || dragging || inside || par !== parShown;
        raf = busy ? requestAnimationFrame(render) : 0;
        if (!busy) last = 0;
      }
      function wake() { if (!raf) raf = requestAnimationFrame(render); }

      var par = 0, parShown = 0;                   // Bildverschiebung: einmal pro Bild-Frame gesetzt
      function parallax(dx) { par = clamp(20 * dx / CONFIG.dragStepPx, -CONFIG.parallaxPx, CONFIG.parallaxPx); wake(); }
      function applyParallax() {
        if (par === parShown) return; parShown = par;
        imgs.forEach(function (im) { if (im) im.style.transform = 'translate3d(' + par + 'px,0,0)'; });
      }
      function startDrag() {
        clearTimeout(holdTimer);
        if (dragging) return;
        dragging = true; root.classList.add('is-dragging'); wake();
      }
      function endDrag() {
        clearTimeout(holdTimer); down = false;
        if (!dragging) return;
        dragging = false; root.classList.remove('is-dragging');
        target = Math.round(target); parallax(0); wake();
      }

      var lastTouch = 0;
      function onDown(e) {
        if (e.button !== 0 || Date.now() - lastTouch < 800) return;
        e.preventDefault();                      // kein Bild-Ziehen, kein Text markieren
        down = true; moved = false; downX = e.clientX; downPos = target; curLerp = CONFIG.lerp; spring = false;
        holdTimer = setTimeout(startDrag, CONFIG.holdMs);
      }
      function onMove(e) {
        tx = e.clientX; ty = e.clientY; wake();
        if (!down) return;
        var dx = e.clientX - downX;
        if (!dragging && Math.abs(dx) > CONFIG.moveStartPx) { moved = true; startDrag(); }
        if (!dragging) return;
        target = clamp(downPos - dx / CONFIG.dragStepPx, 0, n - 1);
        parallax(dx);
      }
      function onUp() { var was = dragging || moved; endDrag(); return was; }
      function onClick(e) { if (moved) { e.preventDefault(); e.stopPropagation(); moved = false; } }

      function onWheel(e) {
        var dx = e.deltaX || (e.shiftKey ? e.deltaY : 0);
        if (!dx || Math.abs(dx) < Math.abs(e.deltaY) && !e.shiftKey) return;   // senkrecht = Seite scrollen
        var next = clamp(target + dx / itemW, 0, n - 1);
        if (next === target && (target === 0 || target === n - 1)) return;      // am Rand: Browser darf
        e.preventDefault();
        curLerp = CONFIG.lerp; spring = false; target = next; root.classList.add('is-dragging'); wake();
        clearTimeout(wheelTimer);
        wheelTimer = setTimeout(function () {
          root.classList.remove('is-dragging');
          target = Math.round(target); wake();
        }, CONFIG.wheelSnapMs);
      }
      function onKey(e) {
        spring = false; curLerp = CONFIG.lerp;
        if (e.key === 'ArrowRight') { target = clamp(Math.round(target) + 1, 0, n - 1); wake(); }
        if (e.key === 'ArrowLeft') { target = clamp(Math.round(target) - 1, 0, n - 1); wake(); }
      }
      // Finger: der Streifen folgt dem Finger fast direkt. Beim Loslassen läuft er mit dem Tempo
      // des Fingers weiter und rastet weich ein (wie natives Scrollen am iPhone).
      var tLock = '', tX = 0, tY = 0, tPos = 0, hist = [], touching = false, tEvt = 0, tVel = 0;
      function onTouchStart(e) {
        if (e.touches.length !== 1) return;
        lastTouch = Date.now();
        var p = e.touches[0];
        tLock = ''; tX = p.clientX; tY = p.clientY; spring = false; sv = 0;
        tPos = target = pos;                          // laufenden Streifen auffangen
        hist = [[performance.now(), p.clientX]]; moved = false; tVel = 0;
      }
      function onTouchMove(e) {
        if (e.touches.length !== 1) return;
        var p = e.touches[0], dx = p.clientX - tX, dy = p.clientY - tY;
        if (!tLock && (Math.abs(dx) > 6 || Math.abs(dy) > 6)) tLock = Math.abs(dx) > Math.abs(dy) ? 'x' : 'y';
        if (tLock !== 'x') return;
        e.preventDefault();
        moved = true;
        if (!dragging) { dragging = true; root.classList.add('is-dragging'); }
        var now = performance.now(), prev = hist[hist.length - 1];
        if (prev && now > prev[0]) tVel = 0.6 * (-(p.clientX - prev[1]) / (now - prev[0]) / itemW) + 0.4 * tVel;
        hist.push([now, p.clientX]); while (hist.length > 2 && now - hist[0][0] > 100) hist.shift();
        touching = true; tEvt = now;
        var t = tPos - dx / itemW;
        if (t < 0) t = t / 3; if (t > n - 1) t = n - 1 + (t - (n - 1)) / 3;   // weicher Widerstand am Rand
        curLerp = CONFIG.touchFollow; target = t; wake();   // am Handy keine Bildverschiebung
      }
      function onTouchEnd() {
        lastTouch = Date.now();
        if (tLock !== 'x') { tLock = ''; target = Math.round(target); wake(); return; }
        tLock = ''; dragging = false; touching = false; root.classList.remove('is-dragging');
        // Fingertempo aus den letzten 100 ms (Projekte pro ms). Hat der Finger angehalten, ist es 0.
        var now = performance.now(), v = 0, f = hist[0], l = hist[hist.length - 1];
        if (l && now - l[0] < 60 && l[0] > f[0]) v = -(l[1] - f[1]) / (l[0] - f[0]) / itemW;
        var fling = clamp(v * CONFIG.flickMs, -2, 2);
        target = clamp(Math.round(pos + fling), 0, n - 1);
        sv = clamp(v, -0.02, 0.02); spring = true;
        wake();
      }

      function onEnter(e) { inside = true; cx = tx = e.clientX; cy = ty = e.clientY; root.classList.add('is-cursor'); wake(); }
      function onLeave() { if (Date.now() - lastTouch < 800) return; inside = false; root.classList.remove('is-cursor'); endDrag(); }

      // Alles läuft über dieselbe Mechanik. Maus-Extras (Cursor) nur bei echter Maus.
      var mouse = window.matchMedia('(hover: hover) and (pointer: fine)');
      function setMouse() { root.classList.toggle('is-mouse', mouse.matches); }
      root.classList.add('is-js'); setMouse();
      viewport.scrollLeft = 0;
      viewport.addEventListener('mousedown', onDown);
      S.an(window, 'mousemove', onMove);
      S.an(window, 'mouseup', onUp);
      viewport.addEventListener('click', onClick, true);
      viewport.addEventListener('wheel', onWheel, { passive: false });
      viewport.addEventListener('mouseenter', function (e) { if (mouse.matches) onEnter(e); });
      viewport.addEventListener('mouseleave', onLeave);
      viewport.addEventListener('dragstart', function (e) { e.preventDefault(); });
      viewport.addEventListener('touchstart', onTouchStart, { passive: true });
      viewport.addEventListener('touchmove', onTouchMove, { passive: false });
      viewport.addEventListener('touchend', onTouchEnd);
      viewport.addEventListener('touchcancel', onTouchEnd);
      viewport.setAttribute('tabindex', '0');
      viewport.addEventListener('keydown', onKey);
      function onResize() { measure(); setMouse(); wake(); }

      // Eintritt und dunkle Seite: „Continue exploring“ und die Linie erscheinen zuerst auf der hellen Seite.
      // Erreicht „Continue exploring“ die Bildschirmmitte, wird alles zusammen dunkel und die Karten gleiten herein.
      root.classList.add('is-ready');
      var kicker = root.querySelector('.ps-kicker') || root, isDark = null;
      function darkCheck() {
        // erst nach echtem Scrollen: beim Laden ist die Seite noch kurz (Bilder fehlen), sonst wäre sie kurz schwarz
        var scrolled = (window.pageYOffset || document.documentElement.scrollTop) > 0;
        var dark = scrolled && kicker.getBoundingClientRect().top < window.innerHeight * CONFIG.darkAt;
        if (dark && !root.classList.contains('is-in')) { root.classList.add('is-in'); preload(); }
        if (dark !== isDark) { isDark = dark; document.documentElement.classList.toggle('ps-dark', dark); }
      }
      S.an(window, 'scroll', darkCheck, { passive: true });
      S.an(window, 'resize', darkCheck);
      darkCheck();

      setIndex(0); setProgress(0);
      measure(); wake();
      S.an(window, 'resize', onResize);
      S.an(mouse, 'change', onResize);
      root.__psGo = function (i) { target = clamp(i, 0, n - 1); wake(); };   // für Tests
    }

    [].forEach.call(wurzel.querySelectorAll('[data-ps]'), init);
  })();

  return { bereit: bereit };
});

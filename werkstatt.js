/*! hugosophian.studio – werkstatt.js */
/* ============================================================
   WERKSTATT (/mechanic)  ·  hugosophian.studio  ·  Verhalten der ausführlichen Alchemist-Seite
   ------------------------------------------------------------
   Bis 5.12.2026 stand dieser Code in Webflow im Seiten-Head und Seiten-Footer von /mechanic (9 Skripte, dazu das registrierte Skript
   «SwipeDesktop»). Seit dem Umbau auf Barba.js ist er ein Modul des Unterbaus (kern.js): Er startet, wenn die Seite geladen oder ohne
   Neuladen eingesetzt wird, und räumt beim Verlassen hinter sich auf. Die Skripte selbst sind unverändert übernommen; geändert ist nur,
   woran sie hängen (Ereignisse, Zeitgeber und Slider enden mit der Seite, gesucht wird im Element «Seite»).
   Stand davor, wortgleich: Repo archiv/umbau-2026-12-05/webflow-vorher/ (seite-head-dbcea007.html, seite-footer-fc87bddc.html).
   Aussehen: Klassen im Designer und die Stil-Blöcke im Seiten-Head von /mechanic.

   Teile, in der Reihenfolge wie bisher:
     1  Weich einblenden nach der Weiche /alchemist (Merker al-in)
     2  Vorher/Nachher: Danach-Bild je Projekt ausrichten (CMS-Felder «Danach Zoom», «Danach nach oben»)
     3  Vorher/Nachher: Griff auf der Höhe aus dem Designer
     4  Abo-Preis genau mittig über dem normalen Preis
     5  Slider «Fertige Projekte» (Swiper)
     6  Vorher/Nachher-Slider (Flowbase Booster, fremdes Skript)
     7  Slider wischt nur neben dem Griff, der Griff zieht nur das Vorher/Nachher
     8  Alle Zahlen-Slider (Pfeil – 1/5 – Pfeil)
     9  Abschnitte auf- und zuklappen, Abo im Slide, Adresse eines Slides teilen (Stellschrauben am Anfang von Teil 9)
    10  Slider am Computer mit dem Trackpad wischen (früher «SwipeDesktop»)

   STELLWERTE: fremde Dateien (feste Fassungen) */
(function () {
  // (bewusst ohne 'use strict': Die übernommenen Skripte liefen in Webflow ohne, und so bleiben sie unverändert gültig)
  var FREMD = {
    swiperCss: 'https://cdn.jsdelivr.net/npm/swiper@8/swiper-bundle.min.css',
    swiperJs:  'https://cdn.jsdelivr.net/npm/swiper@8/swiper-bundle.min.js',
    booster:   'https://cdn.jsdelivr.net/npm/@flowbase-co/boosters-before-after-slider@1.0.1/dist/before-after-slider.min.js'
  };
  var hs = window.hs = window.hs || { m: {}, modul: function (n, f) { this.m[n] = f; } };

  // VORAB: Swiper wird einmal je Dokument geladen, schon wenn diese Datei ankommt (also auch beim Vorladen von einer anderen Seite aus).
  // Der Unterbau wartet mit dem Einsetzen der Seite darauf (hs.vorab), damit Slider und Abschnitte beim ersten Bild schon stehen.
  // Das Stylesheet von Swiper steht bei direktem Aufruf im Seiten-Head von /mechanic, vor den Stil-Blöcken der Seite (gleiche Reihenfolge
  // wie vor dem Umbau). Kommt man ohne Neuladen, fehlt es noch: dann hier ans Ende des Kopfs, die Stile der Seite zieht der Unterbau danach nach.
  function skript(u) {
    return new Promise(function (ok) {
      var s = document.createElement('script'); s.src = u; s.async = false;
      s.onload = s.onerror = function () { ok(); };   // auch ohne Swiper startet die Seite (dann ohne Slider), wie vorher bei einem Ausfall von jsDelivr
      document.head.appendChild(s);
    });
  }
  if (!document.querySelector('link[rel="stylesheet"][href="' + FREMD.swiperCss + '"]')) {
    var l = document.createElement('link'); l.rel = 'stylesheet'; l.href = FREMD.swiperCss; document.head.appendChild(l);
  }
  var bereit = window.Swiper ? Promise.resolve() : skript(FREMD.swiperJs);
  (hs.vorab = hs.vorab || {}).werkstatt = bereit;

  hs.modul('werkstatt', function (S, wurzel, K) {
    // Zeitgeber, Bild-Schleifen und Beobachter dieser Seite laufen über den Lebenszyklus S des Unterbaus (kern.js, Teil 10): Wird die Seite
    // verlassen, enden sie von selbst; liegt sie im Hintergrund, ruhen sie. Darum heissen sie hier wie die des Browsers, sind aber die von S.
    var setTimeout = S.zeit, clearTimeout = S.zeitAus, setInterval = S.takt, clearInterval = S.taktAus, requestAnimationFrame = S.bild, cancelAnimationFrame = S.bildAus,
        MutationObserver = S.Beobachter.Mutation, ResizeObserver = S.Beobachter.Resize, IntersectionObserver = S.Beobachter.Intersection;
    var H = document.documentElement;
    var slider = [];   // alle Swiper dieser Seite: beim Verlassen lösen sie sich (sonst blieben ihre Ereignisse am Fenster hängen)
    S.raeum(function () { slider.forEach(function (s) { try { s.destroy(true, false); } catch (er) {} }); slider = []; });

    // ---------- 1 · WEICH EINBLENDEN NACH DER WEICHE (Hugo 28.11.2026, 11:02) ----------
    // Kommt man von der Auswahl /alchemist («Ausführliche Website»), blendet die Seite in 1,2 s weich aus dem Weiss ein, sobald das Logo oben
    // geladen ist (spätestens nach 1,5 s). Die Weiche setzt dafür beim Klick den Merker al-in (alchemist.js). Stil: Seiten-Head, html.al-in.
    (function () {
      var t = +S.merker.getItem('al-in') || 0, d = 0, iv;
      S.merker.removeItem('al-in');
      if (!t || Date.now() - t > 15000) return;
      H.classList.add('al-in');
      function go() {
        if (d) return; d = 1; clearInterval(iv);
        requestAnimationFrame(function () { requestAnimationFrame(function () {
          H.classList.add('al-in-go');
          setTimeout(function () { H.classList.remove('al-in', 'al-in-go'); }, 1400);
        }); });
      }
      iv = setInterval(function () {
        var im = wurzel.querySelector('img[loading="eager"]'); if (!im) return;
        clearInterval(iv);
        if (im.complete) go(); else { im.addEventListener('load', go); im.addEventListener('error', go); }
      }, 40);
      setTimeout(go, 1500);
      S.an(window, 'pageshow', function (e) { if (e.persisted) { d = 1; clearInterval(iv); H.classList.remove('al-in', 'al-in-go'); } });   // Zurück auf die Seite: gleich da
    })();

    // ---------- 2 · VORHER/NACHHER: Danach-Bild pro Projekt ausrichten ----------
    // Die Werte stehen im CMS «Finished Projects» (Felder «Danach Zoom» und «Danach nach oben»). Leer = keine Anpassung.
    (function () {
      wurzel.querySelectorAll(".bas-image-after-h").forEach(function (img) {
        var z  = parseFloat(img.getAttribute("data-zoom")) || 100;
        var up = parseFloat(img.getAttribute("data-up")) || 0;
        var box = img.closest(".bas-wrapper");
        if (!box || (z === 100 && up === 0)) return;
        box.style.setProperty("--after-h", z + "%");
        box.style.setProperty("--after-top", (-up) + "%");
        box.setAttribute("data-fit", "");
      });
      // Fertige Projekte: Swiper macht die Einträge zu "Gruppen", darum darf die Liste keine "Liste" sein
      wurzel.querySelectorAll(".team-slider_cms_list[role='list']").forEach(function (l) { l.removeAttribute("role"); });
      // Fertige Projekte ohne Vorher/Nachher-Foto (2.12.2026): Webflow lässt dort die zwei Platzhalter-Fotos aus dem Designer unsichtbar im Code
      // stehen, und der Slider lud sie beim Start trotzdem (1,9 MB). Hier fällt ihre Adresse weg, bevor der Slider startet.
      // Trägst du im CMS Fotos ein, gilt das für dieses Projekt von selbst nicht mehr.
      wurzel.querySelectorAll("img.w-dyn-bind-empty").forEach(function (i) { i.removeAttribute("src"); });
    })();

    // ---------- 3 · VORHER/NACHHER-GRIFF: Höhe aus dem Designer (Kombi «BAS Handle H + GREY», Wert «top») ----------
    (function () {
      function sync() {
        wurzel.querySelectorAll(".bas-handle-h").forEach(function (h) {
          if (h.style.top) h.style.removeProperty("top");
          var box = h.closest(".bas-wrapper");
          var inp = box && box.querySelector("input[fb-before-after-input]");
          if (!inp) return;
          inp.style.setProperty("top", getComputedStyle(h).top, "important");
          if (!inp.getAttribute("aria-label")) {
            var item = inp.closest(".team-slider_cms_item, .w-dyn-item");
            var title = item && item.querySelector(".team-slider_card_name");
            inp.setAttribute("aria-label", "Vorher und Nachher vergleichen" + (title ? ": " + title.textContent.trim() : ""));
          }
        });
      }
      function watch() {
        sync();
        wurzel.querySelectorAll(".bas-handle-h").forEach(function (h) {
          if (h.__topWatch) return;
          h.__topWatch = true;
          new MutationObserver(function () { if (h.style.top) sync(); }).observe(h, { attributes: true, attributeFilter: ["style"] });
        });
      }
      var t;
      watch();
      S.an(window, "load", watch);
      S.an(window, "resize", function () { clearTimeout(t); t = setTimeout(sync, 100); });
    })();

    // ---------- 4 · ABO-PREIS genau mittig über dem normalen Preis (in jedem Slide, bei jeder Bildschirmgrösse) ----------
    (function () {
      function align() {
        wurzel.querySelectorAll(".abo-preis").forEach(function (ap) {
          var slide = ap.closest(".swiper-slide") || ap.parentElement;
          var reg = slide && slide.querySelector(".preis-wrapper .preis-hauptstile:not(.abo-button)");
          if (!reg) return;
          ap.style.transform = "";
          var a = ap.getBoundingClientRect(), r = reg.getBoundingClientRect();
          if (!a.width || !r.width) return;
          var dx = (r.left + r.width / 2) - (a.left + a.width / 2);
          ap.style.transform = "translateX(" + dx.toFixed(1) + "px)";
        });
      }
      var t;
      function later() { clearTimeout(t); t = setTimeout(align, 60); }
      later();
      S.an(window, "load", align);
      S.an(window, "resize", later);
      if (document.fonts && document.fonts.ready) document.fonts.ready.then(align);
      // beim Öffnen von Abschnitt oder Abo neu ausrichten
      S.an(document, "click", function (e) {
        if (e.target.closest && e.target.closest(".acc-head, [data-sub-toggle]")) setTimeout(align, 30);
      });
    })();

    // ---------- 7 · SWIPER NUR AM GRIFF BLOCKIEREN ----------
    // (steht vor den Slidern, weil es nur Ereignisse am Dokument anhängt und Swiper dafür nicht braucht)
    (function () {
      var THUMB = 40;  // Breite des weissen <>-Griffs in px
      // zusaetzliche Trefferzone links/rechts – ab Tablet groesser, weil der Griff dort doppelt so gross ist
      function extra() { return window.innerWidth >= 480 ? 40 : 20; }
      var SLOP  = 8;   // px bis die Richtung erkannt wird

      var s = null;

      function px(e) { return (e.touches && e.touches[0]) ? e.touches[0].clientX : e.clientX; }
      function py(e) { return (e.touches && e.touches[0]) ? e.touches[0].clientY : e.clientY; }

      function thumbCenter(input) {
        var r = input.getBoundingClientRect();
        var min = parseFloat(input.min); if (isNaN(min)) min = 0;
        var max = parseFloat(input.max); if (isNaN(max)) max = 100;
        var val = parseFloat(input.value); if (isNaN(val)) val = min;
        var pct = (val - min) / ((max - min) || 1);
        return r.left + THUMB / 2 + pct * (r.width - THUMB);
      }

      function swiperOf(el) {
        var c = el.closest('.swiper, .swiper-container');
        while (c && !c.swiper && c.parentElement) {
          c = c.parentElement.closest('.swiper, .swiper-container');
        }
        return (c && c.swiper) ? c.swiper : null;
      }

      function down(e) {
        var input = (e.target && e.target.closest)
          ? e.target.closest('input[type="range"]')
          : null;
        if (!input) return;

        var onHandle = Math.abs(px(e) - thumbCenter(input)) <= (THUMB / 2 + extra());

        s = {
          input: input,
          onHandle: onHandle,
          value: input.value,
          x: px(e),
          y: py(e),
          swiper: swiperOf(input),
          free: false
        };

        if (onHandle) {
          input.classList.add('swiper-no-swiping');
          if (s.swiper) s.swiper.allowTouchMove = false;
        } else if (e.type === 'mousedown') {
          e.preventDefault();
        }
      }

      function move(e) {
        if (!s || s.onHandle || s.free) return;

        var dx = px(e) - s.x;
        var dy = py(e) - s.y;

        if (Math.abs(dx) < SLOP && Math.abs(dy) < SLOP) {
          s.input.value = s.value;
          return;
        }

        if (Math.abs(dy) > Math.abs(dx)) {
          s.free = true;
          s.input.value = s.value;
          return;
        }

        s.input.value = s.value;
        if (e.cancelable) e.preventDefault();
      }

      function pin(e) {
        if (!s || s.onHandle) return;
        if (e.target === s.input) s.input.value = s.value;
      }

      function up() {
        if (!s) return;
        s.input.classList.remove('swiper-no-swiping');
        if (s.swiper) s.swiper.allowTouchMove = true;
        if (!s.onHandle) s.input.value = s.value;
        s = null;
      }

      S.an(document, 'touchstart',  down, { capture: true, passive: true });
      S.an(document, 'mousedown',   down, true);
      S.an(document, 'touchmove',   move, { capture: true, passive: false });
      S.an(document, 'input',       pin,  true);
      S.an(document, 'touchend',    up,   true);
      S.an(document, 'touchcancel', up,   true);
      S.an(document, 'mouseup',     up,   true);
    })();

    // Ab hier braucht es Swiper. Beim direkten Aufruf kommt es kurz nach der Seite an, sonst ist es schon da (VORAB oben).
    // ---------- 11 · KAPITEL 1 «ANKOMMEN»: Werte als grosse Wörter, Erklärfenster (Hugo 6.12.2026, Konzept «Übersicht») ----------
    // Jedes Wort steht auf einer Zeile und füllt die Breite: kurze Wörter werden gross, lange klein. Beim Scrollen kippen die Wörter über
    // und unter der Mitte leicht weg, der Blick bleibt in der Mitte. Ein Tipp öffnet die Erklärung in einem Fenster (90 % des Bildschirms).
    // Inhalt und Aussehen: Designer (Abschnitt «Ankommen», Klassen an-werte, an-wort, an-hinweis; Text im Attribut data-an-text).
    // Fenster: Stil im Seiten-Head (Block «KAPITEL 1»). STELLWERTE:
    (function () {
      var KIPP = 38,     // Grad, um die ein Wort am Bildschirmrand kippt
          BLASS = 0.7,   // so viel Deckkraft verliert es dort
          MAXPX = 0.24,  // grösste Schrift im Verhältnis zur Breite der Liste (sonst würde «Freude» riesig)
          PERSP = 900;   // Tiefe des Kippens in px (kleiner = stärker räumlich)
      var liste = wurzel.querySelector('[data-an-werte]'); if (!liste) return;
      var woerter = [].slice.call(liste.querySelectorAll('.an-wort'));
      var still = matchMedia('(prefers-reduced-motion: reduce)').matches;

      // Schriftgrösse: einmal bei 100 px messen, dann so gross, dass das Wort die Zeile füllt
      function passen() {
        var b = liste.clientWidth; if (!b) return;
        woerter.forEach(function (w) { w.style.fontSize = '100px'; });
        woerter.forEach(function (w) {
          var r = document.createRange(); r.selectNodeContents(w);
          var t = r.getBoundingClientRect().width || 1;
          w.style.fontSize = Math.min(b * MAXPX, 100 * b * 0.98 / t).toFixed(1) + 'px';
        });
        kippen();
      }
      // Kippen nach Abstand zur Bildschirmmitte (nur transform und opacity, ein Durchgang je Bild)
      var lauf = 0;
      function kippen() {
        lauf = 0; if (still) return;
        var h = innerHeight, m = h / 2;
        woerter.forEach(function (w) {
          var r = w.getBoundingClientRect(), d = (r.top + r.height / 2 - m) / m;
          if (d < -1.4 || d > 1.4) return;
          d = Math.max(-1, Math.min(1, d));
          w.style.transform = 'perspective(' + PERSP + 'px) rotateX(' + (-d * KIPP).toFixed(2) + 'deg)';   // eigener Fluchtpunkt je Wort: kippt gerade, nicht schief
          w.style.opacity = (1 - Math.abs(d) * BLASS).toFixed(3);
        });
      }
      function bald() { if (!lauf) lauf = requestAnimationFrame(kippen); }
      S.an(window, 'scroll', bald, { passive: true });
      new ResizeObserver(passen).observe(liste);
      if (document.fonts && document.fonts.ready) document.fonts.ready.then(passen);
      passen();

      // Fenster mit der Erklärung
      var fenster = document.createElement('div'); fenster.className = 'an-fenster'; fenster.hidden = true;
      fenster.setAttribute('role', 'dialog'); fenster.setAttribute('aria-modal', 'true');
      fenster.innerHTML = '<div class="an-fenster-wort"></div><p class="an-fenster-text"></p><div class="grey is-close an-zu" role="button" tabindex="0">close</div>';
      wurzel.appendChild(fenster);
      var fW = fenster.querySelector('.an-fenster-wort'), fT = fenster.querySelector('.an-fenster-text'), zu = fenster.querySelector('.an-zu'), vorher = null;
      fenster.setAttribute('aria-labelledby', 'an-fw'); fW.id = 'an-fw';
      function auf(w) {
        vorher = w; fW.textContent = w.textContent; fT.textContent = w.getAttribute('data-an-text') || '';
        fenster.hidden = false; H.classList.add('an-offen');
        requestAnimationFrame(function () { fenster.classList.add('is-auf'); zu.focus({ preventScroll: true }); });
      }
      function schliessen() {
        if (fenster.hidden) return;
        fenster.classList.remove('is-auf'); H.classList.remove('an-offen');
        setTimeout(function () { if (!fenster.classList.contains('is-auf')) fenster.hidden = true; }, still ? 0 : 420);
        if (vorher) vorher.focus({ preventScroll: true });
      }
      woerter.forEach(function (w) {
        w.setAttribute('role', 'button'); w.setAttribute('tabindex', '0');
        S.an(w, 'click', function () { auf(w); });
        S.an(w, 'keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); auf(w); } });
      });
      S.an(zu, 'click', schliessen);
      S.an(zu, 'keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); schliessen(); } });
      S.an(fenster, 'click', function (e) { if (e.target === fenster) schliessen(); });
      S.an(document, 'keydown', function (e) { if (e.key === 'Escape') schliessen(); });
      S.raeum(function () { H.classList.remove('an-offen'); });
    })();

    bereit.then(function () {
      if (S.aus) return;   // die Seite wurde inzwischen verlassen

      // ---------- 5 · FERTIGE PROJEKTE: Team-Slider ----------
      if (window.Swiper) (function () {
        wurzel.querySelectorAll(".team-slider_component").forEach((component) => {
          const cmsWrap = component.querySelector(".swiper");
          if (!cmsWrap) return;

          const swiper = new Swiper(cmsWrap, {
            slidesPerView: "auto",
            followFinger: true,
            freeMode: false,
            slideToClickedSlide: false,
            centeredSlides: false,
            autoHeight: false,
            speed: 300,
            slideActiveClass: "is-active",
            slideDuplicateActiveClass: "is-active",
            mousewheel: {
              forceToAxis: true,
            },
            keyboard: {
              enabled: true,
              onlyInViewport: true,
            },
            navigation: {
              nextEl: component.querySelector(".team-slider_btn_element.is-next"),
              prevEl: component.querySelector(".team-slider_btn_element.is-prev"),
            },
            pagination: {
              el: component.querySelector(".team-slider_bullet_wrap"),
              bulletActiveClass: "is-active",
              bulletClass: "team-slider_bullet_item",
              bulletElement: "button",
              clickable: true,
            },
            scrollbar: {
              el: component.querySelector(".team-slider_draggable_wrap"),
              draggable: true,
              dragClass: "team-slider_draggable_handle",
              snapOnRelease: true,
            },
          });
          slider.push(swiper);
        });
      })();

      // ---------- 6 · VORHER/NACHHER-SLIDER (Flowbase Booster) ----------
      // Das fremde Skript richtet beim Ankommen alle Vorher/Nachher-Bilder der Seite ein, die es dann findet, und nur dann. Darum kommt es bei
      // jedem Start der Seite frisch (der Browser hat die Datei im Speicher); die Zeile im Dokument fällt gleich wieder weg.
      (function () {
        var s = document.createElement('script'); s.src = FREMD.booster;
        s.onload = s.onerror = function () { if (s.parentNode) s.parentNode.removeChild(s); };
        document.head.appendChild(s);
      })();

      // ---------- 8 · ALLE ZAHLEN-SLIDER (Pfeil – 1/5 – Pfeil): Pfeile = linkes/rechtes Geschwister der Seitenzahl ----------
      if (window.Swiper) (function () {
        // Jeder Slider = Elternelement eines .swiper-wrapper (unabhängig von IDs)
        var sliders = [];
        wurzel.querySelectorAll(".swiper-wrapper").forEach(function (w) {
          var container = w.parentElement;
          if (container && sliders.indexOf(container) === -1) sliders.push(container);
        });
        if (sliders.length) {

        var allPagination = wurzel.querySelectorAll(".snp-pagination");

        // Container finden, der genau diesen einen Slider enthält
        function blockOf(el) {
          var node = el.parentElement, scope = el;
          while (node) {
            var count = 0;
            sliders.forEach(function (s) { if (node.contains(s)) count++; });
            if (count > 1) break;
            scope = node;
            node = node.parentElement;
          }
          return scope;
        }

        sliders.forEach(function (el, i) {
          if (el.swiper) return; // schon initialisiert

          var block  = blockOf(el);
          var pagEl  = block.querySelector(".snp-pagination") || allPagination[i] || null;

          // Pfeile: erst per Klasse, sonst als Geschwister der Pagination in derselben Zeile
          var nextEl = block.querySelector('.snp-next');
          var prevEl = block.querySelector('.snp-prev');

          if ((!nextEl || !prevEl) && pagEl && pagEl.parentElement) {
            var kids = Array.prototype.slice.call(pagEl.parentElement.children)
              .filter(function (k) { return k !== pagEl; });
            if (kids.length >= 2) {
              prevEl = prevEl || kids[0];
              nextEl = nextEl || kids[kids.length - 1];
            }
          }

          slider.push(new Swiper(el, {
            a11y: false,
            grabCursor: true,
            observer: true,
            observeParents: true,
            navigation: {
              nextEl: nextEl || null,
              prevEl: prevEl || null,
            },
            pagination: {
              el: pagEl,
              type: "fraction",
              renderFraction: function (currentClass, totalClass) {
                return '<span class="' + currentClass + '"></span>' +
                       '<span class="snp-fraction-sep">/</span>' +
                       '<span class="' + totalClass + '"></span>';
              },
            },
            breakpoints: {
              0:   { slidesPerView: 1, spaceBetween: 20 },
              767: { slidesPerView: 1, spaceBetween: 24 },
              988: { slidesPerView: 1, spaceBetween: 48 },
            },
          }));
        });

        }
      })();

      // ---------- 9 · ABSCHNITTE AUF- UND ZUKLAPPEN, ABO, ADRESSE EINES SLIDES ----------
      (function () {
        /* ---- Stellschrauben ---- */
        var DUR       = 1000;    // Auf-/Zuklappen der Sections in ms – höher = ruhiger
        var SUB       = 1000;    // Wisch-Übergang im Slide (z. B. Abo) in ms
        var WIPE_SOFT = 60;      // Höhe des weichen Balkens an der Kante in px
        var WIPE_BG   = "";      // nur nötig, wenn der Abo Container im Designer transparent ist
        var OFFSET    = 0;       // zusätzlicher Abstand zur oberen Kante
        var FADE      = true;    // Section-Inhalt weich ein-/ausblenden
        var FIT       = 800;     // Dauer der Slider-Höhenänderung in ms
        var PADDING   = 0;       // Luft unter dem letzten Inhalt im Slide
        var CARET_SRC = "";      // optional: Bild-URL – dann Chevron-Bild statt Plus/Minus im Abo-Button
        var PARAM     = "leistung";
        var DEBUG     = false;

        var IDS = [
          "Leistungen-Werkstatt",
          "Praeventive-Philosophie",
          "Local-Kulturgut",
          "neo-fusion-service",
          "Velo-Reparaturen",
          "Carbon-Reparaturen",
          "Metall-Reparaturen",
          "Neuvelo-Montage",
          "Arbeitswerte-Verzeichnis"
        ];
        /* ------------------------ */

        var root = document.documentElement;
        var panels = {}, list = [];
        var raf = null, anim = null;

        root.style.setProperty("--acc-dur", DUR + "ms");
        root.style.setProperty("--wipe-soft", WIPE_SOFT + "px");

        function log() {
          if (DEBUG) console.log.apply(console, ["[acc]"].concat([].slice.call(arguments)));
        }

        function ease(t) { return t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; }
        function phase(x) { return x <= 0 ? 0 : x >= 1 ? 1 : ease(x); }   // Teilabschnitt einer Animation
        function docY(el) { return el.getBoundingClientRect().top + window.pageYOffset; }

        /* ---------- Symbole: Plus/Minus, Chevron oder eigenes Element ---------- */
        function makePlus() {
          var plus = document.createElement("span");
          plus.className = "acc-plus";
          plus.setAttribute("aria-hidden", "true");
          return plus;
        }

        function makeCaret() {
          var caret;
          if (CARET_SRC) {
            caret = document.createElement("img");
            caret.src = CARET_SRC;
            caret.alt = "";
            caret.classList.add("is-auto");
          } else {
            caret = document.createElement("span");
            caret.classList.add("is-drawn");
          }
          caret.classList.add("acc-caret");
          caret.setAttribute("aria-hidden", "true");
          return caret;
        }

        function useOwnCaret(own) {
          own.classList.add("acc-caret");
          own.setAttribute("aria-hidden", "true");
        }

        function setupCaret(section, head) {
          // eigenes Symbol: erst in der Überschrift suchen, dann in der Section – nie in einem Abo-Button
          var own = head.querySelector("[data-caret]");
          if (!own) {
            own = [].slice.call(section.querySelectorAll("[data-caret]")).filter(function (c) {
              return !c.closest("[data-sub-toggle]");
            })[0] || null;
          }

          if (own) {
            if (own.parentElement !== head) head.appendChild(own);
            useOwnCaret(own);
            log("Symbol aus dem Designer:", section.id);
            return;
          }

          head.appendChild(makePlus());
          log("Plus erzeugt:", section.id);
        }

        /* ========== A) SEKTIONEN ZU AKKORDEONS MACHEN ========== */

        IDS.forEach(function (id) {
          var section = wurzel.querySelector('[id="' + id + '"]');
          if (!section) return;
          var head = section.querySelector("h1, h2, h3") || section.firstElementChild;
          if (!head) return;

          setupCaret(section, head);

          var body  = document.createElement("div");
          var inner = document.createElement("div");
          body.className  = "acc-body";
          inner.className = "acc-inner";
          body.appendChild(inner);

          var node = head.nextElementSibling;
          while (node) {
            var next = node.nextElementSibling;
            inner.appendChild(node);
            node = next;
          }
          section.appendChild(body);

          head.classList.add("acc-head");
          head.setAttribute("role", "button");
          head.setAttribute("tabindex", "0");
          head.setAttribute("aria-expanded", "false");

          var p = { id: id, section: section, head: head, body: body, inner: inner, isOpen: false, back: null };
          panels[id] = p;
          list.push(p);

          function toggle() { go(p, !p.isOpen, true); }
          head.addEventListener("click", toggle);
          head.addEventListener("keydown", function (e) {
            if (e.key === "Enter" || e.key === " ") { e.preventDefault(); toggle(); }
          });
        });

        function finish(p) {
          p.body.classList.remove("is-animating");
          p.body.classList.toggle("is-open", p.isOpen);
          p.body.style.height = "";
          p.inner.style.opacity = "";
          if (p.isOpen) scanSliders(true);
          // Section ist zu: Abo zurücksetzen und Slider neu messen – unsichtbar
          else if (closeSubsIn(p.inner)) scanSliders(true);
        }

        /* Eine Schleife bewegt Höhe UND Scroll im selben Frame */
        function go(p, openIt, remember) {
          if (raf) cancelAnimationFrame(raf);

          var y0     = window.pageYOffset;
          var secTop = p.section.getBoundingClientRect().top;
          var secDoc = secTop + y0;
          var docH   = root.scrollHeight;

          if (openIt) {
            if (!p.isOpen) p.back = remember ? secTop : null;
            list.forEach(function (o) {
              if (o !== p && o.isOpen) { o.isOpen = false; o.back = null; }
            });
          }
          var back = p.back;
          p.isOpen = openIt;
          if (!openIt) p.back = null;

          var items = [], delta = 0, shift = 0;
          list.forEach(function (o) {
            var from = o.body.getBoundingClientRect().height;
            var full = o.inner.offsetHeight;
            var to   = o.isOpen ? full : 0;
            if (Math.abs(to - from) < 1 && !o.body.classList.contains("is-animating")) return;
            items.push({ p: o, from: from, to: to, full: full || 1 });
            delta += to - from;
            if (o !== p && docY(o.section) < secDoc) shift += to - from;
          });

          var maxY = Math.max(0, docH + delta - window.innerHeight);
          var yT = openIt ? secDoc + shift - OFFSET
                 : (back !== null ? secDoc + shift - back : y0 + shift);
          yT = Math.min(Math.max(0, yT), maxY);

          items.forEach(function (it) {
            it.p.body.classList.remove("is-open");
            it.p.body.classList.add("is-animating");
            it.p.body.style.height = it.from + "px";
          });
          list.forEach(function (o) {
            o.head.classList.toggle("is-open", o.isOpen);
            o.head.setAttribute("aria-expanded", o.isOpen ? "true" : "false");
          });

          root.classList.add("acc-busy");
          var a = anim = { scroll: true };
          var t0 = performance.now();

          raf = requestAnimationFrame(function step(now) {
            var t = DUR ? Math.min((now - t0) / DUR, 1) : 1;
            var e = ease(t);

            items.forEach(function (it) {
              var h = it.from + (it.to - it.from) * e;
              it.p.body.style.height = h + "px";
              if (FADE) it.p.inner.style.opacity = Math.min(1, (h / it.full) * 1.5);
            });
            if (a.scroll) window.scrollTo(0, y0 + (yT - y0) * e);

            if (t < 1) { raf = requestAnimationFrame(step); return; }
            raf = null;
            items.forEach(function (it) { finish(it.p); });
            root.classList.remove("acc-busy");
          });
        }

        ["wheel", "touchstart"].forEach(function (ev) {
          S.an(window, ev, function (e) {
            if (e.target.closest && e.target.closest(".acc-head")) return;
            if (anim) anim.scroll = false;
          }, { passive: true });
        });

        function accOpen(id) {
          var p = panels[id];
          if (p && !p.isOpen) go(p, true, false);
          return !!p;
        }

        /* ========== B) SLIDER-HÖHE = TATSÄCHLICHER INHALT ========== */

        var MEDIA = /^(IMG|SVG|VIDEO|CANVAS|IFRAME|INPUT|BUTTON|SELECT|TEXTAREA)$/;

        function allSliders() {
          var out = [];
          wurzel.querySelectorAll(".swiper-wrapper").forEach(function (w) {
            var n = w;
            while (n && n !== document.body) {
              if (n.swiper) { if (out.indexOf(n.swiper) === -1) out.push(n.swiper); return; }
              n = n.parentElement;
            }
          });
          return out;
        }

        function wantsFit(el) {
          var n = el;
          while (n && n !== document.body) {
            var v = n.getAttribute && n.getAttribute("data-autoheight");
            if (v !== null && v !== undefined && v !== "") return String(v).trim().toLowerCase() !== "false";
            n = n.parentElement;
          }
          return true;
        }

        // Panel gilt als sichtbar, wenn es offen ist oder gerade animiert
        function subShown(pn) { return !!pn.__open || pn.classList.contains("is-animating"); }

        // Unterkante des tatsächlichen Inhalts im Slide:
        // sichtbare Texte, Bilder, Chevrons – plus ein offenes Abo mit seiner ganzen Box.
        // Was vom Abo überdeckt wird, zählt nicht.
        function contentHeight(slide) {
          var top = slide.getBoundingClientRect().top, max = 0;

          slide.querySelectorAll("*").forEach(function (el) {
            if (el.children.length) return;
            if (el.closest(".sub-faded, .sub-covered")) return;
            var cs = getComputedStyle(el);
            if (cs.display === "none" || cs.visibility === "hidden" || cs.opacity === "0") return;
            var solid = MEDIA.test(el.tagName) || el.classList.contains("acc-caret");
            if (!solid && el.textContent.replace(/ /g, " ").trim() === "") return;
            var r = el.getBoundingClientRect();
            if (!r.height) return;
            var bottom = r.bottom;
            var clip = el.closest("[data-sub-panel]");
            if (clip) {
              if (!subShown(clip)) return;
              bottom = Math.min(bottom, clip.getBoundingClientRect().bottom);
            }
            max = Math.max(max, bottom - top + (parseFloat(cs.marginBottom) || 0));
          });

          // offenes Abo zählt mit seiner ganzen Box – inklusive Abstand und Linie unten
          slide.querySelectorAll("[data-sub-panel]").forEach(function (pn) {
            if (!subShown(pn)) return;
            max = Math.max(max, pn.getBoundingClientRect().bottom - top);
          });

          if (!max) max = slide.scrollHeight;
          return Math.ceil(max + (parseFloat(getComputedStyle(slide).paddingBottom) || 0) + PADDING);
        }

        function fit(sw, instant) {
          if (!sw || sw.destroyed || sw.__skip) return;
          if (sw.__subBusy) return;                         // Abo animiert gerade – nicht dazwischenfunken
          var slide = sw.slides[sw.activeIndex];
          if (!slide || !sw.el.offsetParent) return;

          var h = contentHeight(slide);
          if (!h) return;

          sw.el.style.transition = instant ? "none" : "height " + FIT + "ms cubic-bezier(.65,0,.35,1)";
          sw.el.style.height = h + "px";
          if (instant) { void sw.el.offsetHeight; sw.el.style.transition = ""; }
          log("fit", sw.el.className || sw.el.tagName, "→", h);
        }

        function attachSlider(sw) {
          if (sw.__fit) return;
          sw.__fit = true;

          // kleine Fingerbewegungen beim Tippen nicht als Wischen werten – sonst gehen Klicks verloren
          if (!sw.params.threshold || sw.params.threshold < 6) sw.params.threshold = 6;

          // Unter-Accordions in verlassenen Slides zurücksetzen
          sw.on("slideChangeTransitionEnd", function () { resetSubs(sw); });

          if (!wantsFit(sw.el)) { sw.__skip = true; return; }

          sw.params.autoHeight = false;
          sw.el.classList.add("acc-fit");

          sw.on("slideChangeTransitionStart", function () { fit(sw, false); });
          sw.on("transitionEnd", function () { fit(sw, false); });
          sw.on("touchEnd", function () { setTimeout(function () { fit(sw, false); }, 30); });

          sw.el.querySelectorAll("img").forEach(function (img) {
            if (!img.complete) img.addEventListener("load", function () { fit(sw, true); }, { once: true });
          });

          fit(sw, true);
        }

        function scanSliders(instant) {
          var found = allSliders();
          log("Slider gefunden:", found.length);
          found.forEach(function (sw) {
            if (!sw.__fit) attachSlider(sw);
            else { sw.update(); fit(sw, instant); }
          });
          return found;
        }

        var rt;
        S.an(window, "resize", function () {
          clearTimeout(rt);
          rt = setTimeout(function () { scanSliders(true); }, 200);
        });

        window.accFit = function () { scanSliders(true); };
        S.raeum(function () { try { delete window.accFit; } catch (er) { window.accFit = null; } });

        /* ========== C) SLIDE-LINK IN DER URL ========== */

        function slugOf(el) {
          return (el.getAttribute("data-slide-slug") || "").trim().toLowerCase();
        }

        function findSlide(slug) {
          var all = wurzel.querySelectorAll("[data-slide-slug]");
          for (var i = 0; i < all.length; i++) if (slugOf(all[i]) === slug) return all[i];
          return null;
        }

        function sectionOf(el) {
          var n = el;
          while (n && n !== document.body) {
            if (n.id && IDS.indexOf(n.id) !== -1) return n;
            n = n.parentElement;
          }
          return null;
        }

        function swiperOf(el) {
          var n = el;
          while (n && n !== document.body) {
            if (n.swiper) return n.swiper;
            n = n.parentElement;
          }
          return null;
        }

        function shareUrl(el) {
          var section = sectionOf(el);
          return location.origin + location.pathname +
                 "?" + PARAM + "=" + encodeURIComponent(slugOf(el)) +
                 (section ? "#" + section.id : "");
        }

        var tracked = [];

        function trackSliders() {
          allSliders().forEach(function (sw) {
            if (tracked.indexOf(sw) !== -1) return;
            if (!sw.el.querySelector("[data-slide-slug]")) return;
            tracked.push(sw);
            sw.on("slideChange", function () {
              var slide = sw.slides[sw.activeIndex];
              if (!slide) return;
              var el = slide.hasAttribute("data-slide-slug")
                     ? slide
                     : slide.querySelector("[data-slide-slug]");
              if (el) history.replaceState(history.state, "", shareUrl(el));   // history.state: der Stand des Unterbaus (Barba) bleibt im Eintrag stehen
            });
          });
          log("Slider verbunden:", tracked.length);
        }

        function openFromUrl() {
          var slug = new URLSearchParams(location.search).get(PARAM);
          if (!slug) return;

          var el = findSlide(slug.trim().toLowerCase());
          if (!el) { log("Slide nicht gefunden:", slug); return; }

          var section = sectionOf(el);
          var id = section && section.id;
          var wasOpen = id ? !!(panels[id] && panels[id].isOpen) : true;

          if (id && !wasOpen) accOpen(id);

          setTimeout(function () {
            var slide = el.closest(".swiper-slide") || el;
            var sw = swiperOf(slide);
            if (sw) {
              sw.update();
              var i = [].slice.call(sw.slides).indexOf(slide);
              if (i > -1) sw.slideTo(i, 0);
              fit(sw, true);
            }
            trackSliders();
          }, wasOpen ? 80 : DUR + 120);
        }

        /* ========== E) UNTER-ACCORDION IM SLIDE ========== */

        var subRaf = null, subSw = null;

        // deckende Hintergrundfarbe eines Elements – leer, wenn transparent
        function solidBg(el) {
          var c = getComputedStyle(el).backgroundColor;
          return (c && c !== "transparent" && !/rgba\([^)]*,\s*0\)$/.test(c)) ? c : "";
        }

        // Hintergrundfarbe hinter einem Element – letzte Rückfallebene
        function bgBehind(el) {
          var n = el.parentElement;
          while (n) {
            var c = solidBg(n);
            if (c) return c;
            n = n.parentElement;
          }
          return "#fff";
        }

        // Panels vorbereiten: Balken braucht einen Bezugsrahmen und seine Farbe.
        // Reihenfolge: Farbe des Abo Containers aus dem Designer → WIPE_BG → Hintergrund dahinter
        wurzel.querySelectorAll("[data-sub-panel]").forEach(function (pn) {
          if (getComputedStyle(pn).position === "static") pn.style.position = "relative";
          pn.style.setProperty("--wipe-bg", solidBg(pn) || WIPE_BG || bgBehind(pn));
        });

        // Slider während der Abo-Animation festhalten: keine Höhenanpassung, keine Swiper-Updates
        function holdSlider(sw) {
          if (!sw || sw.__subBusy) return;
          sw.__subBusy = true;
          sw.__origUpdate = sw.update;
          sw.update = function () {};
        }

        function releaseSlider(sw) {
          if (!sw || !sw.__subBusy) return;
          sw.__subBusy = false;
          sw.update = sw.__origUpdate;
          sw.__origUpdate = null;
          sw.update();
        }

        // alle Panels zum Button: gleicher Name, im selben Slide – egal ob über oder unter dem Button
        function subPanelsFor(btn) {
          var name = btn.getAttribute("data-sub-toggle");
          var sel  = name ? '[data-sub-panel="' + CSS.escape(name) + '"]' : "[data-sub-panel]";
          var slide = btn.closest(".swiper-slide");
          if (slide) return [].slice.call(slide.querySelectorAll(sel));
          var n = btn.parentElement;
          while (n && n !== document.body) {
            var hits = n.querySelectorAll(sel);
            if (hits.length) return [].slice.call(hits);
            n = n.parentElement;
          }
          return [];
        }

        function syncSubButtons() {
          wurzel.querySelectorAll("[data-sub-toggle]").forEach(function (b) {
            var on = subPanelsFor(b).some(function (pn) { return pn.__open; });
            b.classList.toggle("is-open", on);
            b.setAttribute("aria-expanded", on ? "true" : "false");
          });
        }

        function finishSub(pn) {
          pn.classList.remove("is-animating");
          pn.classList.toggle("is-open", !!pn.__open);
          pn.style.height = "";
          pn.style.opacity = "";
          pn.style.removeProperty("--band");
        }

        function setSubInstant(pn, open) {
          pn.__open = open;
          finishSub(pn);
        }

        // Element mit eigenem Inhalt: Blatt im Baum oder direkter Text
        function hasOwnContent(el) {
          if (!el.children.length) return true;
          for (var n = el.firstChild; n; n = n.nextSibling) {
            if (n.nodeType === 3 && n.textContent.trim()) return true;
          }
          return false;
        }

        // Alles im Slide, was ein offenes Abo überlagert:
        // unterhalb seiner Oberkante, ausser dem Abo selbst und den Abo-Buttons
        function overlapped(slide, openPanels) {
          if (!openPanels.length) return [];
          var top = Math.min.apply(null, openPanels.map(function (pn) {
            return pn.getBoundingClientRect().top;
          }));
          var btns = [].slice.call(slide.querySelectorAll("[data-sub-toggle]"));
          var out = [];
          slide.querySelectorAll("*").forEach(function (el) {
            if (!hasOwnContent(el)) return;
            if (el.closest("[data-sub-panel]")) return;
            if (btns.some(function (b) { return b.contains(el) || el.contains(b); })) return;
            if (el.getBoundingClientRect().bottom <= top + 1) return;
            out.push(el);
          });
          return out;
        }

        // Überdecktes zurückholen – optional einzelne Elemente behalten
        function unfade(scope, keep) {
          var changed = false;
          [].slice.call(scope.querySelectorAll(".sub-faded, .sub-covered")).forEach(function (el) {
            if (keep && keep(el)) return;
            el.classList.remove("sub-faded", "sub-covered");
            changed = true;
          });
          return changed;
        }

        // Abo in einem Bereich sofort zurücksetzen (z. B. wenn die Section zugeht)
        function closeSubsIn(scope) {
          if (subRaf && subSw && scope.contains(subSw.el)) {
            cancelAnimationFrame(subRaf);
            subRaf = null;
            releaseSlider(subSw);
            subSw = null;
          }
          var changed = unfade(scope);
          scope.querySelectorAll("[data-sub-panel]").forEach(function (pn) {
            if (pn.__open || pn.classList.contains("is-animating")) {
              setSubInstant(pn, false);
              changed = true;
            }
          });
          if (changed) syncSubButtons();
          return changed;
        }

        // verlassene Slides: Abo zu, Normales wieder da
        function resetSubs(sw) {
          var active = sw.slides[sw.activeIndex];
          function inActive(el) { return !!(active && active.contains(el)); }
          sw.el.querySelectorAll("[data-sub-panel]").forEach(function (pn) {
            if (pn.__open && !inActive(pn)) setSubInstant(pn, false);
          });
          unfade(sw.el, inActive);
          syncSubButtons();
        }

        function toggleSub(btn) {
          var targets = subPanelsFor(btn);
          if (!targets.length) return;

          // laufende Animation sauber beenden
          if (subRaf) { cancelAnimationFrame(subRaf); subRaf = null; }
          releaseSlider(subSw);

          var opening = !targets.some(function (pn) { return pn.__open; });
          var slide   = targets[0].closest(".swiper-slide");
          var sw      = slide ? swiperOf(slide) : null;
          var all     = [].slice.call(wurzel.querySelectorAll("[data-sub-panel]"));

          function isLocal(pn) { return targets.indexOf(pn) !== -1 || (slide && slide.contains(pn)); }

          // andere Slides: sofort zurücksetzen
          all.forEach(function (pn) {
            if (isLocal(pn)) return;
            if (pn.__open) setSubInstant(pn, false);
          });
          unfade(document, function (el) { return !!(slide && slide.contains(el)); });

          // im selben Slide: nur die Panels dieses Buttons offen, alle anderen zu
          var local = all.filter(isLocal);
          local.forEach(function (pn) { pn.__open = targets.indexOf(pn) !== -1 ? opening : false; });

          // Start- und Zielhöhen messen
          var items = local.map(function (pn) {
            var from = pn.getBoundingClientRect().height;
            pn.style.height = "auto";
            var full = pn.offsetHeight;
            pn.style.height = from + "px";
            return { pn: pn, from: from, to: pn.__open ? full : 0, full: full || 1 };
          });

          items.forEach(function (it) {
            it.pn.classList.remove("is-open");
            it.pn.classList.add("is-animating");
          });

          // Öffnen: was das Abo überdecken wird, merken (bleibt sichtbar, bis es abgedeckt ist)
          // Schliessen: alles sofort zurück – es liegt noch unter dem Abo und wird freigewischt
          var fadeList = [];
          if (slide) {
            fadeList = overlapped(slide, local.filter(function (pn) { return pn.__open; }));
            unfade(slide, function (el) { return fadeList.indexOf(el) !== -1; });
            fadeList.forEach(function (el) { el.classList.add("sub-covered"); });
          }

          // Zielhöhe des Sliders: Panels kurz auf Ziel setzen, messen, zurück
          var fitOn = !!(sw && sw.__fit && !sw.__skip && slide === sw.slides[sw.activeIndex]);
          var sFrom = 0, sTo = 0;
          if (fitOn) {
            sFrom = sw.el.getBoundingClientRect().height;
            items.forEach(function (it) { it.pn.style.height = it.to + "px"; });
            sTo = contentHeight(slide);
            items.forEach(function (it) { it.pn.style.height = it.from + "px"; });
            sw.el.style.transition = "none";
          }

          // ab hier fasst nur noch diese Schleife den Slider an
          subSw = sw;
          holdSlider(sw);

          // Scroll nur mitnehmen, falls die Seite am Ende kürzer wird
          var delta = fitOn ? sTo - sFrom
                    : items.reduce(function (s, it) { return s + it.to - it.from; }, 0);
          var y0   = window.pageYOffset;
          var maxY = Math.max(0, root.scrollHeight + delta - window.innerHeight);
          var yT   = Math.min(y0, maxY);

          syncSubButtons();

          var t0 = performance.now();
          subRaf = requestAnimationFrame(function step(now) {
            var t = SUB ? Math.min((now - t0) / SUB, 1) : 1;
            var e = ease(t);

            items.forEach(function (it) {
              var h = it.from + (it.to - it.from) * e;
              it.pn.style.height = h + "px";
              // weicher Balken an der Kante: beim Öffnen läuft er mit und verschwindet am Ende,
              // beim Schliessen erscheint er zuerst und zieht nach oben
              it.pn.style.setProperty("--band", it.to > it.from
                ? (t < .8 ? 1 : 1 - phase((t - .8) / .2))
                : (t < .2 ? phase(t / .2) : 1));
            });
            if (fitOn) sw.el.style.height = (sFrom + (sTo - sFrom) * e) + "px";
            if (yT !== y0) window.scrollTo(0, y0 + (yT - y0) * e);

            if (t < 1) { subRaf = requestAnimationFrame(step); return; }
            subRaf = null;
            items.forEach(function (it) { finishSub(it.pn); });
            fadeList.forEach(function (el) { el.classList.add("sub-faded"); });   // jetzt komplett abgedeckt
            if (fitOn) sw.el.style.transition = "";
            releaseSlider(sw);
            subSw = null;
          });
        }

        // Buttons vorbereiten: Rolle, Tastatur, Plus/Minus – und immer über dem Abo-Panel
        wurzel.querySelectorAll("[data-sub-toggle]").forEach(function (btn) {
          btn.setAttribute("role", "button");
          btn.setAttribute("tabindex", "0");
          btn.setAttribute("aria-expanded", "false");
          if (getComputedStyle(btn).position === "static") btn.style.position = "relative";
          btn.style.zIndex = "5";
          var own = btn.querySelector("[data-caret]");
          if (own) useOwnCaret(own);
          else btn.appendChild(CARET_SRC ? makeCaret() : makePlus());
        });

        S.an(document, "click", function (e) {
          var btn = e.target.closest && e.target.closest("[data-sub-toggle]");
          if (!btn) return;
          e.preventDefault();
          toggleSub(btn);
        });

        S.an(document, "keydown", function (e) {
          if (e.key !== "Enter" && e.key !== " ") return;
          var btn = e.target.closest && e.target.closest("[data-sub-toggle]");
          if (!btn) return;
          e.preventDefault();
          toggleSub(btn);
        });

        /* ========== D) START ========== */

        S.an(document, "click", function (e) {
          var link = e.target.closest('a[href*="#"]');
          if (!link) return;
          var id = (link.getAttribute("href") || "").split("#")[1];
          if (id && panels[id]) { e.preventDefault(); go(panels[id], true, true); }
        });

        S.an(window, "hashchange", function () {
          var p = panels[location.hash.slice(1)];
          if (p && !p.isOpen) go(p, true, true);
        });

        var tries = 0;
        (function wait() {
          var found = scanSliders(true);
          if (found.length || tries++ > 40) {
            trackSliders();
            openFromUrl();
            return;
          }
          setTimeout(wait, 200);
        })();

        var start = panels[location.hash.slice(1)];
        if (start) go(start, true, false);
      })();

      // ---------- 10 · SLIDER AM COMPUTER MIT DEM TRACKPAD WISCHEN (zwei Finger seitlich); senkrechtes Scrollen bleibt normal ----------
      // (bis 5.12.2026 das registrierte Webflow-Skript «SwipeDesktop» auf /mechanic)
      (function () {
        function on() {
          wurzel.querySelectorAll('.swiper-wrapper').forEach(function (w) {
            var n = w;
            while (n && n !== document.body) {
              if (n.swiper) {
                var s = n.swiper;
                if (s.mousewheel && !(s.params.mousewheel && s.params.mousewheel.enabled)) {
                  s.params.mousewheel = Object.assign({}, s.params.mousewheel || {}, { enabled: true, forceToAxis: true });
                  s.mousewheel.enable();
                }
                return;
              }
              n = n.parentElement;
            }
          });
        }
        S.an(window, 'load', function () { setTimeout(on, 300); });   // (ist die Seite schon geladen, ruft S.an gleich auf)
      })();
    });
  });
})();

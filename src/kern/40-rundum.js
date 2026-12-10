
  // ============================================================
  // 40 · RUNDUM – was bis 5.12.2026 einzelne Website-Skripte in Webflow waren (je eines pro Seite geladen, 14 Stück), jetzt hier:
  //   MenueWeich 1.16.0 (Schleier, Menü-Links) · GalerieMenue 1.7.0 («zur galerie», «studio») · MenueTipp 1.1.0 · MagnetKnopf 1.3.0 ·
  //   WerkstattMenue 1.0.0 · LeuchtRing 1.1.0 · AuditFixes 1.4.0 · Hochformat 1.0.0 (+ Stil) · ZurueckPosition 1.0.0 · StartseiteVorladen 1.0.0.
  // Verhalten und Werte sind unverändert übernommen; die Erklärungen und Verläufe der einzelnen Teile stehen im Repo unter
  // archiv/umbau-2026-12-05/repo-vorher/ und archiv/webflow-skripte/. Die Stellwerte des Menüs stehen weiter im Website-Footer, Block «MENÜ» (--menu-…).
  // einmal(): läuft ein einziges Mal je Dokument.   rundum(c, S, K): läuft für jede Seite.
  // ============================================================
  // Seit 10.12.2026 (Hugo): Die Auswahl der Werkstatt ist die Startseite «/», das Studio liegt unter /studio.
  var STUDIO = '/studio', WEICHE = '/';
  var GALERIEN = [['/creator-projects/', '/creator'], ['/singer-projects/', '/singer'], ['/model/', '/model-2027']];
  var unterwegs = false, ort = {};

  function menueDauer() { var v = getComputedStyle(R).getPropertyValue('--menu-bg-dur'); return reduziert ? 0 : parseFloat(v) * (v.indexOf('ms') > -1 ? 1 : 1000) || 650; }
  function istStart(u) { return u.origin === location.origin && pfad(u.href) === STUDIO; }

  function einmal() {
    // ----- Schleier hinter dem Menü (MenueWeich): liegt direkt an <html>, nach <body>, unter Menü und Knopf. Nur Lage und Höhe kommen von hier,
    //       das Aussehen steht im Website-Footer (.mw-veil). Er steht nicht fest am Bildschirm (Safari 26 lässt feste Ebenen nicht unter seine Leisten).
    var V = D.createElement('div'), VS = V.style, offen = false, vT = 0;
    V.className = 'mw-veil'; V.setAttribute('data-hs-fest', ''); R.insertBefore(V, D.body.nextSibling);
    function lege() {
      var k = D.querySelector('.menu-toggle-wrap'), t; VS.height = 0;   // erst 0: der Schleier selbst darf die Seite nicht länger machen
      t = Math.max(0, window.scrollY - 120); VS.top = t + 'px';
      VS.height = Math.min(R.scrollHeight, window.scrollY + window.innerHeight + 120) - t + 'px'; VS.zIndex = k ? getComputedStyle(k).zIndex : 9;
    }
    new MutationObserver(function () {
      var o = R.classList.contains('menu-open'); if (o === offen) return; offen = o; clearTimeout(vT);
      if (o) { lege(); if (pfad(location.href) !== STUDIO) startVorladen(); } else vT = setTimeout(function () { VS.height = 0; }, menueDauer() + 150);
    }).observe(R, { attributes: true, attributeFilter: ['class'] });
    window.addEventListener('resize', function () { if (offen) lege(); });

    // ----- Links im Menü. Ganz vorne abgefangen (Fenster, Capture), damit das Menü stehen bleibt, bis der Abgang es mitnimmt.
    window.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('.menu-panel a[href], [data-menu-panel] a[href]');
      if (!a || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || e.button > 0) return;
      var u; try { u = new URL(a.href, location.href); } catch (x) { return; }
      if (u.origin !== location.origin) return;   // WhatsApp, E-Mail: Sache des Browsers
      e.preventDefault(); e.stopImmediatePropagation();
      var p = pfad(u.href), zu = D.querySelector('[data-menu-close]');
      var klasseWeg = function () { R.classList.remove('menu-open'); };
      // gleiche Seite: Menü schliessen; zeigt der Link auf einen Abschnitt (#About …), dorthin gleiten (Hugo 4.12.2026, 09:21)
      if (p === pfad(location.href)) {
        if (zu) zu.click();
        var h = u.hash && D.getElementById(decodeURIComponent(u.hash.slice(1)));
        if (h) h.scrollIntoView({ behavior: reduziert ? 'auto' : 'smooth' });
        return;
      }
      if (unterwegs) return;
      // «studio» (Hugo 25.11.2026, 09:34): Die Seite schaltet ab wie ein Röhren-TV, dann die Startseite mit ihrer Ladeanimation.
      // Das Menü bleibt offen stehen, bis die Maske zu ist (2.12.2026).
      if (p === STUDIO) {
        unterwegs = true;
        hs.merker.removeItem('hp-return'); hs.merker.removeItem('hp-backin');   // Hugo 09:47: studio = normaler Aufbau, Alchemist zuerst
        var heim = function () { hs.geh(u.href, { art: 'crt' }); };
        if (reduziert) { klasseWeg(); heim(); return; }
        hs.tipp();   // Eintrag im Verlauf jetzt, im Tipp (siehe 30-wechsel.js)
        hs.crt.aus(function () { hs.crt.punktAus(heim); }, klasseWeg);
        return;
      }
      // «zur galerie» auf einer Projektseite (Hugo 25.11.2026, 08:55): Fernseher aus, die Galerie öffnet mit Lichtpunkt und Knall
      if (a.__hsGalerie) {
        unterwegs = true;
        var zurGalerie = function () { hs.geh(u.href, { art: 'crt' }); };
        if (reduziert) { klasseWeg(); zurGalerie(); return; }
        hs.tipp();
        hs.crt.aus(zurGalerie, klasseWeg);
        return;
      }
      // «zurück» (ZurueckPosition): Liegt das Ziel im Verlauf direkt davor, geht es wirklich zurück (Ort und Slide stimmen dann wieder)
      if (/^\s*zur(ü|ue)ck\s*$/i.test(a.textContent)) {
        var vor = window.barba && window.barba.history.previous, davor = vor ? pfad(vor.url) : '';
        if (!davor) { try { davor = pfad(new URL(D.referrer).href); } catch (x) {} }
        if (davor === p && history.length > 1) { if (zu) zu.click(); history.back(); return; }
      }
      // jede andere Seite: Menü schliessen, warten, bis die Unschärfe weg ist, dann wechseln (die alte Seite blendet aus)
      unterwegs = true;
      if (zu) zu.click();
      hs.tipp();
      setTimeout(function () { hs.geh(u.href, { art: 'fade' }); }, menueDauer());
    }, true);

    // ----- Startseite vorladen, sobald das Menü aufgeht oder ein Link zur Startseite berührt wird (StartseiteVorladen)
    var warm = 0;
    function startVorladen() {
      if (warm) return; warm = 1;
      hs.vorladen(STUDIO).then(function (r) {
        if (!r || !r.html) return;
        var x = new DOMParser().parseFromString(r.html, 'text/html');
        [].slice.call(x.querySelectorAll('[data-hp] img'), 0, 10).forEach(function (i) {
          var p = new Image(), s = i.getAttribute('data-hs-srcset') || i.getAttribute('srcset'); p.sizes = '100vw'; if (s) p.srcset = s;
          p.src = i.getAttribute('data-hs-src') || i.getAttribute('src');
        });
      });
    }
    window.addEventListener('pointerdown', function (e) {
      var a = e.target.closest && e.target.closest('a[href]');
      if (a && pfad(location.href) !== STUDIO) { try { if (istStart(new URL(a.href, location.href))) startVorladen(); } catch (x) {} }
    }, true);

    // ----- Menu / Close reagieren auch, wenn die Seite noch nachrollt (MenueTipp, Hugo 29.11.2026: das iPhone schluckt dann den Klick)
    var tipp = null;
    function knopf(e) { return e.target && e.target.closest ? e.target.closest('[data-menu-open],[data-menu-close]') : null; }
    window.addEventListener('touchstart', function (e) { var b = knopf(e); tipp = b && e.touches.length === 1 ? { b: b, x: e.touches[0].clientX, y: e.touches[0].clientY, t: Date.now() } : null; }, { passive: true, capture: true });
    window.addEventListener('touchend', function (e) {
      if (!tipp) return;
      var b = tipp.b, t = e.changedTouches[0], ok = Math.abs(t.clientX - tipp.x) < 12 && Math.abs(t.clientY - tipp.y) < 12 && Date.now() - tipp.t < 700; tipp = null;
      if (!ok || e.cancelable === false) return;
      e.preventDefault(); b.click();
    }, { passive: false, capture: true });
    window.addEventListener('touchcancel', function () { tipp = null; }, { passive: true, capture: true });

    // ----- Ort merken, an dem ein Link angetippt wurde (ZurueckPosition): Zurück landet an derselben Stelle und auf demselben Slide
    D.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('a[href]');
      if (!a || a.closest('[data-menu-panel]')) return;
      var u; try { u = new URL(a.href, location.href); } catch (x) { return; }
      if (u.origin !== location.origin || u.pathname === location.pathname) return;
      var s = a.closest('.swiper-slide');
      ort[idx] = { h: a.href, i: gleiche(a.href).indexOf(a), t: a.getBoundingClientRect().top, y: window.scrollY,
        s: s ? (s.getAttribute('data-swiper-slide-index') || [].indexOf.call(s.parentElement.children, s)) : null };
    }, true);

    // ----- Leuchtring um «Kurze / Ausführliche Website» im Menü (LeuchtRing, Hugo 29.11.2026)
    stil('@property --hs-a{syntax:"<angle>";inherits:false;initial-value:0deg}' +
      '.menu-top>a{position:relative;overflow:visible!important;isolation:isolate}' +
      '.menu-top>a::before,.menu-top>a::after{content:"";position:absolute;border-radius:inherit;pointer-events:none;opacity:0;' +
      'background:conic-gradient(from var(--hs-a),rgba(25,211,218,0) 0 38%,rgba(25,211,218,.12) 58%,rgba(25,211,218,.45) 76%,#6ff3f6 86%,rgba(235,255,255,.95) 89%,rgba(95,243,245,.45) 93%,rgba(25,211,218,0) 99%);' +
      '-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask:linear-gradient(#000 0 0) content-box exclude,linear-gradient(#000 0 0);' +
      'animation:hsTurn 9s cubic-bezier(.65,0,.35,1) 1s infinite,hsFade 9s cubic-bezier(.37,0,.63,1) 1s infinite}' +
      '.menu-top>a::before{inset:-3px;padding:3px;z-index:1}' +
      '.menu-top>a::after{inset:-10px;padding:10px;filter:blur(8px);z-index:-1}' +
      '@keyframes hsTurn{0%{--hs-a:0deg}45%,100%{--hs-a:360deg}}' +
      '@keyframes hsFade{0%{opacity:0}12%{opacity:1}30%{opacity:1}50%,100%{opacity:0}}' +
      '.menu-top>a::after{animation-name:hsTurn,hsFadeG}@keyframes hsFadeG{0%{opacity:0}12%{opacity:.7}30%{opacity:.7}50%,100%{opacity:0}}' +
      '@media (prefers-reduced-motion:reduce){.menu-top>a::before,.menu-top>a::after{animation:none;opacity:.6;--hs-a:200deg}}' +
      'html.hp-crt-on{transition:none!important}' +   // Fernseher-Aus ohne grauen Grund (MenueTipp)
      'html.hs-tausch,html.hs-tausch body{transition:none!important}');   // Seitenwechsel: siehe alteWeg

    magnet(); hochformat();
  }
  function stil(css) { var s = D.createElement('style'); s.setAttribute('data-hs-fest', ''); s.textContent = css; D.head.appendChild(s); return s; }
  function gleiche(h) { return [].slice.call(D.querySelectorAll('a[href]')).filter(function (l) { return l.href === h; }); }

  // ---------- Seite kommt aus dem Hintergrund wieder (früher: pageshow nach Zurück) ----------
  function rundumWeiter() {
    unterwegs = false;
    // MenueTipp (Hugo 29.11.2026, 01:25): Nach «studio» und Zurück blieb das unsichtbare Menü liegen (Klasse menu-open entfernt, Panel noch
    // display: flex); sein Close lag über dem Menu-Knopf. Beim Zeigen der Seite räumen.
    var auf = function () {
      if (R.classList.contains('menu-open')) return;
      var p = D.querySelector('[data-menu-panel]');
      if (p && p.style.display) { p.style.display = ''; p.setAttribute('aria-hidden', 'true'); if ('inert' in p) p.inert = true; }
    };
    auf(); setTimeout(auf, 60);
  }

  // ---------- je Seite ----------
  function rundum(c, S, K) {
    unterwegs = false;
    var hier = pfad(location.href), panel = D.querySelector('[data-menu-panel]');
    // «Werkstatt» im Menü über «studio» (WerkstattMenue, Hugo 28.11.2026). Nicht auf Startseite, /mechanic und den Alchemist-Seiten.
    if (panel && !(hier === STUDIO || hier === WEICHE || hier === '/mechanic' || /^\/alchemist(-kurz)?$|^\/alchemist-projects\//.test(hier))) {
      var l = panel.querySelector('.menu-list:not(.is-contact)');
      if (l && !l.querySelector('a[href="' + WEICHE + '"]')) { var w = D.createElement('a'); w.className = 'grey is-menu'; w.href = WEICHE; w.textContent = 'Werkstatt'; l.appendChild(w); }
    }
    // AuditFixes 1.4.0 (Audit 25.11.2026): Bildansicht als Fenster gekennzeichnet, unsichtbare H1 auf den Galerien, «zum studio» heisst «studio»,
    // «More Projects» ohne die Karte der eigenen Seite (leere und #-Links zählen nicht, 1.12.2026)
    [].forEach.call(D.querySelectorAll('[data-pg-lb]'), function (x) { x.setAttribute('role', 'dialog'); x.setAttribute('aria-modal', 'true'); x.setAttribute('aria-label', 'Image viewer'); });
    var lib = c.querySelector('[data-lib]');
    if (lib && !c.querySelector('h1')) {
      var h = D.createElement('h1'); h.textContent = (D.title || '').replace(/\s+/g, ' ').trim();
      h.style.cssText = 'position:absolute;width:1px;height:1px;margin:-1px;padding:0;overflow:hidden;clip:rect(0 0 0 0);clip-path:inset(50%);white-space:nowrap;border:0';
      lib.insertBefore(h, lib.firstChild);
    }
    [].forEach.call(D.querySelectorAll('[data-menu-panel] a, .menu-panel a'), function (a) { if (a.children.length === 0 && a.textContent.trim().toLowerCase() === 'zum studio') a.textContent = 'studio'; });
    if (!lib) [].forEach.call(c.querySelectorAll('.w-dyn-item a[href]'), function (a) {
      var hr = (a.getAttribute('href') || '').trim(), p = '';
      if (!hr || hr.charAt(0) === '#') return;
      try { p = pfad(new URL(hr, location.href).href); } catch (e) { return; }
      if (p === hier && a.querySelector('img')) (a.closest('.w-dyn-item') || a).style.display = 'none';
    });
    // «zur galerie» statt «zurück» im Menü der Projektseiten von Creator, Singer und Model (GalerieMenue). Alchemist-Projekte bleiben, wie sie sind.
    var treffer = GALERIEN.filter(function (r) { return location.pathname.indexOf(r[0]) === 0; })[0];
    if (panel && treffer) {
      var g = [].filter.call(panel.querySelectorAll('a[href]'), function (x) { try { return pfad(new URL(x.getAttribute('href'), location.href).href) === treffer[1]; } catch (e) { return false; } })[0];
      if (g) {
        g.textContent = 'zur galerie'; g.setAttribute('aria-label', 'Zurück zur Galerie'); g.__hsGalerie = true;
        var auf = D.querySelector('[data-menu-open]'); if (auf) auf.addEventListener('click', function () { hs.vorladen(treffer[1]); });
      }
    }
    // Zurück: an die Stelle, wo der Link angetippt wurde (ZurueckPosition). Die Rollposition hat der Wechsel schon gesetzt; das hier gleicht nach,
    // wenn die Seite fertig aufgebaut ist, und stellt den Slide wieder ein.
    var d = K.zurueck && ort[idx];
    if (d) S.zeit(function () {
      var gl = gleiche(d.h), a = gl[d.i] || gl[0];
      if (!a) { window.scrollTo(0, d.y); return; }
      var s = a.closest('.swiper-slide'), b = s && s.parentElement && s.parentElement.parentElement;
      if (b && b.swiper && d.s !== null) { var n = parseInt(d.s, 10); if (b.swiper.params.loop) b.swiper.slideToLoop(n, 0); else b.swiper.slideTo(n, 0); }
      window.scrollTo(0, window.scrollY + a.getBoundingClientRect().top - d.t);
    }, 380);
  }

  // ---------- Magnet-Knopf (MagnetKnopf 1.3.0, Hugo 25.11.2026): Nur mit Maus. Menü- und Close-Knopf werden weich zur Maus gezogen. ----------
  function magnet() {
    if (!window.matchMedia('(hover: hover) and (pointer: fine)').matches || reduziert) return;
    var SEL = '[data-menu-open],[data-menu-close]';
    var PULL = 0.95,    // Anteil des Mauswegs, den der Knopf mitgeht (Hugo 25.11., 08:12)
        RANGE = 170,    // Anziehung beginnt so weit ausserhalb des Knopfs (px)
        EASE = 0.075;   // Weichheit (Anteil pro Bild bei 60 fps; kleiner = weicher)
    var mx = -1e5, my = -1e5, raf = 0, last = 0, list = [], mT = 0;
    function collect() {
      list = list.filter(function (o) { return o.el.isConnected; });
      [].forEach.call(D.querySelectorAll(SEL), function (el) {
        for (var i = 0; i < list.length; i++) if (list[i].el === el) return;
        var cs = getComputedStyle(el);   // Übergang auf «all» im Designer: translate davon ausnehmen, sonst läuft der Knopf dem Magnet hinterher
        if (/all|translate/.test(cs.transitionProperty)) {
          el.style.transitionProperty = cs.transitionProperty + ',translate'; el.style.transitionDuration = cs.transitionDuration + ',0s';
          el.style.transitionTimingFunction = cs.transitionTimingFunction + ',linear'; el.style.transitionDelay = cs.transitionDelay + ',0s';
        }
        list.push({ el: el, x: 0, y: 0 });
      });
    }
    function tick(t) {
      raf = 0;
      var dt = last ? Math.min(3, (t - last) / 16.67) : 1; last = t;
      var k = 1 - Math.pow(1 - EASE, dt), more = false;
      list.forEach(function (o) {
        var r = o.r, tx = 0, ty = 0;
        if (r && r.w) {
          var dx = mx - r.x, dy = my - r.y;
          var ex = Math.max(0, Math.abs(dx) - r.w / 2) / RANGE, ey = Math.max(0, Math.abs(dy) - r.h / 2) / RANGE;
          var e = Math.min(1, Math.sqrt(ex * ex + ey * ey)), f = 1 - e * e * (3 - 2 * e);
          tx = dx * PULL * f; ty = dy * PULL * f;
        }
        o.x += (tx - o.x) * k; o.y += (ty - o.y) * k;
        if (Math.abs(tx - o.x) < .05 && Math.abs(ty - o.y) < .05) { o.x = tx; o.y = ty; } else more = true;
        o.el.style.translate = (o.x || o.y) ? o.x.toFixed(2) + 'px ' + o.y.toFixed(2) + 'px' : '';
      });
      if (more) raf = requestAnimationFrame(tick); else last = 0;
    }
    function kick() { if (!raf) raf = requestAnimationFrame(tick); }
    // Hugo 30.11.2026 (gemessen am MacBook): Lage der Knöpfe höchstens alle 0.25 s messen, und zwar bei der Mausbewegung, nicht im Takt.
    function measure(force) {
      var now = performance.now(); if (!force && now - mT < 250) return; mT = now;
      collect();
      list.forEach(function (o) { var r = o.el.getBoundingClientRect(); o.r = { x: r.left + r.width / 2 - o.x, y: r.top + r.height / 2 - o.y, w: r.width, h: r.height }; });
    }
    window.addEventListener('mousemove', function (e) { mx = e.clientX; my = e.clientY; measure(); kick(); }, { passive: true });
    window.addEventListener('resize', function () { mT = 0; }, { passive: true });
    D.addEventListener('mouseout', function (e) { if (!e.relatedTarget) { mx = my = -1e5; kick(); } });
    window.addEventListener('blur', function () { mx = my = -1e5; kick(); });
    window.addEventListener('scroll', function () { measure(true); kick(); }, { passive: true });
  }

  // ---------- Hochformat-Hinweis (Hugo 26.11.2026): Handy quer → «Handy bitte senkrecht halten». Das Element gibt es nur im Querformat
  //            (Safari 26 färbt sonst die Leiste unten, siehe Stilanleitung). ----------
  function hochformat() {
    stil('.hs-rot{position:fixed;inset:0;z-index:2147483647;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6vh;' +
      'background:radial-gradient(90% 120% at 50% 42%,#fff 0%,#eceff7 100%);opacity:0;transition:opacity .6s cubic-bezier(.22,1,.36,1);touch-action:none;-webkit-user-select:none;user-select:none}' +
      '.hs-rot.on{opacity:1}' +
      '.hs-rot b{position:relative;width:20vh;height:38vh;border:1.5px solid rgba(110,100,165,.55);border-radius:3.6vh;perspective:50vh;animation:hsP 3.8s cubic-bezier(.6,0,.1,1) infinite}' +
      '.hs-rot i{position:absolute;left:50%;top:50%;width:2px;height:27vh;margin:-13.5vh 0 0 -1px;border-radius:2px;background:currentColor;box-shadow:0 0 1vh currentColor;' +
      'transform:translateX(calc(var(--k)*1.9vh));animation:hsL 3.8s cubic-bezier(.6,0,.1,1) infinite;animation-delay:calc(var(--k)*45ms - 160ms)}' +
      '.hs-rot p{margin:0;font-weight:400;font-size:max(15px,4.6vh);line-height:1.2;letter-spacing:.02em;color:#000;transform:translateY(2.5vh);transition:transform .9s cubic-bezier(.22,1,.36,1)}' +
      '.hs-rot.on p{transform:none}' +
      '@keyframes hsP{0%{transform:rotate(-90deg);opacity:0}8%{opacity:1}12%{transform:rotate(-90deg)}48%{transform:rotate(0)}86%{opacity:1}100%{transform:rotate(0);opacity:0}}' +
      '@keyframes hsL{0%,12%{transform:translateX(calc(var(--k)*1.9vh))}' +
      '30%{transform:translateX(calc(var(--k)*.5vh)) rotate(calc(var(--k)*13deg)) rotateX(calc(var(--k)*22deg))}' +
      '52%,100%{transform:translateX(calc(var(--k)*1.9vh))}}' +
      '@media (prefers-reduced-motion:reduce){.hs-rot b,.hs-rot i{animation:none}}');
    var C = ['#96dcf5', '#c3b2fa', '#f8bed7', '#fae4b4'], mq = window.matchMedia('(orientation:landscape) and (pointer:coarse) and (max-height:540px)'), el, t;
    function show() {
      clearTimeout(t);
      if (!el) {
        el = D.createElement('div'); el.className = 'hs-rot'; el.setAttribute('role', 'alert'); el.setAttribute('data-hs-fest', '');
        var h = '<b aria-hidden="true">';
        for (var k = -3; k < 4; k++) h += '<i style="--k:' + k + ';color:' + C[(k + 3) % 4] + '"></i>';
        el.innerHTML = h + '</b><p>Handy bitte senkrecht halten</p>';
        el.style.fontFamily = getComputedStyle(D.body).fontFamily;
        el.addEventListener('touchmove', function (e) { e.preventDefault(); }, { passive: false });
        R.appendChild(el); void el.offsetWidth;
      }
      el.classList.add('on');
    }
    function hide() { if (!el) return; el.classList.remove('on'); t = setTimeout(function () { el.remove(); el = null; }, 650); }
    function f() { if (mq.matches) show(); else hide(); }
    if (mq.addEventListener) mq.addEventListener('change', f); else mq.addListener(f);
    f();
  }

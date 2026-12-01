  function init(root) {
    if (root.__hp) return;
    root.__hp = true;
    var html = document.documentElement;
    var stage = root.querySelector('.hp-stage');
    if (!stage) return;
    var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    // ---------- Messanzeige ?hp-ms=1 (30.11.2026): Zahlen vom echten Gerät, zum Ablesen aus einer Bildschirmaufnahme ----------
    //   js    Rechenzeit der Seite je Bild (Mittel / grösste der letzten 30), in ms
    //   bild  Abstand der Bilder (Mittel / grösster), dahinter wie viele der letzten 30 über 20 ms lagen
    //   dann die letzten Ereignisse mit den Abständen der 10 Bilder danach: ab = Finger setzt auf, los = losgelassen (nach Wischen),
    //   auf / zu = Textfläche, knopf = Close-Knopf springt hoch, schrift = «Galerie öffnen» schreibt sich, vorl = Galerie wird vorgeladen
    var MS = /[?&]hp-ms=1/.test(location.search) ? { d: [], j: [], ev: [], n: 0 } : null;
    var PV = {};   // Varianten der Selbst-Messung (?hp-probe=1, siehe 18z-probe.js); sonst leer
    try { var gMo = /[?&]hp-go=(\w+)/.exec(location.search); if (gMo) PV.go = gMo[1]; } catch (er) {}   // Prüfhilfe: ?hp-go=pre zeigt eine Variante des Einschreibens zum Anschauen
    function msMark(name) { if (!MS) return; MS.ev.push({ n: name, d: [] }); if (MS.ev.length > 7) MS.ev.shift(); }
    if (MS) (function () {
      var el = document.createElement('pre'), lastT = 0;
      el.style.cssText = 'position:fixed;left:4px;top:44%;z-index:99999;margin:0;padding:3px 5px;font:10px/1.3 ui-monospace,Menlo,monospace;letter-spacing:0;text-transform:none;color:#3f6;background:#000;pointer-events:none;white-space:pre';
      document.body.appendChild(el);
      function avg(a) { var s = 0; for (var i = 0; i < a.length; i++) s += a[i]; return a.length ? s / a.length : 0; }
      (function loop() {
        requestAnimationFrame(function (t) {
          if (lastT) { var d = t - lastT; MS.d.push(d); if (MS.d.length > 30) MS.d.shift(); MS.ev.forEach(function (e) { if (e.d.length < 10) e.d.push(Math.round(d)); }); }
          lastT = t;
          if (++MS.n % 6 === 0) el.textContent = 'js   ' + avg(MS.j).toFixed(1) + '/' + (MS.j.length ? Math.max.apply(0, MS.j) : 0).toFixed(0) +
            '\nbild ' + avg(MS.d).toFixed(1) + '/' + (MS.d.length ? Math.max.apply(0, MS.d) : 0).toFixed(0) + ' >20: ' + MS.d.filter(function (x) { return x > 20; }).length + ' von ' + MS.d.length +
            MS.ev.map(function (e) { return '\n' + (e.n + '      ').slice(0, 7) + e.d.join(' '); }).join('');
          loop();
        });
      })();
    })();
    // Hugo 25.11. (10:56): «Galerie öffnen» / «Werkstatt betreten» schreiben sich beim Erscheinen Buchstabe für Buchstabe
    // ein, wie der Hinweis im Hintergrund der Galerie (von unten aus der Unschärfe, links nach rechts, Pfeil zuletzt)
    var HP_PEARL = ['#96dcf5', '#c3b2fa', '#f8bed7', '#fae4b4', '#a5e8d7'];   // Hirsch-Perlmutt kräftig (Webflow-Sammlung «Hirsch-Perlmutt»)
    function goSplit(label, txt) {
      label.textContent = '';
      for (var i = 0; i < txt.length; i++) {
        var c = document.createElement('span'); c.className = 'hp-ch'; c.textContent = txt.charAt(i); label.appendChild(c);
      }
      var a = label.closest ? label.closest('a') : null; if (a) a.setAttribute('aria-label', txt);
    }
    // Hugo 11:06: erst animieren, wenn der Knopf wirklich sichtbar ist (lange Texte: erst wenn er beim Scrollen ins Bild kommt),
    // frühestens zum ursprünglichen Zeitpunkt. Bis dahin sind die Buchstaben unsichtbar (hp-go-wait).
    var goIO = ('IntersectionObserver' in window) ? new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        var a = e.target; if (!e.isIntersecting || !a.classList.contains('hp-go-wait')) return;
        var rest = (a.__goT || 0) - performance.now();
        goIn(a, rest > 0 ? rest : CONFIG.goScrollDelay);   // Hugo 11:09: kommt er erst beim Scrollen ins Bild, kurz danach
      });
    }, { threshold: 1 }) : null;   // ganz im Bild
    var noGo = /[?&]hp-schrift=0/.test(location.search);   // Prüfhilfe: ?hp-schrift=0 – «Galerie öffnen» steht sofort da, ohne Einschreiben (zum Vergleichen)
    function goArm(a, wait) {
      if (!a) return;
      if (noGo || PV.noGo || !CONFIG.goAnim || reduce || !goIO || !a.animate) { a.classList.remove('hp-go-wait'); return; }
      a.__goT = performance.now() + wait; a.classList.add('hp-go-wait');
      goIO.unobserve(a); goIO.observe(a);   // neu beobachten: ist er schon sichtbar, meldet sich der Beobachter sofort
    }
    function goIn(a, base) {
      if (a) a.classList.remove('hp-go-wait');
      if (noGo || PV.noGo || !CONFIG.goAnim || reduce || !a || !a.animate) return;
      msMark('schrift');
      // Variante 'fade' (Hugo 1.12., 12:08: «einfach mit einem div und fade»): der ganze Link blendet als ein Stück ein
      if (PV.go === 'fade') { try { a.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 600, delay: base, easing: 'cubic-bezier(.22,1,.36,1)', fill: 'backwards' }); } catch (er) {} return; }
      var last = 0, els = [];
      [].forEach.call(a.querySelectorAll('.lib-sort-label .hp-ch, .lib-sort-arrow'), function (c, i) {
        if (c.closest('.hp-go-sh')) return;
        // Hugo 26.11. (23:37): wie der Hinweis in der Galerie (galerie.js setHint) – jeder Buchstabe kommt aus der Unschärfe
        // von unten (0.42 s, .22,1,.36,1, 18 ms versetzt) und schimmert dabei 1 s in Hirsch-Perlmutt mit Schein (.6em → .4em).
        // Die Unschärfe ist ein Schein der Buchstabenfarbe statt filter: blur (filter auf jedem Buchstaben liess das About am
        // Handy ruckeln, 25.11. 18:19). Vorher: ohne Unschärfe, 0.9 s, Schein .5em.
        var pc = HP_PEARL[i % HP_PEARL.length], d = base + i * 18, fin = getComputedStyle(c).color, gm = PV.go || '';
        last = Math.max(last, d + 1000); els.push(c);
        // (gm: Varianten der Selbst-Messung ?hp-probe=1 – '' = wie immer)
        if (gm !== 'glow') try { c.animate([{ opacity: 0, transform: 'translateY(.35em)' }, { opacity: 1, transform: 'translateY(0)' }],
          { duration: 420, delay: d, easing: 'cubic-bezier(.22,1,.36,1)', fill: 'backwards' }); } catch (er) {}
        if (gm === 'rise') return;
        if (gm === 'keep') c.style.willChange = 'transform, opacity';
        if (gm === 'pre') {
          // Schein vorgemalt: zwei Kopien des Buchstabens (Perlmutt mit Schein, Endfarbe) liegen über ihm, nur ihre Deckkraft läuft
          var txt = c.textContent;
          var mk = function (css) { var e = document.createElement('i'); e.setAttribute('aria-hidden', 'true'); e.textContent = txt; e.style.cssText = 'position:absolute;left:0;top:0;font-style:normal;pointer-events:none;' + css; c.appendChild(e); return e; };
          c.style.position = 'relative'; c.style.color = 'transparent';
          var g = mk('color:' + pc + ';text-shadow:0 0 .5em ' + pc), f = mk('color:' + fin);
          try {
            g.animate([{ opacity: 0 }, { opacity: 1, offset: 0.25 }, { opacity: 1, offset: 0.4 }, { opacity: 0 }], { duration: 1000, delay: d, easing: 'ease-out', fill: 'both' });
            f.animate([{ opacity: 0 }, { opacity: 0, offset: 0.4 }, { opacity: 1 }], { duration: 1000, delay: d, easing: 'ease-out', fill: 'both' });
          } catch (er) {}
          return;
        }
        try { c.animate(gm === 'nosh' ? [{ color: 'rgba(255,255,255,0)' }, { color: pc, offset: 0.25 }, { color: pc, offset: 0.4 }, { color: fin }] :
            [{ color: 'rgba(255,255,255,0)', textShadow: '0 0 4px ' + pc }, { color: pc, textShadow: '0 0 .6em ' + pc, offset: 0.25 },
            { color: pc, textShadow: '0 0 .4em ' + pc, offset: 0.4 }, { color: fin, textShadow: '0 0 0 transparent' }],
          { duration: 1000, delay: d, easing: 'ease-out', fill: 'backwards' }); } catch (er) {}
      });
      // nach dem letzten Buchstaben alles auf einmal zurücksetzen (Varianten 'keep' und 'pre')
      if (PV.go === 'keep' || PV.go === 'pre') { var pg = PV.go; setTimeout(function () { els.forEach(function (c) {
        if (pg === 'keep') c.style.willChange = '';
        else { [].slice.call(c.querySelectorAll('i')).forEach(function (e) { e.remove(); }); c.style.color = ''; c.style.position = ''; }
      }); }, last + 60); }
    }
    var deskMQ = window.matchMedia('(min-width: ' + CONFIG.desk + 'px) and (hover: hover) and (pointer: fine)');
    var links = {};
    try { links = JSON.parse(root.getAttribute('data-hp-links') || '{}'); } catch (e) {}

    var intro = root.querySelector('.hp-intro');
    var inText = intro && intro.querySelector('.hp-intro-text');
    var inClose = intro && intro.querySelector('.hp-intro-close');

    var slides = [].slice.call(root.querySelectorAll('.hp-slide')).map(function (el, i) {
      function q(s) { return el.querySelector(s); }
      var link = q('a.hp-d-link'), name = el.getAttribute('data-name') || '';
      var title = q('.hp-title');
      var col = el.getAttribute('data-color') || '';
      if (title && col) title.style.color = col.replace(/,\s*[\d.]+\s*\)\s*$/, ', 1)');
      var img = q('.hp-img');
      if (img) { img.loading = 'eager'; img.setAttribute('draggable', 'false'); }
      stage.appendChild(el);
      var s = {
        el: el, i: i, media: q('.hp-media'), title: title, img: img,
        name: name, label: title ? title.textContent.trim() : name,
        intro: q('.hp-d-intro') ? q('.hp-d-intro').innerHTML : '',
        btn: q('.hp-d-btn') ? q('.hp-d-btn').textContent.trim() : '',
        href: links[name] || (link ? link.getAttribute('href') : ''),
        o: 0, ov: 0, tw: 0
      };
      // Textspalte für den Desktop
      var side = document.createElement('div'); side.className = 'hp-side'; side.setAttribute('aria-hidden', 'true');
      var sin = document.createElement('div'); sin.className = 'hp-side-in';
      var txt = inText ? inText.cloneNode(false) : document.createElement('div');
      txt.removeAttribute('id'); txt.innerHTML = s.intro;
      var sbox = document.createElement('div'); sbox.className = 'hp-side-box'; sbox.appendChild(txt);
      sin.appendChild(sbox);
      if (s.href) {
        // Link zur Galerie im Stil von „Alle Projekte ↓“ (wie im About am Handy), Pfeil nach rechts
        var a = document.createElement('a'); a.className = 'lib-sort hp-info-go';
        a.href = s.href; a.tabIndex = -1;
        var al = document.createElement('span'); al.className = 'lib-sort-label';
        var ar = document.createElement('span'); ar.className = 'lib-sort-arrow'; ar.setAttribute('aria-hidden', 'true'); ar.textContent = '\u2192';
        a.appendChild(al); a.appendChild(ar); goSplit(al, s.btn || 'Galerie öffnen');
        a.addEventListener('click', function (e) { if (!e.metaKey && !e.ctrlKey && !e.shiftKey && !e.altKey) { e.preventDefault(); e.stopPropagation(); go(s.href); } });
        sin.appendChild(a); s.sideLink = a;
      }
      side.appendChild(sin); el.appendChild(side);
      s.side = side; s.sideIn = sin;
      return s;
    });
    var n = slides.length;
    if (!n) return;


    var desk = deskMQ.matches;
    root.classList.toggle('is-desk', desk);


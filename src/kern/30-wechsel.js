
  // ============================================================
  // 30 · SEITENWECHSEL
  // Reihenfolge jedes Wechsels (Lehre vom 5.12.2026: Bewegung gehört auf eine Seite, die gerade nichts zu tun hat):
  //   1. ABGANG auf der ruhenden alten Seite. Den spielt die Seite selbst (Fernseher aus, Bildflug, Auswahl klappt auf) und ruft danach
  //      S.geh(Adresse, { art }). Ein gewöhnlicher Link hat keinen Abgang.
  //   2. TAUSCH, sobald die neue Seite UND ihr Skript geladen sind: alte Seite stoppen (oder die Galerie in den Hintergrund legen),
  //      neues Element «Seite» einsetzen, Kopf der Seite nachziehen, Skript der neuen Seite starten. Alles in einem Zug, ohne Bild dazwischen.
  //   3. AUFTRITT der neuen Seite: ihr eigener, wie nach einem frischen Laden.
  // Die sichtbaren Übergänge sind die Regeln aus dem Website-Footer, Block «SEITENWECHSEL» (::view-transition-…): dieselben wie vor dem
  // Umbau, nur läuft der Seitenübergang des Browsers jetzt innerhalb eines Dokuments (document.startViewTransition). Arten:
  //   crt   unter dem Lichtpunkt des Fernsehers: harter Schnitt im Schwarz (zur Auswahl /alchemist: die Seite blendet darüber ein)
  //   bild  Galerie ↔ Projekt nach dem Bildflug: die neue Seite steht sofort, die alte blendet darüber aus
  //   fade  Menü-Links: die alte Seite blendet aus, dann steht die neue
  //   ohne Art: sofortiger Tausch. Ein Browser ohne die Funktion tauscht immer sofort (wie vor dem Umbau Firefox).
  // ============================================================
  var STELL = {
    zeitlimit: 10000,   // so lange darf eine Seite laden (ms); danach lädt der Browser sie ganz normal
    bildWarten: 700,    // Art «bild»: so lange wartet die alte Seite höchstens auf das Titelbild der neuen (ms)
    halten: 2           // so viele verlassene Seiten bleiben im Hintergrund erhalten (siehe «SEITEN IM HINTERGRUND»)
  };
  var LIVE = /^(www\.)?hugosophian\.studio$/;
  var jetzt = null;       // die Seite, die gerade zu sehen ist: { ns, S, modul, container, pfad, K, idx }
  // SEITEN IM HINTERGRUND. Vor dem Umbau legte der Browser jede verlassene Seite in seinen Speicher (bfcache) und holte sie bei Zurück und Vor
  // genau so wieder, wie sie verlassen wurde: offene Vorschau in der Galerie, aufgeklappter Abschnitt der Werkstatt, Stand der Slider, Rollposition.
  // Seit die Website in einem Dokument läuft, gibt es das nicht mehr von selbst. Darum hält der Unterbau die zuletzt verlassenen Seiten selbst
  // (STELL.halten Stück): angehalten und aus dem Dokument genommen. Zurück oder Vor auf ihren Eintrag im Verlauf setzt sie wieder ein.
  var halte = [];         // Seiten im Hintergrund, die älteste zuerst: { …wie jetzt, idx, roll }
  var wieder = null;      // die Seite, die bei diesem Wechsel aus dem Hintergrund zurückkommt
  var plan = null;        // was die alte Seite für den nächsten Wechsel angemeldet hat (S.geh)
  var roll = {}, verlassen = {}, idx = 0;   // je Eintrag im Verlauf: Rollposition und Art, mit der er verlassen wurde
  var ansage = null, erste = true;

  var letzter = null;   // Barbas Stand des aktuellen Eintrags im Verlauf
  function pfad(u) { try { return new URL(u, location.href).pathname.replace(/\/$/, '') || '/'; } catch (e) { return ''; } }
  function leise(f) { try { return f && f(); } catch (e) { if (window.console) console.error('[hs]', e); } }
  function melde(was, daten) { (hs.mess || []).forEach(function (f) { leise(function () { f(was, daten); }); }); }
  hs.pfad = pfad;

  // ---------- Die neue Seite lesen, ohne dass ihre Fotos losladen ----------
  // Barba liest die neue Seite mit innerHTML in ein Element des laufenden Dokuments. Jedes <img src> darin beginnt sofort zu laden,
  // auch die Fotos in voller Grösse, die die Foto-Logik (Website-Head) sonst anhält. Darum bekommen alle Bilder der neuen Seite ihre
  // Adresse erst zurück, wenn die Seite eingesetzt ist: zuerst die Foto-Logik (pgK.neu), dann der Rest (bilderFrei).
  function halt(html) {
    return html.replace(/<img\b[^>]*>/gi, function (t) { return t.replace(/\s(src|srcset)=/gi, ' data-hs-$1='); });
  }
  function bilderFrei(c) {
    [].forEach.call(c.querySelectorAll('img[data-hs-srcset],img[data-hs-src]'), function (i) {
      var s = i.getAttribute('data-hs-srcset'), u = i.getAttribute('data-hs-src');
      if (s !== null) { i.setAttribute('srcset', s); i.removeAttribute('data-hs-srcset'); }
      if (u !== null) { i.setAttribute('src', u); i.removeAttribute('data-hs-src'); }
    });
  }
  // Links aus dem CMS sind volle Adressen auf hugosophian.studio. Auf webflow.io und seit 10.12.2026 auf veloalchemist.ch (Hauptadresse)
  // blieben sie sonst nicht auf dieser Website.
  function links(c) {
    if (LIVE.test(location.hostname)) return;
    [].forEach.call(c.querySelectorAll('a[href^="https://hugosophian.studio"],a[href^="https://www.hugosophian.studio"]'), function (a) {
      try { var u = new URL(a.getAttribute('href')); a.setAttribute('href', u.pathname + u.search + u.hash); } catch (e) {}
    });
  }

  // ---------- Kopf der Seite nachziehen (Barba tauscht nur den Container) ----------
  var KOPF = 'meta[name="description"],meta[property^="og:"],meta[name^="twitter:"],meta[name="robots"],meta[name="theme-color"],link[rel="canonical"],script[type="application/ld+json"],meta[http-equiv="content-language"]';
  function kopf(doc) {
    var w = doc.documentElement.getAttribute('data-wf-page'); if (w) R.setAttribute('data-wf-page', w);
    D.body.className = doc.body.className;   // z. B. body-project-images: macht den Body der Projektseiten zu Flex
    [].forEach.call(D.head.querySelectorAll(KOPF), function (e) { e.remove(); });
    [].forEach.call(doc.head.querySelectorAll(KOPF), function (e) { D.head.appendChild(D.importNode(e, true)); });
    // Stile aus dem Seiten-Head (Webflow → Seite → Custom code): Sie sind auf ihre Seite begrenzt (html[data-hs="…"]) und bleiben darum stehen.
    var da = {};
    [].forEach.call(D.querySelectorAll('style'), function (s) { da[s.textContent] = 1; });
    [].forEach.call(doc.head.querySelectorAll('style'), function (s) {
      if (da[s.textContent]) return;
      var n = D.createElement('style'); n.textContent = s.textContent; n.setAttribute('data-hs-fest', ''); D.head.appendChild(n);
    });
  }

  // ---------- Eine Seite starten ----------
  function seiteStart(c, ns, K) {
    var S = Leben(ns, c);
    jetzt = { ns: ns, S: S, modul: null, container: c, pfad: pfad(location.href), K: K, idx: (history.state && history.state.index) || 0 };
    hs.S = S; hs.an = S.an;
    R.setAttribute('data-hs', ns);
    R.lang = c.getAttribute('lang') || hs.lang0;   // /mechanic trägt lang="de" am Element «Seite» (Designer)
    if (K.neu) {
      links(c);
      if (window.pgK && window.pgK.neu) leise(function () { window.pgK.neu(c); });
      bilderFrei(c);
    } else { links(c); S.uebernimm(hs.l); hs.l = []; }
    if (hs.dienstLief !== c && hs.dienste) leise(function () { hs.dienste(c); });   // Website-Footer: Menü bauen, Menü, Menü-Knopf
    leise(function () { rundum(c, S, K); });
    modulStart();
  }
  function modulStart() {
    var f = hs.m[jetzt.ns];
    if (!f || jetzt.modul) return;
    jetzt.modul = leise(function () { return f(jetzt.S, jetzt.container, jetzt.K); }) || {};
    melde('start', { ns: jetzt.ns });
  }
  hs.da = function (n) { if (jetzt && n === jetzt.ns) modulStart(); };   // das Skript der Seite kam erst nach dem Unterbau an
  function stoppen(x) {
    leise(x.modul && x.modul.stopp); x.S.stopp();
    if (x.container.parentNode) x.container.remove();
  }

  // ---------- Fokus und Ansage (WCAG 2.2: Wer nicht sieht, erfährt den Seitenwechsel) ----------
  function fokus() {
    if (!ansage) {
      ansage = D.createElement('div'); ansage.setAttribute('aria-live', 'polite'); ansage.setAttribute('data-hs-fest', '');
      ansage.style.cssText = 'position:absolute;width:1px;height:1px;margin:-1px;padding:0;overflow:hidden;clip:rect(0 0 0 0);clip-path:inset(50%);white-space:nowrap;border:0';
      D.body.appendChild(ansage);
    }
    ansage.textContent = D.title;
    var z = jetzt.container.querySelector('h1') || D.body;
    if (!z.hasAttribute('tabindex')) { z.setAttribute('tabindex', '-1'); z.style.outline = 'none'; }
    leise(function () { z.focus({ preventScroll: true }); });
  }

  // ---------- Wechsel anmelden ----------
  // plan: { art: 'crt' | 'bild' | 'fade' }. Ohne Unterbau-Fähigkeit (fremde Adresse, Barba läuft gerade) lädt der Browser normal.
  // DER EINTRAG IM VERLAUF ENTSTEHT IM TIPP (5.12.2026, Hugos Aufnahme 20:50, Chrome am iPhone: «Zurück» vom Projekt landete auf der Startseite
  // statt in der Galerie). WebKit (Safari und Chrome am iPhone) überspringt beim Zurück-Knopf und beim Zurück-Wischen Einträge, die eine Seite
  // ohne Tipp in den Verlauf schreibt (Schutz gegen gekaperte Zurück-Knöpfe; history.back() im Code ist davon nicht betroffen, darum sahen es
  // die Test-Browser nicht). Ein Wechsel mit Abgang (Fernseher, Bildflug, Weiche) schrieb seinen Eintrag erst nach dem Abgang, rund 1 s nach
  // dem Tipp, aus dem Ende einer Animation heraus: Für WebKit ist das «ohne Tipp».
  // Darum zwei Schritte: hs.tipp() gleich im Klick legt den Eintrag an (noch mit der alten Adresse, man sieht nichts davon). Der nächste
  // Wechsel (hs.geh nach dem Abgang oder ein gewöhnlicher Link) füllt ihn mit Adresse und Stand der neuen Seite, statt einen zweiten anzulegen
  // (barbaStart: history.add). Geht jemand während des Abgangs zurück, gilt der Wechsel als abgesagt: hs.geh lädt die Seite dann frisch.
  var vorgemerkt = null, eintragIm = null;   // eintragIm: kam der Eintrag des laufenden Wechsels im Tipp zustande? (für die Mess-Anzeige)
  function imTipp() { var e = window.event; return !!(e && e.isTrusted && /^(click|pointerup|touchend|mouseup|keydown)$/.test(e.type)); }
  hs.tipp = function () {
    var b = window.barba;
    if (vorgemerkt || !b || !jetzt || b.transitions.isRunning) return;
    leise(function () { b.history.add(location.href, 'barba'); vorgemerkt = { im: imTipp() }; });
  };
  hs.geh = function (href, p) {
    var u; try { u = new URL(href, location.href); } catch (e) { return; }
    var b = window.barba, v = vorgemerkt;
    if (v && v.weg) { vorgemerkt = null; location.reload(); return; }   // während des Abgangs ging jemand zurück: abgesagt, Seite frisch
    if (!b || !jetzt || u.origin !== location.origin || b.transitions.isRunning) {
      vorgemerkt = null;
      if (v) location.replace(u.href); else location.href = u.href;   // der Eintrag vom Tipp ist schon da: füllen statt einen zweiten anlegen
      return;
    }
    plan = p || {};
    b.go(u.href);
  };
  // Seite und Skript schon holen, bevor getippt wird (ersetzt die früheren Vorlader der einzelnen Seiten)
  hs.vorladen = function (href) {
    var u; try { u = new URL(href, location.href); } catch (e) { return Promise.resolve(); }
    if (!window.barba || u.origin !== location.origin || pfad(u.href) === pfad(location.href)) return Promise.resolve();
    leise(function () { window.barba.prefetch(u.href); });
    var e = window.barba.cache.get(u.href);
    return Promise.resolve(e && e.request).then(function (r) { var n = nsVon(r && r.html); if (n && hs.lade) hs.lade(n).catch(function () {}); return r; }, function () {});
  };
  function nsVon(html) { var m = /data-barba-namespace="([^"]*)"/.exec(html || ''); return m ? m[1] : ''; }

  // ---------- 1. und 2.: Abgang und Tausch ----------
  function abgang(d) {
    var p = d.__plan = plan || {}; plan = null;
    var ziel = pfad(d.next.url.href);
    d.__zurueck = /^(back|forward|popstate)$/.test(d.trigger);
    d.__t0 = performance.now();
    d.__tipp = d.__zurueck ? null : eintragIm; eintragIm = null;
    melde('abgang', { nach: ziel, art: p.art || '' });
    roll[idx] = window.pageYOffset; verlassen[idx] = p.art || '';
    // Zurück oder Vor auf einen Eintrag, dessen Seite im Hintergrund liegt: Sie kommt wieder, wie sie verlassen wurde.
    // Nach einem Bildflug als «bild» (das Bild fliegt in der Galerie heim, während das Projekt ausblendet).
    var zielIdx = (history.state && history.state.index) || 0;
    wieder = null;
    if (d.__zurueck) halte.forEach(function (h) { if (h.idx === zielIdx && h.pfad === ziel) wieder = h; });
    if (wieder && !p.art && wieder.ns === 'galerie' && jetzt.K && jetzt.K.flug) p.art = 'bild';
    var e = window.barba.cache.get(d.next.url.href);
    return Promise.resolve(e && e.request).then(function (r) {
      var nsNeu = nsVon(r && r.html);
      return Promise.resolve(hs.lade && hs.lade(nsNeu)).then(null, function () {}).then(function () {   // (hs.lade kommt aus dem Website-Head; ohne ihn, z. B. auf der Testseite, gibt es nichts zu laden)
        // VORAB: Braucht das Skript der Seite noch fremde Dateien (z. B. /mechanic: Swiper), meldet es sie unter hs.vorab an. Höchstens 4 s darauf warten.
        var v = hs.vorab && hs.vorab[nsNeu];
        return v ? Promise.race([v, new Promise(function (r) { setTimeout(r, 4000); })]).then(null, function () {}) : 0;
      }).then(function () { return nsNeu; });
    }).then(function (nsNeu) {
      d.__t1 = performance.now();
      return new Promise(function (ok) {
        d.__eintritt = new Promise(function (r) { d.__fertig = r; });
        function tausch() { alteWeg(d, nsNeu); ok(); return d.__eintritt; }
        // crt ist sonst ein harter Schnitt im Schwarz: Dafür braucht es kein Abbild der Seite (spart am iPhone Zeit). Nur die Auswahl /alchemist
        // blendet über dem Lichtpunkt ein.
        var zeigen = p.art === 'bild' || p.art === 'fade' || (p.art === 'crt' && nsNeu === 'alchemist');
        if (zeigen && D.startViewTransition && !reduziert) {
          var k = 'hs-vt-' + p.art; R.classList.add(k);
          d.__vt = D.startViewTransition(tausch);
          var ab = function () { R.classList.remove(k); };
          d.__vt.finished.then(ab, ab);
        } else tausch();
      });
    });
  }
  function alteWeg(d, nsNeu) {
    var a = jetzt;
    // Für den Augenblick des Tauschs laufen an <html> und <body> keine Übergänge: Sonst blendete z. B. der schwarze Grund einer Projektseite
    // (ps-dark, 1 s) sichtbar in die nächste Seite hinein. Nach einem frischen Laden gab es das nie.
    R.classList.add('hs-tausch'); requestAnimationFrame(function () { requestAnimationFrame(function () { R.classList.remove('hs-tausch'); }); });
    if (window.pgK && window.pgK.leer) window.pgK.leer();   // Foto-Warteschlange der alten Seite fällt weg
    if (wieder) halte.splice(halte.indexOf(wieder), 1);
    // Ein neuer Weg (Link, kein Zurück/Vor) schneidet den Verlauf nach der aktuellen Seite ab: Was dort im Hintergrund lag, ist nicht mehr erreichbar.
    if (!d.__zurueck) halte = halte.filter(function (h) { if (h.idx > a.idx) { stoppen(h); return false; } return true; });
    // Die Seite, die man verlässt, bleibt, wie sie ist, und wartet im Hintergrund (siehe oben «SEITEN IM HINTERGRUND»)
    leise(a.modul && a.modul.pause); a.roll = window.pageYOffset; a.S.ruh(); a.container.remove();
    halte.push(a);
    while (halte.length > STELL.halten) stoppen(halte.shift());
  }

  // ---------- 2. und 3.: neue Seite einsetzen und starten ----------
  function auftritt(d) {
    var p = d.__plan, doc = new DOMParser().parseFromString(d.next.html || '', 'text/html');
    idx = (history.state && history.state.index) || 0;
    letzter = history.state;   // Stand dieses Eintrags im Verlauf (für Sprünge zu Ankern, siehe barbaStart)
    var hinter = !!wieder;
    var K = { von: d.current.url.path || '', art: p.art || '', flug: !!p.flug, zurueck: d.__zurueck, neu: true, roll: d.__zurueck ? (roll[idx] || 0) : 0 ,
      uebergang: d.__vt ? d.__vt.finished.then(null, function () {}) : null };   // läuft ein Seitenübergang des Browsers, ist er hier zu Ende (z. B. /alchemist: Text erst danach)
    leise(function () { kopf(doc); });
    if (wieder) {
      jetzt = wieder; wieder = null; hs.S = jetzt.S; hs.an = jetzt.S.an;
      R.setAttribute('data-hs', jetzt.ns); R.lang = jetzt.container.getAttribute('lang') || hs.lang0;
      jetzt.S.weiter(function () { window.scrollTo(0, jetzt.roll || 0); });   // erst die Rollposition, dann erfährt es die Seite (pageshow)
      leise(rundumWeiter);
      leise(function () { if (jetzt.modul && jetzt.modul.weiter) jetzt.modul.weiter(K); });
    } else {
      window.scrollTo(0, K.roll);
      seiteStart(d.next.container, d.next.namespace, K);
      if (!jetzt.modul && hs.fehl) hs.fehl(jetzt.ns);   // Skript der Seite kam nicht: Notanzeige der Seite
    }
    // Fernseher: Der Lichtpunkt stand über dem Tausch. Zurück auf eine Seite, die mit dem Fernseher verlassen wurde: Sie blendet aus dem Schwarz ein
    // (Hugo 30.11.2026, 15:15). Ausnahme wie vor dem Umbau: Startseite und Galerie aus dem Hintergrund stehen sofort da (gemessen am alten Stand,
    // 5.12.2026: Beide stellten den Fernseher selbst zurück, bevor das gemeinsame Einblenden ihn sah). Starten sie neu, blenden auch sie ein.
    var sofort = hinter && (jetzt.ns === 'start' || jetzt.ns === 'galerie');
    if (d.__zurueck && verlassen[idx] === 'crt' && hs.crt && !hs.crt.da() && !sofort) hs.crt.an(); else if (hs.crt) hs.crt.weg();
    leise(function () { if (window.Webflow) { window.Webflow.destroy(); window.Webflow.ready(); } });   // Webflows eigene Teile (aktueller Link, Anker)
    leise(fokus);
    // (Kein Warten auf ein Bild des Browsers an dieser Stelle: Solange der Seitenübergang auf den Tausch wartet, malt der Browser nicht,
    // requestAnimationFrame käme nie und der Übergang bräche nach 4 s ab. Gemessen im Test-Chrome, 5.12.2026.)
    var los = function () { d.__fertig(); };
    if (p.art === 'bild' && jetzt.modul && jetzt.modul.bereit) {   // «nie leer ankommen»: Die alte Seite bleibt stehen, bis das Titelbild hier gemalt ist
      Promise.race([jetzt.modul.bereit, new Promise(function (r) { setTimeout(r, STELL.bildWarten); })]).then(los, los);
    } else d.__fertig();
    d.__t2 = performance.now();
    melde('wechsel', { von: K.von, nach: jetzt.pfad, art: p.art || '', vt: !!d.__vt, laden: Math.round(d.__t1 - d.__t0), tausch: Math.round(d.__t2 - d.__t1), hintergrund: hinter, zurueck: d.__zurueck, tipp: d.__tipp });
    return d.__vt ? d.__vt.finished.then(null, function () {}) : undefined;
  }

  function barbaStart() {
    var b = window.barba;
    D.body.setAttribute('data-barba', 'wrapper');   // Barba sucht den Rahmen nur im laufenden Dokument: darum hier und nicht 29-mal im Designer
    if ('scrollRestoration' in history) history.scrollRestoration = 'manual';
    var roh = b.request.bind(b);
    b.request = function () { return roh.apply(null, arguments).then(function (r) { if (r && r.html) r.html = halt(r.html); return r; }); };
    b.hooks.nextAdded(function (d) {   // gleich nach dem Einsetzen, noch vor dem ersten Bild: die Seite aus dem Hintergrund statt der frisch gelesenen
      if (wieder) { d.next.container.replaceWith(wieder.container); d.next.container = wieder.container; }
    });
    // VERLAUF ABSICHERN. Barba liest bei Zurück und Vor aus jedem Eintrag des Verlaufs seinen Stand (index, states). Einträge ohne diesen Stand
    // entstehen, wenn der Browser selbst zu einem Anker springt (#abschnitt). Träfe Barba von einer anderen Seite aus auf so einen Eintrag,
    // schriebe es mitten im Zurück einen neuen Eintrag (Barba 2.10.3: history.change → add → pushState) und «Vor» ginge verloren. Darum:
    // 1. Nach einem Sprung zum Anker bekommt der neue Eintrag den Stand der Seite. 2. Kommt doch ein Eintrag ohne Stand, sieht Barba ihn nicht:
    //    Ist es dieselbe Seite, passiert nichts; ist es eine andere, lädt der Browser sie ganz (Notausgang).
    // Eigene Einträge einer Seite (z. B. /alchemist-kurz: Sperre gegen das Zurück-Wischen) tragen den Stand selbst weiter.
    window.addEventListener('hashchange', function () {
      if (!(history.state && history.state.index != null) && letzter) leise(function () { history.replaceState(letzter, ''); });
    });
    // Der Eintrag vom Tipp (hs.tipp) wird gefüllt statt verdoppelt: Der nächste Eintrag, den Barba anlegen will, ersetzt ihn.
    var addAlt = b.history.add;
    b.history.add = function (url, trigger, action, data) {
      var v = vorgemerkt;
      if (v && !action) { vorgemerkt = null; if (!v.weg) action = 'replace'; }
      if (action !== 'replace' || (v && !v.weg)) eintragIm = v && !v.weg ? v.im : imTipp();
      return addAlt.call(this, url, trigger, action, data);
    };
    window.addEventListener('popstate', function (e) {   // vor b.init angehängt: läuft vor Barbas eigenem Zuhörer
      if (vorgemerkt) vorgemerkt.weg = true;   // Zurück oder Vor, während ein Eintrag vom Tipp noch offen war: Der Wechsel ist abgesagt
      if (e.state && e.state.index != null) return;
      e.stopImmediatePropagation();
      if (jetzt && pfad(location.href) !== jetzt.pfad) location.reload();
    });
    b.init({
      timeout: STELL.zeitlimit, preventRunning: true,
      // Ein Klick, den eine Seite schon selbst behandelt hat (eigener Abgang), gehört nicht Barba. data-hs-voll am Link: immer ganz laden.
      prevent: function (o) { return !!(o.event && o.event.defaultPrevented) || !!(o.el && o.el.closest && o.el.closest('[data-hs-voll]')); },
      transitions: [{ name: 'hs', leave: abgang, enter: auftritt }]
    });
    idx = (history.state && history.state.index) || 0;
    letzter = history.state;
  }

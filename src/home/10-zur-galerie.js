    // ---------- Zur Galerie ----------
    // Hugo 24.11.: Auf dem Weg zu einer Galerie (Creator, Singer, Model) schaltet die Seite ab wie ein alter Röhrenfernseher.
    // Das Bild klappt zu einer hellen Linie zusammen (Blitz am Horizont), die Linie schlägt immer schneller zu einem
    // Lichtpunkt zusammen. Der Punkt bleibt stehen, bis die Galerie da ist; dort fällt er in sich zusammen und explodiert
    // (galerie.js). Seit 28.11.2026 (Hugo 13:55: «sobald das Studio verlassen wird, immer die TV-Animation») auch auf dem Weg zum
    // Alchemist (Auswahl /alchemist). Dort blendet die Seite aus dem Schwarz mit dem Punkt ein (Seiten-Head der Auswahl, hs-vt-crt).
    var CRT = {
      paths:    ['/creator', '/singer', '/model-2027'],   // Seiten mit galerie.js
      off:      ['/', '/alchemist', '/alchemist-kurz', '/mechanic']   // weitere Ziele mit TV-Animation (ohne Vorladen der Galerie); «/» = Auswahl der Werkstatt, seit 10.12.2026 Startseite
    };
    // Der Fernseher selbst (schwarze Maske, Linie, Lichtpunkt und seine Stellwerte) steht seit dem Umbau auf Barba.js (5.12.2026) einmal im
    // Unterbau: kern.js, Teil 20 (hs.crt).
    // Zurück aus der Galerie: Die Startseite lag im Hintergrund (der Unterbau hält verlassene Seiten wie früher der Speicher des Browsers) und
    // meldet sich mit «pageshow». Der Unterbau stellt den Fernseher zurück; hier schliesst das About sofort, damit man beim Bild des Bereichs
    // landet (Hugo 25.11., 07:20), nicht im About. Lag sie nicht mehr im Hintergrund, startet sie neu: siehe «wieder» in 03-init.js.
    var tvWeg = false;   // diese Seite wurde mit dem Fernseher verlassen
    S.an(window, 'pageshow', function (e) {
      if (!e.persisted) return;
      S.merker.removeItem('hp-return');   // nur für ein frisches Laden gedacht
      var back = tvWeg; tvWeg = false; if (back) infoInstantClose();
    });
    // Galerie vorladen (Hugo 25.11.: «muss die Galerie im Voraus laden»): sobald ein Bereich geöffnet wird,
    // holt die Homepage die Galerie-Seite, ihr Skript und alle Titelbilder in derselben Grösse wie dort.
    // Beim Tippen auf «Galerie öffnen» ist dann alles im Speicher, der Lichtpunkt steht nur noch kurz.
    var warmed = {};
    function warmGallery(href) {
      if (!href || href === '#') return;
      var to = ''; try { to = new URL(href, location.href).pathname.replace(/\/$/, '') || '/'; } catch (er) { return; }
      if (CRT.paths.indexOf(to) < 0 || warmed[to]) return;
      warmed[to] = true;
      // Seite und Skript der Galerie holt der Unterbau (ein Speicher für alle Wechsel); hier die Titelbilder in derselben Grösse wie dort.
      if (!window.hs || !hs.vorladen) return;
      hs.vorladen(href).then(function (r) { var t = r && r.html; if (!t) return; quiet(function () {   // Lesen erst in einer wirklich ruhigen Lücke (siehe quiet)
        msMark('vorl');
        var x = new DOMParser().parseFromString(t, 'text/html');
        var adr = function (im, n) { return im.getAttribute('data-hs-' + n) || im.getAttribute(n); };   // der Unterbau hält Bild-Adressen in gelesenen Seiten an (data-hs-src)
        // Audit 25.11.: nur die Bilder dieses Bereichs (die Seite enthält auch die der anderen, galerie.js blendet sie aus)
        var sec = x.querySelector('[data-lib]'), fold = sec && sec.getAttribute('data-lib-folder');
        [].filter.call(x.querySelectorAll('[data-lib] img.lib-img'), function (im) {
          if (!fold) return true;
          var a = im.closest('a[href]'), pth = '';
          try { pth = new URL(a.getAttribute('href'), location.href).pathname; } catch (er) {}
          return pth.indexOf(fold) === 0;
        }).slice(0, 40).forEach(function (im) {
          var p = new Image();
          p.sizes = '(max-width: 767px) 60vw, 30vw';   // gleiche Bildgrösse wie in galerie.js (SIZES), damit der Speicher trifft
          if (adr(im, 'srcset')) p.srcset = adr(im, 'srcset');
          var src = adr(im, 'src'), sm = window.pgLib ? window.pgLib(src) : src;   // seit 3.12.2026 dieselbe kleinere Version, die die Galerie zeigt (Website-Head, Block «GALERIE-KARTEN»)
          if (sm !== src) p.onerror = function () { p.onerror = null; p.src = src; };   // die Version fehlt → Original, wie in der Galerie
          p.src = sm;
        });
      }); }).catch(function () {});
    }
    function go(href) {
      if (!href) return;
      var to = ''; try { to = new URL(href, location.href).pathname; } catch (er) {}
      if (!to) return;
      var clean = to.replace(/\/$/, '') || '/';
      S.merker.setItem('hp-return', clean);   // kommt man zurück, startet die Seite bei diesem Bereich (siehe 04-titel.js)
      if (!reduce && (CRT.paths.indexOf(clean) > -1 || CRT.off.indexOf(clean) > -1)) {
        if (window.hs && hs.vorladen) hs.vorladen(href);   // Seite schon jetzt laden, damit der Punkt nicht lange steht
        tvWeg = true;
        S.tipp();   // Eintrag im Verlauf jetzt, im Tipp (der Wechsel selbst kommt erst nach dem Fernseher)
        hs.crt.aus(function () { S.geh(href, { art: 'crt' }); });
        return;
      }
      S.geh(href, { art: 'fade' });
    }


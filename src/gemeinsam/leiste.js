/* GEMEINSAMER BAUSTEIN Scroll-Leiste «Perlmutt unter Seide»  (window.hsLeiste)
   Hugos Scroll-Leiste von der Startseite (Effekt-Bibliothek 08, 25.11.2026: «wunderschön»): eine Pille, die von unten weich in einen
   hellen, seidigen Stoff drückt. Perlmutt-Wolken (Eis-Cyan, Flieder, Rosé, Champagner) und ein Seidenglanz wandern nur mit dem Scrollen.
   Zieht man über das Ende hinaus (Gummiband am iPhone), dampft der Griff weich ein. Gedacht für hellen Grund.
   Seit 4.12.2026 als gemeinsamer Baustein, weil die Vorschau der Galerie sie auch braucht (Hugo 09:06: «meine hübsche Scrolling-Leiste
   verwenden»). Der Code ist der von home.js (makeSbar), nur mit eigenen Klassennamen (hs-sbar).
   Die Startseite benutzt noch ihre eigene Kopie (src/home/19-start.js, Klassen hp-sbar): beim nächsten Umbau dort auf diesen Baustein umstellen.

   Gebrauch:   var l = window.hsLeiste(host);     // host: positioniertes Element, das NICHT mitscrollt; die Leiste liegt darin
               l.set(x, y, h, scrollTop, scrollHeight, clientHeight, aktiv);   // Lage in px relativ zu host; aktiv = gerade gescrollt (kräftiger)
               l.hide();
   Sichtbar ist sie nur, wenn der Inhalt länger ist als sein Bereich. */
(function () {
  'use strict';
  if (window.hsLeiste) return;
  var css = document.createElement('style');
  css.setAttribute('data-hs-fest', '');   // entsteht beim Laden des Skripts, nicht beim Start einer Seite: Der Unterbau darf ihn nicht mit einer Seite abräumen (siehe schrift.js)
  css.textContent = '.hs-sbar{position:absolute;width:4px;opacity:0;transition:opacity .4s ease;pointer-events:none}.hs-sbar.is-on{opacity:.85}.hs-sbar.is-on.is-active{opacity:1}'
    + '.hs-sbar i{position:absolute;left:-9px;width:22px;top:0;will-change:transform;background-color:transparent;'
    + '-webkit-mask-image:radial-gradient(ellipse 50% 50% at 50% 50%,#000 38%,transparent 100%);mask-image:radial-gradient(ellipse 50% 50% at 50% 50%,#000 38%,transparent 100%)}';
  (document.head || document.documentElement).appendChild(css);
  var PEARL = ['rgba(150,220,245,.95)', 'rgba(195,178,250,.9)', 'rgba(248,190,215,.85)', 'rgba(250,228,180,.9)'], PEARL_SP = [.55, -.35, .8, -.6];
  // Stoff-Buckel quer zur Leiste: Licht auf dem Kamm (links der Mitte), Schatten an der rechten Flanke, leichte Falte links am Fuss
  var BUMP = 'linear-gradient(to right, rgba(255,255,255,0) 34%, rgba(255,255,255,.9) 43%, rgba(255,255,255,0) 52%),'   // Kamm im Licht
    + 'linear-gradient(to right, rgba(110,100,165,0) 50%, rgba(110,100,165,.2) 60%, rgba(110,100,165,.07) 78%, rgba(110,100,165,0) 100%),'   // Flanke rechts, Stoff zieht weit aus
    + 'linear-gradient(to right, rgba(110,100,165,0) 0%, rgba(110,100,165,.06) 20%, rgba(110,100,165,.1) 33%, rgba(110,100,165,0) 41%),';   // Stoff-Falte links am Fuss
  window.hsLeiste = function (host) {
    var bar = document.createElement('div'); bar.className = 'hs-sbar'; bar.setAttribute('aria-hidden', 'true');
    var th = document.createElement('i'); bar.appendChild(th); host.appendChild(bar);
    var actT = 0, last = { };
    return {
      el: bar,
      set: function (x, y, h, st, sh, ch, active) {
        var on = sh > ch + 2 && h > 40; bar.classList.toggle('is-on', on); if (!on) return;
        if (last.x !== x || last.y !== y || last.h !== h) { bar.style.left = x.toFixed(1) + 'px'; bar.style.top = y.toFixed(1) + 'px'; bar.style.height = h.toFixed(1) + 'px'; last = { x: x, y: y, h: h }; }
        var tl = Math.max(36, h * ch / sh), mx = sh - ch, p = Math.max(0, Math.min(1, st / mx));
        // über Anfang oder Ende hinaus gezogen: Der Griff dampft dezent ein (höchstens 40 %, weich auslaufend) und bleibt am Rand
        var ov = st < 0 ? -st : (st > mx ? st - mx : 0), len = tl * (1 - 0.4 * (1 - Math.exp(-ov / 90)));
        th.style.height = (len + 16).toFixed(1) + 'px'; th.style.transform = 'translate3d(0,' + ((st > mx ? h - len : (h - tl) * p) - 8).toFixed(1) + 'px,0)';
        // Perlmutt-Wolken: vier blasse Wolken, jede wandert mit eigenem Tempo und eigener Richtung (über das Ende hinaus schneller)
        var sv = st + (st > mx ? 1 : -1) * ov * 2.4, img = '';
        for (var k = 0; k < 4; k++) {
          var yy = (((30 + k * 25 + sv * PEARL_SP[k] * 0.25) % 140) + 140) % 140 - 20;
          img += 'radial-gradient(ellipse 15% 40% at 47% ' + yy.toFixed(1) + '%, ' + PEARL[k] + ' 0%, rgba(255,255,255,0) 100%),';
        }
        // Seidenglanz: ein heller Streifen entlang des Kamms, der mit dem Scrollen wandert (Stoff gleitet über die Pille)
        var gy = ((((sv * 0.6) % 160) + 160) % 160) - 30;
        var silk = 'radial-gradient(ellipse 9% 22% at 42% ' + gy.toFixed(1) + '%, rgba(255,255,255,.95) 0%, rgba(255,255,255,0) 100%),';
        th.style.backgroundImage = silk + BUMP + img.slice(0, -1);
        if (active) { bar.classList.add('is-active'); clearTimeout(actT); actT = setTimeout(function () { bar.classList.remove('is-active'); }, 900); }
      },
      hide: function () { bar.classList.remove('is-on', 'is-active'); }
    };
  };
})();

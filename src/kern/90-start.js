
  // ============================================================
  // 90 · START beim ersten Laden
  // Jede Adresse lässt sich direkt aufrufen wie vor dem Umbau: Der Browser lädt die Seite ganz, der Website-Head lädt diesen Unterbau und
  // das Skript der Seite. Ab dann übernimmt Barba die Links. Fehlt das Element «Seite» oder Barba, bleibt die Seite eine gewöhnliche Seite.
  // ============================================================
  hs.zahl = function () {   // Zähler für Mess-Anzeige und Dauerlauf: was gerade lebt
    var z = jetzt ? jetzt.S.zahl() : { e: 0, z: 0, b: 0, o: 0, f: 0 };
    z.ns = jetzt ? jetzt.ns : ''; z.hintergrund = halte.map(function (h) { return h.pfad; }).join(' ');
    z.knoten = D.getElementsByTagName('*').length - D.head.getElementsByTagName('*').length;   // ohne den Kopf: dort kommen je Seite einmal ihre Stile und ihr Skript dazu und bleiben
    z.flaechen = D.getElementsByTagName('canvas').length;
    z.html = fremde(R).length; z.body = fremde(D.body).length; z.stile = D.head.getElementsByTagName('style').length;
    return z;
  };
  function start() {
    var c = D.querySelector('[data-barba="container"]');
    hs.lang0 = R.getAttribute('lang') || 'en';
    if (!c) return;
    leise(einmal);
    seiteStart(c, c.getAttribute('data-barba-namespace') || '', { von: '', art: '', zurueck: false, neu: false, roll: 0 });
    if (window.barba) leise(barbaStart);
    melde('bereit', {});
  }
  if (D.readyState === 'loading') D.addEventListener('DOMContentLoaded', start); else start();
})();

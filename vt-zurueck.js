/* SEITENÜBERGÄNGE, Website-Head, Teil 3: Art «bild» und Ankunft auf der Projektseite nach dem Bildflug (2.0.0, 5.12.2026).
   Registriert als «SeitenuebergaengeZurueck»; der Name stammt vom Rückflug aus 1.x und bleibt, weil Webflow nur 15 Website-Skripte
   zulässt und ein neuer Name ein weiteres wäre.

   Hugo 13:45 («Let's go»): Das Bild fliegt nicht mehr im Seitenwechsel, sondern immer auf der Galerie-Seite (galerie.js, «BILDFLUG»):
   hin vor dem Wechsel, zurück nach der Ankunft. Grund, gemessen an seinen Aufnahmen: Im Seitenwechsel flog es genau dann, wenn die
   Projektseite lädt, und stand in Safari am iPhone 0.2 bis 1 s still. Der Seitenwechsel selbst ist jetzt nur noch ein kurzes Überblenden
   zweier Seiten, die das Bild am selben Ort zeigen. Dieses Skript liefert dafür zwei Dinge:

   1. Aussehen der Art «bild» (window.hsVT = { to, type: 'bild' }, Ablauf in Teil 1, vt-head.js): Die alte Seite blendet in ZEIT aus, die
      neue gleich schnell und mit derselben Kurve ein. So bleibt alles, was auf beiden gleich ist (das Bild), ruhig stehen. hsvi/hsvo kommen
      aus Teil 2 (vt-style.js). Der zweite Selektor schlägt die Regeln für .hs-hero-in im Website-Head (Stand 10:35, alter Bildflug); die
      fallen beim Aufräumen heraus. Nur ohne «Bewegung reduzieren» – sonst gilt die Regel aus Teil 2: kein Übergang.
   2. Ankunft: Meldet die Galerie ein hereingeflogenes Bild für diese Seite (sessionStorage hs-flug, frisch, mit Absender «von»), steht das
      Titelbild sofort fertig da (Klasse hs-hero-in, Stil dazu in Teil 1: kein eigenes Einblenden und Hochfahren), und der Rückweg in die
      Galerie wird als «bild» angemeldet. Das Bild selbst legt der Website-Head in den Kasten (heroFirst).

   1.x (Umbau des Titelbilds auf das ganze Foto für den Rückflug im Seitenwechsel) ist damit überholt; Stand 1.2.0: archiv/vt-zurueck-1.2.0.js. */
(function(){var d=document,V='::view-transition-',B='.hs-vt-bild',H=','+B+'.hs-hero-in',f=null,
ZEIT='.3s ease';   // Stellwert: Dauer und Kurve des Überblendens
d.head.appendChild(d.createElement('style')).textContent='@media (prefers-reduced-motion:no-preference){'
+B+V+'old(root)'+H+V+'old(root){animation:hsvo '+ZEIT+' both!important}'
+B+V+'new(root)'+H+V+'new(root){animation:hsvi '+ZEIT+' both!important}}';
try{f=JSON.parse(sessionStorage.getItem('hs-flug')||'null')}catch(e){}
if(f&&f.von&&f.to===location.pathname&&Date.now()-f.t<8000){d.documentElement.classList.add('hs-hero-in');window.hsVT={to:f.von,type:'bild',back:true}}
})();

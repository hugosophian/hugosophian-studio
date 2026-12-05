/* SEITENÜBERGÄNGE, Website-Head, Teil 3: Rückflug Projektseite → Vorschau der Galerie mit dem ganzen Foto (1.2.0, 5.12.2026).
   Hugo 11:36: Zurück flog das Titelbild beschnitten in die Vorschau; es soll «in dem selben Format» zurückfliegen wie hin.
   Gemessen 5.12. (WebKit 26.6, Probeseiten): Safari malt im Seitenübergang nur das Bild der ALTEN Seite, das der neuen nicht. Also muss
   das alte Bild das ganze Foto enthalten. Die Galerie macht daraus den Ausschnitt und öffnet ihn unterwegs (galerie.js, «RÜCKFLUG»;
   Merker dafür: sessionStorage hs-voll).

   1.2.0 (Hugo 12:51: «rückwärts blinkt das Bild auch kurz»): In Chrome am iPhone stand die ganze Projektseite beim Start jedes
   Rückflugs ein bis zwei Bilder lang rund 120 px zu hoch (Aufnahme 12:50, vier von vier Rückflügen; in Safari nicht, und im Stand von
   11:31 ohne dieses Skript auch in Chrome nicht). Bis 1.1.0 wurde das Titelbild erst im Augenblick des Verlassens umgebaut. Jetzt
   geschieht der Umbau vorher, in Ruhe: sobald die Seite mit dem Bildflug angekommen und das Titelbild geladen ist. Beim Verlassen wird
   nur noch der Name gesetzt (das macht Teil 1, vt-head.js, wie vor diesem Skript) und der Merker geschrieben.

   Der Umbau ändert das Aussehen nicht: Vorher füllt das Foto ein Bild-Element von 100 % × 116 % des Kastens (object-fit: cover, 8 % nach
   oben). Nachher ist das Bild-Element so gross wie das ganze Foto in derselben Grösse, mittig im Kasten, und der Kasten schneidet es wie
   bisher ab (overflow bleibt). Die Masse hängen am Kasten (Container-Einheiten cqw/cqh), bleiben also bei jeder Fenstergrösse richtig.
   Der Kasten verliert dabei seine Grundfarbe und das kleine Platzhalter-Bild, sobald das scharfe Foto ausgepackt ist; sonst blieben sie
   als Feld stehen, während das Foto wegfliegt.
   Nur auf Projektseiten, die mit dem Bildflug erreicht wurden (window.hsVT.back, gesetzt von Teil 1). Eigenes Skript, weil Teil 1 an der
   Grenze von 2000 Zeichen steht. */
(function(){var d=document;
function path(u){try{return new URL(u,location.href).pathname.replace(/\/$/,'')||'/'}catch(e){return''}}
addEventListener('pagereveal',function(e){var v=e.viewTransition;if(!v)return;
v.finished.then(function(){var f=window.hsVT,m=d.querySelector('.pg-hero-media'),q=m&&m.querySelector('img');
if(!f||!f.back||!q)return;
function aus(){requestAnimationFrame(function(){requestAnimationFrame(function(){m.style.background='none'})})}
function go(){var s=q.style,t=m.style,r=q.naturalWidth/q.naturalHeight;if(!r||f.el==q)return;
if(getComputedStyle(m).position=='static')t.position='relative';
t.containerType='size';
s.position='absolute';s.left=s.top='50%';s.translate='-50% -50%';s.width='max(100cqw,'+116*r+'cqh)';s.height='auto';s.aspectRatio=r;s.maxWidth='none';
f.el=q;   // Teil 1 meldet beim Verlassen f.el an: jetzt das ganze Foto statt des Kastens
q.decode?q.decode().then(aus,aus):aus()}
q.naturalWidth?go():q.addEventListener('load',go)})});
addEventListener('pageswap',function(e){var f=window.hsVT,a=e.activation;
if(e.viewTransition&&f&&f.back&&f.el&&f.el.tagName=='IMG'&&a&&a.navigationType=='traverse'&&path(a.entry.url)==path(f.to))sessionStorage.setItem('hs-voll',1)});
})();

/* VERSUCH «HALTEN», nur Staging, nur mit eingeschalteter Mess-Anzeige (?flugmessen) (1.0.0, 5.12.2026). Vor jedem Live-Gang entfernen.
   Frage: Ruckelt der Hinflug am iPhone, weil die Projektseite während des Flugs ihre Collage aufbaut (kleine Fotos auspacken, Kacheln
   anordnen, Schatten malen, scharfe Fotos laden)? Gemessen 12:01 am iPhone: längster Hänger 727 ms bei 38 Kacheln, 320 ms bei 20, 137 ms bei 6.
   Der Versuch vergleicht von selbst: Bei jedem zweiten Flug in eine Projektseite (window.hsHalt = 1) warten die Collage und die scharfen
   Kacheln, bis das Bild gelandet ist; bei den anderen läuft alles wie bisher (hsHalt = 0). Die Mess-Anzeige schreibt «H1» oder «H0» dazu.
   Technik: Die Projekt-Galerie (projekt.js) holt ihre Fotos über window.pgK.shape und .queue aus dem Website-Head; die werden hier
   umhüllt. Das Titelbild selbst läuft nicht darüber und bleibt unberührt. */
(function(){var S=sessionStorage,n,land,K;
try{if(!S.getItem('hs-mess')&&!/[?&]flugmessen\b/.test(location.search)||!/-projects\//.test(location.pathname))return;n=(+S.getItem('hs-halt')||0)+1;S.setItem('hs-halt',n)}catch(e){return}
if(!(window.hsHalt=n%2))return;
land=new Promise(function(ok){addEventListener('pagereveal',function(e){var v=e.viewTransition;v?v.finished.then(ok,ok):ok()});setTimeout(ok,4000)});
function wrap(k){var s=k.shape,q=k.queue;
k.shape=function(a,b,c){return land.then(function(){return s(a,b,c)})};
k.queue=function(a,b,c,d){land.then(function(){q(a,b,c,d)})};return k}
if(window.pgK)wrap(window.pgK);else Object.defineProperty(window,'pgK',{configurable:true,get:function(){return K},set:function(v){K=wrap(v)}});
})();

/* MESS-ANZEIGE FÜR DEN SEITENÜBERGANG mit VERSUCH «HALTEN», nur Staging (1.2.0, 5.12.2026). Vor jedem Live-Gang vom Site entfernen.
   Hugo 11:36: «immer in deinen Links eine Messanzeige … wenn die Sachen live gehen dann nimmst du sie immer raus».
   Einschalten: einmal ?flugmessen an eine Adresse hängen (eigener Name, damit die grosse Mess-Anzeige der Galerie, ?messen, nicht mit aufgeht
   und das Bild verdeckt). Der Merker (sessionStorage hs-mess) bleibt, solange der Tab offen ist, und gilt auf jeder Seite; über die Adresse
   lässt sich kein anderer Code laden. Ohne Merker tut das Skript nichts.

   MESS-ANZEIGE: zeigt oben die letzten vier Seitenwechsel: Ziel (PRO = Projektseite, GAL = Galerie oder andere Seite), Uhrzeit, wie die
   Seite kam (S = aus dem Speicher des Browsers), ob der Übergang lief, übersprungen wurde oder fehlte, Dauer, gemalte Bilder, längster
   Abstand zwischen zwei Bildern in ms und wann er begann («ab …» ms nach dem Start), Kacheln der Seite (K), bis zum Ende des Flugs
   geladene Fotos (F), Versuch an oder aus (H1, H0). Die hs-Klassen aus 1.0.0 und 1.1.0 sind heraus (Platz: höchstens 2000 Zeichen).

   VERSUCH «HALTEN» (seit 1.2.0; ein eigenes Skript ging nicht, Webflow lässt 15 Website-Skripte zu): Ruckelt der Hinflug am iPhone, weil
   die Projektseite während des Flugs ihre Collage aufbaut (kleine Fotos auspacken, Kacheln anordnen, Schatten malen, scharfe Fotos laden)?
   Gemessen 12:01 am iPhone (Chrome): längster Hänger 727 ms bei 38 Kacheln, 320 ms bei 20, 137 ms bei 6; der Rückflug in die Galerie, die
   nichts mehr aufbaut, lief mit 67 bis 70 Bildern ohne Hänger. Der Versuch vergleicht von selbst: Bei jedem zweiten Wechsel in eine
   Projektseite (window.hsHalt = 1) warten die Collage und die scharfen Kacheln, bis das Bild gelandet ist; sonst läuft alles wie bisher.
   Technik: projekt.js holt seine Fotos über window.pgK.shape und .queue aus dem Website-Head; die werden hier umhüllt. Das Titelbild
   selbst läuft nicht darüber und bleibt unberührt. Bestätigt sich das, zieht das Warten fest in den Website-Head. */
(function(){var S=sessionStorage,K='hs-mess',d=document,L,sp='',P=/-projects\//.test(location.pathname),h,land,pk;
try{if(/[?&]flugmessen\b/.test(location.search)&&!S.getItem(K))S.setItem(K,'[]');L=JSON.parse(S.getItem(K)||'0')}catch(e){}
if(!L)return;
function wrap(k){var s=k.shape,q=k.queue;
k.shape=function(a,b,c){return land.then(function(){return s(a,b,c)})};
k.queue=function(a,b,c,e){land.then(function(){q(a,b,c,e)})};return k}
if(P){h=(+S.getItem('hs-halt')||0)+1;S.setItem('hs-halt',h);
if(window.hsHalt=h%2){land=new Promise(function(ok){addEventListener('pagereveal',function(e){var v=e.viewTransition;v?v.finished.then(ok,ok):ok()});setTimeout(ok,4e3)});
if(window.pgK)wrap(window.pgK);else Object.defineProperty(window,'pgK',{get:function(){return pk},set:function(v){pk=wrap(v)}})}}
function show(){if(!d.body)return;var b=d.getElementById('hsm')||d.body.appendChild(d.createElement('pre'));b.id='hsm';
b.style.cssText='position:fixed;z-index:999999;inset:0 0 auto;margin:0;padding:5px;font:10px/1.3 monospace;background:#000d;color:#7f7;white-space:pre-wrap;pointer-events:none';
b.textContent=L.slice(-4).join('\n')}
function log(x){L=JSON.parse(S.getItem(K))||L;   // neu lesen: Eine Seite aus dem Speicher des Browsers kennt die Zeilen der anderen noch nicht
L.push(x);S.setItem(K,JSON.stringify(L.slice(-8)));show()}
addEventListener('pageshow',function(e){if(e.persisted)sp=' S'});
addEventListener('DOMContentLoaded',show);
addEventListener('pagereveal',function(e){var v=e.viewTransition,t0=performance.now(),n=0,mx=0,at=0,l=0,on=1,ok=0,
r=(P?'PRO ':'GAL ')+new Date().toTimeString().slice(0,8);
if(!v){setTimeout(function(){log(r+sp+' kein Übergang')},0);return}
requestAnimationFrame(function f(t){if(!on)return;if(l&&t-l>mx){mx=t-l;at=l-t0}n++;l=t;requestAnimationFrame(f)});
v.ready.then(function(){ok=1},function(){});   // übersprungen: ready schlägt fehl, finished kommt trotzdem
function end(){on=0;log(r+sp+(ok?' lief ':' ÜBERSPRUNGEN ')+Math.round(performance.now()-t0)+' ms, Bilder '+n+', längster '+Math.round(mx)+' ab '+Math.round(at)
+' | K'+d.querySelectorAll('.pg-img').length+' F'+performance.getEntriesByType('resource').filter(function(x){return /webp|jpe?g|png/.test(x.name)}).length+(P?' H'+h%2:''))}
v.finished.then(end,end)});
})();

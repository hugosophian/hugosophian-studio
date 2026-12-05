/* MESS-ANZEIGE FÜR DEN SEITENÜBERGANG, nur Staging (1.1.0, 5.12.2026). Vor jedem Live-Gang vom Site entfernen.
   Hugo 11:36: «immer in deinen Links eine Messanzeige … wenn die Sachen live gehen dann nimmst du sie immer raus».
   Einschalten: einmal ?flugmessen an eine Adresse hängen (eigener Name, damit die grosse Mess-Anzeige der Galerie, ?messen, nicht mit aufgeht
   und das Bild verdeckt). Der Merker (sessionStorage hs-mess) bleibt, solange der Tab offen ist, und gilt
   auf jeder Seite; über die Adresse lässt sich kein anderer Code laden. Ohne Merker tut das Skript nichts.
   Zeigt oben die letzten vier Seitenwechsel: Ziel (PRO = Projektseite, GAL = Galerie oder andere Seite), Uhrzeit, ob der Übergang lief, übersprungen
   wurde oder fehlte, wie die Seite kam (S = aus dem Speicher des Browsers), Dauer, gemalte Bilder, längster Abstand zwischen zwei Bildern,
   wie viele Abstände über 25 ms lagen, und die hs-Klassen.
   1.1.0: dazu, wann der längste Abstand begann («ab … ms» nach dem Start), wie viele Kacheln die Seite hat (K), wie viele Fotos bis zum
   Ende des Flugs fertig geladen waren (F) und ob der Versuch «Halten» an war (H1) oder aus (H0), siehe vt-halten.js. */
(function(){var S=sessionStorage,K='hs-mess',d=document,L,sp='';
try{if(/[?&]flugmessen\b/.test(location.search)&&!S.getItem(K))S.setItem(K,'[]');L=JSON.parse(S.getItem(K)||'0')}catch(e){}
if(!L)return;
function show(){if(!d.body)return;var b=d.getElementById('hsm')||d.body.appendChild(d.createElement('pre'));b.id='hsm';
b.style.cssText='position:fixed;z-index:2147483647;left:0;right:0;top:0;margin:0;padding:5px 8px;font:10px/1.3 monospace;background:rgba(0,0,0,.82);color:#7f7;white-space:pre-wrap;pointer-events:none';
b.textContent=L.slice(-4).join('\n')}
function log(x){try{L=JSON.parse(S.getItem(K))||L}catch(e){}   // neu lesen: Eine Seite aus dem Speicher des Browsers kennt die Zeilen der anderen noch nicht
L.push(x);try{S.setItem(K,JSON.stringify(L.slice(-8)))}catch(e){}show()}
addEventListener('pageshow',function(e){if(e.persisted)sp=' S'});
addEventListener('DOMContentLoaded',show);
addEventListener('pagereveal',function(e){var v=e.viewTransition,t0=performance.now(),n=0,mx=0,at=0,lg=0,l=0,on=1,R=d.documentElement,k='',
r=(/-projects\//.test(location.pathname)?'PRO ':'GAL ')+new Date().toTimeString().slice(0,8);
if(!v){setTimeout(function(){log(r+sp+' kein Übergang')},0);return}
requestAnimationFrame(function f(t){if(!on)return;if(l){if(t-l>mx){mx=t-l;at=l-t0}if(t-l>25)lg++}n++;l=t;requestAnimationFrame(f)});
var ok=0;v.ready.then(function(){ok=1;k=R.className.replace(/(^| )(?!hs-)\S+/g,'').trim()},function(){});   // übersprungen: ready schlägt fehl, finished kommt trotzdem
function end(){on=0;var z=performance.now(),F=performance.getEntriesByType('resource').filter(function(x){return /\.(webp|jpe?g|png)/i.test(x.name)&&x.responseEnd<z}).length,H=window.hsHalt;
log(r+sp+(ok?' lief ':' ÜBERSPRUNGEN ')+Math.round(z-t0)+' ms, Bilder '+n+', längster '+Math.round(mx)+' ms ab '+Math.round(at)+', >25 ms: '+lg+' | K'+d.querySelectorAll('.pg-img').length+' F'+F+(H==null?'':' H'+H)+' | '+k)}
v.finished.then(end,end)});
})();

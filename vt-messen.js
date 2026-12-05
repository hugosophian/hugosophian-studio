/* MESS-ANZEIGE FÜR DEN BILDFLUG UND DEN SEITENWECHSEL, nur Staging (2.0.0, 5.12.2026). Vor jedem Live-Gang vom Site entfernen.
   Hugo 11:36: «immer in deinen Links eine Messanzeige … wenn die Sachen live gehen dann nimmst du sie immer raus».
   Einschalten: einmal ?flugmessen an eine Adresse hängen (eigener Name, damit die grosse Mess-Anzeige der Galerie, ?messen, nicht mit aufgeht
   und das Bild verdeckt). Der Merker (sessionStorage hs-mess) bleibt, solange der Tab offen ist, und gilt auf jeder Seite; über die Adresse
   lässt sich kein anderer Code laden. Ohne Merker tut das Skript nichts.

   2.0.0 (Hugo 13:45): Das Bild fliegt jetzt auf der Galerie-Seite (galerie.js, «BILDFLUG»), der Seitenwechsel ist nur noch ein Überblenden.
   Die Anzeige zeigt oben die letzten sechs Zeilen:
     FLUG hin / FLUG zurück  Uhrzeit, Dauer, gemalte Bilder, längster Abstand zwischen zwei Bildern in ms und wann er begann («ab …» ms
                             nach dem Start). galerie.js meldet Start und Ende als Ereignis «hs-flug». Gezählt wird im Haupt-Faden; der Flug
                             selbst läuft daneben und kann ruhiger sein, als die Zahl sagt – die Aufnahme entscheidet.
     PRO / GAL               Seitenwechsel zur Projektseite / Galerie: Uhrzeit, S = aus dem Speicher des Browsers, «warten …» = ms von der
                             Landung des Bilds bis zum ersten Bild der Projektseite (so lange stand das Bild allein), ob das Überblenden
                             lief, übersprungen wurde oder fehlte, Dauer, Bilder, längster Abstand, K = Kacheln, F = geladene Fotos.
   Der Versuch «Halten» aus 1.2.0 ist heraus (gemessen 13:19: Halten allein reichte nicht). Stand 1.2.0: archiv/vt-messen-1.2.0.js. */
(function(){var S=sessionStorage,K='hs-mess',d=document,L,sp='',w=0,fm,P=/-projects\/|^\/model\/./.test(location.pathname);
try{if(/[?&]flugmessen\b/.test(location.search)&&!S.getItem(K))S.setItem(K,'[]');L=JSON.parse(S.getItem(K)||'0');w=Date.now()-JSON.parse(S.getItem('hs-flug')).t}catch(e){}
if(!L)return;
function show(){if(!d.body)return;var b=d.getElementById('hsm')||d.body.appendChild(d.createElement('pre'));b.id='hsm';
b.style.cssText='position:fixed;z-index:999999;inset:0 0 auto;margin:0;padding:5px;font:10px/1.3 monospace;background:#000d;color:#7f7;white-space:pre-wrap;pointer-events:none';
b.textContent=L.slice(-6).join('\n')}
function log(x){L=JSON.parse(S.getItem(K))||L;   // neu lesen: Eine Seite aus dem Speicher des Browsers kennt die Zeilen der anderen noch nicht
L.push(x);S.setItem(K,JSON.stringify(L.slice(-12)));show()}
function Z(){return new Date().toTimeString().slice(0,8)}
function mess(){var t0=performance.now(),n=0,mx=0,at=0,l=t0,on=1;   // zählt gemalte Bilder, bis die zurückgegebene Funktion gerufen wird
requestAnimationFrame(function f(){if(!on)return;var t=performance.now();if(t-l>mx){mx=t-l;at=l-t0}n++;l=t;requestAnimationFrame(f)});   // Uhr statt Bild-Zeitstempel: der kann vor dem Start liegen
return function(){on=0;return Math.round(performance.now()-t0)+' ms, Bilder '+n+', längster '+Math.round(mx)+' ab '+Math.round(at)}}
addEventListener('hs-flug',function(e){var x=e.detail;
if(x=='hin'||x=='zurueck')fm=mess();else if(fm){log('FLUG '+(x=='gelandet'?'hin ':'zurück ')+Z()+' '+fm());fm=0}});
addEventListener('pageshow',function(e){if(e.persisted){sp=' S';w=0}});
addEventListener('DOMContentLoaded',show);
addEventListener('pagereveal',function(e){var v=e.viewTransition,m,ok=0,r=(P?'PRO ':'GAL ')+Z()+sp+(P&&w>0&&w<8e3?' warten '+w:'');
if(!v){setTimeout(function(){log(r+' kein Übergang')},0);return}
m=mess();v.ready.then(function(){ok=1},function(){});   // übersprungen: ready schlägt fehl, finished kommt trotzdem
function end(){log(r+(ok?' lief ':' ÜBERSPRUNGEN ')+m()+' | K'+d.querySelectorAll('.pg-img').length+' F'+performance.getEntriesByType('resource').filter(function(x){return /webp|jpe?g|png/.test(x.name)}).length)}
v.finished.then(end,end)});
})();

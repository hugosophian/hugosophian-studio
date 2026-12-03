/* MenueWeich 1.13.0 (Hugo 3.12.2026, 18:53): Der Zoom beim Öffnen des Menüs ist wieder da (Hugo: «exzellent»). Neu wird die
   vergrösserte Seite auf ihren eigenen Kasten beschnitten, damit sie nicht hinter die Leiste des Browsers ragt (Aufnahme 18:44,
   Chrome am iPhone, /creator). 1.12.0 (18:50, nur Staging) hatte den Zoom ganz abgeschaltet.
   Die Regeln für mw-go sind weg: nichts setzt diese Klasse mehr (StudioWeg und SeitenAbdunkeln sind gelöscht). */
(function(){var R=document.documentElement,s=document.createElement('style'),OUT=650;   // OUT = Dauer beim Schliessen in ms (auch die Wartezeit vor dem Seitenwechsel)
// --mw: Dauer und Kurve für Unschärfe, Zoom und Schnitt. Zu = 650 ms, offen (html.menu-open) = 700 ms.
// (Bis 1.12.0 waren das vier Variablen --menu-bg-…; ausser diesem Skript hat sie nichts benutzt.)
s.textContent=':root{--mw:'+OUT+'ms cubic-bezier(.65,0,.35,1)}html.menu-open{--mw:700ms cubic-bezier(.22,1,.36,1)}html body{transition:background-color 1s ease,filter var(--mw),scale var(--mw),clip-path var(--mw)!important}@media (prefers-reduced-motion:reduce){html body,html.menu-open body{transition:background-color 1s ease!important}}';
document.head.appendChild(s);
// ZOOM OHNE RAND. Der Website-Footer vergrössert <body> beim Öffnen von der Bildschirmmitte aus (scale: --menu-scale, transform-origin).
// Hier wird <body> dabei so beschnitten, dass das vergrösserte Bild genau den Kasten füllt, den <body> vorher hatte:
// innen O*(1-1/z) je Seite (O = Abstand des Ursprungs zum Rand, z = Vergrösserung). Der Schnitt läuft mit derselben Zeit und Kurve wie der Zoom.
// Galerien und Startseite sind 100dvh hoch: ihr Kasten endet an der Leiste des Browsers, also ragt nichts mehr dahinter.
// Lange Seiten (Werkstatt, Projekte) sehen gleich aus wie vorher: ihr Kasten ist grösser als der Bildschirm.
var on=false,T=0;
function cut(){var b=document.body,c=getComputedStyle(b),g=c.transformOrigin.split(' '),x=parseFloat(g[0])||0,y=parseFloat(g[1])||0,k=1-1/(parseFloat(c.getPropertyValue('--menu-scale'))||1.06);
b.style.clipPath='inset('+y*k+'px '+(b.offsetWidth-x)*k+'px '+(b.offsetHeight-y)*k+'px '+x*k+'px)'}
new MutationObserver(function(){var o=R.classList.contains('menu-open'),S=document.body.style;if(o===on)return;on=o;clearTimeout(T);
// Erst «kein Schnitt» als Startwert festhalten (cut liest den Stil und löst damit den Start aus), dann den Zielwert setzen.
S.clipPath='inset(0px)';if(o)cut();else T=setTimeout(function(){S.clipPath=''},900)}).observe(R,{attributes:true,attributeFilter:['class']});
addEventListener('resize',function(){if(on)cut()});
function pth(u){return u.pathname.replace(/\/$/,'')||'/'}
addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('.menu-panel a[href]');if(!a||a.target||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey||e.button>0)return;var u;try{u=new URL(a.href,location.href)}catch(x){return}if(u.origin!==location.origin)return;e.preventDefault();e.stopImmediatePropagation();var p=pth(u),c=document.querySelector('[data-menu-close]');
if(p===pth(location)){if(c)c.click();return}
if(p==='/'){R.classList.add('mw-st');window.hsVT={to:p,type:'studio'};location.href=u.href;return}
if(c)c.click();window.hsVT={to:p,type:'fade'};setTimeout(function(){location.href=u.href},OUT)},true);
addEventListener('pageshow',function(){if(!R.classList.contains('mw-st'))return;R.classList.remove('mw-st');var c=document.querySelector('[data-menu-close]');if(c&&R.classList.contains('menu-open'))c.click()})})();

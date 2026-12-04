/* MenueWeich 1.14.0 (Hugo 4.12.2026, 09:24: «mach das mit dem sichtbaren Teil unscharf, statt alles unscharf zu machen»)
   Bis 1.13.0 wurde beim Öffnen des Menüs die ganze Seite (<body>) unscharf und vergrössert. Auf langen Seiten (/mechanic, Projektseiten)
   kam am iPhone das erste Bild davon 0,1 bis 0,25 s zu spät, der Zoom sprang (gemessen in Hugos Aufnahmen vom 4.12., siehe
   Projekt-Dokument befunde-aufnahmen-2026-12-04). Jetzt bleibt die Seite unberührt. Unscharf wird nur, was man sieht:
   Ein Schleier (.mw-veil) liegt über dem sichtbaren Ausschnitt und macht mit backdrop-filter unscharf, was hinter ihm liegt.
   Er blendet nur über die Deckkraft ein und aus. Kein Zoom der Seite mehr, also auch keine grössere Seite und nichts hinter der Leiste
   des Browsers (der Schnitt aus 1.13.0 entfällt).
   Der Schleier steht NICHT fest am Bildschirm (position: absolute, nicht fixed): Safari 26 am iPhone lässt fest stehende Ebenen nicht
   unter seine Leisten (menue-stand.md, «Was nicht geht»), die Seite selbst läuft dagegen darunter durch. Er gehört zur Seite, reicht
   120 px über und unter den Bildschirm (so weit reichen die Leisten des Browsers höchstens) und endet spätestens am Ende der Seite.
   Bewusst nicht grösser: Sehr hohe Flächen mit backdrop-filter malt Chrome bei 3-facher Pixeldichte nicht mehr ganz (im Test-Chrome ab
   rund 3000 Gerätepixeln Höhe gemessen).
   Öffnen und Schliessen laufen gleich: 650 ms, sanfter Start und sanftes Ende (Hugo 09:21: sanfter Start ist in Ordnung).
   Geschlossen ist der Schleier 0 px hoch, er kostet dann nichts.
   backdrop-filter können alle heutigen Browser (Safari seit 9 mit -webkit-, Chrome 76, Firefox 103). Ein älterer zeigt das Menü über der scharfen Seite. */
(function(){var R=document.documentElement,s=document.createElement('style'),V=document.createElement('div'),S=V.style,OUT=650,on=false,T=0;   // OUT = Dauer in ms (auch die Wartezeit vor dem Seitenwechsel)
s.textContent='.mw-veil{position:absolute;left:0;width:100%;pointer-events:none;opacity:0;--b:blur(var(--menu-blur,10px));-webkit-backdrop-filter:var(--b);backdrop-filter:var(--b);transition:opacity '+OUT+'ms cubic-bezier(.65,0,.35,1)}html.menu-open .mw-veil{opacity:1}html.menu-open body{filter:none!important;scale:none!important}';
document.head.appendChild(s);
// Der Schleier hängt wie Menü und Menü-Knopf direkt an <html>, gleich nach <body>: so liegt er über der Seite und unter Menü und Knopf
// (gleiche Ebene wie der Knopf, im Dokument vor ihm).
V.className='mw-veil';R.insertBefore(V,document.body.nextSibling);
function place(){var k=document.querySelector('.menu-toggle-wrap'),t;S.height=0;   // erst 0: der Schleier selbst darf die Seite nicht länger machen
t=Math.max(0,scrollY-120);S.top=t+'px';S.height=Math.min(R.scrollHeight,scrollY+innerHeight+120)-t+'px';S.zIndex=k?getComputedStyle(k).zIndex:9}
new MutationObserver(function(){var o=R.classList.contains('menu-open');if(o===on)return;on=o;clearTimeout(T);
if(o)place();else T=setTimeout(function(){S.height=0},OUT+150)}).observe(R,{attributes:true,attributeFilter:['class']});
addEventListener('resize',function(){if(on)place()});
function pth(u){return u.pathname.replace(/\/$/,'')||'/'}
addEventListener('click',function(e){var a=e.target.closest('.menu-panel a[href]');if(!a||a.target||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey||e.button>0)return;var u;try{u=new URL(a.href,location.href)}catch(x){return}if(u.origin!==location.origin)return;e.preventDefault();e.stopImmediatePropagation();var p=pth(u),c=document.querySelector('[data-menu-close]');
// gleiche Seite: Menü schliessen. Zeigt der Link auf einen Abschnitt (#About …), dorthin gleiten. (Hugo 4.12.2026, 09:21: «die Buttons zu den
// Sektionen wieder koppeln». Vorher schloss sich nur das Menü: preventDefault oben hielt auch den Sprung zum Abschnitt auf.)
if(p===pth(location)){if(c)c.click();var h=u.hash&&document.getElementById(decodeURIComponent(u.hash.slice(1)));if(h)h.scrollIntoView({behavior:'smooth'});return}
if(p==='/'){R.classList.add('mw-st');window.hsVT={to:p,type:'studio'};location.href=u.href;return}
if(c)c.click();window.hsVT={to:p,type:'fade'};setTimeout(function(){location.href=u.href},OUT)},true);
addEventListener('pageshow',function(){if(!R.classList.contains('mw-st'))return;R.classList.remove('mw-st');var c=document.querySelector('[data-menu-close]');if(c&&R.classList.contains('menu-open'))c.click()})})();

/* MenueWeich 1.15.0 (Hugo 4.12.2026, 11:35 und 15:06: «Zoom zurück, aber so, dass der Aufwand nicht von der Seitenlänge abhängt»)
   Beim Öffnen des Menüs wird die Seite dahinter unscharf und leicht vergrössert, auf jeder Seite gleich.

   STELLWERTE stehen im Website-Footer, Block «MENÜ», oben in :root (nicht hier):
     --menu-bg-dur   Dauer von Unschärfe und Zoom, beim Öffnen und Schliessen gleich. Dieses Skript liest sie auch als Wartezeit vor
                     einem Seitenwechsel aus dem Menü.
     --menu-bg-ease  Kurve (sanfter Start, sanftes Ende)
     --menu-blur     Stärke der Unschärfe

   UNSCHÄRFE: Ein Schleier (.mw-veil) liegt über dem sichtbaren Ausschnitt und macht mit backdrop-filter unscharf, was hinter ihm liegt.
   Dieses Skript legt ihn an und setzt Lage und Höhe; sein Aussehen (Unschärfe, Ein- und Ausblenden) steht seit 1.15.0 im Website-Footer,
   Block «MENÜ», bei den anderen Regeln des Menüs (hier war mit 2000 Zeichen kein Platz mehr, und so steht alles Einstellbare an einem Ort).
   Er blendet nur über die Deckkraft ein und aus. Am body liegt kein Filter mehr: Bis 1.13.0 war das so, und am iPhone
   kam das erste Bild dann 5 bis 15 Bilder zu spät, je länger die Seite, desto später (Hugos Aufnahmen vom 3.12. und 4.12.; /creator ist
   1 Bildschirm hoch und brauchte 5 Bilder, /mechanic mit 6,7 Bildschirmen 6 bis 15). Der Schleier kostet immer eine Bildschirmfläche.

   ZOOM (Website-Footer, Block «MENÜ»): html.menu-open body { scale }, von der Bildschirmmitte aus. 1.14.0 hatte ihn abgeschaltet, jetzt
   läuft er wieder, ohne Filter am body und mit derselben Dauer und Kurve wie der Schleier.

   SANFTER START, warum: Kommt das erste Bild am iPhone ein paar Bilder zu spät, läuft die Uhr der Animation trotzdem schon. Mit der
   alten Kurve (schneller Start, cubic-bezier(.22,1,.36,1), 700 ms) war die Bewegung nach 5 Bildern schon bei 46 %: das war der Sprung.
   Mit sanftem Start ist sie nach 5 Bildern bei 1,5 %.

   DER SCHLEIER steht NICHT fest am Bildschirm (position: absolute, nicht fixed): Safari 26 am iPhone lässt fest stehende Ebenen nicht
   unter seine Leisten (Projekt-Dokument menue.md, «Was nicht geht»), die Seite selbst läuft dagegen darunter durch. Er gehört zur Seite
   und reicht 120 px über und unter den Bildschirm (so weit reichen die Leisten des Browsers höchstens).

   AM SEITENENDE (neu in 1.15.0): Der vergrösserte body ragt unten über das Ende der Seite hinaus. Safari zeigt unter seiner Leiste nur,
   was zur Seite gehört, und merkte erst am Ende der Animation, dass die Seite grösser geworden ist: Der Streifen unter der Leiste sprang
   nach 0,7 s in einem Bild von leer auf Inhalt (Aufnahme 3.12., 18:42, /creator). Beim Schliessen, als die Seite schon grösser war,
   lief derselbe Streifen weich mit. Darum reicht der Schleier auf Geräten mit Finger-Bedienung (FAR) auch am Seitenende 120 px weiter:
   So gehört der Streifen vom ersten Bild an zur Seite und der Zoom wächst weich hinein.
   Am Computer bleibt der Schleier in der Seite (wie 1.14.0): Dort gibt es keinen solchen Streifen, und eine längere Seite liesse nach dem
   Schliessen kurz einen Rollbalken aufblitzen.

   ACHTUNG, fest stehende Elemente: Solange der body vergrössert ist, hängen Elemente mit position: fixed IM body (.lib-pv, .pg-lightbox,
   .ps-cursor) am body statt am Bildschirm. Gemessen am 4.12.: Alle drei sind in dem Moment unsichtbar und sitzen nach dem Schliessen
   wieder am alten Platz. Darum den body nur vergrössern, solange das Menü offen ist, nie dauerhaft (kein will-change am body).
   Menü, Menü-Knopf, Schleier und der TV-Aus-Effekt hängen an <html>, sie zoomen nicht mit.

   backdrop-filter können alle heutigen Browser (Safari seit 9 mit -webkit-, Chrome 76, Firefox 103). Ein älterer zeigt das Menü über der
   scharfen, vergrösserten Seite. «Bewegung reduzieren»: kein Zoom, die Unschärfe ist sofort da (beides im Website-Footer), kein Warten
   vor dem Seitenwechsel und kein Gleiten zum Abschnitt (RM unten).
   Bauen: npx --yes terser menue-weich.js -c -m -f ascii_only=true -o menue-weich.min.js (Webflow nimmt höchstens 2000 Zeichen). */
(function(){var R=document.documentElement,V=document.createElement('div'),S=V.style,on=false,T=0,
FAR=matchMedia('(pointer:coarse)').matches,   // Finger-Bedienung (Handy, Tablet): Schleier reicht über das Seitenende hinaus (siehe oben)
RM=matchMedia('(prefers-reduced-motion:reduce)').matches;   // «Bewegung reduzieren»: nichts läuft, also auch nicht warten und nicht gleiten
// Dauer in ms aus dem Stellwert --menu-bg-dur (versteht «650ms» und «.65s»); fehlt er, 650. Mit «Bewegung reduzieren» 0.
function dur(){var v=getComputedStyle(R).getPropertyValue('--menu-bg-dur');return RM?0:parseFloat(v)*(v.indexOf('ms')>-1?1:1000)||650}
// Der Schleier hängt wie Menü und Menü-Knopf direkt an <html>, gleich nach <body>: so liegt er über der Seite und unter Menü und Knopf
// (gleiche Ebene wie der Knopf, im Dokument vor ihm).
V.className='mw-veil';R.insertBefore(V,document.body.nextSibling);
function place(){var k=document.querySelector('.menu-toggle-wrap'),t=Math.max(0,scrollY-120),b=scrollY+innerHeight+120;
if(!FAR){S.height=0;b=Math.min(R.scrollHeight,b)}   // Computer: erst 0, dann messen: der Schleier selbst darf die Seite nicht länger machen
S.top=t+'px';S.height=b-t+'px';S.zIndex=k?getComputedStyle(k).zIndex:9}
// Geschlossen ist der Schleier 0 px hoch (kostet nichts, Seite hat wieder ihre Länge): 150 ms nach dem Ausblenden.
new MutationObserver(function(){var o=R.classList.contains('menu-open');if(o===on)return;on=o;clearTimeout(T);
if(o)place();else T=setTimeout(function(){S.height=0},dur()+150)}).observe(R,{attributes:true,attributeFilter:['class']});
addEventListener('resize',function(){if(on)place()});
function pth(u){return u.pathname.replace(/\/$/,'')||'/'}
addEventListener('click',function(e){var a=e.target.closest('.menu-panel a[href]');if(!a||a.target||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey||e.button>0)return;var u;try{u=new URL(a.href,location.href)}catch(x){return}if(u.origin!==location.origin)return;e.preventDefault();e.stopImmediatePropagation();var p=pth(u),c=document.querySelector('[data-menu-close]');
// gleiche Seite: Menü schliessen. Zeigt der Link auf einen Abschnitt (#About …), dorthin gleiten. (Hugo 4.12.2026, 09:21: «die Buttons zu den
// Sektionen wieder koppeln». Vorher schloss sich nur das Menü: preventDefault oben hielt auch den Sprung zum Abschnitt auf.)
// Erst gleiten, wenn der Zoom zurück ist (wie beim Seitenwechsel unten): Solange der body vergrössert ist, rechnet der Browser das Ziel
// aus der vergrösserten Seite und landet daneben (gemessen 4.12.: bis 300 px am Handy, je weiter der Abschnitt, desto mehr).
// 100 ms Reserve: Der Übergang beginnt ein, zwei Bilder nach dem Klick; ohne Reserve blieben am Handy 2 bis 3 px Abweichung.
if(p===pth(location)){if(c)c.click();var h=u.hash&&document.getElementById(decodeURIComponent(u.hash.slice(1)));if(h)setTimeout(function(){h.scrollIntoView({behavior:RM?'auto':'smooth'})},RM?0:dur()+100);return}
if(p==='/'){R.classList.add('mw-st');window.hsVT={to:p,type:'studio'};location.href=u.href;return}
// andere Seite: Menü schliessen, warten, bis Unschärfe und Zoom zurück sind, dann wechseln
if(c)c.click();window.hsVT={to:p,type:'fade'};setTimeout(function(){location.href=u.href},dur())},true);
addEventListener('pageshow',function(){if(!R.classList.contains('mw-st'))return;R.classList.remove('mw-st');var c=document.querySelector('[data-menu-close]');if(c&&R.classList.contains('menu-open'))c.click()})})();

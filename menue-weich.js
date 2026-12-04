/* MenueWeich 1.16.0 (Hugo 4.12.2026, 19:08: «Dann nimm den Zoom komplett weg und mach den Blur und die Fades mehr cubic smooth»)
   Beim Öffnen des Menüs wird die Seite dahinter unscharf. Die Seite selbst wird nicht angefasst: kein Filter, kein Zoom am body.

   STELLWERTE stehen im Website-Footer, Block «MENÜ», oben in :root (nicht hier):
     --menu-ease     die eine Kurve für alles im Menü (Unschärfe, Knöpfe, Menü-Knopf)
     --menu-bg-dur   Dauer der Unschärfe, beim Öffnen und Schliessen gleich. Dieses Skript liest sie auch als Wartezeit vor einem
                     Seitenwechsel aus dem Menü.
     --menu-bg-blur  Stärke der Unschärfe

   UNSCHÄRFE: Ein Schleier (.mw-veil) liegt über dem sichtbaren Ausschnitt und macht mit backdrop-filter unscharf, was hinter ihm liegt.
   Er blendet nur über die Deckkraft ein und aus. Dieses Skript legt ihn an und setzt Lage und Höhe; sein Aussehen steht im Website-Footer,
   Block «MENÜ», bei den anderen Regeln des Menüs (so steht alles Einstellbare an einem Ort).

   DER SCHLEIER steht NICHT fest am Bildschirm (position: absolute, nicht fixed): Safari 26 am iPhone lässt fest stehende Ebenen nicht
   unter seine Leisten (Projekt-Dokument menue.md, «Was nicht geht»), die Seite selbst läuft dagegen darunter durch. Er gehört zur Seite,
   reicht 120 px über und unter den Bildschirm (so weit reichen die Leisten des Browsers höchstens) und endet spätestens am Seitenende.

   WARUM KEIN ZOOM MEHR (Verlauf, damit es niemand neu versucht, ohne das zu wissen):
   - bis 1.11.0: Filter und Zoom am body. Am iPhone kam das erste Bild 5 bis 15 Bilder zu spät, die Bewegung sprang (Aufnahmen 3.12., 4.12.).
   - 1.14.0: Schleier statt Filter, kein Zoom. Hugo: «funktioniert hervorragend».
   - 1.15.0 (4.12., 16:03, nur Staging): Zoom zurück als scale am body, sanfter Start. Hugos Aufnahme 16:30, Bild für Bild: auf /creator
     (fast nur eine Zeichenfläche) sauber, erstes Bild bei 1 bis 2 %. Auf /mechanic war das erste Bild schon bei 5 bis 9 %, auf einer
     Projektseite bei 13 %, beim allerersten Öffnen nach dem Laden bei 84 %; beim Schliessen 2 bis 19 %. Vermutung: Safari muss den ganzen
     body erst als eigene Ebene zeichnen, bevor es ihn bewegen kann, und das dauert, je mehr auf der Seite ist.
   - Hugo 19:08: Zoom ganz weg. Ein Zoom der ganzen Seite ist in Safari nie umsonst; wer ihn wieder will, muss den Start am iPhone messen.

   backdrop-filter können alle heutigen Browser (Safari seit 9 mit -webkit-, Chrome 76, Firefox 103). Ein älterer zeigt das Menü über der
   scharfen Seite. «Bewegung reduzieren»: die Unschärfe ist sofort da (Website-Footer), kein Warten vor dem Seitenwechsel und kein Gleiten
   zum Abschnitt (RM unten).
   Bauen: npx --yes terser menue-weich.js -c -m -f ascii_only=true -o menue-weich.min.js (Webflow nimmt höchstens 2000 Zeichen). */
(function(){var R=document.documentElement,V=document.createElement('div'),S=V.style,on=false,T=0,
RM=matchMedia('(prefers-reduced-motion:reduce)').matches;   // «Bewegung reduzieren»: nichts läuft, also auch nicht warten und nicht gleiten
// Dauer in ms aus dem Stellwert --menu-bg-dur (versteht «650ms» und «.65s»); fehlt er, 650. Mit «Bewegung reduzieren» 0.
function dur(){var v=getComputedStyle(R).getPropertyValue('--menu-bg-dur');return RM?0:parseFloat(v)*(v.indexOf('ms')>-1?1:1000)||650}
// Der Schleier hängt wie Menü und Menü-Knopf direkt an <html>, gleich nach <body>: so liegt er über der Seite und unter Menü und Knopf
// (gleiche Ebene wie der Knopf, im Dokument vor ihm).
V.className='mw-veil';R.insertBefore(V,document.body.nextSibling);
function place(){var k=document.querySelector('.menu-toggle-wrap'),t;S.height=0;   // erst 0: der Schleier selbst darf die Seite nicht länger machen
t=Math.max(0,scrollY-120);S.top=t+'px';S.height=Math.min(R.scrollHeight,scrollY+innerHeight+120)-t+'px';S.zIndex=k?getComputedStyle(k).zIndex:9}
// Geschlossen ist der Schleier 0 px hoch (kostet nichts, Seite hat wieder ihre Länge): 150 ms nach dem Ausblenden.
new MutationObserver(function(){var o=R.classList.contains('menu-open');if(o===on)return;on=o;clearTimeout(T);
if(o)place();else T=setTimeout(function(){S.height=0},dur()+150)}).observe(R,{attributes:true,attributeFilter:['class']});
addEventListener('resize',function(){if(on)place()});
function pth(u){return u.pathname.replace(/\/$/,'')||'/'}
addEventListener('click',function(e){var a=e.target.closest('.menu-panel a[href]');if(!a||a.target||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey||e.button>0)return;var u;try{u=new URL(a.href,location.href)}catch(x){return}if(u.origin!==location.origin)return;e.preventDefault();e.stopImmediatePropagation();var p=pth(u),c=document.querySelector('[data-menu-close]');
// gleiche Seite: Menü schliessen. Zeigt der Link auf einen Abschnitt (#About …), dorthin gleiten. (Hugo 4.12.2026, 09:21: «die Buttons zu den
// Sektionen wieder koppeln». Vorher schloss sich nur das Menü: preventDefault oben hielt auch den Sprung zum Abschnitt auf.)
// Das Gleiten beginnt sofort, während die Unschärfe ausblendet (ohne Zoom stimmt das Ziel von Anfang an).
if(p===pth(location)){if(c)c.click();var h=u.hash&&document.getElementById(decodeURIComponent(u.hash.slice(1)));if(h)h.scrollIntoView({behavior:RM?'auto':'smooth'});return}
if(p==='/'){R.classList.add('mw-st');window.hsVT={to:p,type:'studio'};location.href=u.href;return}
// andere Seite: Menü schliessen, warten, bis die Unschärfe weg ist, dann wechseln
if(c)c.click();window.hsVT={to:p,type:'fade'};setTimeout(function(){location.href=u.href},dur())},true);
addEventListener('pageshow',function(){if(!R.classList.contains('mw-st'))return;R.classList.remove('mw-st');var c=document.querySelector('[data-menu-close]');if(c&&R.classList.contains('menu-open'))c.click()})})();

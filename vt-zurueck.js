/* SEITENÜBERGÄNGE, Website-Head, Teil 3: Rückflug Projektseite → Vorschau der Galerie mit dem ganzen Foto (1.1.0, 5.12.2026).
   Hugo 11:36: Zurück flog das Titelbild beschnitten in die Vorschau; es soll «in dem selben Format» zurückfliegen wie hin.
   Gemessen 5.12. (WebKit 26.6, Probeseiten): Safari malt im Seitenübergang nur das Bild der ALTEN Seite, das der neuen nicht. Also muss
   das alte Bild das ganze Foto enthalten. Darum stellt die Projektseite ihr Titelbild im Augenblick des Verlassens auf das ganze Foto um
   (es ragt dann über seinen Kasten) und meldet das Foto statt des Kastens an. Den Ausschnitt macht die Galerie und öffnet ihn unterwegs
   (galerie.js, «RÜCKFLUG»; Merker dafür: sessionStorage hs-voll). Die Reihenfolge zu Teil 1 (vt-head.js) ist egal: Beide melden dasselbe an.
   Nur beim Zurück (window.hsVT.back, gesetzt von Teil 1). Kommt die Projektseite später aus dem Speicher des Browsers zurück,
   steht das Titelbild wieder normal (pageshow). Eigenes Skript, weil Teil 1 an der Grenze von 2000 Zeichen steht.
   1.1.0: Der Kasten des Titelbilds wird für den Flug ganz durchsichtig (vorher blieb seine helle Grundfarbe stehen, Hugos Aufnahme 12:01:
   beiges Feld, während das Foto wegflog). Sein Stil wird als Ganzes gemerkt (m.b) und beim Zurückkommen wieder gesetzt. */
(function(){var d=document;
addEventListener('pageswap',function(e){var f=window.hsVT,a=e.activation,m,q,b,r,s,w;
if(!e.viewTransition||!f||!f.back||!a||a.navigationType!=='traverse')return;
m=d.querySelector('.pg-hero-media');q=m&&m.querySelector('img');if(!q||!q.naturalWidth)return;
b=q.getBoundingClientRect();r=q.naturalWidth/q.naturalHeight;s=q.style;m.b=m.style.cssText;m.style.background='none';m.style.overflow='visible';s.maxWidth='none';
if(r>b.width/b.height){w=b.height*r;s.width=w+'px';s.marginLeft=(b.width-w)/2+'px'}else{w=b.width/r;s.height=w+'px';s.marginTop=(b.height-w)/2+'px'}
m.style.viewTransitionName='';f.el=window.__hsEl=q;s.viewTransitionName='hs-hero';sessionStorage.setItem('hs-voll',1)});
addEventListener('pageshow',function(e){var q=e.persisted&&d.querySelector('.pg-hero-media img'),s;
if(q){s=q.style;s.width=s.height=s.maxWidth=s.marginLeft=s.marginTop='';s=q.parentNode;if(s.b!=null){s.style.cssText=s.b;s.style.viewTransitionName=''}}});
})();

/* Hugo 29.11.: Menu/Close reagieren auch, wenn die Seite noch nachrollt (iPhone schluckt dann den Klick). Fernseher-Aus ohne grauen Grund.
   01:25: Nach «Studio» und Zurück blieb das unsichtbare Menü liegen (Klasse menu-open entfernt, Panel noch display:flex); sein Close lag über dem Menu-Knopf. Beim Zeigen der Seite räumen. */
(function(){var R=document.documentElement,st=document.createElement('style');st.textContent='html.hp-crt-on{transition:none!important}';(document.head||R).appendChild(st);
function tidy(){if(R.classList.contains('menu-open'))return;var p=document.querySelector('[data-menu-panel]');if(p&&p.style.display){p.style.display='';p.setAttribute('aria-hidden','true');if('inert'in p)p.inert=true}}
addEventListener('pageshow',function(){tidy();setTimeout(tidy,60)});
var s=null;function f(e){return e.target&&e.target.closest?e.target.closest('[data-menu-open],[data-menu-close]'):null}
addEventListener('touchstart',function(e){var b=f(e);s=b&&e.touches.length===1?{b:b,x:e.touches[0].clientX,y:e.touches[0].clientY,t:Date.now()}:null},{passive:true,capture:true});
addEventListener('touchend',function(e){if(!s)return;var b=s.b,t=e.changedTouches[0],ok=Math.abs(t.clientX-s.x)<12&&Math.abs(t.clientY-s.y)<12&&Date.now()-s.t<700;s=null;if(!ok||e.cancelable===false)return;e.preventDefault();b.click()},{passive:false,capture:true});
addEventListener('touchcancel',function(){s=null},{passive:true,capture:true})})();
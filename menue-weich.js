/* MenueWeich 1.12.0 (Hugo 3.12.2026, 18:44, Aufnahme vom iPhone): Beim Öffnen des Menüs wird die Seite nur noch unscharf, nicht mehr
   vergrössert. Vorher wuchs sie um rund 13 % (--menu-scale im Website-Footer) und ragte danach hinter die Leiste des Browsers;
   das sah aus, als würde die Seite ihre Grösse ändern. scale:1 hier schlägt die Regel im Footer. */
(function(){var R=document.documentElement,s=document.createElement('style');
s.textContent=':root{--menu-bg-in:700ms;--menu-bg-out:650ms;--menu-bg-ease-in:cubic-bezier(.22,1,.36,1);--menu-bg-ease-out:cubic-bezier(.65,0,.35,1)}html body{transition:background-color 1s ease,filter var(--menu-bg-out) var(--menu-bg-ease-out)!important}html.menu-open body{scale:1!important;transition:background-color 1s ease,filter var(--menu-bg-in) var(--menu-bg-ease-in)!important}html.mw-go .menu-panel,html.mw-go .menu-toggle-wrap{opacity:0!important;pointer-events:none!important;transition:opacity .35s ease!important}html.mw-go body{transition:filter .35s cubic-bezier(.22,1,.36,1)!important}@media (prefers-reduced-motion:reduce){html body,html.menu-open body{transition:background-color 1s ease!important}}';
(document.head||R).appendChild(s);
function pth(u){return u.pathname.replace(/\/$/,'')||'/'}
addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('.menu-panel a[href]');if(!a||a.target||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey||e.button>0)return;var u;try{u=new URL(a.href,location.href)}catch(x){return}if(u.origin!==location.origin)return;e.preventDefault();e.stopImmediatePropagation();var p=pth(u),c=document.querySelector('[data-menu-close]');
if(p===pth(location)){if(c)c.click();return}
if(p==='/'){R.classList.add('mw-st');window.hsVT={to:p,type:'studio'};location.href=u.href;return}
if(c)c.click();window.hsVT={to:p,type:'fade'};var v=getComputedStyle(R).getPropertyValue('--menu-bg-out').trim(),ms=parseFloat(v)*(v.indexOf('ms')>-1?1:1000)||650;setTimeout(function(){location.href=u.href},ms)},true);
addEventListener('pageshow',function(){if(!R.classList.contains('mw-go')&&!R.classList.contains('mw-st'))return;R.classList.remove('mw-go','mw-st');var c=document.querySelector('[data-menu-close]');if(c&&R.classList.contains('menu-open'))c.click()})})();

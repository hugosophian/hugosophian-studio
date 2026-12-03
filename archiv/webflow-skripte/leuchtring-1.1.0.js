/* Hugo 29.11.: Meer-Cyan um «Kurze / Ausführliche Website». 01:17: eine Umdrehung mit Schwung und Auslaufen, seltener, blendet seidig ein und aus */
(function(){var c='@property --hs-a{syntax:"<angle>";inherits:false;initial-value:0deg}'+
'.menu-top>a{position:relative;overflow:visible!important;isolation:isolate}'+
'.menu-top>a::before,.menu-top>a::after{content:"";position:absolute;border-radius:inherit;pointer-events:none;opacity:0;'+
'background:conic-gradient(from var(--hs-a),rgba(25,211,218,0) 0 38%,rgba(25,211,218,.12) 58%,rgba(25,211,218,.45) 76%,#6ff3f6 86%,rgba(235,255,255,.95) 89%,rgba(95,243,245,.45) 93%,rgba(25,211,218,0) 99%);'+
'-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask:linear-gradient(#000 0 0) content-box exclude,linear-gradient(#000 0 0);'+
'animation:hsTurn 9s cubic-bezier(.65,0,.35,1) 1s infinite,hsFade 9s cubic-bezier(.37,0,.63,1) 1s infinite}'+
'.menu-top>a::before{inset:-3px;padding:3px;z-index:1}'+
'.menu-top>a::after{inset:-10px;padding:10px;filter:blur(8px);z-index:-1}'+
'@keyframes hsTurn{0%{--hs-a:0deg}45%,100%{--hs-a:360deg}}'+
'@keyframes hsFade{0%{opacity:0}12%{opacity:1}30%{opacity:1}50%,100%{opacity:0}}'+
'.menu-top>a::after{animation-name:hsTurn,hsFadeG}@keyframes hsFadeG{0%{opacity:0}12%{opacity:.7}30%{opacity:.7}50%,100%{opacity:0}}'+
'@media (prefers-reduced-motion:reduce){.menu-top>a::before,.menu-top>a::after{animation:none;opacity:.6;--hs-a:200deg}}';
var s=document.createElement('style');s.id='hs-ring';s.textContent=c;(document.head||document.documentElement).appendChild(s)})();
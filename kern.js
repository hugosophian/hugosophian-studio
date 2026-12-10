/*! Barba.js @barba/core 2.10.3 (12.8.2024), MIT-Lizenz, https://github.com/barbajs/barba – unverändert eingebaut (dist/barba.umd.js,
   sha384-T3/AkZI+fU7l5Ip18n7KLEi8r0LPLwiyIp0+anP6LuGlXmAwDS6l6YhmhJjiki/x). Kein zweiter Server, keine fremde Adresse: Die Datei kommt mit kern.min.js. */
!function(t,n){"object"==typeof exports&&"undefined"!=typeof module?module.exports=n():"function"==typeof define&&define.amd?define(n):(t||self).barba=n()}(this,function(){function t(t,n){for(var r=0;r<n.length;r++){var i=n[r];i.enumerable=i.enumerable||!1,i.configurable=!0,"value"in i&&(i.writable=!0),Object.defineProperty(t,"symbol"==typeof(e=function(t,n){if("object"!=typeof t||null===t)return t;var r=t[Symbol.toPrimitive];if(void 0!==r){var i=r.call(t,"string");if("object"!=typeof i)return i;throw new TypeError("@@toPrimitive must return a primitive value.")}return String(t)}(i.key))?e:String(e),i)}var e}function n(n,r,i){return r&&t(n.prototype,r),i&&t(n,i),Object.defineProperty(n,"prototype",{writable:!1}),n}function r(){return r=Object.assign?Object.assign.bind():function(t){for(var n=1;n<arguments.length;n++){var r=arguments[n];for(var i in r)Object.prototype.hasOwnProperty.call(r,i)&&(t[i]=r[i])}return t},r.apply(this,arguments)}function i(t,n){t.prototype=Object.create(n.prototype),t.prototype.constructor=t,o(t,n)}function e(t){return e=Object.setPrototypeOf?Object.getPrototypeOf.bind():function(t){return t.__proto__||Object.getPrototypeOf(t)},e(t)}function o(t,n){return o=Object.setPrototypeOf?Object.setPrototypeOf.bind():function(t,n){return t.__proto__=n,t},o(t,n)}function u(){if("undefined"==typeof Reflect||!Reflect.construct)return!1;if(Reflect.construct.sham)return!1;if("function"==typeof Proxy)return!0;try{return Boolean.prototype.valueOf.call(Reflect.construct(Boolean,[],function(){})),!0}catch(t){return!1}}function s(t,n,r){return s=u()?Reflect.construct.bind():function(t,n,r){var i=[null];i.push.apply(i,n);var e=new(Function.bind.apply(t,i));return r&&o(e,r.prototype),e},s.apply(null,arguments)}function f(t){var n="function"==typeof Map?new Map:void 0;return f=function(t){if(null===t||-1===Function.toString.call(t).indexOf("[native code]"))return t;if("function"!=typeof t)throw new TypeError("Super expression must either be null or a function");if(void 0!==n){if(n.has(t))return n.get(t);n.set(t,r)}function r(){return s(t,arguments,e(this).constructor)}return r.prototype=Object.create(t.prototype,{constructor:{value:r,enumerable:!1,writable:!0,configurable:!0}}),o(r,t)},f(t)}function c(t){if(void 0===t)throw new ReferenceError("this hasn't been initialised - super() hasn't been called");return t}var a,h=function(){this.before=void 0,this.beforeLeave=void 0,this.leave=void 0,this.afterLeave=void 0,this.beforeEnter=void 0,this.enter=void 0,this.afterEnter=void 0,this.after=void 0};!function(t){t[t.off=0]="off",t[t.error=1]="error",t[t.warning=2]="warning",t[t.info=3]="info",t[t.debug=4]="debug"}(a||(a={}));var v=a.off,d=/*#__PURE__*/function(){function t(t){this.t=void 0,this.t=t}t.getLevel=function(){return v},t.setLevel=function(t){return v=a[t]};var n=t.prototype;return n.error=function(){this.i(console.error,a.error,[].slice.call(arguments))},n.warn=function(){this.i(console.warn,a.warning,[].slice.call(arguments))},n.info=function(){this.i(console.info,a.info,[].slice.call(arguments))},n.debug=function(){this.i(console.log,a.debug,[].slice.call(arguments))},n.i=function(n,r,i){r<=t.getLevel()&&n.apply(console,["["+this.t+"] "].concat(i))},t}();function l(t){return t.replace(/([.+*?=^!:${}()[\]|/\\])/g,"\\$1")}function p(t){return t&&t.sensitive?"":"i"}var m={container:"container",history:"history",namespace:"namespace",prefix:"data-barba",prevent:"prevent",wrapper:"wrapper"},w=/*#__PURE__*/function(){function t(){this.o=m,this.u=void 0,this.h={after:null,before:null,parent:null}}var n=t.prototype;return n.toString=function(t){return t.outerHTML},n.toDocument=function(t){return this.u||(this.u=new DOMParser),this.u.parseFromString(t,"text/html")},n.toElement=function(t){var n=document.createElement("div");return n.innerHTML=t,n},n.getHtml=function(t){return void 0===t&&(t=document),this.toString(t.documentElement)},n.getWrapper=function(t){return void 0===t&&(t=document),t.querySelector("["+this.o.prefix+'="'+this.o.wrapper+'"]')},n.getContainer=function(t){return void 0===t&&(t=document),t.querySelector("["+this.o.prefix+'="'+this.o.container+'"]')},n.removeContainer=function(t){document.body.contains(t)&&(this.v(t),t.parentNode.removeChild(t))},n.addContainer=function(t,n){var r=this.getContainer()||this.h.before;r?this.l(t,r):this.h.after?this.h.after.parentNode.insertBefore(t,this.h.after):this.h.parent?this.h.parent.appendChild(t):n.appendChild(t)},n.getSibling=function(){return this.h},n.getNamespace=function(t){void 0===t&&(t=document);var n=t.querySelector("["+this.o.prefix+"-"+this.o.namespace+"]");return n?n.getAttribute(this.o.prefix+"-"+this.o.namespace):null},n.getHref=function(t){if(t.tagName&&"a"===t.tagName.toLowerCase()){if("string"==typeof t.href)return t.href;var n=t.getAttribute("href")||t.getAttribute("xlink:href");if(n)return this.resolveUrl(n.baseVal||n)}return null},n.resolveUrl=function(){var t=[].slice.call(arguments).length;if(0===t)throw new Error("resolveUrl requires at least one argument; got none.");var n=document.createElement("base");if(n.href=arguments[0],1===t)return n.href;var r=document.getElementsByTagName("head")[0];r.insertBefore(n,r.firstChild);for(var i,e=document.createElement("a"),o=1;o<t;o++)e.href=arguments[o],n.href=i=e.href;return r.removeChild(n),i},n.l=function(t,n){n.parentNode.insertBefore(t,n.nextSibling)},n.v=function(t){return this.h={after:t.nextElementSibling,before:t.previousElementSibling,parent:t.parentElement},this.h},t}(),b=new w,y=/*#__PURE__*/function(){function t(){this.p=void 0,this.m=[],this.P=-1}var i=t.prototype;return i.init=function(t,n){this.p="barba";var r={data:{},ns:n,scroll:{x:window.scrollX,y:window.scrollY},url:t};this.P=0,this.m.push(r);var i={from:this.p,index:this.P,states:[].concat(this.m)};window.history&&window.history.replaceState(i,"",t)},i.change=function(t,n,r){if(r&&r.state){var i=r.state,e=i.index;n=this.g(this.P-e),this.replace(i.states),this.P=e}else this.add(t,n);return n},i.add=function(t,n,r,i){var e=null!=r?r:this.R(n),o={data:null!=i?i:{},ns:"tmp",scroll:{x:window.scrollX,y:window.scrollY},url:t};switch(e){case"push":this.P=this.size,this.m.push(o);break;case"replace":this.set(this.P,o)}var u={from:this.p,index:this.P,states:[].concat(this.m)};switch(e){case"push":window.history&&window.history.pushState(u,"",t);break;case"replace":window.history&&window.history.replaceState(u,"",t)}},i.store=function(t,n){var i=n||this.P,e=this.get(i);e.data=r({},e.data,t),this.set(i,e);var o={from:this.p,index:this.P,states:[].concat(this.m)};window.history.replaceState(o,"")},i.update=function(t,n){var i=n||this.P,e=r({},this.get(i),t);this.set(i,e)},i.remove=function(t){t?this.m.splice(t,1):this.m.pop(),this.P--},i.clear=function(){this.m=[],this.P=-1},i.replace=function(t){this.m=t},i.get=function(t){return this.m[t]},i.set=function(t,n){return this.m[t]=n},i.R=function(t){var n="push",r=t,i=m.prefix+"-"+m.history;return r.hasAttribute&&r.hasAttribute(i)&&(n=r.getAttribute(i)),n},i.g=function(t){return Math.abs(t)>1?t>0?"forward":"back":0===t?"popstate":t>0?"back":"forward"},n(t,[{key:"current",get:function(){return this.m[this.P]}},{key:"previous",get:function(){return this.P<1?null:this.m[this.P-1]}},{key:"size",get:function(){return this.m.length}}]),t}(),P=new y,g=function(t,n){try{var r=function(){if(!n.next.html)return Promise.resolve(t).then(function(t){var r=n.next;if(t){var i=b.toElement(t.html);r.namespace=b.getNamespace(i),r.container=b.getContainer(i),r.url=t.url,r.html=t.html,P.update({ns:r.namespace});var e=b.toDocument(t.html);document.title=e.title}})}();return Promise.resolve(r&&r.then?r.then(function(){}):void 0)}catch(t){return Promise.reject(t)}},E=function t(n,r,i){return n instanceof RegExp?function(t,n){if(!n)return t;for(var r=/\((?:\?<(.*?)>)?(?!\?)/g,i=0,e=r.exec(t.source);e;)n.push({name:e[1]||i++,prefix:"",suffix:"",modifier:"",pattern:""}),e=r.exec(t.source);return t}(n,r):Array.isArray(n)?function(n,r,i){var e=n.map(function(n){return t(n,r,i).source});return new RegExp("(?:".concat(e.join("|"),")"),p(i))}(n,r,i):function(t,n,r){return function(t,n,r){void 0===r&&(r={});for(var i=r.strict,e=void 0!==i&&i,o=r.start,u=void 0===o||o,s=r.end,f=void 0===s||s,c=r.encode,a=void 0===c?function(t){return t}:c,h=r.delimiter,v=void 0===h?"/#?":h,d=r.endsWith,m="[".concat(l(void 0===d?"":d),"]|$"),w="[".concat(l(v),"]"),b=u?"^":"",y=0,P=t;y<P.length;y++){var g=P[y];if("string"==typeof g)b+=l(a(g));else{var E=l(a(g.prefix)),x=l(a(g.suffix));if(g.pattern)if(n&&n.push(g),E||x)if("+"===g.modifier||"*"===g.modifier){var R="*"===g.modifier?"?":"";b+="(?:".concat(E,"((?:").concat(g.pattern,")(?:").concat(x).concat(E,"(?:").concat(g.pattern,"))*)").concat(x,")").concat(R)}else b+="(?:".concat(E,"(").concat(g.pattern,")").concat(x,")").concat(g.modifier);else b+="+"===g.modifier||"*"===g.modifier?"((?:".concat(g.pattern,")").concat(g.modifier,")"):"(".concat(g.pattern,")").concat(g.modifier);else b+="(?:".concat(E).concat(x,")").concat(g.modifier)}}if(f)e||(b+="".concat(w,"?")),b+=r.endsWith?"(?=".concat(m,")"):"$";else{var k=t[t.length-1],O="string"==typeof k?w.indexOf(k[k.length-1])>-1:void 0===k;e||(b+="(?:".concat(w,"(?=").concat(m,"))?")),O||(b+="(?=".concat(w,"|").concat(m,")"))}return new RegExp(b,p(r))}(function(t,n){void 0===n&&(n={});for(var r=function(t){for(var n=[],r=0;r<t.length;){var i=t[r];if("*"!==i&&"+"!==i&&"?"!==i)if("\\"!==i)if("{"!==i)if("}"!==i)if(":"!==i)if("("!==i)n.push({type:"CHAR",index:r,value:t[r++]});else{var e=1,o="";if("?"===t[s=r+1])throw new TypeError('Pattern cannot start with "?" at '.concat(s));for(;s<t.length;)if("\\"!==t[s]){if(")"===t[s]){if(0==--e){s++;break}}else if("("===t[s]&&(e++,"?"!==t[s+1]))throw new TypeError("Capturing groups are not allowed at ".concat(s));o+=t[s++]}else o+=t[s++]+t[s++];if(e)throw new TypeError("Unbalanced pattern at ".concat(r));if(!o)throw new TypeError("Missing pattern at ".concat(r));n.push({type:"PATTERN",index:r,value:o}),r=s}else{for(var u="",s=r+1;s<t.length;){var f=t.charCodeAt(s);if(!(f>=48&&f<=57||f>=65&&f<=90||f>=97&&f<=122||95===f))break;u+=t[s++]}if(!u)throw new TypeError("Missing parameter name at ".concat(r));n.push({type:"NAME",index:r,value:u}),r=s}else n.push({type:"CLOSE",index:r,value:t[r++]});else n.push({type:"OPEN",index:r,value:t[r++]});else n.push({type:"ESCAPED_CHAR",index:r++,value:t[r++]});else n.push({type:"MODIFIER",index:r,value:t[r++]})}return n.push({type:"END",index:r,value:""}),n}(t),i=n.prefixes,e=void 0===i?"./":i,o="[^".concat(l(n.delimiter||"/#?"),"]+?"),u=[],s=0,f=0,c="",a=function(t){if(f<r.length&&r[f].type===t)return r[f++].value},h=function(t){var n=a(t);if(void 0!==n)return n;var i=r[f],e=i.index;throw new TypeError("Unexpected ".concat(i.type," at ").concat(e,", expected ").concat(t))},v=function(){for(var t,n="";t=a("CHAR")||a("ESCAPED_CHAR");)n+=t;return n};f<r.length;){var d=a("CHAR"),p=a("NAME"),m=a("PATTERN");if(p||m)-1===e.indexOf(b=d||"")&&(c+=b,b=""),c&&(u.push(c),c=""),u.push({name:p||s++,prefix:b,suffix:"",pattern:m||o,modifier:a("MODIFIER")||""});else{var w=d||a("ESCAPED_CHAR");if(w)c+=w;else if(c&&(u.push(c),c=""),a("OPEN")){var b=v(),y=a("NAME")||"",P=a("PATTERN")||"",g=v();h("CLOSE"),u.push({name:y||(P?s++:""),pattern:y&&!P?o:P,prefix:b,suffix:g,modifier:a("MODIFIER")||""})}else h("END")}}return u}(t,r),n,r)}(n,r,i)},x={__proto__:null,update:g,nextTick:function(){return new Promise(function(t){window.requestAnimationFrame(t)})},pathToRegexp:E},R=function(){return window.location.origin},k=function(t){return void 0===t&&(t=window.location.href),O(t).port},O=function(t){var n,r=t.match(/:\d+/);if(null===r)/^http/.test(t)&&(n=80),/^https/.test(t)&&(n=443);else{var i=r[0].substring(1);n=parseInt(i,10)}var e,o=t.replace(R(),""),u={},s=o.indexOf("#");s>=0&&(e=o.slice(s+1),o=o.slice(0,s));var f=o.indexOf("?");return f>=0&&(u=T(o.slice(f+1)),o=o.slice(0,f)),{hash:e,path:o,port:n,query:u}},T=function(t){return t.split("&").reduce(function(t,n){var r=n.split("=");return t[r[0]]=r[1],t},{})},A=function(t){return void 0===t&&(t=window.location.href),t.replace(/(\/#.*|\/|#.*)$/,"")},j={__proto__:null,getHref:function(){return window.location.href},getAbsoluteHref:function(t,n){return void 0===n&&(n=document.baseURI),new URL(t,n).href},getOrigin:R,getPort:k,getPath:function(t){return void 0===t&&(t=window.location.href),O(t).path},getQuery:function(t,n){return void 0===n&&(n=!1),n?JSON.stringify(O(t).query):O(t).query},getHash:function(t){return O(t).hash},parse:O,parseQuery:T,clean:A};function M(t,n,i,e,o){return void 0===n&&(n=2e3),new Promise(function(u,s){var f=new XMLHttpRequest;f.onreadystatechange=function(){if(f.readyState===XMLHttpRequest.DONE)if(200===f.status){var n=""!==f.responseURL&&f.responseURL!==t?f.responseURL:t;u({html:f.responseText,url:r({href:n},O(n))}),e.update(t,{status:"fulfilled",target:n})}else if(f.status){var o={status:f.status,statusText:f.statusText};i(t,o),s(o),e.update(t,{status:"rejected"})}},f.ontimeout=function(){var r=new Error("Timeout error ["+n+"]");i(t,r),s(r),e.update(t,{status:"rejected"})},f.onerror=function(){var n=new Error("Fetch error");i(t,n),s(n),e.update(t,{status:"rejected"})},f.open("GET",t),f.timeout=n,f.setRequestHeader("Accept","text/html,application/xhtml+xml,application/xml"),f.setRequestHeader("x-barba","yes"),o.all().forEach(function(t,n){f.setRequestHeader(n,t)}),f.send()})}function N(t){return!!t&&("object"==typeof t||"function"==typeof t)&&"function"==typeof t.then}function S(t,n){return void 0===n&&(n={}),function(){var r=arguments,i=!1,e=new Promise(function(e,o){n.async=function(){return i=!0,function(t,n){t?o(t):e(n)}};var u=t.apply(n,[].slice.call(r));i||(N(u)?u.then(e,o):e(u))});return e}}var C=/*#__PURE__*/function(t){function n(){var n;return(n=t.call(this)||this).logger=new d("@barba/core"),n.all=["ready","page","reset","currentAdded","currentRemoved","nextAdded","nextRemoved","beforeOnce","once","afterOnce","before","beforeLeave","leave","afterLeave","beforeEnter","enter","afterEnter","after"],n.registered=new Map,n.init(),n}i(n,t);var r=n.prototype;return r.init=function(){var t=this;this.registered.clear(),this.all.forEach(function(n){t[n]||(t[n]=function(r,i){t.registered.has(n)||t.registered.set(n,new Set),t.registered.get(n).add({ctx:i||{},fn:r})})})},r.do=function(t){var n=arguments,r=this;if(this.registered.has(t)){var i=Promise.resolve();return this.registered.get(t).forEach(function(t){i=i.then(function(){return S(t.fn,t.ctx).apply(void 0,[].slice.call(n,1))})}),i.catch(function(n){r.logger.debug("Hook error ["+t+"]"),r.logger.error(n)})}return Promise.resolve()},r.clear=function(){var t=this;this.all.forEach(function(n){delete t[n]}),this.init()},r.help=function(){this.logger.info("Available hooks: "+this.all.join(","));var t=[];this.registered.forEach(function(n,r){return t.push(r)}),this.logger.info("Registered hooks: "+t.join(","))},n}(h),L=new C,H=/*#__PURE__*/function(){function t(t){if(this.k=void 0,this.O=[],"boolean"==typeof t)this.k=t;else{var n=Array.isArray(t)?t:[t];this.O=n.map(function(t){return E(t)})}}return t.prototype.checkHref=function(t){if("boolean"==typeof this.k)return this.k;var n=O(t).path;return this.O.some(function(t){return null!==t.exec(n)})},t}(),_=/*#__PURE__*/function(t){function n(n){var r;return(r=t.call(this,n)||this).T=new Map,r}i(n,t);var e=n.prototype;return e.set=function(t,n,r,i,e){return this.T.set(t,{action:r,request:n,status:i,target:null!=e?e:t}),{action:r,request:n,status:i,target:e}},e.get=function(t){return this.T.get(t)},e.getRequest=function(t){return this.T.get(t).request},e.getAction=function(t){return this.T.get(t).action},e.getStatus=function(t){return this.T.get(t).status},e.getTarget=function(t){return this.T.get(t).target},e.has=function(t){return!this.checkHref(t)&&this.T.has(t)},e.delete=function(t){return this.T.delete(t)},e.update=function(t,n){var i=r({},this.T.get(t),n);return this.T.set(t,i),i},n}(H),D=/*#__PURE__*/function(){function t(){this.A=new Map}var n=t.prototype;return n.set=function(t,n){return this.A.set(t,n),{name:n}},n.get=function(t){return this.A.get(t)},n.all=function(){return this.A},n.has=function(t){return this.A.has(t)},n.delete=function(t){return this.A.delete(t)},n.clear=function(){return this.A.clear()},t}(),B=function(){return!window.history.pushState},q=function(t){return!t.el||!t.href},F=function(t){var n=t.event;return n.which>1||n.metaKey||n.ctrlKey||n.shiftKey||n.altKey},I=function(t){var n=t.el;return n.hasAttribute("target")&&"_blank"===n.target},U=function(t){var n=t.el;return void 0!==n.protocol&&window.location.protocol!==n.protocol||void 0!==n.hostname&&window.location.hostname!==n.hostname},$=function(t){var n=t.el;return void 0!==n.port&&k()!==k(n.href)},Q=function(t){var n=t.el;return n.getAttribute&&"string"==typeof n.getAttribute("download")},X=function(t){return t.el.hasAttribute(m.prefix+"-"+m.prevent)},z=function(t){return Boolean(t.el.closest("["+m.prefix+"-"+m.prevent+'="all"]'))},G=function(t){var n=t.href;return A(n)===A()&&k(n)===k()},J=/*#__PURE__*/function(t){function n(n){var r;return(r=t.call(this,n)||this).suite=[],r.tests=new Map,r.init(),r}i(n,t);var r=n.prototype;return r.init=function(){this.add("pushState",B),this.add("exists",q),this.add("newTab",F),this.add("blank",I),this.add("corsDomain",U),this.add("corsPort",$),this.add("download",Q),this.add("preventSelf",X),this.add("preventAll",z),this.add("sameUrl",G,!1)},r.add=function(t,n,r){void 0===r&&(r=!0),this.tests.set(t,n),r&&this.suite.push(t)},r.run=function(t,n,r,i){return this.tests.get(t)({el:n,event:r,href:i})},r.checkLink=function(t,n,r){var i=this;return this.suite.some(function(e){return i.run(e,t,n,r)})},n}(H),W=/*#__PURE__*/function(t){function n(r,i){var e;return void 0===i&&(i="Barba error"),(e=t.call.apply(t,[this].concat([].slice.call(arguments,2)))||this).error=void 0,e.label=void 0,e.error=r,e.label=i,Error.captureStackTrace&&Error.captureStackTrace(c(e),n),e.name="BarbaError",e}return i(n,t),n}(/*#__PURE__*/f(Error)),K=/*#__PURE__*/function(){function t(t){void 0===t&&(t=[]),this.logger=new d("@barba/core"),this.all=[],this.page=[],this.once=[],this.j=[{name:"namespace",type:"strings"},{name:"custom",type:"function"}],t&&(this.all=this.all.concat(t)),this.update()}var n=t.prototype;return n.add=function(t,n){"rule"===t?this.j.splice(n.position||0,0,n.value):this.all.push(n),this.update()},n.resolve=function(t,n){var r=this;void 0===n&&(n={});var i=n.once?this.once:this.page;i=i.filter(n.self?function(t){return t.name&&"self"===t.name}:function(t){return!t.name||"self"!==t.name});var e=new Map,o=i.find(function(i){var o=!0,u={};return n.self&&"self"===i.name?(e.set(i,u),!0):(r.j.reverse().forEach(function(n){o&&(o=r.M(i,n,t,u),i.from&&i.to&&(o=r.M(i,n,t,u,"from")&&r.M(i,n,t,u,"to")),i.from&&!i.to&&(o=r.M(i,n,t,u,"from")),!i.from&&i.to&&(o=r.M(i,n,t,u,"to")))}),e.set(i,u),o)}),u=e.get(o),s=[];if(s.push(n.once?"once":"page"),n.self&&s.push("self"),u){var f,c=[o];Object.keys(u).length>0&&c.push(u),(f=this.logger).info.apply(f,["Transition found ["+s.join(",")+"]"].concat(c))}else this.logger.info("No transition found ["+s.join(",")+"]");return o},n.update=function(){var t=this;this.all=this.all.map(function(n){return t.N(n)}).sort(function(t,n){return t.priority-n.priority}).reverse().map(function(t){return delete t.priority,t}),this.page=this.all.filter(function(t){return void 0!==t.leave||void 0!==t.enter}),this.once=this.all.filter(function(t){return void 0!==t.once})},n.M=function(t,n,r,i,e){var o=!0,u=!1,s=t,f=n.name,c=f,a=f,h=f,v=e?s[e]:s,d="to"===e?r.next:r.current;if(e?v&&v[f]:v[f]){switch(n.type){case"strings":default:var l=Array.isArray(v[c])?v[c]:[v[c]];d[c]&&-1!==l.indexOf(d[c])&&(u=!0),-1===l.indexOf(d[c])&&(o=!1);break;case"object":var p=Array.isArray(v[a])?v[a]:[v[a]];d[a]?(d[a].name&&-1!==p.indexOf(d[a].name)&&(u=!0),-1===p.indexOf(d[a].name)&&(o=!1)):o=!1;break;case"function":v[h](r)?u=!0:o=!1}u&&(e?(i[e]=i[e]||{},i[e][f]=s[e][f]):i[f]=s[f])}return o},n.S=function(t,n,r){var i=0;return(t[n]||t.from&&t.from[n]||t.to&&t.to[n])&&(i+=Math.pow(10,r),t.from&&t.from[n]&&(i+=1),t.to&&t.to[n]&&(i+=2)),i},n.N=function(t){var n=this;t.priority=0;var r=0;return this.j.forEach(function(i,e){r+=n.S(t,i.name,e+1)}),t.priority=r,t},t}();function V(t,n){try{var r=t()}catch(t){return n(t)}return r&&r.then?r.then(void 0,n):r}var Y=/*#__PURE__*/function(){function t(t){void 0===t&&(t=[]),this.logger=new d("@barba/core"),this.store=void 0,this.C=!1,this.store=new K(t)}var r=t.prototype;return r.get=function(t,n){return this.store.resolve(t,n)},r.doOnce=function(t){var n=t.data,r=t.transition;try{var i=function(){e.C=!1},e=this,o=r||{};e.C=!0;var u=V(function(){return Promise.resolve(e.L("beforeOnce",n,o)).then(function(){return Promise.resolve(e.once(n,o)).then(function(){return Promise.resolve(e.L("afterOnce",n,o)).then(function(){})})})},function(t){e.C=!1,e.logger.debug("Transition error [before/after/once]"),e.logger.error(t)});return Promise.resolve(u&&u.then?u.then(i):i())}catch(t){return Promise.reject(t)}},r.doPage=function(t){var n=t.data,r=t.transition,i=t.page,e=t.wrapper;try{var o=function(t){u.C=!1},u=this,s=r||{},f=!0===s.sync||!1;u.C=!0;var c=V(function(){function t(){return Promise.resolve(u.L("before",n,s)).then(function(){function t(t){return Promise.resolve(u.remove(n)).then(function(){return Promise.resolve(u.L("after",n,s)).then(function(){})})}var r=function(){if(f)return V(function(){return Promise.resolve(u.add(n,e)).then(function(){return Promise.resolve(u.L("beforeLeave",n,s)).then(function(){return Promise.resolve(u.L("beforeEnter",n,s)).then(function(){return Promise.resolve(Promise.all([u.leave(n,s),u.enter(n,s)])).then(function(){return Promise.resolve(u.L("afterLeave",n,s)).then(function(){return Promise.resolve(u.L("afterEnter",n,s)).then(function(){})})})})})})},function(t){if(u.H(t))throw new W(t,"Transition error [sync]")});var t=function(t){return V(function(){var t=function(){if(!1!==r)return Promise.resolve(u.add(n,e)).then(function(){return Promise.resolve(u.L("beforeEnter",n,s)).then(function(){return Promise.resolve(u.enter(n,s,r)).then(function(){return Promise.resolve(u.L("afterEnter",n,s)).then(function(){})})})})}();if(t&&t.then)return t.then(function(){})},function(t){if(u.H(t))throw new W(t,"Transition error [before/after/enter]")})},r=!1,o=V(function(){return Promise.resolve(u.L("beforeLeave",n,s)).then(function(){return Promise.resolve(Promise.all([u.leave(n,s),g(i,n)]).then(function(t){return t[0]})).then(function(t){return r=t,Promise.resolve(u.L("afterLeave",n,s)).then(function(){})})})},function(t){if(u.H(t))throw new W(t,"Transition error [before/after/leave]")});return o&&o.then?o.then(t):t()}();return r&&r.then?r.then(t):t()})}var r=function(){if(f)return Promise.resolve(g(i,n)).then(function(){})}();return r&&r.then?r.then(t):t()},function(t){if(u.C=!1,t.name&&"BarbaError"===t.name)throw u.logger.debug(t.label),u.logger.error(t.error),t;throw u.logger.debug("Transition error [page]"),u.logger.error(t),t});return Promise.resolve(c&&c.then?c.then(o):o())}catch(t){return Promise.reject(t)}},r.once=function(t,n){try{return Promise.resolve(L.do("once",t,n)).then(function(){return n.once?S(n.once,n)(t):Promise.resolve()})}catch(t){return Promise.reject(t)}},r.leave=function(t,n){try{return Promise.resolve(L.do("leave",t,n)).then(function(){return n.leave?S(n.leave,n)(t):Promise.resolve()})}catch(t){return Promise.reject(t)}},r.enter=function(t,n,r){try{return Promise.resolve(L.do("enter",t,n)).then(function(){return n.enter?S(n.enter,n)(t,r):Promise.resolve()})}catch(t){return Promise.reject(t)}},r.add=function(t,n){try{return b.addContainer(t.next.container,n),L.do("nextAdded",t),Promise.resolve()}catch(t){return Promise.reject(t)}},r.remove=function(t){try{return b.removeContainer(t.current.container),L.do("currentRemoved",t),Promise.resolve()}catch(t){return Promise.reject(t)}},r.H=function(t){return t.message?!/Timeout error|Fetch error/.test(t.message):!t.status},r.L=function(t,n,r){try{return Promise.resolve(L.do(t,n,r)).then(function(){return r[t]?S(r[t],r)(n):Promise.resolve()})}catch(t){return Promise.reject(t)}},n(t,[{key:"isRunning",get:function(){return this.C},set:function(t){this.C=t}},{key:"hasOnce",get:function(){return this.store.once.length>0}},{key:"hasSelf",get:function(){return this.store.all.some(function(t){return"self"===t.name})}},{key:"shouldWait",get:function(){return this.store.all.some(function(t){return t.to&&!t.to.route||t.sync})}}]),t}(),Z=/*#__PURE__*/function(){function t(t){var n=this;this.names=["beforeLeave","afterLeave","beforeEnter","afterEnter"],this.byNamespace=new Map,0!==t.length&&(t.forEach(function(t){n.byNamespace.set(t.namespace,t)}),this.names.forEach(function(t){L[t](n._(t))}))}return t.prototype._=function(t){var n=this;return function(r){var i=t.match(/enter/i)?r.next:r.current,e=n.byNamespace.get(i.namespace);return e&&e[t]?S(e[t],e)(r):Promise.resolve()}},t}();Element.prototype.matches||(Element.prototype.matches=Element.prototype.msMatchesSelector||Element.prototype.webkitMatchesSelector),Element.prototype.closest||(Element.prototype.closest=function(t){var n=this;do{if(n.matches(t))return n;n=n.parentElement||n.parentNode}while(null!==n&&1===n.nodeType);return null});var tt={container:null,html:"",namespace:"",url:{hash:"",href:"",path:"",port:null,query:{}}},nt=/*#__PURE__*/function(){function t(){this.version="2.10.3",this.schemaPage=tt,this.Logger=d,this.logger=new d("@barba/core"),this.plugins=[],this.timeout=void 0,this.cacheIgnore=void 0,this.cacheFirstPage=void 0,this.prefetchIgnore=void 0,this.preventRunning=void 0,this.hooks=L,this.cache=void 0,this.headers=void 0,this.prevent=void 0,this.transitions=void 0,this.views=void 0,this.dom=b,this.helpers=x,this.history=P,this.request=M,this.url=j,this.D=void 0,this.B=void 0,this.q=void 0,this.F=void 0}var i=t.prototype;return i.use=function(t,n){var r=this.plugins;r.indexOf(t)>-1?this.logger.warn("Plugin ["+t.name+"] already installed."):"function"==typeof t.install?(t.install(this,n),r.push(t)):this.logger.warn("Plugin ["+t.name+'] has no "install" method.')},i.init=function(t){var n=void 0===t?{}:t,i=n.transitions,e=void 0===i?[]:i,o=n.views,u=void 0===o?[]:o,s=n.schema,f=void 0===s?m:s,c=n.requestError,a=n.timeout,h=void 0===a?2e3:a,v=n.cacheIgnore,l=void 0!==v&&v,p=n.cacheFirstPage,w=void 0!==p&&p,b=n.prefetchIgnore,y=void 0!==b&&b,P=n.preventRunning,g=void 0!==P&&P,E=n.prevent,x=void 0===E?null:E,R=n.debug,k=n.logLevel;if(d.setLevel(!0===(void 0!==R&&R)?"debug":void 0===k?"off":k),this.logger.info(this.version),Object.keys(f).forEach(function(t){m[t]&&(m[t]=f[t])}),this.B=c,this.timeout=h,this.cacheIgnore=l,this.cacheFirstPage=w,this.prefetchIgnore=y,this.preventRunning=g,this.q=this.dom.getWrapper(),!this.q)throw new Error("[@barba/core] No Barba wrapper found");this.I();var O=this.data.current;if(!O.container)throw new Error("[@barba/core] No Barba container found");if(this.cache=new _(l),this.headers=new D,this.prevent=new J(y),this.transitions=new Y(e),this.views=new Z(u),null!==x){if("function"!=typeof x)throw new Error("[@barba/core] Prevent should be a function");this.prevent.add("preventCustom",x)}this.history.init(O.url.href,O.namespace),w&&this.cache.set(O.url.href,Promise.resolve({html:O.html,url:O.url}),"init","fulfilled"),this.U=this.U.bind(this),this.$=this.$.bind(this),this.X=this.X.bind(this),this.G(),this.plugins.forEach(function(t){return t.init()});var T=this.data;T.trigger="barba",T.next=T.current,T.current=r({},this.schemaPage),this.hooks.do("ready",T),this.once(T),this.I()},i.destroy=function(){this.I(),this.J(),this.history.clear(),this.hooks.clear(),this.plugins=[]},i.force=function(t){window.location.assign(t)},i.go=function(t,n,r){var i;if(void 0===n&&(n="barba"),this.F=null,this.transitions.isRunning)this.force(t);else if(!(i="popstate"===n?this.history.current&&this.url.getPath(this.history.current.url)===this.url.getPath(t)&&this.url.getQuery(this.history.current.url,!0)===this.url.getQuery(t,!0):this.prevent.run("sameUrl",null,null,t))||this.transitions.hasSelf)return n=this.history.change(this.cache.has(t)?this.cache.get(t).target:t,n,r),r&&(r.stopPropagation(),r.preventDefault()),this.page(t,n,null!=r?r:void 0,i)},i.once=function(t){try{var n=this;return Promise.resolve(n.hooks.do("beforeEnter",t)).then(function(){function r(){return Promise.resolve(n.hooks.do("afterEnter",t)).then(function(){})}var i=function(){if(n.transitions.hasOnce){var r=n.transitions.get(t,{once:!0});return Promise.resolve(n.transitions.doOnce({transition:r,data:t})).then(function(){})}}();return i&&i.then?i.then(r):r()})}catch(t){return Promise.reject(t)}},i.page=function(t,n,i,e){try{var o,u=function(){var t=s.data;return Promise.resolve(s.hooks.do("page",t)).then(function(){var n=function(n,r){try{var i=(u=s.transitions.get(t,{once:!1,self:e}),Promise.resolve(s.transitions.doPage({data:t,page:o,transition:u,wrapper:s.q})).then(function(){s.I()}))}catch(t){return r()}var u;return i&&i.then?i.then(void 0,r):i}(0,function(){0===d.getLevel()&&s.force(t.next.url.href)});if(n&&n.then)return n.then(function(){})})},s=this;if(s.data.next.url=r({href:t},s.url.parse(t)),s.data.trigger=n,s.data.event=i,s.cache.has(t))o=s.cache.update(t,{action:"click"}).request;else{var f=s.request(t,s.timeout,s.onRequestError.bind(s,n),s.cache,s.headers);f.then(function(r){r.url.href!==t&&s.history.add(r.url.href,n,"replace")}),o=s.cache.set(t,f,"click","pending").request}var c=function(){if(s.transitions.shouldWait)return Promise.resolve(g(o,s.data)).then(function(){})}();return Promise.resolve(c&&c.then?c.then(u):u())}catch(t){return Promise.reject(t)}},i.onRequestError=function(t){this.transitions.isRunning=!1;var n=[].slice.call(arguments,1),r=n[0],i=n[1],e=this.cache.getAction(r);return this.cache.delete(r),this.B&&!1===this.B(t,e,r,i)||"click"===e&&this.force(r),!1},i.prefetch=function(t){var n=this;t=this.url.getAbsoluteHref(t),this.cache.has(t)||this.cache.set(t,this.request(t,this.timeout,this.onRequestError.bind(this,"barba"),this.cache,this.headers).catch(function(t){n.logger.error(t)}),"prefetch","pending")},i.G=function(){!0!==this.prefetchIgnore&&(document.addEventListener("mouseover",this.U),document.addEventListener("touchstart",this.U)),document.addEventListener("click",this.$),window.addEventListener("popstate",this.X)},i.J=function(){!0!==this.prefetchIgnore&&(document.removeEventListener("mouseover",this.U),document.removeEventListener("touchstart",this.U)),document.removeEventListener("click",this.$),window.removeEventListener("popstate",this.X)},i.U=function(t){var n=this,r=this.W(t);if(r){var i=this.url.getAbsoluteHref(this.dom.getHref(r));this.prevent.checkHref(i)||this.cache.has(i)||this.cache.set(i,this.request(i,this.timeout,this.onRequestError.bind(this,r),this.cache,this.headers).catch(function(t){n.logger.error(t)}),"enter","pending")}},i.$=function(t){var n=this.W(t);if(n){if(this.transitions.isRunning&&this.preventRunning)return t.preventDefault(),void t.stopPropagation();this.F=t,this.go(this.dom.getHref(n),n,t)}},i.X=function(t){this.go(this.url.getHref(),"popstate",t)},i.W=function(t){for(var n=t.target;n&&!this.dom.getHref(n);)n=n.parentNode;if(n&&!this.prevent.checkLink(n,t,this.dom.getHref(n)))return n},i.I=function(){var t=this.url.getHref(),n={container:this.dom.getContainer(),html:this.dom.getHtml(),namespace:this.dom.getNamespace(),url:r({href:t},this.url.parse(t))};this.D={current:n,event:void 0,next:r({},this.schemaPage),trigger:void 0},this.hooks.do("reset",this.data)},n(t,[{key:"data",get:function(){return this.D}},{key:"wrapper",get:function(){return this.q}}]),t}();return new nt});

/* ============================================================
   KERN · hugosophian.studio · Unterbau für nahtlose Seitenwechsel (Barba.js)        Version 1.0.1 (6.12.2026)
   Hugo 5.12.2026: «Lass es einmal richtig umbauen» – die ganze Website läuft in EINEM Dokument, Barba tauscht den Inhalt
   des Elements «Seite» (Designer: Klasse seite, data-barba="container", data-barba-namespace). Optisch bleibt alles, wie es war.

   Teile (src/kern/, in Namensreihenfolge zu kern.js zusammengesetzt, tools/build.sh):
     00-barba    Barba.js 2.10.3, unverändert
     10-leben    Lebenszyklus einer Seite: was eine Seite anlegt, räumt der Unterbau beim Verlassen wieder ab
     20-crt      Fernseher aus / an (eine Fassung für alle Seiten)
     30-wechsel  Seitenwechsel: Barba, Übergänge, Kopf der Seite, Rollposition, Fokus
     40-rundum   Kleinteile, die früher einzelne Website-Skripte waren (Menü-Schleier, Menü-Links, Magnet-Knopf, Hochformat …)
     90-start    Start beim ersten Laden

   EINE REGEL FÜR ALLE SEITEN-SKRIPTE (home.js, galerie.js, projekt.js, alchemist-kurz.js, alchemist.js, werkstatt.js):
     hs.modul('namespace', function (S, wurzel, K) { … return { stopp, pause, weiter, bereit }; });
     S       Lebenszyklus (unten): Ereignisse an Fenster und Dokument, Zeitgeber, Bild-Schleifen, Beobachter und Zeichenflächen laufen
             über S und enden von selbst, wenn die Seite verlassen wird. Elemente im Container braucht niemand abzuräumen.
     wurzel  das Element «Seite» dieser Seite
     K       woher man kommt: { von, art, zurueck }
   ============================================================ */
(function () {
  'use strict';
  var hs = window.hs = window.hs || { m: {}, l: [], modul: function (n, f) { hs.m[n] = f; if (hs.da) hs.da(n); } };
  if (hs.kern) return;   // nur einmal
  hs.kern = '1.0.1';
  var R = document.documentElement, D = document;

  // ---------- Was bleibt, wenn eine Seite geht ----------
  // Klassen am <html>, die nicht zu einer Seite gehören (Webflow, Unterbau, Fernseher). Alle anderen setzt eine Seite und sie gehen mit ihr.
  var KLASSE_BLEIBT = /^(w-mod-|hs-|hp-crt-|mh-js$|pg-js$)/;
  // Elemente direkt an <html> oder <body>, die bleiben: Kopf, Body, Skripte und Stile, die Container selbst und alles mit data-hs-fest.
  function bleibt(e) {
    return /^(HEAD|BODY|SCRIPT|STYLE|LINK|NOSCRIPT)$/.test(e.tagName) || e.hasAttribute('data-hs-fest') || e.getAttribute('data-barba') === 'container' ||
      (e.classList && e.classList.contains('w-webflow-badge'));
  }
  function fremde(eltern) { return [].filter.call(eltern.children, function (e) { return !bleibt(e); }); }

  // ---------- Lebenszyklus einer Seite ----------
  function Leben(ns, wurzel) {
    var S = { ns: ns, wurzel: wurzel, aus: false, ruht: false, merker: hs.merker };
    var L = [], Z = {}, T = {}, B = {}, O = [], F = [], A = [], W = [], lager = null;
    var kopfVorher = [].slice.call(D.head.children);

    // Ereignisse an Dingen, die bleiben (Fenster, Dokument, <html>, <body>, Medien-Abfragen). Pause nimmt sie ab, Weiter hängt sie wieder an.
    // «load» und «DOMContentLoaded» sind bei einer Seite, die der Unterbau einsetzt, längst vorbei: Wer darauf wartet, wird gleich danach gerufen.
    S.an = function (z, e, f, o) {
      if (!z || S.aus) return;
      if ((z === window && e === 'load' && D.readyState === 'complete') || (z === D && e === 'DOMContentLoaded' && D.readyState !== 'loading')) { S.zeit(function () { f.call(z, new Event(e)); }, 0); return; }
      L.push([z, e, f, o]); if (!S.ruht) z.addEventListener(e, f, o);
    };
    S.ab = function (z, e, f, o) {
      for (var i = L.length; i--;) if (L[i][0] === z && L[i][1] === e && L[i][2] === f) L.splice(i, 1);
      if (z) z.removeEventListener(e, f, o);
    };
    S.uebernimm = function (liste) { (liste || []).forEach(function (l) { L.push(l); }); };   // Ereignisse, die vor dem Unterbau angehängt wurden (Website-Code)

    // Zeitgeber und Bild-Schleifen: Die Kennung ist die des Browsers (clearTimeout mit fremder Kennung trifft so nie einen eigenen Zeitgeber).
    // Nach dem Stopp läuft nichts mehr; in der Pause wartet der Aufruf, bis es weitergeht.
    function lauf(f, a, bild) {
      if (S.aus || typeof f !== 'function') return;
      if (S.ruht) { W.push([f, a, bild]); return; }
      f.apply(window, a || []);
    }
    S.zeit = function (f, ms) { var a = [].slice.call(arguments, 2), id = window.setTimeout(function () { delete Z[id]; lauf(f, a); }, ms); Z[id] = 1; return id; };
    S.zeitAus = function (id) { window.clearTimeout(id); delete Z[id]; };
    S.takt = function (f, ms) { var a = [].slice.call(arguments, 2), id = window.setInterval(function () { if (!S.ruht) lauf(f, a); }, ms); T[id] = 1; return id; };
    S.taktAus = function (id) { window.clearInterval(id); delete T[id]; };
    S.bild = function (f) { var id = window.requestAnimationFrame(function (t) { delete B[id]; lauf(f, [t], 1); }); B[id] = 1; return id; };
    S.bildAus = function (id) { window.cancelAnimationFrame(id); delete B[id]; };

    // Beobachter: wie die des Browsers, aber vermerkt (beim Stopp getrennt) und in der Pause stumm
    function beob(Kl) {
      if (!Kl) return Kl;
      function N(cb, o) { var b = new Kl(function (x, y) { if (!S.aus && !S.ruht) cb(x, y); }, o); O.push(b); return b; }
      N.prototype = Kl.prototype;
      if (Kl.supportedEntryTypes) N.supportedEntryTypes = Kl.supportedEntryTypes;
      return N;
    }
    S.Beobachter = { Mutation: beob(window.MutationObserver), Resize: beob(window.ResizeObserver), Intersection: beob(window.IntersectionObserver), Performance: beob(window.PerformanceObserver) };

    // Zeichenflächen: vermerkt, damit der Stopp ihren Speicher freigibt (am iPhone ist der knapp; 3D-Flächen gibt es nur wenige zugleich)
    S.neu = function (tag) {
      var e = D.createElement(tag);
      if (String(tag).toLowerCase() === 'canvas') {
        F.push(e);
        var holen = e.getContext;
        e.getContext = function (art) { var k = holen.apply(e, arguments); if (k && /webgl/.test(art)) e.__hs3d = k; return k; };
      }
      return e;
    };
    S.raeum = function (f) { A.push(f); };                    // eigener Abräumer einer Seite
    S.geh = function (href, plan) { hs.geh(href, plan); };    // Seitenwechsel über den Unterbau
    S.tipp = function () { hs.tipp(); };                      // gleich im Klick aufrufen, wenn S.geh erst nach einem Abgang kommt (Verlauf, siehe 30-wechsel.js)

    function leise(f) { try { f(); } catch (e) { if (window.console) console.error('[hs]', e); } }
    function frei(c) {
      leise(function () {
        if (c.__hs3d) { var v = c.__hs3d.getExtension('WEBGL_lose_context'); if (v) v.loseContext(); c.__hs3d = null; }
        c.width = c.height = 0;
      });
    }
    function eigeneStile() { return [].filter.call(D.head.children, function (e) { return e.tagName === 'STYLE' && kopfVorher.indexOf(e) < 0 && !e.hasAttribute('data-hs-fest'); }); }
    // Was die Seite ausserhalb ihres Containers angelegt hat: Elemente an <html> und <body>, Klassen und Stil am <html>, Stil am <body>, eigene Stile
    function auslagern() {
      var l = { html: fremde(R), body: fremde(D.body), stile: eigeneStile(), klassen: [].filter.call(R.classList, function (k) { return !KLASSE_BLEIBT.test(k); }),
        stil: R.getAttribute('style'), bstil: D.body.getAttribute('style') };
      l.html.concat(l.body, l.stile).forEach(function (e) { e.remove(); });
      l.klassen.forEach(function (k) { R.classList.remove(k); });
      R.removeAttribute('style'); D.body.removeAttribute('style');
      return l;
    }
    function einlagern(l) {
      l.stile.forEach(function (e) { D.head.appendChild(e); });
      l.body.forEach(function (e) { D.body.appendChild(e); });
      l.html.forEach(function (e) { R.appendChild(e); });
      l.klassen.forEach(function (k) { R.classList.add(k); });
      if (l.stil) R.setAttribute('style', l.stil);
      if (l.bstil) D.body.setAttribute('style', l.bstil);
    }

    // Seite verlassen: alles endet, alles Eigene ausserhalb des Containers verschwindet.
    // EINE SEITE IM HINTERGRUND ENDET, OHNE DAS DOKUMENT ANZUFASSEN (1.0.1, 6.12.2026, Hugos Aufnahme 06:08: Nach Galerie → Auswahl → Zurück →
    // Zurück → Auswahl → Werkstatt → Zurück → Zurück stand die Galerie ohne Stil und ohne Menü-Knopf da). Von ihr hängt nichts mehr am Dokument,
    // S.ruh hat alles weggelegt (lager). Bis 1.0.0 holte der Stopp das Weggelegte zuerst zurück und räumte danach das ganze Dokument ab.
    // Das traf die Seite, die gerade zu sehen war, sobald ein neuer Weg die Seiten «weiter vorn» im Verlauf abschnitt (30-wechsel.js, alteWeg):
    // Sie verlor ihr Menü, ihre Klassen und ihren Stil am <html> und legte danach nichts mehr davon in den Hintergrund.
    function flaechenIn(e) { return e && e.querySelectorAll ? [].slice.call(e.querySelectorAll('canvas')) : []; }
    S.stopp = function () {
      if (S.aus) return;
      var hinten = S.ruht, l = lager; lager = null;
      A.forEach(leise);
      S.aus = true;
      L.forEach(function (x) { leise(function () { x[0].removeEventListener(x[1], x[2], x[3]); }); }); L = [];
      Object.keys(Z).forEach(function (i) { window.clearTimeout(+i); }); Object.keys(T).forEach(function (i) { window.clearInterval(+i); });
      Object.keys(B).forEach(function (i) { window.cancelAnimationFrame(+i); }); Z = {}; T = {}; B = {}; W = [];
      O.forEach(function (b) { leise(function () { b.disconnect(); }); }); O = [];
      var flaechen = F.concat(flaechenIn(wurzel));
      if (l) l.html.concat(l.body).forEach(function (e) { flaechen = flaechen.concat(flaechenIn(e)); });   // auch Zeichenflächen im Weggelegten geben ihren Speicher frei
      flaechen.forEach(frei); F = [];
      if (!hinten) auslagern();
    };
    // Pause: Die Seite bleibt im Hintergrund erhalten (wie früher im Speicher des Browsers). Nichts läuft, nichts hört zu,
    // ihr Zustand am <html> ist weggelegt. Weiter stellt alles wieder her.
    // Die Seite erfährt beides so, wie es früher der Browser meldete, wenn er eine Seite in seinen Speicher legte und wieder holte:
    // «pagehide» und «pageshow» mit persisted = true, aber nur an ihre eigenen Zuhörer (nicht ans ganze Fenster).
    function melde(name) {
      var e; try { e = new PageTransitionEvent(name, { persisted: true }); } catch (er) { e = new Event(name); try { Object.defineProperty(e, 'persisted', { value: true }); } catch (er2) {} }
      L.slice().forEach(function (l) { if (l[0] === window && l[1] === name) leise(function () { l[2].call(window, e); }); });
    }
    // Was ein Element verliert, wenn es aus dem Dokument genommen wird, und der Speicher des Browsers früher behielt: die Rollposition in seinem
    // Inneren (z. B. das Band «More Projects», offene Listen). Vor der Pause gemerkt, beim Weiter zurückgesetzt.
    var innen = [];
    function merkInnen() {
      innen = [];
      [wurzel].concat(fremde(R), fremde(D.body)).forEach(function (w) {
        if (!w || !w.querySelectorAll) return;
        [w].concat([].slice.call(w.querySelectorAll('*'))).forEach(function (e) { if (e.scrollLeft || e.scrollTop) innen.push([e, e.scrollLeft, e.scrollTop]); });
      });
    }
    S.ruh = function () {
      if (S.aus || S.ruht) return;
      melde('pagehide');
      leise(merkInnen);
      S.ruht = true;
      L.forEach(function (l) { l[0].removeEventListener(l[1], l[2], l[3]); });
      lager = auslagern();
    };
    // davor(): läuft, sobald der Zustand der Seite wieder am Dokument hängt, aber bevor sie etwas hört (z. B. an die alte Rollposition gehen)
    S.weiter = function (davor) {
      if (S.aus || !S.ruht) return;
      S.ruht = false;
      if (lager) einlagern(lager); lager = null;
      innen.forEach(function (r) { leise(function () { if (r[0].scrollTo) r[0].scrollTo({ left: r[1], top: r[2], behavior: 'instant' }); else { r[0].scrollLeft = r[1]; r[0].scrollTop = r[2]; } }); }); innen = [];
      if (davor) leise(davor);
      // ZUERST STEHT DIE SEITE SO DA, WIE SIE VERLASSEN WURDE, DANN ERFÄHRT SIE IHRE RÜCKKEHR (1.0.1, 6.12.2026, Hugos Aufnahme 06:08: Zurück von der
      // kurzen Seite auf die Auswahl /alchemist war ein harter Schnitt, Zurück von der Werkstatt glitt weich). So war es früher mit dem Speicher des
      // Browsers: Die Seite stand im verlassenen Zustand da, und was sie im «pageshow» zurücksetzt, glitt mit ihren Übergängen zurück (z. B. die
      // zwei Hälften der Auswahl, 1.1 s). Ein eben wieder eingesetztes Element hat für WebKit (Safari und Chrome am iPhone) aber noch keinen
      // Ausgangszustand, solange der Browser es nicht einmal berechnet hat: Dann gibt es keinen Übergang, je nach Weg mal so, mal so (im
      // Test-WebKit nachgestellt). Das Lesen der Höhe lässt den Browser den Stand einmal berechnen.
      leise(function () { void wurzel.offsetHeight; });
      // Das Zurücksetzen der Rollposition (davor) löst im Browser ein «scroll» aus, das es früher beim Holen aus dem Speicher nicht gab: Die Seite
      // hielte es für eine Bewegung des Besuchers (z. B. zeigte der Menü-Knopf sich dann am Seitenende). Darum hören ihre «scroll»-Zuhörer am
      // Fenster und am Dokument erst zwei Bilder später wieder zu, wenn dieses eine Ereignis vorbei ist.
      var spaeter = [];
      L.forEach(function (l) { if (l[1] === 'scroll' && (l[0] === window || l[0] === D)) spaeter.push(l); else l[0].addEventListener(l[1], l[2], l[3]); });
      if (spaeter.length) window.requestAnimationFrame(function () { window.requestAnimationFrame(function () {
        if (S.aus || S.ruht) return;
        spaeter.forEach(function (l) { if (L.indexOf(l) > -1) l[0].addEventListener(l[1], l[2], l[3]); });
      }); });
      melde('pageshow');
      var w = W; W = [];
      w.forEach(function (x) { if (x[2]) S.bild(x[0]); else S.zeit.apply(null, [x[0], 0].concat(x[1] || [])); });
    };
    // Zähler für die Mess-Anzeige und den Dauerlauf
    S.zahl = function () { return { e: L.length, z: Object.keys(Z).length + Object.keys(T).length, b: Object.keys(B).length, o: O.length, f: F.length }; };
    return S;
  }
  hs.Leben = Leben;

  // Merker für genau einen Wechsel (früher sessionStorage: hp-return, hp-backin, hs-flug, ak-fly, al-in). Im selben Dokument reicht der Speicher
  // der Seite; nach einem frischen Laden gibt es keinen Merker, wie es sein soll.
  var merk = {};
  hs.merker = {
    getItem: function (k) { return Object.prototype.hasOwnProperty.call(merk, k) ? merk[k] : null; },
    setItem: function (k, v) { merk[k] = String(v); },
    removeItem: function (k) { delete merk[k]; }
  };

  // ============================================================
  // 20 · FERNSEHER AUS / AN – eine Fassung für alle Seiten (bis 5.12.2026 stand derselbe Code dreimal: home.js, galerie.js, galerie-menue.js)
  //   hs.crt.aus(fertig, zu)   Bild klappt zu, Blitz, Nadel, Lichtpunkt. zu(): sobald die Maske zu ist. fertig(): sobald der Punkt steht.
  //   hs.crt.punktAus(fertig)  Weg zum Studio: Der Lichtpunkt blendet aus, sobald die Startseite darunter einblendet (kein Warten mehr)
  //   hs.crt.weg()             alles zurücksetzen (die neue Seite ist da)
  //   hs.crt.an()              die Seite blendet aus dem Schwarz ein (Zurück auf eine Seite, die mit dem Fernseher verlassen wurde)
  // Der Lichtpunkt gehört dem Unterbau (data-hs-fest): Er bleibt stehen, während darunter die Seite getauscht wird.
  // ============================================================
  var CRT = { squashMs: 220, lineMs: 440, punktMs: 200 };   // Stellwerte: Zuklappen und Nadel in ms (seit 24.11.2026 unverändert); punktMs: so lange blendet der Lichtpunkt auf dem Weg zum Studio aus
  var reduziert = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  // TV-AUS, Fassung 2 (Hugo 2.12.2026: «überall, wo es eingesetzt wird, perfekt schliessen»).
  //
  // Hugo 2.12., 10:29: «Reicht nicht ein Layer-Mask, das beim Zugehen hinter sich alles schwarz lässt, sodass man nur den Content in der
  // Schliessung sieht, bis alles zusammengeklappt ist?» – Ja. Zwei schwarze Flächen fahren von oben und unten zur Bildmitte zusammen.
  // Die Seite darunter wird dabei nicht angefasst (offenes Menü, Unschärfe, lange Seite – alles bleibt stehen) und geht erst auf «aus»,
  // wenn sie ganz verdeckt ist. Auf jeder Seite gleich, startet sofort, und es bewegen sich nur die zwei Flächen und der Lichteffekt.
  //
  // Vorher wurde der ganze body gestaucht. Auf Seiten, die genau einen Bildschirm hoch sind (Startseite, kurze Alchemist-Seite), sah das
  // richtig aus. Auf langen Seiten (Alchemist ausführlich, Projektseiten) rutschte Inhalt von oben und unten ins Bild, das offene Menü und
  // die Unschärfe verschwanden auf einen Schlag (die weisse Seite blitzte auf), und das iPhone kam mit der grossen Fläche nicht nach
  // (Hugos Aufnahme 2.12., 10:07: Klappen in 3 statt 12 Bildern, danach 4 Bilder Stillstand).
  // Der Lichteffekt (Aufhellen, Blitz, Nadel, Punkt) und die Zeiten sind unverändert; die Farben von Nadel und Punkt sind festgelegt (Hugo 25.11.).
  //
  // Linie spitz zulaufend (links und rechts wie eine Nadel), schillernd, zieht schwungvoll zur Mitte bis zum Knall (Hugo 25.11.).
  // Gezeichnet in 1000 × 20 und auf die Bildschirmbreite gezogen (preserveAspectRatio none).
  var NEEDLE_D = 'M0 10 C 260 9.7, 400 8.6, 455 5.2 C 478 1.2, 522 1.2, 545 5.2 C 600 8.6, 740 9.7, 1000 10 C 740 10.3, 600 11.4, 545 14.8 C 522 18.8, 478 18.8, 455 14.8 C 400 11.4, 260 10.3, 0 10 Z';
  var CORE_D = 'M40 10 C 300 9.85, 420 9.2, 465 7.4 C 484 5.6, 516 5.6, 535 7.4 C 580 9.2, 700 9.85, 960 10 C 700 10.15, 580 10.8, 535 12.6 C 516 14.4, 484 14.4, 465 12.6 C 420 10.8, 300 10.15, 40 10 Z';
  var NEEDLE_SVG = '<svg viewBox="0 0 1000 20" preserveAspectRatio="none" aria-hidden="true"><defs><linearGradient id="hpCrtIri" x1="0" x2="1" y1="0" y2="0">'
    + '<stop offset="0" stop-color="#ff6ad5"/><stop offset=".12" stop-color="#c774e8"/><stop offset=".22" stop-color="#ad8cff"/><stop offset=".32" stop-color="#8795e8"/>'
    + '<stop offset=".42" stop-color="#94d0ff"/><stop offset=".5" stop-color="#ffffff"/><stop offset=".58" stop-color="#94d0ff"/><stop offset=".68" stop-color="#8ff7c8"/>'
    + '<stop offset=".78" stop-color="#fff38a"/><stop offset=".88" stop-color="#ffb86b"/><stop offset="1" stop-color="#ff6ad5"/></linearGradient></defs>'
    + '<path d="' + NEEDLE_D + '" fill="url(#hpCrtIri)"/><path d="' + CORE_D + '" fill="#fff"/></svg>';
  var crtCss = [
    '.hp-crt { position: fixed; inset: 0; z-index: 2147483000; pointer-events: none; }',
    '.hp-crt > i { position: absolute; display: block; opacity: 0; }',
    // Maske: obere und untere schwarze Fläche, je eine halbe Bildhöhe (1 px Überlappung, damit in der Mitte kein Spalt bleibt).
    // Sie wachsen von den Rändern zur Mitte (scaleY 0 → 1).
    '.hp-crt > .hp-crt-bar { left: 0; width: 100%; height: calc(50% + 1px); background: #000; opacity: 1; transform: scaleY(0); }',
    '.hp-crt-top { top: 0; transform-origin: 50% 0; }',
    '.hp-crt-bot { bottom: 0; transform-origin: 50% 100%; }',
    '.hp-crt-line { left: 0; top: 50%; width: 100%; height: 18px; margin-top: -9px; filter: drop-shadow(0 0 4px rgba(255,255,255,.9)) drop-shadow(0 0 16px rgba(190,170,255,.7)); }',
    '.hp-crt-line svg { position: absolute; left: 0; top: 0; width: 100%; height: 100%; overflow: visible; }',
    '.hp-crt-streak { left: -30vw; top: 50%; width: 160vw; height: 90px; margin-top: -45px; background: radial-gradient(ellipse at center, rgba(255,255,255,.9) 0, rgba(225,205,255,.5) 18%, rgba(140,200,255,.14) 45%, rgba(0,0,0,0) 70%); }',
    '.hp-crt-dot { left: 50%; top: 50%; width: 12px; height: 12px; margin: -6px 0 0 -6px; border-radius: 50%; background: #fff;',
    '  box-shadow: 0 0 6px 2px #fff, 0 0 16px 5px rgba(255,110,220,.55), 0 0 30px 10px rgba(120,210,255,.45), 0 0 56px 18px rgba(255,230,120,.22); }',
    '.hp-crt-dot.is-hold { opacity: 1; animation: hpCrtPulse 1.1s ease-in-out infinite, hpCrtHue 2.4s linear infinite; }',
    '@keyframes hpCrtPulse { 50% { transform: scale(.82); } }',
    '@keyframes hpCrtHue { to { filter: hue-rotate(360deg); } }',
    // Weisse Fläche, die das Bild im offenen Streifen aufhellt. Ohne Mischmodus: Weiss mit Deckkraft ergibt über jedem Grund dasselbe
    // wie «screen» (screen mit Weiss ist immer Weiss), kostet aber keine eigene Mischfläche.
    '.hp-crt-wash { left: 0; top: 0; width: 100%; height: 100%; background: #fff; }',
    // «aus» (erst wenn die Maske zu ist): Rand schwarz, alles ausser dem Lichteffekt unsichtbar. opacity statt visibility: Kinder mit
    // visibility: visible blieben sonst stehen (Hugo 25.11., 06:44).
    'html.hp-crt-on { background: #000 !important; }',
    'html.hp-crt-on > :not(head):not(.hp-crt) { opacity: 0 !important; transition: none !important; }',
    'html.hp-crt-back, html.hp-crt-back body { transition: none !important; }'
  ].join('\n');
  var crtFx = null;
  function crtReset() {
    var fx = crtFx; crtFx = null;
    document.documentElement.classList.remove('hp-crt-on');
    if (!fx) return;
    var d = fx.__sanft && !reduziert && fx.children[5];
    if (!d || !d.animate) { fx.remove(); return; }
    // WEG ZUM STUDIO (Hugo 5.12.2026, 20:53: «den Punkt die 200ms wegmachen und direkt den fade ansetzen damit es smooth alles ineinander
    // gleitet»): Die Maske ist sofort weg (die Startseite darunter beginnt im Schwarz), der Lichtpunkt blendet darüber aus, während die
    // Startseite schon einblendet. Er pulsiert dabei weiter; es ändert sich nur seine Deckkraft.
    for (var i = 0; i < 5; i++) fx.children[i].style.display = 'none';
    var weg = function () { fx.remove(); };
    d.animate([{ opacity: 1 }, { opacity: 0 }], { duration: CRT.punktMs, easing: 'ease-out', fill: 'forwards' }).onfinish = weg;
    setTimeout(weg, CRT.punktMs + 300);
  }
  // done: läuft, wenn der Lichtpunkt steht. pre (optional): läuft, sobald die Maske zu und die Seite «aus» ist (z. B. Menü schliessen).
  function crtOff(done, pre) {
    if (crtFx) return;
    if (!document.getElementById('hp-crt-css')) {
      var st = document.createElement('style'); st.id = 'hp-crt-css'; st.textContent = crtCss; document.head.appendChild(st);
    }
    var R = document.documentElement, A = CRT.squashMs, L = CRT.lineMs;
    var fx = crtFx = document.createElement('div'); fx.className = 'hp-crt'; fx.setAttribute('aria-hidden', 'true'); fx.setAttribute('data-hs-fest', '');   // gehört dem Unterbau: bleibt über den Seitenwechsel stehen
    fx.innerHTML = '<i class="hp-crt-wash"></i><i class="hp-crt-bar hp-crt-top"></i><i class="hp-crt-bar hp-crt-bot"></i><i class="hp-crt-streak"></i><i class="hp-crt-line">' + NEEDLE_SVG + '</i><i class="hp-crt-dot"></i>';
    R.appendChild(fx);
    var wash = fx.children[0], top = fx.children[1], bot = fx.children[2], streak = fx.children[3], line = fx.children[4], dotEl = fx.children[5];
    var IN = 'cubic-bezier(.55,0,.9,.4)', SNAP = 'cubic-bezier(.62,0,.98,.55)', OPT = { duration: A, easing: IN, fill: 'forwards' };
    // 1) Die Maske geht zu: Der offene Streifen ist zu jeder Zeit so hoch, wie vorher das gestauchte Bild war (bei 80 % der Zeit noch 2 %).
    var SHUT = [{ transform: 'scaleY(0)' }, { transform: 'scaleY(.98)', offset: .8 }, { transform: 'scaleY(1)' }];
    var sq = top.animate(SHUT, OPT); bot.animate(SHUT, OPT);
    // Aufhellen: die weisse Fläche ist genau so hoch wie der offene Streifen und blendet am Ende selbst aus
    wash.animate([{ transform: 'scaleY(1)', opacity: 0 }, { transform: 'scaleY(.02)', opacity: .9, offset: .8 }, { transform: 'scaleY(.004)', opacity: 0 }], OPT);
    streak.animate([{ opacity: 0 }, { opacity: 0, offset: .65 }, { opacity: 1 }], { duration: A, fill: 'forwards' });
    // 2) Blitz am Horizont: die Nadel leuchtet dick auf, holt kurz Schwung nach aussen und schlägt dann immer schneller
    //    zur Mitte zusammen. Die Farben drängen sich dabei zusammen (Schillern).
    line.animate([
      { opacity: 0, transform: 'scaleX(1) scaleY(2.6)', easing: 'ease-out' },
      { opacity: 1, transform: 'scaleX(1) scaleY(2.6)', offset: .02, easing: 'cubic-bezier(.2,.7,.3,1)' },
      { opacity: 1, transform: 'scaleX(1.06) scaleY(1)', offset: .2, easing: SNAP },
      { opacity: 1, transform: 'scaleX(.03) scaleY(.8)', offset: .94 },
      { opacity: 0, transform: 'scaleX(.002) scaleY(.6)' }   // verschwindet ganz im Punkt
    ], { duration: L, delay: A, fill: 'both' });
    streak.animate([
      { opacity: 1, transform: 'scaleX(1) scaleY(1.8)', easing: 'ease-out' },
      { opacity: .85, transform: 'scaleX(1.05) scaleY(1)', offset: .2, easing: SNAP },
      { opacity: .4, transform: 'scaleX(.04) scaleY(.8)', offset: .9 },
      { opacity: 0, transform: 'scaleX(.02) scaleY(.6)' }
    ], { duration: L, delay: A, fill: 'forwards' });
    // Der Kreis in der Mitte gehört zur Nadel (ihr Rücken läuft in ihn hinein). Er bleibt stehen, während die Nadel in ihn
    // hineinzieht, blitzt beim Ankommen kurz auf und bleibt als Lichtpunkt.
    dotEl.animate([{ opacity: 0, transform: 'scale(1.5)' }, { opacity: 1, transform: 'scale(1.5)', offset: .03 }, { opacity: 1, transform: 'scale(1)', offset: .3 }, { opacity: 1, transform: 'scale(1)', offset: .8 }, { opacity: 1, transform: 'scale(2.1)', offset: .9 }, { opacity: 1, transform: 'scale(1)' }], { duration: L + 120, delay: A, fill: 'both' });
    // Die Maske ist zu: Jetzt erst geht die Seite darunter auf «aus» (unsichtbar, Rand schwarz) – man sieht davon nichts.
    var dark = function () {
      if (crtFx !== fx || R.classList.contains('hp-crt-on')) return;
      R.classList.add('hp-crt-on'); wash.style.display = 'none';
      if (pre) { try { pre(); } catch (er) {} }
    };
    sq.onfinish = dark; setTimeout(dark, A + 80);
    setTimeout(function () {
      if (crtFx !== fx) return;
      dark();
      // 3) Lichtpunkt bleibt, pulsiert und schillert, bis die nächste Seite da ist
      line.style.display = streak.style.display = 'none';
      dotEl.getAnimations().forEach(function (an) { an.cancel(); });
      dotEl.classList.add('is-hold');
      done();
    }, A + L + 120);
  }

  hs.crt = {
    aus: crtOff, weg: crtReset,
    NADEL: NEEDLE_D, KERN: CORE_D,   // die Form der Nadel: Die Galerie zeichnet damit den Knall weiter
    da: function () { return !!crtFx || R.classList.contains('hp-crt-on'); },
    // Weg zum Studio. Bis 5.12.2026 blieb der Punkt hier 200 ms stehen und verschwand dann auf einen Schlag mit dem Seitenwechsel (seit der
    // Fassung 2 vom 2.12. griff der alte Code das falsche Element; das Ausblenden lief nie sichtbar). Jetzt ohne Warten: Der Wechsel beginnt
    // sofort, und der Punkt blendet aus, sobald die Startseite da ist (crtReset oben). Dauert das Laden, pulsiert er so lange weiter.
    punktAus: function (fertig) { if (crtFx) crtFx.__sanft = true; fertig(); },
    // Hugo 30.11.2026, 15:15: Die ganze Seite blendet gemeinsam aus dem Schwarz ein. Ein schwarzer Schleier über allem blendet aus.
    an: function () {
      crtReset();
      if (reduziert || !D.body.animate) return;
      R.classList.add('hp-crt-back');
      var v = D.createElement('div'); v.setAttribute('aria-hidden', 'true'); v.setAttribute('data-hs-fest', '');
      v.style.cssText = 'position:fixed;inset:0;background:#000;z-index:2147483647;pointer-events:none';
      R.appendChild(v);
      var an = v.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 900, easing: 'cubic-bezier(.37,0,.63,1)', fill: 'forwards' });
      an.onfinish = an.oncancel = function () { v.remove(); R.classList.remove('hp-crt-back'); };
    }
  };

  // ============================================================
  // 30 · SEITENWECHSEL
  // Reihenfolge jedes Wechsels (Lehre vom 5.12.2026: Bewegung gehört auf eine Seite, die gerade nichts zu tun hat):
  //   1. ABGANG auf der ruhenden alten Seite. Den spielt die Seite selbst (Fernseher aus, Bildflug, Auswahl klappt auf) und ruft danach
  //      S.geh(Adresse, { art }). Ein gewöhnlicher Link hat keinen Abgang.
  //   2. TAUSCH, sobald die neue Seite UND ihr Skript geladen sind: alte Seite stoppen (oder die Galerie in den Hintergrund legen),
  //      neues Element «Seite» einsetzen, Kopf der Seite nachziehen, Skript der neuen Seite starten. Alles in einem Zug, ohne Bild dazwischen.
  //   3. AUFTRITT der neuen Seite: ihr eigener, wie nach einem frischen Laden.
  // Die sichtbaren Übergänge sind die Regeln aus dem Website-Footer, Block «SEITENWECHSEL» (::view-transition-…): dieselben wie vor dem
  // Umbau, nur läuft der Seitenübergang des Browsers jetzt innerhalb eines Dokuments (document.startViewTransition). Arten:
  //   crt   unter dem Lichtpunkt des Fernsehers: harter Schnitt im Schwarz (zur Auswahl /alchemist: die Seite blendet darüber ein)
  //   bild  Galerie ↔ Projekt nach dem Bildflug: die neue Seite steht sofort, die alte blendet darüber aus
  //   fade  Menü-Links: die alte Seite blendet aus, dann steht die neue
  //   ohne Art: sofortiger Tausch. Ein Browser ohne die Funktion tauscht immer sofort (wie vor dem Umbau Firefox).
  // ============================================================
  var STELL = {
    zeitlimit: 10000,   // so lange darf eine Seite laden (ms); danach lädt der Browser sie ganz normal
    bildWarten: 700,    // Art «bild»: so lange wartet die alte Seite höchstens auf das Titelbild der neuen (ms)
    halten: 2           // so viele verlassene Seiten bleiben im Hintergrund erhalten (siehe «SEITEN IM HINTERGRUND»)
  };
  var LIVE = /^(www\.)?hugosophian\.studio$/;
  var jetzt = null;       // die Seite, die gerade zu sehen ist: { ns, S, modul, container, pfad, K, idx }
  // SEITEN IM HINTERGRUND. Vor dem Umbau legte der Browser jede verlassene Seite in seinen Speicher (bfcache) und holte sie bei Zurück und Vor
  // genau so wieder, wie sie verlassen wurde: offene Vorschau in der Galerie, aufgeklappter Abschnitt der Werkstatt, Stand der Slider, Rollposition.
  // Seit die Website in einem Dokument läuft, gibt es das nicht mehr von selbst. Darum hält der Unterbau die zuletzt verlassenen Seiten selbst
  // (STELL.halten Stück): angehalten und aus dem Dokument genommen. Zurück oder Vor auf ihren Eintrag im Verlauf setzt sie wieder ein.
  var halte = [];         // Seiten im Hintergrund, die älteste zuerst: { …wie jetzt, idx, roll }
  var wieder = null;      // die Seite, die bei diesem Wechsel aus dem Hintergrund zurückkommt
  var plan = null;        // was die alte Seite für den nächsten Wechsel angemeldet hat (S.geh)
  var roll = {}, verlassen = {}, idx = 0;   // je Eintrag im Verlauf: Rollposition und Art, mit der er verlassen wurde
  var ansage = null, erste = true;

  var letzter = null;   // Barbas Stand des aktuellen Eintrags im Verlauf
  function pfad(u) { try { return new URL(u, location.href).pathname.replace(/\/$/, '') || '/'; } catch (e) { return ''; } }
  function leise(f) { try { return f && f(); } catch (e) { if (window.console) console.error('[hs]', e); } }
  function melde(was, daten) { (hs.mess || []).forEach(function (f) { leise(function () { f(was, daten); }); }); }
  hs.pfad = pfad;

  // ---------- Die neue Seite lesen, ohne dass ihre Fotos losladen ----------
  // Barba liest die neue Seite mit innerHTML in ein Element des laufenden Dokuments. Jedes <img src> darin beginnt sofort zu laden,
  // auch die Fotos in voller Grösse, die die Foto-Logik (Website-Head) sonst anhält. Darum bekommen alle Bilder der neuen Seite ihre
  // Adresse erst zurück, wenn die Seite eingesetzt ist: zuerst die Foto-Logik (pgK.neu), dann der Rest (bilderFrei).
  function halt(html) {
    return html.replace(/<img\b[^>]*>/gi, function (t) { return t.replace(/\s(src|srcset)=/gi, ' data-hs-$1='); });
  }
  function bilderFrei(c) {
    [].forEach.call(c.querySelectorAll('img[data-hs-srcset],img[data-hs-src]'), function (i) {
      var s = i.getAttribute('data-hs-srcset'), u = i.getAttribute('data-hs-src');
      if (s !== null) { i.setAttribute('srcset', s); i.removeAttribute('data-hs-srcset'); }
      if (u !== null) { i.setAttribute('src', u); i.removeAttribute('data-hs-src'); }
    });
  }
  // Links aus dem CMS sind volle Adressen auf hugosophian.studio. Auf webflow.io und seit 10.12.2026 auf veloalchemist.ch (Hauptadresse)
  // blieben sie sonst nicht auf dieser Website.
  function links(c) {
    if (LIVE.test(location.hostname)) return;
    [].forEach.call(c.querySelectorAll('a[href^="https://hugosophian.studio"],a[href^="https://www.hugosophian.studio"]'), function (a) {
      try { var u = new URL(a.getAttribute('href')); a.setAttribute('href', u.pathname + u.search + u.hash); } catch (e) {}
    });
  }

  // ---------- Kopf der Seite nachziehen (Barba tauscht nur den Container) ----------
  var KOPF = 'meta[name="description"],meta[property^="og:"],meta[name^="twitter:"],meta[name="robots"],meta[name="theme-color"],link[rel="canonical"],script[type="application/ld+json"],meta[http-equiv="content-language"]';
  function kopf(doc) {
    var w = doc.documentElement.getAttribute('data-wf-page'); if (w) R.setAttribute('data-wf-page', w);
    D.body.className = doc.body.className;   // z. B. body-project-images: macht den Body der Projektseiten zu Flex
    [].forEach.call(D.head.querySelectorAll(KOPF), function (e) { e.remove(); });
    [].forEach.call(doc.head.querySelectorAll(KOPF), function (e) { D.head.appendChild(D.importNode(e, true)); });
    // Stile aus dem Seiten-Head (Webflow → Seite → Custom code): Sie sind auf ihre Seite begrenzt (html[data-hs="…"]) und bleiben darum stehen.
    var da = {};
    [].forEach.call(D.querySelectorAll('style'), function (s) { da[s.textContent] = 1; });
    [].forEach.call(doc.head.querySelectorAll('style'), function (s) {
      if (da[s.textContent]) return;
      var n = D.createElement('style'); n.textContent = s.textContent; n.setAttribute('data-hs-fest', ''); D.head.appendChild(n);
    });
  }

  // ---------- Eine Seite starten ----------
  function seiteStart(c, ns, K) {
    var S = Leben(ns, c);
    jetzt = { ns: ns, S: S, modul: null, container: c, pfad: pfad(location.href), K: K, idx: (history.state && history.state.index) || 0 };
    hs.S = S; hs.an = S.an;
    R.setAttribute('data-hs', ns);
    R.lang = c.getAttribute('lang') || hs.lang0;   // /mechanic trägt lang="de" am Element «Seite» (Designer)
    if (K.neu) {
      links(c);
      if (window.pgK && window.pgK.neu) leise(function () { window.pgK.neu(c); });
      bilderFrei(c);
    } else { links(c); S.uebernimm(hs.l); hs.l = []; }
    if (hs.dienstLief !== c && hs.dienste) leise(function () { hs.dienste(c); });   // Website-Footer: Menü bauen, Menü, Menü-Knopf
    leise(function () { rundum(c, S, K); });
    modulStart();
  }
  function modulStart() {
    var f = hs.m[jetzt.ns];
    if (!f || jetzt.modul) return;
    jetzt.modul = leise(function () { return f(jetzt.S, jetzt.container, jetzt.K); }) || {};
    melde('start', { ns: jetzt.ns });
  }
  hs.da = function (n) { if (jetzt && n === jetzt.ns) modulStart(); };   // das Skript der Seite kam erst nach dem Unterbau an
  function stoppen(x) {
    leise(x.modul && x.modul.stopp); x.S.stopp();
    if (x.container.parentNode) x.container.remove();
  }

  // ---------- Fokus und Ansage (WCAG 2.2: Wer nicht sieht, erfährt den Seitenwechsel) ----------
  function fokus() {
    if (!ansage) {
      ansage = D.createElement('div'); ansage.setAttribute('aria-live', 'polite'); ansage.setAttribute('data-hs-fest', '');
      ansage.style.cssText = 'position:absolute;width:1px;height:1px;margin:-1px;padding:0;overflow:hidden;clip:rect(0 0 0 0);clip-path:inset(50%);white-space:nowrap;border:0';
      D.body.appendChild(ansage);
    }
    ansage.textContent = D.title;
    var z = jetzt.container.querySelector('h1') || D.body;
    if (!z.hasAttribute('tabindex')) { z.setAttribute('tabindex', '-1'); z.style.outline = 'none'; }
    leise(function () { z.focus({ preventScroll: true }); });
  }

  // ---------- Wechsel anmelden ----------
  // plan: { art: 'crt' | 'bild' | 'fade' }. Ohne Unterbau-Fähigkeit (fremde Adresse, Barba läuft gerade) lädt der Browser normal.
  // DER EINTRAG IM VERLAUF ENTSTEHT IM TIPP (5.12.2026, Hugos Aufnahme 20:50, Chrome am iPhone: «Zurück» vom Projekt landete auf der Startseite
  // statt in der Galerie). WebKit (Safari und Chrome am iPhone) überspringt beim Zurück-Knopf und beim Zurück-Wischen Einträge, die eine Seite
  // ohne Tipp in den Verlauf schreibt (Schutz gegen gekaperte Zurück-Knöpfe; history.back() im Code ist davon nicht betroffen, darum sahen es
  // die Test-Browser nicht). Ein Wechsel mit Abgang (Fernseher, Bildflug, Weiche) schrieb seinen Eintrag erst nach dem Abgang, rund 1 s nach
  // dem Tipp, aus dem Ende einer Animation heraus: Für WebKit ist das «ohne Tipp».
  // Darum zwei Schritte: hs.tipp() gleich im Klick legt den Eintrag an (noch mit der alten Adresse, man sieht nichts davon). Der nächste
  // Wechsel (hs.geh nach dem Abgang oder ein gewöhnlicher Link) füllt ihn mit Adresse und Stand der neuen Seite, statt einen zweiten anzulegen
  // (barbaStart: history.add). Geht jemand während des Abgangs zurück, gilt der Wechsel als abgesagt: hs.geh lädt die Seite dann frisch.
  var vorgemerkt = null, eintragIm = null;   // eintragIm: kam der Eintrag des laufenden Wechsels im Tipp zustande? (für die Mess-Anzeige)
  function imTipp() { var e = window.event; return !!(e && e.isTrusted && /^(click|pointerup|touchend|mouseup|keydown)$/.test(e.type)); }
  hs.tipp = function () {
    var b = window.barba;
    if (vorgemerkt || !b || !jetzt || b.transitions.isRunning) return;
    leise(function () { b.history.add(location.href, 'barba'); vorgemerkt = { im: imTipp() }; });
  };
  hs.geh = function (href, p) {
    var u; try { u = new URL(href, location.href); } catch (e) { return; }
    var b = window.barba, v = vorgemerkt;
    if (v && v.weg) { vorgemerkt = null; location.reload(); return; }   // während des Abgangs ging jemand zurück: abgesagt, Seite frisch
    if (!b || !jetzt || u.origin !== location.origin || b.transitions.isRunning) {
      vorgemerkt = null;
      if (v) location.replace(u.href); else location.href = u.href;   // der Eintrag vom Tipp ist schon da: füllen statt einen zweiten anlegen
      return;
    }
    plan = p || {};
    b.go(u.href);
  };
  // Seite und Skript schon holen, bevor getippt wird (ersetzt die früheren Vorlader der einzelnen Seiten)
  hs.vorladen = function (href) {
    var u; try { u = new URL(href, location.href); } catch (e) { return Promise.resolve(); }
    if (!window.barba || u.origin !== location.origin || pfad(u.href) === pfad(location.href)) return Promise.resolve();
    leise(function () { window.barba.prefetch(u.href); });
    var e = window.barba.cache.get(u.href);
    return Promise.resolve(e && e.request).then(function (r) { var n = nsVon(r && r.html); if (n && hs.lade) hs.lade(n).catch(function () {}); return r; }, function () {});
  };
  function nsVon(html) { var m = /data-barba-namespace="([^"]*)"/.exec(html || ''); return m ? m[1] : ''; }

  // ---------- 1. und 2.: Abgang und Tausch ----------
  function abgang(d) {
    var p = d.__plan = plan || {}; plan = null;
    var ziel = pfad(d.next.url.href);
    d.__zurueck = /^(back|forward|popstate)$/.test(d.trigger);
    d.__t0 = performance.now();
    d.__tipp = d.__zurueck ? null : eintragIm; eintragIm = null;
    melde('abgang', { nach: ziel, art: p.art || '' });
    roll[idx] = window.pageYOffset; verlassen[idx] = p.art || '';
    // Zurück oder Vor auf einen Eintrag, dessen Seite im Hintergrund liegt: Sie kommt wieder, wie sie verlassen wurde.
    // Nach einem Bildflug als «bild» (das Bild fliegt in der Galerie heim, während das Projekt ausblendet).
    var zielIdx = (history.state && history.state.index) || 0;
    wieder = null;
    if (d.__zurueck) halte.forEach(function (h) { if (h.idx === zielIdx && h.pfad === ziel) wieder = h; });
    if (wieder && !p.art && wieder.ns === 'galerie' && jetzt.K && jetzt.K.flug) p.art = 'bild';
    var e = window.barba.cache.get(d.next.url.href);
    return Promise.resolve(e && e.request).then(function (r) {
      var nsNeu = nsVon(r && r.html);
      return Promise.resolve(hs.lade && hs.lade(nsNeu)).then(null, function () {}).then(function () {   // (hs.lade kommt aus dem Website-Head; ohne ihn, z. B. auf der Testseite, gibt es nichts zu laden)
        // VORAB: Braucht das Skript der Seite noch fremde Dateien (z. B. /mechanic: Swiper), meldet es sie unter hs.vorab an. Höchstens 4 s darauf warten.
        var v = hs.vorab && hs.vorab[nsNeu];
        return v ? Promise.race([v, new Promise(function (r) { setTimeout(r, 4000); })]).then(null, function () {}) : 0;
      }).then(function () { return nsNeu; });
    }).then(function (nsNeu) {
      d.__t1 = performance.now();
      return new Promise(function (ok) {
        d.__eintritt = new Promise(function (r) { d.__fertig = r; });
        function tausch() { alteWeg(d, nsNeu); ok(); return d.__eintritt; }
        // crt ist sonst ein harter Schnitt im Schwarz: Dafür braucht es kein Abbild der Seite (spart am iPhone Zeit). Nur die Auswahl /alchemist
        // blendet über dem Lichtpunkt ein.
        var zeigen = p.art === 'bild' || p.art === 'fade' || (p.art === 'crt' && nsNeu === 'alchemist');
        if (zeigen && D.startViewTransition && !reduziert) {
          var k = 'hs-vt-' + p.art; R.classList.add(k);
          d.__vt = D.startViewTransition(tausch);
          var ab = function () { R.classList.remove(k); };
          d.__vt.finished.then(ab, ab);
        } else tausch();
      });
    });
  }
  function alteWeg(d, nsNeu) {
    var a = jetzt;
    // Für den Augenblick des Tauschs laufen an <html> und <body> keine Übergänge: Sonst blendete z. B. der schwarze Grund einer Projektseite
    // (ps-dark, 1 s) sichtbar in die nächste Seite hinein. Nach einem frischen Laden gab es das nie.
    R.classList.add('hs-tausch'); requestAnimationFrame(function () { requestAnimationFrame(function () { R.classList.remove('hs-tausch'); }); });
    if (window.pgK && window.pgK.leer) window.pgK.leer();   // Foto-Warteschlange der alten Seite fällt weg
    if (wieder) halte.splice(halte.indexOf(wieder), 1);
    // Ein neuer Weg (Link, kein Zurück/Vor) schneidet den Verlauf nach der aktuellen Seite ab: Was dort im Hintergrund lag, ist nicht mehr erreichbar.
    if (!d.__zurueck) halte = halte.filter(function (h) { if (h.idx > a.idx) { stoppen(h); return false; } return true; });
    // Die Seite, die man verlässt, bleibt, wie sie ist, und wartet im Hintergrund (siehe oben «SEITEN IM HINTERGRUND»)
    leise(a.modul && a.modul.pause); a.roll = window.pageYOffset; a.S.ruh(); a.container.remove();
    halte.push(a);
    while (halte.length > STELL.halten) stoppen(halte.shift());
  }

  // ---------- 2. und 3.: neue Seite einsetzen und starten ----------
  function auftritt(d) {
    var p = d.__plan, doc = new DOMParser().parseFromString(d.next.html || '', 'text/html');
    idx = (history.state && history.state.index) || 0;
    letzter = history.state;   // Stand dieses Eintrags im Verlauf (für Sprünge zu Ankern, siehe barbaStart)
    var hinter = !!wieder;
    var K = { von: d.current.url.path || '', art: p.art || '', flug: !!p.flug, zurueck: d.__zurueck, neu: true, roll: d.__zurueck ? (roll[idx] || 0) : 0 ,
      uebergang: d.__vt ? d.__vt.finished.then(null, function () {}) : null };   // läuft ein Seitenübergang des Browsers, ist er hier zu Ende (z. B. /alchemist: Text erst danach)
    leise(function () { kopf(doc); });
    if (wieder) {
      jetzt = wieder; wieder = null; hs.S = jetzt.S; hs.an = jetzt.S.an;
      R.setAttribute('data-hs', jetzt.ns); R.lang = jetzt.container.getAttribute('lang') || hs.lang0;
      jetzt.S.weiter(function () { window.scrollTo(0, jetzt.roll || 0); });   // erst die Rollposition, dann erfährt es die Seite (pageshow)
      leise(rundumWeiter);
      leise(function () { if (jetzt.modul && jetzt.modul.weiter) jetzt.modul.weiter(K); });
    } else {
      window.scrollTo(0, K.roll);
      seiteStart(d.next.container, d.next.namespace, K);
      if (!jetzt.modul && hs.fehl) hs.fehl(jetzt.ns);   // Skript der Seite kam nicht: Notanzeige der Seite
    }
    // Fernseher: Der Lichtpunkt stand über dem Tausch. Zurück auf eine Seite, die mit dem Fernseher verlassen wurde: Sie blendet aus dem Schwarz ein
    // (Hugo 30.11.2026, 15:15). Ausnahme wie vor dem Umbau: Startseite und Galerie aus dem Hintergrund stehen sofort da (gemessen am alten Stand,
    // 5.12.2026: Beide stellten den Fernseher selbst zurück, bevor das gemeinsame Einblenden ihn sah). Starten sie neu, blenden auch sie ein.
    var sofort = hinter && (jetzt.ns === 'start' || jetzt.ns === 'galerie');
    if (d.__zurueck && verlassen[idx] === 'crt' && hs.crt && !hs.crt.da() && !sofort) hs.crt.an(); else if (hs.crt) hs.crt.weg();
    leise(function () { if (window.Webflow) { window.Webflow.destroy(); window.Webflow.ready(); } });   // Webflows eigene Teile (aktueller Link, Anker)
    leise(fokus);
    // (Kein Warten auf ein Bild des Browsers an dieser Stelle: Solange der Seitenübergang auf den Tausch wartet, malt der Browser nicht,
    // requestAnimationFrame käme nie und der Übergang bräche nach 4 s ab. Gemessen im Test-Chrome, 5.12.2026.)
    var los = function () { d.__fertig(); };
    if (p.art === 'bild' && jetzt.modul && jetzt.modul.bereit) {   // «nie leer ankommen»: Die alte Seite bleibt stehen, bis das Titelbild hier gemalt ist
      Promise.race([jetzt.modul.bereit, new Promise(function (r) { setTimeout(r, STELL.bildWarten); })]).then(los, los);
    } else d.__fertig();
    d.__t2 = performance.now();
    melde('wechsel', { von: K.von, nach: jetzt.pfad, art: p.art || '', vt: !!d.__vt, laden: Math.round(d.__t1 - d.__t0), tausch: Math.round(d.__t2 - d.__t1), hintergrund: hinter, zurueck: d.__zurueck, tipp: d.__tipp });
    return d.__vt ? d.__vt.finished.then(null, function () {}) : undefined;
  }

  function barbaStart() {
    var b = window.barba;
    D.body.setAttribute('data-barba', 'wrapper');   // Barba sucht den Rahmen nur im laufenden Dokument: darum hier und nicht 29-mal im Designer
    if ('scrollRestoration' in history) history.scrollRestoration = 'manual';
    var roh = b.request.bind(b);
    b.request = function () { return roh.apply(null, arguments).then(function (r) { if (r && r.html) r.html = halt(r.html); return r; }); };
    b.hooks.nextAdded(function (d) {   // gleich nach dem Einsetzen, noch vor dem ersten Bild: die Seite aus dem Hintergrund statt der frisch gelesenen
      if (wieder) { d.next.container.replaceWith(wieder.container); d.next.container = wieder.container; }
    });
    // VERLAUF ABSICHERN. Barba liest bei Zurück und Vor aus jedem Eintrag des Verlaufs seinen Stand (index, states). Einträge ohne diesen Stand
    // entstehen, wenn der Browser selbst zu einem Anker springt (#abschnitt). Träfe Barba von einer anderen Seite aus auf so einen Eintrag,
    // schriebe es mitten im Zurück einen neuen Eintrag (Barba 2.10.3: history.change → add → pushState) und «Vor» ginge verloren. Darum:
    // 1. Nach einem Sprung zum Anker bekommt der neue Eintrag den Stand der Seite. 2. Kommt doch ein Eintrag ohne Stand, sieht Barba ihn nicht:
    //    Ist es dieselbe Seite, passiert nichts; ist es eine andere, lädt der Browser sie ganz (Notausgang).
    // Eigene Einträge einer Seite (z. B. /alchemist-kurz: Sperre gegen das Zurück-Wischen) tragen den Stand selbst weiter.
    window.addEventListener('hashchange', function () {
      if (!(history.state && history.state.index != null) && letzter) leise(function () { history.replaceState(letzter, ''); });
    });
    // Der Eintrag vom Tipp (hs.tipp) wird gefüllt statt verdoppelt: Der nächste Eintrag, den Barba anlegen will, ersetzt ihn.
    var addAlt = b.history.add;
    b.history.add = function (url, trigger, action, data) {
      var v = vorgemerkt;
      if (v && !action) { vorgemerkt = null; if (!v.weg) action = 'replace'; }
      if (action !== 'replace' || (v && !v.weg)) eintragIm = v && !v.weg ? v.im : imTipp();
      return addAlt.call(this, url, trigger, action, data);
    };
    window.addEventListener('popstate', function (e) {   // vor b.init angehängt: läuft vor Barbas eigenem Zuhörer
      if (vorgemerkt) vorgemerkt.weg = true;   // Zurück oder Vor, während ein Eintrag vom Tipp noch offen war: Der Wechsel ist abgesagt
      if (e.state && e.state.index != null) return;
      e.stopImmediatePropagation();
      if (jetzt && pfad(location.href) !== jetzt.pfad) location.reload();
    });
    b.init({
      timeout: STELL.zeitlimit, preventRunning: true,
      // Ein Klick, den eine Seite schon selbst behandelt hat (eigener Abgang), gehört nicht Barba. data-hs-voll am Link: immer ganz laden.
      prevent: function (o) { return !!(o.event && o.event.defaultPrevented) || !!(o.el && o.el.closest && o.el.closest('[data-hs-voll]')); },
      transitions: [{ name: 'hs', leave: abgang, enter: auftritt }]
    });
    idx = (history.state && history.state.index) || 0;
    letzter = history.state;
  }

  // ============================================================
  // 40 · RUNDUM – was bis 5.12.2026 einzelne Website-Skripte in Webflow waren (je eines pro Seite geladen, 14 Stück), jetzt hier:
  //   MenueWeich 1.16.0 (Schleier, Menü-Links) · GalerieMenue 1.7.0 («zur galerie», «studio») · MenueTipp 1.1.0 · MagnetKnopf 1.3.0 ·
  //   WerkstattMenue 1.0.0 · LeuchtRing 1.1.0 · AuditFixes 1.4.0 · Hochformat 1.0.0 (+ Stil) · ZurueckPosition 1.0.0 · StartseiteVorladen 1.0.0.
  // Verhalten und Werte sind unverändert übernommen; die Erklärungen und Verläufe der einzelnen Teile stehen im Repo unter
  // archiv/umbau-2026-12-05/repo-vorher/ und archiv/webflow-skripte/. Die Stellwerte des Menüs stehen weiter im Website-Footer, Block «MENÜ» (--menu-…).
  // einmal(): läuft ein einziges Mal je Dokument.   rundum(c, S, K): läuft für jede Seite.
  // ============================================================
  // Seit 10.12.2026 (Hugo): Die Auswahl der Werkstatt ist die Startseite «/», das Studio liegt unter /studio.
  var STUDIO = '/studio', WEICHE = '/';
  var GALERIEN = [['/creator-projects/', '/creator'], ['/singer-projects/', '/singer'], ['/model/', '/model-2027']];
  var unterwegs = false, ort = {};

  function menueDauer() { var v = getComputedStyle(R).getPropertyValue('--menu-bg-dur'); return reduziert ? 0 : parseFloat(v) * (v.indexOf('ms') > -1 ? 1 : 1000) || 650; }
  function istStart(u) { return u.origin === location.origin && pfad(u.href) === STUDIO; }

  function einmal() {
    // ----- Schleier hinter dem Menü (MenueWeich): liegt direkt an <html>, nach <body>, unter Menü und Knopf. Nur Lage und Höhe kommen von hier,
    //       das Aussehen steht im Website-Footer (.mw-veil). Er steht nicht fest am Bildschirm (Safari 26 lässt feste Ebenen nicht unter seine Leisten).
    var V = D.createElement('div'), VS = V.style, offen = false, vT = 0;
    V.className = 'mw-veil'; V.setAttribute('data-hs-fest', ''); R.insertBefore(V, D.body.nextSibling);
    function lege() {
      var k = D.querySelector('.menu-toggle-wrap'), t; VS.height = 0;   // erst 0: der Schleier selbst darf die Seite nicht länger machen
      t = Math.max(0, window.scrollY - 120); VS.top = t + 'px';
      VS.height = Math.min(R.scrollHeight, window.scrollY + window.innerHeight + 120) - t + 'px'; VS.zIndex = k ? getComputedStyle(k).zIndex : 9;
    }
    new MutationObserver(function () {
      var o = R.classList.contains('menu-open'); if (o === offen) return; offen = o; clearTimeout(vT);
      if (o) { lege(); if (pfad(location.href) !== STUDIO) startVorladen(); } else vT = setTimeout(function () { VS.height = 0; }, menueDauer() + 150);
    }).observe(R, { attributes: true, attributeFilter: ['class'] });
    window.addEventListener('resize', function () { if (offen) lege(); });

    // ----- Links im Menü. Ganz vorne abgefangen (Fenster, Capture), damit das Menü stehen bleibt, bis der Abgang es mitnimmt.
    window.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('.menu-panel a[href], [data-menu-panel] a[href]');
      if (!a || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || e.button > 0) return;
      var u; try { u = new URL(a.href, location.href); } catch (x) { return; }
      if (u.origin !== location.origin) return;   // WhatsApp, E-Mail: Sache des Browsers
      e.preventDefault(); e.stopImmediatePropagation();
      var p = pfad(u.href), zu = D.querySelector('[data-menu-close]');
      var klasseWeg = function () { R.classList.remove('menu-open'); };
      // gleiche Seite: Menü schliessen; zeigt der Link auf einen Abschnitt (#About …), dorthin gleiten (Hugo 4.12.2026, 09:21)
      if (p === pfad(location.href)) {
        if (zu) zu.click();
        var h = u.hash && D.getElementById(decodeURIComponent(u.hash.slice(1)));
        if (h) h.scrollIntoView({ behavior: reduziert ? 'auto' : 'smooth' });
        return;
      }
      if (unterwegs) return;
      // «studio» (Hugo 25.11.2026, 09:34): Die Seite schaltet ab wie ein Röhren-TV, dann die Startseite mit ihrer Ladeanimation.
      // Das Menü bleibt offen stehen, bis die Maske zu ist (2.12.2026).
      if (p === STUDIO) {
        unterwegs = true;
        hs.merker.removeItem('hp-return'); hs.merker.removeItem('hp-backin');   // Hugo 09:47: studio = normaler Aufbau, Alchemist zuerst
        var heim = function () { hs.geh(u.href, { art: 'crt' }); };
        if (reduziert) { klasseWeg(); heim(); return; }
        hs.tipp();   // Eintrag im Verlauf jetzt, im Tipp (siehe 30-wechsel.js)
        hs.crt.aus(function () { hs.crt.punktAus(heim); }, klasseWeg);
        return;
      }
      // «zur galerie» auf einer Projektseite (Hugo 25.11.2026, 08:55): Fernseher aus, die Galerie öffnet mit Lichtpunkt und Knall
      if (a.__hsGalerie) {
        unterwegs = true;
        var zurGalerie = function () { hs.geh(u.href, { art: 'crt' }); };
        if (reduziert) { klasseWeg(); zurGalerie(); return; }
        hs.tipp();
        hs.crt.aus(zurGalerie, klasseWeg);
        return;
      }
      // «zurück» (ZurueckPosition): Liegt das Ziel im Verlauf direkt davor, geht es wirklich zurück (Ort und Slide stimmen dann wieder)
      if (/^\s*zur(ü|ue)ck\s*$/i.test(a.textContent)) {
        var vor = window.barba && window.barba.history.previous, davor = vor ? pfad(vor.url) : '';
        if (!davor) { try { davor = pfad(new URL(D.referrer).href); } catch (x) {} }
        if (davor === p && history.length > 1) { if (zu) zu.click(); history.back(); return; }
      }
      // jede andere Seite: Menü schliessen, warten, bis die Unschärfe weg ist, dann wechseln (die alte Seite blendet aus)
      unterwegs = true;
      if (zu) zu.click();
      hs.tipp();
      setTimeout(function () { hs.geh(u.href, { art: 'fade' }); }, menueDauer());
    }, true);

    // ----- Startseite vorladen, sobald das Menü aufgeht oder ein Link zur Startseite berührt wird (StartseiteVorladen)
    var warm = 0;
    function startVorladen() {
      if (warm) return; warm = 1;
      hs.vorladen(STUDIO).then(function (r) {
        if (!r || !r.html) return;
        var x = new DOMParser().parseFromString(r.html, 'text/html');
        [].slice.call(x.querySelectorAll('[data-hp] img'), 0, 10).forEach(function (i) {
          var p = new Image(), s = i.getAttribute('data-hs-srcset') || i.getAttribute('srcset'); p.sizes = '100vw'; if (s) p.srcset = s;
          p.src = i.getAttribute('data-hs-src') || i.getAttribute('src');
        });
      });
    }
    window.addEventListener('pointerdown', function (e) {
      var a = e.target.closest && e.target.closest('a[href]');
      if (a && pfad(location.href) !== STUDIO) { try { if (istStart(new URL(a.href, location.href))) startVorladen(); } catch (x) {} }
    }, true);

    // ----- Menu / Close reagieren auch, wenn die Seite noch nachrollt (MenueTipp, Hugo 29.11.2026: das iPhone schluckt dann den Klick)
    var tipp = null;
    function knopf(e) { return e.target && e.target.closest ? e.target.closest('[data-menu-open],[data-menu-close]') : null; }
    window.addEventListener('touchstart', function (e) { var b = knopf(e); tipp = b && e.touches.length === 1 ? { b: b, x: e.touches[0].clientX, y: e.touches[0].clientY, t: Date.now() } : null; }, { passive: true, capture: true });
    window.addEventListener('touchend', function (e) {
      if (!tipp) return;
      var b = tipp.b, t = e.changedTouches[0], ok = Math.abs(t.clientX - tipp.x) < 12 && Math.abs(t.clientY - tipp.y) < 12 && Date.now() - tipp.t < 700; tipp = null;
      if (!ok || e.cancelable === false) return;
      e.preventDefault(); b.click();
    }, { passive: false, capture: true });
    window.addEventListener('touchcancel', function () { tipp = null; }, { passive: true, capture: true });

    // ----- Ort merken, an dem ein Link angetippt wurde (ZurueckPosition): Zurück landet an derselben Stelle und auf demselben Slide
    D.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('a[href]');
      if (!a || a.closest('[data-menu-panel]')) return;
      var u; try { u = new URL(a.href, location.href); } catch (x) { return; }
      if (u.origin !== location.origin || u.pathname === location.pathname) return;
      var s = a.closest('.swiper-slide');
      ort[idx] = { h: a.href, i: gleiche(a.href).indexOf(a), t: a.getBoundingClientRect().top, y: window.scrollY,
        s: s ? (s.getAttribute('data-swiper-slide-index') || [].indexOf.call(s.parentElement.children, s)) : null };
    }, true);

    // ----- Leuchtring um «Kurze / Ausführliche Website» im Menü (LeuchtRing, Hugo 29.11.2026)
    stil('@property --hs-a{syntax:"<angle>";inherits:false;initial-value:0deg}' +
      '.menu-top>a{position:relative;overflow:visible!important;isolation:isolate}' +
      '.menu-top>a::before,.menu-top>a::after{content:"";position:absolute;border-radius:inherit;pointer-events:none;opacity:0;' +
      'background:conic-gradient(from var(--hs-a),rgba(25,211,218,0) 0 38%,rgba(25,211,218,.12) 58%,rgba(25,211,218,.45) 76%,#6ff3f6 86%,rgba(235,255,255,.95) 89%,rgba(95,243,245,.45) 93%,rgba(25,211,218,0) 99%);' +
      '-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask:linear-gradient(#000 0 0) content-box exclude,linear-gradient(#000 0 0);' +
      'animation:hsTurn 9s cubic-bezier(.65,0,.35,1) 1s infinite,hsFade 9s cubic-bezier(.37,0,.63,1) 1s infinite}' +
      '.menu-top>a::before{inset:-3px;padding:3px;z-index:1}' +
      '.menu-top>a::after{inset:-10px;padding:10px;filter:blur(8px);z-index:-1}' +
      '@keyframes hsTurn{0%{--hs-a:0deg}45%,100%{--hs-a:360deg}}' +
      '@keyframes hsFade{0%{opacity:0}12%{opacity:1}30%{opacity:1}50%,100%{opacity:0}}' +
      '.menu-top>a::after{animation-name:hsTurn,hsFadeG}@keyframes hsFadeG{0%{opacity:0}12%{opacity:.7}30%{opacity:.7}50%,100%{opacity:0}}' +
      '@media (prefers-reduced-motion:reduce){.menu-top>a::before,.menu-top>a::after{animation:none;opacity:.6;--hs-a:200deg}}' +
      'html.hp-crt-on{transition:none!important}' +   // Fernseher-Aus ohne grauen Grund (MenueTipp)
      'html.hs-tausch,html.hs-tausch body{transition:none!important}');   // Seitenwechsel: siehe alteWeg

    magnet(); hochformat();
  }
  function stil(css) { var s = D.createElement('style'); s.setAttribute('data-hs-fest', ''); s.textContent = css; D.head.appendChild(s); return s; }
  function gleiche(h) { return [].slice.call(D.querySelectorAll('a[href]')).filter(function (l) { return l.href === h; }); }

  // ---------- Seite kommt aus dem Hintergrund wieder (früher: pageshow nach Zurück) ----------
  function rundumWeiter() {
    unterwegs = false;
    // MenueTipp (Hugo 29.11.2026, 01:25): Nach «studio» und Zurück blieb das unsichtbare Menü liegen (Klasse menu-open entfernt, Panel noch
    // display: flex); sein Close lag über dem Menu-Knopf. Beim Zeigen der Seite räumen.
    var auf = function () {
      if (R.classList.contains('menu-open')) return;
      var p = D.querySelector('[data-menu-panel]');
      if (p && p.style.display) { p.style.display = ''; p.setAttribute('aria-hidden', 'true'); if ('inert' in p) p.inert = true; }
    };
    auf(); setTimeout(auf, 60);
  }

  // ---------- je Seite ----------
  function rundum(c, S, K) {
    unterwegs = false;
    var hier = pfad(location.href), panel = D.querySelector('[data-menu-panel]');
    // «Werkstatt» im Menü über «studio» (WerkstattMenue, Hugo 28.11.2026). Nicht auf Startseite, /mechanic und den Alchemist-Seiten.
    if (panel && !(hier === STUDIO || hier === WEICHE || hier === '/mechanic' || /^\/alchemist(-kurz)?$|^\/alchemist-projects\//.test(hier))) {
      var l = panel.querySelector('.menu-list:not(.is-contact)');
      if (l && !l.querySelector('a[href="' + WEICHE + '"]')) { var w = D.createElement('a'); w.className = 'grey is-menu'; w.href = WEICHE; w.textContent = 'Werkstatt'; l.appendChild(w); }
    }
    // AuditFixes 1.4.0 (Audit 25.11.2026): Bildansicht als Fenster gekennzeichnet, unsichtbare H1 auf den Galerien, «zum studio» heisst «studio»,
    // «More Projects» ohne die Karte der eigenen Seite (leere und #-Links zählen nicht, 1.12.2026)
    [].forEach.call(D.querySelectorAll('[data-pg-lb]'), function (x) { x.setAttribute('role', 'dialog'); x.setAttribute('aria-modal', 'true'); x.setAttribute('aria-label', 'Image viewer'); });
    var lib = c.querySelector('[data-lib]');
    if (lib && !c.querySelector('h1')) {
      var h = D.createElement('h1'); h.textContent = (D.title || '').replace(/\s+/g, ' ').trim();
      h.style.cssText = 'position:absolute;width:1px;height:1px;margin:-1px;padding:0;overflow:hidden;clip:rect(0 0 0 0);clip-path:inset(50%);white-space:nowrap;border:0';
      lib.insertBefore(h, lib.firstChild);
    }
    [].forEach.call(D.querySelectorAll('[data-menu-panel] a, .menu-panel a'), function (a) { if (a.children.length === 0 && a.textContent.trim().toLowerCase() === 'zum studio') a.textContent = 'studio'; });
    if (!lib) [].forEach.call(c.querySelectorAll('.w-dyn-item a[href]'), function (a) {
      var hr = (a.getAttribute('href') || '').trim(), p = '';
      if (!hr || hr.charAt(0) === '#') return;
      try { p = pfad(new URL(hr, location.href).href); } catch (e) { return; }
      if (p === hier && a.querySelector('img')) (a.closest('.w-dyn-item') || a).style.display = 'none';
    });
    // «zur galerie» statt «zurück» im Menü der Projektseiten von Creator, Singer und Model (GalerieMenue). Alchemist-Projekte bleiben, wie sie sind.
    var treffer = GALERIEN.filter(function (r) { return location.pathname.indexOf(r[0]) === 0; })[0];
    if (panel && treffer) {
      var g = [].filter.call(panel.querySelectorAll('a[href]'), function (x) { try { return pfad(new URL(x.getAttribute('href'), location.href).href) === treffer[1]; } catch (e) { return false; } })[0];
      if (g) {
        g.textContent = 'zur galerie'; g.setAttribute('aria-label', 'Zurück zur Galerie'); g.__hsGalerie = true;
        var auf = D.querySelector('[data-menu-open]'); if (auf) auf.addEventListener('click', function () { hs.vorladen(treffer[1]); });
      }
    }
    // Zurück: an die Stelle, wo der Link angetippt wurde (ZurueckPosition). Die Rollposition hat der Wechsel schon gesetzt; das hier gleicht nach,
    // wenn die Seite fertig aufgebaut ist, und stellt den Slide wieder ein.
    var d = K.zurueck && ort[idx];
    if (d) S.zeit(function () {
      var gl = gleiche(d.h), a = gl[d.i] || gl[0];
      if (!a) { window.scrollTo(0, d.y); return; }
      var s = a.closest('.swiper-slide'), b = s && s.parentElement && s.parentElement.parentElement;
      if (b && b.swiper && d.s !== null) { var n = parseInt(d.s, 10); if (b.swiper.params.loop) b.swiper.slideToLoop(n, 0); else b.swiper.slideTo(n, 0); }
      window.scrollTo(0, window.scrollY + a.getBoundingClientRect().top - d.t);
    }, 380);
  }

  // ---------- Magnet-Knopf (MagnetKnopf 1.3.0, Hugo 25.11.2026): Nur mit Maus. Menü- und Close-Knopf werden weich zur Maus gezogen. ----------
  function magnet() {
    if (!window.matchMedia('(hover: hover) and (pointer: fine)').matches || reduziert) return;
    var SEL = '[data-menu-open],[data-menu-close]';
    var PULL = 0.95,    // Anteil des Mauswegs, den der Knopf mitgeht (Hugo 25.11., 08:12)
        RANGE = 170,    // Anziehung beginnt so weit ausserhalb des Knopfs (px)
        EASE = 0.075;   // Weichheit (Anteil pro Bild bei 60 fps; kleiner = weicher)
    var mx = -1e5, my = -1e5, raf = 0, last = 0, list = [], mT = 0;
    function collect() {
      list = list.filter(function (o) { return o.el.isConnected; });
      [].forEach.call(D.querySelectorAll(SEL), function (el) {
        for (var i = 0; i < list.length; i++) if (list[i].el === el) return;
        var cs = getComputedStyle(el);   // Übergang auf «all» im Designer: translate davon ausnehmen, sonst läuft der Knopf dem Magnet hinterher
        if (/all|translate/.test(cs.transitionProperty)) {
          el.style.transitionProperty = cs.transitionProperty + ',translate'; el.style.transitionDuration = cs.transitionDuration + ',0s';
          el.style.transitionTimingFunction = cs.transitionTimingFunction + ',linear'; el.style.transitionDelay = cs.transitionDelay + ',0s';
        }
        list.push({ el: el, x: 0, y: 0 });
      });
    }
    function tick(t) {
      raf = 0;
      var dt = last ? Math.min(3, (t - last) / 16.67) : 1; last = t;
      var k = 1 - Math.pow(1 - EASE, dt), more = false;
      list.forEach(function (o) {
        var r = o.r, tx = 0, ty = 0;
        if (r && r.w) {
          var dx = mx - r.x, dy = my - r.y;
          var ex = Math.max(0, Math.abs(dx) - r.w / 2) / RANGE, ey = Math.max(0, Math.abs(dy) - r.h / 2) / RANGE;
          var e = Math.min(1, Math.sqrt(ex * ex + ey * ey)), f = 1 - e * e * (3 - 2 * e);
          tx = dx * PULL * f; ty = dy * PULL * f;
        }
        o.x += (tx - o.x) * k; o.y += (ty - o.y) * k;
        if (Math.abs(tx - o.x) < .05 && Math.abs(ty - o.y) < .05) { o.x = tx; o.y = ty; } else more = true;
        o.el.style.translate = (o.x || o.y) ? o.x.toFixed(2) + 'px ' + o.y.toFixed(2) + 'px' : '';
      });
      if (more) raf = requestAnimationFrame(tick); else last = 0;
    }
    function kick() { if (!raf) raf = requestAnimationFrame(tick); }
    // Hugo 30.11.2026 (gemessen am MacBook): Lage der Knöpfe höchstens alle 0.25 s messen, und zwar bei der Mausbewegung, nicht im Takt.
    function measure(force) {
      var now = performance.now(); if (!force && now - mT < 250) return; mT = now;
      collect();
      list.forEach(function (o) { var r = o.el.getBoundingClientRect(); o.r = { x: r.left + r.width / 2 - o.x, y: r.top + r.height / 2 - o.y, w: r.width, h: r.height }; });
    }
    window.addEventListener('mousemove', function (e) { mx = e.clientX; my = e.clientY; measure(); kick(); }, { passive: true });
    window.addEventListener('resize', function () { mT = 0; }, { passive: true });
    D.addEventListener('mouseout', function (e) { if (!e.relatedTarget) { mx = my = -1e5; kick(); } });
    window.addEventListener('blur', function () { mx = my = -1e5; kick(); });
    window.addEventListener('scroll', function () { measure(true); kick(); }, { passive: true });
  }

  // ---------- Hochformat-Hinweis (Hugo 26.11.2026): Handy quer → «Handy bitte senkrecht halten». Das Element gibt es nur im Querformat
  //            (Safari 26 färbt sonst die Leiste unten, siehe Stilanleitung). ----------
  function hochformat() {
    stil('.hs-rot{position:fixed;inset:0;z-index:2147483647;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6vh;' +
      'background:radial-gradient(90% 120% at 50% 42%,#fff 0%,#eceff7 100%);opacity:0;transition:opacity .6s cubic-bezier(.22,1,.36,1);touch-action:none;-webkit-user-select:none;user-select:none}' +
      '.hs-rot.on{opacity:1}' +
      '.hs-rot b{position:relative;width:20vh;height:38vh;border:1.5px solid rgba(110,100,165,.55);border-radius:3.6vh;perspective:50vh;animation:hsP 3.8s cubic-bezier(.6,0,.1,1) infinite}' +
      '.hs-rot i{position:absolute;left:50%;top:50%;width:2px;height:27vh;margin:-13.5vh 0 0 -1px;border-radius:2px;background:currentColor;box-shadow:0 0 1vh currentColor;' +
      'transform:translateX(calc(var(--k)*1.9vh));animation:hsL 3.8s cubic-bezier(.6,0,.1,1) infinite;animation-delay:calc(var(--k)*45ms - 160ms)}' +
      '.hs-rot p{margin:0;font-weight:400;font-size:max(15px,4.6vh);line-height:1.2;letter-spacing:.02em;color:#000;transform:translateY(2.5vh);transition:transform .9s cubic-bezier(.22,1,.36,1)}' +
      '.hs-rot.on p{transform:none}' +
      '@keyframes hsP{0%{transform:rotate(-90deg);opacity:0}8%{opacity:1}12%{transform:rotate(-90deg)}48%{transform:rotate(0)}86%{opacity:1}100%{transform:rotate(0);opacity:0}}' +
      '@keyframes hsL{0%,12%{transform:translateX(calc(var(--k)*1.9vh))}' +
      '30%{transform:translateX(calc(var(--k)*.5vh)) rotate(calc(var(--k)*13deg)) rotateX(calc(var(--k)*22deg))}' +
      '52%,100%{transform:translateX(calc(var(--k)*1.9vh))}}' +
      '@media (prefers-reduced-motion:reduce){.hs-rot b,.hs-rot i{animation:none}}');
    var C = ['#96dcf5', '#c3b2fa', '#f8bed7', '#fae4b4'], mq = window.matchMedia('(orientation:landscape) and (pointer:coarse) and (max-height:540px)'), el, t;
    function show() {
      clearTimeout(t);
      if (!el) {
        el = D.createElement('div'); el.className = 'hs-rot'; el.setAttribute('role', 'alert'); el.setAttribute('data-hs-fest', '');
        var h = '<b aria-hidden="true">';
        for (var k = -3; k < 4; k++) h += '<i style="--k:' + k + ';color:' + C[(k + 3) % 4] + '"></i>';
        el.innerHTML = h + '</b><p>Handy bitte senkrecht halten</p>';
        el.style.fontFamily = getComputedStyle(D.body).fontFamily;
        el.addEventListener('touchmove', function (e) { e.preventDefault(); }, { passive: false });
        R.appendChild(el); void el.offsetWidth;
      }
      el.classList.add('on');
    }
    function hide() { if (!el) return; el.classList.remove('on'); t = setTimeout(function () { el.remove(); el = null; }, 650); }
    function f() { if (mq.matches) show(); else hide(); }
    if (mq.addEventListener) mq.addEventListener('change', f); else mq.addListener(f);
    f();
  }

  // ============================================================
  // 90 · START beim ersten Laden
  // Jede Adresse lässt sich direkt aufrufen wie vor dem Umbau: Der Browser lädt die Seite ganz, der Website-Head lädt diesen Unterbau und
  // das Skript der Seite. Ab dann übernimmt Barba die Links. Fehlt das Element «Seite» oder Barba, bleibt die Seite eine gewöhnliche Seite.
  // ============================================================
  hs.zahl = function () {   // Zähler für Mess-Anzeige und Dauerlauf: was gerade lebt
    var z = jetzt ? jetzt.S.zahl() : { e: 0, z: 0, b: 0, o: 0, f: 0 };
    z.ns = jetzt ? jetzt.ns : ''; z.hintergrund = halte.map(function (h) { return h.pfad; }).join(' ');
    z.knoten = D.getElementsByTagName('*').length - D.head.getElementsByTagName('*').length;   // ohne den Kopf: dort kommen je Seite einmal ihre Stile und ihr Skript dazu und bleiben
    z.flaechen = D.getElementsByTagName('canvas').length;
    z.html = fremde(R).length; z.body = fremde(D.body).length; z.stile = D.head.getElementsByTagName('style').length;
    return z;
  };
  function start() {
    var c = D.querySelector('[data-barba="container"]');
    hs.lang0 = R.getAttribute('lang') || 'en';
    if (!c) return;
    leise(einmal);
    seiteStart(c, c.getAttribute('data-barba-namespace') || '', { von: '', art: '', zurueck: false, neu: false, roll: 0 });
    if (window.barba) leise(barbaStart);
    melde('bereit', {});
  }
  if (D.readyState === 'loading') D.addEventListener('DOMContentLoaded', start); else start();
})();

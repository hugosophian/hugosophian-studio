/* Alle Slider: auf dem Desktop mit Trackpad (zwei Finger seitlich) wischen. Senkrechtes Scrollen bleibt normal. */
(function () {
  function on() {
    document.querySelectorAll('.swiper-wrapper').forEach(function (w) {
      var n = w;
      while (n && n !== document.body) {
        if (n.swiper) {
          var s = n.swiper;
          if (s.mousewheel && !(s.params.mousewheel && s.params.mousewheel.enabled)) {
            s.params.mousewheel = Object.assign({}, s.params.mousewheel || {}, { enabled: true, forceToAxis: true });
            s.mousewheel.enable();
          }
          return;
        }
        n = n.parentElement;
      }
    });
  }
  window.addEventListener('load', function () { setTimeout(on, 300); });
})();
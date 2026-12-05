  function style() {
    if (styled || !wurzel.querySelector('[data-hp]')) return;
    styled = true;
    var s = document.createElement('style');
    s.textContent = css;
    document.head.appendChild(s);
    document.documentElement.classList.add('hp-on');
  }
  style();
  [].forEach.call(wurzel.querySelectorAll('[data-hp]'), init);
});

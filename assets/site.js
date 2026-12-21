/* Taqwa Tech — language toggle, header state, gallery buttons, gentle reveal. No tracking. */
(function () {
  var d = document.documentElement;

  function apply(lang) {
    d.lang = lang;
    var t = d.getAttribute('data-title-' + lang);
    if (t) document.title = t;
    var els = document.querySelectorAll('[data-alt-' + lang + ']');
    for (var i = 0; i < els.length; i++) els[i].alt = els[i].getAttribute('data-alt-' + lang);
    var lbl = document.querySelectorAll('[data-label-' + lang + ']');
    for (var j = 0; j < lbl.length; j++) lbl[j].setAttribute('aria-label', lbl[j].getAttribute('data-label-' + lang));
  }
  apply(d.lang === 'bn' ? 'bn' : 'en');

  var toggles = document.querySelectorAll('[data-lang-toggle]');
  for (var k = 0; k < toggles.length; k++) {
    toggles[k].addEventListener('click', function () {
      var next = d.lang === 'bn' ? 'en' : 'bn';
      apply(next);
      try { localStorage.setItem('lang', next); } catch (e) {}
    });
  }

  // Header hairline once the page scrolls
  var header = document.querySelector('.site-header');
  if (header) {
    var onScroll = function () { header.classList.toggle('is-scrolled', window.scrollY > 8); };
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
  }

  // Gallery previous / next
  var galleries = document.querySelectorAll('[data-gallery]');
  for (var g = 0; g < galleries.length; g++) (function (box) {
    var id = box.getAttribute('data-gallery');
    var prev = document.querySelector('[data-gprev="' + id + '"]');
    var next = document.querySelector('[data-gnext="' + id + '"]');
    if (!prev || !next) return;
    function step() { var s = box.querySelector('.shot'); return s ? s.getBoundingClientRect().width + 24 : 280; }
    function update() {
      prev.disabled = box.scrollLeft < 4;
      next.disabled = box.scrollLeft + box.clientWidth >= box.scrollWidth - 4;
    }
    prev.addEventListener('click', function () { box.scrollBy({ left: -step(), behavior: 'smooth' }); });
    next.addEventListener('click', function () { box.scrollBy({ left: step(), behavior: 'smooth' }); });
    box.addEventListener('scroll', update, { passive: true });
    window.addEventListener('resize', update);
    update();
  })(galleries[g]);

  // Gentle reveal on scroll (skipped when reduced motion is preferred)
  var items = document.querySelectorAll('.reveal');
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!('IntersectionObserver' in window) || reduce) {
    for (var r = 0; r < items.length; r++) items[r].classList.add('in');
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    for (var q = 0; q < items.length; q++) io.observe(items[q]);
  }
})();

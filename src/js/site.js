// SewerRoster: service filter on city pages and form submit. Works without JS too (filters stay hidden).
(function () {
  var box = document.querySelector('.filters');
  var cards = document.querySelectorAll('.listings .listing');
  if (box && cards.length) {
    box.hidden = false;
    var count = document.querySelector('.filter-count');
    box.addEventListener('click', function (e) {
      var b = e.target.closest('.chip');
      if (!b) return;
      var f = b.getAttribute('data-filter');
      box.querySelectorAll('.chip').forEach(function (c) { c.setAttribute('aria-pressed', c === b ? 'true' : 'false'); });
      var shown = 0;
      cards.forEach(function (card) {
        var ok = !f || (' ' + card.getAttribute('data-services') + ' ').indexOf(' ' + f + ' ') > -1;
        card.hidden = !ok;
        if (ok) shown++;
      });
      if (count) count.textContent = f ? shown + ' of ' + cards.length + ' companies shown' : '';
    });
  }
  document.querySelectorAll('form.lead-form').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var status = form.querySelector('.form-status');
      if (!form.checkValidity()) { form.reportValidity(); return; }
      var data = {};
      new FormData(form).forEach(function (v, k) { data[k] = v; });
      data.page = location.pathname;
      var btn = form.querySelector('button[type=submit]');
      btn.disabled = true;
      status.className = 'form-status';
      status.textContent = 'Sending...';
      fetch('/api/lead', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) })
        .then(function (r) { return r.json().then(function (j) { return { ok: r.ok, j: j }; }); })
        .then(function (res) {
          if (res.ok) { status.className = 'form-status ok'; status.textContent = 'Thanks, we got your request.'; form.reset(); }
          else { status.className = 'form-status err'; status.textContent = res.j.error || 'Something went wrong. Please try again.'; }
        })
        .catch(function () { status.className = 'form-status err'; status.textContent = 'Could not send right now. Please try again.'; })
        .finally(function () { btn.disabled = false; });
    });
  });
})();

// Design v2: city finder, scroll reveal, number count-up, sub-navigation highlight.
(function () {
  var root = document.documentElement;
  var still = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.querySelectorAll('[data-finder]').forEach(function (finder) {
    var sel = finder.querySelector('select');
    var go = function (e) { if (e) e.preventDefault(); if (sel.value) location.href = sel.value; };
    finder.addEventListener('submit', go);
    sel.addEventListener('change', go);
  });
  var onScroll = function () {
    var y = window.scrollY || 0;
    root.classList.toggle('scrolled', y > 8);
    root.classList.toggle('far', y > 900);
  };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
  if (!('IntersectionObserver' in window) || still) return;
  root.classList.add('js');
  var vh = window.innerHeight;
  var items = document.querySelectorAll('.rv');
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
  }, { rootMargin: '0px 0px -8% 0px' });
  items.forEach(function (el, i) {
    if (el.getBoundingClientRect().top < vh) { el.classList.add('in'); return; }
    el.style.transitionDelay = (i % 4) * 70 + 'ms';
    io.observe(el);
  });
  document.querySelectorAll('[data-count]').forEach(function (b) {
    var end = parseInt(b.getAttribute('data-count'), 10), t0 = null;
    if (!end) return;
    var step = function (t) {
      if (!t0) t0 = t;
      var k = Math.min(1, (t - t0) / 1100);
      b.textContent = Math.round(end * (1 - Math.pow(1 - k, 3)));
      if (k < 1) requestAnimationFrame(step);
    };
    b.textContent = '0';
    requestAnimationFrame(step);
  });
  var links = document.querySelectorAll('.subnav a');
  if (links.length) {
    var map = {};
    links.forEach(function (a) { var t = document.getElementById(a.getAttribute('href').slice(1)); if (t) map[t.id] = a; });
    var so = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (e.isIntersecting) { links.forEach(function (a) { a.classList.remove('on'); }); map[e.target.id].classList.add('on'); }
      });
    }, { rootMargin: '-140px 0px -60% 0px' });
    Object.keys(map).forEach(function (id) { so.observe(document.getElementById(id)); });
  }
})();

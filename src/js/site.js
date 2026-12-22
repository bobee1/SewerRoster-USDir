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

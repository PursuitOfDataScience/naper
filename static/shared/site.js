// Menu toggle and demo forms. Nothing is sent anywhere.
(function () {
  var btn = document.querySelector('.menu-btn');
  var nav = document.getElementById('site-nav');
  if (btn && nav) {
    btn.addEventListener('click', function () {
      var open = btn.getAttribute('aria-expanded') === 'true';
      btn.setAttribute('aria-expanded', String(!open));
      nav.classList.toggle('open', !open);
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.classList.contains('open')) {
        btn.setAttribute('aria-expanded', 'false'); nav.classList.remove('open'); btn.focus();
      }
    });
  }
  document.querySelectorAll('form.demo-form').forEach(function (form) {
    var cond = form.querySelector('[data-required-if]');
    function syncCond() {
      if (!cond) return;
      var parts = cond.getAttribute('data-required-if').split('=');
      var sel = form.querySelector('input[name="' + parts[0] + '"]:checked');
      var need = !!sel && sel.value === parts[1];
      cond.required = need;
      if (need) cond.setAttribute('aria-required', 'true'); else cond.removeAttribute('aria-required');
    }
    form.addEventListener('change', syncCond);
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      syncCond();
      var bad = null;
      form.querySelectorAll('.field').forEach(function (f) {
        var input = f.querySelector('input:not([type=radio]), textarea');
        var err = f.querySelector('.error');
        if (!input || !err) return;
        var msg = '';
        if (input.required && !input.value.trim()) msg = 'Please fill in this box.';
        else if (input.type === 'email' && input.value && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(input.value)) msg = 'Please write an email address, like name@example.org.';
        err.textContent = msg; err.hidden = !msg;
        input.setAttribute('aria-invalid', msg ? 'true' : 'false');
        if (msg) { input.setAttribute('aria-describedby', err.id = err.id || ('e-' + Math.random().toString(36).slice(2))); if (!bad) bad = input; }
      });
      if (bad) { bad.focus(); return; }
      var t = form.querySelector('.thanks');
      t.textContent = form.getAttribute('data-thanks') + ' (Demo: nothing was sent.)';
      t.hidden = false; t.focus(); form.reset();
    });
  });
})();

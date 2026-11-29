/* Allt om handpan – gemensamma skript */
(function () {
  'use strict';
  var root = document.documentElement;
  function store(key, val) {
    try { if (val === undefined) return localStorage.getItem(key); localStorage.setItem(key, val); } catch (e) { return null; }
  }

  /* Tema (ljust/mörkt) */
  var saved = store('hp-theme');
  if (saved) root.setAttribute('data-theme', saved);
  var themeBtn = document.getElementById('theme-btn');
  if (themeBtn) themeBtn.addEventListener('click', function () {
    var cur = root.getAttribute('data-theme') ||
      (window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
    var next = cur === 'dark' ? 'light' : 'dark';
    root.setAttribute('data-theme', next); store('hp-theme', next);
  });

  /* Mobilmeny */
  var menuBtn = document.getElementById('menu-btn'), nav = document.getElementById('nav');
  if (menuBtn && nav) {
    menuBtn.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      menuBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.classList.contains('open')) { nav.classList.remove('open'); menuBtn.setAttribute('aria-expanded', 'false'); menuBtn.focus(); }
    });
  }

  /* Innehållsförteckning */
  var toc = document.querySelector('.toc ol');
  if (toc) {
    document.querySelectorAll('.content h2[id]').forEach(function (h) {
      var li = document.createElement('li'), a = document.createElement('a');
      a.href = '#' + h.id; var c = h.cloneNode(true); var num = c.querySelector('.num'); if (num) num.remove(); a.textContent = c.textContent.trim();
      li.appendChild(a); toc.appendChild(li);
    });
  }

  /* Sökfält som filtrerar element */
  document.querySelectorAll('[data-filter-target]').forEach(function (input) {
    var items = document.querySelectorAll(input.getAttribute('data-filter-target'));
    input.addEventListener('input', function () {
      var q = input.value.trim().toLowerCase();
      items.forEach(function (el) {
        var hit = !q || el.textContent.toLowerCase().indexOf(q) !== -1;
        el.hidden = !hit;
        var dd = el.nextElementSibling;
        if (el.tagName === 'DT' && dd && dd.tagName === 'DD') dd.hidden = !hit;
      });
    });
  });

  /* Filterknappar (t.ex. tillverkare per region) */
  document.querySelectorAll('.filter-bar').forEach(function (bar) {
    var items = document.querySelectorAll(bar.getAttribute('data-items'));
    bar.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      bar.querySelectorAll('button').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
      var f = b.getAttribute('data-f');
      items.forEach(function (el) { el.hidden = !(f === 'alla' || (el.getAttribute('data-cat') || '').split(' ').indexOf(f) !== -1); });
    });
  });

  /* Lektionsframsteg */
  document.querySelectorAll('.progress-check input').forEach(function (cb) {
    var k = 'hp-lesson-' + cb.value;
    cb.checked = store(k) === '1';
    cb.addEventListener('change', function () { store(k, cb.checked ? '1' : '0'); });
  });

  /* Lazy YouTube: ladda iframe först vid klick (snabbare + integritet) */
  document.querySelectorAll('[data-yt]').forEach(function (el) {
    el.addEventListener('click', function () {
      var id = el.getAttribute('data-yt');
      el.innerHTML = '<iframe src="https://www.youtube-nocookie.com/embed/' + id + '?autoplay=1" title="YouTube-video" allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen></iframe>';
    }, { once: true });
    el.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); el.click(); } });
  });
})();

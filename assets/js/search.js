/* Enkel sökning i förbyggt index (assets/search-index.json) */
(function () {
  'use strict';
  var q = document.getElementById('q'), out = document.getElementById('results'), st = document.getElementById('search-status');
  if (!q) return;
  var idx = [];
  function norm(s) { return s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, ''); }
  function esc(s) { return s.replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function run() {
    var term = q.value.trim();
    try { history.replaceState(null, '', term ? '?q=' + encodeURIComponent(term) : location.pathname); } catch (e) {}
    if (term.length < 2) { out.innerHTML = ''; st.textContent = ''; return; }
    var words = norm(term).split(/\s+/);
    var hits = idx.map(function (e) {
      var t = norm(e.t), x = norm(e.x), score = 0;
      for (var i = 0; i < words.length; i++) {
        var w = words[i], inT = t.indexOf(w) !== -1, inX = x.indexOf(w);
        if (!inT && inX === -1) return null;
        score += (inT ? 10 : 0) + (inX !== -1 ? 1 : 0);
      }
      return { e: e, s: score, p: x.indexOf(words[0]) };
    }).filter(Boolean).sort(function (a, b) { return b.s - a.s; }).slice(0, 30);
    st.textContent = hits.length ? hits.length + ' träffar' : 'Inga träffar. Prova ett annat ord.';
    out.innerHTML = hits.map(function (h) {
      var start = Math.max(0, h.p - 60), snip = h.e.x.substr(start, 200);
      return '<li><a href="' + esc(h.e.u) + '"><strong>' + esc(h.e.t) + '</strong></a><br><span>' + (start ? '…' : '') + esc(snip) + '…</span></li>';
    }).join('');
  }
  fetch('assets/search-index.json').then(function (r) { return r.json(); }).then(function (d) {
    idx = d;
    var m = /[?&]q=([^&]+)/.exec(location.search);
    if (m) q.value = decodeURIComponent(m[1].replace(/\+/g, ' '));
    run();
  }).catch(function () { st.textContent = 'Sökindexet kunde inte laddas.'; });
  q.addEventListener('input', run);
})();

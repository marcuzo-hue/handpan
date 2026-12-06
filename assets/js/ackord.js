/* Ackordsidan: alla ackord och alla toner på D Aegean 20, med karta och piano */
(function () {
  'use strict';
  var root = document.getElementById('ack'); if (!root || !window.OVA_DATA) return;
  var map = window.AegeanMap && window.AegeanMap(document.getElementById('ack-svg')); if (!map) return;
  var AU = window.HandpanAudio, pretty = AU.pretty, S = map.scale, CH = window.OVA_DATA.chords;
  var $ = function (id) { return document.getElementById(id); };
  var cur = null, timers = [];
  function disp(n) { return n.replace(/ hög$/, ' (högt)').replace(/ topp$/, ' (högst)'); }
  function rootOf(n) { return /^[A-G]#?/.exec(n)[0]; }
  function where(n) {
    if (n === S.ding) return 'Dingen i mitten';
    return map.under(n) ? 'undersidan' : 'ovansidan';
  }
  function handTxt(n) { var h = map.hand(n); return h === 'V' ? 'vänster hand' : h === 'H' ? 'höger hand' : 'valfri hand'; }

  // ---- Piano B2–A5 ----
  var SVGNS = 'http://www.w3.org/2000/svg';
  function el(tag, a) { var e = document.createElementNS(SVGNS, tag); for (var k in a) e.setAttribute(k, a[k]); return e; }
  var piano = $('ack-piano'), keys = {}, W = 30, H = 120;
  var whites = ['B2'], i, o, L = ['C', 'D', 'E', 'F', 'G', 'A', 'B'];
  for (o = 3; o <= 5; o++) L.forEach(function (l) { if (o === 5 && (l === 'B')) return; whites.push(l + o); });
  piano.setAttribute('viewBox', '0 0 ' + (whites.length * W) + ' ' + (H + 4));
  var have = {}; Object.keys(S.map).forEach(function (n) { have[n] = 1; });
  whites.forEach(function (n, k) {
    var g = el('g', { 'class': 'pk white' + (have[n] ? ' has' : '') });
    g.appendChild(el('rect', { x: k * W + 1, y: 1, width: W - 2, height: H, rx: 4 }));
    var t = el('text', { x: k * W + W / 2, y: H - 10, 'text-anchor': 'middle' }); t.textContent = n; g.appendChild(t);
    if (have[n]) g.appendChild(el('circle', { cx: k * W + W / 2, cy: H - 32, r: 3.5, 'class': 'dot' }));
    piano.appendChild(g); keys[n] = g;
    g.addEventListener('pointerdown', function () { if (have[n]) map.play(n); });
  });
  whites.forEach(function (n, k) {
    var l = n[0], oc = n.slice(1);
    if ('CDFGA'.indexOf(l) === -1 || k === whites.length - 1) return;
    var b = l + '#' + oc, g = el('g', { 'class': 'pk black' + (have[b] ? ' has' : '') });
    g.appendChild(el('rect', { x: k * W + W * 0.68, y: 1, width: W * 0.64, height: H * 0.6, rx: 3 }));
    if (have[b]) g.appendChild(el('circle', { cx: k * W + W, cy: H * 0.6 - 12, r: 3.5, 'class': 'dot' }));
    var t = el('text', { x: k * W + W, y: H * 0.6 - 22, 'text-anchor': 'middle', 'class': 'bl' }); t.textContent = b; g.appendChild(t);
    piano.appendChild(g); keys[b] = g;
    g.addEventListener('pointerdown', function () { if (have[b]) map.play(b); });
  });
  function pianoShow(notes) { Object.keys(keys).forEach(function (k) { keys[k].classList.toggle('on', notes.indexOf(k) !== -1); }); }

  // ---- Ackord ----
  function strum(notes) {
    timers.forEach(clearTimeout); timers = [];
    notes.forEach(function (n, i) { timers.push(setTimeout(function () { map.play(n); map.show(notes, true, n); }, i * 260)); });
    timers.push(setTimeout(function () { map.show(notes, true); }, notes.length * 260 + 200));
  }
  function choose(name, btn, silent) {
    cur = name; var c = CH[name];
    root.querySelectorAll('.ack-chip').forEach(function (b) { b.setAttribute('aria-pressed', b === btn ? 'true' : 'false'); });
    $('ack-name').innerHTML = disp(name).replace(/ (\(.*\))$/, ' <small class="ova-pos">$1</small>') + '<span class="ack-sub">' + c.notes.map(pretty).join(' · ') + '</span>';
    $('ack-play').hidden = false;
    $('ack-detail').hidden = false;
    $('ack-feel').textContent = c.feel;
    var ol = $('ack-notes'); ol.innerHTML = '';
    c.notes.forEach(function (n, i) {
      var li = document.createElement('li');
      li.innerHTML = '<b>' + (i + 1) + '</b><span class="nn">' + pretty(n) + '</span><span class="where' + (map.under(n) ? ' u' : '') + '">' + where(n) + '</span><span class="hand">' + handTxt(n) + '</span>';
      li.addEventListener('click', function () { map.play(n); map.show(c.notes, true, n); });
      ol.appendChild(li);
    });
    pianoShow(c.notes);
    if (silent) map.show(c.notes, true); else strum(c.notes);
    try { history.replaceState(null, '', '#' + encodeURIComponent(name)); } catch (e) {}
  }
  $('ack-play').addEventListener('click', function () { if (cur) strum(CH[cur].notes); });

  // Grupper efter grundton
  var NAMES = { 'D': 'D', 'E': 'E', 'F#': 'F#', 'A': 'A', 'B': 'B', 'C#': 'C#', 'G#': 'G#' };
  var groups = {}, order = [];
  Object.keys(CH).forEach(function (n) { var r = rootOf(n); if (!groups[r]) { groups[r] = []; order.push(r); } groups[r].push(n); });
  var box = $('ack-groups');
  var h = document.createElement('h2'); h.id = 'alla-ackord'; h.textContent = 'Alla ' + Object.keys(CH).length + ' ackord'; box.appendChild(h);
  order.forEach(function (r) {
    var sec = document.createElement('div'); sec.className = 'ack-group';
    sec.innerHTML = '<h3>Ackord på ' + NAMES[r] + '</h3>';
    var grid = document.createElement('div'); grid.className = 'ack-grid';
    groups[r].forEach(function (n) {
      var b = document.createElement('button'); b.type = 'button'; b.className = 'ack-chip';
      b.innerHTML = '<b>' + disp(n) + '</b><span>' + CH[n].notes.map(pretty).join(' ') + '</span>';
      b.addEventListener('click', function () { choose(n, b); if (!window.matchMedia('(orientation: landscape) and (min-width: 640px)').matches) window.scrollTo({ top: $('ack-detail').getBoundingClientRect().top + scrollY - $('kmap').offsetHeight - 70, behavior: 'smooth' }); });
      grid.appendChild(b);
    });
    sec.appendChild(grid); box.appendChild(sec);
  });
  // Alla toner
  var all = Object.keys(S.map).sort(function (a, b) { return AU.freq(a, 440) - AU.freq(b, 440); });
  var th = document.createElement('h2'); th.id = 'alla-toner'; th.textContent = 'Alla 20 toner, från lägst till högst'; box.appendChild(th);
  var tp = document.createElement('p'); tp.textContent = 'Tryck på en ton för att höra den och se var den sitter. Streckad kant = undersidan.'; box.appendChild(tp);
  var tg = document.createElement('div'); tg.className = 'ack-grid tones';
  all.forEach(function (n) {
    var b = document.createElement('button'); b.type = 'button'; b.className = 'ack-chip tone' + (map.under(n) ? ' u' : '');
    b.innerHTML = '<b>' + pretty(n) + '</b><span>' + where(n) + '</span>';
    b.addEventListener('click', function () {
      map.play(n); map.show([n], false, n); pianoShow([n]);
      $('ack-name').innerHTML = pretty(n) + '<span class="ack-sub">' + where(n) + ' · ' + handTxt(n) + ' · ' + Math.round(AU.freq(n, 440)) + ' Hz</span>';
      $('ack-play').hidden = true; $('ack-detail').hidden = true; cur = null;
    });
    tg.appendChild(b);
  });
  box.appendChild(tg);

  var start = decodeURIComponent(location.hash.slice(1));
  var firstBtn = null;
  root.querySelectorAll('.ack-chip').forEach(function (b) { if (!firstBtn && b.querySelector('b').textContent === disp(start)) firstBtn = b; });
  if (!(CH[start] && firstBtn)) { start = Object.keys(CH)[0]; firstBtn = root.querySelector('.ack-chip'); }
  choose(start, firstBtn, true);
})();

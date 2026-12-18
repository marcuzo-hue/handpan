/* Övningsläge för D Aegean 20: en ackordföljd i taget, numrerad spelordning, hand och sida, tempo och loop */
(function () {
  'use strict';
  var root = document.getElementById('ova');
  var D = window.OVA_DATA, S = (window.HANDPAN_SCALES || {})['d-aegean-20'], AU = window.HandpanAudio;
  if (!root || !D || !S || !AU) return;
  var $ = function (id) { return document.getElementById(id); };
  var svg = $('ova-svg'), sel = $('ova-prog'), bpm = $('ova-bpm');
  var SVGNS = 'http://www.w3.org/2000/svg';
  function el(tag, a) { var e = document.createElementNS(SVGNS, tag); for (var k in a) e.setAttribute(k, a[k]); return e; }
  var pretty = AU.pretty;
  var st = { p: 0, c: 0, n: -1, noteMode: false, auto: false, timers: [] };
  var fields = {};

  function hand(note) {
    if (note === S.ding) return 'V eller H';
    var x = S.map[note][0];
    return x < 192 ? 'V' : x > 208 ? 'H' : 'V eller H';
  }
  function isUnder(note) { return S.map[note][3] === 'u'; }
  function play(note) { AU.strike(AU.freq(note, 440), 1); var g = fields[note]; if (g) { g.classList.add('hit'); setTimeout(function () { g.classList.remove('hit'); }, 180); } }

  // Rita kartan
  var defs = el('defs', {});
  var gr = el('radialGradient', { id: 'oshell', cx: '45%', cy: '40%', r: '65%' });
  [['0%', '#7a6a55'], ['70%', '#3d342a'], ['100%', '#231e18']].forEach(function (s) { gr.appendChild(el('stop', { offset: s[0], 'stop-color': s[1] })); });
  var fg = el('radialGradient', { id: 'ofield', cx: '45%', cy: '35%', r: '70%' });
  [['0%', '#a8875f'], ['100%', '#5b4632']].forEach(function (s) { fg.appendChild(el('stop', { offset: s[0], 'stop-color': s[1] })); });
  defs.appendChild(gr); defs.appendChild(fg); svg.appendChild(defs);
  svg.appendChild(el('circle', { cx: 200, cy: 200, r: 166, fill: 'url(#oshell)', stroke: '#16120e', 'stroke-width': 3 }));
  var you = el('text', { x: 200, y: 452, 'text-anchor': 'middle', 'class': 'ova-you' }); you.textContent = '▼ du sitter här ▼'; svg.appendChild(you);
  Object.keys(S.map).forEach(function (name) {
    var m = S.map[name], ding = name === S.ding, rx = m[2] * (ding ? 1 : 0.82), ry = m[2], tr = 'rotate(' + (m[4] || 0) + ' ' + m[0] + ' ' + m[1] + ')';
    var g = el('g', { 'class': 'field' + (m[3] === 'u' ? ' under' : ''), 'data-note': name, role: 'button', tabindex: 0, 'aria-label': 'Spela ' + pretty(name) });
    g.appendChild(el('ellipse', { cx: m[0], cy: m[1], rx: rx, ry: ry, fill: 'url(#ofield)', stroke: '#2a2118', 'stroke-width': 2, transform: tr }));
    var t = el('text', { x: m[0], y: m[1] + 5, 'text-anchor': 'middle' }); t.textContent = pretty(name); g.appendChild(t);
    var b = el('g', { 'class': 'badge' });
    var bx = m[0] + rx * 0.62, by = m[1] - ry * 0.62;
    b.appendChild(el('circle', { cx: bx, cy: by, r: 13 }));
    var bt = el('text', { x: bx, y: by + 5, 'text-anchor': 'middle' }); b.appendChild(bt);
    g.appendChild(b); g._badge = bt;
    g.addEventListener('pointerdown', function (e) { e.preventDefault(); play(name); });
    g.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); play(name); } });
    svg.appendChild(g); fields[name] = g;
  });

  // Följdväljare grupperad efter nivå
  var groups = {};
  D.progs.forEach(function (p, i) {
    if (!groups[p.level]) { groups[p.level] = document.createElement('optgroup'); groups[p.level].label = p.level; sel.appendChild(groups[p.level]); }
    var o = document.createElement('option'); o.value = i; o.textContent = (i + 1) + '. ' + p.title; groups[p.level].appendChild(o);
  });

  function disp(n) { return n.replace(/ hög$/, ' (högt)').replace(/ topp$/, ' (högst)'); }
  var styleSel = document.getElementById('ova-style');
  try { if (localStorage.getItem('ova-style')) styleSel.value = localStorage.getItem('ova-style'); } catch (e) {}
  function ghost() { AU.strike(AU.freq('D5', 440), 0.05); }
  // Spelsätt i Malte Marten-stil: åtta åttondelar per ackord, t = lätt knack
  function pattern(c) {
    var n = c.notes, b = n[0], u = n.slice(1), x = function (i) { return u[i % u.length]; };
    switch (styleSel.value) {
      case 'trance': return [b, x(0), 't', x(1), b, 't', x(2), x(0)];
      case '332': return [b, 't', 't', x(1), 't', 't', x(2), 't'];
      case 'half': return [b, 't', 't', 't', x(1), 't', x(0), 't'];
      case 'ping': return [b, x(2), b, x(1), b, x(0), b, x(1)];
      case 'zigzag': return [b, x(0), x(1), x(0), x(2), x(1), x(3), x(2)];
      case 'wave': return [b, x(0), x(1), x(2), x(3), x(2), x(1), x(0)];
      case 'poly': return [b, 't', x(0), b, 't', x(1), b, 't'];
      case 'sync': return [b, 't', x(0), 't', 't', x(2), x(1), 't'];
      case 'dream': return [b, '_', x(1), '_', x(2), '_', x(0), '_'];
    }
    return null;
  }
  function drawPat(c, on) {
    var box = document.getElementById('ova-pat'), pt = st.noteMode ? null : pattern(c);
    box.hidden = !pt; if (!pt) return;
    box.innerHTML = '';
    pt.forEach(function (t, i) {
      var e = document.createElement('span'); var sil = t === 't' || t === '_';
      e.className = 'tok ' + (t === 't' ? 'gh' : t === '_' ? 'hold' : 'n') + (!sil && isUnder(t) ? ' u' : '') + (i === on ? ' on' : '');
      e.innerHTML = '<b>' + (t === 't' ? 't' : t === '_' ? '·' : pretty(t)) + '</b><i>' + (sil ? '&nbsp;' : hand(t).replace('V eller H', 'V/H')) + '</i>';
      box.appendChild(e);
    });
  }
  styleSel.addEventListener('change', function () { try { localStorage.setItem('ova-style', styleSel.value); } catch (e) {} if (st.auto) { clearTimers(); runChord(); } else render(); });
  function prog() { return D.progs[st.p]; }
  function chordName() { return prog().chords[st.c]; }
  function chord() { return D.chords[chordName()]; }

  function render() {
    var p = prog(), name = chordName(), c = chord();
    sel.value = st.p;
    $('ova-level').textContent = p.level;
    $('ova-mood').textContent = p.mood;
    $('ova-tip').innerHTML = '<strong>Tips:</strong> ' + p.tip;
    $('ova-chord').innerHTML = disp(name).replace(/ (\(.*\))$/, ' <small class="ova-pos">$1</small>');
    $('ova-stepno').textContent = 'Ackord ' + (st.c + 1) + ' av ' + p.chords.length;
    $('ova-feel').textContent = c.feel;
    var chips = $('ova-chips'); chips.innerHTML = '';
    p.chords.forEach(function (n, i) {
      var b = document.createElement('button'); b.type = 'button'; b.textContent = disp(n);
      b.setAttribute('aria-pressed', i === st.c ? 'true' : 'false');
      b.addEventListener('click', function () { stopAuto(); st.c = i; st.n = st.noteMode ? 0 : -1; render(); strum(); });
      chips.appendChild(b);
    });
    Object.keys(fields).forEach(function (k) {
      var g = fields[k], idx = c.notes.indexOf(k);
      g.classList.toggle('lit', idx !== -1);
      g.classList.toggle('cur', st.noteMode && idx === st.n);
      g.classList.toggle('done', st.noteMode && idx !== -1 && idx < st.n);
      g._badge.textContent = idx === -1 ? '' : idx + 1;
    });
    var ol = $('ova-notes'); ol.innerHTML = '';
    c.notes.forEach(function (n, i) {
      var li = document.createElement('li');
      if (st.noteMode && i === st.n) li.className = 'cur';
      var h = hand(n);
      li.innerHTML = '<b>' + (i + 1) + '</b><span class="nn">' + pretty(n) + '</span>' +
        '<span class="where' + (isUnder(n) ? ' u' : '') + '">' + (n === S.ding ? 'Dingen i mitten' : isUnder(n) ? 'undersidan' : 'ovansidan') + '</span>' +
        '<span class="hand">' + (h === 'V' ? 'vänster hand' : h === 'H' ? 'höger hand' : 'valfri hand') + '</span>';
      li.addEventListener('click', function () { play(n); });
      ol.appendChild(li);
    });
    drawPat(c, -1);
    $('ova-mode').setAttribute('aria-pressed', st.noteMode ? 'true' : 'false');
    $('ova-auto').setAttribute('aria-pressed', st.auto ? 'true' : 'false');
    $('ova-auto').textContent = st.auto ? '⏸ Stoppa' : '⟳ Spela hela följden';
    $('ova-play').textContent = st.noteMode ? '▶ Spela tonen' : '▶ Spela ackordet';
    try { localStorage.setItem('ova-p', st.p); } catch (e) {}
    if (history.replaceState) history.replaceState(null, '', '#f' + (st.p + 1));
  }

  function beatDots(i) { var d = $('ova-beats').children; for (var k = 0; k < d.length; k++) d[k].classList.toggle('on', k === i); }
  function strum() {
    var c = chord(), gap = Math.min(220, 30000 / bpm.value);
    if (st.noteMode) { play(c.notes[Math.max(0, st.n)]); return; }
    var pt = pattern(c);
    if (pt) { pt.forEach(function (t, i) { setTimeout(function () { drawPat(c, i); if (t === 't') ghost(); else if (t !== '_') play(t); }, i * 30000 / bpm.value); }); return; }
    c.notes.forEach(function (n, i) { setTimeout(function () { play(n); }, i * gap); });
  }
  function step(dir) {
    var p = prog(), c = chord();
    if (st.noteMode) {
      st.n += dir;
      if (st.n >= c.notes.length) { st.c = (st.c + 1) % p.chords.length; st.n = 0; }
      else if (st.n < 0) { st.c = (st.c - 1 + p.chords.length) % p.chords.length; st.n = chord().notes.length - 1; }
    } else st.c = (st.c + dir + p.chords.length) % p.chords.length;
    render(); strum();
  }

  // Autospel: varje ackord fyra slag, tonerna som åttondelar
  var wake = null;
  function clearTimers() { st.timers.forEach(clearTimeout); st.timers = []; beatDots(-1); }
  function stopAuto() {
    if (!st.auto) return;
    st.auto = false; clearTimers(); render();
    if (wake) { try { wake.release(); } catch (e) {} wake = null; }
  }
  function runChord() {
    if (!st.auto) return;
    var beat = 60000 / bpm.value, c = chord();
    render();
    for (var b = 0; b < 4; b++) (function (b) { st.timers.push(setTimeout(function () { beatDots(b); }, b * beat)); })(b);
    var pt = st.noteMode ? null : pattern(c);
    (pt || c.notes).forEach(function (n, i) {
      st.timers.push(setTimeout(function () {
        if (st.noteMode) { st.n = i; render(); }
        if (pt) drawPat(c, i);
        if (n === 't') ghost(); else if (n !== '_') play(n);
      }, i * beat / 2));
    });
    st.timers.push(setTimeout(function () { st.timers = []; st.c = (st.c + 1) % prog().chords.length; runChord(); }, 4 * beat));
  }
  function startAuto() {
    st.auto = true; st.n = st.noteMode ? 0 : -1;
    try { if (navigator.wakeLock) navigator.wakeLock.request('screen').then(function (w) { wake = w; }).catch(function () {}); } catch (e) {}
    runChord();
  }
  document.addEventListener('visibilitychange', function () { if (document.hidden) stopAuto(); });

  function setProg(i) { stopAuto(); st.p = (i + D.progs.length) % D.progs.length; st.c = 0; st.n = st.noteMode ? 0 : -1; render(); }
  sel.addEventListener('change', function () { setProg(parseInt(sel.value, 10)); });
  bpm.addEventListener('input', function () { $('ova-bpmv').textContent = bpm.value; try { localStorage.setItem('ova-bpm', bpm.value); } catch (e) {} });
  root.addEventListener('click', function (e) {
    var b = e.target.closest('[data-act]'); if (!b) return;
    var a = b.getAttribute('data-act');
    if (a === 'prevProg') setProg(st.p - 1);
    else if (a === 'nextProg') setProg(st.p + 1);
    else if (a === 'play') { stopAuto(); strum(); }
    else if (a === 'next') { stopAuto(); step(1); }
    else if (a === 'prev') { stopAuto(); step(-1); }
    else if (a === 'auto') { if (st.auto) stopAuto(); else startAuto(); }
    else if (a === 'mode') { st.noteMode = !st.noteMode; st.n = st.noteMode ? 0 : -1; if (st.auto) { clearTimers(); runChord(); } else render(); }
  });
  // Svep åt sidan på kartan eller ackordnamnet för att byta ackord
  var sx = null;
  root.querySelector('.ova-now').addEventListener('touchstart', function (e) { sx = e.touches[0].clientX; }, { passive: true });
  root.querySelector('.ova-now').addEventListener('touchend', function (e) {
    if (sx === null) return; var dx = e.changedTouches[0].clientX - sx; sx = null;
    if (Math.abs(dx) > 50) { stopAuto(); step(dx < 0 ? 1 : -1); }
  });

  var start = 0, m = /^#f(\d+)$/.exec(location.hash);
  try { if (localStorage.getItem('ova-bpm')) { bpm.value = localStorage.getItem('ova-bpm'); $('ova-bpmv').textContent = bpm.value; } } catch (e) {}
  if (m) start = parseInt(m[1], 10) - 1;
  else { try { start = parseInt(localStorage.getItem('ova-p') || '0', 10) || 0; } catch (e) {} }
  st.p = Math.max(0, Math.min(D.progs.length - 1, start));
  render();
})();

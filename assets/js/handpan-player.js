/* Virtuell handpan – syntetiserad ton med Web Audio API (grundton, oktav och kvint+oktav) */
(function () {
  'use strict';
  var SCALES = window.HANDPAN_SCALES || {};
  var players = document.querySelectorAll('[data-handpan-player]');

  var ctx = null, master = null;
  function audio() {
    if (!ctx) {
      var AC = window.AudioContext || window.webkitAudioContext;
      if (!AC) return null;
      ctx = new AC();
      master = ctx.createDynamicsCompressor();
      var out = ctx.createGain(); out.gain.value = 0.9;
      master.connect(out); out.connect(ctx.destination);
    }
    if (ctx.state === 'suspended') ctx.resume();
    return ctx;
  }

  var NOTE_IDX = { C: 0, D: 2, E: 4, F: 5, G: 7, A: 9, B: 11 };
  function freq(name, a4) {
    var m = /^([A-G])([#b]?)(\d)$/.exec(name); if (!m) return 440;
    var n = NOTE_IDX[m[1]] + (m[2] === '#' ? 1 : m[2] === 'b' ? -1 : 0) + (parseInt(m[3], 10) + 1) * 12;
    return a4 * Math.pow(2, (n - 69) / 12);
  }
  function pretty(n) { return n.replace(/^([A-G])b/, function (_, l) { return l + '♭'; }); }

  function strike(f, vel) {
    var c = audio(); if (!c) return;
    var t = c.currentTime;
    var bus = c.createBiquadFilter(); bus.type = 'lowpass'; bus.frequency.value = Math.min(9000, f * 9); bus.Q.value = 0.4;
    bus.connect(master);
    // Handpanens stämda partialtoner: grundton, oktav och duodecima (kvint över oktaven)
    [[1, 1.0, 3.2], [2, 0.42, 2.0], [3, 0.16, 1.2], [1.003, 0.25, 2.6]].forEach(function (p) {
      var o = c.createOscillator(), g = c.createGain();
      o.type = 'sine'; o.frequency.value = f * p[0];
      var peak = p[1] * vel * 0.32;
      g.gain.setValueAtTime(0.0001, t);
      g.gain.exponentialRampToValueAtTime(peak, t + 0.008);
      g.gain.exponentialRampToValueAtTime(0.0001, t + p[2] * (f < 200 ? 1.4 : 1));
      o.connect(g); g.connect(bus);
      o.start(t); o.stop(t + p[2] * 1.5 + 0.1);
    });
    // kort "slag"-transient
    var len = Math.floor(c.sampleRate * 0.02), buf = c.createBuffer(1, len, c.sampleRate), d = buf.getChannelData(0);
    for (var i = 0; i < len; i++) d[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / len, 3);
    var ns = c.createBufferSource(), ng = c.createGain(), nf = c.createBiquadFilter();
    nf.type = 'bandpass'; nf.frequency.value = f * 4; ng.gain.value = 0.05 * vel;
    ns.buffer = buf; ns.connect(nf); nf.connect(ng); ng.connect(master); ns.start(t);
  }

  window.HandpanAudio = { strike: strike, freq: freq, pretty: pretty };
  if (!players.length) return;

  var SVGNS = 'http://www.w3.org/2000/svg';
  function el(tag, attrs) { var e = document.createElementNS(SVGNS, tag); for (var k in attrs) e.setAttribute(k, attrs[k]); return e; }

  players.forEach(function (box) {
    var sel = box.querySelector('select.scale-select'), tune = box.querySelector('select.tune-select');
    var svg = box.querySelector('svg.pan-svg'), info = box.querySelector('.scale-notes'), desc = box.querySelector('.scale-desc');
    var keyMap = {};
    Object.keys(SCALES).forEach(function (k) {
      var o = document.createElement('option'); o.value = k; o.textContent = SCALES[k].name; sel.appendChild(o);
    });
    var initial = box.getAttribute('data-scale'); if (initial && SCALES[initial]) sel.value = initial;

    var chordBar = box.querySelector('.chord-bar');
    function highlight(notes) {
      svg.querySelectorAll('.field').forEach(function (g) { g.classList.toggle('lit', notes.indexOf(g.getAttribute('data-note')) !== -1); });
    }
    function strum(notes) {
      highlight(notes);
      notes.forEach(function (n, i) {
        var g = svg.querySelector('.field[data-note="' + n + '"]');
        setTimeout(function () { if (g) g._play(); }, i * 110);
      });
    }
    box._strum = strum;
    function renderChords(s) {
      if (!chordBar) return;
      chordBar.innerHTML = '';
      chordBar.hidden = !s.chords;
      if (!s.chords) return;
      Object.keys(s.chords).forEach(function (name) {
        var b = document.createElement('button');
        b.type = 'button'; b.textContent = name;
        b.title = s.chords[name].map(pretty).join(' ');
        b.addEventListener('click', function () {
          chordBar.querySelectorAll('button').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
          strum(s.chords[name]);
          if (chordNotes) chordNotes.textContent = name + ': ' + s.chords[name].map(function (n) { return pretty(n) + (s.bottom && s.bottom.indexOf(n) !== -1 ? ' (under)' : ''); }).join(' · ');
        });
        chordBar.appendChild(b);
      });
    }
    var chordNotes = box.querySelector('.chord-notes');
    var sideBar = box.querySelector('.side-bar');
    if (sideBar) sideBar.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      sideBar.querySelectorAll('button').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
      svg.setAttribute('data-side', b.getAttribute('data-side'));
    });

    function draw() {
      var s = SCALES[sel.value]; if (!s) return;
      while (svg.firstChild) svg.removeChild(svg.firstChild);
      var defs = el('defs', {});
      var grad = el('radialGradient', { id: 'shell', cx: '45%', cy: '40%', r: '65%' });
      grad.appendChild(el('stop', { offset: '0%', 'stop-color': '#7a6a55' }));
      grad.appendChild(el('stop', { offset: '70%', 'stop-color': '#3d342a' }));
      grad.appendChild(el('stop', { offset: '100%', 'stop-color': '#231e18' }));
      defs.appendChild(grad);
      var fg = el('radialGradient', { id: 'fieldg', cx: '45%', cy: '35%', r: '70%' });
      fg.appendChild(el('stop', { offset: '0%', 'stop-color': '#a8875f' }));
      fg.appendChild(el('stop', { offset: '100%', 'stop-color': '#5b4632' }));
      defs.appendChild(fg); svg.appendChild(defs);
      var bottom = s.bottom || [];
      svg.setAttribute('viewBox', s.map ? '-66 -66 532 532' : bottom.length ? '0 0 400 670' : '0 0 400 400');
      svg.classList.toggle('is-map', !!s.map);
      svg.appendChild(el('circle', { cx: 200, cy: 200, r: s.map ? 166 : 196, fill: 'url(#shell)', stroke: '#16120e', 'stroke-width': 3 }));

      var notes = s.notes, n = notes.length, step = 360 / n, a4 = parseFloat(tune.value);
      keyMap = {};
      var keys = '123456789qwertyuiopasfghjklzxcvbnm';
      function addField(name, x, y, rx, ry, rot, key) {
        var g = el('g', { 'class': 'field', tabindex: 0, role: 'button', 'aria-label': 'Spela ' + pretty(name) });
        var shape = el('ellipse', { cx: x, cy: y, rx: rx, ry: ry, fill: 'url(#fieldg)', stroke: '#2a2118', 'stroke-width': 2, transform: 'rotate(' + rot + ' ' + x + ' ' + y + ')' });
        g.appendChild(shape);
        g.appendChild(el('ellipse', { cx: x, cy: y, rx: rx * 0.38, ry: ry * 0.38, fill: 'rgba(0,0,0,.18)', transform: 'rotate(' + rot + ' ' + x + ' ' + y + ')' }));
        var t = el('text', { x: x, y: y + 5, 'text-anchor': 'middle' }); t.textContent = pretty(name); g.appendChild(t);
        var f = freq(name, a4);
        function play(e) { if (e) e.preventDefault(); strike(f, 1); g.classList.add('hit'); setTimeout(function () { g.classList.remove('hit'); }, 160); }
        g.addEventListener('pointerdown', play);
        g.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') play(e); });
        if (key) keyMap[key] = play;
        g.setAttribute('data-note', name);
        g._play = play;
        svg.appendChild(g);
        return g;
      }
      if (s.map) {
        // Exakt notkarta: [x, y, storlek, sida] där sida 'u' = undersidan (visas utanför skalet, streckad)
        var all = [s.ding].concat(s.notes, bottom), ki = 0;
        all.forEach(function (name) {
          var m = s.map[name]; if (!m) return;
          var key = name === s.ding ? 'd' : keys[ki++];
          var g = addField(name, m[0], m[1], m[2] * (name === s.ding ? 1 : 0.82), m[2], m[4] || 0, key);
          if (m[3] === 'u') g.classList.add('under');
        });
        info.textContent = 'Ovansida: ' + [s.ding].concat(s.notes).map(pretty).join('  ') + '  |  Undersida: ' + bottom.map(pretty).join('  ');
        if (desc) desc.textContent = s.mood || '';
        renderChords(s);
        return;
      }
      // Ding i mitten
      addField(s.ding, 200, 200, 44, 44, 0, 'd');
      // Tonfält i sicksack, lägsta längst ned. Fler toner ger mindre fält.
      var base = n > 10 ? 34 : 38, shrink = n > 10 ? 1.0 : 1.4;
      notes.forEach(function (name, i) {
        var k = Math.ceil(i / 2), side = i % 2 ? -1 : 1;
        var ang = (90 + side * k * step) * Math.PI / 180;
        var r = n > 10 ? 138 : 130, x = 200 + r * Math.cos(ang), y = 200 + r * Math.sin(ang);
        var size = Math.max(22, base - i * shrink);
        addField(name, x, y, size * 0.78, size, (ang * 180 / Math.PI), keys[i]);
      });
      // Bottentoner: undersidan visas som en mindre panna nedanför
      if (bottom.length) {
        svg.appendChild(el('circle', { cx: 200, cy: 550, r: 112, fill: 'url(#shell)', stroke: '#16120e', 'stroke-width': 3 }));
        svg.appendChild(el('ellipse', { cx: 200, cy: 550, rx: 26, ry: 20, fill: '#0d0b08' }));
        var lbl = el('text', { x: 200, y: 426, 'text-anchor': 'middle', style: 'fill:currentColor;font-size:14px' }); lbl.textContent = 'Undersida (bottentoner)'; svg.appendChild(lbl);
        var bs = 360 / bottom.length;
        bottom.forEach(function (name, i) {
          var ang = (90 + i * bs) * Math.PI / 180, x = 200 + 76 * Math.cos(ang), y = 550 + 76 * Math.sin(ang);
          addField(name, x, y, 17, 21, ang * 180 / Math.PI, keys[notes.length + i]);
        });
      }
      renderChords(s);
      info.textContent = 'Ding ' + pretty(s.ding) + '  |  ' + notes.map(pretty).join('  ') + (bottom.length ? '  |  under: ' + bottom.map(pretty).join('  ') : '');
      if (desc) desc.textContent = s.mood || '';
    }
    sel.addEventListener('change', draw); tune.addEventListener('change', draw);
    draw();
    box.addEventListener('keydown', function (e) {
      if (e.target.tagName === 'SELECT') return;
      var k = e.key === ' ' ? 'd' : e.key.toLowerCase();
      if (keyMap[k]) keyMap[k](e);
    });
  });
  // Knappar på sidan som spelar en ackordföljd i första spelaren: data-play="D3 F#3 A3 | E3 G#3 B3"
  document.querySelectorAll('[data-play]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var box = document.querySelector('[data-handpan-player]'); if (!box || !box._strum) return;
      var steps = btn.getAttribute('data-play').split('|').map(function (x) { return x.trim().split(/\s+/); });
      steps.forEach(function (notes, i) { setTimeout(function () { box._strum(notes); }, i * 1500); });
      if (steps.length > 1) box.scrollIntoView({ behavior: 'smooth', block: 'center' });
    });
  });
})();

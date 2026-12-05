/* Delad notkarta för D Aegean 20: ritar instrumentet, spelar toner vid tryck och kan markera toner. */
(function () {
  'use strict';
  var SVGNS = 'http://www.w3.org/2000/svg';
  function el(tag, a) { var e = document.createElementNS(SVGNS, tag); for (var k in a) e.setAttribute(k, a[k]); return e; }
  var uid = 0;
  window.AegeanMap = function (svg) {
    var S = (window.HANDPAN_SCALES || {})['d-aegean-20'], AU = window.HandpanAudio;
    if (!S || !AU) return null;
    var id = 'am' + (uid++), fields = {}, tapFns = [];
    var defs = el('defs', {});
    var gr = el('radialGradient', { id: id + 's', cx: '45%', cy: '40%', r: '65%' });
    [['0%', '#7a6a55'], ['70%', '#3d342a'], ['100%', '#231e18']].forEach(function (s) { gr.appendChild(el('stop', { offset: s[0], 'stop-color': s[1] })); });
    var fg = el('radialGradient', { id: id + 'f', cx: '45%', cy: '35%', r: '70%' });
    [['0%', '#a8875f'], ['100%', '#5b4632']].forEach(function (s) { fg.appendChild(el('stop', { offset: s[0], 'stop-color': s[1] })); });
    defs.appendChild(gr); defs.appendChild(fg); svg.appendChild(defs);
    svg.setAttribute('viewBox', '-66 -66 532 532');
    svg.appendChild(el('circle', { cx: 200, cy: 200, r: 166, fill: 'url(#' + id + 's)', stroke: '#16120e', 'stroke-width': 3 }));
    var you = el('text', { x: 200, y: 452, 'text-anchor': 'middle', 'class': 'ova-you' }); you.textContent = '▼ du sitter här ▼'; svg.appendChild(you);
    function play(name, vel) {
      AU.strike(AU.freq(name, 440), vel || 1);
      var g = fields[name]; if (g) { g.classList.add('hit'); setTimeout(function () { g.classList.remove('hit'); }, 180); }
    }
    Object.keys(S.map).forEach(function (name) {
      var m = S.map[name], ding = name === S.ding, rx = m[2] * (ding ? 1 : 0.82), ry = m[2], tr = 'rotate(' + (m[4] || 0) + ' ' + m[0] + ' ' + m[1] + ')';
      var g = el('g', { 'class': 'field' + (m[3] === 'u' ? ' under' : ''), 'data-note': name, role: 'button', tabindex: 0, 'aria-label': AU.pretty(name) });
      g.appendChild(el('ellipse', { cx: m[0], cy: m[1], rx: rx, ry: ry, fill: 'url(#' + id + 'f)', stroke: '#2a2118', 'stroke-width': 2, transform: tr }));
      var t = el('text', { x: m[0], y: m[1] + 5, 'text-anchor': 'middle' }); t.textContent = AU.pretty(name); g.appendChild(t);
      var b = el('g', { 'class': 'badge' }), bx = m[0] + rx * 0.62, by = m[1] - ry * 0.62;
      b.appendChild(el('circle', { cx: bx, cy: by, r: 13 }));
      var bt = el('text', { x: bx, y: by + 5, 'text-anchor': 'middle' }); b.appendChild(bt);
      g.appendChild(b); g._badge = bt;
      function tap(e) {
        e.preventDefault();
        var handled = tapFns.some(function (f) { return f(name) === true; });
        if (!handled) play(name);
      }
      g.addEventListener('pointerdown', tap);
      g.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') tap(e); });
      svg.appendChild(g); fields[name] = g;
    });
    return {
      scale: S, fields: fields, play: play,
      onTap: function (f) { tapFns.push(f); },
      hand: function (n) { if (n === S.ding) return 'V/H'; var x = S.map[n][0]; return x < 192 ? 'V' : x > 208 ? 'H' : 'V/H'; },
      under: function (n) { return S.map[n] && S.map[n][3] === 'u'; },
      // notes: lista som lyser; numbered: visa ordningssiffror; cur: ton som ska slås nu
      show: function (notes, numbered, cur) {
        notes = notes || [];
        Object.keys(fields).forEach(function (k) {
          var g = fields[k], i = notes.indexOf(k);
          g.classList.toggle('lit', i !== -1);
          g.classList.toggle('cur', k === cur);
          g._badge.textContent = numbered && i !== -1 ? i + 1 : '';
          g.classList.toggle('nobadge', !numbered);
        });
      },
      flash: function (n, cls) { var g = fields[n]; if (!g) return; g.classList.add(cls); setTimeout(function () { g.classList.remove(cls); }, 600); }
    };
  };
})();

/* Kurs för D Aegean 20: en lektion i taget, mönster som spelas med kartan, notspel och sparade framsteg */
(function () {
  'use strict';
  var root = document.getElementById('kurs'); if (!root) return;
  var map = window.AegeanMap && window.AegeanMap(document.getElementById('kurs-svg'));
  if (!map) return;
  var AU = window.HandpanAudio, pretty = AU.pretty, S = map.scale;
  var $ = function (id) { return document.getElementById(id); };
  var now = $('kmap-now'), tempo = $('kurs-tempo');
  var lessons = [].slice.call(root.querySelectorAll('.klesson'));
  var chips = [].slice.call(root.querySelectorAll('.kl-chip'));
  var done = {};
  try { done = JSON.parse(localStorage.getItem('kurs-done') || '{}') || {}; } catch (e) {}
  function save() { try { localStorage.setItem('kurs-done', JSON.stringify(done)); } catch (e) {} }

  function noteName(tok) { return tok === 'D' ? S.ding : tok; }
  function where(n) {
    if (n === S.ding) return 'Dingen i mitten';
    var h = map.hand(n);
    return (map.under(n) ? 'undersidan' : 'ovansidan') + ' · ' + (h === 'V' ? 'vänster hand' : h === 'H' ? 'höger hand' : 'valfri hand');
  }
  function say(t) { now.textContent = t; }

  // ---- Uppspelning ----
  var run = null, wake = null;
  function stop() {
    if (!run) return;
    run.timers.forEach(clearTimeout);
    run.step.classList.remove('playing');
    run.step.querySelectorAll('.tok.on').forEach(function (t) { t.classList.remove('on'); });
    run.btn.textContent = run.loop ? '⟳ Öva' : '▶ Lyssna';
    run.btn.setAttribute('aria-pressed', 'false');
    run = null;
    if (wake) { try { wake.release(); } catch (e) {} wake = null; }
  }
  var LAND = window.matchMedia('(orientation: landscape) and (min-width: 640px)');
  function reveal(elm) {
    if (!elm) return;
    var top = LAND.matches ? 76 : document.getElementById('kmap').getBoundingClientRect().bottom;
    var r = elm.getBoundingClientRect();
    if (r.top < top + 4 || r.bottom > window.innerHeight - 4) window.scrollBy({ top: r.top - top - 12, behavior: 'smooth' });
  }
  function ghost() { AU.strike(AU.freq('D5', 440), 0.05); }
  function start(step, loop, btn) {
    var wasSame = run && run.step === step && run.loop === loop;
    stop(); stopGame();
    if (wasSame) return;
    var toks = step._toks, notes = step._notes;
    var beat = 30000 / (parseFloat(step.dataset.bpm) * tempo.value / 100);
    run = { step: step, loop: loop, btn: btn, timers: [] };
    btn.textContent = '⏸ Stoppa'; btn.setAttribute('aria-pressed', 'true');
    step.classList.add('playing');
    map.show(notes, false);
    reveal(step.querySelector('.ktoks'));
    if (loop) { try { if (navigator.wakeLock) navigator.wakeLock.request('screen').then(function (w) { wake = w; }).catch(function () {}); } catch (e) {} }
    var count = loop ? 4 : 0, my = run;
    function at(ms, fn) { my.timers.push(setTimeout(function () { if (run === my) fn(); }, ms)); }
    function cycle(t0) {
      toks.forEach(function (tk, i) {
        at(t0 + i * beat, function () {
          if (i) toks[i - 1].el.classList.remove('on'); else toks[toks.length - 1].el.classList.remove('on');
          tk.el.classList.add('on');
          if (tk.notes) {
            tk.notes.forEach(function (n) { map.play(n); });
            map.show(notes, false, tk.notes[0]);
            say(tk.notes.map(pretty).join(' + ') + ': ' + where(tk.notes[0]));
          } else if (tk.t === 't') { ghost(); say('t: lätt knack'); }
        });
      });
      at(t0 + toks.length * beat, function () {
        if (loop) cycle(0);
        else { stop(); map.show(notes, false); say('Spela själv nu. Tryck ⟳ Öva för att spela med.'); }
      });
    }
    for (var c = 0; c < count; c++) (function (c) { at(c * beat * 2, function () { ghost(); say('Räkna in: ' + (c + 1)); }); })(c);
    cycle(count * beat * 2);
  }
  document.addEventListener('visibilitychange', function () { if (document.hidden) { stop(); stopGame(); } });

  // ---- Övningskort ----
  function markDone(step, val) {
    var id = step.id; if (val) done[id] = 1; else delete done[id];
    step.classList.toggle('isdone', !!val);
    var b = step.querySelector('.kdone-btn'); if (b) { b.setAttribute('aria-pressed', val ? 'true' : 'false'); b.textContent = val ? '✓ Klart' : '✓ Jag kan det'; }
    save(); progress();
  }
  root.querySelectorAll('.kstep').forEach(function (step) {
    var bar = document.createElement('div'); bar.className = 'kbtns';
    if (step.dataset.pat) {
      var hands = (step.dataset.hands || '').split(/\s+/).filter(Boolean), hi = 0;
      var row = document.createElement('div'); row.className = 'ktoks';
      step._toks = []; step._notes = [];
      step.dataset.pat.split(/\s+/).forEach(function (t) {
        if (t === '|') { var s = document.createElement('span'); s.className = 'bar'; row.appendChild(s); return; }
        var el = document.createElement('span'), h = hands[hi++], notes = null;
        el.className = 'tok';
        if (t !== 't' && t !== '_' && t !== '-') {
          notes = t.split('+').map(noteName);
          notes.forEach(function (n) { if (step._notes.indexOf(n) === -1) step._notes.push(n); });
          if (!h) h = map.hand(notes[0]);
          if (notes.some(map.under)) el.classList.add('u');
        }
        if (h === '.') h = '';
        el.classList.add(t === 't' ? 'gh' : t === '_' ? 'hold' : t === '-' ? 'rest' : 'n');
        el.innerHTML = '<b>' + (t === '_' ? '·' : t === '-' ? '–' : t.split('+').map(pretty).join('+')) + '</b><i>' + (h || '&nbsp;') + '</i>';
        row.appendChild(el);
        step._toks.push({ t: t, notes: notes, el: el });
      });
      var pre = step.querySelector('.kpat'); pre.parentNode.replaceChild(row, pre);
      var l = mk('▶ Lyssna', 'main'), o = mk('⟳ Öva', '');
      l.addEventListener('click', function () { start(step, false, l); });
      o.addEventListener('click', function () { start(step, true, o); });
      bar.appendChild(l); bar.appendChild(o);
      step.addEventListener('click', function (e) {
        if (e.target.closest('button')) return;
        map.show(step._notes, true);
        say('Tonerna i övningen, numrerade i den ordning de kommer först.');
      });
    } else if (step.dataset.game) {
      var g = mk('▶ Starta spelet', 'main'); g.addEventListener('click', function () { startGame(step, g); });
      bar.appendChild(g);
      var box = document.createElement('div'); box.className = 'kgame'; box.hidden = true; step.appendChild(box); step._box = box;
    }
    var d = mk('✓ Jag kan det', 'kdone-btn'); d.addEventListener('click', function () { markDone(step, !done[step.id]); });
    bar.appendChild(d); step.appendChild(bar);
    if (done[step.id]) markDone(step, true);
  });
  function mk(txt, cls) { var b = document.createElement('button'); b.type = 'button'; b.className = 'ova-btn ' + cls; b.textContent = txt; return b; }

  // ---- Hitta tonen ----
  var game = null;
  function stopGame() {
    if (!game) return;
    game.btn.textContent = '▶ Spela igen'; game = null; map.show([], false);
  }
  function startGame(step, btn) {
    stop(); if (game && game.step === step) { stopGame(); return; } stopGame();
    var pool = step.dataset.game.split(/\s+/);
    game = { step: step, btn: btn, pool: pool, round: 0, score: 0, miss: 0, target: null };
    btn.textContent = '⏸ Avsluta';
    step._box.hidden = false;
    next();
    reveal(step._box);
  }
  function next() {
    var g = game; if (!g) return;
    if (g.round >= 10) {
      g.step._box.innerHTML = '<p class="kg-res">' + g.score + ' av 10 rätt på första försöket. ' + (g.score >= 8 ? 'Strålande! 🎉' : g.score >= 5 ? 'Bra! Kör en gång till.' : 'Öva lite till, det kommer.') + '</p>';
      if (g.score >= 8) markDone(g.step, true);
      stopGame(); return;
    }
    var t; do { t = g.pool[Math.floor(Math.random() * g.pool.length)]; } while (t === g.target && g.pool.length > 1);
    g.target = t; g.round++; g.miss = 0;
    map.show([], false);
    g.step._box.innerHTML = '<p class="kg-q">Runda ' + g.round + '/10 · Hitta:</p><p class="kg-t">' + pretty(t) + '</p><p class="kg-h"></p><button type="button" class="ova-btn kg-hear">🔊 Hör tonen</button>';
    g.step._box.querySelector('.kg-hear').addEventListener('click', function () { AU.strike(AU.freq(t, 440), 1); });
    say('Hitta ' + pretty(t) + ' på kartan');
  }
  map.onTap(function (n) {
    var g = game; if (!g || !g.target) return false;
    map.play(n);
    if (n === g.target) {
      if (!g.miss) g.score++;
      map.flash(n, 'right'); say('Rätt! ' + pretty(n) + ': ' + where(n));
      g.target = null; setTimeout(next, 700);
    } else {
      g.miss++; map.flash(n, 'wrong');
      var h = g.step._box.querySelector('.kg-h');
      if (h) h.textContent = 'Det där var ' + pretty(n) + '. ' + (g.miss >= 2 ? 'Ledtråd: ' + where(g.target) + '.' : 'Försök igen.');
      if (g.miss >= 3) map.show([g.target], false, g.target);
    }
    return true;
  });

  // ---- Lektioner ----
  var cur = 0;
  function progress() {
    var all = root.querySelectorAll('.kstep').length, n = Object.keys(done).filter(function (k) { return document.getElementById(k); }).length;
    $('kprog-fill').style.width = Math.round(100 * n / all) + '%';
    $('kprog-txt').textContent = n + ' av ' + all + ' övningar klara';
    lessons.forEach(function (l, i) {
      var st = l.querySelectorAll('.kstep'), k = 0; st.forEach(function (s) { if (done[s.id]) k++; });
      chips[i].classList.toggle('complete', k === st.length);
    });
  }
  function show(i, scroll) {
    stop(); stopGame();
    cur = Math.max(0, Math.min(lessons.length - 1, i));
    lessons.forEach(function (l, k) { l.hidden = k !== cur; });
    chips.forEach(function (c, k) { c.setAttribute('aria-current', k === cur ? 'step' : 'false'); });
    var nx = lessons[cur].querySelector('.kl-next'); nx.innerHTML = '';
    if (cur > 0) { var p = mk('← Lektion ' + cur, ''); p.addEventListener('click', function () { go(cur - 1); }); nx.appendChild(p); }
    if (cur < lessons.length - 1) { var n = mk('Lektion ' + (cur + 2) + ' →', 'main'); n.addEventListener('click', function () { go(cur + 1); }); nx.appendChild(n); }
    else { var o = document.createElement('a'); o.className = 'ova-btn main'; o.href = 'ova.html'; o.textContent = 'Vidare till Övningsläget →'; nx.appendChild(o); }
    map.show([], false); say('Tryck på en ton eller ▶ Lyssna');
    try { localStorage.setItem('kurs-l', cur); } catch (e) {}
    if (scroll) {
      var top = lessons[cur].getBoundingClientRect().top + window.scrollY;
      var off = window.matchMedia('(orientation: landscape) and (min-width: 640px)').matches ? 80 : document.getElementById('kmap').offsetHeight + 70;
      window.scrollTo({ top: top - off, behavior: 'smooth' });
    }
  }
  function go(i) { if (history.pushState) history.pushState(null, '', '#' + lessons[i].id); show(i, true); }
  chips.forEach(function (c, i) { c.addEventListener('click', function (e) { e.preventDefault(); go(i); }); });
  window.addEventListener('popstate', fromHash);
  function fromHash() {
    var h = location.hash.slice(1), i = -1;
    if (h) lessons.forEach(function (l, k) { if (l.id === h || (document.getElementById(h) && l.contains(document.getElementById(h)))) i = k; });
    if (i === -1) { try { i = parseInt(localStorage.getItem('kurs-l') || '0', 10) || 0; } catch (e) { i = 0; } }
    show(i, !!h);
  }
  tempo.addEventListener('input', function () { $('kurs-tempov').textContent = tempo.value + ' %'; });
  progress(); fromHash();
})();

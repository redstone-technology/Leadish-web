/* Leadish landing — small, dependency-free behaviours. The page reads fine without any of this. */
(function () {
  'use strict';
  var root = document.documentElement;
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, el) { return (el || document).querySelector(s); };
  var $$ = function (s, el) { return Array.prototype.slice.call((el || document).querySelectorAll(s)); };

  /* ── Reveal on scroll ── */
  var revealables = $$('.reveal, .ribbon');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    revealables.forEach(function (el) { io.observe(el); });
  } else {
    revealables.forEach(function (el) { el.classList.add('in'); });
  }

  /* ── The hero call: one short conversation, on a loop ── */
  var call = $('#call');
  if (call) {
    var SCRIPT = [
      { who: 'ai',  name: 'Khalid', text: "I'm busy. You have one minute.", score: 0, rapport: 12, ring: 88 },
      { who: 'you', name: 'Noor',   text: 'One question, then. What does an empty table cost you on a Tuesday?', score: 6, rapport: 30, ring: 62 },
      { who: 'ai',  name: 'Khalid', text: 'Too much. Go on.', score: 6, rapport: 41, ring: 50 },
      { who: 'you', name: 'Noor',   text: 'Ten minutes on Thursday. I will show you how to fill it.', score: 14, rapport: 52, ring: 28 },
      { who: 'ai',  name: 'Khalid', text: 'Fine. Thursday, after lunch.', score: 21, rapport: 60, ring: 0 }
    ];
    var talk = $('#talk'), line = $('#line'), speaker = $('#speaker');
    var scoreEls = [$('#score2')].filter(Boolean), rapport = $('#rapport'), ring = $('#ring');
    var outcome = $('#outcome'), clock = $('#clock');
    var step = 1, seconds = 41, timer = null;

    function count(el, to) {
      if (!el) return;
      var from = parseInt(el.textContent, 10) || 0;
      if (from === to || reduce) { el.textContent = to; return; }
      var t0 = performance.now(), dur = 700;
      (function tick(now) {
        var p = Math.min(1, (now - t0) / dur), e = 1 - Math.pow(1 - p, 3);
        el.textContent = Math.round(from + (to - from) * e);
        if (p < 1) requestAnimationFrame(tick);
      })(t0);
    }
    function bubble(s) {
      var p = document.createElement('p');
      p.className = 'say say--' + s.who + ' is-new';
      var small = document.createElement('small');
      small.textContent = s.name;
      p.appendChild(small);
      p.appendChild(document.createTextNode(s.text));
      return p;
    }
    function show(i) {
      var s = SCRIPT[i];
      call.setAttribute('data-turn', s.who);
      speaker.textContent = s.name;
      line.textContent = '“' + s.text + '”';
      if (talk) {
        if (i === 0) talk.textContent = '';
        talk.appendChild(bubble(s));
        while (talk.children.length > 3) talk.removeChild(talk.firstChild);
      }
      scoreEls.forEach(function (el) { count(el, s.score); });
      if (rapport) count(rapport, s.rapport);
      if (ring) ring.style.strokeDashoffset = s.ring;
      var won = i === SCRIPT.length - 1;
      if (outcome) { outcome.textContent = won ? 'Won' : 'In play'; outcome.classList.toggle('is-won', won); }
      if (i === 0) seconds = 4;
    }
    function advance() {
      step = (step + 1) % SCRIPT.length;
      show(step);
      timer = setTimeout(advance, step === SCRIPT.length - 1 ? 5200 : 3400);
    }
    function fmt(n) { var m = Math.floor(n / 60), s = n % 60; return (m < 10 ? '0' : '') + m + ':' + (s < 10 ? '0' : '') + s; }

    if (!reduce && 'IntersectionObserver' in window) {
      var ticker = null;
      new IntersectionObserver(function (entries) {
        var on = entries[0].isIntersecting && !document.hidden;
        clearTimeout(timer); clearInterval(ticker);
        if (on) {
          timer = setTimeout(advance, 2600);
          ticker = setInterval(function () { seconds += 1; clock.textContent = fmt(seconds); }, 1000);
        }
      }, { threshold: 0.3 }).observe(call);
    }
  }

  /* ── Manager's History: pick a call, see its review ── */
  // made: what each part of the score gave (result out of 40, objections 20, conversation 40)
  var CALLS = [
    { rep: 'Noor', buyer: 'Khalid Aziz', about: 'Owner · Marsa Cafe', time: '3:52', score: 86, result: 'Won', cls: 'res--won', mood: 80, made: [40, 20, 26],
      lines: [['ai', "I'm busy. You have one minute."], ['you', 'One question, then. What does an empty table cost you on a Tuesday?'], ['ai', 'Too much. Go on.']] },
    { rep: 'Sara', buyer: 'Adel Rasheed', about: 'Property buyer', time: '4:22', score: 78, result: 'Won', cls: 'res--won', mood: 74, made: [40, 20, 18],
      lines: [['ai', 'Why this building and not the one next door?'], ['you', 'The handover date. This one is ready in March.'], ['ai', 'Then show it to me on Sunday.']] },
    { rep: 'Omar', buyer: 'Mariam Saleh', about: 'Owner · Pulse Gym', time: '2:28', score: 55, result: 'Step forward', cls: 'res--step', mood: 58, made: [20, 20, 15],
      lines: [['ai', 'We already have a supplier.'], ['you', 'What would make you switch?'], ['ai', 'A better price. Send it over.']] },
    { rep: 'Maha', buyer: 'Mariam Saleh', about: 'Owner · Pulse Gym', time: '1:31', score: 28, result: 'Not won', cls: '', mood: 41, made: [0, 10, 18],
      lines: [['ai', 'Just send me an email.'], ['you', 'Sure. What should it answer first?'], ['ai', "The price. I'll read it when I can."]] },
    { rep: 'Yousef', buyer: 'Khalid Aziz', about: 'Owner · Marsa Cafe', time: '1:57', score: 0, result: 'Not won', cls: '', mood: 12, made: [0, 0, 0],
      lines: [['ai', "I'm busy. You have one minute."], ['you', 'Our package includes three plans, and the first one…'], ['ai', "It's not for me. Goodbye."]] },
    { rep: 'Noor', buyer: 'Adel Rasheed', about: 'Property buyer', time: '3:10', score: 61, result: 'Step forward', cls: 'res--step', mood: 63, made: [20, 20, 21],
      lines: [['ai', 'I want to talk to my wife first.'], ['you', 'Of course. What will she ask about?'], ['ai', 'The school run. Call me on Sunday.']] },
    { rep: 'Omar', buyer: 'Khalid Aziz', about: 'Owner · Marsa Cafe', time: '3:05', score: 74, result: 'Won', cls: 'res--won', mood: 72, made: [40, 20, 14],
      lines: [['ai', 'Too expensive. Why should I pay more?'], ['you', 'What did the cheap one cost you last month?'], ['ai', 'Fine. Come by on Monday.']] }
  ];
  var PARTS = [40, 20, 40];
  var rows = $$('#calls .hist__row'), scrub = $('#scrub'), player = $('#player');
  if (scrub) {
    var BARS = 34, playing = null, pos = 0;
    function drawScrub() {
      scrub.textContent = '';
      for (var i = 0; i < BARS; i++) scrub.appendChild(document.createElement('i'));
      paint(0);
    }
    function paint(n) { pos = n; $$('i', scrub).forEach(function (b, i) { b.classList.toggle('on', i < n); }); }
    function stop() { clearInterval(playing); playing = null; player.classList.remove('is-playing'); $('button', player).setAttribute('aria-label', 'Play recording'); }
    function pick(i) {
      var c = CALLS[i]; if (!c) return;
      stop();
      rows.forEach(function (r, j) { r.setAttribute('aria-pressed', String(i === j)); });
      var title = $('#r-title'), buyer = document.createElement('span');
      title.textContent = c.rep + ' ';
      buyer.textContent = 'with ' + c.buyer;
      title.appendChild(buyer);
      $('#r-sub').textContent = c.about;
      $('#r-time').textContent = c.time;
      $('#r-score').textContent = c.score;
      $('#r-res').textContent = c.result;
      $('#r-res').className = c.cls;
      $('#r-mood').textContent = c.mood;
      $$('#r-made > div').forEach(function (d, k) {
        $('i', d).style.setProperty('--w', (c.made[k] / PARTS[k] * 100) + '%');
        $('span:last-child', d).textContent = c.made[k] + '/' + PARTS[k];
      });
      var t = $('#r-talk'); t.textContent = '';
      c.lines.forEach(function (l, k) {
        var p = document.createElement('p'); p.className = 'say say--' + l[0] + ' is-new';
        p.style.animationDelay = (k * 70) + 'ms';
        var s = document.createElement('small'); s.textContent = l[0] === 'ai' ? c.buyer.split(' ')[0] : c.rep;
        p.appendChild(s); p.appendChild(document.createTextNode(l[1])); t.appendChild(p);
      });
      drawScrub();
    }
    rows.forEach(function (r, i) { r.addEventListener('click', function () { pick(i); }); });
    $('button', player).addEventListener('click', function () {
      if (playing) { stop(); return; }
      if (pos >= BARS) paint(0);
      player.classList.add('is-playing');
      this.setAttribute('aria-label', 'Pause recording');
      playing = setInterval(function () { paint(pos + 1); if (pos >= BARS) stop(); }, 160);
    });
    drawScrub();
    paint(12);
  }

  /* ── Leaderboard: a call's score lands, players trade places ── */
  $$('[data-board]').forEach(function (board) {
    if (reduce || !('IntersectionObserver' in window)) return;
    var slots = $$('[data-slot]', board);                       // first place first
    var players = slots.map(function (s) { return $('.ab__who', s); });
    var START = players.map(function (p) { return { p: p, points: +p.dataset.points, won: +p.dataset.won, calls: +p.dataset.calls }; });
    // [player, the call's score out of 100, won?]
    var MOVES = [['Sara', 71, 1], ['Yousef', 58, 0], ['Omar', 74, 1], ['Maha', 36, 0]].filter(function (mv) {
      return players.some(function (p) { return p.dataset.name === mv[0]; });
    });
    var state = START, m = 0, loop = null;

    function paint(s) {
      $('.ab__pts', s.p).textContent = s.points;
      $('.ab__meta', s.p).textContent = s.won + ' closed · ' + s.calls + (s.calls === 1 ? ' call' : ' calls');
    }
    function order() {
      var first = players.map(function (p) { return p.getBoundingClientRect(); });
      state.slice().sort(function (a, b) { return b.points - a.points; }).forEach(function (s, i) {
        if (s.p.parentNode !== slots[i]) slots[i].insertBefore(s.p, $('.ab__step', slots[i]));
      });
      players.forEach(function (p, i) {
        var now = p.getBoundingClientRect(), dx = first[i].left - now.left, dy = first[i].top - now.top;
        if ((dx || dy) && p.animate) p.animate([{ transform: 'translate(' + dx + 'px,' + dy + 'px)' }, { transform: 'none' }], { duration: 700, easing: 'cubic-bezier(.45,0,.1,1)' });
      });
    }
    function play() {
      if (m >= MOVES.length) { state = START; m = 0; state.forEach(paint); order(); return; }
      var mv = MOVES[m++];
      state = state.map(function (s) {
        return s.p.dataset.name === mv[0] ? { p: s.p, points: s.points + mv[1], won: s.won + mv[2], calls: s.calls + 1 } : s;
      });
      state.forEach(paint);
      var p = players.filter(function (x) { return x.dataset.name === mv[0]; })[0];
      p.classList.add('is-scoring');
      setTimeout(function () { p.classList.remove('is-scoring'); }, 1200);
      setTimeout(order, 420);
    }
    new IntersectionObserver(function (entries) {
      clearInterval(loop);
      if (entries[0].isIntersecting) loop = setInterval(play, 2800);
    }, { threshold: 0.4 }).observe(board);
  });
})();

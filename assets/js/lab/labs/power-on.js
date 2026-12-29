// Lab: from switch-on to switch-off, for "Power Sequencing". One cycle is nine seconds, at true speed.
(function () {
  "use strict";
  var M = window.AmpModels.supply, eng = window.AmpLab.eng;
  var T = 9, OFF = 5, DT = 2e-5, BIN = 250, FINE = 10, ROWS = T / DT / BIN, PEAK = Math.PI / 2, AUDIBLE = 0.05;
  var CUES = [{ cue: "ac" }, { cue: "own", hold: 47e-6 }, { cue: "own", hold: 1e-3 }, { cue: "rails" }];
  var from = function (s) { return Math.pow(10, s); }, sec = function (v) { return v < 0.0995 ? eng(v, "s", 2) : v.toFixed(v < 1 ? 2 : 1) + " s"; };
  function micro(s) { return (+(from(s)).toPrecision(2)).toLocaleString("en-US") + " µF"; }
  function setup(c) { return Object.assign({ act: 0, resistor: 10, bypass: 0.2, stuck: 0, cap: 4, load: 0.5, feedback: 220, delay: 3, cue: 0, quick: 1 }, c); }

  window.AmpLab.register("power-on", {
    seconds: T,
    controls: [
      { id: "act", type: "select", label: "The power switch", value: 1, options: [[0, "On, and stays on"], [1, "On, then off at 5 s"], [2, "Off at 5 s, on again at 6 s"]] },
      { id: "at", type: "select", label: "Switched on", value: 1, options: [[1, "At the peak of the mains"], [0, "As the mains crosses zero"]] },
      { id: "resistor", type: "select", label: "Soft-start resistor", value: 10, options: [[0, "None"], [4.7, "4.7 Ω"], [10, "10 Ω"], [22, "22 Ω"], [47, "47 Ω"]] },
      { id: "bypass", type: "range", label: "Bypassed after", min: 0.02, max: 0.8, step: 0.01, value: 0.2, format: sec },
      { id: "stuck", type: "check", label: "Bypass relay never closes", value: 0 },
      { id: "cap", type: "range", label: "Each reservoir", min: 3.3, max: Math.log10(47000), step: 0.001, value: 4, format: micro },
      { id: "load", type: "select", label: "Music", value: 0.5, options: [[M.IDLE, "None, 0.12 A a rail"], [0.5, "Loud, 0.5 A a rail"], [1.59, "Full power, 1.6 A a rail"]] },
      { id: "feedback", type: "select", label: "Feedback capacitor", value: 220, options: [[47, "47 µF"], [220, "220 µF"], [1000, "1000 µF"]] },
      { id: "delay", type: "range", label: "Loudspeaker delay", min: 0.1, max: 4, step: 0.1, value: 3, format: function (v) { return v.toFixed(1) + " s"; } },
      { id: "cue", type: "select", label: "The relay opens when", value: 0, options: [[0, "The mains goes missing"], [1, "Its own 47 µF supply is empty"], [2, "Its own 1000 µF supply is empty"], [3, "The main rails have fallen"]] },
      { id: "quick", type: "check", label: "Delay resets at switch-off", value: 1 },
    ],
    presets: [
      { id: "good", label: "A good sequence", set: setup({ act: 1 }) },
      { id: "direct", label: "No soft start", set: setup({ resistor: 0 }) },
      { id: "early", label: "Relay too early", set: setup({ delay: 0.3 }) },
      { id: "late", label: "Relay opens late", set: setup({ act: 1, cue: 2 }) },
      { id: "flick", label: "Off and on again", set: setup({ act: 2, quick: 0 }) },
      { id: "stuck", label: "Bypass fails", set: setup({ stuck: 1, load: 1.59 }) },
    ],
    readouts: [
      { id: "first", label: "First surge from the mains" }, { id: "second", label: "Second surge, at the bypass" },
      { id: "core", label: "Flux the core would need", hint: "Worked out for an ideal core. Above about 1.8 T a real one saturates, and draws a surge that is not included here." },
      { id: "heat", label: "Heat in the resistor", hint: "Up to the first switch-off, or the end" },
      { id: "closes", label: "Loudspeaker connected" }, { id: "opens", label: "Disconnected after switch-off" },
      { id: "heard", label: "Offset that reaches it", hint: "The largest leftover voltage at the output while the relay is closed" },
      { id: "loose", label: "Connected without control", hint: "Time that the relay is closed while the rails are below 15 V" },
    ],
    height: function (w) { return w < 560 ? 850 : 520; },

    compute: function (p) {
      var k = Object.assign({ resistor: p.resistor, bypass: p.bypass, stuck: !!p.stuck, cap: from(p.cap) * 1e-6, load: p.load, feedback: p.feedback * 1e-6, delay: p.delay, quick: !!p.quick }, CUES[p.cue]);
      var q = new M.Sequence(k), angle = p.at ? PEAK : 0, r = { rows: [], fine: [], zoom: Math.max(0.3, Math.min(0.95, p.resistor && !p.stuck ? p.bypass + 0.15 : 0.3)), closes: null, opens: null };
      var off = p.act ? Math.round(OFF / DT) : -1, again = p.act === 2 ? Math.round((OFF + 1) / DT) : -1, end = Math.round(T / DT), zoom = Math.round(r.zoom / DT), top = 0, was = false, joules = 0;
      q.turn(true, angle);
      for (var n = 0; n < end; n++) {
        if (n === off) { start(); q.turn(false); }
        if (n === again) q.turn(true, angle);
        q.step(DT);
        top = Math.max(top, q.amps);
        if (n < zoom && n % FINE === FINE - 1) { r.fine.push([n * DT, q.v, top]); top = 0; }
        if (q.closed !== was) {
          if (q.closed && r.closes === null) r.closes = n * DT;
          if (!q.closed && off >= 0 && n >= off && r.opens === null) r.opens = (n - off) * DT;
          was = q.closed;
        }
        if (n % BIN === 0) r.rows.push({ t: n * DT, v: q.v, out: q.out, on: q.on, closed: q.closed, limited: q.on && k.resistor > 0 && (k.stuck || q.since < k.bypass) });
        if (n === end - Math.round(0.5 / DT) && off < 0) joules = q.joules;
      }
      if (off < 0) { start(); r.watts = (q.joules - joules) / 0.5; }
      r.heard = q.heard; r.loose = q.loose; r.core = M.flux(angle, 0); r.left = Math.max(M.flux(angle, M.REMAINS), M.flux(angle, -M.REMAINS));
      return r;
      function start() { r.first = q.first; r.second = q.second; r.joules = q.joules; }
    },
    read: function (r, p) {
      return {
        first: eng(r.first, "A", 2), second: !p.resistor ? "—" : p.stuck ? "never bypassed" : eng(r.second, "A", 2),
        core: r.core.toFixed(1) + " T, or " + r.left.toFixed(1) + " T if still magnetized",
        heat: !p.resistor ? "—" : eng(r.joules, "J", 2) + (p.stuck && r.watts ? ", now " + eng(r.watts, "W", 2) : ""),
        closes: r.closes === null ? "never" : "after " + sec(r.closes), opens: !p.act ? "—" : r.opens === null ? "not at all" : "after " + sec(r.opens),
        heard: r.closes === null ? "—" : r.heard < 1e-3 ? "below 1 mV" : eng(r.heard, "V", 2) + (r.heard > AUDIBLE ? ", a thump" : ""), loose: r.loose ? sec(r.loose) : "never",
      };
    },
    describe: function (r, p) { return "Nine seconds from switch-on: the rails, the output before the relay, and the relay, beside the first moments in detail. The first surge is " + eng(r.first, "A", 2) + ". The loudspeaker is connected " + (r.closes === null ? "never" : "after " + sec(r.closes)) + "."; },

    draw: function (g, r, phase, p) {
      var narrow = g.w < 560, now = r.rows[Math.min(ROWS - 1, Math.floor(phase * ROWS))], ch = 120;
      chain(g, { x: 0, y: 0, w: g.w, h: ch }, now, p);
      var wide = narrow ? g.w : g.w * 0.6;
      timeline(g, { x: 0, y: ch + 14, w: wide, h: narrow ? 370 : g.h - ch - 14 }, r, phase);
      var x = narrow ? 0 : wide + 26, y = narrow ? 525 : ch + 14, w = g.w - x, h = (g.h - y - 18) / 2;
      zoomed(g, { x: x, y: y, w: w, h: h }, r, p, { title: "First moments: the rail", col: 1, hi: 50, marks: [0, 25, 50], unit: "V", color: g.c.red, now: now.t });
      var hi = [6, 12, 20, 30, 50].filter(function (v) { return v >= Math.max(r.first, r.second); })[0] || 80;
      zoomed(g, { x: x, y: y + h + 18, w: w, h: h }, r, p, { title: "Current from the mains", col: 2, hi: hi, marks: [0, hi / 2, hi], unit: "A", color: g.c.blue, now: now.t });
    },
  });

  // --- The parts in order, as they are at this moment ---------------------------------------
  function chain(g, b, s, p) {
    var C = g.c, c = g.ctx, y = b.y + 62, X = function (f) { return b.x + 6 + (b.w - 12) * f; }, small = b.w < 560, size = small ? 10 : 12;
    var live = s.on ? C.red : C.muted, sound = s.closed && (s.out === null || s.out > AUDIBLE);
    function wire(a, z, color) { g.line([[X(a), y], [X(z), y]], { color: color || C.ink, width: 1.8 }); }
    function contact(a, z, closed, h) { g.line([[X(a), h], closed ? [X(z), h] : [X(z) - 3, h - 13]], { color: closed ? C.green : C.ink, width: 2.4 }); [a, z].forEach(function (f) { c.beginPath(); c.arc(X(f), h, 2.6, 0, 7); c.fillStyle = C.ink; c.fill(); }); }
    function box(a, z, h, name, below, color) {
      c.fillStyle = C.card; c.strokeStyle = color || C.ink; c.lineWidth = 1.6; c.fillRect(X(a), y - h / 2, X(z) - X(a), h); c.strokeRect(X(a), y - h / 2, X(z) - X(a), h);
      g.text(name, X((a + z) / 2), y + 4, { align: "center", size: size }); if (below) g.text(below, X((a + z) / 2), y + h / 2 + 15, { align: "center", size: size, color: color || C.muted });
    }
    g.text("At " + s.t.toFixed(1) + " s", b.x, b.y + 11, { bold: true });
    wire(0, 0.05, C.ink); contact(0.05, 0.11, s.on, y); g.text(s.on ? "on" : "off", X(0.08), y + 37, { align: "center", size: size, color: live });
    wire(0.11, 0.16);
    if (p.resistor) {
      g.line([[X(0.16), y], [X(0.16), y - 26], [X(0.18), y - 26]], { width: 1.6 }); g.line([[X(0.24), y - 26], [X(0.26), y - 26], [X(0.26), y]], { width: 1.6 });
      contact(0.18, 0.24, !!s.on && !s.limited, y - 26);
      wire(0.16, 0.26); c.fillStyle = C.card; c.strokeStyle = s.limited ? C.red : C.ink; c.fillRect(X(0.18), y - 7, X(0.24) - X(0.18), 14); c.strokeRect(X(0.18), y - 7, X(0.24) - X(0.18), 14);
      g.text(s.limited ? "limiting" : s.on ? "bypassed" : "", X(0.21), y + 37, { align: "center", size: size, color: s.limited ? C.red : C.muted });
    } else wire(0.16, 0.26);
    wire(0.26, 0.32); box(0.32, 0.48, 44, "Supply", s.v.toFixed(0) + " V rails", s.v > 1 ? C.red : null);
    wire(0.48, 0.55); box(0.55, 0.7, 44, small ? "Amp" : "Amplifier", s.out === null ? "no control" : s.out < 1e-3 ? "output 0" : "off by " + eng(s.out, "V", 2), s.out === null ? C.muted : C.blue);
    wire(0.7, 0.77); contact(0.77, 0.84, s.closed, y); g.text(s.closed ? "closed" : "open", X(0.805), y + 37, { align: "center", size: size, color: s.closed ? C.green : C.muted });
    wire(0.84, 0.9);
    var a = X(0.9), z = X(0.93), e = X(0.98);
    c.beginPath(); c.moveTo(a, y - 9); c.lineTo(z, y - 9); c.lineTo(e, y - 22); c.lineTo(e, y + 22); c.lineTo(z, y + 9); c.lineTo(a, y + 9); c.closePath();
    c.fillStyle = sound ? C.red : C.card; c.strokeStyle = sound ? C.red : C.ink; c.lineWidth = 1.6; c.fill(); c.stroke();
    g.text(sound ? "at risk" : s.closed ? "playing" : "safe", X(0.94), y + 37, { align: "center", size: size, color: sound ? C.red : C.muted });
  }

  // --- The whole nine seconds -----------------------------------------------------------------
  function timeline(g, b, r, phase) {
    var C = g.c, c = g.ctx, left = b.x + 48, w = b.w - 52, X = function (t) { return left + w * t / T; };
    var h1 = (b.h - 116) * 0.55, h2 = (b.h - 116) * 0.45, y1 = b.y + 48, y2 = y1 + h1 + 22, y3 = y2 + h2 + 14, bottom = y3 + 14;
    var most = r.rows.reduce(function (m, s) { return Math.max(m, s.out || 0); }, 0), hi = most > 1 ? 3 : 1;
    g.text("The whole sequence", b.x, b.y + 11, { bold: true });
    // Shaded: the loudspeaker is connected to an output that is off or out of control
    spans(function (s) { return s.closed && (s.out === null || s.out > AUDIBLE); }, function (a, z) { c.globalAlpha = 0.25; c.fillStyle = C.red; c.fillRect(X(a), y1, Math.max(3, X(z) - X(a)), bottom - y1); c.globalAlpha = 1; });
    bar("Mains", b.y + 22, C.muted, function (s) { return s.on; }); bar("Relay", y3, C.green, function (s) { return s.closed; });
    [0, 25, 50].forEach(function (v) { level(y1 + h1 * (1 - v / 50), v + " V"); });
    var wake = y1 + h1 * (1 - M.WAKE / 50); g.line([[left, wake], [left + w, wake]], { color: C.muted, width: 1, dash: [4, 4] });
    g.text("below this, no control", X(1.2), wake - 4, { size: 10.5, color: C.muted });
    g.text("Rails", left + 4, y1 + 11, { size: 11, color: C.red });
    g.line(r.rows.map(function (s) { return [X(s.t), y1 + h1 * (1 - s.v / 50)]; }), { color: C.red, width: 2 });
    [0, hi].forEach(function (v) { level(y2 + h2 * (1 - v / hi), v + " V"); });
    g.text("Output, before the relay", X(0.9), y2 + 13, { size: 11, color: C.blue });
    spans(function (s) { return s.out === null && s.v > 0.5; }, function (a, z) {
      c.save(); c.beginPath(); c.rect(X(a), y2, X(z) - X(a), h2); c.clip();
      for (var x = X(a) - h2; x < X(z); x += 7) g.line([[x, y2 + h2], [x + h2, y2]], { color: C.muted, width: 0.8 });
      c.restore(); if (X(z) - X(a) > 70) { c.fillStyle = C.card; c.fillRect(X((a + z) / 2) - 33, y2 + h2 / 2 - 9, 66, 16); g.text("anywhere", X((a + z) / 2), y2 + h2 / 2 + 3, { size: 11, align: "center", color: C.muted }); }
    });
    spans(function (s) { return s.out !== null; }, function (a, z) {
      g.line(r.rows.filter(function (s) { return s.t >= a && s.t < z; }).map(function (s) { return [X(s.t), y2 + h2 * (1 - s.out / hi)]; }), { color: C.blue, width: 2 });
    });
    for (var t = 0; t <= T; t++) g.text(t + (t === T ? " s" : ""), X(t), bottom + 15, { size: 10.5, align: t === T ? "right" : "center", color: C.muted });
    g.line([[X(phase * T), b.y + 20], [X(phase * T), bottom]], { color: C.ink, width: 1, dash: [3, 3] });

    function level(y, name) { g.line([[left, y], [left + w, y]], { color: C.grid, width: 1 }); g.text(name, left - 5, y + 4, { size: 10.5, align: "right", color: C.muted }); }
    function spans(test, each) {
      for (var k = 0, a = -1; k <= r.rows.length; k++) {
        var yes = k < r.rows.length && test(r.rows[k]);
        if (yes && a < 0) a = r.rows[k].t;
        if (!yes && a >= 0) { each(a, k < r.rows.length ? r.rows[k].t : T); a = -1; }
      }
    }
    function bar(name, y, color, test) {
      g.text(name, left - 5, y + 11, { size: 11, align: "right", color: C.muted });
      c.strokeStyle = C.grid; c.lineWidth = 1; c.strokeRect(left, y, w, 14);
      spans(test, function (a, z) { c.fillStyle = color; c.globalAlpha = 0.65; c.fillRect(X(a), y, X(z) - X(a), 14); c.globalAlpha = 1; });
    }
  }

  // --- The first fraction of a second -------------------------------------------------------
  function zoomed(g, b, r, p, o) {
    var C = g.c, left = b.x + 36, w = b.w - 40, top = b.y + 22, h = b.h - 40, X = function (t) { return left + w * t / r.zoom; }, Y = function (v) { return top + h * (1 - v / o.hi); };
    g.text(o.title, b.x, b.y + 11, { bold: true });
    o.marks.forEach(function (v) { g.line([[left, Y(v)], [left + w, Y(v)]], { color: C.grid, width: 1 }); g.text(v + " " + o.unit, left - 4, Y(v) + 4, { size: 10.5, align: "right", color: C.muted }); });
    [0, 0.5, 1].forEach(function (f) { g.text(Math.round(1000 * r.zoom * f) + (f === 1 ? " ms" : ""), X(f * r.zoom), top + h + 14, { size: 10.5, align: f === 1 ? "right" : "center", color: C.muted }); });
    if (p.resistor && !p.stuck && p.bypass < r.zoom) { g.line([[X(p.bypass), top], [X(p.bypass), top + h]], { color: C.green, width: 1.2, dash: [4, 3] }); g.text("bypass", X(p.bypass) + 4, top + (o.col === 1 ? h - 6 : 10), { size: 10.5, color: C.green }); }
    g.line(r.fine.map(function (q) { return [X(q[0]), Y(Math.min(o.hi, q[o.col]))]; }), { color: o.color, width: o.col === 1 ? 2.2 : 1.4 });
    if (o.now < r.zoom) g.line([[X(o.now), top], [X(o.now), top + h]], { color: C.ink, width: 1, dash: [3, 3] });
  }
})();

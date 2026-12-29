// Lab: a Class D output stage, for "Class D" and "Class D Subsystems".
// Audio and switching differ in time by up to 20,000. The upper graph plays one cycle of audio. The
// magnifier stops at SWEEPS moments in it, and plays two switching cycles from each in slow motion.
(function () {
  "use strict";
  var M = window.AmpModels.switching, eng = window.AmpLab.eng, SWEEPS = 12, SPAN = 2, FINE = 480, WIDE = 900;
  var RES = [0, 1e-3, 4.7e-3, 10e-3], kept = {};
  function setup(c) { return Object.assign({ peak: 20, f0: 1000, fsw: 400, dead: 20, load: 8, res: 0 }, c); }
  function classB(v, load) { return 2 * 45 * v / Math.PI / load - v * v / 2 / load; }

  window.AmpLab.register("class-d", {
    seconds: 36,
    controls: [
      { id: "peak", type: "range", label: "Output wanted", min: 0, max: 40, step: 0.5, value: 20, format: function (v, p) { return v + " V peak, " + (v ? eng(v * v / 2 / p.load, "W", 2) : "silence"); } },
      { id: "f0", type: "select", label: "Audio", value: 1000, options: [[20, "20 Hz"], [100, "100 Hz"], [1000, "1 kHz"], [10000, "10 kHz"], [20000, "20 kHz"]] },
      { id: "fsw", type: "select", label: "Switching", value: 400, options: [[200, "200 kHz"], [400, "400 kHz"], [600, "600 kHz"], [800, "800 kHz"]] },
      { id: "dead", type: "range", label: "Dead time", min: 0, max: 40, step: 5, value: 20, format: function (v) { return v + " ns"; } },
      { id: "load", type: "select", label: "Loudspeaker", value: 8, options: [[4, "4 Ω"], [8, "8 Ω"], [16, "16 Ω"]] },
      { id: "res", type: "select", label: "Reservoir on each rail", value: 0, options: [[0, "Ideal, rails never move"], [1, "1,000 µF"], [2, "4,700 µF"], [3, "10,000 µF"]] },
    ],
    presets: [
      { id: "quiet", label: "Silence", set: setup({ peak: 0 }) },
      { id: "tone", label: "A 1 kHz tone", set: setup() },
      { id: "coarse", label: "Few pulses", set: setup({ peak: 30, f0: 20000, fsw: 200 }) },
      { id: "dead", label: "Long dead time", set: setup({ peak: 7, dead: 40 }) },
      { id: "pump", label: "Supply pumping", set: setup({ peak: 28.5, f0: 20, res: 1 }) },
    ],
    readouts: [
      { id: "power", label: "Power delivered" }, { id: "thd", label: "Distortion, no feedback", hint: "First 19 harmonics, up to 20 kHz, at the switching node" },
      { id: "level", label: "Level at the loudspeaker", hint: "Compared with what was asked for" }, { id: "left", label: "Switching left in the output", hint: "RMS voltage after the filter" },
      { id: "heat", label: "Heat in the stage", hint: "From the chapter's formula, with its assumed MOSFETs" }, { id: "rail", label: "Highest rail" },
    ],
    height: function (w) { return w < 560 ? 1010 : 540; },

    compute: function (p) {
      var c = { peak: p.peak, f0: p.f0, fsw: p.fsw * 1e3, dead: p.dead * 1e-9, load: p.load, res: RES[p.res], extra: 4 }, r = { sim: M.run(c), c: c, windows: [], wide: [] };
      var s = r.sim, go = M.mover(p.load), top = Math.min(19, Math.floor(20e3 / p.f0)), T = s.T;
      r.h = M.harmonics(s, p.f0, top); r.thd = top > 1 ? M.thd(r.h) : null;
      r.fund = r.h[0] * M.gain(p.f0, p.load);
      if (p.f0 <= 1000) r.left = M.residue(s);
      r.top = 45; s.rows.forEach(function (q) { r.top = Math.max(r.top, q.high, q.low); });
      for (var k = 0, n = 0; k < WIDE; k++) {              // one audio cycle
        var t = k / WIDE / p.f0, q; n = seek(s, t, n); q = s.rows[n];
        r.wide.push([k / WIDE, M.at(s, n, t, go).v, q.high, q.low]);
      }
      for (k = 0; k < SWEEPS; k++) r.windows.push(look(s, Math.floor((k + 0.25) / SWEEPS * s.cycles), go));
      r.curve = curve(p);
      return r;
    },
    read: function (r, p) {
      var got = r.fund, db = 20 * Math.log10(got / p.peak), off = !p.peak;
      return {
        power: off ? "none" : eng(got * got / 2 / p.load, "W"), level: off ? "—" : (Math.abs(db) < 0.05 ? "as asked" : (db < 0 ? "−" : "+") + Math.abs(db).toFixed(1) + " dB"),
        thd: off ? "—" : r.thd === null || p.f0 > 6e3 ? "harmonics are above 20 kHz" : r.thd < 5e-5 ? "none" : (100 * r.thd).toPrecision(2) + "%",
        left: r.left === undefined ? "see the graph" : eng(r.left, "V", 2) + " RMS",
        heat: eng(M.heat(p.peak, p.load, p.fsw * 1e3), "W", 2) + (off ? "" : ", Class B " + eng(classB(p.peak, p.load), "W", 2)),
        rail: r.top.toFixed(1) + " V" + (r.top > 45.5 ? ", pumped up" : ""),
      };
    },
    describe: function (r, p) { return "One cycle of audio at the output of a Class D stage, above a magnified view of two switching cycles: the audio against a triangle wave, the switching node, and the inductor current. Beside them, the two switches and the path of the current."; },

    draw: function (g, r, phase, p) {
      var narrow = g.w < 560, wide = narrow ? g.w : g.w * 0.6, s = phase * SWEEPS, n = Math.min(SWEEPS - 1, Math.floor(s)), win = r.windows[n], k = Math.min(FINE - 1, Math.floor((s - n) * FINE));
      audio(g, { x: 0, y: 0, w: wide, h: 170 }, r, win, p);
      magnifier(g, { x: 0, y: 186, w: wide, h: narrow ? 340 : g.h - 186 }, r, win, k, p);
      var x = narrow ? 0 : wide + 26, y = narrow ? 542 : 0;
      stage(g, { x: x, y: y, w: g.w - x, h: 290 }, r, win.pts[k], p);
      graph(g, { x: x, y: y + 306, w: g.w - x, h: narrow ? 160 : g.h - 306 }, r, p);
    },
  });

  function seek(s, t, from) { var n = from; while (n + 1 < s.rows.length && s.rows[n + 1].rise <= t) n++; return n; }

  // Two switching cycles, from one peak of the triangle.
  function look(s, cycle, go) {
    var t0 = cycle * s.T, w = { t0: t0, pts: [], dead: [], i0: Infinity, i1: -Infinity }, n = 0, upper = 0, lower = 0, last = null;
    for (var k = 0; k <= FINE; k++) {
      var t = t0 + k / FINE * SPAN * s.T; n = seek(s, t, n);
      var q = M.at(s, n, t, go); q.high = s.rows[n].high; q.low = s.rows[n].low;
      if (last) { var mid = (q.i + last.i) / 2; if (q.node > 0) upper += mid; else lower += mid; }
      q.upper = upper / FINE * SPAN * s.T; q.lower = lower / FINE * SPAN * s.T;       // coulombs
      w.i0 = Math.min(w.i0, q.i); w.i1 = Math.max(w.i1, q.i); w.pts.push(last = q);
    }
    s.rows.forEach(function (q) { [q.rise, q.fall].forEach(function (a) { var f = (a - t0) / s.T / SPAN; if (f > -0.05 && f < 1) w.dead.push(f); }); });
    return w;
  }

  // Distortion against power at 1 kHz, for this dead time, clock, and load.
  function curve(p) {
    var key = [p.dead, p.fsw, p.load].join();
    if (!kept[key]) {
      kept[key] = [];
      for (var k = 0; k <= 26; k++) {
        var v = 1.5 * Math.pow(40 / 1.5, k / 26);
        kept[key].push([v * v / 2 / p.load, 100 * M.thd(M.harmonics(M.run({ peak: v, f0: 1000, fsw: p.fsw * 1e3, dead: p.dead * 1e-9, load: p.load }), 1000, 19))]);
      }
    }
    return kept[key];
  }

  // --- One cycle of audio, with the magnifier's place marked ----------------------------------
  function audio(g, b, r, win, p) {
    var C = g.c, c = g.ctx, left = b.x + 40, w = b.w - 42, top = b.y + 22, h = b.h - 40, max = Math.max(50, r.top * 1.06);
    var X = function (f) { return left + w * f; }, Y = function (v) { return top + h * (1 - v / max) / 2; }, few = r.sim.cycles <= 40;
    g.text("One cycle of audio", b.x, b.y + 11, { bold: true });
    g.text(r.sim.cycles.toLocaleString("en-US") + " pulses" + (few ? "" : ", too many to draw"), b.x + b.w, b.y + 11, { size: 11, align: "right", color: C.muted });
    c.fillStyle = C.red; c.globalAlpha = few ? 0.16 : 0.09; c.beginPath();
    if (few) r.sim.rows.forEach(function (q) { var a = Math.max(0, q.up * p.f0), z = Math.min(1, q.down * p.f0); if (z > a) c.rect(X(a), Y(q.high), w * (z - a), Y(-q.low) - Y(q.high)); });
    else { r.wide.forEach(function (q) { c.lineTo(X(q[0]), Y(q[2])); }); r.wide.slice().reverse().forEach(function (q) { c.lineTo(X(q[0]), Y(-q[3])); }); }
    c.fill(); c.globalAlpha = 1;
    [45, 0, -45].forEach(function (v) { g.line([[left, Y(v)], [left + w, Y(v)]], { color: C.grid, width: 1 }); g.text((v < 0 ? "−" : "") + Math.abs(v) + (v ? " V" : ""), left - 5, Y(v) + 4, { size: 10.5, align: "right", color: C.muted }); });
    g.line(r.wide.map(function (q) { return [X(q[0]), Y(q[2])]; }), { color: C.red, width: 1.4 }); g.line(r.wide.map(function (q) { return [X(q[0]), Y(-q[3])]; }), { color: C.red, width: 1.4 });
    var want = []; for (var k = 0; k <= 200; k++) want.push([X(k / 200), Y(p.peak * Math.sin(Math.PI * k / 100))]);
    g.line(r.wide.map(function (q) { return [X(q[0]), Y(q[1])]; }), { color: C.blue, width: 2 });
    g.line(want, { color: C.ink, width: 1, dash: [4, 4] });
    var at = X(win.t0 * p.f0), size = Math.max(5, w * SPAN * r.sim.T * p.f0);
    c.strokeStyle = C.green; c.lineWidth = 2; c.strokeRect(at - (size === 5 ? 2.5 : 0), top - 3, size, h + 6);
    g.text("magnified below", Math.min(Math.max(at, left + 48), left + w - 48), top + h + 15, { size: 11, align: "center", color: C.green });
  }

  // --- Two switching cycles --------------------------------------------------------------------
  function magnifier(g, b, r, win, k, p) {
    var C = g.c, c = g.ctx, left = b.x + 40, w = b.w - 42, X = function (f) { return left + w * f; }, s = r.sim, room = b.h - 103, h1 = room * 0.3, h2 = room * 0.33, h3 = room * 0.37;
    var y1 = b.y + 38, y2 = y1 + h1 + 22, y3 = y2 + h2 + 22, end = y3 + h3, pts = win.pts, max = Math.max(50, r.top * 1.06);
    g.text("Magnified: two switching cycles, " + eng(SPAN * s.T, "s", 2), b.x, b.y + 11, { bold: true });
    c.fillStyle = C.muted; c.globalAlpha = 0.3;
    win.dead.forEach(function (f) { var a = Math.max(0, f), z = Math.min(1, f + p.dead * 1e-9 / s.T / SPAN); if (z > a) c.fillRect(X(a), y1, w * (z - a), end - y1); });
    c.globalAlpha = 1;
    function caption(y, name, color, note) { g.text(name, left, y - 5, { size: 11, color: color }); if (note) g.text(note, left + w, y - 5, { size: 11, align: "right", color: C.muted }); }
    function level(y, name, strong) { g.line([[left, y], [left + w, y]], { color: strong ? C.muted : C.grid, width: 1 }); g.text(name, left - 5, y + 4, { size: 10.5, align: "right", color: C.muted }); }
    // The comparator
    var Y1 = function (v) { return y1 + h1 * (1 - v / 45) / 2; }, wave = [], tri = [];
    caption(y1, "Audio against the triangle", C.blue, p.dead ? "shaded: dead time" : "no dead time: real switches would collide");
    [0, 1, 2, 3, 4].forEach(function (n) { tri.push([X(n / 4), Y1(n % 2 ? -45 : 45)]); });
    for (var n = 0; n <= 40; n++) wave.push([X(n / 40), Y1(p.peak * Math.sin(2 * Math.PI * p.f0 * (win.t0 + n / 40 * SPAN * s.T)))]);
    level(Y1(0), "0"); g.line(tri, { color: C.muted, width: 1.4 }); g.line(wave, { color: C.blue, width: 2 });
    // The switching node
    var Y2 = function (v) { return y2 + h2 * (1 - v / max) / 2; }, high = 0;
    pts.forEach(function (q, j) { if (j < FINE && q.node > 0) high += 100 / FINE; });
    caption(y2, "Switching node", C.red, "high for " + high.toFixed(0) + "%");
    level(Y2(45), "45 V"); level(Y2(0), "0"); level(Y2(-45), "−45 V");
    g.line(pts.map(function (q, j) { return [X(j / FINE), Y2(q.node)]; }), { color: C.red, width: 2 });
    // The inductor
    var lo = Math.min(0, win.i0), hi = Math.max(0, win.i1), pad = (hi - lo) * 0.12, Y3 = function (v) { return y3 + h3 * (hi + pad - v) / (hi - lo + 2 * pad); };
    caption(y3, "Current in the inductor", C.green, win.i0 < 0 && win.i1 > 0 ? "reverses in every cycle" : win.i0 >= 0 ? "always out to the load" : "always in from the load");
    level(Y3(0), "0", true); if (win.i1 > (hi - lo) * 0.2) level(Y3(win.i1), eng(win.i1, "A", 2)); if (win.i0 < -(hi - lo) * 0.2) level(Y3(win.i0), eng(win.i0, "A", 2));
    g.line(pts.map(function (q, j) { return [X(j / FINE), Y3(q.v / p.load)]; }), { color: C.blue, width: 1.4, dash: [4, 3] });
    g.line(pts.map(function (q, j) { return [X(j / FINE), Y3(q.i)]; }), { color: C.green, width: 2 });
    g.text("dashed: current in the loudspeaker", left + w, end + 15, { size: 11, align: "right", color: C.blue });
    g.line([[X(k / FINE), y1], [X(k / FINE), end]], { color: C.ink, width: 1, dash: [3, 3] });
  }

  // --- The switches, and the way the current goes -----------------------------------------------
  function stage(g, b, r, q, p) {
    var C = g.c, c = g.ctx, x = b.x + b.w * 0.3, right = b.x + b.w - 34, y = b.y + 150, top = b.y + 48, low = b.y + 252, scale = 90 / (r.sim.T * Math.max(1, p.peak / p.load));
    var high = q.node > 0, out = q.i >= 0, way = high ? C.red : C.green, coil = b.x + b.w * 0.48;
    g.text("Output stage, in slow motion", b.x, b.y + 11, { bold: true });
    function wire(pts) { g.line(pts, { color: C.muted, width: 1.5 }); }
    wire([[x, top], [x, low]]); wire([[x, y], [coil, y]]); wire([[coil + 48, y], [right, y], [right, y + 62]]); wire([[coil + 66, y], [coil + 66, y + 62]]);
    [[x, top, "+" + q.high.toFixed(0) + " V"], [x, low, "−" + q.low.toFixed(0) + " V"]].forEach(function (d) { g.line([[d[0] - 16, d[1]], [d[0] + 16, d[1]]], { color: C.red, width: 2.4 }); g.text(d[2], d[0] + 22, d[1] + 4, { size: 11.5, color: C.red }); });
    sw((top + y) / 2, "Upper", q.on === "upper", !q.on && high); sw((y + low) / 2, "Lower", q.on === "lower", !q.on && !high);
    function sw(at, name, on, diode) {
      c.fillStyle = C.card; c.fillRect(x - 3, at - 17, 6, 34);
      g.line([[x, at + 15], on ? [x, at - 15] : [x - 13, at - 11]], { color: on ? way : C.ink, width: 2.6 });
      [at + 15, at - 15].forEach(function (yy) { c.beginPath(); c.arc(x, yy, 2.8, 0, 7); c.fillStyle = C.ink; c.fill(); });
      g.text(name, x - 22, at - 4, { size: 12, align: "right", bold: on }); g.text(on ? "on" : "off", x - 22, at + 11, { size: 11, align: "right", color: on ? way : C.muted });
      var d = x + 22;                                  // the body diode, beside the switch
      g.line([[x, at + 22], [d, at + 22], [d, at - 22], [x, at - 22]], { color: diode ? way : C.muted, width: diode ? 2 : 1 });
      c.beginPath(); c.moveTo(d - 6, at + 6); c.lineTo(d + 6, at + 6); c.lineTo(d, at - 5); c.closePath(); c.fillStyle = diode ? way : C.card; c.strokeStyle = diode ? way : C.muted; c.lineWidth = 1.2; c.fill(); c.stroke();
      g.line([[d - 6, at - 5], [d + 6, at - 5]], { color: diode ? way : C.muted, width: 1.4 });
    }
    // Coil, capacitor, loudspeaker
    c.beginPath(); for (var n = 0; n < 4; n++) c.arc(coil + 6 + 12 * n, y, 6, Math.PI, 0); c.strokeStyle = C.ink; c.lineWidth = 1.8; c.stroke();
    g.text("45 µH", coil + 24, y - 14, { size: 11, align: "center", color: C.muted });
    c.fillStyle = C.card; c.fillRect(coil + 54, y + 27, 24, 7); g.line([[coil + 55, y + 27], [coil + 77, y + 27]], { width: 1.8 }); g.line([[coil + 55, y + 34], [coil + 77, y + 34]], { width: 1.8 });
    [coil + 66, right].forEach(function (a) { g.line([[a - 10, y + 62], [a + 10, y + 62]], { width: 1.8 }); g.line([[a - 5, y + 66], [a + 5, y + 66]], { width: 1.8 }); });
    c.fillStyle = C.card; c.strokeStyle = C.ink; c.lineWidth = 1.6; c.fillRect(right - 9, y + 13, 18, 34); c.strokeRect(right - 9, y + 13, 18, 34);
    g.text(p.load + " Ω", right, y - 14, { size: 11, align: "center", color: C.muted });
    // Charge on the move: only in the path that carries it now
    var from = high ? top : low;
    g.flow([[x, from], [x, y]], high ? q.upper * scale : q.lower * scale, { color: way }); g.flow([[x, y], [coil, y]], (q.upper + q.lower) * scale, { color: way });
    g.text(q.on ? (q.on === "upper" ? "Upper" : "Lower") + " switch on" : "Dead time: a diode carries it", b.x, b.y + 282, { size: 12, bold: true });
    g.text(eng(Math.abs(q.i), "A", 2, 1e-3) + (out ? " out" : " in") + (high === out ? "" : high ? ", back into the + rail" : ", back into the − rail"), b.x + b.w, b.y + 30, { size: 11.5, align: "right", color: way });
  }

  // --- Distortion against power ------------------------------------------------------------------
  function graph(g, b, r, p) {
    var C = g.c, left = b.x + 36, w = b.w - 40, top = b.y + 24, h = b.h - 58, lo = Math.log10(0.1), hi = Math.log10(200);
    var most = r.curve.reduce(function (m, q) { return Math.max(m, q[1]); }, 0), max = [2, 5, 10, 20, 40].filter(function (v) { return v >= most; })[0] || 80;
    var X = function (v) { return left + w * Math.max(0, Math.log10(v) - lo) / (hi - lo); }, Y = function (v) { return top + h * (1 - Math.min(1, v / max)); };
    g.text("Distortion at 1 kHz", b.x, b.y + 11, { bold: true }); g.text("ideal rails, no feedback", b.x + b.w, b.y + 11, { size: 11, align: "right", color: C.muted });
    [0, max / 2, max].forEach(function (v) { g.line([[left, Y(v)], [left + w, Y(v)]], { color: C.grid, width: 1 }); g.text(v + "%", left - 5, Y(v) + 4, { size: 10.5, align: "right", color: C.muted }); });
    [0.1, 1, 10, 100].forEach(function (v) { g.text(v + (v === 100 ? " W" : ""), X(v), top + h + 14, { size: 10.5, align: "center", color: C.muted }); });
    g.text("Power in the load", left + w, top + h + 30, { size: 11, align: "right", color: C.muted });
    g.line(r.curve.map(function (q) { return [X(q[0]), Y(q[1])]; }), { color: C.red, width: 2 });
    if (p.f0 === 1000 && p.peak >= 1.5) { g.ctx.beginPath(); g.ctx.arc(X(p.peak * p.peak / 2 / p.load), Y(100 * r.thd), 5, 0, 7); g.ctx.fillStyle = C.red; g.ctx.fill(); }
  }
})();

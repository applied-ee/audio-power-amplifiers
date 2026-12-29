// Lab: loop stability, with the compensation capacitor, the output network, and the load, for
// "Frequency Compensation" and "Output Networks".
(function () {
  "use strict";
  var M = window.AmpModels.loop, eng = window.AmpLab.eng;
  var COMP = ["miller", "two", "none"], NETS = ["none", "zobel", "bare", "full", "marantz", "onkyo", "carver"];
  var F0 = 1e3, F1 = 2e7, POINTS = 260, STEPS = 420, NO_CAP = -9.02;
  var db = function (t) { return 20 * Math.log10(Math.hypot(t[0], t[1])); };
  var minus = function (s) { return String(s).replace("-", "−"); };
  var log = Math.log10;
  // Capacitors as the book writes them: 0.47 µF, not 470 nF.
  var farads = function (c) { return c < 0.95e-8 ? eng(c, "F", 2) : +(c * 1e6).toPrecision(2) + " µF"; };

  function calculate(p) {
    var net = M.NETWORKS[NETS[p.net]], o = Object.assign({}, net, { comp: COMP[p.comp], cc: Math.pow(10, p.cc) * 1e-12, pole: Math.pow(10, p.pole) * 1e6, r: p.r, c: p.c < NO_CAP ? 0 : Math.pow(10, p.c) });
    var m = M.build(o), sol = M.solve(m), r = { o: o, m: m, sol: sol, edge: M.margin(m), gain: [], phase: [], us: [] }, prev = null, turn = 0;
    for (var k = 0; k <= POINTS; k++) {
      var t = M.gain(m, F0 * Math.pow(F1 / F0, k / POINTS)), q = [t[0], t[1]];
      if (prev) { var d = prev[0] * prev[0] + prev[1] * prev[1]; q = [(t[0] * prev[0] + t[1] * prev[1]) / d, (t[1] * prev[0] - t[0] * prev[1]) / d]; }
      turn += Math.atan2(q[1], q[0]) * 180 / Math.PI; prev = t;
      r.gain.push(db(t)); r.phase.push(180 + turn);
    }
    for (k = 0; k <= STEPS; k++) r.us.push(p.span * k / STEPS);
    r.amp = M.step(sol, "amp", r.us); r.load = M.step(sol, "load", r.us);
    var fine = []; for (k = 1; k <= 1200; k++) fine.push(0.05 * k);      // 60 microseconds, whatever is drawn
    r.over = ["amp", "load"].map(function (w) { return 100 * (Math.max.apply(null, M.step(sol, w, fine)) - 1); });
    r.at20k = db(M.gain(m, 2e4));
    return r;
  }
  function start() { return { comp: 0, cc: log(89), pole: log(2), net: 3, r: 8, c: -9.1, span: 6 }; }
  var before = null;                                  // the design in the book, for comparison
  var percent = function (r, k) { return r.sol.growing ? "grows without end" : r.over[k] < 0.5 ? "none" : r.over[k].toFixed(0) + "%"; };

  window.AmpLab.register("loop", {
    transport: false,
    controls: [
      { id: "comp", type: "select", label: "Compensation", value: 0, options: [[0, "Miller"], [1, "Two-pole"], [2, "None"]] },
      { id: "cc", type: "range", label: "Miller capacitor", min: log(5), max: log(330), step: 0.001, value: log(89), format: function (v, p) { return p.comp === 2 ? "not fitted" : Math.pow(10, v).toFixed(v < 1 ? 1 : 0) + " pF"; } },
      { id: "pole", type: "range", label: "Output stage speed", min: log(0.4), max: log(6), step: 0.001, value: log(2), format: function (v) { return Math.pow(10, v).toFixed(1) + " MHz"; } },
      { id: "net", type: "select", label: "Output network", value: 3, options: [[0, "None"], [1, "Zobel only"], [2, "Zobel and coil, no resistor"], [3, "Complete: Zobel, coil, 10 Ω"], [4, "The Marantz's parts"], [5, "The Onkyo's parts"], [6, "The Carver's parts"]] },
      { id: "r", type: "select", label: "Load", value: 8, options: [[8, "8 Ω"], [4, "4 Ω"], [2, "2 Ω"], [0, "No resistor"]] },
      { id: "c", type: "range", label: "Load capacitor", min: -9.1, max: -5, step: 0.01, value: -9.1, format: function (v) { return v < NO_CAP ? "none" : farads(Math.pow(10, v)); } },
      { id: "span", type: "select", label: "Time shown", value: 6, options: [[2, "2 µs"], [6, "6 µs"], [30, "30 µs"], [60, "60 µs"]] },
    ],
    presets: [
      { id: "book", label: "The book's design", set: Object.assign(start(), { span: 6 }) },
      { id: "raw", label: "No compensation", set: Object.assign(start(), { comp: 2, span: 2 }) },
      { id: "small", label: "Capacitor too small", set: Object.assign(start(), { cc: log(10) }) },
      { id: "cable", label: "No network, 0.47 µF", set: Object.assign(start(), { net: 0, c: log(0.47e-6), span: 30 }) },
      { id: "saved", label: "Complete network, 0.47 µF", set: Object.assign(start(), { c: log(0.47e-6), span: 30 }) },
    ],
    readouts: [
      { id: "verdict", label: "The loop is", hint: "From the roots of the closed loop, not from the margin" },
      { id: "margin", label: "Phase margin", hint: "The smallest, if the loop gain passes 1 more than once" },
      { id: "cross", label: "At a frequency of" },
      { id: "help", label: "Correction left at 20 kHz", hint: "Loop gain at 20 kHz: how much feedback there is to reduce distortion" },
      { id: "amp", label: "Overshoot at the amplifier" }, { id: "load", label: "Overshoot at the loudspeaker" },
    ],
    height: function (w) { return w < 560 ? 872 : 500; },
    compute: function (p) { before = before || calculate(start()); return calculate(p); },
    read: function (r) {
      var g = r.sol.growing;
      return {
        verdict: g ? "OSCILLATING, " + eng(g.hz, "Hz") : r.edge.margin < 30 || r.over[0] > 40 ? "stable, but only just" : "stable",
        margin: r.edge.margin < -5 && !g ? "does not apply here" : r.edge.margin < 0 && !g ? "about 0°" : minus(r.edge.margin.toFixed(0)) + "°", cross: eng(r.edge.at, "Hz"), help: r.at20k.toFixed(0) + " dB",
        amp: percent(r, 0), load: percent(r, 1),
      };
    },
    describe: function (r) {
      return "Loop gain and phase against frequency, and the response to a small step. The loop " + (r.sol.growing ? "oscillates at " + eng(r.sol.growing.hz, "hertz") : "is stable") +
        (r.edge.margin < -5 && !r.sol.growing ? "." : ", with a phase margin of " + r.edge.margin.toFixed(0) + " degrees.");
    },

    draw: function (g, r, phase, p) {
      var narrow = g.w < 560, C = g.c, w = narrow ? g.w : g.w * 0.5 - 12, x = narrow ? 0 : g.w * 0.5 + 12, trace = r.sol.growing ? C.red : C.blue, base = before;
      var f = function (k) { return k / POINTS; };
      var hz = [[1e3, "1 kHz"], [1e4, "10 kHz"], [1e5, "100 kHz"], [1e6, "1 MHz"], [1e7, "10 MHz"]].map(function (t) { return [log(t[0] / F0) / log(F1 / F0), t[1]]; });
      var edge = log(r.edge.at / F0) / log(F1 / F0);
      var y = narrow ? 150 : 0;
      var a = panel(g, { x: 0, y: y, w: w, h: 236 }, { title: "Loop gain", lo: -40, hi: 80, rows: [-40, 0, 40, 80], unit: " dB", strong: 0, cols: hz });
      a.curve(base.gain, f, C.muted, [4, 4], 1.3); a.curve(r.gain, f, trace); a.dot(edge, 0, trace);
      var b = panel(g, { x: 0, y: y + 250, w: w, h: 236 }, { title: "Phase in hand", lo: -90, hi: 180, rows: [-90, 0, 90, 180], unit: "°", strong: 0, cols: hz });
      b.rise(edge, 0, r.edge.margin, trace);
      b.curve(base.phase, f, C.muted, [4, 4], 1.3); b.curve(r.phase, f, trace); b.dot(edge, r.edge.margin, trace);
      circuit(g, { x: x, y: 0, w: w, h: 140 }, r, p);
      var top = narrow ? 650 : 158, h = narrow ? 196 : 296, t = function (k) { return k / STEPS; };
      var cols = [0, 1, 2, 3].map(function (k) { return [k / 3, k ? +(p.span * k / 3).toFixed(1) + " µs" : "0"]; });
      var s = panel(g, { x: x, y: top, w: w, h: h }, { title: "Output after a small, sudden step", lo: -0.5, hi: 2.5, rows: [0, 1, 2], unit: "%", times: 100, strong: 1, cols: cols });
      if (base.span !== p.span) { var us = r.us; base.shown = M.step(base.sol, "amp", us); base.span = p.span; }
      s.curve(base.shown, t, C.muted, [4, 4], 1.3); if (r.o.coil) s.curve(r.load, t, C.green); s.curve(r.amp, t, trace);
      var key = (r.o.coil ? [["at the amplifier", trace], ["at the loudspeaker", C.green]] : [["at the output", trace]]).concat([["the book's design", C.muted, [4, 4]]]), kx = x + 34, ky = top + h - 6;
      key.forEach(function (q) {
        if (kx + 100 > x + w) { kx = x + 34; ky += 15; }
        g.line([[kx, ky - 4], [kx + 16, ky - 4]], { color: q[1], width: 2, dash: q[2] });
        g.text(q[0], kx + 20, ky, { size: 11 }); kx += 30 + g.ctx.measureText(q[0]).width;
      });
      if (r.sol.growing) {
        var twice = Math.LN2 / r.sol.growing.rate;
        var note = "Doubles every " + eng(twice, "s", 2);
        g.ctx.font = "600 12px Helvetica, Arial, sans-serif"; var wide = g.ctx.measureText(note).width + 14;
        g.ctx.fillStyle = C.card; g.ctx.fillRect(x + w - 2 - wide, top + 23, wide - 4, 21);
        g.text(note, x + w - 12, top + 38, { size: 12, bold: true, align: "right", color: C.red });
      }
    },
  });

  // One graph. Curves are lists of values; place(k) gives 0 to 1 across it.
  function panel(g, b, o) {
    var C = g.c, left = b.x + 38, top = b.y + 20, w = b.w - 42, h = b.h - 58, c = g.ctx;
    var X = function (u) { return left + w * u; }, Y = function (v) { return top + h * (o.hi - v) / (o.hi - o.lo); };
    g.text(o.title, b.x, b.y + 11, { bold: true });
    o.rows.forEach(function (v) {
      g.line([[left, Y(v)], [left + w, Y(v)]], { color: v === o.strong ? C.muted : C.grid, width: v === o.strong ? 1.4 : 1 });
      g.text(minus(v * (o.times || 1)) + o.unit, left - 4, Y(v) + 4, { size: 10.5, align: "right", color: C.muted });
    });
    o.cols.forEach(function (q, k) {
      g.line([[X(q[0]), top], [X(q[0]), top + h]], { color: C.grid, width: 1 });
      if (b.w > 330 || k % 2 === 0 || o.cols.length < 5) g.text(q[1], X(q[0]), top + h + 14, { size: 10.5, align: q[0] > 0.97 ? "right" : "center", color: C.muted });
    });
    function inside(draw) { c.save(); c.beginPath(); c.rect(left, top - 1, w, h + 2); c.clip(); draw(); c.restore(); }
    return {
      curve: function (v, place, color, dash, width) { inside(function () { g.line(v.map(function (q, k) { return [X(place(k)), Y(Math.max(o.lo - 9 * (o.hi - o.lo), Math.min(o.hi + 9 * (o.hi - o.lo), q)))]; }), { color: color, dash: dash, width: width || 2 }); }); },
      dot: function (u, v, color) { inside(function () { c.beginPath(); c.arc(X(u), Y(v), 4.5, 0, 7); c.fillStyle = color; c.fill(); }); },
      rise: function (u, from, to, color) { inside(function () { c.globalAlpha = 0.3; g.line([[X(u), Y(from)], [X(u), Y(to)]], { color: color, width: 6 }); c.globalAlpha = 1; }); },
    };
  }

  // What is fitted now. Parts that are not fitted are not drawn.
  function circuit(g, b, r, p) {
    var C = g.c, o = r.o, y = b.y + 44, low = b.y + 118, k = b.w / 400, X = function (v) { return b.x + v * k; }, c = g.ctx;
    var ink = { color: C.ink, width: 1.5 }, blue = { color: C.blue, width: 1.5 }, red = { color: C.red, width: 1.5 }, small = { size: 11, align: "center" };
    function wire(a, z, s) { g.line([a, z], s || ink); }
    function box(x, y0, y1, s) { g.line([[x - 5, y0], [x + 5, y0], [x + 5, y1], [x - 5, y1], [x - 5, y0]], s); }
    function ground(x) { [8, 5, 2].forEach(function (v, n) { wire([x - v, low + 3 * n], [x + v, low + 3 * n]); }); }
    function dot(x, y0) { c.beginPath(); c.arc(x, y0, 2.5, 0, 7); c.fillStyle = C.ink; c.fill(); }
    function capacitor(x, y0, y1, s) { var m = (y0 + y1) / 2; wire([x, y0], [x, m - 3], s); wire([x - 8, m - 3], [x + 8, m - 3], s); wire([x - 8, m + 3], [x + 8, m + 3], s); wire([x, m + 3], [x, y1], s); }
    function zobel(x) {
      dot(x, y); wire([x, y], [x, y + 10], blue); box(x, y + 10, y + 32, blue); capacitor(x, y + 32, low, blue); ground(x);
      g.text(o.zr + " Ω", x + 9, y + 25, { size: 11, color: C.blue }); g.text(farads(o.zc), x + 12, y + 57, { size: 11, color: C.blue });
    }
    // the amplifier, with its compensation around the VAS
    var t = [X(14), X(62), X(80), X(122)];
    g.line([[t[0], y - 20], [t[0], y + 20], [t[1], y], [t[0], y - 20]], ink); wire([t[1], y], [t[2], y]);
    g.line([[t[2], y - 14], [t[2], y + 14], [t[3], y + 14], [t[3], y - 14], [t[2], y - 14]], ink);
    g.text("gain", t[0] + 14 * k + 2, y + 4, { size: 10, align: "center" }); g.text("output", (t[2] + t[3]) / 2, y + 4, { size: 10, align: "center" });
    if (p.comp !== 2) {
      var m = X(40), v = y - 32; g.line([[t[0] + 9, y - 16], [t[0] + 9, v], [m - 3, v]], red); g.line([[m + 3, v], [t[1] + 6, v], [t[1] + 6, y]], red);
      wire([m - 3, v - 7], [m - 3, v + 7], red); wire([m + 3, v - 7], [m + 3, v + 7], red);
      g.text(p.comp === 1 ? "two-pole" : Math.pow(10, p.cc).toFixed(0) + " pF", t[1] + 12, v + 4, { size: 11, color: C.red });
    }
    wire([t[3], y], [X(345), y]);
    g.line([[X(140), y], [X(140), low + 4], [t[0] + 8, low + 4], [t[0] + 8, y + 17]], ink); dot(X(140), y); g.text("feedback", X(76), low - 2, small);
    if (o.zc) zobel(o.after ? X(275) : X(165));
    if (o.coil) {
      var a = X(214), z = X(254); c.fillStyle = C.card; c.fillRect(a, y - 2, z - a, 4);
      c.beginPath(); c.moveTo(a, y); for (var n = 0; n < 4; n++) c.arc(a + (z - a) * (n + 0.5) / 4, y, (z - a) / 8, Math.PI, 0); c.strokeStyle = C.green; c.lineWidth = 1.8; c.stroke();
      g.text(eng(o.coil, "H", 2), (a + z) / 2, y - 10, { size: 11, align: "center", color: C.green });
      if (o.rd) {
        var q = y + 20, s = { color: C.green, width: 1.5 }; g.line([[a - 4, y], [a - 4, q], [a + 6, q]], s); g.line([[z - 6, q], [z + 4, q], [z + 4, y]], s);
        g.line([[a + 6, q - 5], [z - 6, q - 5], [z - 6, q + 5], [a + 6, q + 5], [a + 6, q - 5]], s); g.text(o.rd + " Ω", (a + z) / 2, q + 18, { size: 11, align: "center", color: C.green });
      }
    }
    if (p.r) { var e = X(330); dot(e, y); wire([e, y], [e, y + 16]); box(e, y + 16, y + 48, ink); wire([e, y + 48], [e, low]); ground(e); g.text(p.r + " Ω", e - 9, y + 36, { size: 11, align: "right" }); }
    if (o.c) { var h = X(362); wire([X(345), y], [h, y]); capacitor(h, y, low, ink); ground(h); g.text(farads(o.c), h, y - 9, small); }
    if (!p.r && !o.c) g.text("nothing connected", X(345), y - 9, { size: 11, align: "center", color: C.muted });
  }
})();

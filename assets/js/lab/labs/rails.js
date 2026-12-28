// Lab: one rail, two switched rails, or a rail that follows, for "Class G and H".
(function () {
  "use strict";
  var R = window.AmpModels.rails, eng = window.AmpLab.eng, N = 4096, FEW = 2048, LOAD = 8, MUSIC = 0.1;
  var KINDS = ["one", "two", "tracking"], FAULTS = ["none", "missing", "stuck"];
  var WAVES = [R.sine(N), R.musical(N)], SMALL = [R.sine(FEW), R.musical(FEW)];
  var from = function (s) { return Math.pow(10, s); }, volt = function (v) { return v.toFixed(1) + " V"; };
  function setup(c) { return Object.assign({ kind: 1, low: 22.5, high: 45, margin: 2.5, delay: 0, fault: 0 }, c); }
  function rule(p) { return { kind: KINDS[p.kind], low: Math.min(p.low, p.high), high: p.high, margin: p.margin, delay: p.delay * 1e-6, fault: FAULTS[p.fault] }; }
  function single(c) { return Object.assign({}, c, { kind: "one", fault: "none" }); }

  window.AmpLab.register("rails", {
    seconds: 9,
    controls: [
      { id: "kind", type: "select", label: "Supply", value: 0, options: [[0, "One rail"], [1, "Two rails, switched"], [2, "A rail that follows"]] },
      { id: "wave", type: "select", label: "Signal", value: 0, options: [[0, "Sine wave"], [1, "Music-like"]] },
      { id: "peak", type: "range", label: "Output peak", min: 0, max: Math.log10(74), step: 0.001, value: Math.log10(20), format: function (s) { return volt(from(s)); } },
      { id: "freq", type: "range", label: "Sine frequency", min: Math.log10(20), max: Math.log10(20000), step: 0.01, value: 3, format: function (s) { return eng(from(s), "Hz", 2); } },
      { id: "low", type: "range", label: "Low rail, or floor", min: 5, max: 60, step: 0.5, value: 22.5, format: volt },
      { id: "high", type: "range", label: "High rail", min: 20, max: 74, step: 1, value: 45, format: volt },
      { id: "margin", type: "range", label: "Margin", min: 0, max: 10, step: 0.5, value: 2.5, format: volt },
      { id: "delay", type: "range", label: "The rail is late by", min: 0, max: 5, step: 0.1, value: 0, format: function (v) { return v.toFixed(1) + " µs"; } },
      { id: "fault", type: "select", label: "Fault", value: 0, options: [[0, "None"], [1, "High rail never arrives"], [2, "High rail never leaves"]] },
    ],
    presets: [
      { id: "b", label: "Class B, one rail", set: setup({ kind: 0 }) },
      { id: "g", label: "Class G, two rails", set: setup() },
      { id: "h", label: "Class H, following", set: setup({ kind: 2, low: 10, margin: 5 }) },
      { id: "carver", label: "Carver M-500t rails", set: setup({ low: 40, high: 74, margin: 3.5 }) },
    ],
    readouts: [
      { id: "power", label: "Power in the load" }, { id: "heat", label: "Heat in the stage, average" },
      { id: "one", label: "On the high rail alone", hint: "The same signal, as an ordinary Class B stage" }, { id: "saved", label: "Heat saved" },
      { id: "time", label: "Above the low rail", hint: "Share of the time that the working half has more than the low rail" }, { id: "dist", label: "Added by clipping", hint: "Everything in the output that is not a copy of the signal" },
    ],
    height: function (w) { return w < 560 ? 760 : 410; },

    compute: function (p) {
      var c = rule(p), peak = from(p.peak), period = p.wave ? MUSIC : 1 / from(p.freq), wave = WAVES[p.wave].map(function (v) { return v * peak; });
      var r = { c: c, period: period, wave: wave, s: R.supply(wave, period, c), curves: [[], []] };
      r.sum = R.summary(r.s, wave, LOAD); r.one = R.summary(R.supply(wave, period, single(c)), wave, LOAD);
      r.hot = wave.map(function (v, k) { return R.heat(r.s, k, LOAD); });
      r.above = 0;
      for (var k = 0; k < N; k++) if ((wave[k] > 0 ? r.s.up[k] : r.s.down[k]) > c.low + 1e-9) r.above += 1 / N;
      [c, single(c)].forEach(function (d, j) {
        for (var m = 0; m <= 90; m++) {              // up to the high rail, in equal steps of voltage
          var w = SMALL[p.wave].map(function (v) { return v * c.high * m / 90; }), q = R.summary(R.supply(w, period, d), w, LOAD);
          r.curves[j].push([m ? q.power : 0, m ? q.heat : 0]);
        }
      });
      return r;
    },
    read: function (r, p) {
      var saved = 100 * (1 - r.sum.heat / r.one.heat), d = r.sum.ratio;
      return {
        power: eng(r.sum.power, "W"), heat: eng(r.sum.heat, "W"), one: eng(r.one.heat, "W"),
        saved: p.kind === 0 ? "—" : d > 1e-4 && p.fault === 1 ? "not a fair comparison" : saved < 0.5 ? "none" : saved.toFixed(0) + "%",
        time: p.kind === 0 ? "always" : r.above > 0.995 ? "always" : r.above ? (100 * r.above).toPrecision(2) + "% of the time" : "never",
        dist: d < 1e-6 ? "nothing" : 100 * d < 0.01 ? "below 0.01%" : (100 * d).toPrecision(2) + "%",
      };
    },
    describe: function (r, p) { return "Output voltage between its supply rails, with the unused voltage shaded, beside graphs of heat. The stage makes " + eng(r.sum.heat, "W") + " of heat for " + eng(r.sum.power, "W") + " of output."; },

    draw: function (g, r, phase) {
      var narrow = g.w < 560, wide = narrow ? g.w : g.w * 0.56, C = g.c, k = Math.floor(phase * N) % N;
      voltage(g, { x: 0, y: 0, w: wide, h: narrow ? 330 : g.h }, r, k);
      var x = narrow ? 0 : wide + 24, w = g.w - x, y = narrow ? 350 : 0, top = r.hot.reduce(function (m, v) { return Math.max(m, v); }, 1);
      g.plot({ x: x, y: y, w: w, h: narrow ? 140 : 150 }, { title: "Heat, moment by moment", lo: 0, hi: 1.3 * top, unit: "W", from: 0, to: 0.999, phase: phase, series: [{ y: r.hot, color: C.red }] });
      curve(g, { x: x, y: y + (narrow ? 165 : 178), w: w, h: narrow ? 235 : g.h - 178 }, r);
    },
  });

  // The output between its rails. Music is shown a quarter at a time, or the gap would be too thin to see.
  // Shading is voltage across the half that is working.
  function voltage(g, b, r, k) {
    var C = g.c, c = g.ctx, left = b.x + 40, top = b.y + 24, w = b.w - 44, h = b.h - 46, max = r.c.high * 1.12, s = r.s;
    var span = r.period === MUSIC ? N / 4 : N, first = Math.floor(k / span) * span;
    var X = function (n) { return left + w * (n - first) / span; }, Y = function (v) { return top + h * (1 - v / max) / 2; };
    g.text("Output and supply", b.x, b.y + 11, { bold: true });
    g.text("shaded: voltage turned into heat", b.x + b.w, b.y + 11, { size: 11, align: "right", color: C.muted });
    var marks = r.c.kind === "one" ? [r.c.high] : [r.c.high, r.c.low];
    marks.concat([0], marks.map(function (v) { return -v; })).forEach(function (v) {
      g.line([[left, Y(v)], [left + w, Y(v)]], { color: v ? C.grid : C.muted, width: v ? 1 : 0.8 });
      g.text(v ? (v < 0 ? "−" : "") + Math.abs(v) + " V" : "0", left - 5, Y(v) + 4, { size: 10.5, align: "right", color: C.muted });
    });
    var step = Math.max(1, Math.floor(span / (2 * w)));
    c.fillStyle = C.red; c.globalAlpha = 0.2; c.beginPath();
    for (var n = first; n < first + span; n += step) c.lineTo(X(n), Y(s.out[n]));
    for (n -= step; n >= first; n -= step) {
      var v = s.out[n];
      c.lineTo(X(n), Y(Math.abs(v) < 1e-9 ? 0 : v > 0 ? s.up[n] : -s.down[n]));
    }
    c.closePath(); c.fill();
    c.globalAlpha = 1;
    function trace(f, o) { var pts = []; for (var n = first; n <= first + span; n += step) pts.push([X(n), Y(f(n % N))]); g.line(pts, o); }
    trace(function (n) { return Math.max(-max, Math.min(max, r.wave[n])); }, { color: C.muted, width: 1.3, dash: [5, 4] });
    trace(function (n) { return s.up[n]; }, { color: C.red, width: 2 });
    trace(function (n) { return -s.down[n]; }, { color: C.red, width: 2 });
    trace(function (n) { return s.out[n]; }, { color: C.blue, width: 2.2 });
    g.line([[X(k), top], [X(k), top + h]], { color: C.muted, width: 1, dash: [3, 3] });
    c.beginPath(); c.arc(X(k), Y(s.out[k]), 4, 0, 7); c.fillStyle = C.blue; c.fill();
    var a = Math.abs(s.out[k]), drop = (s.out[k] > 0 ? s.up[k] : s.down[k]) - a;
    g.text("Now: " + drop.toFixed(0) + " V unused × " + (a / LOAD).toFixed(1) + " A = " + (drop * a / LOAD).toFixed(0) + " W of heat", left, top + h + 15, { size: 11 });
    g.text(eng(r.period * span / N, "s", 2) + " across", left + w, top + h + 15, { size: 11, align: "right", color: C.muted });
  }

  // Average heat against output power.
  function curve(g, b, r) {
    var C = g.c, left = b.x + 34, top = b.y + 26, w = b.w - 40, h = b.h - 62, most = 0, far = 0;
    r.curves[1].forEach(function (q) { most = Math.max(most, q[1]); far = Math.max(far, q[0]); });
    r.curves[0].forEach(function (q) { most = Math.max(most, q[1]); });
    var pick = function (v) { return [20, 40, 60, 80, 120, 160, 200, 300, 400].filter(function (t) { return t >= v; })[0] || 500; }, ymax = pick(most), xmax = pick(far);
    var X = function (v) { return left + w * Math.min(1, v / xmax); }, Y = function (v) { return top + h * (1 - v / ymax); };
    g.text("Average heat", b.x, b.y + 11, { bold: true });
    g.text("grey: one rail", b.x + b.w, b.y + 11, { size: 11, align: "right", color: C.muted });
    for (var j = 0; j <= 4; j++) {
      g.line([[left, Y(ymax * j / 4)], [left + w, Y(ymax * j / 4)]], { color: C.grid, width: 1 });
      g.text(ymax * j / 4 + (j === 4 ? " W" : ""), left - 4, Y(ymax * j / 4) + 4, { size: 10.5, align: "right", color: C.muted });
      g.text(xmax * j / 4 + (j === 4 ? " W" : ""), X(xmax * j / 4), top + h + 14, { size: 10.5, align: j === 4 ? "right" : "center", color: C.muted });
    }
    g.text("Power in the load", left + w, top + h + 30, { size: 11, align: "right", color: C.muted });
    r.curves.slice().reverse().forEach(function (y, j) { g.line(y.map(function (q) { return [X(q[0]), Y(q[1])]; }), { color: j ? C.red : C.muted, width: j ? 2.2 : 1.6 }); });
    g.ctx.beginPath(); g.ctx.arc(X(r.sum.power), Y(r.sum.heat), 5, 0, 7); g.ctx.fillStyle = C.red; g.ctx.fill();
  }
})();

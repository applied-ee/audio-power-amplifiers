// Lab: the push-pull handover, for "Class AB" and "Class B".
// Everything drawn comes from the model's result. Two display choices are not to scale, and
// the page says so: wire thickness follows the square root of current, and time is slowed.
(function () {
  "use strict";
  var M = window.AmpModels, eng = window.AmpLab.eng;
  var RAIL = 45;
  var BIAS = function (iq) { return M.follower.biasFor(iq, 0.22); };

  // The amplitude slider is logarithmic: each step is an equal ratio of voltage.
  var volts = function (s) { return 40 * Math.pow(10, s); };
  var LEVEL = function (w) { return Math.log10(Math.sqrt(16 * w) / 40); };       // watts into 8 ohm

  function cumulative(y) {                         // charge, in units of amp-cycles
    var q = new Float64Array(y.length + 1);
    for (var k = 0; k < y.length; k++) q[k + 1] = q[k] + y[k] / y.length;
    return q;
  }

  function verdict(r) {
    var mv = r.iq * r.re * 1000;
    if (mv < 0.05) return "No bias";
    if (mv < 13) return "Underbiased";
    if (mv <= 52) return "Near the best balance";
    return "Overbiased";
  }

  window.AmpLab.register("push-pull", {
    seconds: 7,
    controls: [
      { id: "vbias", type: "range", label: "Bias voltage", min: 0, max: 1.52, step: 0.002, value: BIAS(M.follower.VT / 0.22),
        format: function (v) { return v.toFixed(3) + " V"; } },
      { id: "level", type: "range", label: "Input, peak", min: -2, max: 0, step: 0.01, value: LEVEL(1),
        format: function (s) { return eng(volts(s), "V"); } },
      { id: "re", type: "select", label: "Emitter resistors", value: 0.22, options: [[0.1, "0.10 Ω"], [0.22, "0.22 Ω"], [0.47, "0.47 Ω"]] },
      { id: "load", type: "select", label: "Load", value: 8, options: [[8, "8 Ω"], [4, "4 Ω"]] },
      { id: "zoom", type: "check", label: "Zoom in on the handover", value: false },
    ],
    presets: [
      { id: "none", label: "No bias", set: { vbias: 0, re: 0.22 } },
      { id: "under", label: "Underbiased, 10 mA", set: { vbias: BIAS(0.01), re: 0.22 } },
      { id: "best", label: "Balanced, 118 mA", set: { vbias: BIAS(M.follower.VT / 0.22), re: 0.22 } },
      { id: "over", label: "Overbiased, 500 mA", set: { vbias: BIAS(0.5), re: 0.22 } },
    ],
    readouts: [
      { id: "iq", label: "Quiescent current" },
      { id: "vre", label: "Across each emitter resistor", hint: "The balance point is about 26 mV" },
      { id: "thd", label: "Distortion (THD)", hint: "Harmonics 2 to 40, with no feedback" },
      { id: "both", label: "Both conducting", hint: "Share of the cycle with more than a tenth of the quiescent current, and at least 1 mA, in each transistor" },
      { id: "power", label: "Power in the load" },
      { id: "heat", label: "Heat, now", hint: "Both transistors and both emitter resistors" },
      { id: "idle", label: "Heat at idle" },
      { id: "verdict", label: "Bias setting" },
    ],
    height: function (w) { return w < 560 ? 790 : 470; },

    compute: function (p) {
      var stage = M.follower.create({ vbias: p.vbias, re: p.re, load: p.load, rail: RAIL });
      var peak = volts(p.level), r = M.signal.cycle(stage, { peak: peak, load: p.load, rail: RAIL, onset: Math.max(1e-3, stage.iq / 10) });
      r.iq = stage.iq; r.re = p.re; r.peak = peak; r.vbias = p.vbias;
      r.qN = cumulative(r.iN); r.qP = cumulative(r.iP);
      r.iMax = Math.max.apply(null, r.iN);
      r.iMin = Math.min.apply(null, r.iN);
      return r;
    },

    read: function (r) {
      var silent = !(r.power > 1e-7);
      return {
        iq: eng(r.iq, "A", 3, 1e-6), vre: eng(r.iq * r.re, "V", 2, 1e-5),
        thd: silent ? "almost no output" : r.thd < 0.001 ? "below 0.001%" : r.thd.toPrecision(2) + "%",
        both: Math.round(100 * r.both) + "% of the cycle",
        power: eng(r.power, "W", 3, 1e-6), heat: eng(r.heat, "W", 3, 1e-6), idle: eng(2 * RAIL * r.iq, "W", 3, 1e-6),
        verdict: verdict(r),
      };
    },

    describe: function (r) {
      return "Push-pull output stage with " + eng(r.iq, "A", 3, 1e-6) + " of quiescent current and " + eng(r.peak, "V") +
        " peak input. " + verdict(r) + ". Distortion " + (r.power > 1e-7 ? r.thd.toPrecision(2) + " percent" : "not defined: almost no output") +
        ". Both transistors conduct for " + Math.round(100 * r.both) + " percent of the cycle.";
    },

    draw: function (g, r, phase, p, turns) {
      var C = g.c, narrow = g.w < 560, n = r.n;
      // Zoomed, every panel shows the part of the cycle where the input is within 2 V of zero.
      var from = 0, to = 1;
      if (p.zoom) {
        var half = Math.asin(Math.min(1, 2 / r.peak)) / (2 * Math.PI);
        from = 0.5 - half; to = 0.5 + half;
      }
      var at = from + phase * (to - from), k = Math.floor(at * n) % n;
      schematic(g, r, k, turns, p, narrow ? (g.w - 280) / 2 : 0, narrow ? 0 : 50);

      var b = narrow ? { x: 0, y: 330, w: g.w, h: 0 } : { x: 300, y: 0, w: g.w - 300, h: 0 };
      var room = (narrow ? 460 : 470) - 4, h = (room - 30) / 4;
      var box = function (row) { return { x: b.x, y: b.y + row * (h + 10), w: b.w, h: h }; };
      var span = p.zoom ? Math.min(2, r.peak) : r.peak;
      g.plot(box(0), { title: "Voltage", lo: -1.1 * span, hi: 1.1 * span, unit: "V", from: from, to: to, phase: at,
        series: [{ y: r.vin, color: C.muted, dash: [5, 4], width: 1.4, name: "input" }, { y: r.out, color: C.green, name: "output" }] });
      var top = p.zoom ? Math.max(3 * r.iq, 1.1 * span / p.load) : 1.1 * Math.max(r.iMax, 1e-3);
      g.plot(box(1), { title: "Transistor currents", lo: -0.04 * top, hi: top, unit: "A", from: from, to: to, phase: at,
        series: [{ y: r.iN, color: C.blue, name: "upper" }, { y: r.iP, color: C.red, name: "lower" }] });
      var e = 0;
      for (var j = 0; j < n; j++) e = Math.max(e, Math.abs(r.residual[j]));
      e = Math.max(e * 1.1, 1e-6);
      g.plot(box(2), { title: "Distortion alone", note: "magnified to fit", lo: -e, hi: e, unit: "V", from: from, to: to, phase: at,
        series: [{ y: r.residual, color: C.ink, width: 1.5 }] });
      spectrum(g, box(3), r);
    },
  });

  // Harmonics as a share of the fundamental, on a scale of decibels.
  function spectrum(g, b, r) {
    var C = g.c, top = b.y + 18, h = b.h - 32, floor = -120;
    g.text("Harmonics", b.x, b.y + 11, { bold: true });
    g.text("dB below the fundamental", b.x + b.w, b.y + 11, { align: "right", size: 11, color: C.muted });
    [0, -40, -80].forEach(function (d) {
      var y = top + h * d / floor;
      g.line([[b.x + 30, y], [b.x + b.w, y]], { color: C.grid, width: 1 });
      g.text(String(d).replace("-", "−"), b.x + 26, y + 4, { size: 10.5, align: "right", color: C.muted });
    });
    var many = 21, step = (b.w - 34) / many;
    for (var k = 1; k <= many; k++) {
      var db = r.power > 1e-7 ? 20 * Math.log10(r.harmonics[k - 1] / r.harmonics[0] + 1e-9) : floor;
      var y = top + h * Math.max(floor, db) / floor, x = b.x + 34 + (k - 0.5) * step;
      if (db > floor) { g.ctx.fillStyle = k === 1 ? C.green : C.ink; g.ctx.fillRect(x - step * 0.3, y, step * 0.6, top + h - y); }
      if (k % 2) g.text(String(k), x, top + h + 12, { size: 10.5, align: "center", color: C.muted });
    }
  }

  function transistor(g, x, y, up, color, on) {      // emitter toward the output
    var c = g.ctx, s = up ? 1 : -1;
    c.beginPath(); c.arc(x + 4, y, 19, 0, 7);
    c.globalAlpha = 0.28 * on; c.fillStyle = color; c.fill(); c.globalAlpha = 1;
    c.strokeStyle = g.c.ink; c.lineWidth = 1.4; c.stroke();
    g.line([[x - 6, y - 11], [x - 6, y + 11]], { width: 3 });
    g.line([[x - 6, y - 5 * s], [x + 10, y - 14 * s], [x + 10, y - 19 * s]]);
    g.line([[x - 6, y + 5 * s], [x + 10, y + 14 * s], [x + 10, y + 19 * s]]);
    var a = up ? [x + 8, y + 13] : [x - 4, y - 6];   // NPN arrow leaves the base; PNP arrow enters it
    var d = up ? [0.87, 0.49] : [-0.87, 0.49];
    c.beginPath(); c.moveTo(a[0], a[1]);
    c.lineTo(a[0] - 8 * d[0] + 3.5 * d[1], a[1] - 8 * d[1] - 3.5 * d[0]);
    c.lineTo(a[0] - 8 * d[0] - 3.5 * d[1], a[1] - 8 * d[1] + 3.5 * d[0]);
    c.closePath(); c.fillStyle = g.c.ink; c.fill();
  }

  function resistor(g, x, y, label) {                // vertical, centered on x, y
    g.ctx.fillStyle = g.c.card; g.ctx.fillRect(x - 6, y - 15, 12, 30);
    g.ctx.strokeStyle = g.c.ink; g.ctx.lineWidth = 1.4; g.ctx.strokeRect(x - 6, y - 15, 12, 30);
    g.text(label, x + 12, y + 4, { size: 11.5 });
  }

  function schematic(g, r, k, turns, p, x0, y0) {
    var C = g.c, X = x0 + 128, mid = y0 + 163, qn = r.qN[r.n], qp = r.qP[r.n];
    var width = function (i) { return 1.4 + 5 * Math.sqrt(Math.abs(i) / Math.max(r.iMax, 1e-9)); };
    var iN = r.iN[k], iP = r.iP[k], iL = iN - iP;
    // Dots move in proportion to charge. A half cycle of a sine at this peak moves them 6 gaps.
    // While zoomed, the clock repeats a window, so only the charge within the cycle counts.
    var scale = 108 * Math.PI / Math.max(r.iMax, 1e-9), full = p.zoom ? 0 : turns;
    var dN = scale * (full * qn + r.qN[k]), dP = scale * (full * qp + r.qP[k]);
    var ex = X + 10, load = x0 + 232;
    var upper = [[ex, y0 + 24], [ex, mid]], lower = [[ex, mid], [ex, y0 + 302]];
    var out = [[ex, mid], [load, mid], [load, mid + 86]];
    // Wires, then the current in them.
    g.line(upper); g.line(lower); g.line(out);
    if (iN > 1e-6) g.line(upper, { color: C.blue, width: width(iN) });
    if (iP > 1e-6) g.line(lower, { color: C.red, width: width(iP) });
    if (Math.abs(iL) > 1e-6) g.line(out, { color: C.green, width: width(iL) });
    // Parts
    [[y0 + 70, true, C.blue, iN], [y0 + 256, false, C.red, iP]].forEach(function (t) {
      g.ctx.fillStyle = C.card; g.ctx.beginPath(); g.ctx.arc(X + 4, t[0], 19, 0, 7); g.ctx.fill();
      transistor(g, X, t[0], t[1], t[2], Math.sqrt(t[3] / Math.max(r.iMax, 1e-9)));
    });
    resistor(g, ex, y0 + 124, p.re.toFixed(2) + " Ω"); resistor(g, ex, y0 + 202, p.re.toFixed(2) + " Ω");
    resistor(g, load, mid + 44, p.load + " Ω");
    // Charge on the wires, unless the current is under a thousandth of the largest
    var seen = Math.max(1e-6, r.iMax / 1000);
    if (iN > seen) g.flow(upper, dN, { color: C.blue });
    if (iP > seen) g.flow(lower, dP, { color: C.red });
    if (Math.abs(iL) > seen) g.flow(out, dN - dP, { color: C.green });
    // Drive and bias
    var bx = x0 + 52;
    g.line([[X - 6, y0 + 70], [bx, y0 + 70], [bx, y0 + 256], [X - 6, y0 + 256]]);
    g.line([[x0 + 16, mid], [bx, mid]]);
    [y0 + 116, y0 + 210].forEach(function (y) {
      g.ctx.fillStyle = C.card; g.ctx.fillRect(bx - 30, y - 12, 60, 24);
      g.ctx.strokeStyle = C.ink; g.ctx.lineWidth = 1.4; g.ctx.strokeRect(bx - 30, y - 12, 60, 24);
      g.text((r.vbias / 2).toFixed(3) + " V", bx, y + 4, { size: 11.5, align: "center" });
    });
    g.ctx.fillStyle = C.ink;
    [[ex, mid], [bx, mid]].forEach(function (d) { g.ctx.beginPath(); g.ctx.arc(d[0], d[1], 3, 0, 7); g.ctx.fill(); });
    // Labels, with the values at this instant
    g.text("+45 V", ex, y0 + 16, { align: "center" }); g.text("−45 V", ex, y0 + 318, { align: "center" });
    g.line([[load - 11, mid + 86], [load + 11, mid + 86]]); g.line([[load - 7, mid + 90], [load + 7, mid + 90]]); g.line([[load - 3, mid + 94], [load + 3, mid + 94]]);
    g.text(eng(iN, "A", 3, 1e-6), X + 32, y0 + 66, { color: C.blue, bold: true });
    g.text("upper", X + 32, y0 + 81, { color: C.muted, size: 11 });
    g.text(eng(iP, "A", 3, 1e-6), X + 32, y0 + 252, { color: C.red, bold: true });
    g.text("lower", X + 32, y0 + 267, { color: C.muted, size: 11 });
    g.text(eng(r.out[k], "V", 3, 1e-4), load + 6, mid - 8, { color: C.green, bold: true, align: "center" });
    g.text(eng(r.vin[k], "V", 3, 1e-4), x0, mid + 18, { color: C.muted, bold: true });
    g.text("input", x0, mid - 8, { color: C.muted, size: 11 });
  }
})();

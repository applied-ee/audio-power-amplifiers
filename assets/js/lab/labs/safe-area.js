// Lab: reactive loads, the safe operating area, and what a limiter does, for "Protection Circuits".
(function () {
  "use strict";
  var M = window.AmpModels, G = M.guard, eng = window.AmpLab.eng, N = 1440;
  var KINDS = ["none", "fixed", "slope", "marantz"];
  var times = function (t) { return t >= 10 ? "over 10 times inside" : t >= 1 ? t.toFixed(1) + " times inside" : "OUTSIDE, by " + (1 / t).toFixed(1) + " times"; };
  var hz = function (s) { return eng(Math.pow(10, s), "Hz", 2); };
  function load(ohms, angle) { return { load: 0, ohms: ohms, angle: angle }; }
  var was = null;                                  // the last settings, to see which control has moved

  window.AmpLab.register("safe-area", {
    seconds: 8,
    controls: [
      { id: "load", type: "select", label: "Load", value: 0, options: [[0, "Set by hand"], [1, "An invented loudspeaker"]] },
      { id: "freq", type: "range", label: "Loudspeaker at", min: Math.log10(20), max: Math.log10(20000), step: 0.01, value: Math.log10(200), format: hz },
      { id: "ohms", type: "range", label: "Impedance", min: 2, max: 16, step: 0.1, value: 8, format: function (v) { return v.toFixed(1) + " Ω"; } },
      { id: "angle", type: "range", label: "Phase angle", min: -75, max: 75, step: 1, value: 0, format: function (v) { return (v < -0.5 ? "−" : "") + Math.abs(v).toFixed(0) + "°" + (v > 0.5 ? ", a coil" : v < -0.5 ? ", a capacitor" : ""); } },
      { id: "peak", type: "range", label: "Output peak", min: 4, max: 40, step: 0.1, value: 40, format: function (v) { return v.toFixed(1) + " V"; } },
      { id: "limiter", type: "select", label: "Limiter", value: 0, options: [[0, "None"], [1, "Fixed current"], [2, "Simple V-I limiter"], [3, "The Marantz 2275's"]] },
      { id: "pairs", type: "select", label: "Output pairs", value: 2, options: [[1, "1"], [2, "2"], [3, "3"], [4, "4"]] },
      { id: "temp", type: "range", label: "Transistor case", min: 25, max: 110, step: 1, value: 25, format: function (v) { return v + " °C"; } },
    ],
    presets: [
      { id: "r8", label: "8 Ω resistor", set: load(8, 0) },
      { id: "r4", label: "4 Ω resistor", set: load(4, 0) },
      { id: "x8", label: "8 Ω at 60°", set: load(8, 60) },
      { id: "coil", label: "4 Ω at 45°, coil", set: load(4, 45) },
      { id: "cap", label: "4 Ω at 45°, capacitor", set: load(4, -45) },
    ],
    readouts: [
      { id: "amps", label: "Peak load current" }, { id: "power", label: "Real power in the load" },
      { id: "average", label: "Heat in the stage, average", hint: "Both halves together" },
      { id: "peak", label: "Hottest instant, one half" },
      { id: "epdr", label: "As hard as a resistor of", hint: "The plain resistor that causes the same peak heat: the EPDR" },
      { id: "brief", label: "100 ms safe area" }, { id: "steady", label: "Steady safe area" },
      { id: "acts", label: "Limiter acts" },
    ],
    height: function (w) { return w < 560 ? 720 : 400; },

    setup: function () { return { restart: function () { was = null; } }; },     // Reset and links move every control at once
    compute: function (p) {
      // The sliders follow the loudspeaker. Moving one of them takes over, and moving the frequency gives it back.
      if (was && was.load === 0 && p.load === 0 && was.freq !== p.freq) p.load = 1;
      if (was && was.load === 1 && p.load === 1 && was.freq === p.freq && (was.ohms !== p.ohms || was.angle !== p.angle)) p.load = 0;
      if (p.load === 1) { var z = M.load.loudspeaker(Math.pow(10, p.freq)); p.ohms = z.ohms; p.angle = z.phase; }
      was = Object.assign({}, p);
      var kind = KINDS[p.limiter], known = kind !== "marantz", rail = known ? 45 : 47, lim = G.limiter(kind, p.pairs);
      var o = G.drive(p.ohms, p.angle, p.peak, lim, rail, N), r = { o: o, rail: rail, lim: lim, known: known, sum: G.summary(o, rail) };
      r.brief = G.margin(o, rail, G.BRIEF, p.pairs, p.temp); r.steady = G.margin(o, rail, G.STEADY, p.pairs, p.temp);
      r.amps = o.i.reduce(function (m, v) { return Math.max(m, Math.abs(v)); }, 0);
      r.upper = o.q.map(function (q, k) { return q > 0 ? G.heat(rail, o.v[k], q) : 0; });
      r.lower = o.q.map(function (q, k) { return q < 0 ? G.heat(rail, o.v[k], q) : 0; });
      r.spare = Infinity;
      for (var k = 0; k < N; k++) { var s = o.i[k] > 0 ? 1 : -1; r.spare = Math.min(r.spare, lim(s * o.v[k]) - Math.abs(o.i[k])); }
      return r;
    },
    read: function (r, p) {
      var s = r.sum;
      return {
        amps: eng(r.amps, "A"), power: eng(s.power, "W"), average: eng(s.average, "W"), peak: eng(s.peak, "W"),
        epdr: p.peak < r.rail / 2 ? "needs more output" : (r.rail * r.rail / 4 / s.peak).toFixed(1) + " Ω",
        brief: r.known ? times(r.brief.times) : "not known here", steady: r.known ? times(r.steady.times) : "not known here",
        acts: p.limiter === 0 ? "none fitted" : s.limiting ? (100 * s.limiting).toFixed(1) + "% of the time" : "no, " + eng(r.spare, "A", 2) + " to spare",
      };
    },
    describe: function (r, p) {
      return "Current against voltage for the output transistors, with a load of " + p.ohms.toFixed(1) + " ohms at " + p.angle.toFixed(0) + " degrees" +
        (r.known ? ". The path is " + times(r.brief.times) + " the 100 millisecond safe area." : ".");
    },

    draw: function (g, r, phase, p) {
      var narrow = g.w < 560, wide = narrow ? g.w : g.w * 0.52, C = g.c, o = r.o, k = Math.floor(phase * N) % N;
      plane(g, { x: 0, y: 0, w: wide, h: narrow ? 330 : g.h }, r, p, k);
      var x = narrow ? 0 : wide + 22, w = g.w - x, y = narrow ? 350 : 0, h = narrow ? 112 : 122, step = h + (narrow ? 10 : 16);
      var top = 1.5 * r.rail, amps = 1.2 * r.amps, hot = 1.25 * r.sum.peak;
      g.plot({ x: x, y: y, w: w, h: h }, { title: "Output voltage", lo: -top, hi: top, unit: "V", from: 0, to: 0.999, phase: phase,
        series: [{ y: o.want, color: C.muted, dash: [5, 4], width: 1.4, name: "wanted" }, { y: o.v, color: C.blue, name: "actual" }] });
      g.plot({ x: x, y: y + step, w: w, h: h }, { title: "Load current", lo: -amps, hi: amps, unit: "A", from: 0, to: 0.999, phase: phase, series: [{ y: o.i, color: C.blue }] });
      g.plot({ x: x, y: y + 2 * step, w: w, h: h }, { title: "Heat, each half", lo: 0, hi: hot, unit: "W", from: 0, to: 0.999, phase: phase,
        series: [{ y: r.upper, color: C.red, name: "upper" }, { y: r.lower, color: C.muted, dash: [4, 3], name: "lower" }] });
    },
  });

  // Current against voltage. Both halves trace the same path, half a cycle apart.
  function plane(g, b, r, p, k) {
    var C = g.c, left = b.x + 34, top = b.y + 24, w = b.w - 40, h = b.h - 62, o = r.o, vmax = 100;
    var imax = [6, 12, 18, 24, 30, 42].filter(function (v) { return v > r.amps * 1.1; })[0] || 60;
    var X = function (v) { return left + w * v / vmax; }, Y = function (i) { return top + h * (1 - i / imax); };
    g.text("Current in one half, all pairs", b.x, b.y + 11, { bold: true });
    for (var j = 0; j <= 6; j++) { var a = imax * j / 6; g.line([[left, Y(a)], [left + w, Y(a)]], { color: C.grid, width: 1 }); g.text(j ? a + (j === 6 ? " A" : "") : "0", left - 4, Y(a) + 4, { size: 10.5, align: "right", color: C.muted }); }
    for (j = 0; j <= 5; j++) { var v = 20 * j; g.line([[X(v), top], [X(v), top + h]], { color: C.grid, width: 1 }); g.text(v + (j === 5 ? " V" : ""), X(v), top + h + 14, { size: 10.5, align: j === 5 ? "right" : "center", color: C.muted }); }
    g.text("Voltage across that half", left + w, top + h + 30, { size: 11, align: "right", color: C.muted });
    var c = g.ctx;
    c.save(); c.beginPath(); c.rect(left, top, w, h); c.clip();
    function curve(f, from, to, o2) { var pts = []; for (var v = from; v <= to; v += 0.5) pts.push([X(v), Y(Math.min(f(v), 9 * imax))]); g.line(pts, o2); }
    if (r.known) {
      curve(function (v) { return p.pairs * G.safe(G.BRIEF, v, p.temp); }, 2, vmax, { color: C.red, width: 2 });
      curve(function (v) { return p.pairs * G.safe(G.STEADY, v, p.temp); }, 2, vmax, { color: C.red, width: 1.6, dash: [6, 4] });
    }
    if (p.limiter) curve(function (v) { return r.lim(r.rail - v); }, 0, 2 * r.rail + 0.7, { color: C.green, width: 2 });
    var at = function (n) { var q = o.q[n]; return [X(q > 0 ? r.rail - o.v[n] : r.rail + o.v[n]), Y(Math.abs(q))]; };
    [1, -1].forEach(function (s) {                 // each half's path, broken where it is off
      var run = [];
      for (var n = 0; n <= 2 * N; n++) {
        var m = n % N, on = o.q[m] * s > 1e-6;
        if (on) run.push(at(m));
        if ((!on || n === 2 * N) && run.length) { g.line(run, { color: C.blue, width: 2.2 }); run = []; }
      }
    });
    c.restore();
    if (r.known && r.brief.times < 1) { var e = at(r.brief.at); c.beginPath(); c.arc(e[0], e[1], 9, 0, 7); c.strokeStyle = C.red; c.lineWidth = 2; c.stroke(); }
    var d = at(k);
    c.beginPath(); c.arc(d[0], d[1], 5, 0, 7); c.fillStyle = o.on[k] ? C.green : C.blue; c.fill();
    g.text((o.q[k] > 0 ? "upper" : "lower") + " half" + (o.on[k] ? ", limited" : ""), d[0] + (d[0] > left + w - 90 ? -9 : 9), d[1] - 8, { size: 11, align: d[0] > left + w - 90 ? "right" : "left" });
    var key = [["path of the load", C.blue]].concat(p.limiter ? [["limiter", C.green]] : [], r.known ? [["safe for 100 ms", C.red], ["safe steadily", C.red, [6, 4]]] : []);
    key.forEach(function (t, n) {
      var y = top + 14 + 16 * n, x = left + w - 6;
      g.text(t[0], x, y, { size: 11, align: "right", color: C.ink });
      var m = c.measureText(t[0]).width; g.line([[x - m - 30, y - 4], [x - m - 6, y - 4]], { color: t[1], width: 2, dash: t[2] });
    });
  }
})();

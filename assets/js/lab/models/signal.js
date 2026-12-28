// One steady cycle of a sine wave through any output-stage model, and what a bench would
// read from it. Independent of the model: it uses only solve(). No page code belongs here.
(function (root, make) {
  if (typeof module === "object" && module.exports) module.exports = make();
  else (root.AmpModels = root.AmpModels || {}).signal = make();
})(globalThis, function () {
  "use strict";

  var TAU = 2 * Math.PI;

  // Amplitudes of harmonics 1 to top, plus the two parts of the fundamental.
  function harmonics(y, top) {
    var n = y.length, amp = [], s1 = 0, c1 = 0;
    for (var h = 1; h <= top; h++) {
      var a = 0, b = 0;
      for (var k = 0; k < n; k++) {
        var x = TAU * ((h * k) % n) / n;
        a += y[k] * Math.sin(x);
        b += y[k] * Math.cos(x);
      }
      a *= 2 / n; b *= 2 / n;
      if (h === 1) { s1 = a; c1 = b; }
      amp.push(Math.sqrt(a * a + b * b));
    }
    return { amp: amp, sin1: s1, cos1: c1 };
  }

  // stage: a model from create(). c: { peak, load, rail, points, onset }
  function cycle(stage, c) {
    var n = c.points || 2048, onset = c.onset || 1e-3;
    var r = { n: n, vin: new Float64Array(n), out: new Float64Array(n), iN: new Float64Array(n),
              iP: new Float64Array(n), residual: new Float64Array(n) };
    var drawn = 0, power = 0, both = 0;
    for (var k = 0; k < n; k++) {
      var v = c.peak * Math.sin(TAU * k / n), s = stage.solve(v);
      r.vin[k] = v; r.out[k] = s.out; r.iN[k] = s.iN; r.iP[k] = s.iP;
      drawn += c.rail * (s.iN + s.iP);
      power += s.out * s.out / c.load;
      if (s.iN > onset && s.iP > onset) both++;
    }
    var h = harmonics(r.out, 40), sum = 0;
    for (k = 1; k < h.amp.length; k++) sum += h.amp[k] * h.amp[k];
    // What a distortion analyzer shows: the output with its fundamental removed.
    for (k = 0; k < n; k++) {
      var x = TAU * k / n;
      r.residual[k] = r.out[k] - h.sin1 * Math.sin(x) - h.cos1 * Math.cos(x);
    }
    r.harmonics = h.amp;
    r.thd = h.amp[0] > 1e-9 ? 100 * Math.sqrt(sum) / h.amp[0] : NaN;   // percent, harmonics 2 to 40
    r.power = power / n;                       // delivered to the load, W
    r.heat = (drawn - power) / n;              // devices and emitter resistors together, W
    r.both = both / n;                         // share of the cycle with both above onset
    return r;
  }

  // Where a recording is loudest, and how loud its body is there. x has a peak of 1.
  // start: the first sample of the loudest 10 seconds. body: the middle value of the peaks in
  // each 20 ms of that stretch, so half the time the wave stays below it. A steady tone gives 1.
  function loudest(x, rate) {
    var len = Math.max(1, Math.round(rate / 50)), n = Math.max(1, Math.floor(x.length / len)), power = [], peak = [], b, k;
    for (b = 0; b < n; b++) {
      var s = 0, top = 0;
      for (k = b * len; k < Math.min(x.length, (b + 1) * len); k++) { s += x[k] * x[k]; top = Math.max(top, Math.abs(x[k])); }
      power.push(s); peak.push(top);
    }
    var wide = Math.min(n, 500), sum = 0, best = -1, at = 0;
    for (b = 0; b < n; b++) {
      sum += power[b] - (b >= wide ? power[b - wide] : 0);
      if (b >= wide - 1 && sum > best * (1 + 1e-9)) { best = sum; at = b - wide + 1; }
    }
    var part = peak.slice(at, at + wide).sort(function (p, q) { return p - q; });
    return { start: at * len, body: part[Math.floor(part.length / 2)] };
  }

  return { loudest: loudest, harmonics: harmonics, cycle: cycle };
});

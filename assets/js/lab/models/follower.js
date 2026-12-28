// Complementary emitter follower: the output stage of "Class AB".
//
// JavaScript twin of Follower in tools/architectures/architecture_model.py, which is the
// reference. tests/labs/ compares the two. No page code belongs here.
//
// ASSUMPTIONS: exponential devices with infinite current gain, perfect drive, a constant
// 27 C, a resistive load, and rails that never sag. It does not clip, heat up, or store charge.
//
// Interface that every output-stage model must provide, so that a better one can replace it:
//     create({ vbias, re, load, rail }) -> { iq, solve(vin) -> { out, iN, iP } }
(function (root, make) {
  if (typeof module === "object" && module.exports) module.exports = make();
  else (root.AmpModels = root.AmpModels || {}).follower = make();
})(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  var VT = 0.02585;                               // kT/q at 27 C
  var LN_IS = Math.log(0.1) - 0.6 / VT;           // assumed: 0.6 V at 100 mA

  // Current of one device with w volts across its junction plus re.
  // Newton on x = ln(i). The start is always to the right of the root of a convex function,
  // so the steps approach it from one side and cannot overshoot.
  function device(w, re) {
    var x = w / VT + LN_IS;
    if (w > 0 && re > 0) x = Math.min(x, Math.log(w / re));
    for (var k = 0; k < 60; k++) {
      var r = re * Math.exp(x);
      var step = (VT * (x - LN_IS) + r - w) / (VT + r);
      x -= step;
      if (Math.abs(step) < 1e-13) break;
    }
    return Math.exp(x);
  }

  // Bias voltage between the bases for a chosen quiescent current, and the reverse.
  function biasFor(iq, re) { return iq > 0 ? 2 * (VT * (Math.log(iq) - LN_IS) + re * iq) : 0; }
  function quiescent(vbias, re) { return device(vbias / 2, re); }

  function create(c) {
    var half = c.vbias / 2, re = c.re, load = c.load;
    // u is the drive that the stage uses up: input minus output.
    function solve(vin) {
      var lo = Math.min(0, vin), hi = Math.max(0, vin), u = vin / 2, a = 0, b = 0;
      for (var k = 0; k < 100; k++) {
        a = device(half + u, re);
        b = device(half - u, re);
        var g = u + load * (a - b) - vin;
        if (g > 0) hi = u; else lo = u;
        var next = u - g / (1 + load * (a / (VT + re * a) + b / (VT + re * b)));
        if (!(next >= lo && next <= hi)) next = (lo + hi) / 2;     // Newton left the bracket
        if (Math.abs(next - u) < 1e-14 + 1e-14 * Math.abs(vin)) break;
        u = next;
      }
      return { out: load * (a - b), iN: a, iP: b };
    }
    return { iq: quiescent(c.vbias, re), solve: solve };
  }

  return { VT: VT, device: device, biasFor: biasFor, quiescent: quiescent, create: create };
});

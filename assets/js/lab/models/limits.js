// Limits that a signal meets on its way through an amplifier, for "Understanding Distortion".
//
// JavaScript twin of clip() in tools/distortion/distortion_model.py, extended to unequal
// limits. No page code belongs here.
//
// ASSUMPTIONS: a limit is a perfectly sharp corner at a fixed voltage. Real rails sag and carry
// ripple, a real output stops a volt or more short of its rail, and feedback can make recovery slow.
(function (root, make) {
  if (typeof module === "object" && module.exports) module.exports = make();
  else (root.AmpModels = root.AmpModels || {}).limits = make();
})(globalThis, function () {
  "use strict";
  var clamp = function (v, low, high) { return v < low ? low : v > high ? high : v; };
  // An output stage between two rails. solve: from any stage model, or left out for a perfect one.
  function rails(solve, low, high) {
    return function (vin) { return { out: clamp(solve ? solve(vin).out : vin, low, high) }; };
  }
  // A stage before the volume control that can pass only +/- limit, measured at the final output.
  function overloaded(solve, limit) {
    return function (vin) { return solve(clamp(vin, -limit, limit)); };
  }
  return { rails: rails, overloaded: overloaded };
});

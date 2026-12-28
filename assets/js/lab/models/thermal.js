// The output stage, its heatsink, and its bias sensor over minutes, for "Bias Networks".
//
// JavaScript twin of class Stage in tools/bias/bias_model.py. No page code belongs here.
//
// ASSUMPTIONS: every junction falls 2 mV per degree. One case and one heatsink, each at a single
// temperature; round thermal values. Both transistors are alike and share any mounting fault.
// Heat is averaged over the music. No supply limit, fuse, or protection acts.
// Temperatures are rises above the air.
(function (root, make) {
  if (typeof module === "object" && module.exports) module.exports = make();
  else (root.AmpModels = root.AmpModels || {}).thermal = make();
})(globalThis, function () {
  "use strict";
  var VT = 0.02585, TC = 2e-3, RE = 0.22, IQ = 0.118, RAIL = 45;
  var RJC = 1, RCS = 0.5, RSA = 1, CC = 6, CS = 500, CSENSE = 20, PLOUD = 40;

  // Output current when the spread is `extra` volts more than the junctions want at IQ.
  function solve(extra) {
    var lo = 1e-9, hi = 200;
    for (var k = 0; k < 80; k++) {
      var mid = Math.sqrt(lo * hi);
      if (2 * VT * Math.log(mid / IQ) + 2 * RE * (mid - IQ) < extra) lo = mid; else hi = mid;
    }
    return lo;
  }
  function share(music) { return 1 - 0.65 * Math.min(1, music / PLOUD); }

  // onDevice: the sensor sits on an output transistor's case, not on the heatsink.
  function Stage(onDevice, cold) {
    var p0 = RAIL * IQ;
    this.onDevice = !!onDevice; this.t = 0; this.p = p0;
    this.sink0 = this.sink = 2 * p0 * RSA;
    this.case = this.sink0 + p0 * RCS;
    this.junc0 = this.junc = this.sink0 + p0 * (RCS + RJC);
    this.sense0 = this.sense = onDevice ? this.case : this.sink0;
    this.i = IQ;
    if (cold) { this.sink = this.case = this.junc = this.sense = 0; this.i = solve(this.error(0)); }
  }
  Stage.prototype.error = function (trim) {      // drivers share the heatsink with the outputs
    return 2 * TC * (this.junc - this.junc0) + 2 * TC * (this.sink - this.sink0) - 4 * TC * (this.sense - this.sense0) + trim;
  };
  // f: { music: W, rcs: C/W, contact: 0 to 1, trim: V, power: false when switched off }
  Stage.prototype.step = function (dt, f) {
    var p = this.p = f.power === false ? 0 : f.music / 2 + RAIL * this.i * share(f.music);
    this.junc = this.case + p * RJC;
    var target = f.contact * (this.onDevice ? this.case : this.sink);
    this.case += dt * (p - (this.case - this.sink) / f.rcs) / CC;
    this.sink += dt * (2 * (this.case - this.sink) / f.rcs - this.sink / RSA) / CS;
    this.sense += dt * (target - this.sense) / (this.onDevice ? 5 : CSENSE);
    this.i = f.power === false ? 0 : this.i + (solve(this.error(f.trim)) - this.i) * 0.5;
    this.t += dt;
  };
  // S: the share of one extra degree that comes back around the whole loop, once settled.
  Stage.prototype.loop = function (f) {
    var sink = 2 * RSA, body = sink + f.rcs;
    var volts = 2 * TC * (body + RJC) + 2 * TC * sink - 4 * TC * f.contact * (this.onDevice ? body : sink);
    return RAIL * share(f.music) * volts / (2 * (RE + VT / Math.max(this.i, 1e-9)));
  };
  return { Stage: Stage, solve: solve, RCS: RCS, IQ: IQ, RAIL: RAIL, PLOUD: PLOUD };
});

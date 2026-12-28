// Lab: listen to the output stage of the push-pull lab, for "Class AB".
// The player and the drawings are in sound.js.
(function () {
  "use strict";
  var M = window.AmpModels, eng = window.AmpLab.eng, Sound = window.AmpLab.sound, VMAX = 44;
  var BIAS = function (iq) { return M.follower.biasFor(iq, 0.22); };
  var volts = function (s) { return 40 * Math.pow(10, s); };
  var LEVEL = function (w) { return Math.log10(Math.sqrt(16 * w) / 40); };

  window.AmpLab.register("hear-it", {
    transport: false,
    controls: [
      { id: "vbias", type: "range", label: "Bias voltage", min: 0, max: 1.52, step: 0.002, value: 0, format: function (v) { return v.toFixed(3) + " V"; } },
      { id: "level", type: "range", label: "Loudest peak at the input", min: -2, max: 0, step: 0.01, value: LEVEL(1), format: function (s) { return eng(volts(s), "V"); } },
    ].concat(Sound.controls({ source: 2, boost: true })),
    presets: [
      { id: "none", label: "No bias", set: { vbias: 0 } },
      { id: "under", label: "Underbiased, 10 mA", set: { vbias: BIAS(0.01) } },
      { id: "best", label: "Balanced, 118 mA", set: { vbias: BIAS(M.follower.VT / 0.22) } },
      { id: "over", label: "Overbiased, 500 mA", set: { vbias: BIAS(0.5) } },
    ],
    readouts: [
      { id: "iq", label: "Quiescent current" },
      { id: "power", label: "Power of the loudest peak", hint: "As a sine wave of that peak, into 8 ohms" },
      { id: "dist", label: "Distortion in this sound", hint: "Everything except the signal, compared with the signal, over the whole sound" },
      { id: "heard", label: "Distortion as played", hint: "After any magnification" },
      { id: "loss", label: "Level lost, then restored", hint: "The comparison is matched in loudness, so this is not heard" },
    ],
    height: Sound.height,

    compute: function (p) {
      var stage = M.follower.create({ vbias: p.vbias, re: 0.22, load: 8, rail: 45 });
      var r = Sound.compare(stage.solve, volts(p.level), p.source, VMAX);
      r.iq = stage.iq;
      return r;
    },
    read: function (r, p) {
      return {
        iq: eng(r.iq, "A", 3, 1e-6), power: eng(r.volts * r.volts / 16, "W", 3),
        dist: Sound.distortion(r),
        heard: p.mode === 0 ? "none: this is the input" : p.mode === 2 ? "nothing else is played" : p.boost > 1 ? Sound.percent(100 * r.ratio * p.boost) + ", exaggerated" : "as above",
        loss: (20 * Math.log10(Math.max(r.gain, 1e-4))).toFixed(1).replace("-", "−") + " dB",
      };
    },
    describe: function (r) { return "Waveform and spectrum of the sound, with " + eng(r.iq, "A", 3, 1e-6) + " of quiescent current."; },

    setup: Sound.setup, draw: Sound.draw,
  });
})();

// Audio worklet around models/shaper.js, which the shortcode joins to the front of this file.
(function () {
  "use strict";
  var S = globalThis.AmpModels.shaper, FRAME = 4096;
  registerProcessor("amp-shaper", class extends AudioWorkletProcessor {
    constructor() {
      super();
      this.ch = [new S.Channel(), new S.Channel()];
      this.set = null;
      this.mix = [0, 1, 0];                      // input, amplifier, distortion alone: glide between them
      this.clean = new Float64Array(FRAME); this.amp = new Float64Array(FRAME); this.at = 0;
      this.port.onmessage = (e) => { this.set = e.data; };
    }
    process(inputs, outputs) {
      var c = this.set, input = inputs[0], out = outputs[0];
      if (!c || !input.length) return true;
      var n = out[0].length, a = this.a || (this.a = new Float64Array(n)), b = this.b || (this.b = new Float64Array(n));
      var m0 = this.mix.slice();
      for (var i = 0; i < out.length; i++) {
        this.ch[i].process(input[Math.min(i, input.length - 1)], c.volts, c.table, a, b);
        var m = m0.slice();
        for (var k = 0; k < n; k++) {
          for (var j = 0; j < 3; j++) m[j] += ((c.mode === j ? 1 : 0) - m[j]) * 0.002;
          var x = a[k] / c.volts, y = (b[k] - c.offset) / c.volts / c.gain;   // matched in loudness
          var e = (y - x) * c.boost;                                    // the distortion, magnified
          var s = m[0] * x + m[1] * (x + e) * c.trim + m[2] * e;
          out[i][k] = s > 1.4 ? 1.4 : s < -1.4 ? -1.4 : s;              // nothing gets louder than this
          if (i === 0) { this.clean[this.at + k] = a[k]; this.amp[this.at + k] = b[k]; }
        }
        if (i === out.length - 1) this.mix = m;
      }
      this.at += n;
      if (this.at >= FRAME) { this.at = 0; this.port.postMessage({ clean: this.clean, amp: this.amp }); }
      return true;
    }
  });
})();

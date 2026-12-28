// Sound for labs: built-in sounds, the player, and the waveform and spectrum drawings.
// The sound and the drawings come from the same samples. See models/shaper.js.
//
// A lab's compute() must return what compare() here returns, plus iq or anything else it needs.
// Its controls must include source, mode, and volume, which controls() supplies.
(function () {
  "use strict";
  var M = window.AmpModels, eng = window.AmpLab.eng, S = M.shaper;
  var RATE = 48000, FRAME = 4096, CEILING = 1.4;   // CEILING: also in worklets/shaper.js

  // --- Built-in sounds, one repeating stretch each, with a peak of 1 --------------
  function tone(f) {
    var x = new Float32Array(RATE);
    for (var n = 0; n < x.length; n++) x[n] = Math.sin(2 * Math.PI * f * n / RATE);
    return x;
  }
  function notes() {                             // plucked notes that die away, as real ones do
    var x = new Float32Array(8 * RATE), scale = [220, 261.63, 329.63, 392, 440, 329.63, 293.66, 196], top = 0;
    scale.forEach(function (f, k) {
      for (var n = 0; n < 2.4 * RATE; n++) {
        var t = n / RATE, env = Math.min(1, t / 0.004) * Math.exp(-2.6 * t) * Math.min(1, (2.4 - t) / 0.1), w = 2 * Math.PI * f * t;
        x[(k * RATE + n) % x.length] += env * (Math.sin(w) + 0.35 * Math.exp(-2 * t) * Math.sin(2 * w) + 0.12 * Math.exp(-4 * t) * Math.sin(3 * w));
      }
    });
    x.forEach(function (v) { top = Math.max(top, Math.abs(v)); });
    return x.map(function (v) { return v / top; });
  }
  function chord() {                             // A major, held: whole cycles of every note fit in 4 seconds
    var x = new Float32Array(4 * RATE), top = 0;
    [220, 277.25, 329.75].forEach(function (f, k) {
      [1, 0.25, 0.08].forEach(function (a, h) {
        for (var n = 0; n < x.length; n++) x[n] += a * Math.sin((h + 1) * (2 * Math.PI * f * n / RATE + 1.3 * k));
      });
    });
    x.forEach(function (v) { top = Math.max(top, Math.abs(v)); });
    return x.map(function (v) { return v / top; });
  }
  // For a tone, the average is taken over one finely divided cycle.
  var CYCLE = Float64Array.from({ length: 8192 }, function (_, n) { return Math.sin(2 * Math.PI * n / 8192); });
  var sources = [{ make: function () { return [tone(1000)]; }, spread: CYCLE }, { make: function () { return [tone(100)]; }, spread: CYCLE }, { make: function () { return [notes()]; } }, { data: null }, { make: function () { return [chord()]; } }];
  function samples(k) {                          // a missing file falls back to the notes
    var s = sources[k].data || sources[k].make ? sources[k] : sources[2];
    if (!s.data) { s.data = s.make(); s.rate = RATE; }
    if (!s.spread) {                             // up to 20,000 samples from the whole recording
      var x = s.data[0], step = Math.max(1, x.length / 20000);
      s.spread = new Float64Array(Math.floor(x.length / step));
      for (var n = 0; n < s.spread.length; n++) s.spread[n] = x[Math.floor(n * step)];
    }
    return s;
  }

  // --- Shared parts of a lab ----------------------------------------------------------
  function controls(o) {
    return [
      { id: "source", type: "select", label: "Sound", value: o.source, options: [[4, "Held chord"], [2, "Plucked notes"], [0, "1 kHz tone"], [1, "100 Hz tone"], [3, "My own file"]] },
      { id: "mode", type: "select", label: "Listen to", value: 1, options: [[0, "The input"], [1, "The amplifier"], [2, "The distortion alone"]] },
    ].concat(o.boost ? [{ id: "boost", type: "select", label: "Magnify the distortion", value: 1, options: [[1, "no"], [10, "10 times"], [100, "100 times"]] }] : [],
      [{ id: "volume", type: "range", label: "Listening volume", min: -50, max: -5, step: 1, value: -30, format: function (v) { return String(v).replace("-", "−") + " dB"; } }]);
  }
  // solve: any stage without memory. peak: volts for the loudest sample. vmax: the end of the table.
  function compare(solve, peak, source, vmax, half) {
    var r = { volts: peak, src: samples(source), table: S.table(solve, vmax, half) }, c = S.compare(r.src.spread, peak, r.table);
    r.ratio = c.ratio; r.gain = c.gain; r.offset = c.offset;
    r.match = Math.max(0.1, c.gain);               // never restore more than 20 dB
    return r;
  }
  // Distortion adds energy of its own. This takes it back, so that no setting plays louder.
  function trim(r, p) { var d = Math.min(100, r.ratio || 0) * (p.boost || 1); return 1 / Math.sqrt(1 + d * d); }
  // How much harder a recording must be driven, in dB, for its body to be affected like the
  // built-in chord. Recordings have peaks far above their body; 15 dB is the most allowed.
  function push(source) {
    var s = source === 3 && sources[3].data ? sources[3] : null;
    return s ? Math.round(2 * Math.min(15, Math.max(0, 20 * Math.log10(0.8 / s.body)))) / 2 : 0;
  }
  function percent(x) { return x < 0.001 ? "below 0.001%" : x < 100 ? x.toPrecision(2) + "%" : "over 100%"; }
  function distortion(r) {
    if (r.gain < 0.01) return "almost no output";
    return percent(100 * r.ratio) + (r.ratio > 1e-7 ? ", " + String(Math.round(20 * Math.log10(r.ratio))).replace("-", "−") + " dB" : "");
  }
  // Does the worklet's limit cut the sound that is played?
  function ceiling(r, p) {
    if (!p.mode) return false;
    return r.src.spread.some(function (x) {
      var v = x * r.volts, e = ((v - S.loss(r.table, v) - r.offset) / r.match / r.volts - x) * (p.boost || 1);
      return Math.abs(p.mode === 2 ? e : (x + e) * trim(r, p)) > CEILING;
    });
  }

  // --- The player: a lab's setup() ------------------------------------------------
  function setup(api) {
    var ctx = null, node = null, gain = null, player = null, playing = null, frame = null, starting = false;
    var row = api.row(), listen = api.button("Listen", row), pick = document.createElement("input"), note = document.createElement("span");
    listen.classList.add("lab-play");
    pick.type = "file"; pick.accept = "audio/*"; pick.setAttribute("aria-label", "Choose a sound file from this computer");
    note.className = "lab-note"; note.setAttribute("role", "status");
    row.appendChild(pick); row.appendChild(note);
    var warn = document.createElement("p");
    warn.className = "lab-warn"; warn.setAttribute("role", "status"); row.after(warn);

    function send(r, p) { if (node) node.port.postMessage({ table: r.table, volts: r.volts, gain: r.match, offset: r.offset, trim: trim(r, p), mode: p.mode, boost: p.boost || 1 }); }
    function level(db, over) { gain.gain.setTargetAtTime(db === null ? 0 : Math.pow(10, db / 20), ctx.currentTime, over); }
    function feed(src) {
      if (player) { player.stop(); player.disconnect(); }
      var b = ctx.createBuffer(src.data.length, src.data[0].length, src.rate);
      src.data.forEach(function (d, k) { b.copyToChannel(d, k); });
      player = ctx.createBufferSource(); player.buffer = b; player.loop = true;
      player.connect(node); player.start(0, (src.start || 0) / src.rate); playing = src;
    }
    function open() {
      if (ctx) return Promise.resolve();
      if (!window.AudioWorkletNode) return Promise.reject(new Error("this browser is too old"));
      ctx = new AudioContext({ sampleRate: RATE });
      ctx.resume();                              // at once: phones allow it only during the tap itself
      return ctx.audioWorklet.addModule(api.worklet).then(function () {
        node = new AudioWorkletNode(ctx, "amp-shaper", { outputChannelCount: [2] });
        node.port.onmessage = function (e) { frame = e.data; };
        gain = ctx.createGain(); gain.gain.value = 0;
        node.connect(gain); gain.connect(ctx.destination);
      }).catch(function (e) { ctx.close(); ctx = null; throw e; });
    }
    function stop() {
      api.live(false); listen.textContent = "Listen"; frame = null;
      if (!ctx) return;
      level(null, 0.03);
      var p = player, c = ctx; player = playing = null;
      setTimeout(function () { if (p) { p.stop(); p.disconnect(); } if (!player && ctx === c) c.suspend(); }, 250);
      api.repaint();
    }
    function start() {
      if (starting) return;
      starting = true; note.textContent = "";
      open().then(function () { return ctx.resume(); }).then(function () {
        send(api.result(), api.params); feed(api.result().src);
        level(api.params.volume, 0.15); listen.textContent = "Stop"; api.live(true);
      }).catch(function (e) { note.textContent = "Sound could not start: " + e.message; }).then(function () { starting = false; });
    }
    listen.addEventListener("click", function () { if (player) stop(); else start(); });
    window.addEventListener("pagehide", function () { if (player) stop(); });

    pick.addEventListener("change", function () {
      var f = pick.files[0];
      if (!f) return;
      note.textContent = "Reading " + f.name + "…";
      // decodeAudioData works on this computer. Nothing is sent anywhere.
      f.arrayBuffer().then(function (b) { return new OfflineAudioContext(1, 1, RATE).decodeAudioData(b); }).then(function (a) {
        var data = [], top = 0;
        for (var c = 0; c < Math.min(2, a.numberOfChannels); c++) data.push(a.getChannelData(c));
        data.forEach(function (d) { for (var n = 0; n < d.length; n++) top = Math.max(top, Math.abs(d[n])); });
        if (!top) throw new Error("the file is silent");
        data.forEach(function (d) { for (var n = 0; n < d.length; n++) d[n] /= top; });
        var loud = M.signal.loudest(data[0], a.sampleRate);
        note.textContent = f.name + (loud.start ? ", from its loudest part" : "");
        api.keeping(function () { sources[3] = { data: data, rate: a.sampleRate, start: loud.start, body: loud.body }; api.params.source = 3; });
      }).catch(function (e) { note.textContent = "That file could not be read" + (e.message ? ": " + e.message : "."); });
    });

    return {
      changed: function (r, p) {
        warn.textContent = ceiling(r, p) ? "The distortion is magnified so far that this page's own safety limit is clipping it too. Choose less for the true character." : "";
        if (p.source === 3 && !sources[3].data) note.textContent = "Choose a file. Until then, the plucked notes are used.";
        if (!player) return;
        send(r, p); level(p.volume, 0.05);
        if (r.src !== playing) feed(r.src);
      },
      frame: function (r) { return frame || preview(r); },
    };
  }

  // --- The drawing: a lab's draw() --------------------------------------------------
  // r.actual: show the output as it leaves the amplifier, not matched in level.
  function draw(g, r, phase, p, turns, live) {
    var f = live.frame(r), C = g.c, narrow = g.w < 560, wide = narrow ? g.w : (g.w - 24) / 2, high = narrow ? 262 : 284;
    // Waveform, held still by starting at a rising zero crossing.
    var x = f.clean, n0 = 1, span = [160, 1440, 720, 720, 960][p.source];
    while (n0 < x.length - span - 1 && !(x[n0 - 1] <= 0 && x[n0] > 0)) n0++;
    if (n0 >= x.length - span - 1) n0 = 0;
    var a = x.subarray(n0, n0 + span + 1), many = p.mode === 0 ? 1 : p.boost || 1, size = r.actual ? r.match : 1, top = 1e-3;
    var d = a.map(function (v, j) { return ((f.amp[n0 + j] - r.offset) / r.match - v) * many * size; });
    var b = a.map(function (v, j) { return r.actual ? f.amp[n0 + j] : v + (p.mode === 1 ? d[j] : d[j] / many); });
    for (var k = 0; k < a.length; k++) top = Math.max(top, Math.abs(a[k]), Math.abs(b[k]));
    var show = p.mode === 2 ? [{ y: d, color: C.red, name: "distortion" }] : [];
    g.plot({ x: 0, y: 0, w: wide, h: high }, { title: "Waveform", note: eng(span / r.src.rate, "s", 2) + (r.actual ? " across, actual volts" : " across, matched in level"), lo: -1.15 * top, hi: 1.15 * top, unit: "V", from: 0, to: 1 - 1.5 / a.length, phase: -1,
      series: [{ y: a, color: C.muted, dash: [5, 4], width: 1.4, name: "input" }, { y: b, color: C.green, name: p.mode === 1 && many > 1 ? "amplifier, distortion ×" + many : "amplifier" }].concat(show) });
    spectra(g, narrow ? { x: 0, y: 292, w: wide, h: 262 } : { x: wide + 24, y: 0, w: wide, h: high }, r, f, p);
  }

  // With no sound running, the same calculation is done on one stretch of the source.
  function preview(r) {
    if (r.preview) return r.preview;
    var x = r.src.data[0], n = FRAME + 600, at = r.src.start ? r.src.start + r.src.rate : Math.floor(x.length * 0.501), part = new Float64Array(n);
    for (var k = 0; k < n; k++) part[k] = x[(at + k) % x.length];
    var c = new Float64Array(n), a = new Float64Array(n);
    new S.Channel().process(part, r.volts, r.table, c, a);
    return (r.preview = { clean: c.subarray(600), amp: a.subarray(600) });
  }

  function spectra(g, b, r, f, p) {
    var C = g.c, top = b.y + 18, h = b.h - 34, left = b.x + 32, w = b.w - 32, floor = -120, rate = r.src.rate;
    var X = function (hz) { return left + w * Math.log10(hz / 50) / Math.log10(400); };
    g.text("Spectrum", b.x, b.y + 11, { bold: true });
    g.text("dB below the loudest peak", b.x + b.w, b.y + 11, { align: "right", size: 11, color: C.muted });
    [0, -30, -60, -90, -120].forEach(function (d) {
      var y = top + h * d / floor;
      g.line([[left, y], [left + w, y]], { color: C.grid, width: 1 });
      g.text(String(d).replace("-", "−"), left - 4, y + 4, { size: 10.5, align: "right", color: C.muted });
    });
    [[100, "100 Hz"], [1000, "1 kHz"], [10000, "10 kHz"]].forEach(function (t) {
      g.line([[X(t[0]), top], [X(t[0]), top + h]], { color: C.grid, width: 1 });
      g.text(t[1], X(t[0]), top + h + 13, { size: 10.5, align: "center", color: C.muted });
    });
    function trace(y, color, width) {
      var s = S.spectrum(y, r.volts), pts = [], n = y.length, col = -1, best = floor;
      for (var k = Math.ceil(50 * n / rate); k < n / 2 && k * rate / n <= 20000; k++) {
        var px = Math.floor(X(k * rate / n));    // the largest value in each column of pixels
        if (px !== col) { if (col >= 0) pts.push([col, top + h * best / floor]); col = px; best = floor; }
        best = Math.min(0, Math.max(best, s[k]));
      }
      g.line(pts, { color: color, width: width });
    }
    var many = p.mode === 0 ? 1 : p.boost || 1, d = f.amp.map(function (v, k) { return ((v - r.offset) / r.match - f.clean[k]) * many; });
    if (p.mode === 2) trace(d, C.red, 1.6);
    else trace(d.map(function (v, k) { return v + f.clean[k]; }), C.green, 1.6);
    trace(f.clean, C.muted, 1.1);
    g.text("input", left + w - 5, top + 12, { size: 11, align: "right", color: C.muted });
    g.text(p.mode === 2 ? "distortion alone" : "amplifier", left + w - 38, top + 12, { size: 11, align: "right", color: p.mode === 2 ? C.red : C.green });
  }

  window.AmpLab.sound = {
    controls: controls, compare: compare, push: push, percent: percent, distortion: distortion, setup: setup, draw: draw,
    height: function (w) { return w < 560 ? 560 : 300; },
  };
})();

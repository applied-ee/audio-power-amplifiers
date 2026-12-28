// thermal.js against class Stage in tools/bias/bias_model.py, and against the Bias Networks chapter.
"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const ref = require("./vectors.json");
const { Stage } = require("../../assets/js/lab/models/thermal.js");
const OK = { music: 0, rcs: 0.5, contact: 1, trim: 0, power: true };
const run = (s, seconds, f, each) => { for (let n = 0; n < Math.round(seconds / 0.05); n++) { s.step(0.05, { ...OK, ...f }); if (each) each(n); } return s; };

for (const [k, c] of ref.warming.entries()) {
  test(`warming case ${k + 1}, ${c.kind}: every temperature and current agrees with the Python model`, () => {
    const s = new Stage(c.kind === "device", c.cold); let row = 0;
    for (const [seconds, f] of c.parts) run(s, seconds, f, (n) => {
      if (n % 200 !== 199) return;
      const got = [s.i, s.junc, s.case, s.sink, s.sense, s.loop({ ...OK, ...f })];
      c.rows[row].forEach((v, j) => assert.ok(Math.abs(got[j] - v) <= 1e-6 * Math.max(1, Math.abs(v)), `row ${row}, value ${j}: ${got[j]} and ${v}`));
      row++;
    });
    assert.equal(row, c.rows.length);
  });
}

test("the table in Bias Networks: loud for 10 minutes, then quiet", () => {
  for (const [device, want] of [[false, [296, 284, 108]], [true, [165, 162, 115]]]) {
    const s = new Stage(device), got = [];
    for (const [seconds, f] of [[60, { music: 40 }], [534, { music: 40 }], [6, { music: 40 }], [60, {}]]) { run(s, seconds, f); got.push(1000 * s.i); }
    [got[0], got[1], got[3]].forEach((v, k) => assert.ok(Math.abs(v - want[k]) < 2.5, `${v} against ${want[k]}`));
  }
});

test("healthy at idle, nothing changes; heat in equals heat out", () => {
  const s = run(new Stage(), 3600, {});
  assert.ok(Math.abs(s.i - 0.118) < 1e-6 && Math.abs(s.sink - 2 * 45 * s.i) < 1e-3);
});

test("S below 1 settles, and S above 1 does not", () => {
  const small = { contact: 0.85 }, large = { contact: 0 };
  const a = run(new Stage(), 4 * 3600, small), was = a.i;
  assert.ok(a.loop({ ...OK, ...small }) < 1 && Math.abs(run(a, 3600, small).i / was - 1) < 1e-3, `S ${a.loop({ ...OK, ...small })}`);
  const b = run(new Stage(), 300, large);
  assert.ok(b.loop({ ...OK, ...large }) > 1); run(b, 600, large); assert.ok(b.junc > 175);
});

#!/usr/bin/env python3
"""Checks the bias table in "Class AB" with onsemi's MJL3281A and MJL1302A models.

One output pair, 0.22 ohm emitter resistors, +/-45 V, 8 ohm, no feedback. The bases are
driven by perfect voltage sources, as in tools/architectures/architecture_model.py, so
this tests the device law, and not the loading of the driver. The transfer curve is
SIMULATED by a DC sweep with every device at 27 C; the distortion is then worked out from the curve.

    python3 bias_table.py
"""
import bisect
import math
import os
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools", "architectures"))
import architecture_model as ideal      # noqa: E402
import run as ab                        # noqa: E402

LEVELS = (.01, .1, 1, 10, 100)


def deck(maker, drive, bias, control, rb=0):
    lib = ab.model("mjl3281a", maker) + "\n" + ab.model("mjl1302a", maker)
    return f"""* one output pair
{lib}
Vp vp 0 45
Vn vn 0 -45
Vin in 0 {drive}
Vb1 b1x in {bias}
Vb2 in b2x {bias}
R1 b1x b1 {rb + 1e-3}
R2 b2x b2 {rb + 1e-3}
Q1 vp b1 e1 Qmjl3281a
Q2 vn b2 e2 Qmjl1302a
RE1 e1 out 0.22
RE2 out e2 0.22
RL out 0 8
.options reltol=1e-6 abstol=1e-12 vntol=1e-10 temp=27
.control
set wr_singlescale
set numdgt=12
{control}
quit
.endc
.end
"""


def go(text):
    with tempfile.TemporaryDirectory() as tmp:
        out, f = os.path.join(tmp, "o"), os.path.join(tmp, "d.cir")
        open(f, "w").write(text.replace("OUT", out))
        r = subprocess.run([ab.NG, "-b", f], capture_output=True, text=True, timeout=100, stdin=subprocess.DEVNULL)
        if not os.path.exists(out):
            raise RuntimeError(r.stdout[-800:] + r.stderr[-800:])
        return [[float(x) for x in l.split()] for l in open(out)]


def quiescent(maker, bias, rb):
    """Mean idle current of the two devices, with the output held near zero by the load."""
    row = go(deck(maker, 0, bias, "op\nwrdata OUT v(e1,out) v(out,e2)", rb))[0]
    return (row[1] + row[2]) / 2 / .22


def find_bias(maker, iq, rb):
    lo, hi = .2, 1.2
    for _ in range(22):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if quiescent(maker, mid, rb) < iq else (lo, mid)
    return (lo + hi) / 2


def thd(iq, maker, rb=0):
    bias = find_bias(maker, iq, rb)
    fine = go(deck(maker, 0, bias, "dc Vin -2 2 0.002\nwrdata OUT v(out)", rb))
    wide = go(deck(maker, 0, bias, "dc Vin -43 43 0.02\nwrdata OUT v(out)", rb))

    def curve(rows):
        x, y = [r[0] for r in rows], [r[1] - r[0] for r in rows]     # the error is smoother than the output
        def f(v):
            k = min(max(bisect.bisect_left(x, v), 2), len(x) - 2)     # cubic through four points
            t = (v - x[k - 1]) / (x[k] - x[k - 1])
            a, b, c, d = y[k - 2:k + 2]
            return v + b + t * ((c - a) / 2 + t * (a - 2.5 * b + 2 * c - .5 * d + t * (1.5 * (b - c) + (d - a) / 2)))
        return f
    small, large = curve(fine), curve(wide)
    return [ideal.thd(small if ideal.peak(w) < 1.9 else large, ideal.peak(w)) for w in LEVELS]


if __name__ == "__main__":
    jobs = [(iq, kind) for iq in (.01, .025, .118, .5) for kind in ("ideal", "corrected", "as published", "corrected, 2.2 ohm in each base")]

    def one(j):
        iq, kind = j
        if kind == "ideal":
            f = ideal.Follower(iq)
            return j, [ideal.thd(f.out, ideal.peak(w)) for w in LEVELS]
        return j, thd(iq, kind == "as published", 2.2 if "2.2" in kind else 0)
    print("idle mA, models: THD % at", *(f"{w:g} W" for w in LEVELS))
    with ThreadPoolExecutor(4) as p:
        for (iq, kind), r in p.map(one, jobs):
            print(f"  {iq * 1000:.0f} {kind:32}", " ".join(f"{x:.4f}" for x in r))

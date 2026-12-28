#!/usr/bin/env python3
"""Distortion of the voltage stage alone, for "Voltage Amplification Stage (VAS)".

The real input stage of the Class AB design (KSC1845 pair, KSA992 mirror) drives three
voltage stages. The output stage is replaced by a perfect buffer, so what is left is the
input stage and the VAS. SIMULATED in ngspice at 40 V peak, 100 pF, +/-47.1 V.

    python3 vas_test.py
"""
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import run as ab                        # noqa: E402

STAGE = {
    "simple": "Q7 vas c1 e7 MMBTA92\nR12 vp e7 47",
    "follower": "Q6 0 c1 b7 KSA992\nR11 vp b7 2.2k\nQ7 vas b7 e7 MMBTA92\nR12 vp e7 47",
    "cascode": "Q7 m c1 e7 KSA992\nR12 vp e7 47\nQ7b vas k m MMBTA92\nVk vp k 2.2",
}


def lib(name, **change):
    text = ab.model(name, False)
    for k, v in change.items():
        text, n = re.subn(rf"(?i)\b{k}(\s*=\s*)[0-9.eE+-]+", rf"{k}\g<1>{v}", text)
        assert n, (name, k)
    return text


def distortion(kind, f, load="", rg=806, extra="", **vas):
    t = 1 / f
    libs = "\n".join([lib("ksc1845"), lib("ksa992"), lib("mmbta92", **vas), lib("mmbta42lt1")])
    peak = 40 / (1 + 22e3 / rg)
    deck = f"""* voltage stage test
{libs}
Vp vp 0 47.1
Vn vn 0 -47.1
Vin b1 0 sin(0 {peak:.8g} {f})
Q1 c1 b1 e1 KSC1845
Q2 c2 fb e2 KSC1845
R3 e1 t 100
R4 e2 t 100
It t vn 2m
Q4 c2 c2 e4 KSA992
Q5 c1 c2 e5 KSA992
R8 vp e4 68
R9 vp e5 68
{STAGE[kind]}
Il vas vn 5.3m
C5 vas c1 100p
{load}
Eb out 0 vas 0 1
R31 out fb 22k
R32 fb g1 {rg}
Vg g1 0 0
{extra}
{ab.FINE}
.control
set wr_singlescale
set numdgt=12
tran {t / 2000:.6g} {3 * t:.10g} 0 {t / 2000:.6g}
wrdata OUT v(out)
quit
.endc
.end
"""
    with tempfile.TemporaryDirectory() as tmp:
        out, d = os.path.join(tmp, "o"), os.path.join(tmp, "d.cir")
        open(d, "w").write(deck.replace("OUT", out))
        r = subprocess.run([ab.NG, "-b", d], capture_output=True, text=True, timeout=100, stdin=subprocess.DEVNULL)
        rows = [[float(x) for x in l.split()] for l in open(out)] if os.path.exists(out) else []
    if not rows or rows[-1][0] < 2.999 * t:
        raise RuntimeError(r.stdout[-600:] + r.stderr[-600:])
    n, k, w = 4096, 0, []
    for m in range(n):
        x = (2 + m / n) * t
        while rows[k + 1][0] < x:
            k += 1
        a, b = rows[k], rows[k + 1]
        w.append(a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0]))
    h = ab.harmonics(ab.settle(w))
    return 100 * sum(x * x for x in h[1:]) ** .5 / h[0], 100 * h[1] / h[0], 100 * h[2] / h[0]


FREQ = (100, 1e3, 5e3, 1e4, 2e4)

if __name__ == "__main__":
    cases = [("simple", {}), ("simple, Early effect removed", dict(VAF=1e6)), ("simple, junction capacitance nearly removed", dict(CJC="0.01p")),
             ("simple, both removed", dict(VAF=1e6, CJC="0.01p")), ("follower", {}), ("cascode", {}), ("simple, 40k load", dict(load="RL vas 0 40k"))]
    jobs = [(n, f, kw) for n, kw in cases for f in FREQ]
    got = {(n, f): x for (n, f, _), x in zip(jobs, ab.pool(lambda j: distortion(j[0].split(",")[0], j[1], **j[2]), jobs))}
    print("THD % (2nd, 3rd) at", *(f"{f:g} Hz" for f in FREQ))
    for n, _ in cases:
        print(f"  {n:44}", "  ".join("{:.5f} ({:.5f}, {:.5f})".format(*got[n, f]) for f in FREQ))

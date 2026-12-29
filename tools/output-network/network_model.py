#!/usr/bin/env python3
"""Output coil and Zobel network, used by "Output Networks".

Standard library only. Adds an output network and awkward loads to the loop in
tools/compensation/compensation_model.py (89 pF Miller capacitor). The output
stage's own impedance is 0.29 ohm plus an assumed 0.1 uH, which stands for its
rise with frequency. Small signals only. Not a measurement, not a SPICE run.

    python3 network_model.py           print the chapter's numbers
    python3 network_model.py --margin  phase margin against load capacitance
    python3 network_model.py --step    voltage at the loudspeaker after a step
"""
import cmath
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "compensation"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "loudspeaker-load"))
import compensation_model as cm      # noqa: E402
from load_model import loudspeaker   # noqa: E402

R0, L0 = 0.29, 0.1e-6
par = lambda *z: 1 / sum(1 / x for x in z)
db = lambda x: 20 * math.log10(abs(x))


def load(s, r=8.0, c=0.0, speaker=False):
    y = 1 / loudspeaker(s.imag / 2 / math.pi) if speaker else (1 / r if r else 1e-6)
    return 1 / (y + s * c)


def parts(f, coil=2e-6, rd=10.0, zob=(10.0, 0.1e-6), after=False, **k):
    """Impedance seen by the output stage, and the fraction of its voltage that reaches the load."""
    s = 2j * math.pi * f
    zl = load(s, **k)
    zz = zob[0] + 1 / (s * zob[1]) if zob else 1e9
    zc = par(s * coil + 0.01, rd) if coil and rd else s * coil + 0.01 if coil else 0
    if after:
        end = par(zl, zz)
        return zc + end, end / (zc + end)
    return par(zz, zc + zl), zl / (zc + zl)


def loop(f, p_out=cm.P_OUT, comp=None, **k):
    """comp holds the compensation, such as dict(cc=47e-12) or dict(tee=cm.TEE)."""
    s = 2j * math.pi * f
    z, _ = parts(f, **k)
    base = cm.loop(f, p_out=p_out, **(comp or {})) / (cm.R_LOAD / (cm.R_LOAD + cm.R_OUT))
    return base * z / (z + R0 + s * L0)


def margin(**k):
    """Smallest phase margin over every crossing of a loop gain of one, phase unwrapped."""
    prev, phase, f, worst, at = None, 0.0, 1e3, None, None
    while f < 5e7:
        t = loop(f, **k)
        phase = math.degrees(cmath.phase(t)) if prev is None else phase + math.degrees(cmath.phase(t / prev))
        if prev is not None and (abs(prev) - 1) * (abs(t) - 1) < 0 and (worst is None or 180 + phase < worst):
            worst, at = 180 + phase, f
        prev, f = t, f * 1.01
    return worst, at


def out(f, p_out=cm.P_OUT, comp=None, **k):
    t = loop(f, p_out, comp, **k)
    return t / (1 + t) * parts(f, **k)[1]


def turns(**k):
    """How many times 1 + loop gain circles zero: the number of growing poles (Nyquist)."""
    total, prev, f = 0.0, None, 1e-1
    while f < 1e10:
        v = 1 + loop(f, **k)
        total += cmath.phase(v / prev) if prev else 0
        prev, f = v, f * 1.002
    return round(-total / math.pi)


def growing(**k):
    """The growing pole, by Newton's method on 1 + loop gain = 0: (frequency in Hz, rate in 1/s), or None."""
    if turns(**k) < 1:
        return None
    for j in range(60):
        for tilt in (0.02, 0.1, 0.3, 0.7):
            f = 5e4 * 1.1 ** j * (1 - 1j * tilt)         # s = 2j pi f, so a negative imaginary part grows
            try:
                for _ in range(60):
                    h = f * 1e-6
                    v = 1 + loop(f, **k)
                    d = v * 2 * h / (loop(f + h, **k) - loop(f - h, **k))
                    f -= d
                    if abs(d) < 1e-12 * abs(f):
                        break
                s = 2j * math.pi * f
                if abs(1 + loop(f, **k)) < 1e-7 and s.real > 0 and s.imag > 0:
                    return s.imag / 2 / math.pi, s.real
            except (ZeroDivisionError, OverflowError):
                pass
    raise ValueError("a growing pole exists but was not found")


def step(times, n=2600, **k):
    """By numerical inversion. A loop close to oscillation needs a larger n, because its peak is so narrow."""
    lo, hi = 500.0, 2e7
    fs = [lo * (hi / lo) ** (j / n) for j in range(n + 1)]
    re = [out(f, **k).real for f in fs]
    r = []
    for t in times:
        tot = 4 * lo * t * re[0]
        for j in range(n):
            w0, w1 = 2 * math.pi * fs[j], 2 * math.pi * fs[j + 1]
            wm = (w0 + w1) / 2
            tot += 2 / math.pi * (re[j] + re[j + 1]) / 2 * math.sin(wm * t) / wm * (w1 - w0)
        r.append(tot)
    return r


BARE, FULL, ZOB = dict(coil=0, zob=None), dict(), dict(coil=0)


def numbers():
    r = lambda x, n=1: round(x, n)
    kinds = (("nothing", BARE), ("Zobel only", ZOB), ("coil+R only", dict(zob=None)), ("both", FULL), ("both, Zobel after", dict(after=True)), ("coil, no R", dict(rd=None)), ("Marantz 2 uH, 2.2 ohm", dict(rd=2.2)), ("Onkyo 0.8 uH, no R", dict(coil=.8e-6, rd=None, zob=(8, .047e-6), after=True)), ("Carver two Zobels", dict(coil=0, zob=(5, .094e-6))), ("0.8 uH", dict(coil=.8e-6)), ("5 uH", dict(coil=5e-6)))
    for name, n in kinds:
        print(f"{name:20s}", {f"{ohm or 'open'}//{c*1e6:g}uF": tuple(r(x) for x in (margin(r=ohm, c=c, **n)[0], margin(r=ohm, c=c, **n)[1] / 1e3)) for ohm, c in ((8, 0), (8, .1e-6), (8, .47e-6), (8, 1e-6), (8, 2e-6), (0, .1e-6), (0, 1e-6))})
        print(" " * 20, "speaker", r(margin(speaker=True, **n)[0]), "speaker + 0.1 uF", r(margin(speaker=True, c=.1e-6, **n)[0]))
    print("response at 20 kHz re 1 kHz, dB:")
    for l in (0, .8e-6, 2e-6, 5e-6):
        print("  uH", l * 1e6, {o: r(db(out(2e4, coil=l, r=o) / out(1e3, coil=l, r=o)), 2) for o in (8, 4, 2)}, "ohm at 20 kHz", r(2 * math.pi * 2e4 * l, 2), "damping factor", r(8 / abs(2j * math.pi * 2e4 * l + .02)))
    ts = [i * .1e-6 for i in range(1, 300)]
    for name, k in (("8//2uF both", dict(c=2e-6)), ("8//2uF no R", dict(c=2e-6, rd=None)), ("8//2uF 2.2 ohm", dict(c=2e-6, rd=2.2)), ("2uF alone both", dict(r=0, c=2e-6)), ("2uF alone no R", dict(r=0, c=2e-6, rd=None)), ("1uF alone both", dict(r=0, c=1e-6))):
        pk = max((db(out(1e4 * 1.02 ** j, **k)), 1e4 * 1.02 ** j / 1e3) for j in range(250))
        print("  ", name, "overshoot %", r(100 * (max(step(ts, **k)) - 1), 0), "peak dB, kHz", [r(x) for x in pk])
    for name, k in (("no compensation", dict(comp=dict(cc=0))), ("no network, 0.47 uF", dict(BARE, c=.47e-6)), ("no network, 2 uF", dict(BARE, c=2e-6)), ("coil without R, 0.1 uF alone", dict(rd=None, r=0, c=.1e-6)), ("both, 2 uF", dict(c=2e-6))):
        g = growing(**k)
        print("  ", name, "oscillates at kHz, doubling every us" if g else "is stable", (r(g[0] / 1e3), r(math.log(2) / g[1] * 1e6, 2)) if g else "")
    print("Zobel watts, 10 ohm 0.1 uF, 28.3 V:", {f: r(800 / (10 ** 2 + (1 / (2 * math.pi * f * .1e-6)) ** 2) * 10, 2) for f in (1e3, 2e4, 5e4, 1e5)}, "| 10 V at 500 kHz", r(100 / (100 + (1 / (2 * math.pi * 5e5 * .1e-6)) ** 2) * 10))
    for n, v, rz, c in (("Marantz", 24.5, 10, .1e-6), ("Onkyo", 25.3, 8, .047e-6), ("Carver each", 40, 10, .047e-6)):
        x = 1 / (2 * math.pi * 2e4 * c)
        print("  ", n, "W at 20 kHz", r(v * v / (rz * rz + x * x) * rz, 2), "corner kHz", r(1 / (2 * math.pi * rz * c) / 1e3, 0))
    print("coil+R takes over: kHz where wL = 10 ohm at 2 uH", r(10 / (2 * math.pi * 2e-6) / 1e3, 0), "Marantz 2.2 ohm", r(2.2 / (2 * math.pi * 2e-6) / 1e3, 0))
    d, w = 13.5 / 25.4, 1.5 / 25.4        # mean diameter 13.5 mm, 1.5 mm wire, close wound
    for n in (8, 10, 12, 14, 16, 18, 20):
        a, ln = d / 2, n * w
        print("   turns", n, "uH", r(a * a * n * n / (9 * a + 10 * ln), 2), "length mm", n * 1.5, "mohm", r(.0172 * math.pi * .0135 * n / (math.pi * .75 ** 2) * 1e3))


BLUE, RED, GREEN = "#2563eb", "#dc2626", "#16a34a"
text = cm.text


def marginplot():
    x, y = lambda c: 60 + 500 * math.log10(c / 1e-9) / 4, lambda p: 40 + (90 - p) * 2
    ticks = ((1e-9, "1 nF"), (1e-8, "10 nF"), (1e-7, "0.1 µF"), (1e-6, "1 µF"), (1e-5, "10 µF"))
    b = [cm.grid(60, 560, 40, 260, [x(c) for c, _ in ticks], [y(p) for p in (90, 60, 30, 0, -20)]), f'<path d="M60 {y(0)}H560" stroke-width="1.6"/>']
    for k, c in ((BARE, RED), (ZOB, GREEN), (FULL, BLUE)):
        b.append(cm.path([(x(q), max(40, min(260, y(margin(r=8, c=q, **k)[0])))) for q in (1e-9 * 10 ** (j / 20) for j in range(81))], c))
    b += [text(x(c), 278, n, "middle") for c, n in ticks] + [text(52, y(p) + 4, f"{p}°".replace("-", "−"), "end") for p in (90, 60, 30, 0, -20)]
    b += [text(60, 24, "Phase margin"), text(560, 298, "Capacitance in parallel with 8 Ω", "end"), text(60, 324, "No network", fill=RED), text(160, 324, "Zobel only", fill=GREEN), text(250, 324, "Zobel, coil and resistor", fill=BLUE)]
    cm.frame(600, 336, "Phase margin against load capacitance: without a network it collapses, with the coil it stays high", b)


def stepplot():
    x, y = lambda t: 60 + 500 * t / 30, lambda v: 250 - 100 * v
    b = [cm.grid(60, 560, 30, 250, [x(t) for t in range(0, 31, 5)], [y(v) for v in (0, .5, 1, 1.5, 2)])]
    ts = [.15 * k for k in range(1, 201)]
    for k, c in ((dict(rd=None), RED), (dict(), BLUE), (dict(rd=2.2), GREEN)):
        b.append(cm.path([(60, 250)] + [(x(t), max(30, y(v))) for t, v in zip(ts, step([t * 1e-6 for t in ts], r=8, c=2e-6, **k))], c))
    b += [text(x(t), 268, f"{t} µs", "middle") for t in range(0, 31, 5)] + [text(52, y(v) + 4, f"{100*v:.0f}%", "end") for v in (0, .5, 1, 1.5, 2)]
    b += [text(60, 20, "Voltage at the loudspeaker terminals"), text(60, 296, "Coil alone", fill=RED), text(150, 296, "Coil with 10 Ω across it", fill=BLUE), text(330, 296, "Coil with 2.2 Ω across it", fill=GREEN)]
    cm.frame(600, 308, "Step response at the terminals into 8 ohms and 2 microfarads: the bare coil rings longest, and a 2.2 ohm resistor settles it best", b)


if __name__ == "__main__":
    {"--margin": marginplot, "--step": stepplot}.get((sys.argv + [""])[1], numbers)()

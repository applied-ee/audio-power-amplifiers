#!/usr/bin/env python3
"""Calculated examples for "Alternative Architectures".

Standard library only. Idealized parts with assumed round values; the
loudspeaker is the model from tools/loudspeaker-load. Not measurements.

    python3 alternatives_model.py             print the chapter's numbers
    python3 alternatives_model.py --drive     loudspeaker level against output impedance
    python3 alternatives_model.py --cancel    feedback and feedforward error reduction
"""
import cmath
import math
import pathlib
import sys

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path += [str(HERE), str(HERE.parent / "loudspeaker-load"), str(HERE.parent / "feedback")]
import load_model                                                     # noqa: E402
import feedback_model                                                 # noqa: E402
from architecture_model import BLUE, GREEN, RED, frame, line, text    # noqa: E402

RL = 8.0


def db(x):
    return 20 * math.log10(abs(x))


def level(z, zout):
    """Level at the loudspeaker relative to an 8 ohm resistor on the same amplifier."""
    return db(z / RL) if zout is None else db(z / (z + zout) * (RL + zout) / RL)


def feedforward(f, gain_error=0.01, delay=100e-9):
    """Error left after subtracting an imperfect copy of it, in dB of reduction."""
    return -db(1 - (1 - gain_error) * cmath.exp(-2j * math.pi * f * delay))


def feedback(f):
    return db(1 + feedback_model.loop(f))


def dumper(f, l, r=500.0, c=120e-12, r3=47.0, load=RL):
    """Output from 1 V of dumper error, high-gain Class A amplifier.

    Summing node: s c Va + Vd / r = 0. Load node: (Va-Vo)/r3 + (Vd-Vo)/(s l) = Vo/load.
    """
    s = 2j * math.pi * f
    va = -1 / (r * s * c)
    return abs((va / r3 + 1 / (s * l)) / (1 / r3 + 1 / (s * l) + 1 / load))


def tables():
    r = lambda x, n=2: round(x, n)
    ratio = math.sqrt(6600 / RL)
    v = math.sqrt(100 * 6600)
    print("transformer 6.6k:8 ratio", r(ratio, 1), "primary V RMS", r(v), "peak", r(v * 2 ** .5), "per plate", r(v / 2 ** .5), "peak mA", r(1000 * v * 2 ** .5 / 6600))
    print("primary inductance whose reactance is 6.6k at 20 Hz: H", r(6600 / (2 * math.pi * 20), 1))
    zs = [abs(load_model.loudspeaker(f)) for f in range(20, 20001)]
    print("model |Z| min/max", r(min(zs), 1), r(max(zs), 1))
    for zo in (0.16, 2.0, None):
        ls = [level(load_model.loudspeaker(f), zo) for f in range(20, 20001)]
        print("Zout", zo, "level range dB", r(min(ls)), r(max(ls)), "spread", r(max(ls) - min(ls)))
    print("coil heating +100 C: resistance x", r(1 + 0.0039 * 100), "voltage-drive loss dB", r(db((5.8 * 1.39 + 0) / 5.8)))
    c = 1 / (2 * math.pi * 500e3 * (2200 + 28.28 * 25))
    print("current feedback, C pF", r(c * 1e12), "bandwidth kHz at gain 2, 10, 28.28:", [r(1e-3 / (2 * math.pi * c * (2200 + g * 25))) for g in (2, 10, 28.28)],
          "voltage feedback:", [r(500 * 28.28 / g) for g in (2, 10, 28.28)])
    print("cancellation dB for gain error 10,5,1,0.1 %:", [r(-db(e), 1) for e in (.1, .05, .01, .001)],
          "phase 10, 1, 0.1 deg:", [r(-db(1 - cmath.exp(1j * math.radians(d))), 1) for d in (10, 1, .1)])
    for f in (100, 1e3, 5e3, 10e3, 20e3, 50e3, 100e3):
        print(f, "Hz feedback", r(feedback(f), 1), "feedforward", r(feedforward(f), 1), "both", r(feedback(f) + feedforward(f), 1))
    l = 500 * 47 * 120e-12
    print("balance inductor uH", r(l * 1e6))
    for k in (1, 1.05, 1.2):
        print("inductor x", k, "dumper error at the load dB", [r(db(dumper(f, k * l) + 1e-12), 1) for f in (1e3, 20e3)])


def grid(xs, ys, x, y, x0, x1, y0, y1):
    return '<path d="' + "".join(f"M{x(a):.0f} {y0}V{y1}" for a in xs) + "".join(f"M{x0} {y(b):.0f}H{x1}" for b in ys) + '" stroke-width="0.6" opacity="0.3"/>'


def drive():
    x = lambda f: 70 + 490 * math.log10(f / 20) / 3
    y = lambda d: 40 + (20 - d) * 9
    b = [grid((20, 100, 1e3, 1e4, 2e4), (20, 10, 0, -5), x, y, 70, 560, 40, 265)]
    fs = [20 * 10 ** (3 * k / 240) for k in range(241)]
    for zo, c in ((0.16, BLUE), (2.0, GREEN), (None, RED)):
        b.append(line([(x(f), y(level(load_model.loudspeaker(f), zo))) for f in fs], c))
    b += [text(62, y(d) + 4, f"{d} dB".replace("-", "−"), "end") for d in (20, 10, 0, -5)]
    b += [text(x(f), 283, s, "middle") for f, s in ((20, "20 Hz"), (100, "100"), (1e3, "1k"), (1e4, "10k"))]
    b += [text(70, 26, "Voltage across the loudspeaker, relative to an 8 Ω resistor")]
    b += [text(70, 310, "0.16 Ω output impedance", fill=BLUE), text(265, 310, "2 Ω", fill=GREEN), text(330, 310, "Current source", fill=RED)]
    frame(600, 325, "Voltage across a modeled loudspeaker: flat from a low output impedance, a few decibels of variation from 2 ohms, and a large bass peak from a current source", b)


def cancel():
    x = lambda f: 70 + 490 * math.log10(f / 100) / 4
    y = lambda d: 280 - 3 * d
    b = [grid((100, 1e3, 1e4, 1e5, 1e6), (0, 20, 40, 60, 80), x, y, 70, 560, 40, 280)]
    b.append(f'<path d="M{x(2e4):.0f} 40V280" stroke-dasharray="3 4" stroke-width="1" opacity="0.7"/>')
    fs = [100 * 10 ** (4 * k / 160) for k in range(161)]
    for fn, c in ((feedback, BLUE), (feedforward, RED)):
        b.append(line([(x(f), min(280, y(fn(f)))) for f in fs], c))
    b += [text(62, y(d) + 4, f"{d} dB", "end") for d in (0, 20, 40, 60, 80)]
    b += [text(x(f), 298, s, "middle") for f, s in ((100, "100 Hz"), (1e3, "1 kHz"), (1e4, "10 kHz"), (2e4, "20"), (1e5, "100 kHz"), (1e6, "1 MHz"))]
    b += [text(70, 26, "Reduction of the output stage's error"), text(70, 325, "Feedback", fill=BLUE), text(150, 325, "Feedforward, 1% mismatch and 100 ns delay", fill=RED)]
    frame(600, 340, "Error reduction against frequency: feedback is stronger at low frequency and falls steadily, feedforward is constant until its timing error takes over", b)


if __name__ == "__main__":
    {"--drive": drive, "--cancel": cancel}.get(sys.argv[-1], tables)()

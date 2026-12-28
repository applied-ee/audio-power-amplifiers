#!/usr/bin/env python3
"""Input-pair behavior, used by "Input Stage".

Standard library only. Ideal exponential and square-law devices, a perfect
current mirror, and an ideal VAS whose only compensation is one capacitor.
Every stage is given the capacitor that puts the loop's crossover at 500 kHz, as
in tools/feedback/, at the running example's gain of 28.3. Nothing here is a measurement or SPICE run.

    python3 input_model.py           print the chapter's numbers
    python3 input_model.py --steer   current steering against input voltage
    python3 input_model.py --thd     calculated distortion against frequency
"""
import math
import sys

K, Q, T = 1.380649e-23, 1.602177e-19, 298.15
VT = 0.02585
GAIN, FC, PEAK_OUT = 28.28, 500e3, 40.0
PEAK_IN = PEAK_OUT / GAIN
GM_JFET = 0.018     # 2SK389 at 2 mA, read by eye from Toshiba's curve


def bipolar(y, tail, re):
    """Differential voltage needed to steer a fraction y of the tail current."""
    return 2 * VT * math.atanh(y) + y * tail * re


def jfet(y, tail, gm):
    """Square-law pair; vov is the gate overdrive at balance."""
    vov = tail / gm
    return vov * math.copysign(math.sqrt(2 - 2 * math.sqrt(1 - y * y)), y)


# name: (inverse function, tail A, transconductance at balance S, usable share of tail)
def stages():
    gm = lambda tail, re: 1 / (2 * VT / tail + re)
    return {
        "bipolar 2 mA": (lambda y: bipolar(y, 2e-3, 0), 2e-3, gm(2e-3, 0)),
        "bipolar 2 mA + 100 ohm": (lambda y: bipolar(y, 2e-3, 100), 2e-3, gm(2e-3, 100)),
        "bipolar 4 mA": (lambda y: bipolar(y, 4e-3, 0), 4e-3, gm(4e-3, 0)),
        "bipolar 4 mA + 43 ohm": (lambda y: bipolar(y, 4e-3, 42.6), 4e-3, gm(4e-3, 42.6)),
        "JFET 4 mA": (lambda y: jfet(y, 4e-3, GM_JFET), 4e-3, GM_JFET),
    }


def slope(f, y0):
    h = 1e-5
    return (f(y0 + h) - f(y0 - h)) / (2 * h)


def distortion(name, freq, y0=0.0, n=720):
    """THD at the output for 40 V peak. y0 is the resting imbalance, -1 to 1.

    The output is taken as a pure sine. The VAS capacitor then demands a sine of
    current, and the harmonics in the voltage that steers it appear at the
    output multiplied by the closed-loop gain, less the loop's own roll-off.
    """
    f, tail, _ = stages()[name]
    c = tail / slope(f, y0) / (2 * math.pi * FC * GAIN)
    y = c * 2 * math.pi * freq * PEAK_OUT / tail
    if abs(y0) + y >= 1:
        return None
    v = [f(y0 + y * math.sin(2 * math.pi * k / n)) for k in range(n)]
    total = {}
    for h in range(2, 8):
        a = 2 / n * sum(x * math.sin(2 * math.pi * h * k / n) for k, x in enumerate(v))
        b = 2 / n * sum(x * math.cos(2 * math.pi * h * k / n) for k, x in enumerate(v))
        total[h] = math.hypot(a, b) / math.hypot(1, h * freq / FC) / PEAK_IN * 100
    return math.sqrt(sum(x * x for x in total.values())), total[2], total[3]


def density(r):
    return math.sqrt(4 * K * T * r)


def numbers():
    r = lambda x, n=2: round(x, n)
    print("signal slope for 40 V peak at 20 kHz, V/us:", r(2 * math.pi * 20e3 * PEAK_OUT / 1e6))
    print("stage: gm mS | C pF for 500 kHz | slew V/us | error peak mV at 1 k, 20 kHz | THD % (all, 2nd, 3rd) at 1, 10, 20 kHz")
    for name, (f, tail, gm) in stages().items():
        c = gm / (2 * math.pi * FC * GAIN)
        y = lambda fr: c * 2 * math.pi * fr * PEAK_OUT / tail
        print("  ", name, "|", r(gm * 1e3, 1), "|", r(c * 1e12, 0), "|", r(tail / c / 1e6, 1), "|", r(1e3 * f(y(1e3))), y(2e4) < 1 and r(1e3 * f(y(2e4)), 1),
              "| share of tail", r(y(2e4)), "|", [[f"{x:.2g}" for x in distortion(name, fr) or ()] for fr in (1e3, 1e4, 2e4)])
    print("imbalance: share in one side, volts mV between inputs, THD % at 20 kHz (all, 2nd, 3rd)")
    for s in (0.5, 0.51, 0.55, 0.6, 0.7):
        y0 = 2 * s - 1
        for n in ("bipolar 2 mA", "bipolar 2 mA + 100 ohm"):
            d = distortion(n, 2e4, y0)
            print("  ", s, n, r(1e3 * stages()[n][0](y0), 1), d and [f"{x:.2g}" for x in d])
    print("bipolar 99% steered at mV:", r(1e3 * bipolar(0.98, 2e-3, 0), 0), "| 90%:", r(1e3 * bipolar(0.8, 2e-3, 0), 0),
          "| with 100 ohm 99%:", r(1e3 * bipolar(0.98, 2e-3, 100), 0), "| JFET fully:", r(1e3 * jfet(1, 4e-3, GM_JFET), 0))
    print("tail resistor from -45 V for 2 mA:", r(44.4 / 2, 1), "k | change for 1.41 V common mode, uA:", r(1.414 / 22.2e3 * 1e6, 0), "| for 1 V of ripple:", r(1 / 22.2e3 * 1e6, 0))
    ib = 1e-3 / 400
    print("base current at gain 400, uA:", ib * 1e6, "| across 22k mV:", r(ib * 22e3 * 1e3, 0), "| gate 1 nA across 1M mV:", 1e-9 * 1e6 * 1e3)
    print("noise nV/rtHz, pair only: ", end="")
    en_b = math.sqrt(2) * math.sqrt(2 * K * T * VT / 1e-3)
    en_d, en_j, inn = math.hypot(en_b, density(200)), math.sqrt(2) * 0.9e-9, math.sqrt(2 * Q * ib)
    print("bipolar", r(en_b * 1e9), "| +100 ohm", r(en_d * 1e9), "| JFET", r(en_j * 1e9), "| base shot pA", r(inn * 1e12))
    for rs in (100, 12.5e3):
        print("   with source", rs, "alone", r(density(rs) * 1e9), {n: r(1e9 * math.sqrt(density(rs) ** 2 + e * e + (i * rs) ** 2), 1)
              for n, e, i in (("bipolar", en_b, inn), ("+100", en_d, inn), ("JFET", en_j, 0))})
    print("Onkyo: tail source mA", r(1.8 / 430 * 1e3), "| cascode bias mA", r((22.3 - 6.36) / 56e3 * 1e3), "| pair mA", r(1.8 / 430 * 1e3 - (22.3 - 6.36) / 56e3 * 1e3),
          "| 22k drop V", r((22.3 - 6.36) / 56e3 * 22.15e3), "| VAS mA", r(1.8 / 560 * 1e3))
    g = 1 + 68 / 0.36
    print("  gain", r(g, 0), "| 20 mV mismatch at output V", r(0.02 * g, 1), "| servo +/-4 V moves output V", 4 * 68 / 68, "= input mV", r(4 / g * 1e3, 1),
          "| crossover MHz from 12 pF", r(GM_JFET / (2 * math.pi * 12e-12 * g) / 1e6, 2), "| 12 pF slew if only the tail mattered", r(3.9e-3 / 12e-12 / 1e6, 0), "| needs mA at 25.3 V rms 20 kHz", r(12e-12 * 2 * math.pi * 2e4 * 35.8 * 1e3, 3))


BLUE, RED, GREEN = "#2563eb", "#dc2626", "#16a34a"


def text(x, y, s, a="start", fill="currentColor"):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{a}" fill="{fill}" stroke="none">{s}</text>'


def path(pts, color, extra=""):
    return f'<path d="M{"L".join(f"{x:.1f} {y:.1f}" for x, y in pts)}" stroke="{color}" stroke-width="2.2"{extra}/>'


def frame(w, h, label, body):
    print(f'<svg viewBox="0 0 {w} {h}" width="{w}" role="img" aria-label="{label}" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">')
    print("\n".join(body))
    print("</svg>")


def grid(x0, x1, y0, y1, xs, ys):
    d = "".join(f"M{x:.0f} {y0}V{y1}" for x in xs) + "".join(f"M{x0} {y:.0f}H{x1}" for y in ys)
    return f'<path d="{d}" stroke-width="0.8" opacity="0.25"/>'


def steer():
    x, y = lambda mv: 310 + 250 * mv / 300, lambda s: 240 - 200 * s
    b = [grid(60, 560, 40, 240, [x(v) for v in range(-300, 301, 100)], [y(s / 4) for s in range(5)])]
    s = stages()
    for name, c in (("bipolar 2 mA", BLUE), ("bipolar 2 mA + 100 ohm", GREEN), ("JFET 4 mA", RED)):
        f = s[name][0]
        pts = [(1e3 * f(k / 400), 0.5 + k / 800) for k in range(-399, 400)]
        pts = [(v, p) for v, p in pts if abs(v) <= 300]
        b.append(path([(x(v), y(p)) for v, p in pts], c))
    b += [text(x(v), 258, f"{v} mV".replace("-", "−"), "middle") for v in range(-300, 301, 100)]
    b += [text(52, y(p / 4) + 4, f"{25 * p}%", "end") for p in range(5)]
    b += [text(60, 24, "Share of the tail current in one side"), text(560, 278, "Voltage between the two inputs", "end"),
          text(x(28), y(0.92), "Bipolar", "end", BLUE), text(x(150), y(0.68), "Bipolar with 100 Ω", fill=GREEN), text(x(-130), y(0.09), "JFET", "end", RED)]
    frame(600, 288, "Share of tail current against input voltage: a bipolar pair switches over within about 100 millivolts, while a JFET pair or a bipolar pair with emitter resistors changes gradually over 300", b)


def thd():
    x = lambda f: 60 + 500 * math.log10(f / 1000) / math.log10(50)
    y = lambda p: 40 + 200 * math.log10(1 / p) / 4
    b = [grid(60, 560, 40, 240, [x(f) for f in (1e3, 2e3, 5e3, 1e4, 2e4, 5e4)], [y(10.0 ** -k) for k in range(5)])]
    fs = [1000 * 50 ** (k / 100) for k in range(101)]
    for name, y0, c, e in (("bipolar 2 mA", 0.2, "currentColor", ' stroke-dasharray="6 4"'), ("bipolar 2 mA", 0, BLUE, ""), ("JFET 4 mA", 0, RED, ""), ("bipolar 2 mA + 100 ohm", 0, GREEN, "")):
        pts = [(f, distortion(name, f, y0, 180)) for f in fs]
        b.append(path([(x(f), y(d[0])) for f, d in pts if d and 1e-4 <= d[0] <= 1], c, e))
    b += [text(x(f), 258, f"{f // 1000} kHz", "middle") for f in (1000, 2000, 5000, 10000, 20000, 50000)]
    b += [text(52, y(10.0 ** -k) + 4, ("1", "0.1", "0.01", "0.001", "0.0001")[k] + "%", "end") for k in range(5)]
    b += [text(4, 24, "Distortion from the input stage alone"), text(560, 278, "Frequency", "end"),
          text(x(1150), y(0.012), "Bipolar, 60/40 split"), text(x(4600), y(0.0026), "Bipolar", fill=BLUE),
          text(x(8200), y(0.0011), "JFET", "end", RED), text(x(16500), y(0.0012), "Bipolar with 100 Ω", fill=GREEN)]
    frame(600, 288, "Calculated input-stage distortion rising steeply with frequency, highest for an unbalanced bipolar pair and lowest for one with emitter resistors", b)


if __name__ == "__main__":
    {"--steer": steer, "--thd": thd}.get(sys.argv[1] if len(sys.argv) > 1 else "", numbers)()

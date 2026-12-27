#!/usr/bin/env python3
"""Noise arithmetic and figures, used by "Noise and Dynamic Range".

Standard library only. Service-manual ratings are published values; the rest is
calculated from them or from textbook formulas. Nothing here is a measurement.

    python3 noise_model.py             print the chapter's numbers
    python3 noise_model.py --ladder    print the level ladder figure
    python3 noise_model.py --spectrum  print the hiss-and-hum sketch
"""
import math
import sys

K = 1.380649e-23
Q = 1.602177e-19
T = 298.15                  # 25 C
BAND = 20000 - 20           # Hz


def density(r):
    """Thermal noise of a resistor, V per root hertz."""
    return math.sqrt(4 * K * T * r)


def a_weight(f):
    top = 12194 ** 2 * f ** 4
    bottom = (f * f + 20.6 ** 2) * math.sqrt((f * f + 107.7 ** 2) * (f * f + 737.9 ** 2)) * (f * f + 12194 ** 2)
    return top / bottom * 10 ** 0.1


A_BAND = sum(a_weight(f) ** 2 for f in range(20, 20001))


def db(x):
    return 20 * math.log10(x)


def tables():
    print("resistor, nV/rtHz, uV in 20 kHz, SNR against 1 V (dB)")
    for r in (100, 360, 1e3, 1e4, 12.5e3, 47e3):
        v = density(r) * math.sqrt(BAND)
        print(f"{r:8.0f} {density(r)*1e9:6.2f} {v*1e6:6.2f} {db(1/v):6.1f}")
    print("\nA-weighting: white noise", round(10 * math.log10(A_BAND / BAND), 1), "dB;",
          {f: round(db(a_weight(f)), 1) for f in (50, 60, 100, 120, 180, 1000)})
    print("shot noise of 1 uA:", round(math.sqrt(2 * Q * 1e-6) * 1e12, 3), "pA/rtHz; across 10k:",
          round(math.sqrt(2 * Q * 1e-6) * 1e4 * 1e9, 2), "nV/rtHz")
    print("\nOnkyo 107 dB, two possible references")
    for name, w in (("80 W", 80), ("1 W", 1)):
        out = math.sqrt(w * 8) / 10 ** (107 / 20)
        dens = out / 169 / math.sqrt(A_BAND)
        print(name, f"out {out*1e6:.1f} uV, in {out/169*1e6:.3f} uV, {dens*1e9:.2f} nV/rtHz, "
              f"equivalent resistor {dens**2/(4*K*T):.0f} ohm")
    print("360 ohm alone:", round(density(360) * 1e9, 2), "nV/rtHz")
    print("\nnoise power and level at 1 m, 88 dB/W/m loudspeaker")
    for name, v in (("Onkyo", math.sqrt(640) / 10 ** 5.35), ("Carver", 300e-6)):
        dbw = 10 * math.log10(v * v / 8)
        print(name, f"{v*1e6:.0f} uV, {dbw:.1f} dBW, {88+dbw:.1f} dB SPL")
    print("Carver SNR from 300 uV:", round(db(40 / 300e-6), 1), " input referred uV:", 300 / 20)
    print("Marantz phono range:", round(db(115e-3 / 1.45e-6), 1))
    print("\npot at 12.5k source: output uV at gains 169, 24.5:",
          [round(density(12.5e3) * math.sqrt(BAND) * g * 1e6) for g in (169, 24.5)])
    print("adding noise 100 + 30 uV:", round(math.hypot(100, 30), 1))
    print("1 mA in 0.1 ohm = 100 uV: output mV and dB below rated:",
          [(round(0.1 * g, 1), round(db(v / (1e-4 * g)), 1)) for g, v in ((169, 25.3), (24.5, 24.49), (20, 40))])


def frame(w, h, label, body):
    print(f'<svg viewBox="0 0 {w} {h}" width="{w}" role="img" aria-label="{label}" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">\n{body}\n</svg>')


def text(x, y, s, anchor="start", extra=""):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="currentColor" stroke="none" {extra}>{s}</text>'


def ladder():
    y = lambda level: 30 - 3 * level
    b = [f'<rect x="150" y="{y(0)}" width="60" height="{y(-107)-y(0)}" fill="#2563eb" fill-opacity="0.12" stroke="#2563eb"/>',
         f'<rect x="150" y="{y(-107)}" width="60" height="30" fill="#64748b" fill-opacity="0.35" stroke="none"/>']
    for level, left, right in ((0, "0 dB", "80 W rated power, 25.3 V"), (-19, "−19 dB", "1 W, 2.83 V"),
                               (-49, "−49 dB", "1 mW, 89 mV"), (-82, "−82 dB", "Rated distortion limit at 80 W, 2.0 mV"),
                               (-107, "−107 dB", "Rated noise, A-weighted, 0.11 mV")):
        b.append(f'<path d="M144 {y(level)}H222"/>')
        b.append(text(136, y(level) + 4, left, "end"))
        b.append(text(230, y(level) + 4, right))
    frame(560, 395, "Level ladder for the Onkyo A-8170 from rated power down to its rated noise", "\n".join(b))


def spectrum():
    x = lambda f: 60 + 520 * math.log10(f / 20) / 3
    b = ['<path d="' + "".join(f"M{x(f):.0f} 40V240" for f in (20, 100, 1000, 10000, 20000)) + '" stroke-width="0.6" opacity="0.3"/>',
         '<path d="M60 240H580" stroke-width="1"/>']
    import random
    random.seed(3)
    pts = []
    for n in range(261):
        f = 20 * 1000 ** (n / 260)
        flicker = 10 * math.log10(1 + 150 / f)
        pts.append(f"{x(f):.1f} {205 - 3*flicker + random.uniform(-5, 5):.1f}")
    b.append('<path d="M' + "L".join(pts) + '" stroke="#64748b" stroke-width="1.6"/>')
    for f, h, c in ((60, 120, "#dc2626"), (120, 145, "#2563eb"), (240, 100, "#2563eb"), (360, 75, "#2563eb"), (480, 58, "#2563eb"), (180, 70, "#dc2626")):
        b.append(f'<path d="M{x(f):.1f} 215V{215-h}" stroke="{c}" stroke-width="3"/>')
    for f, s in ((20, "20 Hz"), (100, "100 Hz"), (1000, "1 kHz"), (10000, "10 kHz")):
        b.append(text(x(f), 258, s, "middle"))
    b.append(text(x(60) - 6, 90, "60 Hz", "end"))
    b.append(text(x(120) + 8, 74, "120 Hz and multiples"))
    b.append(text(x(2500), 180, "Hiss", "middle"))
    b.append(text(60, 26, "Noise level, by frequency"))
    frame(620, 270, "Sketch of a noise spectrum: a broad hiss floor with narrow hum lines at 60 and 120 hertz and their multiples", "\n".join(b))


if __name__ == "__main__":
    {"--ladder": ladder, "--spectrum": spectrum}.get(sys.argv[-1], tables)()

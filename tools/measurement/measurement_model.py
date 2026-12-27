#!/usr/bin/env python3
"""Measurement arithmetic, used by "Measuring Amplifier Performance".

Standard library only. The spectrum and square waves are synthesized
illustrations. Nothing here is a measurement.

    python3 measurement_model.py            print the chapter's numbers
    python3 measurement_model.py --fft      print the spectrum figure
    python3 measurement_model.py --squares  print the square-wave figure
"""
import cmath
import math
import random
import sys

FS = 48000
N = 32768


def db(x):
    return 20 * math.log10(x)


def fft(a):
    n = len(a)
    if n == 1:
        return a
    even, odd = fft(a[::2]), fft(a[1::2])
    out = [0] * n
    for k in range(n // 2):
        t = cmath.exp(-2j * math.pi * k / n) * odd[k]
        out[k], out[k + n // 2] = even[k] + t, even[k] - t
    return out


# (frequency, level relative to the test tone in dB)
LINES = [(60, -92), (120, -88), (180, -100), (2000, -90), (3000, -82), (5000, -92), (7000, -99)]
NOISE = -75          # total noise, 0 to 24 kHz, relative to the test tone


def spectrum():
    """Average power spectrum of the synthetic output, dB relative to the tone."""
    rng = random.Random(1)
    sigma = 10 ** (NOISE / 20) / math.sqrt(2)
    power = [0.0] * (N // 2)
    window = [0.35875 - 0.48829 * math.cos(2 * math.pi * n / N) + 0.14128 * math.cos(4 * math.pi * n / N)
              - 0.01168 * math.cos(6 * math.pi * n / N) for n in range(N)]
    scale = 2 / sum(window)
    for _ in range(4):
        x = [rng.gauss(0, sigma) for _ in range(N)]
        for f, level in [(1000, 0)] + LINES:
            a, w = 10 ** (level / 20), 2 * math.pi * f / FS
            for n in range(N):
                x[n] += a * math.sin(w * n)
        y = fft([v * w for v, w in zip(x, window)])
        for k in range(N // 2):
            power[k] += (abs(y[k]) * scale) ** 2 / 4
    return power


def tables():
    harm = math.sqrt(sum(10 ** (l / 10) for f, l in LINES if f >= 2000))
    noise = 10 ** (NOISE / 20)
    print("THD %", round(100 * harm, 4), db(harm), " THD+N %", round(100 * math.hypot(harm, noise), 4))
    print("FFT bin Hz", round(FS / N, 2), " noise drop per bin dB", round(10 * math.log10(N / 2), 1))
    print("Onkyo THD+N %, 0.008 % THD with 113 uV:", [(w, round(100 * math.hypot(8e-5, 113e-6 / math.sqrt(8 * w)), 4)) for w in (80, 1, .01)])
    print("power dB:", {(a, b): round(10 * math.log10(b / a), 2) for a, b in ((75, 80), (80, 100), (80, 200), (50, 100))})
    print("load error: 28.28 V in 7.8 ohm:", round(800 / 7.8, 1), "W")
    print("Zout from 1.000/1.020 V, +-5 mV:", [round(8 / (8 * d), 0) for d in (.015, .020, .025)])
    print("slew V/us at 20 kHz:", [(n, round(2 * math.pi * 2e4 * math.sqrt(16 * w) / 1e6, 1)) for n, w in (("run", 100), ("Marantz", 75), ("Onkyo", 80), ("Carver", 200))])
    z = [(f, 1 / (2 * math.pi * f * 0.047e-6)) for f in (20e3, 100e3)]
    print("Onkyo output RC, 80 W level, W in 8 ohm:", [(f, round(640 / (64 + xc * xc) * 8, 2)) for f, xc in z])
    print("0.80 Hz corner tilt on 20 Hz and 100 Hz square %:", [round(100 * (1 - math.exp(-2 * math.pi * .8 / (2 * f))), 1) for f in (20, 100)])
    print("rise time for 100 kHz bandwidth us:", 0.35 / 100e3 * 1e6)
    print("100 dB below 28.28 V:", round(28.28e6 / 1e5), "uV;  0.05 % of 28.28 V mV", round(28280 * 5e-4, 1), "; 0.1 dB =", round(100 * (10 ** (.1 / 20) - 1), 2), "%")


def frame(w, h, label, body):
    print(f'<svg viewBox="0 0 {w} {h}" width="{w}" role="img" aria-label="{label}" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">\n' + "\n".join(body) + "\n</svg>")


def text(x, y, s, a="middle", c="currentColor"):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{a}" fill="{c}" stroke="none">{s}</text>'


def fft_figure():
    x = lambda f: 60 + 520 * math.log10(f / 20) / 3
    y = lambda d: 40 - 1.7 * d
    p = spectrum()
    best = {}
    for k in range(14, N // 2):
        f = k * FS / N
        if f > 20000:
            break
        col = round(x(f) * 1.0)
        best[col] = max(best.get(col, 0), p[k])
    pts = [f"{c} {y(max(-140, 10*math.log10(v))):.1f}" for c, v in sorted(best.items())]
    b = ['<path d="' + "".join(f"M{x(f):.0f} 40V{y(-140):.0f}" for f in (20, 100, 1000, 10000, 20000)) + "".join(f"M60 {y(d):.0f}H580" for d in range(0, -141, -20)) + '" stroke-width="0.6" opacity="0.3"/>']
    b.append(f'<path d="M60 {y(NOISE):.1f}H580" stroke="#dc2626" stroke-dasharray="5 4"/>')
    b.append('<path d="M' + "L".join(pts) + '" stroke="#2563eb" stroke-width="1.4"/>')
    b += [text(52, y(d) + 4, f"{d} dB".replace("-", "−"), "end") for d in range(0, -141, -20)]
    b += [text(x(f), y(-140) + 18, s) for f, s in ((20, "20 Hz"), (100, "100 Hz"), (1000, "1 kHz"), (10000, "10 kHz"))]
    b += [text(x(1000) - 8, 56, "Test tone", "end"), text(x(125), y(-69), "Mains hum"), text(x(3700), y(-69), "Harmonics"),
          text(66, y(NOISE) - 6, "Total noise", "start", "#dc2626")]
    frame(620, 305, "Synthesized spectrum: a 1 kilohertz tone, harmonics, and hum lines standing above a noise floor that is lower than the total noise", b)


def squares():
    shapes = [("Ideal", lambda t: 1), ("Bass loss", lambda t: 1.35 * math.exp(-1.2 * t)),
              ("Treble loss", lambda t: 1 - 2 * math.exp(-9 * t)), ("Ringing", lambda t: 1 - 1.3 * math.exp(-9 * t) * math.cos(55 * t))]
    b = []
    for n, (name, fn) in enumerate(shapes):
        x0, pts = 20 + 150 * n, []
        for half in range(3):
            for i in range(61):
                pts.append(f"{x0 + 40*half + 40*i/60:.1f} {80 - (-1)**half * 38 * fn(i/60):.1f}")
        b.append(f'<path d="M{x0} 80H{x0+120}" stroke-width="0.7" opacity="0.4"/>')
        b.append('<path d="M' + "L".join(pts) + '" stroke="#2563eb" stroke-width="2"/>')
        b.append(text(x0 + 60, 160, name))
    frame(610, 172, "Four square-wave shapes: ideal, sloping tops from bass loss, rounded corners from treble loss, and ringing", b)


if __name__ == "__main__":
    {"--fft": fft_figure, "--squares": squares}.get(sys.argv[-1], tables)()

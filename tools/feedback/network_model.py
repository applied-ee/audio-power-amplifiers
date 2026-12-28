#!/usr/bin/env python3
"""The resistors and capacitor that set the gain, used by "Feedback Networks".

Standard library only. Running example: 100 W into 8 ohm, gain 28.28, 22 k and
806 ohm unless stated. Loop gain is taken as infinite. Amplifier values are read
from their schematics and parts lists. Nothing here is a measurement.

    python3 network_model.py        print the chapter's numbers
    python3 network_model.py --cap  voltage across the lower-arm capacitor
"""
import math
import sys

K4T, G, PEAK = 4 * 1.38e-23 * 300, 28.28, 40.0
par = lambda *r: 1 / sum(1 / x for x in r)
db = lambda x: 20 * math.log10(x)


def noise(r):
    return math.sqrt(K4T * r)


def cap_volts(f, c, rf=22e3, rg=806.0, peak=PEAK):
    """Peak volts across the capacitor in series with rg, at full output, and the response in dB."""
    z = 1 / (2j * math.pi * f * c)
    gain = 1 + rf / (rg + z)
    vin = peak / abs(1 + rf / rg)
    return vin * abs(z / (rg + z)), db(abs(gain) / (1 + rf / rg))


def numbers():
    r = lambda x, n=2: round(x, n)
    print("network noise nV, output uV in 20 kHz, dB below 28.3 V, watts in RF:")
    for rf in (2.2e3, 22e3, 220e3):
        rg = rf / (G - 1)
        s, pair = par(rf, rg), 1.9e-9
        tot = math.hypot(noise(s), pair)
        print("  ", rf, "Rg", r(rg, 0), "source", r(s, 0), "network", r(noise(s) * 1e9), "with pair 1.9:", r(tot * 1e9),
              "out uV", r(tot * G * math.sqrt(2e4) * 1e6, 0), "S/N", r(db(28.28 / (tot * G * math.sqrt(2e4))), 0), "W", r(28.28 ** 2 / rf, 3), "offset from 2.5 uA mV", r(2.5e-6 * rf * 1e3, 0))
    for name, s in (("Marantz", par(100e3, 4.3e3)), ("Onkyo", par(68e3, 68e3, 360)), ("Carver L", par(22e3, 1.1e3))):
        print("  ", name, r(s, 0), "ohm", r(noise(s) * 1e9), "nV")
    print("gain spread, both resistors at worst:", {t: r(db((1 + (G - 1) * (1 + t) / (1 - t)) / G)) for t in (0.01, 0.05)})
    print("capacitor: corner Hz; at 20 Hz: volts, dB; at 5 Hz volts")
    for c in (47e-6, 100e-6, 220e-6, 470e-6, 1000e-6):
        print("  ", r(c * 1e6, 0), r(1 / (2 * math.pi * 806 * c)), [r(x, 3) for x in cap_volts(20, c)], r(cap_volts(5, c)[0]))
    print("   Marantz 20 Hz", [r(x, 3) for x in cap_volts(20, 47e-6, 100e3, 4.3e3, 34.6)], "Carver", [r(x, 3) for x in cap_volts(20, 470e-6, 22e3, 1.1e3, 56.6)],
          "Carver corner", r(1 / (2 * math.pi * 1100 * 470e-6)))
    print("offset with 2 mV mismatch, DC gain 28.28 and 1:", 2 * G, 2)
    w = 1.36 * 100 / 224.3
    print("Marantz trimmer: wiper V", r(15 * 2 / 22), "moves output V", r(w), "DC gain", r(1 + 100 / 224.3))
    print("Carver left", 1 + 22 / 1.1, "after 1 k and 33 k", r((1 + 22 / 1.1) * 33 / 34), "| right T: equivalent k", r(22 + 13 + 22 * 13 / 1.0, 0), "gain", r((22 + 13 + 286) / 15, 1),
          "| input k", r(par(33, 34), 1), 15, "| implied", r(40 / 2 ** 0.5 / 1.0, 1))
    k = 100e-6 * 150 * 28.28 ** 2 / 22e3
    print("self-heating: RF rise C", r(150 * 28.28 ** 2 / 22e3, 1), "slow limit of 3rd harmonic %", r(100 * k / 2, 3), "Onkyo RF mW", r(1e3 * 25.3 ** 2 / 68e3, 1))
    h = [2 / math.pi / (n * n - 1) for n in range(2, 21, 2)]
    for m in (1, 5):
        print("takeoff error", m, "mohm at 5 A: mV", 5 * m, "THD %", r(100 * 5e-3 * m * math.sqrt(sum(x * x for x in h)) / PEAK, 4))
    print("servo corner", r(1 / (2 * math.pi * 18e3 * 11e-6)), "time constant s", r(18e3 * 11e-6), "S/N")


BLUE, RED, GREEN = "#2563eb", "#dc2626", "#16a34a"


def text(x, y, s, a="start", fill="currentColor"):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{a}" fill="{fill}" stroke="none">{s}</text>'


def capplot():
    x = lambda f: 60 + 500 * math.log10(f / 5) / 2
    y = lambda v: 40 + 200 * (1.0 - v)
    ft, vt = (5, 10, 20, 50, 100, 200, 500), (0, 0.25, 0.5, 0.75, 1.0)
    d = "".join(f"M{x(f):.0f} 40V240" for f in ft) + "".join(f"M60 {y(v):.0f}H560" for v in vt)
    print('<svg viewBox="0 0 600 306" width="600" role="img" aria-label="Voltage across the feedback capacitor at full power against frequency, for 47, 220 and 1000 microfarads" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">')
    print(f'<path d="{d}" stroke-width="0.8" opacity="0.25"/>')
    for c, col in ((47e-6, RED), (220e-6, BLUE), (1000e-6, GREEN)):
        pts = [5 * 100 ** (j / 100) for j in range(101)]
        print(f'<path d="M{"L".join(f"{x(f):.1f} {y(cap_volts(f, c)[0]):.1f}" for f in pts)}" stroke="{col}" stroke-width="2"/>')
    for f in ft:
        print(text(x(f), 258, f"{f} Hz", "middle"))
    for v in vt:
        print(text(52, y(v) + 4, f"{v:g} V", "end"))
    print(text(60, 24, "Peak voltage across the capacitor at full power") + text(60, 292, "47 µF", fill=RED) + text(130, 292, "220 µF", fill=BLUE) + text(210, 292, "1000 µF", fill=GREEN))
    print("</svg>")


if __name__ == "__main__":
    {"--cap": capplot}.get((sys.argv + [""])[1], numbers)()

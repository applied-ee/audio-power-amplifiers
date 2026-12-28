#!/usr/bin/env python3
"""Aging, derating, and tolerance sums, used by "Reliability and Component Selection".

Standard library only. The capacitor life formula is Cornell Dubilier's
(Parler, "Reliability of CDE Aluminum Electrolytic Capacitors", 2004):
    life = base life x (4.3 - 3.3 V/Vrated) x 2^((Tbase - Tcore)/10)
It was fitted to that maker's own parts. Using it for others is a rough guide.
Nothing here is a measurement.

    python3 reliability_model.py           print the chapter's numbers
    python3 reliability_model.py --life    capacitor life against temperature
"""
import math
import sys

HOURS_A_YEAR = 4 * 365                    # assumed use: four hours a day
K_EV = 8.617e-5

PARTS = {                                 # base hours, base temperature, V, V rated
    "105 C, 3000 h": (3000, 105, 45, 63),
    "85 C, 2000 h": (2000, 85, 45, 63),
    "1960s, 1000 h at 65 C": (1000, 65, 45, 50),
}


def life(base, t_base, v, rated, core):
    return base * (4.3 - 3.3 * v / rated) * 2 ** ((t_base - core) / 10)


def arrhenius(ev, cool, hot):
    return math.exp(ev / K_EV * (1 / (cool + 273.15) - 1 / (hot + 273.15)))


def numbers():
    print("Capacitor life, thousand hours (years at 4 h a day), by core temperature")
    for name, p in PARTS.items():
        print(f"  {name:22}", "  ".join(f"{t} C: {life(*p, t) / 1000:.1f} ({life(*p, t) / HOURS_A_YEAR:.0f})" for t in (45, 55, 65, 75, 85)))
    print("Voltage factor at V/Vrated 1.0, 0.9, 0.8, 0.7:", [round(4.3 - 3.3 * x, 2) for x in (1, .9, .8, .7)])
    print("Ripple heating, 2.5 A RMS: W at 0.02 and 0.1 ohm", 2.5 ** 2 * .02, 2.5 ** 2 * .1)
    print("\nVoltage used, normal and with mains 10% high")
    for n, v, r in (("Example 45/50", 45, 50), ("Example 45/63", 45, 63), ("Marantz 48/55", 48, 55), ("Onkyo filter 52.3/63", 52.3, 63), ("Carver low 40/50", 40, 50), ("Carver high 74/80", 74, 80)):
        print(f"  {n}: {100 * v / r:.0f}% {110 * v / r:.0f}%")
    print("\nPR02 resistor, 75 K/W: hot spot at 2 W, 70 C:", 70 + 150, "; at 1 W, 50 C:", 50 + 75, "; at 0.5 W:", 50 + 37.5)
    print("Emitter resistor, 0.22 ohm, two pairs, 100 W: W each", round((2.5 / 2) ** 2 * .22, 2))
    print("Silicon at 0.7 eV, 90 against 100 C: life x", round(arrhenius(.7, 90, 100), 2), "; 125 to 100:", round(arrhenius(.7, 100, 125), 1))
    print("\nGain 1 + 22k/806 with resistor tolerance")
    g0 = 1 + 22e3 / 806
    for t in (.05, .01, .001):
        hi, lo = 1 + 22e3 * (1 + t) / 806 / (1 - t), 1 + 22e3 * (1 - t) / 806 / (1 + t)
        print(f"  {t * 100:g}%: {20 * math.log10(hi / g0):+.2f} {20 * math.log10(lo / g0):+.2f} dB; worst difference between channels {20 * math.log10(hi / lo):.2f} dB")
    print("Ripple with a -20% capacitor: x", 1 / .8)
    print("Emitter resistors 0.22 ohm +/-5% in parallel: share of current", round(1.05 / (1.05 + .95), 3))
    n, fit = 300, 10
    r = n * fit * 1e-9
    print(f"\n{n} parts at {fit} FIT: one failure in {1 / r:,.0f} h; {100 * r * HOURS_A_YEAR:.2f}% a year at 4 h a day")


BLUE, RED, GREY = "#2563eb", "#dc2626", "#64748b"


def fig_life():
    x = lambda t: 70 + (t - 35) / 50 * 380
    y = lambda h: 250 - math.log10(h / 1000) / 2.5 * 210
    b = []
    for h, s in ((1e3, "1,000 h"), (1e4, "10,000 h"), (1e5, "100,000 h")):
        b.append(f'<path d="M70 {y(h):.0f}H450" opacity="0.25"/><text x="64" y="{y(h) + 4:.0f}" text-anchor="end" fill="currentColor" stroke="none">{s}</text>')
    for t in range(35, 86, 10):
        b.append(f'<path d="M{x(t):.0f} 40V250" opacity="0.15"/><text x="{x(t):.0f}" y="268" text-anchor="middle" fill="currentColor" stroke="none">{t} °C</text>')
    for (name, p), col, lab in zip(PARTS.items(), (BLUE, GREY, RED), ("Modern, 105 °C type", "85 °C type", "1960s large can")):
        pts = [(x(t), y(life(*p, t))) for t in range(35, 86) if 900 <= life(*p, t) <= 3.2e5]
        b.append(f'<path d="M{"L".join(f"{a:.1f} {c:.1f}" for a, c in pts)}" stroke="{col}" stroke-width="2.4"/>')
        b.append(f'<text x="{pts[-1][0] + 8:.0f}" y="{pts[-1][1] + (4 if col != RED else -4):.0f}" fill="{col}" stroke="none">{lab}</text>')
    b.append('<text x="260" y="288" text-anchor="middle" fill="currentColor" stroke="none">Temperature inside the capacitor</text>')
    print('<svg viewBox="0 0 600 295" width="600" role="img" aria-label="Calculated capacitor life against core temperature for three grades. Each falls by half for every 10 degrees" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">')
    print("\n".join(b) + "\n</svg>")


if __name__ == "__main__":
    fig_life() if "--life" in sys.argv else numbers()

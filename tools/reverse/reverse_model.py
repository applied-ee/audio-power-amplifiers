#!/usr/bin/env python3
"""Predicts three commercial amplifiers from a few schematic values, for "Reverse Engineering Commercial Amplifiers".

Standard library only. The part values and ratings are PUBLISHED (service manuals; for the
Marantz also a community redraw). Everything else printed is CALCULATED. Nothing is a measurement.

    python3 reverse_model.py               print the chapter's numbers
    python3 reverse_model.py --figure      ideal power from the rails against rated power
"""
import math
import sys

RL = 8.0
AMPS = {
    "Marantz 2275": dict(rail=47.0, rated=75, upper=100e3, lower=4.3e3, vin=1.0, idle=10e-3 / .4, idle_rail=47, pairs=1, c=13e-3, fuse=5, damping=60),
    "Onkyo A-8170": dict(rail=52.3, rated=80, upper=68e3, lower=360.0, vin=.15, idle=.036, idle_rail=52.3, pairs=1, c=12e-3, fuse=6, damping=50),
    "Carver M-500t": dict(rail=74.0, rated=200, upper=22e3, lower=1.1e3, vin=2.0, idle=None, idle_rail=40, pairs=2, c=6.8e-3, fuse=10, damping=30),
}


def ripple(i, c):
    """Peak-to-peak ripple for a steady current, 120 Hz."""
    return i / c / 120


def tables():
    r = lambda x, n=2: round(x, n)
    for k, a in AMPS.items():
        v = a["rail"]
        pk = math.sqrt(2 * a["rated"] * RL)
        ideal = v * v / 2 / RL
        iav = pk / RL / math.pi                 # average current from each rail, one channel, Class B
        print(k)
        print("   ideal power from the rails", r(ideal, 0), "W; rated", a["rated"], "W =", r(100 * a["rated"] / ideal, 0), "%; difference dB", r(10 * math.log10(ideal / a["rated"]), 1))
        print("   rated peak", r(pk, 1), "V,", r(pk / RL, 1), "A; allowance below the rail", r(v - pk, 1), "V =", r(100 * (v - pk) / v, 0), "%")
        print("   gain from the parts", r(1 + a["upper"] / a["lower"], 1), "; from the ratings", r(math.sqrt(a["rated"] * RL) / a["vin"], 1))
        print("   worst Class B heat, one channel", r(2 * v * v / math.pi ** 2 / RL, 0), "W; idle heat in the output devices", r(2 * a["idle_rail"] * a["idle"], 1) if a["idle"] else "-")
        print("   both channels at rated power: from each rail", r(2 * iav, 1), "A, ripple", r(ripple(2 * iav, a["c"]), 1), "V; from the supply", r(2 * v * 2 * iav, 0), "W")
        print("   output impedance from the damping factor", r(RL / a["damping"], 2), "ohm")
        need = 2 * math.pi * 20e3 * pk / 1e6
        print("   slew rate for rated power at 20 kHz", r(need, 1), "V/us")
    print("one third of rated power, Class B heat in one channel")
    for k, v, w in (("Marantz", 47, 25), ("Onkyo", 52.3, 80 / 3), ("Carver on 74 V", 74, 200 / 3), ("Carver on 40 V", 40, 200 / 3)):
        pk = math.sqrt(2 * w * RL)
        print(f"   {k}: {w:.0f} W, {pk:.1f} V peak, heat {2 * v * pk / RL / math.pi - w:.0f} W, against a worst case of {2 * v * v / math.pi ** 2 / RL:.0f} W")
    print("Onkyo dynamic ratings: 4 ohm and 2 ohm")
    p4, p2 = math.sqrt(2 * 170 * 4), math.sqrt(2 * 224 * 2)
    i4, i2 = p4 / 4, p2 / 2
    ro = (p4 - p2) / (i2 - i4)
    v0 = p4 + ro * i4
    v8 = v0 * 8 / (8 + ro)
    print("   peaks", r(p4, 1), "V", r(i4, 1), "A;", r(p2, 1), "V", r(i2, 1), "A; straight line: source", r(v0, 1), "V behind", r(ro, 2), "ohm")
    print("   the same line at 8 ohm:", r(v8, 1), "V,", r(v8 * v8 / 16, 0), "W; at no load it is", r(52.3 - v0, 1), "V below the rail")
    print("Marantz ratings:", [(z, r(math.sqrt(2 * p * z), 1), r(math.sqrt(2 * p / z), 1)) for z, p in ((16, 40), (8, 75), (4, 75))], "(ohm, V peak, A peak)")
    print("Carver low rails, ideal power", r(1600 / 16, 0), "W; Class B heat on 74 V at 50 W", end=" ")
    for w in (10, 50):
        pk = math.sqrt(2 * w * RL)
        h = lambda v: 2 * v * pk / RL / math.pi - w
        print(w, "W out:", r(h(74), 0), "on 74 V,", r(h(40), 0), "on 40 V", end="; ")
    print()
    print("Idle current for the same 10 mV: across 0.4 ohm", r(1000 * .01 / .4, 0), "mA; across 0.47 ohm", r(1000 * .01 / .47, 0), "mA")


def figure():
    B, G = "#2563eb", "#64748b"
    x = lambda w: 130 + w * 1.05
    b = []
    for n, (k, a) in enumerate(AMPS.items()):
        y = 40 + n * 56
        v = a["rail"]
        ideal = v * v / 16
        b.append(f'<rect x="130" y="{y}" width="{x(ideal) - 130:.0f}" height="30" stroke="{G}" stroke-dasharray="4 3"/>')
        b.append(f'<rect x="130" y="{y}" width="{x(a["rated"]) - 130:.0f}" height="30" fill="{B}" stroke="none"/>')
        b.append(f'<text x="122" y="{y + 19}" text-anchor="end" fill="currentColor" stroke="none">{k}</text>')
        b.append(f'<text x="{x(a["rated"]) - 6:.0f}" y="{y + 19}" text-anchor="end" fill="#ffffff" stroke="none">{a["rated"]} W rated</text>')
        b.append(f'<text x="{x(ideal) + 6:.0f}" y="{y + 19}" fill="currentColor" stroke="none">{ideal:.0f} W</text>')
    b.append('<text x="130" y="22" fill="currentColor" stroke="none" font-weight="bold">Rated power against the most the rails could give</text>')
    print('<svg viewBox="0 0 540 212" width="540" role="img" aria-label="Rated power is 54, 47 and 58 percent of the ideal power from the idle rails" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">')
    print("\n".join(b) + "\n</svg>")


if __name__ == "__main__":
    figure() if "--figure" in sys.argv else tables()

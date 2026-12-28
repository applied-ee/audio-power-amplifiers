#!/usr/bin/env python3
"""Voltage amplification stage, used by "Voltage Amplification Stage (VAS)".

Standard library only. The running example: 40 V peaks from +/-45 V rails, 5 mA
in the VAS, an input pair of 7.9 mS (2 mA tail, 100 ohm emitter resistors), and
the 89 pF capacitor that puts the loop's crossover at 500 kHz. Transistors are
round numbers: current gain 200 at low voltage, Early voltage 100 V. The output
is assumed to be a pure sine; whatever extra input current the VAS needs then
appears as distortion. Nothing here is a measurement or a SPICE run.

    python3 vas_model.py          print the chapter's numbers
    python3 vas_model.py --gain   open-loop gain against frequency
    python3 vas_model.py --thd    distortion against frequency
"""
import math
import sys

VT, BETA, VA, RAIL, PEAK = 0.02585, 200, 100.0, 45.0, 40.0
IQ, GMI, C, G, FC = 5e-3, 1 / 126, 89e-12, 28.28, 500e3
SOURCE = 1.0e6                 # current-source load, from source_model.py
C10, PHI, M = 3.5e-12, 0.7, 0.4  # output capacitance at 10 V, and an ordinary junction law
HFE = [(0.02, 58), (0.1, 72), (0.5, 89), (1, 95), (2, 99), (3, 96), (5, 86), (10, 57)]  # 2SC3857, read by eye


def cob(v):
    return C10 * ((1 + v / PHI) / (1 + 10 / PHI)) ** -M


def hfe(i):
    i = max(i, 0.02)
    for (x0, y0), (x1, y1) in zip(HFE, HFE[1:]):
        if i <= x1:
            return y0 * (y1 / y0) ** (math.log(i / x0) / math.log(x1 / x0))
    return HFE[-1][1]


def drive(v, ohms):
    """Current a two-stage output takes from the VAS: driver gain 100, one output pair."""
    i = v / ohms if ohms else 0.0
    return math.copysign(abs(i) / hfe(abs(i)) / 100, i)


def input_current(kind, v, dv, ohms):
    """Current into the VAS, less the capacitor's own linear share."""
    vce = RAIL - v
    load = (RAIL + v) / 9e3 if kind == "resistor" else IQ
    ic = load + drive(v, ohms) + C * dv
    beta = BETA * (1 + vce / VA)
    miller = cob(vce) * dv
    if kind == "cascode":
        return (ic * (1 + 1 / beta) + miller) / BETA
    if kind == "follower":
        return (ic / beta + miller) / BETA
    return ic / beta + miller


def distortion(kind, f, ohms=0, n=720):
    w = 2 * math.pi * f
    i = [input_current(kind, PEAK * math.sin(2 * math.pi * k / n), PEAK * w * math.cos(2 * math.pi * k / n), ohms) for k in range(n)]
    total = 0
    parts = {}
    for h in range(2, 10):
        a = 2 / n * sum(x * math.sin(2 * math.pi * h * k / n) for k, x in enumerate(i))
        b = 2 / n * sum(x * math.cos(2 * math.pi * h * k / n) for k, x in enumerate(i))
        parts[h] = math.hypot(a, b) / GMI * G / math.hypot(1, h * f / FC) / PEAK * 100
    return math.sqrt(sum(x * x for x in parts.values())), parts[2], parts[3]


def par(*r):
    return 1 / sum(1 / x for x in r)


RO = VA / IQ
KINDS = {"resistor": (BETA, par(RO, 9e3)), "source": (BETA, par(RO, SOURCE)),
         "follower": (BETA * BETA, par(RO, SOURCE)), "cascode": (BETA, par(RO * BETA, SOURCE))}


def numbers():
    r = lambda x, n=2: round(x, n)
    print("VAS gm S", r(IQ / VT, 3), "| swing at base for 40 V peak, source load mV", r(40 / (IQ / VT * par(RO, SOURCE)) * 1e3, 1))
    print("C dV/dt mA at 20 kHz", r(C * 2 * math.pi * 2e4 * PEAK * 1e3), "| driver mA at 5 A", r(drive(40, 8) * 1e3), "at 10 A", r(drive(40, 4) * 1e3), "| guaranteed gain 50:", 5 / 50 / 100 * 1e3, 10 / 50 / 100 * 1e3)
    print("slew: VAS current / C V/us", r(IQ / C / 1e6), "| tail", r(2e-3 / C / 1e6))
    print("kind: open-loop gain, dB, first pole Hz, unloaded | with 40k of output-stage input")
    for k, (b, rc) in KINDS.items():
        a, al = GMI * b * rc, GMI * b * par(rc, 40e3)
        print("  ", k, r(a, 0), r(20 * math.log10(a), 0), r(FC * G / a, 1), "|", r(al, 0), r(20 * math.log10(al), 0), r(FC * G / al, 1))
    print("any of them at 20 kHz: gain", r(GMI / (2 * math.pi * 2e4 * C), 0), "loop gain", r(FC / 2e4, 0))
    for f in (1e3, 2e4):
        for o in (0, 8, 4):
            print("  THD % at", f, "load", o, {k: [f"{x:.2g}" for x in distortion(k, f, o)] for k in KINDS})
    print("Cob at 5, 45, 85 V pF", [r(cob(v) * 1e12) for v in (5, 45, 85)])
    print("Onkyo: VAS mW", r(1.8 * 3.2, 1), "cascode W", r((50.5 - 1.7) * 3.2e-3), "load W", r((49.4 - 1.7) * 3.2e-3), "| predriver need mA", r(4.5 / 86 / 100 / 100 * 1e3, 3),
          "| cap mA 12p + cob 3.5+4", r(12e-12 * 2 * math.pi * 2e4 * 35.8 * 1e3, 3), r(19.5e-12 * 2 * math.pi * 2e4 * 35.8 * 1e3, 3), "| slew from 3.2 mA into 19.5 pF", r(3.2e-3 / 19.5e-12 / 1e6, 0))
    print("  highest VAS output V", r(49.9 + 0.6 - 0.2, 1), "lowest", r(-49.4 + 0.2, 1), "| less three junctions", r(50.3 - 1.8, 1), "| needs peak", r(math.sqrt(2 * 80 * 8), 1))
    print("Marantz swing p-p V", r(2 * math.sqrt(2 * 75 * 8), 1))
    print("running example headroom: simple V", r(45 - 0.1 - 0.2 - 1.3, 1), "cascode top V", r(45 - 1.9 - 1.3, 1), "source bottom V", r(45 - 1.0 - 0.2 - 1.3, 1), "| output peak less 0.22 ohm at 5 A:", 1.1)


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


def gain():
    x, y = lambda f: 60 + 500 * math.log10(f) / 6, lambda db: 40 + 200 * (140 - db) / 120
    b = [grid(60, 560, 40, 240, [x(10 ** k) for k in range(7)], [y(d) for d in range(20, 141, 20)])]
    for k, c in (("cascode", GREEN), ("source", BLUE), ("resistor", RED)):
        a = GMI * KINDS[k][0] * KINDS[k][1]
        p = FC * G / a
        b.append(path([(x(10 ** (n / 50)), y(20 * math.log10(a / math.hypot(1, 10 ** (n / 50) / p)))) for n in range(301)], c))
    b.append(f'<path d="M60 {y(29):.0f}H560" stroke-width="1.6" stroke-dasharray="5 4"/>')
    b += [text(x(10 ** k), 258, ("1 Hz", "10 Hz", "100 Hz", "1 kHz", "10 kHz", "100 kHz", "1 MHz")[k], "middle") for k in range(7)]
    b += [text(52, y(d) + 4, f"{d} dB", "end") for d in range(20, 141, 20)]
    b += [text(60, 24, "Open-loop gain"), text(560, 278, "Frequency", "end"), text(x(1.6), y(126), "Cascode", fill=GREEN), text(x(1.6), y(95), "Current-source load", fill=BLUE),
          text(x(1.6), y(70), "Resistor load", fill=RED), text(x(1.6), y(33), "Wanted gain")]
    frame(600, 288, "Open-loop gain against frequency for three VAS types: they differ by up to 40 decibels at low frequency and are identical above about 1 kilohertz", b)


def thd():
    x, y = lambda f: 60 + 500 * math.log10(f / 100) / math.log10(200), lambda p: 40 + 200 * math.log10(0.1 / p) / 4
    b = [grid(60, 560, 40, 240, [x(f) for f in (100, 1e3, 1e4, 2e4)], [y(10.0 ** -k) for k in range(1, 6)])]
    for k, c in (("resistor", RED), ("source", BLUE), ("cascode", GREEN), ("follower", "currentColor")):
        b.append(path([(x(f), y(max(distortion(k, f, 8, 240)[0], 1e-5))) for f in (100 * 200 ** (n / 60) for n in range(61))], c, ' stroke-dasharray="6 4"' if k == "follower" else ""))
    b += [text(x(f), 258, s, "middle") for f, s in ((100, "100 Hz"), (1e3, "1 kHz"), (1e4, "10 kHz"), (2e4, "20 kHz"))]
    b += [text(52, y(10.0 ** -k) + 4, ("0.1", "0.01", "0.001", "0.0001")[k - 1] + "%", "end") for k in range(1, 5)]
    b += [text(4, 24, "Distortion from the VAS alone"), text(560, 278, "Frequency", "end"),
          text(x(115), y(0.04), "Resistor load", fill=RED), text(x(115), y(0.0125), "Current-source load", fill=BLUE),
          text(x(115), y(0.0013), "Cascode", fill=GREEN), text(x(115), y(0.00006), "With a follower")]
    frame(600, 288, "Calculated VAS distortion against frequency for four types, from resistor load, the highest, to a VAS with an added follower, the lowest", b)


if __name__ == "__main__":
    {"--gain": gain, "--thd": thd}.get(sys.argv[1] if len(sys.argv) > 1 else "", numbers)()

#!/usr/bin/env python3
"""Turn-on and turn-off model, used by "Power Sequencing".

Standard library only. Capacitor charging repeats the equations of
tools/power-supply/supply_model.py (winding resistance, no leakage inductance).
The core is modeled as an ideal flux integrator, without its own current, so
it shows how far the core would be driven, not how much current results.
Nothing here is a measurement or a SPICE run.

    python3 sequencing_model.py              print the chapter's numbers
    python3 sequencing_model.py --inrush     charging with and without 10 ohm
    python3 sequencing_model.py --flux       core flux by switching instant
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "power-supply"))
import supply_model as s

MAINS, F = 120.0, 60.0
C, RAIL, IDLE = 10e-3, 45.0, 0.118
B_NORMAL, B_REMAIN, B_SAT = 1.4, 0.7, 1.8     # tesla, assumed for a large toroid
TR = s.T160
A = TR.peak / math.sqrt(2) / MAINS            # one half secondary to primary
DT = 2e-5


def start(r_primary, seconds=1.5, load=IDLE, bypass=None, cap=C):
    """Both rails charge from empty, switched on at the mains peak.
    Returns times, rail volts, primary amps, joules in the primary resistor."""
    v, q, ts, vs, ip = 0.0, 0.0, [], [], []
    for n in range(int(seconds / DT)):
        t = n * DT
        rp = 0.0 if bypass is not None and t >= bypass else r_primary
        r = TR.r + s.ESR + 2 * A * A * rp
        src = TR.peak * abs(math.cos(2 * math.pi * F * t)) - s.DIODE
        i = max(0.0, (src - v) / r)
        v = max(0.0, v + (i - (load if v > 5 else 0)) * DT / cap)
        p = 2 * A * i
        q += p * p * rp * DT
        ts.append(t), vs.append(v), ip.append(p)
    return ts, vs, ip, q


def when(ts, vs, level):
    return next((t for t, v in zip(ts, vs) if v >= level), None)


def flux(angle, remain):
    """Peak flux density when the mains (a sine) is switched on at this angle."""
    return max(abs(remain + B_NORMAL * (math.cos(angle) - math.cos(angle + x * math.pi / 180))) for x in range(361))


def settle(r, c, start_v, end_v):
    return r * c * math.log(start_v / end_v)


def rc_time(r, c, fraction):
    return -r * c * math.log(1 - fraction)


def numbers():
    print("Primary resistor: ohm, peak A, second peak after bypass at 0.5 s, ms to 90%, J in resistor, volts at 0.5 s")
    for r in (0, 4.7, 10, 22, 47):
        ts, vs, ip, q = start(r, bypass=0.5, seconds=0.8)
        k = int(0.5 / DT)
        t90 = when(ts, vs, 0.9 * (TR.peak - s.DIODE))
        print(f"  {r:5} {max(ip[:k]):6.1f} {max(ip[k:]):6.1f} {t90 * 1000 if t90 else 0:6.0f} {q:6.1f} {vs[k - 1]:6.1f}")
    print("Stored in two capacitors at 45 V:", round(C * RAIL ** 2, 1), "J")
    for w, i in (("idle, 20 W from the mains", 20 / MAINS), ("loud, 2 A", 2.0)):
        print(f"  10 ohm left in circuit, {w}: {10 * i * i:.1f} W")
    print("  10 ohm across 120 V, secondary fault:", round(120 ** 2 / 10), "W,", 120 / 10, "A")
    print("\nCore: normal", B_NORMAL, "T, saturates near", B_SAT, "T")
    for name, a in (("at mains peak", math.pi / 2), ("at zero crossing", 0.0)):
        print(f"  {name}: {flux(a, 0):.1f} T with no remanence, {max(flux(a, B_REMAIN), flux(a, -B_REMAIN)):.1f} T with {B_REMAIN} T")
    print("\nFalling rail, 10,000 uF, from 45 V")
    for name, i in (("idle, 0.118 A", IDLE), ("loud music, 0.5 A", 0.5), ("full power, 1.59 A", 5 / math.pi)):
        print(f"  {name}: to 30 V {C * 15 / i:.2f} s, to 10 V {C * 35 / i:.2f} s")
    print("  bleeder alone 2.2 k, 45 V to 5 V:", round(settle(2200, C, 45, 5)), "s")
    print("\nRelay coil held up: 24 V, 20 mA from 47 uF, to 6 V release, s:", round(47e-6 * 18 / .02, 3), "; from 1000 uF:", round(1e-3 * 18 / .02, 2))
    print("\nBypass time with 10 ohm: s, volts reached, next peak A")
    for b in (0.05, 0.1, 0.2, 0.5):
        ts, vs, ip, q = start(10, bypass=b, seconds=b + 0.3)
        k = int(b / DT)
        print(f"  {b}: {vs[k - 1]:.1f} V, {max(ip[k:]):.1f} A")
    # With the loop closed, the feedback node is held at the input's voltage, so
    # the capacitor discharges through the lower resistor, not the upper one.
    rf, rg = 22e3, 22e3 / 27.28
    print("\nFeedback capacitor left with 0.1 V: output offset", round(0.1 * rf / rg, 2), "V")
    for c in (47e-6, 220e-6, 1000e-6):
        print(f"  {c * 1e6:.0f} uF: tau {rg * c:.3f} s, output below 20 mV after {settle(rg, c, 0.1 * rf / rg, .02):.2f} s")
    print("\nDelay parts: tau, and fraction of supply reached")
    for name, r, c, ts in (("Marantz 240 k 220 uF", 240e3, 220e-6, (3, 5)), ("Onkyo 330 k 22 uF", 330e3, 22e-6, (5,)), ("Carver 56 k 220 uF", 56e3, 220e-6, (3, 5))):
        print(f"  {name}: tau {r * c:.1f} s;", ", ".join(f"{t} s: {100 * (1 - math.exp(-t / r / c)):.0f}%" for t in ts))
    print("Marantz reservoirs, 2.2 k and 13 mF, 48 V to 5 V, bleeder alone:", round(settle(2200, 13e-3, 48, 5)), "s")
    print("Carver 74 V to 5 V, 22 k and 6.8 mF:", round(settle(22e3, 6.8e-3, 74, 5) / 60, 1), "min")


# --- Figures -------------------------------------------------------------

BLUE, RED, GREEN, GREY = "#2563eb", "#dc2626", "#16a34a", "#64748b"


def fig_inrush():
    b = []
    W = 0.3
    x = lambda t: 60 + t / W * 500
    y1 = lambda v: 150 - v / 50 * 110
    y2 = lambda i: 310 - i / 30 * 110
    for v in (0, 25, 50):
        b.append(f'<path d="M60 {y1(v):.0f}H560" opacity="0.25"/>' + s.text(52, y1(v) + 4, f"{v} V", "end"))
    for i in (0, 10, 20, 30):
        b.append(f'<path d="M60 {y2(i):.0f}H560" opacity="0.25"/>' + s.text(52, y2(i) + 4, f"{i} A", "end"))
    for t in (0, .1, .2, .3):
        b.append(s.text(x(t), 330, f"{t * 1000:.0f} ms", "middle"))
    for r, col, w in ((0, RED, 1.4), (10, BLUE, 1.6)):
        ts, vs, ip, _ = start(r, seconds=W)
        k = range(0, len(ts), 12)
        b.append(s.path([(x(ts[n]), y1(vs[n])) for n in k], col, 2.2))
        b.append(s.path([(x(ts[n]), y2(ip[n])) for n in k], col, w))
    b += [s.text(60, 26, "Voltage on each rail", extra=' font-weight="bold"'), s.text(60, 186, "Current from the mains", extra=' font-weight="bold"'),
          s.text(330, 26, "Directly connected", fill=RED), s.text(460, 26, "Through 10 Ω", fill=BLUE)]
    s.frame(600, 345, "Charging from empty, with and without a 10 ohm resistor in the primary", b)


def fig_flux():
    b = []
    y = lambda v: 170 - v / 4 * 130
    x = lambda a: 60 + a / (4 * math.pi) * 500
    for v in (-1, 0, 1, 2, 3, 4):
        b.append(f'<path d="M60 {y(v):.0f}H560" opacity="0.25"/>' + s.text(52, y(v) + 4, f"{v} T", "end"))
    b.append(f'<path d="M60 {y(B_SAT):.0f}H560" stroke="{GREY}" stroke-dasharray="5 4"/>')
    b.append(s.text(566, y(B_SAT) + 4, "Saturates", fill=GREY))
    for a0, rem, col in ((math.pi / 2, 0, GREEN), (0, 0, BLUE), (0, B_REMAIN, RED)):
        pts = [(x(p), y(rem + B_NORMAL * (math.cos(a0) - math.cos(a0 + p)))) for p in (n * math.pi / 40 for n in range(161))]
        b.append(s.path(pts, col))
    b += [s.text(60, 20, "Switched on at the mains peak", fill=GREEN), s.text(260, 20, "At zero crossing", fill=BLUE),
          s.text(375, 20, "At zero crossing, core still magnetized", fill=RED), s.text(310, 236, "Two mains cycles", "middle")]
    s.frame(630, 245, "Flux demanded of the core after switch-on, for three starting conditions", b)


if __name__ == "__main__":
    if "--inrush" in sys.argv:
        fig_inrush()
    elif "--flux" in sys.argv:
        fig_flux()
    else:
        numbers()

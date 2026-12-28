#!/usr/bin/env python3
"""Calculations and figures for Protection Circuits.

    python3 -B protection_model.py            tables
    python3 -B protection_model.py --limits   limiter lines, loads, and safe area

Standard library only. Running example: +/-45 V rails, 40 V peak, 0.22 ohm
emitter resistors, two output pairs. Limiter: a transistor turning on at
0.65 V, fed from the emitter resistor through R1, with R2 to ground through a
diode, as drawn in the Carver. Safe area: 2SC3857 at 25 C case, points read by
eye in tools/devices. warm() scales it for a hotter case.
Detector: one resistor and one capacitor. Not measured, no SPICE.
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "devices"))
import device_model as dm  # noqa: E402

RAIL, PEAK, VBE, VD = 45.0, 40.0, 0.65, 0.65
BLUE, RED, GREEN = "#2563eb", "#dc2626", "#16a34a"


def limit(vout, re, r1, r2, n=1):
    """Limiting current, A, in the upper half, against output voltage."""
    k = r2 / (r1 + r2)
    if r2 > 1e8 or vout + VBE <= VD:      # no slope, or diode off
        return n * VBE / re
    return n * (VBE + (1 - k) * (vout - VD)) / k / re


def locus(z, deg, n=361):
    """(Vce, I) of the upper half for a full-power sine wave."""
    out = []
    for k in range(n):
        t = math.pi * k / (n - 1)
        out.append((RAIL - PEAK * math.sin(t + math.radians(deg)), PEAK / z * math.sin(t)))
    return out


R1, R2 = 270.0, 6800.0


def marantz(vo, half="upper", link=1000.0, von=0.6, vd=0.6):
    """Current at which one half of the Marantz limiter starts to act, A, for an output voltage.

    From the redrawn schematic: 100 ohm (R736, R737) from each emitter resistor to a base, 150 ohm
    (R732, R733) from each base to the output, 3.3 kohm (R730, R731) from each base to a point held
    near ground by a diode (H717 above ground, H718 below), and R729 (1 kohm) joining those two
    points. The transistor under test is at the edge of conduction; the other half carries no
    current. Diodes are ideal with a fixed drop. By symmetry the lower half is the upper at -vo.
    """
    if half == "lower":
        vo = -vo
    gs, gb, gp, gl = 1 / 100, 1 / 150, 1 / 3300, 1 / link
    bu = vo + von                               # base of the half under test
    # other base: its emitter resistor carries nothing, so 100 and 150 ohm both return to vo
    go = 1 / (1 / gp + 1 / (gs + gb))           # that whole path, from vo to its 3.3k's far end
    # nodal equations for p and n, with each diode off or clamping
    for clamp_p in (False, True):
        for clamp_n in (False, True):
            if clamp_p and clamp_n:
                p, n = vd, -vd
            elif clamp_p:
                p = vd
                n = (go * vo + gl * p) / (go + gl)
            elif clamp_n:
                n = -vd
                p = (gp * bu + gl * n) / (gp + gl)
            else:
                a, b, c = gp + gl, go + gl, gl
                det = a * b - c * c
                p = (gp * bu * b + c * go * vo) / det
                n = (a * go * vo + c * gp * bu) / det
            ip = gp * (bu - p) + gl * (n - p)   # current left over for the diode at p
            in_ = go * (n - vo) + gl * (n - p)  # current the diode at n must supply
            if (ip >= -1e-12 if clamp_p else p <= vd + 1e-9) and (in_ >= -1e-12 if clamp_n else n >= -vd - 1e-9):
                need = gb * von + gp * (bu - p)     # current that must arrive through the 100 ohm
                return (von + need / gs) / 0.2
    raise RuntimeError("no consistent state")


def warm(table, v, case):
    """Safe area at a warmer case: every point reduced as heat is. Cautious for second breakdown."""
    return dm.loglog(table, v) * (150 - case) / 125


def limiter(kind, pairs=2):
    """Upper-half limit against output voltage: none, fixed, slope, or marantz (one pair, 0.2 ohm)."""
    return {"none": lambda v: math.inf, "fixed": lambda v: limit(v, 0.22, R1, 1e9, pairs),
            "slope": lambda v: limit(v, 0.22, R1, R2, pairs), "marantz": lambda v: max(0.0, marantz(v))}[kind]    # it can only turn a transistor off


def drive(z, deg, peak, lim, rail=RAIL, n=1440, cycles=4, diode=0.7):
    """A sine wave into R and L, or R and C, in series, with a limiter: one settled cycle.

    Each row: (wanted V, output V, load A, transistor A, limiting). Transistor current is
    positive in the upper half. While the limiter acts, the output goes to the first lower voltage at
    which the load accepts what the limit allows. If there is none, the load drives the output
    past the opposite rail, and a catch diode takes the rest. There the limit is lower, so the
    limiter holds itself on until the load's current has fallen to that limit. The limiter is
    instant and Class B ideal, so a real one is slower and may oscillate. Backward Euler, period 1.
    """
    w, dt = 2 * math.pi, 1 / n
    phi = math.radians(deg)
    r, x = z * math.cos(phi), z * math.sin(phi)
    i = peak / z * math.sin(-w * dt - phi)
    if x >= 0:
        a, state = r + x / w / dt, None                     # v = a i + b, with b = -L/dt times the last i
    else:
        a, state = r - x * w * dt, peak / z * -x * math.sin(-w * dt - phi - math.pi / 2)
    rows, held, low = [], 0.0, -(rail + diode)
    for k in range(n * cycles):
        want = peak * math.sin(w * k * dt)
        b = -x / w / dt * i if x >= 0 else state
        i = (want - b) / a
        v, q, acting = want, i, False
        s = 1.0 if i > 0 else -1.0
        if held and (low - held * b) / a > lim(low):        # still held at the opposite rail
            v, acting = held * low, True
            i, q = (v - b) / a, held * lim(low)
        elif abs(i) > lim(s * want):                        # solved for the upper half, mirrored by s
            acting = True
            over = lambda u: (u - s * b) / a - lim(u)
            hi, steps = s * want, 64
            gap, found = (hi - low) / steps, False
            for m in range(1, steps + 1):
                if over(hi - gap) <= 0:
                    lo, found = hi - gap, True
                    for _ in range(40):
                        mid = (lo + hi) / 2
                        lo, hi = (lo, mid) if over(mid) > 0 else (mid, hi)
                    break
                hi -= gap
            v = s * (lo if found else low)
            i = (v - b) / a
            q = i if found else s * lim(low)
            held = 0.0 if found else s
        else:
            held = 0.0
        if x < 0:
            state += -x * w * dt * i
        if k >= n * (cycles - 1):
            rows.append((want, v, i, q, acting))
    return rows


def summary(rows, rail=RAIL):
    """Average heat in both halves, peak heat in one, real power, share of time limiting."""
    n = len(rows)
    heat = [(rail - v) * q if q > 0 else (rail + v) * -q for _, v, _, q, _ in rows]
    return sum(heat) / n, max(heat), sum(v * i for _, v, i, _, _ in rows) / n, sum(r[4] for r in rows) / n


def trip(rc, vth, v):
    return -rc * math.log(1 - vth / v)


def tables():
    print("Limiter, per device 0.22 ohm; two pairs total")
    for name, a in (("current only", (0.22, R1, 1e9)), (f"one slope, {R1:.0f}/{R2:.0f}", (0.22, R1, R2))):
        print(f"  {name}:", *(f"{v:+.0f} V {limit(v,*a,2):.1f} A" for v in (-40, 0, 20, 40)))
        i = limit(0, *a, 1)
        print(f"     into a short: {i*RAIL:.0f} W in each device, {2*i*RAIL:.0f} W in all")
    print("Carver left, 270/4700, 0.22 ohm, two devices:", *(f"{v} V {limit(v,.22,270,4700,2):.1f} A" for v in (0, 20, 40, 56.6)))
    print("Marantz, output at 0 V, 0.2 ohm, 100/150 divider, 0.6 V:", round(0.6 / (150 / 250) / 0.2, 1), "A")
    print("Marantz in full: output V, upper limit A, voltage across it, W; without R729")
    for v in (34.6, 20, 10, 0, -10, -20, -34.6):
        i, j = marantz(v), marantz(v, link=1e9)
        print(f"  {v:+.1f} V: {i:.1f} A at {47 - v:.0f} V, {i * (47 - v):.0f} W; without the link {j:.1f} A, {j * (47 - v):.0f} W")
    for z, w, d in ((8, 75, 0), (4, 75, 0), (8, 75, 45), (8, 75, 60), (4, 75, 45), (4, 75, 60)):
        pk = math.sqrt(2 * w * z)
        pts = [(pk * math.sin(math.pi * k / 360 + math.radians(d)), pk / z * math.sin(math.pi * k / 360)) for k in range(361)]
        print(f"  Marantz, {w} W, {z} ohm at {d} deg: smallest margin {min(marantz(v) - i for v, i in pts):+.1f} A")
    for c in (25, 50, 75):
        k = lambda table: next((v for v in range(20, 91) if limit(RAIL - v, 0.22, R1, R2, 2) > 2 * warm(table, v, c)), None)
        print(f"  case {c} C: limiter passes more than the steady area from {k(dm.SOA_DC)} V, the 100 ms area from {k(dm.SOA_100MS)} V; steady area at 45 V {2 * warm(dm.SOA_DC, 45, c):.1f} A, 100 ms {2 * warm(dm.SOA_100MS, 45, c):.1f} A")
    print("Limiter at work, 40 V peak wanted: heat W average and peak, real W, share of time limiting, farthest output V")
    for kind, rail in (("none", RAIL), ("fixed", RAIL), ("slope", RAIL), ("marantz", 47.0)):
        for z, d in ((8, 0), (4, 0), (8, 45), (4, 45), (4, 60), (4, -45)):
            rows = drive(z, d, PEAK if kind != "marantz" else 34.6, limiter(kind), rail)
            h, pk, w, share = summary(rows, rail)
            print(f"  {kind:8s} {z} ohm {d:+d}: {h:5.1f} {pk:5.0f} {w:5.1f} {100*share:5.1f}%  {max(abs(r[1]) for r in rows):.1f} V")
    print("Safe area per device at 45 V: DC", round(dm.loglog(dm.SOA_DC, 45), 1), "A, 100 ms", round(dm.loglog(dm.SOA_100MS, 45), 1), "; at 85 V", round(dm.loglog(dm.SOA_DC, 85), 2), round(dm.loglog(dm.SOA_100MS, 85), 2))
    for z, d in ((8, 0), (4, 0), (8, 45), (8, 60), (4, 45), (4, 60)):
        m = min(limit(RAIL - v, 0.22, R1, R2, 2) - i for v, i in locus(z, d))
        c = min(limit(RAIL - v, 0.22, R1, 1e9, 2) - i for v, i in locus(z, d))
        print(f"  {z} ohm {d} deg: margin one slope {m:+.1f} A, current only {c:+.1f} A")
    print("\nDC detector, threshold 1 V")
    for rc in (0.03, 0.1, 0.3, 1, 3):
        f = PEAK / (2 * math.pi * rc * 1.0)
        print(f"  RC {rc} s: full-power bass trips below {f:.1f} Hz; 45 V fault {trip(rc,1,45)*1e3:.0f} ms, 5 V {trip(rc,1,5)*1e3:.0f} ms, 1.5 V {trip(rc,1,1.5):.2f} s")
    r = 6.0
    print("\n45 V into a 6 ohm coil:", round(45 / r, 1), "A,", round(45 * 45 / r), "W;", *(f"{t} ms {45*45/r*t/1e3:.0f} J" for t in (30, 100, 1000)))
    p = 1 / (1 / 22e3 + 1 / 22e3 + 1 / 6.8e3)
    print("Onkyo detector: time constant", round(p * 220e-6, 2), "s; share of one channel's DC", round((1 / 22e3) * p, 3))
    q = limit(0, .22, R1, R2, 2) * RAIL
    print("Short circuit, limiting on both halves:", round(q), "W; normal worst sine", round(2 * RAIL ** 2 / (math.pi ** 2 * 8)), "W; 200 J/C sink rises 60 C in", round(60 * 200 / q), "s")


def text(x, y, s, a="start", fill="currentColor"):
    return f'<text x="{x:g}" y="{y:g}" text-anchor="{a}" fill="{fill}" stroke="none">{s}</text>'


def fig_limits():
    x0, y0, w, h = 55, 30, 520, 270
    X = lambda v: round(x0 + w * v / 90, 1)
    Y = lambda i: round(y0 + h * (1 - i / 14), 1)
    b = [text(x0, 18, "Current, both devices together, A")]
    for i in range(0, 15, 2):
        b += [f'<path d="M{x0} {Y(i)}H{x0+w}" opacity="0.2"/>', text(x0 - 6, Y(i) + 4, str(i), "end")]
    for v in range(0, 91, 15):
        b += [f'<path d="M{X(v)} {y0}V{y0+h}" opacity="0.2"/>', text(X(v), y0 + h + 18, f"{v} V", "middle")]
    b.append(text(x0 + w / 2, y0 + h + 36, "Voltage across the output transistor", "middle"))

    def line(pts, c, extra=""):
        pts = [(v, i) for v, i in pts if 0 <= v <= 90 and 0 <= i <= 14]
        b.append(f'<polyline points="{" ".join(f"{X(v)},{Y(i)}" for v, i in pts)}" stroke="{c}" stroke-width="2"{extra}/>')
    line([(v / 2, 2 * dm.loglog(dm.SOA_100MS, max(v / 2, 2))) for v in range(20, 181)], RED)
    line([(v / 2, 2 * dm.loglog(dm.SOA_DC, max(v / 2, 2))) for v in range(20, 181)], RED, ' stroke-dasharray="6 4"')
    line([(v / 2, limit(RAIL - v / 2, 0.22, R1, R2, 2)) for v in range(0, 181)], GREEN)
    line(locus(8, 0), "currentColor")
    line(locus(8, 60), BLUE)
    line(locus(4, 60), BLUE, ' stroke-dasharray="4 3"')
    for y, c, s, d in ((0, RED, "Safe area, 100 ms", ""), (1, RED, "Safe area, steady", "6 4"), (2, GREEN, "Limiter", ""), (3, "currentColor", "8 Ω resistor", ""), (4, BLUE, "8 Ω, 60° reactive", ""), (5, BLUE, "4 Ω, 60° reactive", "4 3")):
        yy = 46 + 17 * y
        b += [f'<path d="M415 {yy}H440" stroke="{c}" stroke-width="2"' + (f' stroke-dasharray="{d}"' if d else "") + "/>", text(447, yy + 4, s)]
    print('<svg viewBox="0 0 610 345" width="610" role="img" aria-label="Output current against transistor voltage: safe area curves, a sloping limiter line, and the paths of three loads" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">')
    print("\n".join(b) + "\n</svg>")


if __name__ == "__main__":
    {"--limits": fig_limits}.get(sys.argv[1] if len(sys.argv) > 1 else "", tables)()

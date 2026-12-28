#!/usr/bin/env python3
"""Calculations and figures for the Thermal Engineering chapter.

    python3 -B thermal_model.py            tables
    python3 -B thermal_model.py --warmup   junction, case and heatsink against time
    python3 -B thermal_model.py --fins     heatsink performance against fin spacing

Standard library only. One channel of the running example: +/-45 V, one output
pair, ideal Class B heat with nothing added for bias unless stated.

Junction to case is 0.83 C/W, the 2SC3857's rating. Its split into three time
constants is ASSUMED, chosen so that the result at 100 ms agrees with that
datasheet's single-pulse limit (10.7 A at 40 V, 125 C of rise: 0.29 C/W).
Interface values are onsemi's AN1040/D, Table 1. Heatsink values are round
numbers. Fins use Elenbaas's channel correlation in Bar-Cohen and Rohsenow's
form, for isothermal plates, plus radiation from the outline. Nothing measured.
"""
import math
import sys

RAIL, RL = 45.0, 8.0
RJC = 0.83
FOSTER = [(0.07, 0.002), (0.17, 0.05), (0.59, 0.8)]     # C/W, seconds
RCS, RSA = 0.36, 1.0                                    # greased mica, TO-3; round heatsink, per channel
CCASE, CSINK = 12.0, 500.0                              # J/K, assumed: metal package; 0.55 kg of aluminium
BLUE, RED, GREEN = "#2563eb", "#dc2626", "#16a34a"


def class_b(w, rl=RL, rail=RAIL):
    """Heat of an ideal Class B channel on a resistor, both devices together."""
    vp = math.sqrt(2 * w * rl)
    return 2 * rail * vp / (math.pi * rl) - w


def worst(rl=RL, rail=RAIL):
    return 2 * rail ** 2 / (math.pi ** 2 * rl)


def zjc(t):
    return sum(r * (1 - math.exp(-t / tau)) for r, tau in FOSTER)


def steady(heat, amb=25.0, rcs=RCS, rsa=RSA, pairs=1):
    each = heat / (2 * pairs)
    sink = amb + heat * rsa
    return sink, sink + each * rcs, sink + each * (rcs + RJC)


def ripple(f, w=51.0):
    """Junction swing in one device within a cycle: peak to peak, and peak above average."""
    vp = math.sqrt(2 * w * RL)
    n, t = 4000, 1 / f
    v = [vp * math.sin(2 * math.pi * k / n) for k in range(n)]
    p = [(RAIL - x) * x / RL if x > 0 else 0.0 for x in v]
    total = [0.0] * n
    for r, tau in FOSTER:
        a = math.exp(-t / n / tau)
        x = 0.0
        for q in p:                              # one cycle from zero, then the settled start
            x = x * a + (1 - a) * r * q
        x /= 1 - a ** n
        for k, q in enumerate(p):
            x = x * a + (1 - a) * r * q
            total[k] += x
    return max(total) - min(total), max(total) - sum(p) / n * RJC


def warmup(heat):
    """Two equal devices on one sink; log-spaced (t, junction, case, sink)."""
    each, sink, case = heat / 2, 25.0, 25.0
    out, t, nxt = [], 0.0, 2e-3
    while t < 7200:
        dt = 1e-3 if t < 0.1 else 1e-2 if t < 30 else 0.5
        case += dt * (each - (case - sink) / RCS) / CCASE
        sink += dt * (2 * (case - sink) / RCS - (sink - 25) / RSA) / CSINK
        t += dt
        if t >= nxt:
            out.append((t, case + each * zjc(t), case, sink))
            nxt *= 1.12
    return out


def fins(s, height, width=0.2, depth=0.04, thick=0.002, dt=40.0, eps=0.85, amb=298.0):
    """Vertical finned sink: thermal resistance and the radiated share."""
    tm = amb + dt / 2
    k, nu, pr = 0.0270, 1.7e-5, 0.71
    ra = 9.81 / tm * dt * s ** 3 / nu ** 2 * pr * s / height           # channel Rayleigh number
    h = (576 / ra ** 2 + 2.873 / math.sqrt(ra)) ** -0.5 * k / s
    n = (width + s) / (s + thick)                                      # not rounded, so curves are smooth
    conv = h * n * 2 * depth * height * dt
    outline = width * height + 2 * depth * height + 2 * depth * width  # front, ends, top and bottom
    rad = eps * 5.67e-8 * outline * ((amb + dt) ** 4 - amb ** 4)
    return dt / (conv + rad), rad / (conv + rad)


def best(height, dt=40.0):
    return min((fins(s / 10000, height, dt=dt)[0], s / 10) for s in range(20, 300))


def tables():
    print("Heat W: worst 8, 4 ohm", round(worst(), 1), round(worst(4), 1), "| 12.5 W:", round(class_b(12.5), 1), " 100 W:", round(class_b(100), 1))
    print("\nsink, case, junction at 25 | 40 C ambient")
    for name, q in (("idle 118 mA", 10.6), ("1/8 power", class_b(12.5)), ("worst 8 ohm", worst()), ("worst 4 ohm", worst(4))):
        print(f"  {name:12s} {q:6.1f} W ", *(f"{x:.0f}" for x in steady(q)), "|", *(f"{x:.0f}" for x in steady(q, 40)))
    print("\nworst 8 ohm, 25 C, by interface: case-sink, junction")
    for name, r in (("bare greased", .1), ("mica greased", .36), ("bare dry", .5), ("mica dry", 1.3), ("TO-220 mica greased", 1.6), ("TO-220 mica dry", 3.4)):
        print(f"  {name:20s} {r:4.2f}  {worst()/2*r:5.1f}  {steady(worst(), rcs=r)[2]:.0f}")
    print("\nworst 4 ohm, 40 C ambient: sink, case, junction")
    for name, kw in (("as is", {}), ("two pairs", dict(pairs=2)), ("half sink", dict(rsa=.5)), ("both", dict(pairs=2, rsa=.5))):
        print("  ", name, [round(x) for x in steady(worst(4), 40, **kw)])
    print("\nlargest sink for Tj 125, 40 ambient, worst 8:", round((125 - 40 - worst() / 2 * (RCS + RJC)) / worst(), 2),
          " for sink 60 at 25 ambient, 1/8 power:", round(35 / class_b(12.5), 2))
    print("\nZjc at 1 10 100 ms 1 s:", [round(zjc(t), 3) for t in (.001, .01, .1, 1)], "datasheet at 100 ms", round(125 / (40 * 10.7), 2))
    print("junction swing in a cycle, p-p and peak above average, at 51 W out:")
    for f in (5, 20, 50, 100, 1000):
        print("  ", f, "Hz", *(round(x, 1) for x in ripple(f)))
    w = warmup(worst())
    for t in (.01, .1, 1, 10, 60, 300, 600, 1800, 3600):
        r = min(w, key=lambda x: abs(x[0] - t))
        print(f"  t={t:7} junction {r[1]:.0f} case {r[2]:.0f} sink {r[3]:.0f}")
    print("\nFins, 200 wide 40 deep, 40 C rise: height mm, best gap mm, C/W; at 3 mm; radiated; unpainted C/W")
    for h in (.05, .1, .15):
        r, s = best(h)
        g = s / 1000
        print(f"  {h*1000:.0f}  {s}  {r:.2f}  {fins(.003, h)[0]:.2f}  {fins(g, h)[1]*100:.0f}%  {fins(g, h, eps=.05)[0]:.2f}")
    print("against rise, 100 mm tall, 8 mm gap:", [(d, round(fins(.008, .1, dt=d)[0], 2)) for d in (10, 20, 40, 60)])
    print("\nIdeal Class B worst per channel, 8 ohm: Marantz 47 V", round(worst(8, 47), 1), " Onkyo 52 V", round(worst(8, 52), 1))


# --- Figures ---------------------------------------------------------------

def frame(w, h, label, body):
    print(f'<svg viewBox="0 0 {w} {h}" width="{w}" role="img" aria-label="{label}" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">')
    print("\n".join(body))
    print("</svg>")


def text(x, y, s, a="start", fill="currentColor"):
    return f'<text x="{x:g}" y="{y:g}" text-anchor="{a}" fill="{fill}" stroke="none">{s}</text>'


def path(pts, color):
    return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" stroke="{color}" stroke-width="2"/>'


def fig_warmup():
    x0, y0, w, h, lo, hi, top = 60, 30, 500, 240, .01, 7200, 120
    X = lambda t: round(x0 + w * math.log(t / lo) / math.log(hi / lo), 1)
    Y = lambda v: round(y0 + h * (1 - v / top), 1)
    b = [text(x0, 18, "Temperature, starting at 25 °C")]
    for v in range(0, 121, 20):
        b += [f'<path d="M{x0} {Y(v)}H{x0+w}" opacity="0.25"/>', text(x0 - 8, Y(v) + 4, f"{v} °C", "end")]
    for t, s in ((.01, "10 ms"), (.1, "100 ms"), (1, "1 s"), (10, "10 s"), (60, "1 min"), (600, "10 min"), (3600, "1 h")):
        b += [f'<path d="M{X(t)} {y0}V{y0+h}" opacity="0.25"/>', text(X(t), y0 + h + 18, s, "middle")]
    data = [r for r in warmup(worst()) if r[0] >= lo]
    for i, c, s, lx in ((1, RED, "Junction", 60), (2, BLUE, "Case", 150), (3, GREEN, "Heatsink", 220)):
        b += [path([(X(r[0]), Y(r[i])) for r in data], c), text(lx, y0 + h + 42, s, "start", c)]
    frame(600, 325, "Calculated warm-up on a logarithmic time scale. The junction rises about 20 degrees within seconds, the case follows, and the heatsink takes over half an hour to settle", b)


def fig_fins():
    x0, y0, w, h, top = 60, 30, 500, 230, 2.0
    X = lambda s: round(x0 + w * (s - 2) / 18, 1)
    Y = lambda v: round(y0 + h * (1 - v / top), 1)
    b = [text(x0, 18, "Thermal resistance, °C/W (lower is better)")]
    for v in (0, .5, 1, 1.5, 2):
        b += [f'<path d="M{x0} {Y(v)}H{x0+w}" opacity="0.25"/>', text(x0 - 8, Y(v) + 4, f"{v:g}", "end")]
    for s in range(2, 21, 2):
        b += [f'<path d="M{X(s)} {y0}V{y0+h}" opacity="0.25"/>', text(X(s), y0 + h + 18, f"{s}", "middle")]
    b.append(text(x0 + w, y0 + h + 40, "Gap between fins, mm", "end"))
    for ht, c, lx in ((.05, RED, 60), (.1, BLUE, 160), (.15, GREEN, 260)):
        pts = [(X(k / 10), Y(fins(k / 10000, ht)[0])) for k in range(20, 201, 2) if fins(k / 10000, ht)[0] <= top]
        b += [path(pts, c), text(lx, y0 + h + 40, f"{ht*1000:.0f} mm tall", "start", c)]
    frame(600, 310, "Calculated thermal resistance against fin gap for heatsinks of three heights. Each curve has a shallow minimum and rises steeply when the fins are close together", b)


if __name__ == "__main__":
    {"--warmup": fig_warmup, "--fins": fig_fins}.get(sys.argv[1] if len(sys.argv) > 1 else "", tables)()

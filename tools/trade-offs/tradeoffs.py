#!/usr/bin/env python3
"""Puts the three reference designs in the same room, for "The Engineering Trade-offs".

Standard library only. The inputs are SIMULATED results from simulations/class-a, class-ab
and class-d, typed in below or read from class-d/loss.json, plus one PUBLISHED noise figure
for the Class D controller. Everything printed is CALCULATED from them. Nothing is a measurement.

    python3 tradeoffs.py                    print the chapter's numbers
    python3 tradeoffs.py --figure response | position
"""
import json
import math
import pathlib
import sys

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "loudspeaker-load"))
import load_model                                                     # noqa: E402

BLUE, RED, GREEN, GREY = "#2563eb", "#dc2626", "#16a34a", "#64748b"
SENS = 88.0                                   # dB SPL at 1 m from 1 W into 8 ohm, assumed as in "Noise and Dynamic Range"
RL = 8.0
COLOR = {"Class A, 10 W": GREEN, "Class AB, 100 W": RED, "Class D, 100 W": BLUE}
NOISE = {"Class A, 10 W": 11e-6, "Class AB, 100 W": 27e-6, "Class D, 100 W": 200e-6}   # V; the last is published
CLIP = {"Class A, 10 W": 18, "Class AB, 100 W": 124, "Class D, 100 W": 125}
with open(HERE.parents[1] / "simulations" / "class-d" / "loss.json") as fh:
    LOSS = json.load(fh)


def db(x):
    return 20 * math.log10(abs(x))


# --- heat at one instant, for an output of v volts ------------------------

def heat_a(v, rail):
    return 41.0 - v * v / RL                  # constant power from the supply


def heat_ab(v, rail, iq=2 * .118, fixed=.026):
    i = abs(v) / RL
    return rail * (math.sqrt(i * i + 4 * iq * iq) + 2 * fixed) - v * v / RL


def heat_d(v, rail):
    i = abs(v) / RL
    m = min(int(i), len(LOSS["amps"]) - 2)
    sw = LOSS["switching_uJ"]
    e = sw[m] + (sw[m + 1] - sw[m]) * (i - m)
    r = LOSS["ron"] * 1.6 + .03
    return 4e5 * (1 - (v / rail) ** 2) * e * 1e-6 + (i * i + 1.28 ** 2 / 12) * r + 2 * (rail - 7) ** 2 / 3300 + rail * .025


def heat_low(v, rail):
    """The Class A circuit turned down to 60 mA: one output pair on 20 V rails."""
    return heat_ab(v, 20.0, .06, .017)


HEAT = {"Class A, 10 W": heat_a, "Class A circuit at 60 mA": heat_low, "Class AB, 100 W": heat_ab, "Class D, 100 W": heat_d}


def rail(watts):
    return 51.7 - 4.6 * math.sqrt(watts / 100)


def sine(fn, watts):
    pk = math.sqrt(2 * watts * RL)
    return sum(fn(pk * math.sin(2 * math.pi * (k + .5) / 720), rail(watts)) for k in range(720)) / 720


def music(fn, rms, peak):
    """Gaussian signal, limited at the peak, as in tools/architectures."""
    tot = wt = 0.0
    for k in range(-400, 401):
        g = math.exp(-(k / 100) ** 2 / 2)
        tot += g * fn(min(peak, abs(k / 100 * rms)), rail(rms * rms / RL))
        wt += g
    return tot / wt


# --- level at a loudspeaker -----------------------------------------------

def coil(f, load):
    """Class A and AB: 2 uH output coil, the rest of the output impedance ignored."""
    return load / (load + 2j * math.pi * f * 2e-6)


def lc(f, load):
    """Class D: the filter lies outside the loop."""
    s = 2j * math.pi * f
    y = s * .33e-6 + 1 / load + 1 / (10 + 1 / (s * .1e-6))
    return 1 / (1 + (s * 47e-6 + .03) * y)


def cable(f, load, r=.1):
    return load / (load + r)


def spread(h, lo=20, hi=20000):
    ref = db(h(1000, load_model.loudspeaker(1000)))
    r = [db(h(f, load_model.loudspeaker(f))) - ref for f in range(lo, hi + 1, 10)]
    return min(r), max(r)


def tables():
    r = lambda x, n=2: round(x, n)
    print("check of the Class AB heat formula against ngspice (27, 49, 62, 53 W at 0, 12.5, 50, 100 W):", [r(sine(heat_ab, w), 1) for w in (0, 12.5, 50, 100)])
    print("check of Class D against simulations/class-d (2.6, 4.3, 6.4, 7.3):", [r(sine(heat_d, w), 1) for w in (0, 12.5, 50, 100)])
    print("check of the 60 mA circuit at 0, 1.25, 4, 10 W:", [r(sine(heat_low, w), 1) for w in (0, 1.25, 4, 10)])
    print("\nmusic, 1.25 W average, peaks to 12.6 V (12 dB): heat per channel, then kWh a year for two channels, 3 h a day")
    for k, fn in HEAT.items():
        h = music(fn, math.sqrt(1.25 * RL), 12.65)
        print("  ", k, r(h, 1), "W;", r(h * 2 * 3 * 365 / 1000, 0), "kWh; share reaching the loudspeaker %", r(125 / (1.25 + h), 1))
    print("\nloudspeaker of", SENS, "dB for 1 W at 1 m")
    for k, v in NOISE.items():
        w = v * v / RL
        top = SENS + 10 * math.log10(CLIP[k])
        print("  ", k, "noise at 1 m dB SPL", r(SENS + 10 * math.log10(w), 0), "; loudest sine at 1 m", r(top, 1), "; noise at 1 W, %", r(100 * v / math.sqrt(8), 5))
    print("   average level at 1 m with 12 dB peaks: 10 W design", r(SENS + 10 * math.log10(1.25), 1), ", 100 W design", r(SENS + 10 * math.log10(12.5), 1))
    print("\nspread of level into the book's loudspeaker, 20 Hz to 20 kHz, dB relative to 1 kHz")
    for n, h in (("Class A and AB, 2 uH coil", coil), ("0.1 ohm of cable alone", cable), ("Class D filter", lc)):
        a, b = spread(h)
        c, d = spread(h, 20, 10000)
        print("  ", n, r(a), "to", r(b), "; to 10 kHz only", r(c), "to", r(d))
    z = load_model.loudspeaker
    print("   |Z| at 1, 5, 10, 20 kHz:", [r(abs(z(f)), 1) for f in (1e3, 5e3, 1e4, 2e4)], " Class D level at 5, 10, 20 kHz:", [r(db(lc(f, z(f))) - db(lc(1e3, z(1e3)))) for f in (5e3, 1e4, 2e4)])
    print("\npower against level: each step of 3 dB")
    for w in (1, 5, 10, 20, 50, 100, 200):
        pk = math.sqrt(2 * w * RL)
        v = pk + 7                              # about what the output stage and ripple need, assumed
        print(f"   {w} W: {10 * math.log10(w):.0f} dB above 1 W, rails about {v:.0f} V, worst Class B heat {2 * v * v / math.pi ** 2 / RL:.0f} W, true Class A heat {2 * v * pk / RL / 2:.0f} W")


def text(x, y, s, a="start", c="currentColor", extra=""):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{a}" fill="{c}" stroke="none"{extra}>{s}</text>'


def path(pts, c):
    return f'<path d="M{"L".join(f"{x:.1f} {y:.1f}" for x, y in pts)}" stroke="{c}" stroke-width="2.2"/>'


def frame(w, h, label, body):
    print(f'<svg viewBox="0 0 {w} {h}" width="{w}" role="img" aria-label="{label}" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">')
    print("\n".join(body) + "\n</svg>")


def response():
    x = lambda f: 60 + math.log10(f / 20) / 3 * 460
    y = lambda g: 70 - g * 28
    fs = [20 * 1000 ** (k / 240) for k in range(241)]
    b = [f'<path d="M60 {y(g)}H520" opacity="{.45 if g == 0 else .2}"/>' + text(52, y(g) + 4, f"{g:+d} dB".replace("-", "−").replace("+0", "0"), "end") for g in (1, 0, -1, -2, -3, -4)]
    b += [f'<path d="M{x(f):.0f} 36V186" opacity="0.12"/>' + text(x(f), 204, s, "middle") for f, s in ((20, "20 Hz"), (200, "200"), (2e3, "2 kHz"), (2e4, "20 kHz"))]
    for h, c in ((lc, BLUE), (coil, RED)):
        ref = db(h(1e3, load_model.loudspeaker(1e3)))
        b.append(path([(x(f), y(db(h(f, load_model.loudspeaker(f))) - ref)) for f in fs], c))
    b += [text(x(11e3), y(-2.2), "Class D", "end", BLUE), text(x(300), y(-.45), "Class A and Class AB", c=RED), text(60, 20, "Level at the loudspeaker", extra=' font-weight="bold"')]
    frame(550, 214, "Calculated level at the model loudspeaker for the three designs", b)


# heat at idle W, error at 1 W into 8 ohm in % (noise and high-frequency distortion combined), name, color, label offset, side
def points():
    e = lambda thd, noise: math.hypot(thd, 100 * noise / math.sqrt(8))
    return [(2.6, e(.0036, 200e-6), "Class D, 100 W", BLUE, 12, -8, "start"), (27, e(.0029, 27e-6), "Class AB, 100 W", RED, 12, -8, "start"),
            (41, e(.0007, 11e-6), "Class A, 10 W", GREEN, 0, 22, "middle"), (LOW[0], e(LOW[1], 11e-6), "Class A circuit at 60 mA, 10 W", GREY, 12, 14, "start")]


LOW = (3.2, .0065)                             # from simulations/class-a at 60 mA: heat at idle, THD % at 1 W, 20 kHz


def position():
    x = lambda h: 70 + math.log10(h / 1.5) / math.log10(60 / 1.5) * 430
    y = lambda e: 40 + (math.log10(.012) - math.log10(e)) / math.log10(.012 / .0005) * 200
    b = [f'<path d="M70 {y(e):.0f}H510" opacity="0.2"/>' + text(62, y(e) + 4, s, "end") for e, s in ((.01, "0.01%"), (.003, "0.003%"), (.001, "0.001%"))]
    b += [f'<path d="M{x(h):.0f} 40V240" opacity="0.15"/>' + text(x(h), 258, f"{h} W", "middle") for h in (2, 5, 10, 20, 50)]
    for h, e, n, c, dx, dy, a in points():
        b += [f'<circle cx="{x(h):.0f}" cy="{y(e):.0f}" r="7" fill="{c}" stroke="none"/>', text(x(h) + dx, y(e) + dy, n, a, c)]
    b += [text(70, 22, "Noise and distortion at 1 W", extra=' font-weight="bold"'), text(290, 278, "Heat at idle, one channel", "middle")]
    frame(560, 288, "The reference designs placed by idle heat and by error at one watt", b)


if __name__ == "__main__":
    if sys.argv[1:2] == ["--figure"]:
        globals()[sys.argv[2]]()
    else:
        tables()
        print("\nposition:", [(p[2], p[0], round(p[1], 4)) for p in points()])

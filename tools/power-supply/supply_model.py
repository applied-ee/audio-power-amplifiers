#!/usr/bin/env python3
"""Linear power supply model, used by "Power Supplies".

Standard library only. One rail of a split supply is stepped through time:
a rectified 60 Hz sine behind the transformer's resistance and a fixed diode
drop charges a reservoir capacitor while the amplifier draws from it. The
running example's channel draws half sine waves of up to 5 A from each rail.

Simplifications: winding resistance only (no leakage inductance), stiff mains,
constant 0.8 V for one diode, and a balanced share of the primary resistance in
each rail. Nothing here is a measurement or a SPICE run.

    python3 supply_model.py              print the chapter's numbers
    python3 supply_model.py --charge     charging pulses and ripple
    python3 supply_model.py --clip       rail and output at 1 kHz and 20 Hz
    python3 supply_model.py --phase      transformer drive from a triac
"""
import math
import sys

F, RL, DIODE = 60.0, 8.0, 0.8
DT = 1e-5
C, ESR = 10e-3, 0.02
DROPOUT = 2.0                      # assumed: least voltage the output stage needs


class Transformer:
    """Center-tapped secondary; regulation defined at rated resistive current."""
    def __init__(self, volts, va, reg):
        self.volts, self.va = volts, va
        self.rated = va / (2 * volts)
        self.r = volts * reg / self.rated
        self.peak = volts * (1 + reg) * math.sqrt(2)


T160 = Transformer(30, 160, 0.08)  # 32.4 V RMS unloaded, 45.8 V peak
T300 = Transformer(30, 300, 0.06)
T300HI = Transformer(35, 300, 0.06)


def run(tr, load, cap=C, seconds=0.6, start=None, extra_r=0.0, phase=0.0):
    """Return lists of time, rail voltage, and charging current."""
    v = tr.peak - DIODE if start is None else start
    ts, vs, ic = [], [], []
    r = tr.r + extra_r + ESR
    for n in range(int(seconds / DT)):
        t = n * DT
        il = load(t, v)
        src = tr.peak * abs(math.sin(2 * math.pi * F * t + phase)) - DIODE
        i = max(0.0, (src - v + ESR * il) / r)
        v += (i - il) * DT / cap
        ts.append(t)
        vs.append(v + ESR * (i - il))
        ic.append(i)
    return ts, vs, ic


def half_sine(peak_v, f):
    return lambda t, v: max(0.0, peak_v / RL * math.sin(2 * math.pi * f * t))


def steady(amps):
    return lambda t, v: amps


def stats(tr, load, cap=C):
    ts, vs, ic = run(tr, load, cap)
    k = len(ts) - int(0.3 / DT)
    vs, ic = vs[k:], ic[k:]
    m = len(vs)
    dc = sum(ic) / m
    rms = math.sqrt(sum(i * i for i in ic) / m)
    return dict(avg=sum(vs) / m, lo=min(vs), hi=max(vs), dc=dc, rms=rms, pk=max(ic),
                duty=sum(1 for i in ic if i > 0) / m)


def clean_power(tr, f, cap=C, channels=1, settle=0.3):
    """Largest sine that stays DROPOUT below the rail. One rail, one or two channels."""
    lo, hi = 10.0, 60.0
    for _ in range(12):
        p = (lo + hi) / 2
        one = half_sine(p, f)
        ts, vs, _ = run(tr, lambda t, v: channels * one(t, v), cap)
        k = int(settle / DT)
        ok = all(v - DROPOUT >= p * math.sin(2 * math.pi * f * t) for t, v in zip(ts[k:], vs[k:]))
        lo, hi = (p, hi) if ok else (lo, p)
    return lo * lo / (2 * RL)


SHOWN = 5000                       # steps kept by window(): 50 ms, three mains cycles


def window(tr, peak, f, ohms=RL, channels=1, cap=C, mains=1.0, fault=None, seconds=0.6):
    """Both rails and the output in steady state. f has to be a multiple of 20 Hz, so that 50 ms repeats.

    The output is held DROPOUT below its rail, and the load draws what the output really delivers.
    A fault affects the positive rail only: "diode" is one open rectifier diode, so that every second
    pulse is missing; "old" is a reservoir with a tenth of its capacitance and 0.3 ohm (assumed).
    Returns rows of: wanted, output, positive rail, negative rail, their charging currents.
    """
    caps, esr = [cap * (0.1 if fault == "old" else 1), cap], [0.3 if fault == "old" else ESR, ESR]
    v = [tr.peak * mains - DIODE] * 2
    rail, rows, steps = list(v), [], round(seconds / DT)
    for n in range(steps):
        s = math.sin(2 * math.pi * F * (n % SHOWN) * DT)
        want = peak * math.sin(2 * math.pi * f * (n % SHOWN) * DT)
        out = max(-max(0.0, rail[1] - DROPOUT), min(max(0.0, rail[0] - DROPOUT), want))
        il, ic = (max(0.0, out) * channels / ohms, max(0.0, -out) * channels / ohms), [0.0, 0.0]
        for j in (0, 1):
            src = tr.peak * mains * (max(0.0, s) if j == 0 and fault == "diode" else abs(s)) - DIODE
            ic[j] = max(0.0, (src - v[j] + esr[j] * il[j]) / (tr.r + esr[j]))
            v[j] += (ic[j] - il[j]) * DT / caps[j]
            rail[j] = v[j] + esr[j] * (ic[j] - il[j])
        if n >= steps - SHOWN:
            rows.append((want, out, rail[0], rail[1], ic[0], ic[1]))
    return rows


def window_summary(rows, tr, ohms=RL, mains=1.0):
    """For the positive rail: average, lowest, ripple, peak pulse, share of time charging. Then winding amps RMS, output watts, share of time clipped."""
    n, up, ic = len(rows), [r[2] for r in rows], [r[4] for r in rows]
    return (sum(up) / n, min(up), max(up) - min(up), max(ic), sum(i > 0 for i in ic) / n, math.sqrt(sum(r[4] ** 2 + r[5] ** 2 for r in rows) / 2 / n),
            sum(r[1] ** 2 for r in rows) / ohms / n, sum(abs(r[0] - r[1]) > 1e-9 for r in rows) / n)


def inrush(tr, extra_primary=0.0):
    """Empty capacitors, switched on at the peak of the mains. Core effects excluded."""
    a = tr.peak / math.sqrt(2) / 120
    ts, vs, ic = run(tr, steady(0.0), start=0.0, seconds=0.5, phase=math.pi / 2, extra_r=2 * a * a * extra_primary)
    done = next((t for t, v in zip(ts, vs) if v > 0.9 * (tr.peak - DIODE)), None)
    return max(ic), 2 * a * max(ic), done


def numbers():
    r = lambda x, n=2: round(x, n)
    for name, tr in (("30 V 160 VA 8%", T160), ("30 V 300 VA 6%", T300), ("35 V 300 VA 6%", T300HI)):
        print(f"\n{name}: rated A {r(tr.rated)}, ohms per rail {r(tr.r)}, unloaded rail {r(tr.peak - DIODE, 1)}")
        s = stats(tr, steady(5 / math.pi))
        print("  steady 1.59 A:", {k: r(x) for k, x in s.items()}, "ripple p-p", r(s["hi"] - s["lo"]), "rms/dc", r(s["rms"] / s["dc"]))
        s = stats(tr, half_sine(40, 1000))
        print("  100 W, 1 kHz:", {k: r(x) for k, x in s.items()}, "ripple p-p", r(s["hi"] - s["lo"]))
        print("  clean W, one channel at 20, 50, 1000 Hz:", [r(clean_power(tr, f), 0) for f in (20, 50, 1000)],
              " two channels on the same supply:", [r(clean_power(tr, f, channels=2), 0) for f in (20, 1000)])
        print("  inrush: secondary A, primary A, s to 90%:", [r(x, 3) for x in inrush(tr)], " with 10 ohm in primary:", [r(x, 3) for x in inrush(tr, 10)])
    print("\n160 VA, steady 1.59 A, by capacitance: uF, ripple p-p, average, lowest, peak A, RMS A, clean W at 20 Hz and 1 kHz")
    for c in (2.2e-3, 4.7e-3, 10e-3, 22e-3):
        s = stats(T160, steady(5 / math.pi), c)
        print("  ", r(c * 1e6, 0), r(s["hi"] - s["lo"]), r(s["avg"], 1), r(s["lo"], 1), r(s["pk"], 1), r(s["rms"]),
              r(clean_power(T160, 20, c), 0), r(clean_power(T160, 1000, c), 0))
    print("simple I t / C at 1.59 A, 1/120 s, 10 mF:", r(5 / math.pi / 120 / C))
    s = stats(T160, steady(5 / math.pi))
    print("capacitor ripple A RMS, charging part:", r(math.sqrt(s["rms"] ** 2 - s["dc"] ** 2)))
    print("stored J at 45 V", r(C * 45 ** 2 / 2, 1), "usable down to 42 V", r(C * (45 ** 2 - 42 ** 2) / 2), "drawn per rail in 1/120 s", r(45 * 5 / math.pi / 120))
    for n, w, c, v in (("Marantz", 75, 13e-3, None), ("Onkyo", 80, 12e-3, 52.3)):
        ia = 2 * math.sqrt(2 * w / RL) / math.pi
        print(n, "average A per rail, both channels", r(ia), "upper ripple estimate V", r(ia / 120 / c))
    print("bleeders: Marantz tau s", r(2200 * 13e-3, 0), "Carver tau s", r(22e3 * 6.8e-3, 0), "74 V to 1 V, min", r(22e3 * 6.8e-3 * math.log(74) / 60, 1))
    fc = 1 / (2 * math.pi * 30 * 220e-6)
    print("Onkyo 30 ohm + 220 uF: corner Hz", r(fc, 0), "at 120 Hz dB", r(-10 * math.log10(1 + (120 / fc) ** 2), 1))
    i = 10 / 10e3
    print("Carver: 10 V at the sense node means chain mA", r((i * 1e4 + .6) / 1e4 * 1e3), "trimmer k", r((114 - 10.6) / 1.06 - 56, 1))
    print("diode current averages half the rail current:", r(5 / math.pi / 2), "reverse volts at 45 V rails, high line", r(2 * 45.8 * 1.1, 0))


# --- Figures -------------------------------------------------------------

BLUE, RED, GREEN, GREY = "#2563eb", "#dc2626", "#16a34a", "#64748b"


def text(x, y, s, a="start", fill="currentColor", extra=""):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{a}" fill="{fill}" stroke="none"{extra}>{s}</text>'


def path(pts, color, w=2.2, extra=""):
    return f'<path d="M{"L".join(f"{x:.1f} {y:.1f}" for x, y in pts)}" stroke="{color}" stroke-width="{w}"{extra}/>'


def frame(w, h, label, body):
    print(f'<svg viewBox="0 0 {w} {h}" width="{w}" role="img" aria-label="{label}" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">')
    print("\n".join(body))
    print("</svg>")


def grid(x0, x1, ys):
    return '<path d="' + "".join(f"M{x0} {y:.0f}H{x1}" for y in ys) + '" stroke-width="0.8" opacity="0.3"/>'


def charge():
    """Two mains cycles, steady load."""
    ts, vs, ic = run(T160, steady(5 / math.pi))
    k0, span = int(0.5 / DT), 2 / F
    pick = range(k0, k0 + int(span / DT), 12)
    x = lambda t: 60 + 500 * (t - ts[k0]) / span
    y1 = lambda v: 190 - 3.2 * v
    y2 = lambda i: 350 - 11 * i
    b = [grid(60, 560, [y1(v) for v in (0, 20, 40)] + [y2(i) for i in (0, 5, 10)])]
    b.append(path([(x(ts[k]), y1(max(0, T160.peak * abs(math.sin(2 * math.pi * F * ts[k])) - DIODE))) for k in pick], GREY, 1.4, ' stroke-dasharray="4 4"'))
    b.append(path([(x(ts[k]), y1(vs[k])) for k in pick], BLUE))
    b.append(path([(x(ts[k]), y2(ic[k])) for k in pick], RED))
    b.append(f'<path d="M60 {y2(5/math.pi):.1f}H560" stroke="{GREEN}" stroke-width="1.8"/>')
    b += [text(60, 24, "Voltage on one rail", extra=' font-weight="bold"'), text(60, 222, "Current", extra=' font-weight="bold"')]
    b += [text(52, y1(v) + 4, f"{v} V", "end") for v in (0, 20, 40)] + [text(52, y2(i) + 4, f"{i} A", "end") for i in (0, 5, 10)]
    b += [text(200, 24, "Rail", fill=BLUE), text(240, 24, "Rectified, before the capacitor", fill=GREY),
          text(130, 222, "Charging the capacitor", fill=RED), text(280, 222, "Drawn by the amplifier", fill=GREEN),
          text(560, 372, "Two cycles of 60 Hz mains", "end")]
    frame(600, 385, "Rail voltage and charging current: the capacitor charges in short pulses of several amps while the load draws a steady 1.6 amps", b)


def clip():
    """100 W demanded: output against the positive rail at two frequencies."""
    b = []
    for f, x0, name in ((1000, 60, "1 kHz"), (20, 330, "20 Hz")):
        ts, vs, _ = run(T160, half_sine(40, f))
        # window around the lowest margin
        k = int(0.3 / DT)
        gap = [(vs[n] - 40 * math.sin(2 * math.pi * f * ts[n]), n) for n in range(k, len(ts) - 2600)]
        c = min(gap)[1]
        span = 0.05 if f == 20 else 0.02
        a = max(0, c - int(span / 2 / DT))
        n_pts = int(span / DT)
        x = lambda n: x0 + 230 * (n - a) / n_pts
        y = lambda v: 230 - 4 * v
        idx = [n for n in range(a, min(a + n_pts, len(ts)))]
        b.append(grid(x0, x0 + 230, [y(0), y(20), y(40)]))
        step = 2 if f == 1000 else 25
        b.append(path([(x(n), y(max(0, 40 * math.sin(2 * math.pi * f * ts[n])))) for n in idx[::step]], GREY, 1.2 if f == 1000 else 2))
        b.append(path([(x(n), y(vs[n])) for n in idx[::20]], BLUE))
        b.append(text(x0, 24, name, extra=' font-weight="bold"'))
        b.append(text(x0 + 230, 252, f"{span*1000:.0f} ms", "end"))
        print(name, "least margin V", round(min(gap)[0], 2), file=sys.stderr)
    b += [text(52, y_ + 4, s, "end") for y_, s in ((230, "0"), (150, "20 V"), (70, "40 V"))]
    b += [text(120, 24, "Positive rail", fill=BLUE), text(200, 24, "Output wanted", fill=GREY)]
    frame(600, 265, "Positive rail and the output for 100 watts at 1 kilohertz and 20 hertz: the sagging rail falls to and below the 40 volt peak", b)


def phase():
    """Half cycles of mains reaching a transformer for light and heavy demand."""
    b = []
    for x0, start, name, note in ((60, 145, "Light demand", "late firing, a short slice"), (330, 100, "Heavy demand", "earlier firing, a longer slice")):
        x = lambda d: x0 + 230 * d / 360
        y = lambda v: 130 - 80 * v
        s = lambda d: math.sin(math.radians(d))
        b.append(grid(x0, x0 + 230, [130]))
        b.append(path([(x(d), y(s(d))) for d in range(0, 361, 4)], GREY, 1.4, ' stroke-dasharray="4 4"'))
        for off in (0, 180):
            ds = list(range(start + off, 181 + off, 3)) + [180 + off]
            b.append(f'<path d="M{x(start+off):.1f} 130L' + "L".join(f"{x(d):.1f} {y(s(d)):.1f}" for d in ds) + f'Z" fill="{BLUE}" fill-opacity="0.25" stroke="{BLUE}" stroke-width="2"/>')
        b += [text(x0, 24, name, extra=' font-weight="bold"'), text(x0, 42, note, fill=BLUE)]
    b.append(text(560, 232, "One mains cycle each", "end"))
    frame(600, 245, "One mains cycle with a triac firing late for light demand and earlier for heavy demand", b)


if __name__ == "__main__":
    {"--charge": charge, "--clip": clip, "--phase": phase}.get(sys.argv[1] if len(sys.argv) > 1 else "", numbers)()

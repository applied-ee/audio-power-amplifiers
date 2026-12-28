#!/usr/bin/env python3
"""Audio-band model of the Class D reference design, for "Designing a Class D Amplifier".

Follows every switching edge of a self-oscillating half bridge: a second-order integrator
(R1 with two equal capacitors), a comparator with a fixed delay, dead time that acts
according to the inductor's current, on-resistance, the output filter, and the supply.
Standard library only. Everything printed is SIMULATED with this idealized model.

    python3 audio.py [name ...]     run all tests, or only those named
    python3 audio.py --figure NAME  print a figure

Left out: noise, the error amplifier's limits, ringing at the edges, inductor
saturation, and heating.
"""
import cmath
import concurrent.futures as cf
import math
import sys

BASE = dict(
    rail=48.0, rl=8.0, l=47e-6, cf=0.33e-6, sag=0.0,    # supply, load, filter (sag: inductance lost at 5 A)
    cz=0.1e-6, rz=10.0,                                    # damping network across the output
    rin=4.7e3, rfb=47e3, r1=140.0, c=2.2e-9,            # loop
    delay=347e-9, dead=40e-9, ron=0.085, vd=0.9, cnode=300e-12, rind=0.03,
    closed=True, fclk=400e3,                            # closed=False: plain triangle modulator
    err=0.0, ferr=1e3,                                  # a test error added at the switching node
    tones=None,                                         # two equal tones in place of one
    ripple=0.0, res=0.0, rsup=0.15,                     # 120 Hz on the rails; reservoir (0 = stiff)
)


def run(vin=0.0, f=1e3, cycles=2, skip=1, n=4096, h=100e-9, **kw):
    """Returns n samples per audio cycle of the output (after skip cycles), and statistics."""
    p = dict(BASE, **kw)
    rail, rl, l, cfl, cz, rz = p["rail"], p["rl"], p["l"], p["cf"], p["cz"], p["rz"]
    ki, kf, kb = 1 / (p["rin"] * p["c"]), 1 / (p["rfb"] * p["c"]), 1 / (p["r1"] * p["c"])
    ron, dead, cn, vd, rind = p["ron"], p["dead"], p["cnode"], p["vd"], p["rind"]
    w, amp = 2 * math.pi * f, vin * math.sqrt(2)
    gain = p["rfb"] / p["rin"]
    t, end = 0.0, (cycles + skip) / f
    a = b = i = v = vz = 0.0
    hi, comp_hi = True, True
    vp, vn = rail, rail
    pending = []                                        # (time, kind)
    dt = 1 / (f * n)
    k, out = 0, []
    first = skip / f
    edges, last_edge, periods, vpmax = 0, 0.0, [], rail
    sag, tones = p["sag"], p["tones"]
    closed, tclk = p["closed"], 1 / p["fclk"]
    e, we = p["err"], 2 * math.pi * p["ferr"]
    wr = 2 * math.pi * 120
    while t < end:
        if p["res"]:
            up, un = vp, vn
        else:
            up = un = rail + p["ripple"] * math.sin(wr * t)
        node = (up if hi else -un) - ron * i + (e * math.sin(we * t) if e else 0.0)
        step = h
        if pending and pending[0][0] - t < step:
            step = max(pending[0][0] - t, 0.0)
        flip = False
        if closed:
            u = t + step / 2
            wave = (math.sin(2 * math.pi * tones[0] * u) + math.sin(2 * math.pi * tones[1] * u)) / 2 if tones else math.sin(w * u)
            s = ki * amp * wave + kf * node
            y0 = -2 * a - b                             # comparator input
            q2, q1 = -kb * s / 2, -2 * s - kb * a
            y1 = y0 + q1 * step + q2 * step * step
            if (y1 < 0) == comp_hi:
                d = math.sqrt(max(q1 * q1 - 4 * q2 * y0, 0.0))
                den = -q1 + (d if q1 < 0 else -d)
                x = 2 * y0 / den if den else step
                step = min(max(x, 0.0), step)
                flip = True
        else:                                           # natural sampling against a triangle
            def duty(u):
                ph = (u / tclk) % 1.0
                tri = 4 * ph - 1 if ph < .5 else 3 - 4 * ph
                return -gain * amp * math.sin(w * u) / rail - tri
            if (duty(t + step) > 0) != comp_hi:
                lo_, hi_ = 0.0, step
                for _ in range(40):
                    m = (lo_ + hi_) / 2
                    if (duty(t + m) > 0) != comp_hi:
                        hi_ = m
                    else:
                        lo_ = m
                step, flip = hi_, True
        # filter: two midpoint-corrected Taylor terms are ample at this step size
        def rates(ii, vv, zz):
            return (node - rind * ii - vv) / (l * (1 - sag * min(ii * ii / 25, 2.0)) if sag else l), (ii - vv / rl - ((vv - zz) / rz if cz else 0.0)) / cfl, ((vv - zz) / (rz * cz) if cz else 0.0)
        r1 = rates(i, v, vz)
        m = step / 2
        r2 = rates(i + m * r1[0], v + m * r1[1], vz + m * r1[2])
        r3 = rates(i + m * r2[0], v + m * r2[1], vz + m * r2[2])
        r4 = rates(i + step * r3[0], v + step * r3[1], vz + step * r3[2])
        ni = i + step / 6 * (r1[0] + 2 * r2[0] + 2 * r3[0] + r4[0])
        nv = v + step / 6 * (r1[1] + 2 * r2[1] + 2 * r3[1] + r4[1])
        nz = vz + step / 6 * (r1[2] + 2 * r2[2] + 2 * r3[2] + r4[2])
        while first + k * dt <= t + step and k < cycles * n:   # cubic between solver points
            u = (first + k * dt - t) / step if step else 0.0
            sl0, sl1 = r1[1] * step, rates(ni, nv, nz)[1] * step
            out.append((2 * u ** 3 - 3 * u * u + 1) * v + (u ** 3 - 2 * u * u + u) * sl0 + (3 * u * u - 2 * u ** 3) * nv + (u ** 3 - u * u) * sl1)
            k += 1
        if closed:
            b += kb * (a * step + s * step * step / 2)
            a += s * step
        if p["res"]:                                    # charge taken from, or returned to, each rail
            qq = (i + ni) / 2 * step
            src = rail
            if hi:
                vp -= qq / p["res"]
            else:
                vn += qq / p["res"]
            vp += max(0.0, src - vp) / p["rsup"] * step / p["res"]
            vn += max(0.0, src - vn) / p["rsup"] * step / p["res"]
            vpmax = max(vpmax, vp, vn)
        i, v, vz = ni, nv, nz
        t += step
        if flip:
            comp_hi = not comp_hi
            pending.append((t + (p["delay"] if closed else 0.0), "off"))
        if pending and pending[0][0] <= t + 1e-15:
            _, kind = pending.pop(0)
            if kind == "off":
                span = up + un
                soft = i > 0 if hi else i < 0           # the current swings the node by itself
                if soft:
                    full = cn * span / abs(i)
                    if full < dead:
                        shift = full / 2 - vd * (dead - full) / span
                    else:
                        shift = dead - dead * dead / full / 2
                else:
                    shift = dead * (1 + vd / span)
                pending.insert(0, (t + max(shift, 0.0), "step"))
            else:
                hi = not hi
                edges += 1
                if hi:
                    if t > first and last_edge:
                        periods.append(t - last_edge)
                    last_edge = t
    return out, dict(fsw=len(periods) / sum(periods) if periods else 0, fmin=1 / max(periods) if periods else 0,
                     fmax=1 / min(periods) if periods else 0, vmax=vpmax, i=i)


def harmonics(w, cycles=1, count=19):
    n = len(w)
    m = sum(w) / n
    win = [1 - math.cos(2 * math.pi * k / n) for k in range(n)] if cycles >= 4 else [1.0] * n
    return [2 / n * abs(sum((y - m) * c * cmath.exp(-2j * math.pi * j * cycles * k / n) for k, (y, c) in enumerate(zip(w, win)))) for j in range(1, count + 1)]


def thd(watts, f=1e3, cycles=4, top=20e3, **kw):
    p = dict(BASE, **kw)
    rl = p["rl"]
    vin = math.sqrt(watts * rl) * p["rin"] / p["rfb"]
    w, st = run(vin, f, cycles, n=2048, **kw)
    h = harmonics(w, cycles, max(2, int(top / f)))
    return 100 * math.sqrt(sum(x * x for x in h[1:])) / h[0], h, st


def pool(fn, jobs):
    with cf.ProcessPoolExecutor(6) as ex:
        return list(ex.map(fn, jobs))


# Infineon application note AN-1138, table 1: C1 = C2, R1, and the oscillation frequency.
TABLE = ((500, 2.2, 200), (450, 2.2, 165), (400, 2.2, 141), (350, 2.2, 124), (300, 2.2, 115), (250, 2.2, 102), (200, 4.7, 41.2), (150, 10, 20.0), (100, 10, 14.0), (70, 22, 4.42))


def one_table(j):
    (_, c, r), d = j
    return run(0, 1e3, 1, 1, n=16, c=c * 1e-9, r1=r, rail=35, delay=d * 1e-9)[1]["fsw"] / 1e3


def t_table():
    print("  published kHz, then the model's for each delay (rails 35 V, as in the note)")
    ds = (335, 341, 347, 353, 360)
    print("  delay, ns:", ds)
    for row in TABLE:
        print(f"  {row[0]}:", " ".join(f"{x:.0f}" for x in pool(one_table, [(row, d) for d in ds])))


def one_dead(j):
    return thd(j[0], closed=j[2], dead=j[1] * 1e-9)[0]


def t_dead():
    ws, ds = (1, 3, 10, 30, 100), (0, 25, 40, 65)
    print("  THD % at 1 kHz, harmonics to 20 kHz; columns 1, 3, 10, 30, 100 W")
    r = iter(pool(one_dead, [(w, d, c) for c in (False, True) for d in ds for w in ws]))
    for c in (False, True):
        for d in ds:
            print(f"  {'loop closed' if c else 'no feedback'}, dead time {d} ns:", " ".join(f"{next(r):.4f}" for _ in ws))


def one_sag(j):
    return thd(j[0], j[1], cycles=8, sag=j[2])[0]


def t_sag():
    """An inductor that loses inductance with current. It is outside the loop."""
    ws = (10, 100)
    for f in (1e3, 6.6e3):
        for s in (0, .02, .05, .1, .2):
            print(f"  {f:.0f} Hz, {100 * s:.0f}% lost at 5 A; THD % at 10, 100 W:", " ".join(f"{x:.4f}" for x in pool(one_sag, [(w, f, s) for w in ws])))


def one_imd(j):
    pk, kw = j
    w, _ = run(pk / math.sqrt(2) / 10, 1e3, 8, 2, n=2048, tones=(19e3, 20e3), **kw)
    h = harmonics(w, 8, 21)
    return 100 * h[0] / h[18], 100 * h[17] / h[18]


def t_imd():
    ps = (12.65, 28.3, 40)
    for name, kw in (("loop closed", {}), ("inductor 5% down at 5 A", dict(sag=.05)), ("no dead time", dict(dead=0.0))):
        print(f"  19 and 20 kHz, {name}; (1 kHz %, 18 kHz %) at", ps, "V peak:", [tuple(round(y, 4) for y in x) for x in pool(one_imd, [(p, kw) for p in ps])])


def one_ideal(j):
    return thd(j[0], closed=False, dead=j[1] * 1e-9, l=45e-6, cf=.35e-6, rail=45, ron=0, rind=0, vd=0, cnode=j[2])[0]


def t_ideal():
    """Against the ideal model of tools/class-d, which has no capacitance at the switching node."""
    for c in (1e-15, 330e-12):
        for d in (20, 40):
            print(f"  no feedback, {d} ns, node capacitance {c * 1e12:.0f} pF; THD % at 1, 3, 10, 100 W:", " ".join(f"{x:.2f}" for x in pool(one_ideal, [(w, d, c) for w in (1, 3, 10, 100)])))


def one_conv(j):
    return thd(j[0], cycles=j[1], h=j[2] * 1e-9)[0]


def t_converge():
    for w in (1, 10, 100):
        print(f"  {w} W, (cycles, step ns) (4,100) (8,100) (16,100) (8,50) (8,200):", " ".join(f"{x:.4f}" for x in pool(one_conv, [(w, 4, 100), (w, 8, 100), (w, 16, 100), (w, 8, 50), (w, 8, 200)])))


POWERS = (.1, .3, 1, 3, 10, 20, 40, 60, 80, 100, 115, 125, 135)


def one_power(j):
    x, h, st = thd(j[0], j[1], cycles=8, **j[2])
    return x, h[0], st["fsw"], st["fmin"], st["fmax"]


def t_power():
    for f, kw, name in ((1e3, {}, "8 ohm, 1 kHz"), (6.6e3, {}, "8 ohm, 6.6 kHz (3rd harmonic only just below 20 kHz)"), (1e3, dict(rl=4.0), "4 ohm, 1 kHz")):
        print(f"  {name}")
        for w, r in zip(POWERS, pool(one_power, [(w, f, kw) for w in POWERS])):
            print(f"    {w:6} W: THD {r[0]:.4f} %, output {r[1]:.2f} V peak, switching {r[2] / 1e3:.0f} kHz average, {r[3] / 1e3:.0f} to {r[4] / 1e3:.0f}")


def one_err(j):
    """How much of an error at the switching node reaches the output, against the same error with no loop."""
    f, closed = j
    w, _ = run(0, f, max(4, int(f / 1e3)), max(1, int(f / 1e3)), n=1024, err=1.0, ferr=f, closed=closed)
    return harmonics(w, max(4, int(f / 1e3)), 1)[0]


def t_reject():
    fs = (100, 1e3, 5e3, 1e4, 2e4)
    a, b = pool(one_err, [(f, True) for f in fs]), pool(one_err, [(f, False) for f in fs])
    print("  error at the switching node reduced by, dB:", {int(f): round(20 * math.log10(y / x), 1) for f, x, y in zip(fs, a, b)})


def one_ripple(closed):
    w, _ = run(math.sqrt(400) * .1 * .5, 1e3, 25, 2, n=512, ripple=1.0, closed=closed)
    n = len(w)
    amp = lambda f: 2 / n * abs(sum((1 - math.cos(2 * math.pi * k / n)) * y * cmath.exp(-2j * math.pi * f * k / 512 / 1e3) for k, y in enumerate(w)))
    return amp(1e3), amp(880), amp(1120), amp(120)


def t_ripple():
    for closed, r in zip((False, True), pool(one_ripple, (False, True))):
        print(f"  1 V peak of 120 Hz on both rails, 1 kHz tone of {r[0]:.1f} V: {'loop closed' if closed else 'no feedback'}: sidebands {20 * math.log10(r[1] / r[0]):.0f} and {20 * math.log10(r[2] / r[0]):.0f} dB, 120 Hz {r[3] * 1e3:.2f} mV")


def one_pump(j):
    res, rl = j
    return run(math.sqrt(51 * rl) / 10, 20.0, 1, 1, n=256, res=res, rl=rl, rsup=.15)[1]["vmax"]


def t_pump():
    for res, v in zip((1e-3, 2.2e-3, 4.7e-3, 10e-3), pool(one_pump, [(c, 8.0) for c in (1e-3, 2.2e-3, 4.7e-3, 10e-3)])):
        print(f"  20 Hz, 51 W, {res * 1e6:.0f} uF on each rail: rail rises from 48.0 to {v:.1f} V")


def response(f, rl, cz=None, rz=None, p=BASE):
    s = 2j * math.pi * f
    cz, rz = p["cz"] if cz is None else cz, p["rz"] if rz is None else rz
    y = s * p["cf"] + 1 / rl + (1 / (rz + 1 / (s * cz)) if cz else 0)
    return 1 / (1 + (s * p["l"] + p["rind"]) * y)


def t_filter():
    for cz in (0, .1e-6, .22e-6, .47e-6):
        r = {n: round(20 * math.log10(abs(response(2e4, z, cz))), 2) for n, z in (("4", 4), ("6", 6), ("8", 8), ("16", 16), ("open", 1e6))}
        pk = max(20 * math.log10(abs(response(f, 1e6, cz))) for f in range(20000, 80000, 100))
        i = 28.28 * abs(1 / (10 + 1 / (2j * math.pi * 2e4 * cz))) if cz else 0
        print(f"  10 ohm + {cz * 1e6:.2f} uF: 20 kHz level dB {r}, open-circuit peak {pk:.0f} dB, resistor heat at 20 kHz full output {i * i * 10:.1f} W")
    z = lambda f: abs(1 / (1 / (2j * math.pi * f * BASE["l"] + BASE["rind"]) + 2j * math.pi * f * BASE["cf"] + 1 / (10 + 1 / (2j * math.pi * f * .1e-6))))
    print("  output impedance of the filter, ohm:", {int(f): round(z(f), 3) for f in (100, 1e3, 1e4, 2e4)})
    print(f"  residue at 400 kHz, idle, V RMS: {48 * 4 / math.pi / math.sqrt(2) * abs(response(4e5, 8)):.2f}; ripple current {48 / 2 / BASE['l'] / 4e5:.2f} A peak to peak")


def edge_table():
    import json
    import os
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "loss.json")) as f:
        return json.load(f)                             # written by: edge.py loss


def heat(watts, rail=48.0, hot=1.6, rl=8.0):
    """Heat in one channel, W: MOSFET switching, MOSFET conduction, inductor copper, and the driver's supplies
    (3.3 kohm from each rail for the input side; 25 mA at 12 V, mostly gate charge, dropped from one rail)."""
    tab = edge_table()
    amps, sw = tab["amps"], tab["switching_uJ"]
    pk = math.sqrt(2 * watts * rl)
    a = b = 0.0
    n = 400
    for k in range(n):
        v = pk * math.sin(2 * math.pi * (k + .5) / n)
        i, f = abs(v) / rl, 4e5 * (1 - (v / rail) ** 2)
        m = min(int(i), len(amps) - 2)
        a += f * (sw[m] + (sw[m + 1] - sw[m]) * (i - m)) * 1e-6 / n
        b += (i * i + 1.28 ** 2 / 12) / n
    return a, b * tab["ron"] * hot, b * .03, 2 * (rail - 7) ** 2 / 3300 + rail * .025


def t_heat():
    for w in (0, 1, 12.5, 25, 50, 100):
        h = heat(w, 51.7 if w == 0 else 48)
        print(f"  {w:5} W out: switching {h[0]:.2f}, conduction {h[1]:.2f}, inductor copper {h[2]:.2f}, fixed {h[3]:.2f}, total {sum(h):.1f} W; efficiency {100 * w / (w + sum(h)):.1f} %")


BLUE, RED, GREEN, GREY = "#2563eb", "#dc2626", "#16a34a", "#64748b"


def text(x, y, s, a="start", fill="currentColor", extra=""):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{a}" fill="{fill}" stroke="none"{extra}>{s}</text>'


def path(pts, c, w=2.2):
    return f'<path d="M{"L".join(f"{x:.1f} {y:.1f}" for x, y in pts)}" stroke="{c}" stroke-width="{w}"/>'


def frame(w, h, label, body):
    print(f'<svg viewBox="0 0 {w} {h}" width="{w}" role="img" aria-label="{label}" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">')
    print("\n".join(body) + "\n</svg>")


def f_level():
    ws = (.5, 1, 1.5, 2, 3, 5, 10, 20, 40, 60, 80, 100, 115, 125)
    x = lambda w: 70 + (math.log10(w) + .4) / 2.55 * 420
    y = lambda d: 40 + (1 - math.log10(max(d, 1e-4))) / 5 * 220
    r = pool(one_dead, [(w, 40, c) for c in (False, True) for w in ws])
    b = [f'<path d="M70 {y(d):.0f}H490" opacity="0.25"/>' + text(62, y(d) + 4, s, "end") for d, s in ((10, "10%"), (1, "1%"), (.1, "0.1%"), (.01, "0.01%"), (.001, "0.001%"), (.0001, "0.0001%"))]
    b += [f'<path d="M{x(w):.0f} 40V260" opacity="0.12"/>' + text(x(w), 278, s, "middle") for w, s in ((1, "1 W"), (10, "10 W"), (100, "100 W"))]
    b += [path([(x(w), y(d)) for w, d in zip(ws, r[:len(ws)])], RED), path([(x(w), y(d)) for w, d in zip(ws, r[len(ws):])], BLUE)]
    b += [text(x(12), y(5), "No feedback", fill=RED), text(x(3), y(.006), "Loop closed", fill=BLUE), text(70, 24, "Distortion at 1 kHz", extra=' font-weight="bold"')]
    frame(530, 288, "Simulated distortion against power, with and without feedback", b)


def f_response():
    x = lambda f: 60 + math.log10(f / 1000) / 2 * 430
    y = lambda g: 110 - g * 9
    fs = [1000 * 100 ** (k / 160) for k in range(161)]
    b = [f'<path d="M60 {y(g)}H490" opacity="{.45 if g == 0 else .2}"/>' + text(52, y(g) + 4, f"{g:+d} dB".replace("-", "−").replace("+0", "0"), "end") for g in (6, 0, -6, -12)]
    b += [f'<path d="M{x(f):.0f} 40V240" opacity="0.12"/>' + text(x(f), 258, s, "middle") for f, s in ((1e3, "1 kHz"), (1e4, "10 kHz"), (2e4, "20 kHz"), (1e5, "100 kHz"))]
    for rl, c, lab, ly in ((4, RED, "4 Ω", 152), (8, BLUE, "8 Ω", 100), (16, GREEN, "16 Ω", 72)):
        b.append(path([(x(f), y(20 * math.log10(abs(response(f, rl))))) for f in fs if y(20 * math.log10(abs(response(f, rl)))) < 240], c))
    b += [text(x(17e3), y(-6.6), "4 Ω", "end", RED), text(x(22.5e3), y(.8), "8 Ω", fill=BLUE), text(x(19e3), y(3.6), "16 Ω", "end", GREEN)]
    b.append(text(60, 24, "Level at the loudspeaker", extra=' font-weight="bold"'))
    frame(530, 268, "Calculated response of the output filter into 4, 8 and 16 ohms", b)


def f_heat():
    x = lambda w: 70 + w * 4.0
    y = lambda h: 240 - h * 3
    b = [f'<path d="M70 {y(h)}H470" opacity="0.22"/>' + text(62, y(h) + 4, f"{h} W", "end") for h in (0, 20, 40, 60)]
    b += [text(x(w), 258, f"{w} W out", "middle") for w in (0, 50, 100)]
    b += [path([(x(w), y(h)) for w, h in ((0, 27), (12.5, 49), (50, 62), (100, 53))], RED)]
    b += [path([(x(w), y(sum(heat(w, 51.7 if w == 0 else 48)))) for w in (0, 1, 3, 6, 12.5, 25, 50, 75, 100)], BLUE)]
    b += [path([(x(0), y(41)), (x(10), y(41))], GREEN, 3.5)]
    b += [text(x(60), y(65), "Class AB", fill=RED), text(x(60), y(11), "Class D", fill=BLUE), text(x(12), y(33), "Class A, 10 W", fill=GREEN), text(70, 24, "Heat in one channel", extra=' font-weight="bold"')]
    frame(530, 268, "Simulated heat in one channel of the three reference designs", b)


TESTS = {k[2:]: v for k, v in list(globals().items()) if k.startswith("t_")}

if __name__ == "__main__":
    if sys.argv[1:2] == ["--figure"]:
        globals()["f_" + sys.argv[2]]()
        sys.exit()
    for k in (sys.argv[1:] or TESTS):
        print(k)
        TESTS[k]()

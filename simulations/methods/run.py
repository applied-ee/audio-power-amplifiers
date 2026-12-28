#!/usr/bin/env python3
"""Experiments on simulation itself, for "Modeling and Simulation".

Uses the Class AB reference design in ../class-ab, and needs the same things:
ngspice (NGSPICE sets its path) and ../class-ab/get_models.sh. Standard library only.
Everything printed is SIMULATED.

    python3 run.py [name ...]     run all experiments, or only those named
    python3 run.py --figure NAME  print a figure (step, window, spread)
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "class-ab"))
import run as ab

DEFAULT = "* default tolerances\n"
ONE_WATT, FULL = 0.1, 1.0


def raw(volts, f, points, cycles, opts, linear=False, **p):
    """Output samples at the solver's own time points, on a chosen maximum step."""
    t = 1 / f
    ctl = f"tran {t / points:.6g} {cycles * t:.9g} 0 {t / points:.6g}\nwrdata OUT v({'lin' if linear else 'spk'})"
    # The linear circuit: a gain of 28.3 with one 250 kHz pole. Its distortion is exactly zero.
    body = "Elin la 0 in 0 28.3\nRlin la lin 1k\nClin lin 0 636p\n" if linear else ""
    return ab.ng(opts + body, ctl, rail=ab.FULL_RAIL, src=f"Vin in 0 sin(0 {volts * math.sqrt(2):.6g} {f})", **p)[1]


def resample(rows, t0, t1, n=4096):
    out, k = [], 0
    for m in range(n):
        x = t0 + (t1 - t0) * m / n
        while k < len(rows) - 2 and rows[k + 1][0] < x:
            k += 1
        a, b = rows[k], rows[k + 1]
        out.append(a[1] + (x - a[0]) / (b[0] - a[0]) * (b[1] - a[1]))
    return out


def percent(w):
    h = ab.harmonics(w)
    return 100 * math.sqrt(sum(x * x for x in h[1:])) / h[0]


STEPS = (50, 100, 200, 500, 1000, 2000, 5000)


def step(volts, linear, opts):
    def one(n):
        rows = raw(volts, 1e3, n, 3, opts, linear)
        return percent(ab.settle(resample(rows, 2e-3, 3e-3)))
    return ab.pool(one, STEPS)


def t_step():
    print("  THD % at 1 kHz against steps per cycle", STEPS)
    for name, v, lin, o in (("linear circuit, default tolerances", 1, True, DEFAULT), ("linear circuit, strict", 1, True, ab.FINE),
                            ("amplifier 1 W, default", ONE_WATT, False, DEFAULT), ("amplifier 1 W, strict", ONE_WATT, False, ab.FINE),
                            ("amplifier 100 W, default", FULL, False, DEFAULT), ("amplifier 100 W, strict", FULL, False, ab.FINE)):
        print(f"  {name:38}", " ".join(f"{x:.5f}" for x in step(v, lin, o)))


def spectrum(w, hann=False):
    n = len(w)
    if hann:
        w = [y * (1 - math.cos(2 * math.pi * k / n)) for k, y in enumerate(w)]
    return [ab.db(max(x, 1e-12)) for x in ab.harmonics(w, 120)]


def windows():
    """100 W, 1 kHz. Ten whole cycles, or 10.3 cycles, or 10.3 with a Hann window."""
    rows = raw(FULL, 1e3, 1000, 13, ab.FINE)
    a = ab.settle(resample(rows, 2.5e-3, 12.5e-3))
    b = resample(rows, 2.5e-3, 12.8e-3)
    return spectrum(a), spectrum(b), spectrum(b, True)


def t_window():
    for name, s in zip(("10 cycles", "10.3 cycles", "10.3 cycles, Hann"), windows()):
        top = max(s)
        print(f"  {name:20} dB below the fundamental, near 1.5, 2, 3, 5, 10 kHz:", [round(s[k] - top) for k in (14, 19, 29, 49, 99)])


def t_blind():
    """AC analysis of an amplifier asked for the impossible."""
    for v in (1, 100):
        _, r = ab.ng(ab.QUICK, "ac lin 1 1000 1000\nwrdata OUT v(spk)", src=f"Vin in 0 dc 0 ac {v}")
        print(f"  AC analysis, {v} V in: {abs(complex(r[0][1], r[0][2])):.0f} V out")
        w = [x[0] for x in ab.wave(v, 1e3, opts=ab.QUICK)]
        print(f"  Time run, {v} V RMS in: {max(w):.1f} V peak out, THD {percent(ab.settle(w)):.1f} %")


# Assumed spreads, one standard deviation: 1% resistors at 1/3 of tolerance,
# 2 mV of base voltage between small transistors of one reel, 15% of current gain.
def sample(seed):
    rnd = random.Random(seed)
    text = open(os.path.join(ab.HERE, "amplifier.cir")).read()
    swap = []
    for line in ("Q1  c1 b1 e1 KSC1845", "Q2  c2 fb e2 KSC1845", "Q4  c2 c2 e4 KSA992", "Q5  c1 c2 e5 KSA992"):
        assert line in text
        q = line.split()
        dv = rnd.gauss(0, .002)
        gain = rnd.gauss(1, .15)
        # A voltage in the emitter lead moves VBE; a current source at the base changes the base current
        node = q[3] + "x"
        extra = f"\nVos{q[0]} {node} {q[3]} {dv:.6g}"
        if q[0] in ("Q1", "Q2"):
            extra += f"\nFos{q[0]} {q[2]} 0 Vsense{q[0]} {1 / gain - 1:.6g}\nVsense{q[0]} {q[2]} {q[2]}y 0"
            swap.append((line, f"{q[0]} {q[1]} {q[2]}y {node} {q[4]}" + extra))
        else:
            swap.append((line, f"{q[0]} {q[1]} {q[2]} {node} {q[4]}" + extra))
    for line in ("R3  e1 t 100", "R4  e2 t 100", "R8  vpf e4 68", "R9  vpf e5 68"):
        a, val = line.rsplit(" ", 1)
        swap.append((line, f"{a} {float(val) * rnd.gauss(1, .0033):.5g}"))
    return tuple(swap)


def offsets(n=200):
    def one(s):
        v, _ = ab.ng(ab.FINE, "op\nprint v(out)", swap=sample(s))
        return v["v(out)"] * 1e3
    return ab.pool(one, range(n))


def t_spread():
    o = sorted(offsets())
    m = sum(o) / len(o)
    sd = math.sqrt(sum((x - m) ** 2 for x in o) / len(o))
    print(f"  offset of 200 amplifiers, mV: mean {m:.1f}, standard deviation {sd:.1f}, lowest {o[0]:.1f}, highest {o[-1]:.1f}; beyond 20 mV: {sum(abs(x) > 20 for x in o)}")
    def one(s):
        t, h = ab.thd(FULL, 1e3, swap=sample(s))
        return t, ab.db(h[1] / h[0])
    r = ab.pool(one, range(12))
    print("  THD % at 100 W, 1 kHz:", [round(x[0], 4) for x in r], "2nd harmonic dB:", [round(x[1]) for x in r])


def wiring(nh, f, volts=FULL, load="RL spk 0 8"):
    """Couple the positive rail wire to the feedback network's ground lead by a few nanohenries."""
    k = nh / math.sqrt(100 * 100)
    swap = (("C10 g1  0  220u", f"C10 g1  gx 220u\nLg gx 0 100n\nLp vp vpw 100n\nKw Lg Lp {k}\nRd gx 0 1k"),
            ("Q13 vp ", "Q13 vpw "), ("Q14 vp ", "Q14 vpw ")) if nh else ()
    return ab.thd(volts, f, swap=swap, load=load)[0]


def t_wiring():
    j = [(m, f) for f in (1e3, 2e4) for m in (0, 1, 2, 5, 10)]
    for (m, f), t in zip(j, ab.pool(lambda a: wiring(*a), j)):
        print(f"  {m:3} nH shared, {f:6.0f} Hz, 100 W: {t:.4f} %")


def t_devices():
    """The output transistors' models on a test bench of their own, against the datasheet table:
    gain 75 to 150 from 0.5 to 5 A, and at least 45 at 8 A, at 5 V and 25 C."""
    for name in ("mjl3281a", "mjl1302a"):
        for title, m in (("as published", ab.model(name, True)), ("corrected", ab.model(name, False)), ("raised knee", knee(ab.model(name, False)))):
            out = [(ic,) + solve(m, name, 1 if "3281" in name else -1, ic, 5) for ic in (0.1, 0.5, 1, 3, 5, 8)]
            print(f"  {name} {title:13} IC, hFE, VBE:", [(i, round(h), round(v, 3)) for i, h, v in out])


def knee(text):
    """Move the high-current knee up four times, so that the gain stays in the datasheet's range to 5 A."""
    return ab.re.sub(r"\bIKF(\s*=\s*)([0-9.eE+-]+)", lambda q: f"IKF{q[1]}{4 * float(q[2]):.6g}", text)


def t_knee():
    keep = ab.model
    jobs = [(w, r, f) for w, r in ((100, 8), (100, 4), (1, 8)) for f in (1e3, 2e4)]
    one = lambda j: round(ab.thd(math.sqrt(j[0] * j[1]) / 28.29, j[2], load=f"RL spk 0 {j[1]}")[0], 5)
    a = ab.pool(one, jobs)
    ab.model = lambda n, mk: knee(keep(n, mk)) if n.startswith("mjl") else keep(n, mk)
    b = ab.pool(one, jobs)
    ab.model = keep
    for j, x, y in zip(jobs, a, b):
        print(f"  {j[0]} W {j[1]} ohm {j[2]:.0f} Hz: THD {x} % with the models as used, {y} % with the raised knee")


def t_open():
    """Loop gain with the loop cut, instead of closed at DC."""
    cut = (("Vloop out fbt dc 0 ac {ACLOOP}", "Vloop fbt 0 dc {VCUT} ac 1"),)
    for v in (0, -.002, -.005, .005):
        p, _ = ab.ng(ab.FINE, "op\nprint v(out)", swap=cut, VCUT=v)
        _, r = ab.ng(ab.FINE, "ac lin 1 1000 1000\nwrdata OUT v(out)", swap=cut, VCUT=v)
        print(f"  loop cut, {v * 1e3:.0f} mV at the feedback input: output {p['v(out)']:.1f} V DC, loop gain at 1 kHz {ab.db(abs(complex(r[0][1], r[0][2]))):.1f} dB")
    t = ab.loop()
    print(f"  loop closed, voltage inserted: {ab.db(abs(min(t, key=lambda x: abs(x[0] - 1000))[1])):.1f} dB")


def solve(m, name, s, ic, vce):
    import subprocess
    import tempfile
    d = f"* bench\n{m}\nQ1 c b 0 Q{name}\nVc c 0 {s * vce}\nVb b 0 0\n.control\ndc Vb {s * .3} {s * 2.0} {s * .001}\nset wr_singlescale\nwrdata OUT i(vc) i(vb)\nquit\n.endc\n.end\n"
    with tempfile.TemporaryDirectory() as tmp:
        open(tmp + "/d.cir", "w").write(d.replace("OUT", tmp + "/o"))
        subprocess.run([ab.NG, "-b", tmp + "/d.cir"], capture_output=True, stdin=subprocess.DEVNULL, timeout=60)
        rows = [[float(x) for x in l.split()] for l in open(tmp + "/o")]
    for a, b in zip(rows, rows[1:]):
        if abs(a[1]) < ic <= abs(b[1]):
            u = (ic - abs(a[1])) / (abs(b[1]) - abs(a[1]))
            return ic / abs(a[2] + u * (b[2] - a[2])), abs(a[0] + u * (b[0] - a[0]))
    return float("nan"), float("nan")


def f_step():
    x = lambda n: 80 + math.log10(n / 50) / 2 * 380
    y = lambda v: 40 + (-2 - math.log10(max(v, 1e-6))) / 4 * 220
    b = [f'<path d="M80 {y(v):.0f}H460" opacity="0.25"/>' + ab.text(72, y(v) + 4, s, "end") for v, s in ((.01, "0.01%"), (.001, "0.001%"), (1e-4, "0.0001%"), (1e-5, "0.00001%"))]
    b += [ab.text(x(n), 284, str(n), "middle") for n in STEPS]
    b.append(ab.text(270, 302, "Steps in each cycle", "middle"))
    for v, lin, c, lab, dy in ((ONE_WATT, False, ab.BLUE, "Amplifier, 1 W", 4), (FULL, True, ab.RED, "No distortion at all", 4)):
        pts = [(x(n), y(t)) for n, t in zip(STEPS, step(v, lin, ab.FINE)) if t > 1e-6]
        b += [ab.path(pts, c), ab.text(pts[-1][0] + 8, pts[-1][1] + dy, lab, fill=c)]
        b += [f'<circle cx="{p:.0f}" cy="{q:.0f}" r="3" fill="{c}" stroke="none"/>' for p, q in pts]
    b.append(ab.text(80, 24, "Distortion shown by the simulator", extra=' font-weight="bold"'))
    ab.frame(610, 312, "Distortion reading against time steps in each cycle, for the amplifier and for a circuit with none", b)


def f_window():
    a, c, h = windows()
    x = lambda k: 70 + (k + 1) / 100 * 440
    y = lambda d: 40 - d / 120 * 210
    b = [f'<path d="M70 {y(d):.0f}H510" opacity="0.25"/>' + ab.text(62, y(d) + 4, f"{d} dB".replace("-", "−"), "end") for d in (0, -40, -80, -120)]
    b += [ab.text(x(k), 270, s, "middle") for k, s in ((9, "1 kHz"), (29, "3"), (49, "5"), (69, "7"), (99, "10"))]
    for s, col, lab, ly in ((c, ab.RED, "10.3 cycles", 118), (h, ab.BLUE, "The same, Hann window", 0), (a, ab.GREEN, "10 whole cycles", 0)):
        top = max(s)
        b.append(ab.path([(x(k), y(max(-125, s[k] - top))) for k in range(4, 100)], col, 1.5))
    b += [ab.text(330, 100, "10.3 cycles", fill=ab.RED), ab.text(330, 60, "10.3 cycles, Hann window", fill=ab.BLUE), ab.text(330, 80, "10 whole cycles", fill=ab.GREEN)]
    b.append(ab.text(70, 24, "One simulated waveform, 100 W at 1 kHz", extra=' font-weight="bold"'))
    ab.frame(560, 280, "Three spectra of one waveform, showing leakage from a broken cycle", b)


def f_spread():
    o = offsets()
    n = [sum(1 for v in o if lo <= v < lo + 4) for lo in range(-28, 28, 4)]
    b = [f'<rect x="{60 + 34 * i}" y="{220 - 3.2 * c:.0f}" width="32" height="{3.2 * c:.0f}" fill="{ab.BLUE if 2 <= i < 12 else ab.RED}" stroke="none"/>' for i, c in enumerate(n)]
    b += [ab.text(76 + 34 * i, 214 - 3.2 * c, str(c), "middle") for i, c in enumerate(n) if c]
    b += [ab.text(60 + 34 * i, 238, str(v).replace("-", "−"), "middle") for i, v in enumerate(range(-28, 32, 4)) if i % 2]
    b += ['<path d="M60 220H536"/>', ab.text(298, 258, "Offset at the output, mV", "middle"), ab.text(60, 24, "200 simulated amplifiers", extra=' font-weight="bold"')]
    ab.frame(600, 268, "Histogram of simulated output offset for 200 amplifiers with random parts", b)


TESTS = {k[2:]: v for k, v in list(globals().items()) if k.startswith("t_")}

if __name__ == "__main__":
    if sys.argv[1:2] == ["--figure"]:
        globals()["f_" + sys.argv[2]]()
        sys.exit()
    for k in (sys.argv[1:] or TESTS):
        print(k)
        TESTS[k]()

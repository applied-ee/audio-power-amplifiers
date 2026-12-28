#!/usr/bin/env python3
"""Edge-level model of the Class D half bridge, for "Designing a Class D Amplifier".

Needs ngspice (set NGSPICE to its path if it is not on the PATH). The MOSFET model here is
original: its values were fitted to the figures printed in the IRFB5615 datasheet, and the
test "fit" checks it against them. It is not the maker's model.

    python3 edge.py [name ...]      run all tests, or only those named

Everything printed is SIMULATED.
"""
import concurrent.futures as cf
import json
import os
import re
import subprocess
import sys
import tempfile

NGSPICE = os.environ.get("NGSPICE", "ngspice")
# Fitted to each datasheet's typical figures at 25 C; the test "fit" shows how closely.
PARTS = {
    "IRFB5615": dict(rd="26m", cgs="1.65n", hi="0.45n", lo="40p", cjo="1.0n", tt=66, bv=165, i=21, v=75, vr=120,
                     sheet="32 typical, 39 maximum|8.6|9.0|26|155|175|312 typical, 468 maximum"),
    "IRFB5620": dict(rd="52m", cgs="1.62n", hi="0.45n", lo="20p", cjo="0.85n", tt=90, bv=215, i=15, v=100, vr=160,
                     sheet="60 typical, 72.5 maximum|8.2|7.9|25|125|138|491 typical, 737 maximum"),
}


def fet(part="IRFB5620", vto=4.2, tt=None):
    p = PARTS[part]
    return f""".model fet vdmos nchan vto={vto} kp=60 rs=2m rd={p['rd']} rg=2.4 cgs={p['cgs']} cgdmax={p['hi']} cgdmin={p['lo']} a=0.1
+ cjo={p['cjo']} m=0.62 vj=0.8 is=1e-11 n=1.1 rb=4m tt={tt or p['tt']}n bv={p['bv']} mtriode=1 lambda=0.002
"""


def ng(net, timeout=100):
    with tempfile.TemporaryDirectory() as d:
        with open(d + "/a.cir", "w") as f:
            f.write("* class d edge\n" + net + "\n.end\n")
        r = subprocess.run([NGSPICE, "-b", d + "/a.cir"], capture_output=True, text=True, timeout=timeout, cwd=d)
        got = {k.lower(): float(v) for k, v in re.findall(r"^(\w+)\s*=\s*([-+0-9.eE]+)", r.stdout, re.M)}
        if not got or "aborted" in r.stdout + r.stderr or "failed" in r.stdout + r.stderr:
            raise RuntimeError(r.stdout[-1500:] + r.stderr[-1500:])
        return got


def pool(fn, jobs):
    with cf.ThreadPoolExecutor(4) as ex:
        return list(ex.map(fn, jobs))


def fit(part):
    p = PARTS[part]
    s = p["sheet"].split("|")
    m, amps = fet(part), p["i"]
    print(f"  {part}, at {amps} A; datasheet figures in brackets")
    a = ng(m + f"""i1 0 d {amps}
vg g 0 10
m1 d g 0 fet
.control
op
let rds = v(d)/{amps}*1000
print rds
.endc""")
    print(f"    on-resistance {a['rds']:.0f} mohm ({s[0]})")
    q = ng(m + f"""vdd p 0 {p['v']}
i1 0 d {amps}
d1 d p clamp
.model clamp d is=1e-9 n=0.05
m1 d g 0 fet
rg g 0 1meg
ig 0 g pulse(0 10m 10n 1n 1n 1 2)
.tran 1n 4u
.control
run
meas tran t1 when v(g)=0.05 rise=1
meas tran tp when v(d)={p['v'] - 5} fall=1
meas tran te when v(d)=3 fall=1
meas tran t10 when v(g)=10 rise=1
let q1 = (tp-t1)*10m
let q2 = (te-tp)*10m
let q3 = (t10-t1)*10m
print q1 q2 q3
.endc""")
    print(f"    gate charge: to the plateau {q['q1'] * 1e9:.1f} nC ({s[1]}), plateau {q['q2'] * 1e9:.1f} ({s[2]}), total to 10 V {q['q3'] * 1e9:.1f} ({s[3]})")
    c = ng(m + """vd d 0 0 ac 1 pulse(0 120 0 1u 1u 1 2)
m1 d 0 0 fet
.tran 1n 1.1u
.control
run
meas tran q integ i(vd) from=0 to=1u
let ceff = -q/120
print ceff
alter vd dc = 50
ac lin 1 1meg 1meg
let coss = -imag(i(vd))/(2*3.14159265*1meg)
print coss
.endc""")
    print(f"    output capacitance {c['coss'] * 1e12:.0f} pF at 50 V ({s[4]}), {c['ceff'] * 1e12:.0f} pF effective to 120 V ({s[5]})")
    r = ng(m + f"""vx 0 s 0
m1 k s s fet
i1 k 0 pwl(0 {amps} 1u {amps} 2u {amps - 100})
d1 k c clamp
.model clamp d is=1e-9 n=0.05
vc c 0 {p['vr']}
.tran 0.2n 1.6u
.control
run
let id = -i(vx)
let rev = (abs(id)+id)/2
meas tran qrr integ rev from=1u to=1.6u
meas tran irm max rev from=1u to=1.6u
print qrr irm
.endc""")
    print(f"    diode recovery at 100 A/us, output capacitance included: {r['qrr'] * 1e9:.0f} nC ({s[6]})")


def t_fit():
    for p in PARTS:
        fit(p)


def bridge(i=0.0, part="IRFB5620", vto=4.2, tt=None, ld=4.5, rs=10, cs=0.0, dead=40, rail=48.0, rgon=10.0, rgoff=10.0, loop=15.0, ls=7.5, ripple=1.28, cycles=3, vg=12.0, meas=""):
    """Half bridge driving a current: i plus a triangle, as the inductor does. Loop inductance in nH."""
    T, d = 2.5e-6, dead * 1e-9
    r = ripple / 2
    # driver commands: high side on from d to T/2, low side from T/2+d to T
    return fet(part, vto, tt) + f"""
.param rail={rail}
vp vp 0 {{rail}}
vn 0 vn {{rail}}
lp vp dh {loop / 2 + ld}n
rlp vp dh 100
cp dh 0 2p
mh dh gh sh fet
lsh sh out {ls}n
rsh sh out 100
ldl out dl {ld}n
rdl out dl 100
ml dl gl sl fet
lsl sl n1 {ls}n
rsl sl n1 100
ln n1 vn {loop / 2}n
rln n1 vn 100
cn n1 0 2p
cout out 0 5p
vh ch out pulse(0 {vg} {d} 5n 5n {T / 2 - d - 5e-9} {T})
vl cl n1 pulse(0 {vg} {T / 2 + d} 5n 5n {T / 2 - d - 5e-9} {T})
* the gate path: a resistor for charging, and a lower total for discharging when a diode bypasses it
bh ch gh i=v(ch,gh)*({1 / rgon}+{1 / rgoff - 1 / rgon}*0.5*(1-tanh(v(ch,gh)/0.1)))
bl cl gl i=v(cl,gl)*({1 / rgon}+{1 / rgoff - 1 / rgon}*0.5*(1-tanh(v(cl,gl)/0.1)))
vsen out lx 0
il lx 0 pulse({i - r} {i + r} 0 {T / 2} {T / 2} 1f {T})
{f'rsn1 out sn1 {rs}{chr(10)}csn1 sn1 n1 {cs}p{chr(10)}rsn2 dh sn2 {rs}{chr(10)}csn2 sn2 out {cs}p' if cs else ''}
.options method=gear reltol=1e-3 abstol=1u vntol=10u
.tran 0.25n {cycles * T} 0 0.5n
.control
run
let t1 = {(cycles - 1) * T + T / 4}
let t0 = {(cycles - 2) * T + T / 4}
let pin = -v(vp)*i(vp) + v(vn)*i(vn)
let pout = v(out)*i(vsen)
meas tran ein integ pin from={(cycles - 2) * T + T / 4} to={(cycles - 1) * T + T / 4}
meas tran eout integ pout from={(cycles - 2) * T + T / 4} to={(cycles - 1) * T + T / 4}
let vdsl = v(dl)-v(sl)
let vdsh = v(dh)-v(sh)
let vgl = v(gl)-v(sl)
let vgh = v(gh)-v(sh)
meas tran pkl max vdsl from={T} to={cycles * T}
meas tran pkh max vdsh from={T} to={cycles * T}
let ihs = i(lp)
meas tran ipk max ihs from={T} to={cycles * T}
let loss = ein-eout
print loss
{meas}
.endc"""


def one(kw):
    try:
        g = ng(bridge(**kw))
        return g["loss"], max(g["pkl"], g["pkh"]), g["ipk"]
    except Exception as e:
        return str(e)[-300:]


DESIGN = dict(dead=40, rgon=20, rgoff=10)           # driver output resistance included


def rows(cases, **common):
    for c, r in zip(cases, pool(one, [{**DESIGN, **common, **c} for c in cases])):
        print("   ", c, "-> " + (r if isinstance(r, str) else f"{r[0] * 1e6:.2f} uJ per cycle, peak {r[1]:.0f} V across a MOSFET, {r[2]:.1f} A from the supply"))


def t_loss():
    amps = [0, 1, 2, 3, 4, 5, 6]
    r = pool(one, [dict(DESIGN, i=float(a)) for a in amps])
    ron = 0.057
    sw = [round(x[0] * 1e6 - ron * (a * a + 1.28 ** 2 / 12) * 2.5, 3) for a, x in zip(amps, r)]
    for a, x, s in zip(amps, r, sw):
        print(f"  {a} A: {x[0] * 1e6:.2f} uJ per cycle, {s:.2f} without conduction; peak {x[1]:.0f} V, supply {x[2]:.1f} A")
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "loss.json"), "w") as f:
        json.dump(dict(note="SIMULATED by edge.py loss: 48 V rails, 40 ns, IRFB5620 model", amps=amps, switching_uJ=sw, ron=ron), f, indent=1)


def t_deadtime():
    for vto in (4.2, 3.2):
        for i in (0.0, 5.0):
            print(f"  threshold {vto} V, {i} A")
            rows([dict(dead=d) for d in (15, 25, 40, 55, 65, 105)], i=i, vto=vto)


def t_ringing():
    print("  5 A, hard-switched edges")
    rows([{}, dict(loop=5), dict(loop=40), dict(ld=1, ls=1), dict(ld=1, ls=1, loop=5), dict(tt=20), dict(tt=1), dict(rgon=40), dict(cs=220), dict(cs=1000), dict(part="IRFB5615")], i=5.0)


def t_gates():
    print("  idle, turn-off path")
    rows([dict(rgon=20, rgoff=10), dict(rgon=20, rgoff=20), dict(rgon=32, rgoff=32)], i=0.0)


def wave(i, **kw):
    """Switching node against time over one cycle."""
    net = bridge(**{**DESIGN, "i": i, **kw}, meas="wrdata out.txt v(out)")
    with tempfile.TemporaryDirectory() as d:
        with open(d + "/a.cir", "w") as f:
            f.write("* wave\n" + net + "\n.end\n")
        subprocess.run([NGSPICE, "-b", d + "/a.cir"], capture_output=True, timeout=60, cwd=d)
        with open(d + "/out.txt") as f:
            return [tuple(map(float, ln.split()[:2])) for ln in f]


def f_edges():
    BLUE, RED = "#2563eb", "#dc2626"
    b = []
    for k, (i, c, name) in enumerate(((0.0, BLUE, "Idle: the inductor moves the node, gently"), (5.0, RED, "5 A out: the upper MOSFET forces it"))):
        x0 = 60 + 290 * k
        x = lambda t: x0 + (t - 4.98e-6) / 170e-9 * 240
        y = lambda v: 150 - v * 1.0
        b += [f'<path d="M{x0} {y(v)}H{x0 + 240}" opacity="0.25"/>' for v in (-48, 0, 48)]
        if not k:
            b += [f'<text x="52" y="{y(v) + 4}" text-anchor="end" fill="currentColor" stroke="none">{s}</text>' for v, s in ((-48, "−48 V"), (0, "0"), (48, "+48 V"))]
        pts = [(x(t), y(v)) for t, v in wave(i) if 4.98e-6 <= t <= 5.15e-6]
        b.append(f'<path d="M{"L".join(f"{p:.1f} {q:.1f}" for p, q in pts)}" stroke="{c}" stroke-width="2"/>')
        b.append(f'<text x="{x0}" y="16" fill="{c}" stroke="none">{name}</text>')
        b.append(f'<path d="M{x(5.08e-6):.0f} 222H{x(5.13e-6):.0f}"/><text x="{x(5.105e-6):.0f}" y="238" text-anchor="middle" fill="currentColor" stroke="none">50 ns</text>')
    print('<svg viewBox="0 0 600 246" width="600" role="img" aria-label="Simulated switching node at idle and at 5 amps" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">')
    print("\n".join(b) + "\n</svg>")


TESTS = {k[2:]: v for k, v in list(globals().items()) if k.startswith("t_")}

if __name__ == "__main__":
    if sys.argv[1:2] == ["--figure"]:
        globals()["f_" + sys.argv[2]]()
        sys.exit()
    for k in (sys.argv[1:] or TESTS):
        print(k)
        TESTS[k]()

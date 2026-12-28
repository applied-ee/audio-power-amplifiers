#!/usr/bin/env python3
"""Check the hand analysis of the Marantz 2275 limiter against ngspice, for "Protection Circuits".

One half of the limiter, with generic diodes and a generic transistor. It is taken to act when its
collector passes 0.1 mA. SIMULATED; nothing here was measured on an amplifier.

    python3 marantz_limiter.py        (NGSPICE=/path/to/ngspice if it is not on the path)
"""
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools", "protection"))
import protection_model as m            # noqa: E402

NG = os.environ.get("NGSPICE", "ngspice")


def spice(vo,link=1000):
    # sweep current in the upper emitter resistor; H705 is a real-ish NPN with its collector held 1 V up
    deck=f"""* marantz limiter
Vo out 0 {vo}
I1 out e1 0
Bx e1x out V=0.2*V(ii)
Vi ii 0 0
R736 e1x bu 100
R732 bu out 150
R737 out bl 100
R733 bl out 150
R730 bu p 3.3k
R731 bl n 3.3k
R729 p n {link}
D717 p 0 D
D718 0 n D
Vc c out 1
Q705 c bu out Q
.model D D(is=5e-9 n=1.8)
.model Q NPN(is=1e-14 bf=200)
R9 e1 out 1
.control
dc Vi 0 14 0.02
let ic=-i(Vc)
meas dc lim when ic=0.1m
.endc
.end
"""
    with tempfile.TemporaryDirectory() as t:
        p=os.path.join(t,'d.cir'); open(p,'w').write(deck)
        r=subprocess.run([NG,'-b',p],capture_output=True,text=True,timeout=50,stdin=subprocess.DEVNULL)
    l=[x for x in r.stdout.split('\n') if x.startswith('lim')]
    return l[0] if l else r.stdout[-300:]+r.stderr[-300:]

if __name__ == "__main__":
    for v in (34.6, 20, 10, 5, 0, -5, -10, -20, -34.6):
        print(f"output {v:+.1f} V: by hand {m.marantz(v):.2f} A, ngspice {float(spice(v).split('=')[1]):.2f} A")

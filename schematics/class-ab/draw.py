#!/usr/bin/env python3
"""Draws the simplified schematics in "Designing a Class AB Amplifier".

    python3 draw.py front    input stage, voltage stage, bias spreader
    python3 draw.py output   drivers, output devices, output network
    python3 draw.py limiter  upper half of the V-I limiter

The complete circuit is the netlist, simulations/class-ab/amplifier.cir.
"""
import sys

BLUE, RED, GREEN = "#2563eb", "#dc2626", "#16a34a"
B = []


def add(d, c=None, fill=None):
    B.append(f'<path d="{d}"' + (f' stroke="{c}"' if c else "") + (f' fill="{c or "currentColor"}"' if fill else "") + "/>")


def wire(*p, c=None):
    add("M" + "L".join(f"{x} {y}" for x, y in p), c)


def dot(*ps):
    for x, y in ps:
        B.append(f'<circle cx="{x}" cy="{y}" r="2.8" fill="currentColor" stroke="none"/>')


def text(x, y, s, a="start", c="currentColor"):
    B.append(f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}" stroke="none">{s}</text>')


def resv(x, y0, y1, s=None, side=1, c=None):
    m, h = (y0 + y1) / 2, min(15, (y1 - y0) / 2 - 3)
    wire((x, y0), (x, m - h), c=c), wire((x, m + h), (x, y1), c=c)
    B.append(f'<rect x="{x - 5}" y="{m - h}" width="10" height="{2 * h}"' + (f' stroke="{c}"' if c else "") + "/>")
    if s:
        text(x + 10 * side, m + 4, s, "start" if side > 0 else "end", c or "currentColor")


def resh(x0, x1, y, s=None, c=None, dy=-10):
    m = (x0 + x1) / 2
    wire((x0, y), (m - 15, y), c=c), wire((m + 15, y), (x1, y), c=c)
    B.append(f'<rect x="{m - 15}" y="{y - 5}" width="30" height="10"' + (f' stroke="{c}"' if c else "") + "/>")
    if s:
        text(m, y + dy, s, "middle", c or "currentColor")


def capv(x, y0, y1, s=None, side=1, c=None):
    m = (y0 + y1) / 2
    add(f"M{x} {y0}V{m - 3}M{x - 10} {m - 3}H{x + 10}M{x - 10} {m + 3}H{x + 10}M{x} {m + 3}V{y1}", c)
    if s:
        text(x + 14 * side, m + 4, s, "start" if side > 0 else "end", c or "currentColor")


def caph(x0, x1, y, s=None, c=None):
    m = (x0 + x1) / 2
    add(f"M{x0} {y}H{m - 3}M{m - 3} {y - 10}V{y + 10}M{m + 3} {y - 10}V{y + 10}M{m + 3} {y}H{x1}", c)
    if s:
        text(m, y - 14, s, "middle", c or "currentColor")


def gnd(x, y):
    add(f"M{x - 10} {y}H{x + 10}M{x - 6} {y + 4}H{x + 6}M{x - 2} {y + 8}H{x + 2}")


def bjt(x, y, kind="n", d=1, name=None, c=None, nx=8, ny=4):
    """Base bar at x. Collector and emitter leads end at x + 18 d, y -/+ 24."""
    e = x + 18 * d
    add(f"M{x} {y - 13}V{y + 13}M{x - 16 * d} {y}H{x}M{x} {y - 5}L{e} {y - 16}V{y - 24}M{x} {y + 5}L{e} {y + 16}V{y + 24}", c)
    if kind == "n":
        add(f"M{e} {y + 16}l{-9 * d} -1.5l{4.5 * d} -7z", c, 1)
    else:
        add(f"M{x + 3 * d} {y - 7}l{9 * d} -1.5l{-4.5 * d} -6z", c, 1)
    if name:
        text(e + nx * d, y + ny, name, "start" if d > 0 else "end", c or "currentColor")


def diode(x, y0, y1, up=False, c=None, led=False):
    m = (y0 + y1) / 2
    s = -1 if up else 1
    add(f"M{x} {y0}V{m - 6}M{x} {m + 6}V{y1}M{x - 7} {m - 6 * s}H{x + 7}L{x} {m + 6 * s}ZM{x - 7} {m + 6 * s}H{x + 7}", c)
    if led:
        add(f"M{x + 10} {m - 3}l8 -6M{x + 10} {m + 4}l8 -6", c)


def out(w, h, label):
    print(f'<svg viewBox="0 0 {w} {h}" width="{w}" role="img" aria-label="{label}" fill="none" stroke="currentColor" stroke-width="1.4" font-family="Helvetica,Arial,sans-serif" font-size="11">')
    print("\n".join(B) + "\n</svg>")


def front():
    wire((100, 40), (640, 40)), wire((100, 440), (640, 440))
    text(646, 44, "+ rail"), text(646, 444, "− rail")
    # input
    text(6, 239, "In"), caph(22, 62, 235, "2.2 µF"), resh(74, 134, 235, "1 kΩ"), wire((62, 235), (74, 235)), wire((134, 235), (154, 235))
    dot((70, 235)), resv(70, 235, 290, "22 kΩ", -1), gnd(70, 290)
    bjt(170, 235, "n", 1, "Q1"), bjt(290, 235, "n", -1, "Q2")
    resv(188, 259, 300, "100 Ω", -1), resv(272, 259, 300, "100 Ω", 1)
    wire((188, 300), (272, 300)), dot((230, 300)), wire((230, 300), (230, 326))
    bjt(212, 350, "n", 1, "Q3, 2 mA"), resv(230, 374, 440, "560 Ω")
    # LED reference
    resv(110, 305, 350, "22 kΩ", 1), wire((110, 305), (110, 300)), wire((102, 300), (118, 300)), text(122, 304, "0 V")
    dot((110, 350)), wire((110, 350), (196, 350)), diode(110, 350, 440, led=True), text(134, 392, "LED"), text(98, 354, "A", "end", BLUE)
    # mirror
    bjt(206, 110, "p", -1, "Q5"), bjt(254, 110, "p", 1, "Q4")
    wire((222, 110), (238, 110)), dot((230, 110)), wire((230, 110), (230, 148), (272, 148)), dot((272, 148))
    resv(188, 40, 86, "68 Ω", -1), resv(272, 40, 86, "68 Ω", 1)
    wire((188, 134), (188, 211)), wire((272, 134), (272, 211))
    # follower and VAS
    dot((188, 180)), wire((188, 180), (384, 180)), bjt(400, 180, "p", 1, "Q6"), wire((418, 204), (418, 208)), gnd(418, 208)
    resv(418, 40, 140, "2.2 kΩ", -1), wire((418, 140), (418, 156)), dot((418, 140)), wire((418, 140), (506, 140))
    bjt(522, 140, "p", 1, "Q7"), resv(540, 40, 116, "47 Ω")
    wire((540, 164), (540, 266)), dot((360, 180)), wire((360, 180), (360, 238), (440, 238), c=RED), caph(440, 480, 238, "100 pF", RED), wire((480, 238), (540, 238), c=RED), dot((540, 238))
    # spreader
    bjt(522, 290, "n", 1, None, GREEN), text(546, 294, "Q10", c=GREEN), text(546, 307, "on the heatsink", c=GREEN)
    dot((540, 255), (540, 332)), wire((540, 255), (486, 255), c=GREEN), resv(486, 255, 290, "3.3 kΩ", -1, GREEN), wire((486, 290), (506, 290), c=GREEN), resv(486, 290, 332, "trimmer", -1, GREEN), wire((486, 332), (540, 332), c=GREEN), wire((540, 314), (540, 351))
    wire((540, 255), (690, 255)), wire((540, 332), (690, 332)), capv(660, 255, 332, "1 µF", 1), dot((660, 255), (660, 332))
    text(696, 259, "To Q11"), text(696, 336, "To Q12")
    bjt(522, 375, "n", 1, "Q9, 5 mA"), resv(540, 399, 440, "200 Ω"), text(500, 379, "A", "end", BLUE)
    # feedback
    wire((306, 235), (314, 235), (314, 322)), dot((314, 322)), resh(314, 390, 322, "22 kΩ"), text(395, 326, "Output")
    resv(314, 322, 365, "806 Ω", 1), capv(314, 365, 400, "220 µF", 1), gnd(314, 400)
    out(750, 455, "Input pair with mirror, follower and voltage stage with Miller capacitor, bias spreader, current sources, and feedback network")


def output():
    for y, s in ((30, "+ rail"), (400, "− rail")):
        wire((150, y), (400, y)), text(406, y + 4, s)
    text(6, 94, "From Q7"), resh(56, 116, 90, "47 Ω"), wire((116, 90), (154, 90))
    text(6, 344, "From Q9"), resh(56, 116, 340, "47 Ω"), wire((116, 340), (154, 340))
    bjt(170, 90, "n", 1, "Q11"), wire((188, 30), (188, 66)), wire((188, 114), (188, 140))
    bjt(170, 340, "p", 1, "Q12"), wire((188, 364), (188, 400)), wire((188, 316), (188, 290))
    resv(188, 140, 290, "100 Ω", -1), wire((188, 160), (224, 160)), wire((188, 270), (224, 270)), capv(224, 160, 270, "1 µF"), dot((188, 160), (188, 270), (188, 140), (188, 290))
    resh(188, 314, 140, "2.2 Ω"), resh(188, 314, 290, "2.2 Ω", dy=18)
    bjt(330, 140, "n", 1, "Q13, Q14"), wire((348, 30), (348, 116)), resv(348, 164, 215, "0.22 Ω")
    bjt(330, 290, "p", 1, "Q15, Q16"), wire((348, 314), (348, 400)), resv(348, 215, 266, "0.22 Ω")
    dot((348, 215)), wire((348, 215), (560, 215))
    dot((430, 215)), wire((430, 215), (430, 185)), text(430, 178, "To feedback", "middle", BLUE)
    dot((470, 215)), resv(470, 215, 270, "10 Ω"), capv(470, 270, 310, "0.1 µF"), gnd(470, 310)
    add("M560 215c0 -10 12 -10 12 0c0 -10 12 -10 12 0c0 -10 12 -10 12 0c0 -10 12 -10 12 0"), dot((550, 215), (618, 215))
    wire((608, 215), (640, 215)), wire((550, 215), (550, 185)), resh(550, 618, 185, "10 Ω"), wire((618, 185), (618, 215)), text(584, 236, "2 µH", "middle")
    dot((640, 215)), wire((640, 215), (664, 204)), dot((668, 215)), wire((668, 215), (684, 215)), text(654, 236, "Relay", "middle"), add("M684 206V224H693L706 236V194L693 206Z")
    out(720, 415, "Drivers, two pairs of output transistors, emitter resistors, Zobel network, output coil, and relay")


def limiter():
    text(6, 74, "Drive from Q7"), wire((90, 70), (444, 70)), bjt(460, 70, "n", 1, "Q13"), wire((478, 46), (478, 26)), text(486, 30, "+ rail")
    resv(478, 94, 200, "0.22 Ω"), dot((478, 110)), wire((478, 200), (560, 200)), dot((478, 200)), text(566, 204, "Output"), wire((150, 200), (478, 200))
    dot((150, 70)), diode(150, 70, 110, c=BLUE), bjt(168, 135, "n", -1, "Q17", BLUE), wire((150, 159), (150, 200), c=BLUE), dot((150, 200))
    wire((184, 135), (300, 135), c=BLUE), resh(300, 390, 135, "270 Ω", BLUE), wire((390, 135), (430, 135), (430, 110), (478, 110), c=BLUE)
    dot((230, 135)), resv(230, 135, 186, "3.3 kΩ", 1, GREEN), dot((230, 222)), wire((230, 186), (230, 230), c=GREEN), resv(230, 230, 280, "3.3 kΩ", 1, GREEN), diode(230, 280, 310, c=GREEN), gnd(230, 310)
    wire((230, 222), (300, 222), c=RED), wire((380, 222), (400, 222), (400, 200), c=RED), caph(300, 380, 222, None, RED), dot((400, 200)), text(340, 250, "10 nF, the cure", "middle", RED)
    out(620, 325, "Upper half of the limiter with the slope resistor split and a 10 nanofarad capacitor from its middle to the output")


if __name__ == "__main__":
    {"front": front, "output": output, "limiter": limiter}[sys.argv[1]]()

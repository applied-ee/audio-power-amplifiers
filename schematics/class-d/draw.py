#!/usr/bin/env python3
"""Draws the simplified Class D reference design, with the symbols of ../class-ab/draw.py."""
import importlib.util
import os

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("symbols", os.path.join(here, "..", "class-ab", "draw.py"))
s = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s)
wire, dot, text, resv, resh, capv, caph, gnd, add, GREEN, BLUE = s.wire, s.dot, s.text, s.resv, s.resh, s.capv, s.caph, s.gnd, s.add, s.GREEN, s.BLUE


def nmos(x, y):
    """Gate at (x - 20, y + 10); drain at (x + 12, y - 30); source at (x + 12, y + 30)."""
    add(f"M{x - 20} {y + 10}H{x - 6}M{x - 6} {y - 12}V{y + 12}M{x} {y - 14}V{y - 6}M{x} {y - 4}V{y + 4}M{x} {y + 6}V{y + 14}M{x} {y - 10}H{x + 12}V{y - 30}M{x} {y + 10}H{x + 12}V{y + 30}M{x} {y}H{x + 12}V{y + 10}")
    add(f"M{x + 1} {y}l7 -3.5v7z", None, 1)


# buffer
text(16, 210, "Input", "start"), resh(16, 76, 220, "22 kΩ", dy=18), dot((76, 220))
add("M92 205V265L132 235z"), text(96, 224, "−"), text(96, 254, "+")
wire((76, 220), (92, 220)), wire((92, 250), (80, 250), (80, 262)), gnd(80, 262)
wire((76, 220), (76, 175)), resh(76, 146, 175, "62 kΩ"), wire((146, 175), (146, 235)), wire((132, 235), (146, 235)), dot((146, 235))
resh(146, 206, 235, "4.7 kΩ"), dot((206, 235)), wire((206, 235), (250, 235))
# integrator
wire((206, 235), (206, 150)), dot((206, 150))
caph(206, 262, 150, "2.2 nF", GREEN), dot((262, 150)), caph(262, 318, 150, "2.2 nF", GREEN), resv(262, 150, 196, "140 Ω", 1, GREEN), gnd(262, 196)
wire((318, 150), (318, 215), (344, 215)), text(349, 219, "COMP")
# controller
add("M344 200H424V345H344z")
wire((250, 235), (344, 235)), text(349, 239, "IN−")
text(384, 274, "IRS2092S", "middle"), text(384, 289, "integrator", "middle"), text(384, 301, "comparator", "middle"), text(384, 313, "dead time,", "middle"), text(384, 325, "drivers", "middle")
# bridge
wire((424, 215), (436, 215), (436, 140), (456, 140)), resh(456, 500, 140, "10 Ω"), text(420, 219, "HO", "end")
nmos(520, 130), wire((532, 100), (532, 60)), text(532, 52, "+B, 47 to 52 V", "middle"), text(545, 126, "IRFB5620")
wire((424, 330), (440, 330)), resh(440, 500, 330, "10 Ω"), text(420, 340, "LO", "end")
nmos(520, 320), wire((532, 160), (532, 290)), wire((532, 350), (532, 390)), text(532, 406, "−B", "middle"), text(545, 316, "IRFB5620")
dot((532, 225)), wire((424, 250), (470, 250), (470, 225), (532, 225)), text(420, 254, "VS", "end")
# feedback
wire((470, 225), (450, 225), (450, 110), c=BLUE), dot((470, 225))
resh(350, 420, 110, "47 kΩ", BLUE), wire((420, 110), (450, 110), c=BLUE), wire((350, 110), (206, 110), (206, 150), c=BLUE)
text(206, 84, "Feedback, taken before the filter", "start", BLUE)
# filter
wire((532, 225), (566, 225)), add("M566 225" + "a7 7 0 0 1 14 0" * 4), text(594, 210, "47 µH", "middle")
wire((622, 225), (730, 225)), dot((640, 225), (686, 225))
capv(640, 225, 330, "0.33 µF", -1), gnd(640, 330)
resv(686, 225, 275, "10 Ω"), capv(686, 275, 330, "0.1 µF"), gnd(686, 330)
text(736, 222, "Relay,"), text(736, 236, "loudspeaker")
s.out(810, 415, "Simplified Class D reference design: buffer, self-oscillating controller, two MOSFETs, output filter, and feedback from the switching node")

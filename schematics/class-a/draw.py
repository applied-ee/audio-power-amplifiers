#!/usr/bin/env python3
"""Draws the output half of the Class A reference design, with the symbols of ../class-ab/draw.py.

The complete circuit is the netlist, simulations/class-a/amplifier.cir.
"""
import importlib.util
import os

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("symbols", os.path.join(here, "..", "class-ab", "draw.py"))
s = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s)
wire, dot, text, resv, resh, capv, gnd, bjt, add, GREEN, BLUE = s.wire, s.dot, s.text, s.resv, s.resh, s.capv, s.gnd, s.bjt, s.add, s.GREEN, s.BLUE

for y, t in ((30, "+20 V"), (420, "−20 V")):
    wire((250, y), (470, y)), text(476, y + 4, t)
text(110, 24, "From Q7, 5.4 mA", "middle"), wire((110, 30), (110, 80)), dot((110, 80))
resv(110, 80, 150, "180 Ω", -1, GREEN)
bjt(92, 215, "n", 1, None, GREEN), text(118, 212, "Q10", c=GREEN), text(118, 225, "on the", c=GREEN), text(118, 238, "heatsink", c=GREEN)
wire((110, 150), (110, 191), c=GREEN), wire((110, 239), (110, 360), c=GREEN), dot((110, 160), (110, 290))
wire((110, 160), (56, 160), c=GREEN), resv(56, 160, 215, "3.3 kΩ", -1, GREEN), wire((56, 215), (76, 215), c=GREEN), resv(56, 215, 290, "trimmer", -1, GREEN), wire((56, 290), (110, 290), c=GREEN), dot((56, 215))
dot((110, 360)), wire((110, 360), (110, 410)), text(110, 424, "To Q9", "middle")
capv(200, 80, 360, "1 µF"), dot((200, 80), (200, 360))
wire((110, 80), (200, 80)), wire((110, 360), (200, 360)), resh(200, 260, 80, "47 Ω"), resh(200, 260, 360, "47 Ω", dy=18)
bjt(276, 80, "n", 1, "Q11"), wire((294, 30), (294, 56)), wire((294, 104), (294, 140))
bjt(276, 360, "p", 1, "Q12"), wire((294, 384), (294, 420)), wire((294, 336), (294, 300))
resv(294, 140, 300, "100 Ω", -1), dot((294, 140), (294, 300))
resh(294, 400, 140, "2.2 Ω"), resh(294, 400, 300, "2.2 Ω", dy=18)
bjt(416, 140, "n", 1, "Q13"), wire((434, 30), (434, 116)), resv(434, 164, 220, "0.33 Ω")
bjt(416, 300, "p", 1, "Q14"), wire((434, 324), (434, 420)), resv(434, 220, 276, "0.33 Ω")
dot((434, 220)), wire((434, 220), (580, 220)), dot((510, 220)), wire((510, 220), (510, 190)), text(510, 182, "To feedback", "middle", BLUE)
text(586, 218, "Zobel, coil,"), text(586, 232, "relay")
s.out(670, 435, "Class A output half: bias spreader with a fixed resistor, drivers, and one pair of output transistors")

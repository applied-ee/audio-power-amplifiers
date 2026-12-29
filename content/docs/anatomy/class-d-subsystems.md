---
title: "Class D Subsystems"
weight: 120
---
{{< katex >}}{{< /katex >}}

# Class D Subsystems

Two trains share a single track, one at a time. The timetable matters, but the rule that matters most is that one must be clear of the track before the other may enter. The safer the gap, the later every train runs.

The two switches of a Class D amplifier share a supply in the same way. Most of the circuits in this chapter exist to run that timetable quickly without a collision.

[Class D]({{< relref "class-d" >}}) explained why switching saves heat, and what the filter and dead time do. This chapter looks at the blocks themselves. The running example is the same: ±45 V, 100 W into 8 Ω, 400 kHz, with 45 µH and 0.35 µF.

*Calculated* values come from `tools/class-d/`. *Published* values come from application notes and datasheets. Nothing here has been measured.

## The Engineering Problem

The blocks must turn an audio voltage into pulses, and deliver them at 90 V and several amps:

- **The timing must be right to a few nanoseconds.** Timing is the signal, so a timing error is distortion.
- **The upper switch is awkward to drive.** Its source terminal jumps between the rails with every pulse, and its gate must follow about 10 V above.
- **The two switches must never overlap.** The supply would be shorted through them.
- **The switching must stay inside the box.** A 90 V square wave on a loudspeaker cable is a transmitter.

## Theory of Operation

{{< circuit caption="The blocks of a half-bridge Class D amplifier. Feedback can be taken before the filter, after it, or from both points." >}}
<svg viewBox="0 0 700 330" width="700" role="img" aria-label="Audio enters an error amplifier, then a modulator, then dead-time logic. One path goes through a level shifter and upper gate driver to the upper MOSFET, the other through the lower driver to the lower MOSFET. The switching node feeds an inductor, capacitor and loudspeaker. A bootstrap diode and capacitor supply the upper driver" fill="none" stroke="currentColor" stroke-width="1.5" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M5 165H45M115 165H135M205 165H225M285 145H305V90H320M285 185H305V235H415"/>
<rect x="45" y="145" width="70" height="40"/><rect x="135" y="145" width="70" height="40"/><rect x="225" y="135" width="60" height="60"/>
<rect x="320" y="70" width="60" height="40"/><path d="M380 90H415"/>
<path d="M415 70V110L450 90ZM415 215V255L450 235Z" stroke="#2563eb"/>
<path d="M450 90H480M450 235H480"/>
<rect x="480" y="65" width="50" height="50"/><rect x="480" y="210" width="50" height="50"/>
<path d="M505 65V35M505 115V210M505 260V290M485 35H525M485 290H525"/>
<path d="M505 165H550"/><path d="M550 165a8 8 0 0 1 16 0a8 8 0 0 1 16 0a8 8 0 0 1 16 0" stroke="#dc2626"/><path d="M598 165H665V185"/>
<path d="M620 165V195M608 195H632M608 202H632M620 202V230M610 230H630M614 235H626M618 240H622" stroke="#dc2626"/>
<rect x="657" y="185" width="16" height="30"/><path d="M657 190L645 180V220L657 210M665 215V230M655 230H675M659 235H671M663 240H667"/>
<path d="M432 35V50M425 35H439L432 47ZM425 48H439M432 48V80M432 58H465V128M455 128H475M455 135H475M465 135V165H505" stroke="#16a34a"/>
<path d="M542 165V312H80V185M75 195L80 185L85 195" stroke-dasharray="5 4"/>
<g fill="currentColor" stroke="none"><circle cx="505" cy="165" r="3"/><circle cx="542" cy="165" r="3"/><circle cx="620" cy="165" r="3"/>
<text x="5" y="157">Audio</text><text x="80" y="162" text-anchor="middle">Error</text><text x="80" y="177" text-anchor="middle">amplifier</text>
<text x="170" y="169" text-anchor="middle">Modulator</text><text x="255" y="162" text-anchor="middle">Dead</text><text x="255" y="177" text-anchor="middle">time</text>
<text x="350" y="87" text-anchor="middle">Level</text><text x="350" y="102" text-anchor="middle">shifter</text>
<text x="505" y="94" text-anchor="middle">Upper</text><text x="505" y="239" text-anchor="middle">Lower</text>
<text x="532" y="39">+45 V</text><text x="478" y="294" text-anchor="end">−45 V</text><text x="515" y="150">Switching node</text><text x="300" y="306" text-anchor="middle">Feedback</text>
</g>
<g fill="#2563eb" stroke="none"><text x="432" y="275" text-anchor="middle">Gate drivers</text></g>
<g fill="#16a34a" stroke="none"><text x="432" y="26" text-anchor="middle">Driver supply</text><text x="450" y="148" text-anchor="end">Bootstrap</text></g>
<g fill="#dc2626" stroke="none"><text x="574" y="190" text-anchor="middle">45 µH</text><text x="602" y="215" text-anchor="end">0.35 µF</text></g>
</svg>
{{< /circuit >}}

### The Modulator

A **fixed-clock** modulator compares the audio with a triangle wave. Its frequency never changes, so interference is predictable and several channels can share one clock.

A **self-oscillating** modulator has no triangle. Its own feedback loop oscillates, and the audio shifts the timing. It needs fewer parts. Its frequency falls as the output rises, as *Mathematical Model* shows.

### Gate Driver and Level Shifter

A MOSFET's gate behaves as a small capacitor. Turning the device on means filling it, and the speed depends on the current available. That is why a driver able to supply amps feeds a gate that uses almost no average current.

The lower switch is easy, because its source sits still at the negative rail. For the upper one, a **level shifter** passes the timing up to a driver that rides on the switching node.

### The Bootstrap Supply

That floating driver needs a supply that rides with it. The usual answer is a diode and a capacitor. While the lower switch is on, the capacitor charges through the diode. When the node flies up, the capacitor goes with it and feeds the driver.

**It is refilled only while the lower switch is on.** If the output stays hard against the positive rail, the refilling stops. This is one reason why Class D amplifiers limit their maximum pulse width.

### Dead Time, Step by Step

{{< circuit caption="One output pulse, with the dead time drawn far too long. The same switch timing gives three different pulse widths, depending on the inductor's current." >}}
<svg viewBox="0 0 600 370" width="600" role="img" aria-label="Timing of the two switches and the switching node. With small current that reverses, the pulse has the correct width. With large current out it is one dead time too short, and with large current in it is one dead time too long" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<g fill="currentColor" stroke="none" opacity="0.12"><rect x="240" y="30" width="24" height="330"/><rect x="440" y="30" width="24" height="330"/></g>
<text x="252.0" y="22" text-anchor="middle" fill="currentColor" stroke="none">dead time</text>
<text x="452.0" y="22" text-anchor="middle" fill="currentColor" stroke="none">dead time</text>
<text x="138" y="58" text-anchor="end" fill="currentColor" stroke="none">Upper switch</text>
<polyline points="150.0,68.0 264.0,68.0 264.0,38.0 440.0,38.0 440.0,68.0 570.0,68.0" stroke="currentColor" stroke-width="1.8"/>
<text x="138" y="108" text-anchor="end" fill="currentColor" stroke="none">Lower switch</text>
<polyline points="150.0,88.0 240.0,88.0 240.0,118.0 464.0,118.0 464.0,88.0 570.0,88.0" stroke="currentColor" stroke-width="1.8"/>
<text x="138" y="170" text-anchor="end" fill="#2563eb" stroke="none">Node: quiet,</text>
<text x="138" y="185" text-anchor="end" fill="#2563eb" stroke="none">current reverses</text>
<polyline points="150.0,188.0 240.0,188.0 240.0,158.0 440.0,158.0 440.0,188.0 570.0,188.0" stroke="#2563eb" stroke-width="1.8"/>
<text x="138" y="240" text-anchor="end" fill="#dc2626" stroke="none">Node: large current</text>
<text x="138" y="255" text-anchor="end" fill="#dc2626" stroke="none">out to the load</text>
<polyline points="150.0,258.0 264.0,258.0 264.0,228.0 440.0,228.0 440.0,258.0 570.0,258.0" stroke="#dc2626" stroke-width="1.8"/>
<text x="138" y="310" text-anchor="end" fill="#16a34a" stroke="none">Node: large current</text>
<text x="138" y="325" text-anchor="end" fill="#16a34a" stroke="none">in from the load</text>
<polyline points="150.0,328.0 240.0,328.0 240.0,298.0 464.0,298.0 464.0,328.0 570.0,328.0" stroke="#16a34a" stroke-width="1.8"/>
<text x="352.0" y="205" text-anchor="middle" fill="#2563eb" stroke="none">correct width</text>
<text x="352.0" y="275" text-anchor="middle" fill="#dc2626" stroke="none">too short</text>
<text x="352.0" y="345" text-anchor="middle" fill="#16a34a" stroke="none">too long</text>
</svg>
{{< /circuit >}}

During dead time both switches are off, and the inductor's current decides where the node goes:

- **Current reverses in each cycle** — it moves the node early at both edges, and the errors cancel.
- **Large current out** — the node waits for the upper switch. The pulse is short.
- **Large current in** — the node stays high until the lower switch acts. The pulse is long.

A steady error would only be a small offset. An error that *changes* as the current swings is distortion. Infineon's application note AN-1071 describes the same three regions, and says of the middle one that "there is no distortion in this middle region" (*published*).

## Mathematical Model

### Gate Current and Power

$$I_{gate} = \frac{Q_g}{t_{switch}} \qquad P_{drive} = 2 Q_g V_{drive} f_{sw}$$

With 40 nC, the most Infineon recommends for its IRS2092 driver, and 20 ns, the driver must supply **2 A**. At 12 V and 400 kHz, driving two gates takes only 0.4 W.

### Bootstrap Capacitor

To lose no more than 0.5 V when it supplies 40 nC, the capacitor must be at least:

$$C = \frac{40 \text{ nC}}{0.5 \text{ V}} = 80 \text{ nF}$$

The driver's own current also drains it. If that is 0.5 mA (*assumed*), even 1 µF loses 5 V in a 10 ms pause. Bass held in clipping can do that.

### Frequency of a Self-Oscillating Modulator

In the ideal case, with V<sub>out</sub> as a fraction of the rail:

$$f = f_0 \left(1 - \left(\frac{V_{out}}{V_{rail}}\right)^2\right)$$

| Output voltage | Frequency | Residue after the filter | Residue with a fixed clock |
|----------------|-----------|--------------------------|----------------------------|
| 0 V | 400 kHz | 0.4 V RMS | 0.4 V RMS |
| 20 V | 320 kHz | 0.5 V | 0.3 V |
| 30 V | 220 kHz | 0.7 V | 0.2 V |
| 40 V | 84 kHz | 1.6 V | 0.1 V |

At the peak of a loud passage, the switching comes down toward the filter's corner. Real modulators often limit the fall.

### Supply Pumping

In a half bridge, the inductor's current also flows through the switch that is "wrong" for its direction, and charges that rail. The charge returned in each half cycle of audio is:

$$Q = \frac{V_{rail} M}{4 \pi f R_L}\left(2 - \frac{\pi M}{2}\right)$$

M is the peak output as a fraction of the rail. The worst case is not full power. It is M = 0.64, here 51 W.

### How Much Feedback Is Possible

If the loop is too fast, switching ripple at the comparator outruns the triangle. For a simple loop with one integrator, the limit is:

$$f_{unity} \approx \frac{f_{sw}}{\pi}$$

At 400 kHz that is **127 kHz**:

| Frequency | Loop gain, one integrator | With a second integrator below 32 kHz |
|-----------|---------------------------|---------------------------------------|
| 100 Hz | 62 dB | 112 dB |
| 1 kHz | 42 dB | 72 dB |
| 5 kHz | 28 dB | 44 dB |
| 20 kHz | 16 dB | 22 dB |

That is why Class D loops are second order or higher. The idea is the two-pole compensation of [Frequency Compensation]({{< relref "frequency-compensation" >}}), and it needs the same care at clipping.

## Circuit Topologies

### Bridges

| | Half-bridge | Full bridge, two states | Full bridge, three states |
|---|-------------|-------------------------|---------------------------|
| Texas Instruments' name | Single-ended | AD modulation | BD modulation |
| At silence | Node swings | Both sides swing in opposition | Both sides swing together |
| Ripple at silence | Full | Full | Almost none across the load |
| Pumping | **Yes** | No | No |
| Difficulty | Supply | Twice the parts | Both cables carry the same switching signal, which radiates |

The third column has little ripple current at idle, so the current-reversing region that hides dead time is smaller too.

### Curing Pumping

- **A full bridge.** One side returns the current that the other side takes.
- **Larger reservoirs.**
- **Inverting one channel** at its input and again at its loudspeaker terminals. Bass common to both channels then draws from each rail as the other returns to it.

### Integrated or Discrete

| Approach | Example | What remains on the board |
|----------|---------|---------------------------|
| Controller, driver, and switches in one chip | TPA3255 | Filter, supply capacitors, bootstrap capacitors |
| Controller and driver in one chip | IRS2092 | MOSFETs as well |
| Complete module | Many | Nothing; the module is the repair |

### Damping the Filter

With no load the filter has almost nothing to damp it, and peaks by over 40 dB near 40 kHz. A resistor and capacitor across the output tame it:

| Across the output | Peak with no load | Power in the resistor at 20 kHz, full output |
|-------------------|-------------------|----------------------------------------------|
| Nothing | 44 dB | — |
| 10 Ω and 0.47 µF | 9 dB | 21 W |
| 10 Ω and 1 µF | 5 dB | 49 W |

Full output at 20 kHz occurs only in tests, but the table shows the limit of this cure. Enclosing the filter in the feedback loop is the better one, and the harder.

## In the Three Amplifiers

None of the three is Class D. The nearest relative is the Carver's power supply, where a triac also controls power by *when* it switches, as [Power Supplies]({{< relref "power-supplies" >}}) describes.

For comparison, these are *published* figures for the TPA3255, a complete two-channel stage in one chip:

| Item | Value |
|------|-------|
| On-resistance of each switch | 85 mΩ typical |
| Switching frequency | 450 kHz nominal, or 500 or 600 kHz |
| Capacitor for each bootstrap supply | 0.033 µF |
| Smallest output inductance, at the current limit | 5 µH |
| Current limit | 17 A, with the specified resistor |
| Response to an overcurrent | 150 ns |

The choice of three frequencies is there to keep the switching noise off an AM radio station. In a receiver such as the Marantz, that would matter.

## Design Trade-offs

| Choice | In favor | Against |
|--------|----------|---------|
| Shorter dead time | Less distortion | Less margin against shoot-through, unit to unit and hot to cold |
| Faster edges | Less switching heat | More ringing and interference |
| Larger MOSFET | Lower on-resistance | More gate charge and capacitance; hotter at idle |
| Higher frequency | Smaller filter, faster loop | More switching loss |
| More ripple current | Hides dead time at higher power | Core loss, idle loss, and output residue |
| Feedback after the filter | Corrects the filter; response independent of load | Harder to stabilize |

### Why Layout Decides

Two small, invisible parts limit the speed of the edges.

**Inductance in the supply loop.** With 6 A switched in 10 ns, each 10 nH adds a spike of **6 V**. A centimeter or so of ordinary trace has about that much.

**Capacitance from drain to gate.** A node rising 90 V in 20 ns pushes 90 mA through 20 pF (*assumed*). In a 10 Ω gate path that makes 0.9 V, on the gate of the switch that is meant to be *off*. If it reaches the threshold, which falls with temperature, both switches conduct.

The common remedy is a gate resistor with a diode across it: slow on, fast off.

## Simulation

### Dead Time

This table follows every switching edge for one cycle of 1 kHz, with no feedback:

| Dead time | 1 W | 3 W | 10 W | 100 W |
|-----------|-----|-----|------|-------|
| 5 ns | None | 1.1% | 0.4% | 0.2% |
| 10 ns | None | 2.3% | 0.9% | 0.4% |
| 20 ns | None | 4.8% | 1.8% | 0.9% |
| 40 ns | None | 9.9% | 3.7% | 1.7% |

It agrees with the simpler method used in *Class D*. Distortion is close to proportional to dead time, and worst just above the power at which the current stops reversing.

Infineon's note gives 2% for 40 ns and 0.2% for 15 ns (*published*), without stating the power beside those figures. The first is like the table's. The second is lower than anything in proportion to it. One reason may be that note AN-1138 counts only the *effective* dead time: the driver's setting minus the time the switch takes to turn off. The IRS2092's datasheet offers settings of 25, 40, 65, and 105 ns. The note prints 45 and 75 ns for the middle two (*both published*).

The model leaves out device capacitance and diode voltage. Both soften the change between regions, and add small errors where the table says "None".

### Pumping

{{< circuit caption="Calculated: rise of one rail at the worst output level, about 51 W into 8 Ω, if the supply cannot absorb any of the returned charge." >}}
<svg viewBox="0 0 600 325" width="600" role="img" aria-label="Calculated rise of the supply rail from pumping against audio frequency. With 1,000 microfarads it reaches 14 volts at 20 hertz, and it is small above 200 hertz" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<text x="60" y="18" text-anchor="start" fill="currentColor" stroke="none">Rise of the rail</text>
<path d="M60 270.0H560" opacity="0.25"/>
<text x="52" y="274.0" text-anchor="end" fill="currentColor" stroke="none">0 V</text>
<path d="M60 190.0H560" opacity="0.25"/>
<text x="52" y="194.00000000000003" text-anchor="end" fill="currentColor" stroke="none">5 V</text>
<path d="M60 110.0H560" opacity="0.25"/>
<text x="52" y="114.00000000000001" text-anchor="end" fill="currentColor" stroke="none">10 V</text>
<path d="M60 30.0H560" opacity="0.25"/>
<text x="52" y="34.0" text-anchor="end" fill="currentColor" stroke="none">15 V</text>
<path d="M60.0 30V270" opacity="0.25"/>
<text x="60.0" y="288" text-anchor="middle" fill="currentColor" stroke="none">20 Hz</text>
<path d="M177.1 30V270" opacity="0.25"/>
<text x="177.1" y="288" text-anchor="middle" fill="currentColor" stroke="none">50 Hz</text>
<path d="M265.7 30V270" opacity="0.25"/>
<text x="265.7" y="288" text-anchor="middle" fill="currentColor" stroke="none">100 Hz</text>
<path d="M354.3 30V270" opacity="0.25"/>
<text x="354.3" y="288" text-anchor="middle" fill="currentColor" stroke="none">200 Hz</text>
<path d="M471.4 30V270" opacity="0.25"/>
<text x="471.4" y="288" text-anchor="middle" fill="currentColor" stroke="none">500 Hz</text>
<path d="M560.0 30V270" opacity="0.25"/>
<text x="560.0" y="288" text-anchor="middle" fill="currentColor" stroke="none">1 kHz</text>
<polyline points="60.0,42.0 66.2,52.9 72.5,63.3 78.8,73.1 85.0,82.5 91.2,91.5 97.5,100.0 103.8,108.1 110.0,115.8 116.2,123.2 122.5,130.2 128.8,136.9 135.0,143.2 141.2,149.3 147.5,155.0 153.8,160.5 160.0,165.7 166.2,170.7 172.5,175.5 178.8,180.0 185.0,184.3 191.3,188.4 197.5,192.3 203.7,196.0 210.0,199.5 216.2,202.9 222.5,206.1 228.8,209.1 235.0,212.0 241.2,214.8 247.5,217.4 253.8,219.9 260.0,222.3 266.2,224.6 272.5,226.8 278.8,228.8 285.0,230.8 291.2,232.7 297.5,234.4 303.8,236.1 310.0,237.8 316.2,239.3 322.5,240.8 328.8,242.2 335.0,243.5 341.2,244.8 347.5,246.0 353.8,247.1 360.0,248.2 366.2,249.2 372.5,250.2 378.8,251.2 385.0,252.1 391.2,252.9 397.5,253.7 403.8,254.5 410.0,255.3 416.2,256.0 422.5,256.6 428.8,257.3 435.0,257.9 441.2,258.5 447.5,259.0 453.8,259.5 460.0,260.0 466.3,260.5 472.5,261.0 478.8,261.4 485.0,261.8 491.3,262.2 497.5,262.6 503.8,262.9 510.0,263.3 516.2,263.6 522.5,263.9 528.8,264.2 535.0,264.5 541.2,264.7 547.5,265.0 553.8,265.2 560.0,265.4" stroke="#dc2626" stroke-width="1.8"/>
<text x="60" y="312" text-anchor="start" fill="#dc2626" stroke="none">1,000 µF per rail</text>
<polyline points="60.0,221.5 66.2,223.8 72.5,226.0 78.8,228.1 85.0,230.1 91.2,232.0 97.5,233.8 103.8,235.6 110.0,237.2 116.2,238.8 122.5,240.3 128.8,241.7 135.0,243.0 141.2,244.3 147.5,245.5 153.8,246.7 160.0,247.8 166.2,248.9 172.5,249.9 178.8,250.8 185.0,251.8 191.3,252.6 197.5,253.5 203.7,254.2 210.0,255.0 216.2,255.7 222.5,256.4 228.8,257.0 235.0,257.7 241.2,258.3 247.5,258.8 253.8,259.3 260.0,259.9 266.2,260.3 272.5,260.8 278.8,261.2 285.0,261.7 291.2,262.1 297.5,262.4 303.8,262.8 310.0,263.1 316.2,263.5 322.5,263.8 328.8,264.1 335.0,264.4 341.2,264.6 347.5,264.9 353.8,265.1 360.0,265.4 366.2,265.6 372.5,265.8 378.8,266.0 385.0,266.2 391.2,266.4 397.5,266.5 403.8,266.7 410.0,266.9 416.2,267.0 422.5,267.2 428.8,267.3 435.0,267.4 441.2,267.5 447.5,267.7 453.8,267.8 460.0,267.9 466.3,268.0 472.5,268.1 478.8,268.2 485.0,268.3 491.3,268.3 497.5,268.4 503.8,268.5 510.0,268.6 516.2,268.6 522.5,268.7 528.8,268.8 535.0,268.8 541.2,268.9 547.5,268.9 553.8,269.0 560.0,269.0" stroke="#2563eb" stroke-width="1.8"/>
<text x="210" y="312" text-anchor="start" fill="#2563eb" stroke="none">4,700 µF</text>
<polyline points="60.0,247.2 66.2,248.3 72.5,249.3 78.8,250.3 85.0,251.3 91.2,252.1 97.5,253.0 103.8,253.8 110.0,254.6 116.2,255.3 122.5,256.0 128.8,256.7 135.0,257.3 141.2,257.9 147.5,258.5 153.8,259.1 160.0,259.6 166.2,260.1 172.5,260.5 178.8,261.0 185.0,261.4 191.3,261.8 197.5,262.2 203.7,262.6 210.0,262.9 216.2,263.3 222.5,263.6 228.8,263.9 235.0,264.2 241.2,264.5 247.5,264.7 253.8,265.0 260.0,265.2 266.2,265.5 272.5,265.7 278.8,265.9 285.0,266.1 291.2,266.3 297.5,266.4 303.8,266.6 310.0,266.8 316.2,266.9 322.5,267.1 328.8,267.2 335.0,267.3 341.2,267.5 347.5,267.6 353.8,267.7 360.0,267.8 366.2,267.9 372.5,268.0 378.8,268.1 385.0,268.2 391.2,268.3 397.5,268.4 403.8,268.5 410.0,268.5 416.2,268.6 422.5,268.7 428.8,268.7 435.0,268.8 441.2,268.8 447.5,268.9 453.8,269.0 460.0,269.0 466.3,269.1 472.5,269.1 478.8,269.1 485.0,269.2 491.3,269.2 497.5,269.3 503.8,269.3 510.0,269.3 516.2,269.4 522.5,269.4 528.8,269.4 535.0,269.4 541.2,269.5 547.5,269.5 553.8,269.5 560.0,269.5" stroke="#16a34a" stroke-width="1.8"/>
<text x="310" y="312" text-anchor="start" fill="#16a34a" stroke="none">10,000 µF</text>
</svg>
{{< /circuit >}}

With 1,000 µF, a 20 Hz tone can lift a 45 V rail by **14 V**. The switches then see over 100 V, and a protection circuit may shut the amplifier down. The fault appears only with deep bass, and is slightly worse at half power than at full power.

### Try It: Dead Time and Pumping

The lab from [Class D]({{< relref "class-d#try-it-magnify-the-switching" >}}) again. The picture of the output stage shows which switch or diode carries the current, and the red curve shows distortion against power.

{{< lab name="class-d" models="switching" caption="Calculated live, for the running example without feedback. The magnifier runs hundreds of thousands of times slower than the amplifier." >}}
**Included:** every switching edge, the dead time after it, the filter's exact response, and rails that can be pumped. The heat comes from the formula in [Class D]({{< relref "class-d#where-the-losses-go" >}}).

**Left out:**

- **Feedback.** This is the raw stage. A finished amplifier has far less distortion.
- **What happens if the switches overlap.** With no dead time the lab looks perfect. A real stage would short its rails and be destroyed.
- **The resistance and capacitance of the switches, and the time they take.** Edges are instant.
- **A real loudspeaker.** The load is a resistor.

**Assumed:** the clock is fixed, and the supply can charge a rail but never discharge it. The 2 W of fixed loss does not change with the switching frequency. In a real stage it would.
{{< /lab >}}

1. **[Set a long dead time](#lab=class-d&preset=dead).** With 40 ns, and 3 W asked for, distortion is 9.8% and only 2.2 W arrives. Pause near the top of the wave: the current no longer reverses, so the node waits for the upper switch, and the pulse is short.
2. **[Turn it down a little](#lab=class-d&preset=dead&peak=4).** At 4 V peak, the current reverses in every cycle, and the distortion is gone. The curve has a cliff between the two.
3. **[Turn it up instead](#lab=class-d&preset=dead&peak=40).** At full power the same error is only 1.7%, because the signal is larger.
4. **[Switch faster](#lab=class-d&preset=dead&fsw=800).** Distortion rises to 15%. The lost slice is the same, but it is lost twice as often, and the ripple current that hides it is halved. At [200 kHz](#lab=class-d&preset=dead&fsw=200) it is gone, but 1.6 V of switching is left in the output.
5. **[Pump the supply](#lab=class-d&preset=pump).** A 20 Hz tone lifts 1,000 µF rails from 45 V to 59 V. The direction label shows why: with current going out, the lower switch sends it *back* into the negative rail. Without feedback the moving rails also distort the bass, by 5%.
6. **[Fit larger reservoirs](#lab=class-d&preset=pump&res=3).** With 10,000 µF, the rise is 1.4 V. At [100 Hz](#lab=class-d&preset=pump&f0=100), even 1,000 µF rises by less than 3 V. **The fault needs deep bass to appear.**

**The lesson:** dead time does its worst at a few watts, and pumping does its worst at 20 Hz. A test with a loud 1 kHz tone misses both.

## Experimental Validation

Nothing has been measured yet. On a working amplifier:

1. **Rails with a 20 Hz tone**, at a quarter to half power, compared with silence. A half bridge should show pumping.
2. **Switching node** on an oscilloscope, at idle and with load. Look at the overshoot and at how the edges change with current.
3. **Distortion against power** at 1 kHz, through a 20 kHz low-pass filter. Look for a rise just above the level where the current stops reversing.
4. **Frequency against output**, if the modulator is self-oscillating.

> **Hazard:** The switching node carries the full supply voltage with edges of a few nanoseconds. Keep the probe's ground on the amplifier's ground, using a short spring clip. Never clip it to the switching node or to the upper gate circuit. The upper gate can be seen only with a differential probe rated for the voltage and speed.

> **Hazard:** In a full bridge, neither loudspeaker terminal is ground. A grounded probe clip on either one shorts the output stage.

## Failure Modes

| Symptom | Likely cause, and why | What to measure |
|---------|-----------------------|-----------------|
| Shuts down on deep bass only | Pumping trips the overvoltage protection; dried reservoirs make it worse | Both rails with a 20 Hz tone; reservoir capacitance |
| Upper switch fails repeatedly | Weak bootstrap: a dried capacitor or bad diode leaves the gate half driven | Bootstrap voltage with a differential probe; the parts |
| New MOSFETs fail at first power | Damaged driver or open gate resistor | Gate resistors, and driver outputs with the high-voltage rails off |
| Runs hot at idle | Overlap, wrong MOSFET type, or saturating inductor | Supply current at idle; gate timing |
| Distorts at moderate level, clean when quiet | Dead time too long, or feedback lost | Distortion against power; feedback parts |
| Trips on peaks into low impedance | Inductor saturating, or the current limit working correctly | Inductor current; load impedance |
| Dull or harsh treble in one channel | Filter capacitor open or drifted | Capacitor out of circuit; response into 8 Ω |
| Retries about every second | Overcurrent or DC protection | Resistance from the node to each rail, power off |

A symptom suggests where to measure. It is not a diagnosis.

### Replacing Parts

1. **Replace the MOSFETs as a pair, with the driver and gate resistors**, after one has shorted.
2. **Match gate charge as well as voltage and on-resistance.** A "stronger" MOSFET with twice the charge switches at half the speed, and can use up the dead time.
3. **Match the inductor's saturation current**, not only its inductance. Its core material matters too.
4. **Use film capacitors in the filter.** Many ceramic types lose capacitance as voltage rises: 20% to 80%, by Texas Instruments' figures. That moves the filter with the music.
5. **Put supply capacitors back in exactly the same place**, with the shortest leads.
6. **Apply first power through a current limit**, at reduced voltage if the driver allows it. Many drivers refuse to start at low voltage, which is not a fault.

*Continues in [Protection Circuits]({{< relref "protection-circuits" >}}) and [PCB Design]({{< relref "pcb-design" >}}).*

## References

- Jun Honda and Jonathan Adams, [*Class D Audio Amplifier Basics*](https://catedra.ing.unlp.edu.ar/electrotecnia/electronicos2/download/Notas/an-1071.pdf), application note AN-1071, International Rectifier (now Infineon), 2005, on dead time and pumping; copy hosted by the Universidad Nacional de La Plata
- Jun Honda, Xiao-chang Cheng, and Wenduo Liu, [*IRS2092(S) Functional Description*](https://www.infineon.com/dgdl/an-1138.pdf?fileId=5546d462533600a401535597a4e00f7e), application note AN-1138, on self-oscillation, gate charge, and effective dead time
- Texas Instruments, [*LC Filter Design*](https://www.ti.com/lit/an/slaa701a/slaa701a.pdf), SLAA701, on modulation schemes, inductors, and capacitors
- Texas Instruments, [*Fundamentals of MOSFET and IGBT Gate Driver Circuits*](https://www.ti.com/lit/ml/slua618a/slua618a.pdf), SLUA618, on gate charge and bootstrap supplies
- Texas Instruments, [TPA3255 datasheet](https://www.ti.com/lit/ds/symlink/tpa3255.pdf)
- Further reading, not yet reviewed for this page: Bob Cordell, *Designing Audio Power Amplifiers*, on Class D

---
title: "PCB Design"
weight: 30
---
{{< katex >}}{{< /katex >}}

# PCB Design

An architect's plan says which rooms exist. It does not say how thick the walls are, or whether the nursery shares one with the drum room. A schematic is the same. It lists the connections and leaves out the neighbors.

A circuit board adds parts that nobody drew: a small resistor in every trace, an inductor in every loop, and a capacitor between every pair of neighbors. **Good layout is choosing where those hidden parts go.**

The running example delivers 100 W into 8 Ω from ±45 V rails, with peaks of 5 A. *Calculated* values come from `tools/pcb/`, for ordinary 1 oz copper, which is 35 µm thick. *Published* values come from application notes and service manuals. Nothing here has been measured.

## Three Hidden Parts

### Resistance

| Trace, 100 mm long | Resistance | Drop at 5 A |
|--------------------|------------|-------------|
| 1 mm wide | 49 mΩ | 250 mV |
| 2 mm | 25 mΩ | 120 mV |
| 5 mm | 10 mΩ | 49 mV |
| 10 mm | 5 mΩ | 25 mV |

Warm copper is worse: 40 °C hotter adds about 16%.

### Inductance

Current always travels in a loop, out and back. **The inductance belongs to the loop, not to the trace.** Here is one 50 mm connection with its return in four places:

| Where the return runs | Loop inductance | Spike when 6 A switches in 10 ns |
|-----------------------|-----------------|----------------------------------|
| A trace 30 mm away | 84 nH | 50 V |
| A trace 3 mm away | 38 nH | 23 V |
| A copper plane on the other side of the board, 1.5 mm below | 18 nH | 11 V |
| A plane on an inner layer, 0.2 mm below | 5 nH | 3 V |

The trace is the same in every row. Only its partner moved. The last column matters to Class D. In a linear amplifier the same inductance weakens the decoupling, and picks up or spreads the [half-wave currents]({{< relref "grounding-and-signal-integrity" >}}) of the output stage.

### Capacitance

Two neighboring traces may have around 1 pF between them (*assumed*). Where it lands decides whether it matters:

| 1 pF placed here | Effect |
|------------------|--------|
| Across the loudspeaker output | None |
| Beside an 89 pF compensation capacitor | About 1% change |
| Beside a 12 pF one, like the Onkyo's | About 8% change |
| From the output to an input fed through 10 kΩ | **Returns a signal as large as the input itself near 560 kHz.** Oscillation is likely |

The input is the most dangerous place, because everything after it multiplies the error. A volume control at mid-position is just such a source.

## How Wide Is Wide Enough?

There are two questions. The first is heat:

{{< circuit caption="Calculated from the IPC-2221 curve fit: temperature rise of a single outer trace in still air, 1 oz copper. Currents are RMS." >}}
<svg viewBox="0 0 600 305" width="600" role="img" aria-label="Calculated temperature rise of a circuit-board trace against its width, for three RMS currents" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<text x="60" y="18" text-anchor="start" fill="currentColor" stroke="none">Temperature rise, °C</text>
<path d="M60 250.0H560" opacity="0.25"/>
<text x="54" y="254" text-anchor="end" fill="currentColor" stroke="none">0</text>
<path d="M60 213.3H560" opacity="0.25"/>
<text x="54" y="217.3" text-anchor="end" fill="currentColor" stroke="none">10</text>
<path d="M60 176.7H560" opacity="0.25"/>
<text x="54" y="180.7" text-anchor="end" fill="currentColor" stroke="none">20</text>
<path d="M60 140.0H560" opacity="0.25"/>
<text x="54" y="144" text-anchor="end" fill="currentColor" stroke="none">30</text>
<path d="M60 103.3H560" opacity="0.25"/>
<text x="54" y="107.3" text-anchor="end" fill="currentColor" stroke="none">40</text>
<path d="M60 66.7H560" opacity="0.25"/>
<text x="54" y="70.7" text-anchor="end" fill="currentColor" stroke="none">50</text>
<path d="M60 30.0H560" opacity="0.25"/>
<text x="54" y="34" text-anchor="end" fill="currentColor" stroke="none">60</text>
<text x="60" y="268" text-anchor="middle" fill="currentColor" stroke="none">0 mm</text>
<text x="160" y="268" text-anchor="middle" fill="currentColor" stroke="none">2 mm</text>
<text x="260" y="268" text-anchor="middle" fill="currentColor" stroke="none">4 mm</text>
<text x="360" y="268" text-anchor="middle" fill="currentColor" stroke="none">6 mm</text>
<text x="460" y="268" text-anchor="middle" fill="currentColor" stroke="none">8 mm</text>
<text x="560" y="268" text-anchor="middle" fill="currentColor" stroke="none">10 mm</text>
<polyline points="80.0,66.5 82.5,98.8 85.0,122.9 87.5,141.4 90.0,155.9 92.5,167.5 95.0,177.0 97.5,184.9 100.0,191.4 102.5,197.0 105.0,201.8 107.5,205.9 110.0,209.4 112.5,212.6 115.0,215.3 117.5,217.8 120.0,220.0 122.5,221.9 125.0,223.7 127.5,225.3 130.0,226.7 132.5,228.0 135.0,229.2 137.5,230.3 140.0,231.3 142.5,232.2 145.0,233.1 147.5,233.9 150.0,234.6 152.5,235.3 155.0,235.9 157.5,236.5 160.0,237.1 162.5,237.6 165.0,238.1 167.5,238.5 170.0,238.9 172.5,239.3 175.0,239.7 177.5,240.1 180.0,240.4 182.5,240.7 185.0,241.0 187.5,241.3 190.0,241.6 192.5,241.9 195.0,242.1 197.5,242.3 200.0,242.6 202.5,242.8 205.0,243.0 207.5,243.2 210.0,243.4 212.5,243.5 215.0,243.7 217.5,243.9 220.0,244.0 222.5,244.2 225.0,244.3 227.5,244.5 230.0,244.6 232.5,244.7 235.0,244.9 237.5,245.0 240.0,245.1 242.5,245.2 245.0,245.3 247.5,245.4 250.0,245.5 252.5,245.6 255.0,245.7 257.5,245.8 260.0,245.9 262.5,246.0 265.0,246.0 267.5,246.1 270.0,246.2 272.5,246.3 275.0,246.3 277.5,246.4 280.0,246.5 282.5,246.5 285.0,246.6 287.5,246.7 290.0,246.7 292.5,246.8 295.0,246.8 297.5,246.9 300.0,246.9 302.5,247.0 305.0,247.0 307.5,247.1 310.0,247.1 312.5,247.2 315.0,247.2 317.5,247.3 320.0,247.3 322.5,247.4 325.0,247.4 327.5,247.4 330.0,247.5 332.5,247.5 335.0,247.6 337.5,247.6 340.0,247.6 342.5,247.7 345.0,247.7 347.5,247.7 350.0,247.8 352.5,247.8 355.0,247.8 357.5,247.9 360.0,247.9 362.5,247.9 365.0,247.9 367.5,248.0 370.0,248.0 372.5,248.0 375.0,248.0 377.5,248.1 380.0,248.1 382.5,248.1 385.0,248.1 387.5,248.2 390.0,248.2 392.5,248.2 395.0,248.2 397.5,248.3 400.0,248.3 402.5,248.3 405.0,248.3 407.5,248.3 410.0,248.4 412.5,248.4 415.0,248.4 417.5,248.4 420.0,248.4 422.5,248.4 425.0,248.5 427.5,248.5 430.0,248.5 432.5,248.5 435.0,248.5 437.5,248.5 440.0,248.6 442.5,248.6 445.0,248.6 447.5,248.6 450.0,248.6 452.5,248.6 455.0,248.7 457.5,248.7 460.0,248.7 462.5,248.7 465.0,248.7 467.5,248.7 470.0,248.7 472.5,248.7 475.0,248.8 477.5,248.8 480.0,248.8 482.5,248.8 485.0,248.8 487.5,248.8 490.0,248.8 492.5,248.8 495.0,248.9 497.5,248.9 500.0,248.9 502.5,248.9 505.0,248.9 507.5,248.9 510.0,248.9 512.5,248.9 515.0,248.9 517.5,248.9 520.0,249.0 522.5,249.0 525.0,249.0 527.5,249.0 530.0,249.0 532.5,249.0 535.0,249.0 537.5,249.0 540.0,249.0 542.5,249.0 545.0,249.0 547.5,249.0 550.0,249.1 552.5,249.1 555.0,249.1 557.5,249.1 560.0,249.1" stroke="#16a34a" stroke-width="2"/>
<text x="60" y="292" text-anchor="start" fill="#16a34a" stroke="none">2.5 A: one supply rail</text>
<polyline points="90.0,42.6 92.5,68.2 95.0,89.1 97.5,106.4 100.0,120.9 102.5,133.1 105.0,143.6 107.5,152.7 110.0,160.6 112.5,167.5 115.0,173.6 117.5,179.0 120.0,183.8 122.5,188.1 125.0,192.0 127.5,195.5 130.0,198.6 132.5,201.5 135.0,204.2 137.5,206.6 140.0,208.8 142.5,210.8 145.0,212.7 147.5,214.4 150.0,216.1 152.5,217.6 155.0,219.0 157.5,220.3 160.0,221.5 162.5,222.6 165.0,223.7 167.5,224.7 170.0,225.6 172.5,226.5 175.0,227.3 177.5,228.1 180.0,228.9 182.5,229.6 185.0,230.2 187.5,230.9 190.0,231.5 192.5,232.1 195.0,232.6 197.5,233.1 200.0,233.6 202.5,234.1 205.0,234.5 207.5,235.0 210.0,235.4 212.5,235.8 215.0,236.1 217.5,236.5 220.0,236.8 222.5,237.2 225.0,237.5 227.5,237.8 230.0,238.1 232.5,238.4 235.0,238.7 237.5,238.9 240.0,239.2 242.5,239.4 245.0,239.6 247.5,239.9 250.0,240.1 252.5,240.3 255.0,240.5 257.5,240.7 260.0,240.9 262.5,241.1 265.0,241.3 267.5,241.4 270.0,241.6 272.5,241.8 275.0,241.9 277.5,242.1 280.0,242.2 282.5,242.4 285.0,242.5 287.5,242.6 290.0,242.8 292.5,242.9 295.0,243.0 297.5,243.1 300.0,243.3 302.5,243.4 305.0,243.5 307.5,243.6 310.0,243.7 312.5,243.8 315.0,243.9 317.5,244.0 320.0,244.1 322.5,244.2 325.0,244.3 327.5,244.4 330.0,244.4 332.5,244.5 335.0,244.6 337.5,244.7 340.0,244.8 342.5,244.8 345.0,244.9 347.5,245.0 350.0,245.1 352.5,245.1 355.0,245.2 357.5,245.3 360.0,245.3 362.5,245.4 365.0,245.5 367.5,245.5 370.0,245.6 372.5,245.6 375.0,245.7 377.5,245.7 380.0,245.8 382.5,245.9 385.0,245.9 387.5,246.0 390.0,246.0 392.5,246.1 395.0,246.1 397.5,246.2 400.0,246.2 402.5,246.2 405.0,246.3 407.5,246.3 410.0,246.4 412.5,246.4 415.0,246.5 417.5,246.5 420.0,246.5 422.5,246.6 425.0,246.6 427.5,246.7 430.0,246.7 432.5,246.7 435.0,246.8 437.5,246.8 440.0,246.8 442.5,246.9 445.0,246.9 447.5,246.9 450.0,247.0 452.5,247.0 455.0,247.0 457.5,247.1 460.0,247.1 462.5,247.1 465.0,247.2 467.5,247.2 470.0,247.2 472.5,247.2 475.0,247.3 477.5,247.3 480.0,247.3 482.5,247.3 485.0,247.4 487.5,247.4 490.0,247.4 492.5,247.4 495.0,247.5 497.5,247.5 500.0,247.5 502.5,247.5 505.0,247.6 507.5,247.6 510.0,247.6 512.5,247.6 515.0,247.6 517.5,247.7 520.0,247.7 522.5,247.7 525.0,247.7 527.5,247.8 530.0,247.8 532.5,247.8 535.0,247.8 537.5,247.8 540.0,247.8 542.5,247.9 545.0,247.9 547.5,247.9 550.0,247.9 552.5,247.9 555.0,248.0 557.5,248.0 560.0,248.0" stroke="#2563eb" stroke-width="2"/>
<text x="215" y="292" text-anchor="start" fill="#2563eb" stroke="none">3.5 A: loudspeaker, 8 Ω</text>
<polyline points="107.5,36.7 110.0,54.0 112.5,69.2 115.0,82.5 117.5,94.3 120.0,104.9 122.5,114.3 125.0,122.8 127.5,130.5 130.0,137.4 132.5,143.8 135.0,149.5 137.5,154.8 140.0,159.7 142.5,164.1 145.0,168.3 147.5,172.1 150.0,175.6 152.5,178.9 155.0,181.9 157.5,184.8 160.0,187.5 162.5,189.9 165.0,192.3 167.5,194.5 170.0,196.5 172.5,198.5 175.0,200.3 177.5,202.1 180.0,203.7 182.5,205.2 185.0,206.7 187.5,208.1 190.0,209.4 192.5,210.7 195.0,211.9 197.5,213.0 200.0,214.1 202.5,215.1 205.0,216.1 207.5,217.0 210.0,217.9 212.5,218.8 215.0,219.6 217.5,220.4 220.0,221.2 222.5,221.9 225.0,222.6 227.5,223.3 230.0,223.9 232.5,224.5 235.0,225.1 237.5,225.7 240.0,226.3 242.5,226.8 245.0,227.3 247.5,227.8 250.0,228.3 252.5,228.7 255.0,229.2 257.5,229.6 260.0,230.0 262.5,230.4 265.0,230.8 267.5,231.2 270.0,231.6 272.5,231.9 275.0,232.3 277.5,232.6 280.0,232.9 282.5,233.3 285.0,233.6 287.5,233.9 290.0,234.1 292.5,234.4 295.0,234.7 297.5,235.0 300.0,235.2 302.5,235.5 305.0,235.7 307.5,235.9 310.0,236.2 312.5,236.4 315.0,236.6 317.5,236.8 320.0,237.0 322.5,237.2 325.0,237.4 327.5,237.6 330.0,237.8 332.5,238.0 335.0,238.2 337.5,238.4 340.0,238.5 342.5,238.7 345.0,238.9 347.5,239.0 350.0,239.2 352.5,239.3 355.0,239.5 357.5,239.6 360.0,239.8 362.5,239.9 365.0,240.0 367.5,240.2 370.0,240.3 372.5,240.4 375.0,240.6 377.5,240.7 380.0,240.8 382.5,240.9 385.0,241.0 387.5,241.1 390.0,241.3 392.5,241.4 395.0,241.5 397.5,241.6 400.0,241.7 402.5,241.8 405.0,241.9 407.5,242.0 410.0,242.1 412.5,242.2 415.0,242.2 417.5,242.3 420.0,242.4 422.5,242.5 425.0,242.6 427.5,242.7 430.0,242.8 432.5,242.8 435.0,242.9 437.5,243.0 440.0,243.1 442.5,243.1 445.0,243.2 447.5,243.3 450.0,243.4 452.5,243.4 455.0,243.5 457.5,243.6 460.0,243.6 462.5,243.7 465.0,243.8 467.5,243.8 470.0,243.9 472.5,243.9 475.0,244.0 477.5,244.1 480.0,244.1 482.5,244.2 485.0,244.2 487.5,244.3 490.0,244.3 492.5,244.4 495.0,244.5 497.5,244.5 500.0,244.6 502.5,244.6 505.0,244.7 507.5,244.7 510.0,244.8 512.5,244.8 515.0,244.8 517.5,244.9 520.0,244.9 522.5,245.0 525.0,245.0 527.5,245.1 530.0,245.1 532.5,245.2 535.0,245.2 537.5,245.2 540.0,245.3 542.5,245.3 545.0,245.4 547.5,245.4 550.0,245.4 552.5,245.5 555.0,245.5 557.5,245.6 560.0,245.6" stroke="#dc2626" stroke-width="2"/>
<text x="385" y="292" text-anchor="start" fill="#dc2626" stroke="none">5 A: loudspeaker, 4 Ω</text>
</svg>
{{< /circuit >}}

For a 10 °C rise, the loudspeaker current of the example needs only 1.7 mm. The formula comes from an old and general standard, and a newer one, IPC-2152, replaces it with charts. Either is good enough to avoid a burned trace.

The second question is voltage drop, and it is the stricter one. A 2 mm trace stays cool while dropping 120 mV in 100 mm. **In an amplifier, heat sets the minimum width. Accuracy sets the real one.**

| Path | Sensible approach |
|------|-------------------|
| Rails, output, and loudspeaker return | As wide as space allows, as poured areas |
| Rectifier to reservoirs | The same, and as short as possible; pulses here reach 7 A |
| Emitter resistors | Equal lengths and widths for every parallel device |
| Input, feedback, and bias | Thin is fine; short and well placed matters more |

Unequal traces upset the sharing between parallel transistors. Next to 0.22 Ω, 10 mm of extra 2 mm trace is about 1%. A carelessly long one is 10%.

Holes that carry current between layers need company. A Texas Instruments note suggests one ordinary via for each 200 mA (*published*). That is cautious, but the lesson holds: a wide pour joined through one via is a narrow trace.

## Placement First

Most of the result is decided before a single trace is drawn.

{{< circuit caption="A floor plan for one channel. The signal crosses the board once, from quiet to loud." >}}
<svg viewBox="0 0 660 290" width="660" role="img" aria-label="Board floor plan: input stage at left, then voltage stage, drivers, output devices along the heatsink edge, output coil and loudspeaker terminal at right, supply entering at the right, feedback line returning to the input" fill="none" stroke="currentColor" stroke-width="1.5" font-family="Helvetica,Arial,sans-serif" font-size="12">
<rect x="70" y="50" width="520" height="200" rx="6"/>
<path d="M330 34H590V50H330Z" fill="currentColor" fill-opacity="0.15"/>
<g stroke="#2563eb"><rect x="90" y="110" width="90" height="60"/><rect x="205" y="110" width="90" height="60"/></g>
<g stroke="#dc2626"><rect x="320" y="110" width="80" height="60"/><rect x="340" y="60" width="240" height="32"/><rect x="425" y="110" width="65" height="60"/><rect x="510" y="110" width="66" height="60"/></g>
<path d="M30 140H90M180 140H205M295 140H320M400 140H425M490 140H510M576 140H630"/>
<path d="M360 110V92M457 92V110"/>
<path d="M457 170V215H135V170" stroke="#16a34a" stroke-width="2"/>
<path d="M630 75H580M500 250V268" />
<g fill="currentColor" stroke="none" text-anchor="middle"><text x="460" y="27">Heatsink edge</text><text x="135" y="137">Input stage</text><text x="135" y="153">(quiet)</text><text x="250" y="137">Voltage</text><text x="250" y="153">stage</text><text x="360" y="137">Bias and</text><text x="360" y="153">drivers</text><text x="460" y="81">Output devices</text><text x="457" y="137">Emitter</text><text x="457" y="153">resistors</text><text x="543" y="137">Output</text><text x="543" y="153">coil, Zobel</text></g>
<g fill="currentColor" stroke="none"><text x="25" y="130">Input</text><text x="600" y="130">Speaker</text><text x="600" y="66">Rails</text><text x="430" y="283">Power ground to the star</text></g>
<g fill="#16a34a" stroke="none"><text x="205" y="208">Feedback, from the output point</text></g>
</svg>
{{< /circuit >}}

1. **Output devices** go on the heatsink edge. That fixes everything else.
2. **Emitter resistors and drivers** go close behind them.
3. **The bias sensor** goes where the heat is, on [the heatsink or a device]({{< relref "bias-networks" >}}).
4. **The input stage** goes as far as possible from the output, the output coil, the rectifier, and the transformer.
5. **The voltage stage** goes between.
6. **Electrolytic capacitors** stay away from hot parts. Ten degrees cooler roughly doubles their life.

### Four Places That Repay Care

**The input pair.** The two transistors must share one temperature, or the output offset drifts. They sit touching, away from anything warm, with a symmetrical pattern around them.

**The compensation capacitor.** It belongs right at the pins of the [voltage amplification stage]({{< relref "voltage-amplification-stage" >}}). Its traces carry the most sensitive high-frequency signal on the board.

**The feedback resistors.** Both sit at the *input* end, next to the transistor they feed. The long line to the output is then the low-impedance end, which hardly notices interference. Reversed, a long trace hangs on the amplifier's sensitive inverting input.

**The takeoff point.** The feedback line touches the output copper at exactly one spot: where the halves of the output stage have [already joined]({{< relref "feedback-networks" >}}), and before the coil. On a pour this needs deliberate drawing. A design program sees the whole pour as one net, and will happily connect to the nearest corner.

## Rails and Decoupling

The positive and negative rails each carry half of the wave. **Side by side, or one above the other, their fields largely cancel.** Down opposite edges of the board, they enclose everything between them.

Decoupling comes in three sizes, each for a different distance:

| Part | Where | Job |
|------|-------|-----|
| Film or ceramic, 100 nF | Within about 10 mm of each output device | Keeps the followers from oscillating |
| Electrolytic, 100–1000 µF | On the same board, near the output stage | Supplies current that the wiring is too slow to deliver |
| Reservoir, 10,000 µF | At the rectifier | Stores energy between charging pulses |

Distance spoils the small one first. With 20 mm of trace, 100 nF turns into an inductor above about 4 MHz. With 100 mm, it does so at 1.6 MHz.

Its ground end matters just as much, for the reason given in *Grounding and Signal Integrity*: it must not return through the input's ground.

## One Side, Two Sides, or a Plane?

| Board | Suits | Limits |
|-------|-------|--------|
| Single-sided | Linear amplifiers; most older consumer products | Wire links; loops are large unless drawn with care |
| Two-sided | A modern linear amplifier | Holes must share the current between sides |
| Four layers | Class D | Cost; thin inner copper |

**A ground plane is not a star.** Under a linear power amplifier, one solid plane shared by the input and the loudspeaker return can put load current beneath the input. A plane works when the large currents have been kept out of that region by placement, or when it is reserved for the quiet circuits.

**A gap undoes a plane.** A signal trace that crosses a slot in the plane forces its return current to go around. The loop grows, and so does everything it picks up. Texas Instruments ranks an uncut plane best (*published*).

### Class D

[Class D Subsystems]({{< relref "class-d-subsystems" >}}) showed why its layout decides success. The priorities are different:

1. **The supply loop comes first:** bypass capacitor, upper switch, lower switch, and back. It should be as small as the parts allow, over a close plane.
2. **The switching node** should be large enough for its current, and no larger. It is a transmitting antenna.
3. **Each gate and its return** run together.
4. **The output filter** sits next to the switches, with the feedback line routed away from it.

Two makers seem to disagree about ground. Texas Instruments asks for an unbroken plane under its TPA3255, which holds driver and switches in one package. Infineon says its IRS2092, which drives separate MOSFETs, "does not accept single ground", and gives each section its own plane (*both published*). Each is right for its own chip. **The maker's example layout is part of the datasheet, and the safest start is to copy it.**

## Distance for Safety

Voltage can cross a board in two ways. **Clearance** is the shortest distance through air. **Creepage** is the shortest path along a surface, where dust and moisture help the current along.

IEC 60664-1, as quoted by Texas Instruments, gives these creepage distances for ordinary board material indoors (*published*):

| Working voltage | Basic insulation | Reinforced |
|-----------------|------------------|------------|
| 63 V RMS | 1.25 mm | 2.5 mm |
| 250 V RMS | 2.8 mm (*interpolated*) | 5.6 mm (*interpolated*) |
| 400 V RMS | 4.0 mm | 8.0 mm |

Reinforced insulation is what separates mains from anything that can be touched. The product's own safety standard has the last word, and may ask for more. A slot cut through the board lengthens the creepage path, since the surface then goes around it.

> **Hazard:** Mains traces do not belong on an amplifier board built at home. Fuse, switch, and transformer primary are safer as insulated wiring in their own corner of the chassis. A layout error on the output side costs transistors. On the mains side it can kill.

## In the Three Amplifiers

The service manuals show some of the boards. These observations are read from those drawings (*published*), and the reasons are *inferred*.

**The Marantz** gives each channel its own board, P700. The input connector is at the lower left, and the emitter resistor block and its four connectors are at the right. The two input transistors, H701 and H702, are drawn back to back, touching. The drivers, H713 and H714, sit at the far end from them. It is much like the floor plan above, from the 1970s.

**The Onkyo** puts the input selector and both power amplifiers on one board, with the supply on another. The available copy of its manual lists a board drawing but does not contain it.

**The Carver** shows its copper, and it rewards study:

- **The power board** uses broad pours between rectifiers, reservoirs, and switching transistors, and narrow traces for control.
- **Its mains circuits** keep to one corner, with bare board around them. The optocoupler sits across the gap, with one side of the package on each side.
- **The amplifier board** places the inputs at one edge, the op-amp just behind them, and the output transistors along the two long edges. The channels are roughly mirror images.
- **Many wire links** hop over traces, which suggests single-sided copper.

## Before Ordering, and Before Power

### Checking a Layout

1. **Color the high-current loops** on a printout: each rail to load to ground and back. Are they small? Does the input lie inside one?
2. **Trace every ground return** by finger to the star.
3. **Find the takeoff point** and check that no load current flows past it.
4. **Check pinouts against the real parts.** Many transistors in the same package have different pin orders, and complementary pairs are sometimes mirrored.
5. **Print at full size** and place the real parts on the paper.
6. **Leave test points** for the rails, the output, ground, and each emitter resistor. Safe probing begins at layout.

### The First Board

1. **Inspect bare copper** against a light, for shorts and breaks.
2. **Measure from each rail to ground and to the output**, before and after fitting parts.
3. **Power up as in [Bring-Up and Troubleshooting]({{< relref "bring-up-and-troubleshooting" >}})**, with current limiting and no loudspeaker.

## Failure Modes

| Symptom | Likely cause, and why | What to measure |
|---------|-----------------------|-----------------|
| Oscillation in a new layout of a proven circuit | Output too near the input, or distant decoupling | Frequency; effect of moving the input wiring |
| Low distortion in simulation, high in reality | Takeoff point, or a shared ground | Distortion at 1 kHz and 10 kHz; drop along the output copper |
| One of several parallel transistors runs hotter | Unequal traces, or poor mounting | Voltage across each emitter resistor |
| Crackle, or a fault that follows tapping or warmth | A cracked joint under a heavy or hot part | Look with a magnifier; resistance across the joint |
| Brown board and lifted copper | Years of heat from a resistor mounted flat | That resistor's value and its voltage |
| Slow offset drift | An input pair at two temperatures, or residue on the board | Offset while warming; again after cleaning |
| Class D switches fail at high power | Ringing from a large supply loop | Switching node, with the shortest possible probe ground |

A symptom suggests where to measure. It is not a diagnosis.

### Repairing Old Boards

- **Old copper lifts easily.** Moderate heat for a short time is kinder than a long struggle. Cutting a dead part's leads first helps.
- **A broken trace is repaired with wire** soldered from pad to pad, on the *same route*. A shortcut can change a ground path.
- **Resistors that run hot** go back raised off the board, so that air passes beneath.
- **Vents need room.** Carver's bulletin M-500t-1 asks for two reservoirs to be spaced off the board, because they vent from the bottom.
- **Old glue around capacitors** can turn conductive or corrosive. Brown, brittle glue is worth removing.

> **Hazard:** Reservoirs hold their charge after the plug is out, and a board lifted for repair exposes every one of their pins. They are discharged and measured first.

*Continues in [Electromagnetic Compatibility]({{< relref "electromagnetic-compatibility" >}}).*

## Sources

- Texas Instruments, [*Layout Guidelines for Switching Power Supplies*](https://www.ti.com/lit/an/snva021c/snva021c.pdf), AN-1149, on trace width, vias, and planes
- Texas Instruments, [*PCB Design Guidelines for Reduced EMI*](https://www.ti.com/lit/an/szza009/szza009.pdf), SZZA009, on gaps in a plane
- Texas Instruments, [*Demystifying Clearance and Creepage Distance*](https://www.ti.com/lit/ml/slup421/slup421.pdf), SLUP421, quoting IEC 60664-1; the standard itself was not read
- Texas Instruments, [TPA3255 datasheet](https://www.ti.com/lit/ds/symlink/tpa3255.pdf), section 12
- Infineon, [*IRS2092(S) Functional Description*](https://www.infineon.com/dgdl/an-1138.pdf?fileId=5546d462533600a401535597a4e00f7e), AN-1138
- Altium, [*IPC-2221 Calculator for PCB Trace Current and Heating*](https://resources.altium.com/p/ipc-2221-calculator-pcb-trace-current-and-heating), for the formula; the standard itself was not read
- *Carver M-500t Service Manual*, pages 4 to 6, and bulletin M-500t-1; *Marantz Model 2275 Service Manual*, Figure 13; *Onkyo Service Manual, Model A-8170*, parts list
- `ee-notebook`, *PCB Layout & Physical Integration*

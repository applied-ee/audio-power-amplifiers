---
title: "Driver Stage"
weight: 70
---
{{< katex >}}{{< /katex >}}

# Driver Stage

A tugboat brings a large ship into its berth. Everyone notices the pushing. The harder job is stopping it: a ship that has started to move keeps moving, and the tug must be able to pull as well as push.

A driver transistor does the same for an output device. It pushes current into the base to turn the device on, and that part is easy. Then it has to pull the charge back out in time for the other half to take over. Many drivers can only push.

*Calculated* values come from `tools/driver/`, an idealized script. *Published* values come from datasheets, service manuals, and articles. Nothing here has been measured.

## The Engineering Problem

The [VAS]({{< relref "voltage-amplification-stage" >}}) has the full output voltage but only a few milliamps. The [output stage]({{< relref "output-stage" >}}) needs far more. In the running example, the driver stage must:

- **Supply base current** — about 58 mA at the 5 A peak, or 100 mA if the output device only meets its guaranteed gain
- **Ask for almost nothing**, because whatever it takes from the VAS becomes distortion
- **Remove base current too**, so that each output device turns off on time
- **Withstand the full supply**, 90 V between the rails, while carrying real current
- **Remain stable** when wrapped tightly around a much larger transistor

## Theory of Operation

### Multiplying Current

Each emitter follower passes the voltage on almost unchanged, and divides the current demand by its own gain:

{{< graphviz >}}
digraph chain {
  bgcolor="transparent";
  rankdir=RL;
  node [shape=box, style="rounded,filled", fillcolor="#ffffff", color="#2563eb", fontcolor="#1e293b", fontname="Helvetica,Arial,sans-serif", fontsize=12, margin="0.18,0.08"];
  edge [color="#2563eb", fontcolor="#1e293b", fontname="Helvetica,Arial,sans-serif", fontsize=11, arrowsize=0.7];

  "Loudspeaker" -> "Output device\ngain 86" [label=" 5 A "];
  "Output device\ngain 86" -> "Driver\ngain 100" [label=" 58 mA "];
  "Driver\ngain 100" -> "VAS" [label=" 0.58 mA "];
}
{{< /graphviz >}}

The arrows show the demand, which travels from the loudspeaker backward.

### Why the Demand Is Not Clean

If the gains were constant, the demand would be a scaled copy of the output and would do no harm. An output transistor's gain falls at high current, though. At 10 A into 4 Ω it is 57, not 86, so the driver supplies three times the current for twice the output.

Self traces the extra distortion of bipolar amplifiers into low impedances to this effect. In *simulation*, it disappears if the output bases are fed from a perfect voltage source. The cause is in the output devices, but **the damage is done in the drivers**, which cannot hold the voltage steady against an uneven load.

### Turning Off

A conducting transistor stores charge in its base region. Until that charge is gone, it keeps conducting, whatever its base voltage says. At low frequency there is plenty of time. At high frequency there is not:

{{< circuit caption="Calculated for the running example into 8 Ω, with a 20 MHz output device. Below zero, the driver has to pull." >}}
<svg viewBox="0 0 600 262" width="600" role="img" aria-label="Base current through a half cycle: at 1 kilohertz always positive, at 20 kilohertz it must become negative before the end" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M60 40V227M185 40V227M310 40V227M435 40V227M560 40V227M60 227H560M60 200H560M60 147H560M60 93H560M60 40H560" stroke-width="0.8" opacity="0.25"/>
<path d="M62.5 196.3L65.0 193.9L67.5 191.5L70.0 189.3L72.5 187.2L75.0 185.1L77.5 183.0L80.0 181.0L82.5 178.9L85.0 176.9L87.5 174.9L90.0 172.9L92.5 170.9L95.0 168.9L97.5 166.9L100.0 164.9L102.5 162.9L105.0 161.0L107.5 159.0L110.0 157.1L112.5 155.2L115.0 153.3L117.5 151.4L120.0 149.6L122.5 147.7L125.0 145.9L127.5 143.9L130.0 141.8L132.5 139.7L135.0 137.7L137.5 135.6L140.0 133.6L142.5 131.6L145.0 129.6L147.5 127.6L150.0 125.7L152.5 123.7L155.0 121.8L157.5 119.9L160.0 118.0L162.5 116.1L165.0 114.0L167.5 111.9L170.0 109.8L172.5 107.7L175.0 105.7L177.5 103.7L180.0 101.7L182.5 99.7L185.0 97.8L187.5 95.9L190.0 94.0L192.5 92.1L195.0 90.2L197.5 88.4L200.0 86.6L202.5 84.9L205.0 83.1L207.5 81.4L210.0 79.8L212.5 78.1L215.0 76.5L217.5 75.0L220.0 73.4L222.5 71.9L225.0 70.5L227.5 69.0L230.0 67.6L232.5 66.3L235.0 64.9L237.5 63.7L240.0 62.4L242.5 61.2L245.0 60.1L247.5 58.9L250.0 57.8L252.5 56.8L255.0 55.8L257.5 54.8L260.0 53.9L262.5 53.1L265.0 52.2L267.5 51.4L270.0 50.7L272.5 50.0L275.0 49.3L277.5 48.7L280.0 48.2L282.5 47.6L285.0 47.2L287.5 46.7L290.0 46.4L292.5 46.0L295.0 45.7L297.5 45.5L300.0 45.3L302.5 45.1L305.0 45.0L307.5 45.0L310.0 45.0L312.5 45.0L315.0 45.1L317.5 45.2L320.0 45.4L322.5 45.6L325.0 45.9L327.5 46.2L330.0 46.5L332.5 46.9L335.0 47.4L337.5 47.9L340.0 48.4L342.5 49.0L345.0 49.6L347.5 50.3L350.0 51.0L352.5 51.8L355.0 52.6L357.5 53.4L360.0 54.3L362.5 55.3L365.0 56.3L367.5 57.3L370.0 58.3L372.5 59.4L375.0 60.6L377.5 61.8L380.0 63.0L382.5 64.3L385.0 65.6L387.5 66.9L390.0 68.3L392.5 69.7L395.0 71.1L397.5 72.6L400.0 74.1L402.5 75.7L405.0 77.3L407.5 78.9L410.0 80.6L412.5 82.2L415.0 84.0L417.5 85.7L420.0 87.5L422.5 89.3L425.0 91.1L427.5 93.0L430.0 94.9L432.5 96.8L435.0 98.7L437.5 100.7L440.0 102.7L442.5 104.7L445.0 106.7L447.5 108.8L450.0 110.8L452.5 112.9L455.0 115.0L457.5 117.1L460.0 119.0L462.5 120.9L465.0 122.9L467.5 124.8L470.0 126.8L472.5 128.8L475.0 130.8L477.5 132.8L480.0 134.8L482.5 136.8L485.0 138.9L487.5 140.9L490.0 143.0L492.5 145.1L495.0 147.1L497.5 148.9L500.0 150.8L502.5 152.7L505.0 154.6L507.5 156.5L510.0 158.4L512.5 160.3L515.0 162.3L517.5 164.2L520.0 166.2L522.5 168.2L525.0 170.2L527.5 172.2L530.0 174.2L532.5 176.2L535.0 178.2L537.5 180.2L540.0 182.3L542.5 184.4L545.0 186.5L547.5 188.5L550.0 190.7L552.5 192.9L555.0 195.2L557.5 197.7" stroke="#2563eb" stroke-width="2.2"/>
<path d="M62.5 183.7L65.0 181.2L67.5 178.9L70.0 176.7L72.5 174.6L75.0 172.5L77.5 170.5L80.0 168.4L82.5 166.4L85.0 164.4L87.5 162.4L90.0 160.4L92.5 158.5L95.0 156.5L97.5 154.6L100.0 152.6L102.5 150.7L105.0 148.8L107.5 146.9L110.0 145.1L112.5 143.2L115.0 141.4L117.5 139.6L120.0 137.8L122.5 136.0L125.0 134.3L127.5 132.3L130.0 130.3L132.5 128.3L135.0 126.4L137.5 124.4L140.0 122.5L142.5 120.6L145.0 118.7L147.5 116.8L150.0 115.0L152.5 113.1L155.0 111.3L157.5 109.5L160.0 107.7L162.5 105.9L165.0 103.9L167.5 102.0L170.0 100.0L172.5 98.1L175.0 96.2L177.5 94.3L180.0 92.5L182.5 90.6L185.0 88.8L187.5 87.0L190.0 85.3L192.5 83.6L195.0 81.9L197.5 80.2L200.0 78.6L202.5 77.0L205.0 75.4L207.5 73.8L210.0 72.3L212.5 70.9L215.0 69.4L217.5 68.0L220.0 66.6L222.5 65.3L225.0 64.0L227.5 62.7L230.0 61.5L232.5 60.3L235.0 59.2L237.5 58.1L240.0 57.0L242.5 56.0L245.0 55.0L247.5 54.1L250.0 53.2L252.5 52.3L255.0 51.5L257.5 50.7L260.0 50.0L262.5 49.3L265.0 48.7L267.5 48.1L270.0 47.5L272.5 47.0L275.0 46.6L277.5 46.2L280.0 45.8L282.5 45.5L285.0 45.2L287.5 45.0L290.0 44.8L292.5 44.6L295.0 44.5L297.5 44.5L300.0 44.5L302.5 44.5L305.0 44.6L307.5 44.8L310.0 45.0L312.5 45.2L315.0 45.5L317.5 45.8L320.0 46.2L322.5 46.6L325.0 47.1L327.5 47.6L330.0 48.1L332.5 48.7L335.0 49.4L337.5 50.1L340.0 50.8L342.5 51.6L345.0 52.4L347.5 53.3L350.0 54.2L352.5 55.1L355.0 56.1L357.5 57.2L360.0 58.3L362.5 59.4L365.0 60.5L367.5 61.8L370.0 63.0L372.5 64.3L375.0 65.6L377.5 67.0L380.0 68.4L382.5 69.8L385.0 71.3L387.5 72.8L390.0 74.4L392.5 76.0L395.0 77.6L397.5 79.2L400.0 80.9L402.5 82.6L405.0 84.4L407.5 86.2L410.0 88.0L412.5 89.9L415.0 91.7L417.5 93.6L420.0 95.6L422.5 97.5L425.0 99.5L427.5 101.5L430.0 103.5L432.5 105.6L435.0 107.7L437.5 109.8L440.0 111.9L442.5 114.0L445.0 116.2L447.5 118.4L450.0 120.6L452.5 122.8L455.0 125.0L457.5 127.3L460.0 129.3L462.5 131.3L465.0 133.3L467.5 135.4L470.0 137.5L472.5 139.6L475.0 141.7L477.5 143.8L480.0 145.9L482.5 148.0L485.0 150.1L487.5 152.3L490.0 154.4L492.5 156.6L495.0 158.7L497.5 160.6L500.0 162.6L502.5 164.5L505.0 166.5L507.5 168.4L510.0 170.4L512.5 172.4L515.0 174.4L517.5 176.4L520.0 178.5L522.5 180.5L525.0 182.6L527.5 184.6L530.0 186.6L532.5 188.7L535.0 190.7L537.5 192.8L540.0 194.8L542.5 197.0L545.0 199.1L547.5 201.2L550.0 203.3L552.5 205.5L555.0 207.8L557.5 210.3" stroke="#dc2626" stroke-width="2.2"/>
<text x="52" y="204" text-anchor="end" fill="currentColor" stroke="none">0</text>
<text x="52" y="151" text-anchor="end" fill="currentColor" stroke="none">20 mA</text>
<text x="52" y="97" text-anchor="end" fill="currentColor" stroke="none">40 mA</text>
<text x="52" y="44" text-anchor="end" fill="currentColor" stroke="none">60 mA</text>
<text x="52" y="233" text-anchor="end" fill="currentColor" stroke="none">−10 mA</text>
<text x="60" y="24" text-anchor="start" fill="currentColor" stroke="none">Base current of the upper output device</text>
<text x="560" y="250" text-anchor="end" fill="currentColor" stroke="none">One half cycle</text>
<text x="70" y="60" text-anchor="start" fill="#2563eb" stroke="none">1 kHz</text>
<text x="70" y="78" text-anchor="start" fill="#dc2626" stroke="none">20 kHz</text>
</svg>
{{< /circuit >}}

At 20 kHz the base needs about 5 mA drawn *out* of it as the half cycle ends. A driver transistor is a follower, and it can only push. When it switches off, all that remains is the resistor beside it. **That resistor, not the transistor, turns the output device off.**

If it is too slow, both output devices conduct at once. Current flows from rail to rail without passing through the loudspeaker, and becomes heat.

## Mathematical Model

### Gain Through the Chain

$$I_{VAS} = \frac{I_{load}}{\beta_{out} \times \beta_{driver}}$$

| Load, at 40 V peak | Output device | Its base current | From the VAS, driver gain 100 | With a third stage of 100 |
|--------------------|---------------|------------------|--------------------------------|---------------------------|
| 8 Ω, 5 A | Typical gain, 86 | 58 mA | 0.58 mA | 6 µA |
| 8 Ω, 5 A | Guaranteed gain, 50 | 100 mA | 1.0 mA | 10 µA |
| 4 Ω, 10 A | Typical gain, 57 | 175 mA | 1.75 mA | 18 µA |

### The Resistor That Turns It Off

The charge stored in the output device is approximately:

$$Q \approx \frac{I_C}{2 \pi f_T}$$

At 5 A, a 20 MHz device stores 40 nC. To follow a sine wave down to zero, the base current that must be removed is:

$$I_{off} \approx \frac{f}{f_T} \times I_{peak}$$

At 20 kHz that is 20 kHz / 20 MHz × 5 A = 5 mA. A resistor from base to output has only the device's own base-emitter voltage, about 0.62 V, to work with:

| Resistor | Current it can remove | Keeps up, 20 MHz device | Keeps up, 4 MHz device |
|----------|----------------------|-------------------------|------------------------|
| 1 kΩ | 0.6 mA | to 2.5 kHz | to 0.5 kHz |
| 220 Ω | 2.8 mA | to 11 kHz | to 2.3 kHz |
| 100 Ω | 6.2 mA | to 25 kHz | to 5 kHz |
| 47 Ω | 13 mA | to 53 kHz | to 11 kHz |

This is a strict test, at full power into 8 Ω. Falling a little behind costs little, as the simulation shows. The formula also flatters real devices: f<sub>T</sub> drops at high current and low voltage, and the junction capacitances add their own charge.

### Heat in the Driver

The resistor's current flows all the time, so a lower value costs heat:

| Resistor | Standing current | Heat in each driver, idle | Heat at 100 W, 8 Ω |
|----------|------------------|---------------------------|---------------------|
| 220 Ω | 2.8 mA | 0.13 W | 0.36 W |
| 100 Ω | 6.2 mA | 0.28 W | 0.51 W |
| 47 Ω | 13 mA | 0.59 W | — |

Into 4 Ω a driver gives off about 0.9 W on average. That is little for a TO-220 package, though too much for a small one without a heatsink.

A fault is another matter. With the output shorted, a VAS that can supply 5 mA drives a driver of gain 100 to 0.5 A. At 45 V that is 22 W, and a driver without a heatsink lasts moments. This is why drivers so often die with the output devices.

## Circuit Topologies

Three arrangements cover most amplifiers. What separates them is where the driver's resistor goes:

{{< circuit caption="The driver resistor, in red, in three output stages. Emitter resistors and the bias network are left out." >}}
<svg viewBox="0 0 690 400" width="690" role="img" aria-label="Three output stages: Type I has a resistor from each output base to the output, Type II has one resistor and a capacitor joining the two output bases, and the compound pair has a resistor from each output base to its own rail" fill="none" stroke="currentColor" stroke-width="1.6" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M8 40H222M8 354H222M42 40V90M42 124" /><path d="M42 40V90M42 304V354M180 40V90M180 304V354M74 107H146M74 287H146M180 124V270M110 197H222"/>
<path d="M110 107V124M110 160V234M110 270V287"/><path d="M104 124h12v36h-12zM104 234h12v36h-12z" stroke="#dc2626"/>
<path d="M10 90h64v34h-64zM10 270h64v34h-64zM146 90h68v34h-68zM146 270h68v34h-68z"/>
<path d="M240 40H454M240 354H454M274 40V90M274 304V354M412 40V90M412 304V354M306 107H378M306 287H378M412 124V270M412 197H454"/>
<path d="M334 107V179M334 215V287M334 140H362V192M362 202V254H334"/><path d="M328 179h12v36h-12zM350 192H374M350 202H374" stroke="#dc2626"/>
<path d="M242 90h64v34h-64zM242 270h64v34h-64zM378 90h68v34h-68zM378 270h68v34h-68z"/>
<path d="M472 40H686M472 354H686M644 40V90M644 304V354M538 107H610M538 287H610M644 124V270M506 124V270M506 197H686"/>
<path d="M574 40V54M574 90V107M574 287V304M574 340V354"/><path d="M568 54h12v36h-12zM568 304h12v36h-12z" stroke="#dc2626"/>
<path d="M474 90h64v34h-64zM474 270h64v34h-64zM610 90h68v34h-68zM610 270h68v34h-68z"/>
<g fill="currentColor" stroke="none"><circle cx="110" cy="107" r="3"/><circle cx="110" cy="287" r="3"/><circle cx="180" cy="197" r="3"/><circle cx="110" cy="197" r="3"/><circle cx="334" cy="107" r="3"/><circle cx="334" cy="287" r="3"/><circle cx="412" cy="197" r="3"/><circle cx="334" cy="140" r="3"/><circle cx="334" cy="254" r="3"/><circle cx="574" cy="107" r="3"/><circle cx="574" cy="287" r="3"/><circle cx="506" cy="197" r="3"/><circle cx="644" cy="197" r="3"/></g>
<g fill="currentColor" stroke="none" text-anchor="middle"><text x="42" y="111">Driver</text><text x="42" y="291">Driver</text><text x="180" y="111">Output</text><text x="180" y="291">Output</text><text x="274" y="111">Driver</text><text x="274" y="291">Driver</text><text x="412" y="111">Output</text><text x="412" y="291">Output</text><text x="506" y="111">Driver</text><text x="506" y="291">Driver</text><text x="644" y="111">Output</text><text x="644" y="291">Output</text>
<text x="115" y="22" font-weight="bold">Follower, Type I</text><text x="347" y="22" font-weight="bold">Follower, Type II</text><text x="579" y="22" font-weight="bold">Compound pair</text>
<text x="115" y="378">Resistors to the output</text><text x="347" y="378">Shared, with capacitor</text><text x="579" y="378">Resistors to the rails</text></g>
</svg>
{{< /circuit >}}

The names Type I and Type II are Self's.

- **Type I** — each output base has a resistor to the output. The most common form. The resistor can bring the base-emitter voltage down to zero, and no further.
- **Type II** — one resistor joins the two output bases and touches nothing else. As one half takes over, its base moves away from the output, and the shared resistor pulls the other base with it. The device that is turning off sees a **reverse** voltage. Self gives up to −0.5 V into 8 Ω and −1.6 V into 4 Ω. A **speed-up capacitor** across the resistor lets one driver pull directly on the opposite output device, and Self reports that 1 µF can halve the distortion at 40 kHz (*published*).
- **Compound (Sziklai) pair** — the driver's collector feeds the output device's base, and a resistor runs from there to the rail. A small feedback loop around the two makes the pair more linear. But the drivers cannot reverse-bias the output devices, so the resistor works alone, as in Type I.

### Two Stages or Three?

A third follower, the **pre-driver**, multiplies the current gain by another 100 or so. The VAS then sees almost no load, which *Voltage Amplification Stage* shows is worth more than most refinements of the VAS itself. The price is two more junctions for the [bias network]({{< relref "bias-networks" >}}) to track, and another small delay for the [feedback loop]({{< relref "frequency-compensation" >}}) to tolerate.

### Driving MOSFETs

A MOSFET gate takes no steady current, so it seems to need no driver. But the gate is a capacitor, and at 20 kHz it has to be charged and discharged on time. A gate load of 1 nF, moving at the 5 V/µs of a full-power 20 kHz signal, needs 5 mA in *both* directions. Many designs use drivers for this reason alone. The demand grows with frequency, not with load current.

## In the Three Amplifiers

They happen to show all three arrangements. Values are *published*, and currents are *calculated* from marked voltages.

| | Marantz 2275 | Onkyo A-8170 | Carver M-500t |
|---|---|---|---|
| Arrangement | Compound pair | Three followers, Type II | Three followers, Type I |
| Drivers | 2SD382, 2SB537 | 2SC2238, 2SA968 | 2SC2591, 2SA1111 |
| Resistor at the output bases | 100 Ω to each rail | 220 Ω, shared | 68 Ω to the output, for two devices |
| Speed-up capacitor | None in this position | 0.1 µF | None |
| Driver standing current | 5 mA | 5.5 mA | 8.8 mA |
| Driver heat at idle | 0.24 W | 0.29 W | 0.65 W |
| Peak output current at rated power | 4.3 A | 4.5 A | 7.1 A, from two devices |

**The Marantz** asks a lot of its VAS, which feeds the drivers directly. That VAS idles at 23 mA, so it has plenty to give. A 47 pF capacitor from base to collector on each driver probably keeps the compound pair's loop stable (*inferred*). Another 10 nF joins the two output bases. The manual does not explain it, but it would let each half help to turn the other off.

**The Onkyo** is close to a textbook Type II stage, with a pre-driver in front. Its pre-drivers use the same shared-resistor idea, with 2.2 kΩ and 1 mA. Three stages reduce the demand on the VAS to about 5 µA at rated power.

**The Carver** has the lowest resistance, for two output devices in parallel on each side. Its pre-drivers use 470 Ω to the output in the same way. Its drivers run from the ±74 V supply all the time, even while the output devices are on the lower rails, so they give off more heat at idle than those of the other two.

## Design Trade-offs

| Choice | Gains | Costs |
|--------|-------|-------|
| Lower driver resistor | Faster turn-off, less overlap | Heat in the driver, all the time |
| Shared resistor with capacitor | Fast turn-off without extra current | One more capacitor. A leaky one overloads the drivers |
| Compound pair | More linear, easier to keep at a steady bias | Cannot reverse-bias its outputs; prone to oscillation |
| Third stage | Frees the VAS from the load | Two more junctions to track, more delay |
| Faster output devices | Less charge to remove | More prone to oscillation, and more demanding of the layout |
| Larger driver device | Survives faults | More capacitance on the VAS |

A good driver transistor has steady current gain from a few milliamps to a few hundred, an f<sub>T</sub> well above that of the output device, and a safe operating area that covers the full supply. The Onkyo's 2SC2238 shows the type (*published*, from a second-source datasheet): 160 V, 1.5 A, 25 W, 100 MHz, and a gain of 70 to 240 at 100 mA.

## Simulation

Heat wasted by the two output devices conducting at once, in the running example at full output into 8 Ω. The output device is a **4 MHz** type:

{{< circuit caption="Calculated with a simple stored-charge model. Heat above 25 W is not drawn." >}}
<svg viewBox="0 0 600 288" width="600" role="img" aria-label="Wasted heat against frequency: large with 1 kilohm, delayed by lower resistors, and nearly absent with a shared resistor and capacitor" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M60 40V240M310 40V240M385 40V240M560 40V240M60 240H560M60 200H560M60 160H560M60 120H560M60 80H560M60 40H560" stroke-width="0.8" opacity="0.25"/>
<path d="M60.0 240.0L68.3 240.0L76.7 240.0L85.0 240.0L93.3 240.0L101.7 240.0L110.0 240.0L118.3 240.0L126.7 240.0L135.0 240.0L143.3 240.0L151.7 240.0L160.0 240.0L168.3 240.0L176.7 240.0L185.0 240.0L193.3 240.0L201.7 240.0L210.0 239.8L218.3 239.6L226.7 239.4L235.0 238.9L243.3 238.4L251.7 237.7L260.0 236.8L268.3 235.7L276.7 234.3L285.0 232.6L293.3 230.5L301.7 228.0L310.0 225.0L318.3 221.3L326.7 216.9L335.0 211.7L343.3 205.5L351.7 198.2L360.0 189.5L368.3 179.3L376.7 167.2L385.0 153.2L393.3 136.9L401.7 118.1L410.0 96.4L418.3 71.6L426.7 44.0L435.0 40.0" stroke="#dc2626" stroke-width="2.2"/>
<path d="M60.0 240.0L68.3 240.0L76.7 240.0L85.0 240.0L93.3 240.0L101.7 240.0L110.0 240.0L118.3 240.0L126.7 240.0L135.0 240.0L143.3 240.0L151.7 240.0L160.0 240.0L168.3 240.0L176.7 240.0L185.0 240.0L193.3 240.0L201.7 240.0L210.0 240.0L218.3 240.0L226.7 240.0L235.0 240.0L243.3 240.0L251.7 240.0L260.0 240.0L268.3 239.9L276.7 239.6L285.0 239.1L293.3 238.5L301.7 237.6L310.0 236.3L318.3 234.8L326.7 232.8L335.0 230.2L343.3 227.1L351.7 223.2L360.0 218.4L368.3 212.5L376.7 205.4L385.0 196.8L393.3 186.6L401.7 174.4L410.0 160.0L418.3 143.2L426.7 123.6L435.0 100.8L443.3 74.5L451.7 44.1L460.0 40.0" stroke="currentColor" stroke-width="2.2"/>
<path d="M60.0 240.0L68.3 240.0L76.7 240.0L85.0 240.0L93.3 240.0L101.7 240.0L110.0 240.0L118.3 240.0L126.7 240.0L135.0 240.0L143.3 240.0L151.7 240.0L160.0 240.0L168.3 240.0L176.7 240.0L185.0 240.0L193.3 240.0L201.7 240.0L210.0 240.0L218.3 240.0L226.7 240.0L235.0 240.0L243.3 240.0L251.7 240.0L260.0 240.0L268.3 240.0L276.7 240.0L285.0 240.0L293.3 240.0L301.7 240.0L310.0 240.0L318.3 239.9L326.7 239.5L335.0 238.8L343.3 237.9L351.7 236.5L360.0 234.7L368.3 232.2L376.7 229.1L385.0 225.0L393.3 219.9L401.7 213.5L410.0 205.7L418.3 196.1L426.7 184.5L435.0 170.6L443.3 154.1L451.7 134.7L460.0 112.0L468.3 85.5L476.7 54.8L485.0 40.0" stroke="#2563eb" stroke-width="2.2"/>
<path d="M60.0 240.0L68.3 240.0L76.7 240.0L85.0 240.0L93.3 240.0L101.7 240.0L110.0 240.0L118.3 240.0L126.7 240.0L135.0 240.0L143.3 240.0L151.7 240.0L160.0 240.0L168.3 240.0L176.7 240.0L185.0 240.0L193.3 240.0L201.7 240.0L210.0 240.0L218.3 240.0L226.7 240.0L235.0 240.0L243.3 240.0L251.7 240.0L260.0 240.0L268.3 240.0L276.7 240.0L285.0 240.0L293.3 240.0L301.7 240.0L310.0 240.0L318.3 240.0L326.7 240.0L335.0 240.0L343.3 240.0L351.7 239.9L360.0 239.8L368.3 239.8L376.7 239.6L385.0 239.5L393.3 239.3L401.7 239.1L410.0 238.9L418.3 238.6L426.7 238.3L435.0 237.8L443.3 237.3L451.7 236.7L460.0 236.0L468.3 235.2L476.7 234.2L485.0 233.1L493.3 231.7L501.7 230.1L510.0 228.3L518.3 226.1L526.7 223.5L535.0 220.5L543.3 216.9L551.7 212.8L560.0 208.0" stroke="#16a34a" stroke-width="2.2" stroke-dasharray="6 4"/>
<text x="60" y="258" text-anchor="middle" fill="currentColor" stroke="none">1 kHz</text>
<text x="310" y="258" text-anchor="middle" fill="currentColor" stroke="none">10 kHz</text>
<text x="385" y="258" text-anchor="middle" fill="currentColor" stroke="none">20 kHz</text>
<text x="560" y="258" text-anchor="middle" fill="currentColor" stroke="none">100 kHz</text>
<text x="52" y="244" text-anchor="end" fill="currentColor" stroke="none">0</text>
<text x="52" y="204" text-anchor="end" fill="currentColor" stroke="none">5 W</text>
<text x="52" y="164" text-anchor="end" fill="currentColor" stroke="none">10 W</text>
<text x="52" y="124" text-anchor="end" fill="currentColor" stroke="none">15 W</text>
<text x="52" y="84" text-anchor="end" fill="currentColor" stroke="none">20 W</text>
<text x="52" y="44" text-anchor="end" fill="currentColor" stroke="none">25 W</text>
<text x="60" y="24" text-anchor="start" fill="currentColor" stroke="none">Heat wasted by overlap</text>
<text x="560" y="278" text-anchor="end" fill="currentColor" stroke="none">Frequency at full output</text>
<text x="70" y="60" text-anchor="start" fill="#dc2626" stroke="none">1 kΩ to the output</text>
<text x="70" y="78" text-anchor="start" fill="currentColor" stroke="none">220 Ω to the output</text>
<text x="70" y="96" text-anchor="start" fill="#2563eb" stroke="none">100 Ω to the output</text>
<text x="70" y="114" text-anchor="start" fill="#16a34a" stroke="none">200 Ω between drivers, with capacitor</text>
</svg>
{{< /circuit >}}

| Driver resistor | 4 MHz device, 10 kHz | 4 MHz, 20 kHz | 4 MHz, 20 kHz into 4 Ω | 20 MHz device, 20 kHz |
|-----------------|---------------------|----------------|--------------------------|------------------------|
| 1 kΩ to the output | 1.9 W | 11 W | 25 W | Near zero |
| 220 Ω to the output | 0.5 W | 5.4 W | 16 W | Near zero |
| 100 Ω to the output | Near zero | 1.9 W | 9 W | Near zero |
| 200 Ω shared | Near zero | 2.3 W | 10 W | Near zero |
| 200 Ω shared, with capacitor | Near zero | 0.1 W | 0.2 W | Near zero |

- **The output device's speed matters as much as the driver.** The charge to be removed is five times larger at 4 MHz than at 20 MHz, so every curve moves down in frequency by a factor of five.
- **The capacitor does most of the work.** Without it, the shared resistor is no better than two 100 Ω resistors drawing the same standing current.
- **Music rarely reaches this region.** Full power at 20 kHz is a test-bench condition. A square wave, an oscillation, or a sustained high-frequency test is what turns overlap into damage.

The model leaves out junction capacitance and the loss of speed at high current, so real overlap begins sooner. A SPICE run with real models is the next step.

## Experimental Validation

Nothing has been measured yet. Two tests on a finished amplifier, into a dummy load and through a current-limited supply:

1. **Supply current against frequency.** Hold the output at a quarter of rated power and sweep from 1 to 50 kHz in short bursts. With no overlap, the current hardly changes. A rise shows where overlap begins. The Zobel resistor also takes more power as frequency rises, so its share is calculated and subtracted.
2. **Drive to the VAS.** Compare distortion at 1 kHz into 8 Ω and 4 Ω. A large increase points to gain falling in the output devices, seen through the drivers.

> **Hazard:** Sustained high power at high frequency can burn the Zobel resistor and overheat the output devices in seconds, even in a healthy amplifier. Use bursts, and touch nothing on the output network.

## Failure Modes

> **Hazard:** Driver cases often carry the full rail voltage or the full output signal, and the drivers may be mounted beside the output devices. [Electrical Safety]({{< relref "electrical-safety" >}}) gives the full procedure for discharge and probing.

### Reading a Driver

The voltage across the driver's resistor shows whether it is working. In the Onkyo, 1.2 V across the 220 Ω resistor means 5.5 mA. The Marantz marks 0.5 V across each 100 Ω, or 5 mA.

| Resistor voltage | Output idle current | Meaning |
|------------------|---------------------|---------|
| Normal | Normal | Healthy |
| Normal | None | The output device, its emitter resistor, or its base connection is open |
| Low or zero | None | The driver is off: look at the bias network, then the driver |
| Above about 1 V for a single junction | None | The output device's base-emitter junction is open |
| Near zero | High | The output device is shorted |

### The Open Resistor

An open base-emitter resistor is easy to miss. Music still plays. But nothing removes charge or leakage current from the output device's base any more, and leakage grows with temperature. The amplifier runs hotter than it should, distorts at high frequency, and may run away on a hot day. **It is worth measuring these resistors in every repair, even when nothing seems wrong with them.**

### Symptoms

| Symptom | Likely cause, and why | What to measure |
|---------|-----------------------|-----------------|
| One half of the wave missing | A driver or output device is open | The table above, on each half |
| Output devices shorted, and drivers with them | Fault current went back through the drivers | Every junction in the chain, and the VAS and bias parts, before power returns |
| Hot only at high frequency | Overlap: an open driver resistor, an open speed-up capacitor, or slow replacement output devices | The resistors, the capacitor, and the type of the output devices |
| Fuzz or a thick trace on one half of the wave | Oscillation in a compound pair | Output on an oscilloscope, into 8 Ω and with no load |
| Distortion that grows into 4 Ω | Low gain in a driver or output device | Base currents against the good channel |
| Drivers hot, little or no output idle current | A leaky or shorted speed-up capacitor, so the drivers feed each other and not the output devices | The capacitor, out of circuit |

A symptom suggests where to measure. It is not a diagnosis.

Elliott reports that every compound output stage of that author's design oscillated on the negative half until a small capacitor, typically 220 pF, was added (*published*). In an older amplifier, a cracked capacitor in that position brings the oscillation back.

### Replacing Parts

1. **Replace drivers along with shorted output devices**, unless each one is proved good. A weakened driver can take the new parts with it.
2. **Match voltage, current, gain, speed, and safe area**, then lead order. Medium-power packages look alike and are wired differently.
3. **Check the speed of substitute output devices.** The MJ21193 and MJ21194, often suggested for the Marantz, are guaranteed only 4 MHz (*published*). They are rugged and widely used. In the model, a 4 MHz device with 100 Ω stays cool to about 10 kHz at full power and wastes 1.9 W at 20 kHz, which is acceptable. The speed of the original devices is not known.
4. **Do not fit a much faster device without checking for oscillation**, with and without a load.
5. **Replace the resistors with the same value and power rating.** Lower values turn off faster but heat the driver.
6. **First power through a limiter, with bias at minimum**, as in [Bias Networks]({{< relref "bias-networks" >}}).

*Continues in [Output Stage]({{< relref "output-stage" >}}) and [Frequency Compensation]({{< relref "frequency-compensation" >}}).*

## References

- Douglas Self, [*Distortion in Power Amplifiers*](http://www.douglas-self.com/ampins/dipa/dipa.htm), sections 5.3 and 5.3.3, on output topologies, gain droop, and switch-off distortion
- Rod Elliott, [*Compound Pair vs. Darlington Pairs*](https://sound-au.com/articles/cmpd-vs-darl.htm), 2011, on oscillation in compound stages
- JMnic, [2SC2238 datasheet](https://doc.platan.ru/pdf/datasheets/toshiba/2SC2238.pdf), a second source for the Toshiba part
- onsemi, [MJ21193 and MJ21194 datasheet](https://www.onsemi.com/pdf/datasheet/mj21193-d.pdf)
- Sanken, 2SC3857 datasheet, for current gain and f<sub>T</sub>
- Mrki (Audiokarma), [Marantz 2275 schematic, redrawn](https://akdatabase.org/AKview/albums/userpics/10007/Marantz%202275%20Schematic%20HiRes%20ALL.pdf); not an official document, checked against the manual's parts list
- *Marantz Service Manual, Model 2275*, page 26; *Onkyo Service Manual, Model A-8170*, page 10 and schematic; *Carver M-500t Service Manual*, page 13
- `ee-notebook`, *Class AB Output Stage* and *Multistage Amplifiers*
- Further reading, not yet reviewed for this page: Bob Cordell, *Designing Audio Power Amplifiers*, on drivers and output-stage turn-off

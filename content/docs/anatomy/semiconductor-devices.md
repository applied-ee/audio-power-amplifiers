---
title: "Semiconductor Devices"
weight: 20
---
{{< katex >}}{{< /katex >}}

# Semiconductor Devices

A road sign gives a truck's maximum load, a bridge's limit, and a speed. None of them applies alone. A loaded truck at full speed on a weak bridge breaks no single rule, and still ends up in the river.

Power transistors are rated the same way. A datasheet promises 15 A, 200 V, and 150 W, but never together. This chapter covers the handful of characteristics that decide whether a device suits an amplifier, and whether it survives there.

How transistors work in general is covered in `ee-notebook`, under *BJTs* and *MOSFETs*. This page starts where those end, with the questions a power amplifier asks.

*Published* values come from datasheets. Several were read by eye from printed curves, so an error of 5–10% is likely. *Calculated* values come from `tools/devices/`. Nothing here has been measured.

## The Engineering Problem

The output devices of the running example have a hard life. Each must:

- Carry 5 A into 8 Ω, and twice that into 4 Ω
- Withstand almost the full rail-to-rail voltage, about 85 V, while it is off
- Turn tens of watts into heat, with a much higher peak
- Follow a signal up to 20 kHz without lagging
- Respond so predictably that distortion ends up in the hundredths of a percent

No device does all of this well. Each choice settles which weakness the rest of the circuit has to cover.

The small-signal stages ask for other things. An input transistor needs low noise and a well-matched partner. A VAS transistor needs high voltage and very little capacitance.

## Theory of Operation

Every transistor does one job: a small signal at one terminal controls a large current between the other two. The types differ in what the control terminal wants.

| Device | Controlled by | What the control terminal draws | Where it is found |
|--------|---------------|---------------------------------|-------------------|
| **Bipolar (BJT)** | About 0.6–1 V, base to emitter | Steady current, a fraction of the output | Every stage |
| **Vertical MOSFET** | A few volts, gate to source | Only charging current | Class D, switch-mode supplies, some linear outputs |
| **Lateral MOSFET** | From near zero to several volts | Only charging current | Linear output stages; made for audio |
| **JFET** | A small reverse voltage, gate to source | Almost nothing | Input stages, such as the Onkyo's |

### Voltage Decides, Current Is the Price

It is common to call bipolar transistors current controlled. For amplifier work, a more useful view is that the base-emitter *voltage* sets the collector current, and base current is the price of holding that voltage there. The driver stage pays it.

### What Heat Does

Warming changes every device, and not in the same direction:

| Device | At a fixed control voltage, warming… | Consequence |
|--------|--------------------------------------|-------------|
| Bipolar | Raises the current sharply | Needs a bias circuit that follows temperature |
| Vertical MOSFET, at normal bias | Raises the current | The same |
| Lateral MOSFET, above about 0.1 A | Lowers the current | Tends to steady itself |

A MOSFET has two effects in opposition: its threshold falls with heat, and its channel conducts less well. At low current the first wins; at high current, the second. Where they balance, temperature has no effect.

Datasheet curves show the balance point as a crossing. For the lateral 2SK1058 and ECX10N20 it is near **0.1 A**, close to a normal idle current. For the vertical IRFP240 it is above **10 A**, where it offers no help at idle (*published* curves).

### Parts Nobody Asked For

{{< circuit caption="Capacitances inside every device, and the diode inside every power MOSFET." >}}
<svg viewBox="0 0 600 270" width="600" role="img" aria-label="Unwanted capacitances of a bipolar transistor and a power MOSFET, and the diode built into the MOSFET" fill="none" stroke="currentColor" stroke-width="1.6" font-family="Helvetica,Arial,sans-serif" font-size="13">
  <circle cx="176" cy="130" r="26"/><path d="M40 130H168M168 110V150M168 120L190 108V40M168 140L190 152V225"/><path d="M190 152l-10 -1l5 -8z" fill="currentColor"/>
  <g stroke="#dc2626"><path d="M90 130V94M90 86V56H190M78 94H102M78 86H102M90 130V170M90 178V208H190M78 170H102M78 178H102"/></g>
  <g fill="#dc2626" stroke="none"><circle cx="90" cy="130" r="3"/><circle cx="190" cy="56" r="3"/><circle cx="190" cy="208" r="3"/><text x="70" y="95" text-anchor="end">Cob</text><text x="70" y="179" text-anchor="end">Cbe</text></g>
  <circle cx="446" cy="130" r="28"/><path d="M310 130H434M434 112V148M441 108V118M441 125V135M441 142V152M441 113H460V40M441 147H460V225M441 130H460V147"/><path d="M443 130l9 -4v8z" fill="currentColor"/>
  <g stroke="#dc2626"><path d="M360 130V94M360 86V56H460M348 94H372M348 86H372M360 130V170M360 178V208H460M348 170H372M348 178H372"/><path d="M460 56H510V208H460M500 124H520"/><path d="M500 142H520L510 124Z" fill="#dc2626"/></g>
  <g fill="#dc2626" stroke="none"><circle cx="360" cy="130" r="3"/><circle cx="460" cy="56" r="3"/><circle cx="460" cy="208" r="3"/><text x="340" y="95" text-anchor="end">Cgd</text><text x="340" y="179" text-anchor="end">Cgs</text><text x="528" y="137">Body</text><text x="528" y="152">diode</text></g>
  <g fill="currentColor" stroke="none"><text x="40" y="24" font-weight="bold">Bipolar</text><text x="310" y="24" font-weight="bold">MOSFET</text><text x="198" y="46">Collector</text><text x="198" y="228">Emitter</text><text x="32" y="122">Base</text><text x="468" y="46">Drain</text><text x="468" y="228">Source</text><text x="306" y="122">Gate</text></g>
</svg>
{{< /circuit >}}

- **Output capacitance** (C<sub>ob</sub> or C<sub>gd</sub>) — connects the output side back to the control terminal. In a stage with voltage gain, that gain multiplies its effect.
- **Input capacitance** (C<sub>be</sub> or C<sub>gs</sub>) — must be charged before the device responds. In a bipolar device it grows with current and becomes stored charge.
- **Body diode** — part of a MOSFET's construction. In Class D it carries current during dead time. In a linear stage it stays off, unless the load drives the output past a rail.

## Mathematical Model

### Transconductance

Transconductance is the change in output current for each volt of change at the input. More of it means the device holds its output more firmly. For a bipolar transistor:

$$g_m = \frac{I_C}{V_T} \qquad V_T \approx 26 \text{ mV}$$

It depends only on current and temperature, and not on the part number. At 0.1 A it is 3.9 siemens. MOSFETs at the same current offer far less:

| Device at 0.1 A | Transconductance | Its inverse, in series with the load |
|-----------------|------------------|--------------------------------------|
| Bipolar | 3.9 S | 0.26 Ω |
| Vertical MOSFET | About 1 S | About 1 Ω |
| Lateral MOSFET | About 0.45 S | About 2.2 Ω |

*Calculated*: the bipolar value from the formula, the vertical one from a square-law estimate, and the lateral one from the slope of the ECX10N20 curve. This is the reason MOSFET output stages need more idle current than bipolar ones for the same smoothness at crossover.

### Drive Voltage

{{< circuit caption="Voltage each device needs at 25 °C. Read from the 2SC3857, 2SK1058, and IRFP240 datasheets, so approximate." >}}
<svg viewBox="0 0 600 340" width="600" role="img" aria-label="Output current against drive voltage: a bipolar device needs under 1 volt for 5 amps, a lateral MOSFET about 6 and a vertical MOSFET about 5" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M60 38V290M185 38V290M310 38V290M435 38V290M560 38V290M60 290H560M60 206H560M60 122H560M60 38H560" stroke-width="0.8" opacity="0.25"/>
<path d="M97.7 287.9L99.0 285.8L99.8 283.7L100.3 281.6L100.8 279.5L101.2 277.4L101.6 275.3L101.9 273.2L102.2 271.1L102.5 269.0L102.8 266.9L103.0 264.8L103.3 262.7L103.5 260.6L103.7 258.5L104.0 256.4L104.2 254.3L104.4 252.2L104.6 250.1L104.8 248.0L105.0 245.9L105.2 243.8L105.4 241.7L105.5 239.6L105.7 237.5L105.9 235.4L106.1 233.3L106.3 231.2L106.4 229.1L106.6 227.0L106.8 224.9L106.9 222.8L107.1 220.7L107.3 218.6L107.4 216.5L107.6 214.4L107.7 212.3L107.9 210.2L108.1 208.1L108.2 206.0L108.4 203.9L108.5 201.8L108.7 199.7L108.8 197.6L109.0 195.5L109.1 193.4L109.3 191.3L109.4 189.2L109.6 187.1L109.7 185.0L109.9 182.9L110.0 180.8L110.2 178.7L110.3 176.6L110.5 174.5L110.6 172.4L110.8 170.3L110.9 168.2L111.0 166.1L111.2 164.0L111.3 161.9L111.5 159.8L111.6 157.7L111.7 155.6L111.9 153.5L112.0 151.4L112.2 149.3L112.3 147.2L112.4 145.1L112.6 143.0L112.7 140.9L112.9 138.8L113.0 136.7L113.1 134.6L113.3 132.5L113.4 130.4L113.6 128.3L113.7 126.2L113.8 124.1L114.0 122.0L114.1 119.9L114.2 117.8L114.4 115.7L114.5 113.6L114.6 111.5L114.8 109.4L114.9 107.3L115.0 105.2L115.2 103.1L115.3 101.0L115.4 98.9L115.6 96.8L115.7 94.7L115.8 92.6L116.0 90.5L116.1 88.4L116.2 86.3L116.4 84.2L116.5 82.1L116.6 80.0L116.8 77.9L116.9 75.8L117.0 73.7L117.2 71.6L117.3 69.5L117.4 67.4L117.6 65.3L117.7 63.2L117.8 61.1L117.9 59.0L118.1 56.9L118.2 54.8L118.3 52.7L118.5 50.6L118.6 48.5L118.7 46.4L118.9 44.3L119.0 42.2L119.1 40.1" stroke="#2563eb" stroke-width="2.2"/>
<path d="M72.5 289.8L97.5 285.8L135.0 269.8L185.0 248.0L247.5 210.2L310.0 168.2L372.5 130.4L435.0 88.4L497.5 42.2" stroke="#16a34a" stroke-width="2.2"/>
<path d="M303.8 285.8L341.2 248.0L372.5 189.2L398.8 38.0" stroke="#dc2626" stroke-width="2.2"/>
<text x="60" y="308" text-anchor="middle" fill="currentColor" stroke="none">0 V</text>
<text x="185" y="308" text-anchor="middle" fill="currentColor" stroke="none">2 V</text>
<text x="310" y="308" text-anchor="middle" fill="currentColor" stroke="none">4 V</text>
<text x="435" y="308" text-anchor="middle" fill="currentColor" stroke="none">6 V</text>
<text x="560" y="308" text-anchor="middle" fill="currentColor" stroke="none">8 V</text>
<text x="52" y="294" text-anchor="end" fill="currentColor" stroke="none">0 A</text>
<text x="52" y="210" text-anchor="end" fill="currentColor" stroke="none">2 A</text>
<text x="52" y="126" text-anchor="end" fill="currentColor" stroke="none">4 A</text>
<text x="52" y="42" text-anchor="end" fill="currentColor" stroke="none">6 A</text>
<text x="60" y="24" text-anchor="start" fill="currentColor" stroke="none">Output current</text>
<text x="560" y="328" text-anchor="end" fill="currentColor" stroke="none">Voltage at the base or gate</text>
<text x="122" y="60" text-anchor="start" fill="#2563eb" stroke="none">Bipolar</text>
<text x="260" y="164" text-anchor="end" fill="#16a34a" stroke="none">Lateral MOSFET</text>
<text x="398" y="231" text-anchor="start" fill="#dc2626" stroke="none">Vertical MOSFET</text>
</svg>
{{< /circuit >}}

For 5 A, the bipolar device needs about 0.9 V, the vertical MOSFET 5.3 V, and the lateral one 6.2 V. An amplifier with a follower output can swing no closer to the rail than its drive allows. A MOSFET stage therefore loses several volts of output, unless its driver stage has a separate, higher supply.

### Current Gain

$$I_B = \frac{I_C}{h_{FE}}$$

{{< circuit caption="Current gain of a 2SC3857, the Onkyo's NPN output device. Typical values, read from its datasheet." >}}
<svg viewBox="0 0 600 250" width="600" role="img" aria-label="Current gain of a 2SC3857: it peaks near 2 amps and falls by almost half at 10 amps" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M60 38V200M182 38V200M303 38V200M355 38V200M477 38V200M529 38V200M560 38V200M60 200H560M60 125H560M60 50H560" stroke-width="0.8" opacity="0.25"/>
<path d="M60.0 113.0L64.2 112.4L68.3 111.7L72.5 111.0L76.7 110.4L80.8 109.7L85.0 109.0L89.2 108.4L93.3 107.7L97.5 107.0L101.7 106.3L105.8 105.6L110.0 104.9L114.2 104.2L118.3 103.5L122.5 102.8L126.7 102.0L130.8 101.3L135.0 100.6L139.2 99.8L143.3 99.1L147.5 98.3L151.7 97.6L155.8 96.8L160.0 96.1L164.2 95.3L168.3 94.5L172.5 93.7L176.7 92.9L180.8 92.1L185.0 91.3L189.2 90.6L193.3 89.8L197.5 89.0L201.7 88.1L205.8 87.3L210.0 86.5L214.2 85.7L218.3 84.8L222.5 84.0L226.7 83.2L230.8 82.3L235.0 81.5L239.2 80.6L243.3 79.7L247.5 78.8L251.7 78.0L255.8 77.1L260.0 76.2L264.2 75.3L268.3 74.4L272.5 73.4L276.7 72.5L280.8 71.6L285.0 70.7L289.2 69.7L293.3 68.8L297.5 67.8L301.7 66.8L305.8 66.0L310.0 65.3L314.2 64.6L318.3 63.9L322.5 63.2L326.7 62.5L330.8 61.8L335.0 61.1L339.2 60.4L343.3 59.6L347.5 58.9L351.7 58.2L355.8 57.5L360.0 57.0L364.2 56.5L368.3 56.0L372.5 55.6L376.7 55.1L380.8 54.6L385.0 54.1L389.2 53.7L393.3 53.2L397.5 52.7L401.7 52.2L405.8 51.7L410.0 51.8L414.2 52.4L418.3 53.1L422.5 53.7L426.7 54.3L430.8 54.9L435.0 55.5L439.2 56.3L443.3 58.0L447.5 59.7L451.7 61.3L455.8 63.0L460.0 64.6L464.2 66.2L468.3 67.8L472.5 69.3L476.7 70.9L480.8 74.8L485.0 78.8L489.2 82.7L493.3 86.5L497.5 90.2L501.7 93.7L505.8 97.1L510.0 100.4L514.2 103.6L518.3 106.8L522.5 109.8L526.7 112.7L530.8 116.1L535.0 120.6L539.2 124.9L543.3 128.9L547.5 132.7L551.7 136.4L555.8 139.8L560.0 143.0" stroke="#2563eb" stroke-width="2.2"/>
<path d="M60 125H560" stroke="#dc2626" stroke-width="1.6" stroke-dasharray="5 4"/>
<text x="60" y="218" text-anchor="middle" fill="currentColor" stroke="none">0.02</text>
<text x="182" y="218" text-anchor="middle" fill="currentColor" stroke="none">0.1</text>
<text x="303" y="218" text-anchor="middle" fill="currentColor" stroke="none">0.5</text>
<text x="355" y="218" text-anchor="middle" fill="currentColor" stroke="none">1</text>
<text x="477" y="218" text-anchor="middle" fill="currentColor" stroke="none">5</text>
<text x="529" y="218" text-anchor="middle" fill="currentColor" stroke="none">10</text>
<text x="52" y="204" text-anchor="end" fill="currentColor" stroke="none">0</text>
<text x="52" y="129" text-anchor="end" fill="currentColor" stroke="none">50</text>
<text x="52" y="54" text-anchor="end" fill="currentColor" stroke="none">100</text>
<text x="60" y="24" text-anchor="start" fill="currentColor" stroke="none">Current gain</text>
<text x="560" y="238" text-anchor="end" fill="currentColor" stroke="none">Collector current, A</text>
<text x="182" y="77" text-anchor="start" fill="#2563eb" stroke="none">Typical</text>
<text x="129" y="140" text-anchor="start" fill="#dc2626" stroke="none">Guaranteed at 5 A</text>
</svg>
{{< /circuit >}}

The curve is not flat, and its fall at high current is called **beta droop**. It hurts twice, because more output is wanted just as the gain runs out:

| Output current | Typical gain | Base current, typical | Base current, if the gain is only 50 |
|----------------|--------------|-----------------------|---------------------------------|
| 1 A | 95 | 11 mA | 20 mA |
| 5 A | 86 | 58 mA | 100 mA |
| 10 A | 57 | 175 mA | 200 mA |

The guarantee is only 50, and only at 5 A. A driver designed around the typical curve can fail with a genuine, in-specification part. The changing demand also bends the load on the VAS, and becomes distortion into low impedances.

Later audio parts hold their gain more evenly. The MJL3281A is *published* as at least 75 from 0.5 A to 5 A, and 45 at 8 A.

### Speed

Transition frequency, f<sub>T</sub>, is where the current gain has fallen to one. Below it, gain and frequency trade directly. The 2SC3857 has a typical f<sub>T</sub> of 20 MHz:

- At 20 kHz its gain is still close to its DC value.
- By 200 kHz the gain has begun to fall.
- At 1 MHz only about 20 remains.

That extra lag falls where the feedback loop is running out of phase margin, which is why a much slower or faster replacement can make an amplifier unstable.

The same number gives the charge stored in the base:

$$Q = \frac{I_C}{2 \pi f_T} = \frac{5}{2 \pi \times 20 \times 10^6} = 40 \text{ nC}$$

Removing it in 1 µs takes 40 mA of *reverse* base current. A driver that cannot pull leaves the device conducting after its turn is over.

### Power and Temperature

A power rating assumes a case held at 25 °C, which no heatsink achieves. The 2SC3857 is rated at 150 W there and reaches zero at 150 °C:

$$R_{jc} = \frac{150 - 25}{150} = 0.83 \text{ °C/W} \qquad P_{max} = \frac{150 - T_{case}}{0.83}$$

| Case temperature | Allowed dissipation |
|------------------|---------------------|
| 25 °C | 150 W |
| 75 °C | 90 W |
| 100 °C | 60 W |

**A 150 W transistor is a 90 W transistor in a warm amplifier.**

*Continues in [Thermal Engineering]({{< relref "thermal-engineering" >}}).*

### Safe Operating Area

Even that is too generous at high voltage. Above a certain voltage, current in a bipolar transistor stops spreading evenly. It gathers in one spot, which heats, draws more current, and heats further. This is **second breakdown**. It can destroy a device in milliseconds, at a power well below its rating.

The safe operating area (SOA) graph shows the real limit. For the 2SC3857 with steady current (*published*, read from its graph):

| Voltage across it | Current allowed | Power |
|-------------------|-----------------|-------|
| 20 V | 7.5 A | 150 W |
| 45 V | 3.3 A | 150 W |
| 60 V | 2.3 A | 138 W |
| 90 V | 0.9 A | 85 W |
| 100 V | 0.75 A | 75 W |

The MJL3281A makes the same point with guaranteed numbers. For one second it withstands 4 A at 50 V, but only 1 A at 100 V. **Twice the voltage, one quarter of the current.**

MOSFETs are commonly described as free of second breakdown. The 2SK1058's published limits do follow a line of constant power out to its full voltage. Vertical types built for switching deserve more caution. Many modern ones suffer a similar hot-spot failure in linear use. Below a certain gate voltage, a warmer part of the chip draws *more* current, and so grows warmer still. Infineon notes that newer types, with their higher transconductance, reach that safe crossover only at higher gate voltages (*published*). An SOA graph with no DC line is a warning.

## Circuit Topologies

### Matching Device to Stage

| Stage | What matters most | Usual choice |
|-------|-------------------|--------------|
| Input pair | Noise, matching, input current | Bipolar or dual JFET |
| Current sources and mirrors | Matching, steady voltage | Small bipolar |
| VAS | Voltage rating, low C<sub>ob</sub>, gain that does not vary with voltage | Small, high-voltage bipolar |
| Bias sensor | Thermal contact, not electrical performance | Bipolar in a package that bolts to the heatsink |
| Drivers | Current gain, speed, SOA | Medium-power bipolar |
| Output, linear | SOA, gain at high current, heat | Bipolar, or lateral MOSFET |
| Output, Class D | On-resistance, gate charge | Vertical MOSFET |

### The Three Amplifiers

*Published* part numbers:

| | Marantz 2275 | Onkyo A-8170 | Carver M-500t |
|---|---|---|---|
| Input | 2SC1327 pair | 2SK389 dual JFET | NJM072 op-amp |
| Output, each channel | SJ2518 and SJ2517 | 2SC3857 and 2SA1493 | Two pairs, 2SD845 and 2SB755 |
| Package or mounting | Socketed | MT-200 | Not checked |

All three use bipolar outputs. In the Marantz, a redrawn schematic shows the SJ2518 as PNP and the SJ2517 as NPN, with both collectors, and so both metal cases, at the output. The Marantz numbers appear to be house numbers, and one search found no public datasheet. That is common in older equipment, and it makes finding a replacement a matter of evidence rather than lookup.

### Complementary Pairs Are Not Mirror Images

An NPN and its PNP partner are designed to be similar, not identical. The Onkyo's pair have output capacitances of 250 pF and 400 pF (*published*, typical). Their gains can differ as well, since each is sorted into a gain grade of its own.

Those differences are one source of even harmonics in an otherwise symmetrical output stage.

### Devices in Parallel

Two devices share the current, and each gets a smaller part of the heat. They share evenly only if they agree on their control voltage. Bipolar devices settle this with emitter resistors:

| Two bipolar devices sharing 5 A | No resistors | 0.22 Ω each |
|---------------------------------|--------------|-------------|
| 10 mV mismatch | 2.98 A and 2.02 A | 2.52 A and 2.48 A |
| One junction 20 °C hotter | 4.12 A and 0.88 A | 2.59 A and 2.41 A |

Without resistors, the hotter device takes more current and becomes hotter still. The second row is the start of a failure.

MOSFETs differ far more from part to part. At 100 mA, the 2SK1058's gate voltage may be anywhere from 0.15 V to 1.45 V (*published*). Parallel MOSFETs in a linear stage are therefore selected for matching gate voltage.

## Design Trade-offs

| | Bipolar | Lateral MOSFET | Vertical MOSFET |
|---|---------|----------------|-----------------|
| Transconductance | High | Low | Medium |
| Drive | Steady current; about 1 V | Charge only; about 6 V | Charge only; about 5 V |
| Thermal behavior at idle | Runs away without control | Steadies itself | Runs away without control |
| High-voltage SOA | Limited by second breakdown | Limited by power | Varies; needs a DC curve |
| Gate or base damage | Reverse voltage slowly lowers the gain | Static or overvoltage punctures the gate | The same |
| Cost and supply | Cheap, widely made | Expensive, few makers | Cheap, widely made |

There is no winner. Bipolar devices give the lowest distortion for their idle current, and need the most protection. Lateral MOSFETs give the easiest life with heat, and lose output swing and loop gain. Vertical MOSFETs belong first in switching circuits.

### How Much Margin?

- **Voltage** — at least the full rail-to-rail voltage at high mains and no load. If the rails idle at 52 V, as [Power Supplies]({{< relref "power-supplies" >}}) suggests, and the mains runs 10% high, that is about 115 V. A 140 V part is then a sensible minimum.
- **Current** — set by the lowest load impedance, and by gain at that current more than by the maximum rating.
- **Power** — taken at the real case temperature, not at 25 °C.
- **SOA** — checked last, against a reactive load. It usually decides the number of output pairs.

*Continues in [Reading Semiconductor Datasheets]({{< relref "reading-semiconductor-datasheets" >}}) and [Output Stage]({{< relref "output-stage" >}}).*

## Simulation

[Understanding the Load]({{< relref "understanding-the-load" >}}) showed that a loudspeaker's phase angle shifts the current peak to a moment when more voltage is across the device. That can now be drawn against a real limit.

{{< circuit caption="Calculated paths of three loads at a 40 V peak from ±45 V rails, over the published limits of one 2SC3857 with its case at 25 °C." >}}
<svg viewBox="0 0 600 370" width="600" role="img" aria-label="Safe operating area of a 2SC3857 with the paths of three loads: the 8 ohm resistor stays inside, 8 ohms at 45 degrees touches the DC limit, and 4 ohms at 45 degrees crosses it" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M60 40V320M154 40V320M248 40V320M372 40V320M466 40V320M560 40V320M60 320H560M60 264H560M60 222H560M60 180H560M60 124H560M60 82H560M60 40H560" stroke-width="0.8" opacity="0.25"/>
<path d="M60.0 57.5L62.5 57.5L65.0 57.5L67.5 57.5L70.0 57.5L72.5 57.5L75.0 57.5L77.5 57.5L80.0 57.5L82.5 57.5L85.0 57.5L87.5 57.5L90.0 57.5L92.5 57.5L95.0 57.5L97.5 57.5L100.0 57.5L102.5 57.5L105.0 57.5L107.5 57.5L110.0 57.5L112.5 57.5L115.0 57.5L117.5 57.5L120.0 57.5L122.5 57.5L125.0 57.5L127.5 57.5L130.0 57.5L132.5 57.5L135.0 57.5L137.5 57.5L140.0 57.5L142.5 57.5L145.0 57.5L147.5 57.5L150.0 57.5L152.5 57.5L155.0 58.0L157.5 59.1L160.0 60.2L162.5 61.3L165.0 62.4L167.5 63.6L170.0 64.7L172.5 65.8L175.0 66.9L177.5 68.1L180.0 69.2L182.5 70.3L185.0 71.4L187.5 72.5L190.0 73.7L192.5 74.8L195.0 75.9L197.5 77.0L200.0 78.1L202.5 79.3L205.0 80.4L207.5 81.5L210.0 82.6L212.5 83.8L215.0 84.9L217.5 86.0L220.0 87.1L222.5 88.2L225.0 89.4L227.5 90.5L230.0 91.6L232.5 92.7L235.0 93.8L237.5 95.0L240.0 96.1L242.5 97.2L245.0 98.3L247.5 99.5L250.0 100.6L252.5 101.7L255.0 102.8L257.5 103.9L260.0 105.1L262.5 106.2L265.0 107.3L267.5 108.4L270.0 109.5L272.5 110.7L275.0 111.8L277.5 112.9L280.0 114.0L282.5 115.2L285.0 116.3L287.5 117.4L290.0 118.5L292.5 119.6L295.0 120.8L297.5 121.9L300.0 123.0L302.5 124.1L305.0 125.2L307.5 126.4L310.0 127.5L312.5 128.6L315.0 129.7L317.5 130.9L320.0 132.0L322.5 133.1L325.0 134.2L327.5 135.3L330.0 136.5L332.5 137.6L335.0 138.7L337.5 139.8L340.0 140.9L342.5 142.1L345.0 143.2L347.5 144.3L350.0 145.4L352.5 146.6L355.0 147.7L357.5 148.8L360.0 149.9L362.5 151.0L365.0 152.2L367.5 153.3L370.0 154.4L372.5 155.6L375.0 157.2L377.5 158.9L380.0 160.5L382.5 162.1L385.0 163.8L387.5 165.4L390.0 167.1L392.5 168.7L395.0 170.3L397.5 172.2L400.0 174.6L402.5 177.1L405.0 179.6L407.5 182.0L410.0 184.5L412.5 187.0L415.0 189.4L417.5 191.9L420.0 194.4L422.5 196.8L425.0 199.3L427.5 201.8L430.0 204.2L432.5 206.7L435.0 209.2L437.5 211.6L440.0 214.1L442.5 216.6L445.0 219.0L447.5 221.5L450.0 224.0L452.5 226.4L455.0 228.9L457.5 231.4L460.0 233.8L462.5 236.3L465.0 238.8L467.5 241.2L470.0 243.7L472.5 246.1L475.0 248.6L477.5 251.1L480.0 253.5L482.5 256.0L485.0 258.5L487.5 260.9L490.0 263.4L492.5 265.9L495.0 268.3L497.5 270.8L500.0 273.3L502.5 275.7L505.0 278.2L507.5 280.7L510.0 283.1L512.5 285.6L515.0 288.1L517.5 290.5L520.0 293.0L522.5 295.5L525.0 297.9L527.5 300.4L530.0 302.9L532.5 305.3L535.0 307.8L537.5 310.2L540.0 312.7L542.5 315.2L545.0 317.6" stroke="currentColor" stroke-width="2.4"/>
<path d="M60.0 57.5L62.5 57.5L65.0 57.5L67.5 57.5L70.0 57.5L72.5 57.5L75.0 57.5L77.5 57.5L80.0 57.5L82.5 57.5L85.0 57.5L87.5 57.5L90.0 57.5L92.5 57.5L95.0 57.5L97.5 57.5L100.0 57.5L102.5 57.5L105.0 57.5L107.5 57.5L110.0 57.5L112.5 57.5L115.0 57.5L117.5 57.5L120.0 57.5L122.5 57.5L125.0 57.5L127.5 57.5L130.0 57.5L132.5 57.5L135.0 57.5L137.5 57.5L140.0 57.5L142.5 57.5L145.0 57.5L147.5 57.5L150.0 57.5L152.5 57.5L155.0 57.5L157.5 57.5L160.0 57.5L162.5 57.5L165.0 57.5L167.5 57.5L170.0 57.5L172.5 57.5L175.0 57.5L177.5 57.5L180.0 57.5L182.5 57.5L185.0 57.5L187.5 57.5L190.0 57.5L192.5 57.5L195.0 57.5L197.5 57.5L200.0 57.5L202.5 57.5L205.0 57.5L207.5 57.5L210.0 57.5L212.5 57.5L215.0 57.5L217.5 57.5L220.0 57.5L222.5 57.5L225.0 57.5L227.5 57.5L230.0 57.5L232.5 57.5L235.0 57.5L237.5 57.5L240.0 57.5L242.5 57.5L245.0 57.5L247.5 57.5L250.0 57.5L252.5 57.5L255.0 57.5L257.5 57.5L260.0 57.5L262.5 57.5L265.0 57.5L267.5 57.5L270.0 57.5L272.5 57.5L275.0 57.5L277.5 57.5L280.0 57.5L282.5 57.5L285.0 57.5L287.5 57.5L290.0 57.5L292.5 57.5L295.0 57.5L297.5 57.5L300.0 57.5L302.5 57.5L305.0 58.6L307.5 59.9L310.0 61.3L312.5 62.6L315.0 63.9L317.5 65.2L320.0 66.5L322.5 67.8L325.0 69.2L327.5 70.5L330.0 71.8L332.5 73.1L335.0 74.4L337.5 75.7L340.0 77.1L342.5 78.5L345.0 80.1L347.5 81.8L350.0 83.4L352.5 85.1L355.0 86.7L357.5 88.4L360.0 90.0L362.5 91.7L365.0 93.3L367.5 95.0L370.0 96.6L372.5 98.5L375.0 101.4L377.5 104.3L380.0 107.2L382.5 110.1L385.0 113.0L387.5 115.9L390.0 118.9L392.5 121.8L395.0 124.7L397.5 127.7L400.0 131.1L402.5 134.6L405.0 138.0L407.5 141.4L410.0 144.8L412.5 148.2L415.0 151.6L417.5 155.1L420.0 158.5L422.5 162.0L425.0 165.4L427.5 168.9L430.0 172.3L432.5 175.8L435.0 179.2L437.5 182.7L440.0 186.2L442.5 189.6L445.0 193.1L447.5 196.5L450.0 200.0L452.5 203.4L455.0 206.9L457.5 210.3L460.0 213.8L462.5 217.2L465.0 220.7L467.5 223.7L470.0 226.4L472.5 229.1L475.0 231.8L477.5 234.5L480.0 237.1L482.5 239.8L485.0 242.5L487.5 245.2L490.0 247.9L492.5 250.6L495.0 253.3L497.5 255.9L500.0 258.6L502.5 261.3L505.0 264.0L507.5 266.7L510.0 269.4L512.5 272.1L515.0 274.8L517.5 277.4L520.0 280.1L522.5 282.8L525.0 285.5L527.5 288.2L530.0 290.9L532.5 293.6L535.0 296.2L537.5 298.9L540.0 301.6L542.5 304.3L545.0 307.0L547.5 309.7L550.0 312.4L552.5 315.1L555.0 317.7" stroke="currentColor" stroke-width="2.4" stroke-dasharray="6 4"/>
<path d="M352.5 314.7L351.9 308.9L351.4 303.7L350.8 298.8L350.3 294.3L349.7 290.1L349.1 286.2L348.6 282.5L348.0 279.0L347.5 275.8L346.9 272.6L346.3 269.7L345.7 266.9L345.2 264.2L344.6 261.6L344.0 259.1L343.4 256.7L342.9 254.5L342.3 252.3L341.7 250.1L341.1 248.1L340.5 246.1L339.9 244.2L339.3 242.3L338.7 240.5L338.1 238.8L337.5 237.1L336.9 235.4L336.3 233.8L335.7 232.3L335.1 230.7L334.5 229.2L333.9 227.8L333.2 226.4L332.6 225.0L332.0 223.7L331.4 222.3L330.8 221.0L330.1 219.8L329.5 218.6L328.9 217.3L328.2 216.2L327.6 215.0L326.9 213.9L326.3 212.7L325.6 211.6L325.0 210.6L324.3 209.5L323.7 208.5L323.0 207.5L322.4 206.5L321.7 205.5L321.1 204.5L320.4 203.6L319.7 202.6L319.1 201.7L318.4 200.8L317.7 199.9L317.0 199.1L316.3 198.2L315.7 197.3L315.0 196.5L314.3 195.7L313.6 194.9L312.9 194.1L312.2 193.3L311.5 192.5L310.8 191.8L310.1 191.0L309.4 190.3L308.7 189.5L308.0 188.8L307.3 188.1L306.6 187.4L305.8 186.7L305.1 186.0L304.4 185.3L303.7 184.6L302.9 184.0L302.2 183.3L301.5 182.7L300.7 182.1L300.0 181.4L299.2 180.8L298.5 180.2L297.8 179.6L297.0 179.0L296.2 178.4L295.5 177.8L294.7 177.2L294.0 176.7L293.2 176.1L292.4 175.5L291.7 175.0L290.9 174.4L290.1 173.9L289.3 173.4L288.6 172.8L287.8 172.3L287.0 171.8L286.2 171.3L285.4 170.8L284.6 170.3L283.8 169.8L283.0 169.3L282.2 168.8L281.4 168.3L280.6 167.8L279.8 167.4L279.0 166.9L278.1 166.4L277.3 166.0L276.5 165.5L275.7 165.1L274.8 164.6L274.0 164.2L273.2 163.8L272.3 163.3L271.5 162.9L270.7 162.5L269.8 162.1L269.0 161.6L268.1 161.2L267.2 160.8L266.4 160.4L265.5 160.0L264.7 159.6L263.8 159.2L262.9 158.9L262.0 158.5L261.2 158.1L260.3 157.7L259.4 157.3L258.5 157.0L257.6 156.6L256.7 156.2L255.8 155.9L254.9 155.5L254.0 155.2L253.1 154.8L252.2 154.5L251.3 154.1L250.4 153.8L249.5 153.4L248.6 153.1L247.7 152.8L246.7 152.4L245.8 152.1L244.9 151.8L243.9 151.5L243.0 151.2L242.1 150.8L241.1 150.5L240.2 150.2L239.2 149.9L238.3 149.6L237.3 149.3L236.3 149.0L235.4 148.7L234.4 148.4L233.4 148.1L232.5 147.8L231.5 147.6L230.5 147.3L229.5 147.0L228.6 146.7L227.6 146.4L226.6 146.2L225.6 145.9L224.6 145.6L223.6 145.4L222.6 145.1L221.6 144.8L220.6 144.6L219.6 144.3L218.5 144.1L217.5 143.8L216.5 143.6L215.5 143.3L214.5 143.1L213.4 142.8L212.4 142.6L211.4 142.3L210.3 142.1L209.3 141.9L208.2 141.6L207.2 141.4L206.1 141.2L205.1 140.9L204.0 140.7L203.0 140.5L201.9 140.3L200.9 140.1L199.8 139.8L198.7 139.6L197.7 139.4L196.6 139.2L195.5 139.0L194.4 138.8L193.3 138.6L192.3 138.4L191.2 138.2L190.1 138.0L189.0 137.8L187.9 137.6L186.8 137.4L185.7 137.2L184.6 137.0L183.5 136.8L182.4 136.6L181.3 136.4L180.2 136.2L179.1 136.0L177.9 135.9L176.8 135.7L175.7 135.5L174.6 135.3L173.5 135.2L172.3 135.0L171.2 134.8L170.1 134.6L169.0 134.5L167.8 134.3L166.7 134.1L165.6 134.0L164.4 133.8L163.3 133.7L162.2 133.5L161.0 133.3L159.9 133.2L158.7 133.0L157.6 132.9L156.4 132.7L155.3 132.6L154.2 132.4L153.0 132.3L151.9 132.1L150.7 132.0L149.6 131.9L148.4 131.7L147.3 131.6L146.1 131.4L145.0 131.3L143.8 131.2L142.7 131.0L141.5 130.9L140.4 130.8L139.2 130.6L138.1 130.5L137.0 130.4L135.8 130.3L134.7 130.1L133.5 130.0L132.4 129.9L131.3 129.8L130.1 129.7L129.0 129.6L127.8 129.4L126.7 129.3L125.6 129.2L124.5 129.1L123.3 129.0L122.2 128.9L121.1 128.8L120.0 128.7L118.9 128.6L117.8 128.5L116.7 128.4L115.6 128.3L114.5 128.2L113.4 128.1L112.3 128.0L111.2 127.9L110.1 127.8L109.0 127.7L108.0 127.6L106.9 127.5L105.8 127.4L104.8 127.3L103.7 127.3L102.7 127.2L101.7 127.1L100.6 127.0L99.6 126.9L98.6 126.8L97.6 126.8L96.6 126.7L95.6 126.6L94.6 126.5L93.6 126.5L92.7 126.4L91.7 126.3L90.8 126.3L89.8 126.2L88.9 126.1L88.0 126.1L87.1 126.0L86.2 125.9L85.3 125.9L84.4 125.8L83.5 125.7L82.7 125.7L81.8 125.6L81.0 125.6L80.2 125.5L79.4 125.5L78.6 125.4L77.8 125.4L77.0 125.3L76.3 125.3L75.5 125.2L74.8 125.2L74.1 125.1L73.4 125.1L72.7 125.0L72.1 125.0L71.4 125.0L70.8 124.9L70.2 124.9L69.6 124.8L69.0 124.8L68.4 124.8L67.9 124.7L67.3 124.7L66.8 124.7L66.3 124.7L65.8 124.6L65.3 124.6L64.9 124.6L64.5 124.5L64.1 124.5L63.7 124.5L63.3 124.5L62.9 124.5L62.6 124.4L62.3 124.4L62.0 124.4L61.7 124.4L61.5 124.4L61.2 124.4L61.0 124.3L60.8 124.3L60.7 124.3L60.5 124.3L60.4 124.3L60.3 124.3L60.2 124.3L60.1 124.3L60.0 124.3L60.0 124.3L60.0 124.3L60.0 124.3L60.0 124.3L60.1 124.3L60.2 124.3L60.3 124.3L60.4 124.3L60.5 124.3L60.7 124.3L60.8 124.3L61.0 124.3L61.2 124.4L61.5 124.4L61.7 124.4L62.0 124.4L62.3 124.4L62.6 124.4L62.9 124.5L63.3 124.5L63.7 124.5L64.1 124.5L64.5 124.5L64.9 124.6L65.3 124.6L65.8 124.6L66.3 124.7L66.8 124.7L67.3 124.7L67.9 124.7L68.4 124.8L69.0 124.8L69.6 124.8L70.2 124.9L70.8 124.9L71.4 125.0L72.1 125.0L72.7 125.0L73.4 125.1L74.1 125.1L74.8 125.2L75.5 125.2L76.3 125.3L77.0 125.3L77.8 125.4L78.6 125.4L79.4 125.5L80.2 125.5L81.0 125.6L81.8 125.6L82.7 125.7L83.5 125.7L84.4 125.8L85.3 125.9L86.2 125.9L87.1 126.0L88.0 126.1L88.9 126.1L89.8 126.2L90.8 126.3L91.7 126.3L92.7 126.4L93.6 126.5L94.6 126.5L95.6 126.6L96.6 126.7L97.6 126.8L98.6 126.8L99.6 126.9L100.6 127.0L101.7 127.1L102.7 127.2L103.7 127.3L104.8 127.3L105.8 127.4L106.9 127.5L108.0 127.6L109.0 127.7L110.1 127.8L111.2 127.9L112.3 128.0L113.4 128.1L114.5 128.2L115.6 128.3L116.7 128.4L117.8 128.5L118.9 128.6L120.0 128.7L121.1 128.8L122.2 128.9L123.3 129.0L124.5 129.1L125.6 129.2L126.7 129.3L127.8 129.4L129.0 129.6L130.1 129.7L131.3 129.8L132.4 129.9L133.5 130.0L134.7 130.1L135.8 130.3L137.0 130.4L138.1 130.5L139.2 130.6L140.4 130.8L141.5 130.9L142.7 131.0L143.8 131.2L145.0 131.3L146.1 131.4L147.3 131.6L148.4 131.7L149.6 131.9L150.7 132.0L151.9 132.1L153.0 132.3L154.2 132.4L155.3 132.6L156.4 132.7L157.6 132.9L158.7 133.0L159.9 133.2L161.0 133.3L162.2 133.5L163.3 133.7L164.4 133.8L165.6 134.0L166.7 134.1L167.8 134.3L169.0 134.5L170.1 134.6L171.2 134.8L172.3 135.0L173.5 135.2L174.6 135.3L175.7 135.5L176.8 135.7L177.9 135.9L179.1 136.0L180.2 136.2L181.3 136.4L182.4 136.6L183.5 136.8L184.6 137.0L185.7 137.2L186.8 137.4L187.9 137.6L189.0 137.8L190.1 138.0L191.2 138.2L192.3 138.4L193.3 138.6L194.4 138.8L195.5 139.0L196.6 139.2L197.7 139.4L198.7 139.6L199.8 139.8L200.9 140.1L201.9 140.3L203.0 140.5L204.0 140.7L205.1 140.9L206.1 141.2L207.2 141.4L208.2 141.6L209.3 141.9L210.3 142.1L211.4 142.3L212.4 142.6L213.4 142.8L214.5 143.1L215.5 143.3L216.5 143.6L217.5 143.8L218.5 144.1L219.6 144.3L220.6 144.6L221.6 144.8L222.6 145.1L223.6 145.4L224.6 145.6L225.6 145.9L226.6 146.2L227.6 146.4L228.6 146.7L229.5 147.0L230.5 147.3L231.5 147.6L232.5 147.8L233.4 148.1L234.4 148.4L235.4 148.7L236.3 149.0L237.3 149.3L238.3 149.6L239.2 149.9L240.2 150.2L241.1 150.5L242.1 150.8L243.0 151.2L243.9 151.5L244.9 151.8L245.8 152.1L246.7 152.4L247.7 152.8L248.6 153.1L249.5 153.4L250.4 153.8L251.3 154.1L252.2 154.5L253.1 154.8L254.0 155.2L254.9 155.5L255.8 155.9L256.7 156.2L257.6 156.6L258.5 157.0L259.4 157.3L260.3 157.7L261.2 158.1L262.0 158.5L262.9 158.9L263.8 159.2L264.7 159.6L265.5 160.0L266.4 160.4L267.2 160.8L268.1 161.2L269.0 161.6L269.8 162.1L270.7 162.5L271.5 162.9L272.3 163.3L273.2 163.8L274.0 164.2L274.8 164.6L275.7 165.1L276.5 165.5L277.3 166.0L278.1 166.4L279.0 166.9L279.8 167.4L280.6 167.8L281.4 168.3L282.2 168.8L283.0 169.3L283.8 169.8L284.6 170.3L285.4 170.8L286.2 171.3L287.0 171.8L287.8 172.3L288.6 172.8L289.3 173.4L290.1 173.9L290.9 174.4L291.7 175.0L292.4 175.5L293.2 176.1L294.0 176.7L294.7 177.2L295.5 177.8L296.2 178.4L297.0 179.0L297.8 179.6L298.5 180.2L299.2 180.8L300.0 181.4L300.7 182.1L301.5 182.7L302.2 183.3L302.9 184.0L303.7 184.6L304.4 185.3L305.1 186.0L305.8 186.7L306.6 187.4L307.3 188.1L308.0 188.8L308.7 189.5L309.4 190.3L310.1 191.0L310.8 191.8L311.5 192.5L312.2 193.3L312.9 194.1L313.6 194.9L314.3 195.7L315.0 196.5L315.7 197.3L316.3 198.2L317.0 199.1L317.7 199.9L318.4 200.8L319.1 201.7L319.7 202.6L320.4 203.6L321.1 204.5L321.7 205.5L322.4 206.5L323.0 207.5L323.7 208.5L324.3 209.5L325.0 210.6L325.6 211.6L326.3 212.7L326.9 213.9L327.6 215.0L328.2 216.2L328.9 217.3L329.5 218.6L330.1 219.8L330.8 221.0L331.4 222.3L332.0 223.7L332.6 225.0L333.2 226.4L333.9 227.8L334.5 229.2L335.1 230.7L335.7 232.3L336.3 233.8L336.9 235.4L337.5 237.1L338.1 238.8L338.7 240.5L339.3 242.3L339.9 244.2L340.5 246.1L341.1 248.1L341.7 250.1L342.3 252.3L342.9 254.5L343.4 256.7L344.0 259.1L344.6 261.6L345.2 264.2L345.7 266.9L346.3 269.7L346.9 272.6L347.5 275.8L348.0 279.0L348.6 282.5L349.1 286.2L349.7 290.1L350.3 294.3L350.8 298.8L351.4 303.7L351.9 308.9L352.5 314.7" stroke="#16a34a" stroke-width="2.2"/>
<path d="M213.4 314.7L212.4 308.9L211.4 303.7L210.3 298.8L209.3 294.3L208.2 290.1L207.2 286.2L206.1 282.5L205.1 279.0L204.0 275.8L203.0 272.6L201.9 269.7L200.9 266.9L199.8 264.2L198.7 261.6L197.7 259.1L196.6 256.7L195.5 254.5L194.4 252.3L193.3 250.1L192.3 248.1L191.2 246.1L190.1 244.2L189.0 242.3L187.9 240.5L186.8 238.8L185.7 237.1L184.6 235.4L183.5 233.8L182.4 232.3L181.3 230.7L180.2 229.2L179.1 227.8L177.9 226.4L176.8 225.0L175.7 223.7L174.6 222.3L173.5 221.0L172.3 219.8L171.2 218.6L170.1 217.3L169.0 216.2L167.8 215.0L166.7 213.9L165.6 212.7L164.4 211.6L163.3 210.6L162.2 209.5L161.0 208.5L159.9 207.5L158.7 206.5L157.6 205.5L156.4 204.5L155.3 203.6L154.2 202.6L153.0 201.7L151.9 200.8L150.7 199.9L149.6 199.1L148.4 198.2L147.3 197.3L146.1 196.5L145.0 195.7L143.8 194.9L142.7 194.1L141.5 193.3L140.4 192.5L139.2 191.8L138.1 191.0L137.0 190.3L135.8 189.5L134.7 188.8L133.5 188.1L132.4 187.4L131.3 186.7L130.1 186.0L129.0 185.3L127.8 184.6L126.7 184.0L125.6 183.3L124.5 182.7L123.3 182.1L122.2 181.4L121.1 180.8L120.0 180.2L118.9 179.6L117.8 179.0L116.7 178.4L115.6 177.8L114.5 177.2L113.4 176.7L112.3 176.1L111.2 175.5L110.1 175.0L109.0 174.4L108.0 173.9L106.9 173.4L105.8 172.8L104.8 172.3L103.7 171.8L102.7 171.3L101.7 170.8L100.6 170.3L99.6 169.8L98.6 169.3L97.6 168.8L96.6 168.3L95.6 167.8L94.6 167.4L93.6 166.9L92.7 166.4L91.7 166.0L90.8 165.5L89.8 165.1L88.9 164.6L88.0 164.2L87.1 163.8L86.2 163.3L85.3 162.9L84.4 162.5L83.5 162.1L82.7 161.6L81.8 161.2L81.0 160.8L80.2 160.4L79.4 160.0L78.6 159.6L77.8 159.2L77.0 158.9L76.3 158.5L75.5 158.1L74.8 157.7L74.1 157.3L73.4 157.0L72.7 156.6L72.1 156.2L71.4 155.9L70.8 155.5L70.2 155.2L69.6 154.8L69.0 154.5L68.4 154.1L67.9 153.8L67.3 153.4L66.8 153.1L66.3 152.8L65.8 152.4L65.3 152.1L64.9 151.8L64.5 151.5L64.1 151.2L63.7 150.8L63.3 150.5L62.9 150.2L62.6 149.9L62.3 149.6L62.0 149.3L61.7 149.0L61.5 148.7L61.2 148.4L61.0 148.1L60.8 147.8L60.7 147.6L60.5 147.3L60.4 147.0L60.3 146.7L60.2 146.4L60.1 146.2L60.0 145.9L60.0 145.6L60.0 145.4L60.0 145.1L60.0 144.8L60.1 144.6L60.2 144.3L60.3 144.1L60.4 143.8L60.5 143.6L60.7 143.3L60.8 143.1L61.0 142.8L61.2 142.6L61.5 142.3L61.7 142.1L62.0 141.9L62.3 141.6L62.6 141.4L62.9 141.2L63.3 140.9L63.7 140.7L64.1 140.5L64.5 140.3L64.9 140.1L65.3 139.8L65.8 139.6L66.3 139.4L66.8 139.2L67.3 139.0L67.9 138.8L68.4 138.6L69.0 138.4L69.6 138.2L70.2 138.0L70.8 137.8L71.4 137.6L72.1 137.4L72.7 137.2L73.4 137.0L74.1 136.8L74.8 136.6L75.5 136.4L76.3 136.2L77.0 136.0L77.8 135.9L78.6 135.7L79.4 135.5L80.2 135.3L81.0 135.2L81.8 135.0L82.7 134.8L83.5 134.6L84.4 134.5L85.3 134.3L86.2 134.1L87.1 134.0L88.0 133.8L88.9 133.7L89.8 133.5L90.8 133.3L91.7 133.2L92.7 133.0L93.6 132.9L94.6 132.7L95.6 132.6L96.6 132.4L97.6 132.3L98.6 132.1L99.6 132.0L100.6 131.9L101.7 131.7L102.7 131.6L103.7 131.4L104.8 131.3L105.8 131.2L106.9 131.0L108.0 130.9L109.0 130.8L110.1 130.6L111.2 130.5L112.3 130.4L113.4 130.3L114.5 130.1L115.6 130.0L116.7 129.9L117.8 129.8L118.9 129.7L120.0 129.6L121.1 129.4L122.2 129.3L123.3 129.2L124.5 129.1L125.6 129.0L126.7 128.9L127.8 128.8L129.0 128.7L130.1 128.6L131.3 128.5L132.4 128.4L133.5 128.3L134.7 128.2L135.8 128.1L137.0 128.0L138.1 127.9L139.2 127.8L140.4 127.7L141.5 127.6L142.7 127.5L143.8 127.4L145.0 127.3L146.1 127.3L147.3 127.2L148.4 127.1L149.6 127.0L150.7 126.9L151.9 126.8L153.0 126.8L154.2 126.7L155.3 126.6L156.4 126.5L157.6 126.5L158.7 126.4L159.9 126.3L161.0 126.3L162.2 126.2L163.3 126.1L164.4 126.1L165.6 126.0L166.7 125.9L167.8 125.9L169.0 125.8L170.1 125.7L171.2 125.7L172.3 125.6L173.5 125.6L174.6 125.5L175.7 125.5L176.8 125.4L177.9 125.4L179.1 125.3L180.2 125.3L181.3 125.2L182.4 125.2L183.5 125.1L184.6 125.1L185.7 125.0L186.8 125.0L187.9 125.0L189.0 124.9L190.1 124.9L191.2 124.8L192.3 124.8L193.3 124.8L194.4 124.7L195.5 124.7L196.6 124.7L197.7 124.7L198.7 124.6L199.8 124.6L200.9 124.6L201.9 124.5L203.0 124.5L204.0 124.5L205.1 124.5L206.1 124.5L207.2 124.4L208.2 124.4L209.3 124.4L210.3 124.4L211.4 124.4L212.4 124.4L213.4 124.3L214.5 124.3L215.5 124.3L216.5 124.3L217.5 124.3L218.5 124.3L219.6 124.3L220.6 124.3L221.6 124.3L222.6 124.3L223.6 124.3L224.6 124.3L225.6 124.3L226.6 124.3L227.6 124.3L228.6 124.3L229.5 124.3L230.5 124.3L231.5 124.3L232.5 124.3L233.4 124.3L234.4 124.4L235.4 124.4L236.3 124.4L237.3 124.4L238.3 124.4L239.2 124.4L240.2 124.5L241.1 124.5L242.1 124.5L243.0 124.5L243.9 124.5L244.9 124.6L245.8 124.6L246.7 124.6L247.7 124.7L248.6 124.7L249.5 124.7L250.4 124.7L251.3 124.8L252.2 124.8L253.1 124.8L254.0 124.9L254.9 124.9L255.8 125.0L256.7 125.0L257.6 125.0L258.5 125.1L259.4 125.1L260.3 125.2L261.2 125.2L262.0 125.3L262.9 125.3L263.8 125.4L264.7 125.4L265.5 125.5L266.4 125.5L267.2 125.6L268.1 125.6L269.0 125.7L269.8 125.7L270.7 125.8L271.5 125.9L272.3 125.9L273.2 126.0L274.0 126.1L274.8 126.1L275.7 126.2L276.5 126.3L277.3 126.3L278.1 126.4L279.0 126.5L279.8 126.5L280.6 126.6L281.4 126.7L282.2 126.8L283.0 126.8L283.8 126.9L284.6 127.0L285.4 127.1L286.2 127.2L287.0 127.3L287.8 127.3L288.6 127.4L289.3 127.5L290.1 127.6L290.9 127.7L291.7 127.8L292.4 127.9L293.2 128.0L294.0 128.1L294.7 128.2L295.5 128.3L296.2 128.4L297.0 128.5L297.8 128.6L298.5 128.7L299.2 128.8L300.0 128.9L300.7 129.0L301.5 129.1L302.2 129.2L302.9 129.3L303.7 129.4L304.4 129.6L305.1 129.7L305.8 129.8L306.6 129.9L307.3 130.0L308.0 130.1L308.7 130.3L309.4 130.4L310.1 130.5L310.8 130.6L311.5 130.8L312.2 130.9L312.9 131.0L313.6 131.2L314.3 131.3L315.0 131.4L315.7 131.6L316.3 131.7L317.0 131.9L317.7 132.0L318.4 132.1L319.1 132.3L319.7 132.4L320.4 132.6L321.1 132.7L321.7 132.9L322.4 133.0L323.0 133.2L323.7 133.3L324.3 133.5L325.0 133.7L325.6 133.8L326.3 134.0L326.9 134.1L327.6 134.3L328.2 134.5L328.9 134.6L329.5 134.8L330.1 135.0L330.8 135.2L331.4 135.3L332.0 135.5L332.6 135.7L333.2 135.9L333.9 136.0L334.5 136.2L335.1 136.4L335.7 136.6L336.3 136.8L336.9 137.0L337.5 137.2L338.1 137.4L338.7 137.6L339.3 137.8L339.9 138.0L340.5 138.2L341.1 138.4L341.7 138.6L342.3 138.8L342.9 139.0L343.4 139.2L344.0 139.4L344.6 139.6L345.2 139.8L345.7 140.1L346.3 140.3L346.9 140.5L347.5 140.7L348.0 140.9L348.6 141.2L349.1 141.4L349.7 141.6L350.3 141.9L350.8 142.1L351.4 142.3L351.9 142.6L352.5 142.8L353.0 143.1L353.5 143.3L354.1 143.6L354.6 143.8L355.2 144.1L355.7 144.3L356.2 144.6L356.8 144.8L357.3 145.1L357.8 145.4L358.3 145.6L358.9 145.9L359.4 146.2L359.9 146.4L360.4 146.7L360.9 147.0L361.4 147.3L362.0 147.6L362.5 147.8L363.0 148.1L363.5 148.4L364.0 148.7L364.5 149.0L365.0 149.3L365.5 149.6L366.0 149.9L366.5 150.2L367.0 150.5L367.4 150.8L367.9 151.2L368.4 151.5L368.9 151.8L369.4 152.1L369.9 152.4L370.3 152.8L370.8 153.1L371.3 153.4L371.8 153.8L372.2 154.1L372.7 154.5L373.2 154.8L373.6 155.2L374.1 155.5L374.5 155.9L375.0 156.2L375.5 156.6L375.9 157.0L376.4 157.3L376.8 157.7L377.3 158.1L377.7 158.5L378.2 158.9L378.6 159.2L379.1 159.6L379.5 160.0L379.9 160.4L380.4 160.8L380.8 161.2L381.2 161.6L381.7 162.1L382.1 162.5L382.5 162.9L383.0 163.3L383.4 163.8L383.8 164.2L384.2 164.6L384.6 165.1L385.1 165.5L385.5 166.0L385.9 166.4L386.3 166.9L386.7 167.4L387.1 167.8L387.5 168.3L387.9 168.8L388.3 169.3L388.7 169.8L389.1 170.3L389.5 170.8L389.9 171.3L390.3 171.8L390.7 172.3L391.1 172.8L391.5 173.4L391.9 173.9L392.3 174.4L392.7 175.0L393.0 175.5L393.4 176.1L393.8 176.7L394.2 177.2L394.6 177.8L394.9 178.4L395.3 179.0L395.7 179.6L396.0 180.2L396.4 180.8L396.8 181.4L397.1 182.1L397.5 182.7L397.9 183.3L398.2 184.0L398.6 184.6L398.9 185.3L399.3 186.0L399.6 186.7L400.0 187.4L400.4 188.1L400.7 188.8L401.0 189.5L401.4 190.3L401.7 191.0L402.1 191.8L402.4 192.5L402.8 193.3L403.1 194.1L403.4 194.9L403.8 195.7L404.1 196.5L404.4 197.3L404.8 198.2L405.1 199.1L405.4 199.9L405.7 200.8L406.1 201.7L406.4 202.6L406.7 203.6L407.0 204.5L407.3 205.5L407.7 206.5L408.0 207.5L408.3 208.5L408.6 209.5L408.9 210.6L409.2 211.6L409.5 212.7L409.8 213.9L410.1 215.0L410.4 216.2L410.7 217.3L411.0 218.6L411.3 219.8L411.6 221.0L411.9 222.3L412.2 223.7L412.5 225.0L412.8 226.4L413.1 227.8L413.4 229.2L413.7 230.7L413.9 232.3L414.2 233.8L414.5 235.4L414.8 237.1L415.1 238.8L415.3 240.5L415.6 242.3L415.9 244.2L416.2 246.1L416.4 248.1L416.7 250.1L417.0 252.3L417.2 254.5L417.5 256.7L417.8 259.1L418.0 261.6L418.3 264.2L418.6 266.9L418.8 269.7L419.1 272.6L419.3 275.8L419.6 279.0L419.8 282.5L420.1 286.2L420.3 290.1L420.6 294.3L420.8 298.8L421.1 303.7L421.3 308.9L421.6 314.7" stroke="#2563eb" stroke-width="2.2"/>
<path d="M218.5 314.7L217.5 303.6L216.5 294.3L215.5 286.1L214.5 279.0L213.4 272.6L212.4 266.8L211.4 261.5L210.3 256.7L209.3 252.1L208.2 248.0L207.2 244.0L206.1 240.4L205.1 236.9L204.0 233.6L203.0 230.5L201.9 227.5L200.9 224.7L199.8 222.0L198.7 219.5L197.7 217.0L196.6 214.6L195.5 212.3L194.4 210.1L193.3 208.0L192.3 205.9L191.2 204.0L190.1 202.0L189.0 200.2L187.9 198.4L186.8 196.6L185.7 194.9L184.6 193.3L183.5 191.7L182.4 190.1L181.3 188.6L180.2 187.1L179.1 185.7L177.9 184.2L176.8 182.9L175.7 181.5L174.6 180.2L173.5 178.9L172.3 177.6L171.2 176.4L170.1 175.2L169.0 174.0L167.8 172.9L166.7 171.7L165.6 170.6L164.4 169.5L163.3 168.4L162.2 167.4L161.0 166.3L159.9 165.3L158.7 164.3L157.6 163.3L156.4 162.4L155.3 161.4L154.2 160.5L153.0 159.6L151.9 158.7L150.7 157.8L149.6 156.9L148.4 156.1L147.3 155.2L146.1 154.4L145.0 153.5L143.8 152.7L142.7 151.9L141.5 151.2L140.4 150.4L139.2 149.6L138.1 148.9L137.0 148.1L135.8 147.4L134.7 146.7L133.5 145.9L132.4 145.2L131.3 144.5L130.1 143.9L129.0 143.2L127.8 142.5L126.7 141.8L125.6 141.2L124.5 140.5L123.3 139.9L122.2 139.3L121.1 138.7L120.0 138.0L118.9 137.4L117.8 136.8L116.7 136.2L115.6 135.7L114.5 135.1L113.4 134.5L112.3 133.9L111.2 133.4L110.1 132.8L109.0 132.3L108.0 131.7L106.9 131.2L105.8 130.7L104.8 130.2L103.7 129.6L102.7 129.1L101.7 128.6L100.6 128.1L99.6 127.6L98.6 127.1L97.6 126.6L96.6 126.2L95.6 125.7L94.6 125.2L93.6 124.8L92.7 124.3L91.7 123.8L90.8 123.4L89.8 122.9L88.9 122.5L88.0 122.0L87.1 121.6L86.2 121.2L85.3 120.8L84.4 120.3L83.5 119.9L82.7 119.5L81.8 119.1L81.0 118.7L80.2 118.3L79.4 117.9L78.6 117.5L77.8 117.1L77.0 116.7L76.3 116.3L75.5 115.9L74.8 115.6L74.1 115.2L73.4 114.8L72.7 114.5L72.1 114.1L71.4 113.7L70.8 113.4L70.2 113.0L69.6 112.7L69.0 112.3L68.4 112.0L67.9 111.6L67.3 111.3L66.8 111.0L66.3 110.6L65.8 110.3L65.3 110.0L64.9 109.7L64.5 109.3L64.1 109.0L63.7 108.7L63.3 108.4L62.9 108.1L62.6 107.8L62.3 107.5L62.0 107.2L61.7 106.9L61.5 106.6L61.2 106.3L61.0 106.0L60.8 105.7L60.7 105.4L60.5 105.1L60.4 104.9L60.3 104.6L60.2 104.3L60.1 104.0L60.0 103.8L60.0 103.5L60.0 103.2L60.0 103.0L60.0 102.7L60.1 102.4L60.2 102.2L60.3 101.9L60.4 101.7L60.5 101.4L60.7 101.2L60.8 100.9L61.0 100.7L61.2 100.4L61.5 100.2L61.7 100.0L62.0 99.7L62.3 99.5L62.6 99.3L62.9 99.0L63.3 98.8L63.7 98.6L64.1 98.3L64.5 98.1L64.9 97.9L65.3 97.7L65.8 97.5L66.3 97.3L66.8 97.0L67.3 96.8L67.9 96.6L68.4 96.4L69.0 96.2L69.6 96.0L70.2 95.8L70.8 95.6L71.4 95.4L72.1 95.2L72.7 95.0L73.4 94.8L74.1 94.6L74.8 94.5L75.5 94.3L76.3 94.1L77.0 93.9L77.8 93.7L78.6 93.5L79.4 93.4L80.2 93.2L81.0 93.0L81.8 92.8L82.7 92.7L83.5 92.5L84.4 92.3L85.3 92.2L86.2 92.0L87.1 91.8L88.0 91.7L88.9 91.5L89.8 91.4L90.8 91.2L91.7 91.0L92.7 90.9L93.6 90.7L94.6 90.6L95.6 90.4L96.6 90.3L97.6 90.1L98.6 90.0L99.6 89.9L100.6 89.7L101.7 89.6L102.7 89.4L103.7 89.3L104.8 89.2L105.8 89.0L106.9 88.9L108.0 88.8L109.0 88.6L110.1 88.5L111.2 88.4L112.3 88.3L113.4 88.1L114.5 88.0L115.6 87.9L116.7 87.8L117.8 87.6L118.9 87.5L120.0 87.4L121.1 87.3L122.2 87.2L123.3 87.1L124.5 87.0L125.6 86.8L126.7 86.7L127.8 86.6L129.0 86.5L130.1 86.4L131.3 86.3L132.4 86.2L133.5 86.1L134.7 86.0L135.8 85.9L137.0 85.8L138.1 85.7L139.2 85.6L140.4 85.6L141.5 85.5L142.7 85.4L143.8 85.3L145.0 85.2L146.1 85.1L147.3 85.0L148.4 84.9L149.6 84.9L150.7 84.8L151.9 84.7L153.0 84.6L154.2 84.5L155.3 84.5L156.4 84.4L157.6 84.3L158.7 84.3L159.9 84.2L161.0 84.1L162.2 84.0L163.3 84.0L164.4 83.9L165.6 83.8L166.7 83.8L167.8 83.7L169.0 83.7L170.1 83.6L171.2 83.5L172.3 83.5L173.5 83.4L174.6 83.4L175.7 83.3L176.8 83.3L177.9 83.2L179.1 83.2L180.2 83.1L181.3 83.1L182.4 83.0L183.5 83.0L184.6 82.9L185.7 82.9L186.8 82.9L187.9 82.8L189.0 82.8L190.1 82.7L191.2 82.7L192.3 82.7L193.3 82.6L194.4 82.6L195.5 82.6L196.6 82.5L197.7 82.5L198.7 82.5L199.8 82.5L200.9 82.4L201.9 82.4L203.0 82.4L204.0 82.4L205.1 82.3L206.1 82.3L207.2 82.3L208.2 82.3L209.3 82.3L210.3 82.2L211.4 82.2L212.4 82.2L213.4 82.2L214.5 82.2L215.5 82.2L216.5 82.2L217.5 82.2L218.5 82.2L219.6 82.2L220.6 82.1L221.6 82.1L222.6 82.1L223.6 82.1L224.6 82.1L225.6 82.1L226.6 82.1L227.6 82.2L228.6 82.2L229.5 82.2L230.5 82.2L231.5 82.2L232.5 82.2L233.4 82.2L234.4 82.2L235.4 82.2L236.3 82.2L237.3 82.3L238.3 82.3L239.2 82.3L240.2 82.3L241.1 82.3L242.1 82.4L243.0 82.4L243.9 82.4L244.9 82.4L245.8 82.5L246.7 82.5L247.7 82.5L248.6 82.5L249.5 82.6L250.4 82.6L251.3 82.6L252.2 82.7L253.1 82.7L254.0 82.7L254.9 82.8L255.8 82.8L256.7 82.9L257.6 82.9L258.5 82.9L259.4 83.0L260.3 83.0L261.2 83.1L262.0 83.1L262.9 83.2L263.8 83.2L264.7 83.3L265.5 83.3L266.4 83.4L267.2 83.4L268.1 83.5L269.0 83.5L269.8 83.6L270.7 83.7L271.5 83.7L272.3 83.8L273.2 83.8L274.0 83.9L274.8 84.0L275.7 84.0L276.5 84.1L277.3 84.2L278.1 84.3L279.0 84.3L279.8 84.4L280.6 84.5L281.4 84.5L282.2 84.6L283.0 84.7L283.8 84.8L284.6 84.9L285.4 84.9L286.2 85.0L287.0 85.1L287.8 85.2L288.6 85.3L289.3 85.4L290.1 85.5L290.9 85.6L291.7 85.6L292.4 85.7L293.2 85.8L294.0 85.9L294.7 86.0L295.5 86.1L296.2 86.2L297.0 86.3L297.8 86.4L298.5 86.5L299.2 86.6L300.0 86.7L300.7 86.8L301.5 87.0L302.2 87.1L302.9 87.2L303.7 87.3L304.4 87.4L305.1 87.5L305.8 87.6L306.6 87.8L307.3 87.9L308.0 88.0L308.7 88.1L309.4 88.3L310.1 88.4L310.8 88.5L311.5 88.6L312.2 88.8L312.9 88.9L313.6 89.0L314.3 89.2L315.0 89.3L315.7 89.4L316.3 89.6L317.0 89.7L317.7 89.9L318.4 90.0L319.1 90.1L319.7 90.3L320.4 90.4L321.1 90.6L321.7 90.7L322.4 90.9L323.0 91.0L323.7 91.2L324.3 91.4L325.0 91.5L325.6 91.7L326.3 91.8L326.9 92.0L327.6 92.2L328.2 92.3L328.9 92.5L329.5 92.7L330.1 92.8L330.8 93.0L331.4 93.2L332.0 93.4L332.6 93.5L333.2 93.7L333.9 93.9L334.5 94.1L335.1 94.3L335.7 94.5L336.3 94.6L336.9 94.8L337.5 95.0L338.1 95.2L338.7 95.4L339.3 95.6L339.9 95.8L340.5 96.0L341.1 96.2L341.7 96.4L342.3 96.6L342.9 96.8L343.4 97.0L344.0 97.3L344.6 97.5L345.2 97.7L345.7 97.9L346.3 98.1L346.9 98.3L347.5 98.6L348.0 98.8L348.6 99.0L349.1 99.3L349.7 99.5L350.3 99.7L350.8 100.0L351.4 100.2L351.9 100.4L352.5 100.7L353.0 100.9L353.5 101.2L354.1 101.4L354.6 101.7L355.2 101.9L355.7 102.2L356.2 102.4L356.8 102.7L357.3 103.0L357.8 103.2L358.3 103.5L358.9 103.8L359.4 104.0L359.9 104.3L360.4 104.6L360.9 104.9L361.4 105.1L362.0 105.4L362.5 105.7L363.0 106.0L363.5 106.3L364.0 106.6L364.5 106.9L365.0 107.2L365.5 107.5L366.0 107.8L366.5 108.1L367.0 108.4L367.4 108.7L367.9 109.0L368.4 109.3L368.9 109.7L369.4 110.0L369.9 110.3L370.3 110.6L370.8 111.0L371.3 111.3L371.8 111.6L372.2 112.0L372.7 112.3L373.2 112.7L373.6 113.0L374.1 113.4L374.5 113.7L375.0 114.1L375.5 114.5L375.9 114.8L376.4 115.2L376.8 115.6L377.3 115.9L377.7 116.3L378.2 116.7L378.6 117.1L379.1 117.5L379.5 117.9L379.9 118.3L380.4 118.7L380.8 119.1L381.2 119.5L381.7 119.9L382.1 120.3L382.5 120.8L383.0 121.2L383.4 121.6L383.8 122.0L384.2 122.5L384.6 122.9L385.1 123.4L385.5 123.8L385.9 124.3L386.3 124.8L386.7 125.2L387.1 125.7L387.5 126.2L387.9 126.6L388.3 127.1L388.7 127.6L389.1 128.1L389.5 128.6L389.9 129.1L390.3 129.6L390.7 130.2L391.1 130.7L391.5 131.2L391.9 131.7L392.3 132.3L392.7 132.8L393.0 133.4L393.4 133.9L393.8 134.5L394.2 135.1L394.6 135.7L394.9 136.2L395.3 136.8L395.7 137.4L396.0 138.0L396.4 138.7L396.8 139.3L397.1 139.9L397.5 140.5L397.9 141.2L398.2 141.8L398.6 142.5L398.9 143.2L399.3 143.9L399.6 144.5L400.0 145.2L400.4 145.9L400.7 146.7L401.0 147.4L401.4 148.1L401.7 148.9L402.1 149.6L402.4 150.4L402.8 151.2L403.1 151.9L403.4 152.7L403.8 153.5L404.1 154.4L404.4 155.2L404.8 156.1L405.1 156.9L405.4 157.8L405.7 158.7L406.1 159.6L406.4 160.5L406.7 161.4L407.0 162.4L407.3 163.3L407.7 164.3L408.0 165.3L408.3 166.3L408.6 167.4L408.9 168.4L409.2 169.5L409.5 170.6L409.8 171.7L410.1 172.9L410.4 174.0L410.7 175.2L411.0 176.4L411.3 177.6L411.6 178.9L411.9 180.2L412.2 181.5L412.5 182.9L412.8 184.2L413.1 185.7L413.4 187.1L413.7 188.6L413.9 190.1L414.2 191.7L414.5 193.3L414.8 194.9L415.1 196.6L415.3 198.4L415.6 200.2L415.9 202.0L416.2 204.0L416.4 205.9L416.7 208.0L417.0 210.1L417.2 212.3L417.5 214.6L417.8 217.0L418.0 219.5L418.3 222.0L418.6 224.7L418.8 227.5L419.1 230.5L419.3 233.6L419.6 236.9L419.8 240.4L420.1 244.0L420.3 248.0L420.6 252.1L420.8 256.7L421.1 261.5L421.3 266.8L421.6 272.6L421.8 279.0L422.0 286.1L422.3 294.3L422.5 303.6L422.8 314.7" stroke="#dc2626" stroke-width="2.2"/>
<text x="60" y="338" text-anchor="middle" fill="currentColor" stroke="none">5 V</text>
<text x="154" y="338" text-anchor="middle" fill="currentColor" stroke="none">10 V</text>
<text x="248" y="338" text-anchor="middle" fill="currentColor" stroke="none">20 V</text>
<text x="372" y="338" text-anchor="middle" fill="currentColor" stroke="none">50 V</text>
<text x="466" y="338" text-anchor="middle" fill="currentColor" stroke="none">100 V</text>
<text x="560" y="338" text-anchor="middle" fill="currentColor" stroke="none">200 V</text>
<text x="52" y="324" text-anchor="end" fill="currentColor" stroke="none">0.2 A</text>
<text x="52" y="268" text-anchor="end" fill="currentColor" stroke="none">0.5 A</text>
<text x="52" y="226" text-anchor="end" fill="currentColor" stroke="none">1 A</text>
<text x="52" y="184" text-anchor="end" fill="currentColor" stroke="none">2 A</text>
<text x="52" y="128" text-anchor="end" fill="currentColor" stroke="none">5 A</text>
<text x="52" y="86" text-anchor="end" fill="currentColor" stroke="none">10 A</text>
<text x="52" y="44" text-anchor="end" fill="currentColor" stroke="none">20 A</text>
<text x="60" y="24" text-anchor="start" fill="currentColor" stroke="none">Collector current</text>
<text x="560" y="358" text-anchor="end" fill="currentColor" stroke="none">Voltage across the device</text>
<text x="65" y="52" text-anchor="start" fill="currentColor" stroke="none">DC limit</text>
<text x="320" y="54" text-anchor="start" fill="currentColor" stroke="none">100 ms limit</text>
<text x="248" y="211" text-anchor="start" fill="#16a34a" stroke="none">8 Ω resistor</text>
<text x="364" y="278" text-anchor="start" fill="#2563eb" stroke="none">8 Ω, 45°</text>
<text x="234" y="75" text-anchor="start" fill="#dc2626" stroke="none">4 Ω, 45°</text>
</svg>
{{< /circuit >}}

| Load | Greatest instantaneous power | Nearest approach to the DC limit |
|------|------------------------------|----------------------------------|
| 8 Ω resistor | 63 W | 42% |
| 4 Ω resistor | 127 W | 84% |
| Model loudspeaker at 200 Hz: 6 Ω, −24° | 146 W | 97% |
| 8 Ω at 45° | 160 W | 106% |
| 4 Ω at 45° | 319 W | 213% |

One pair handles an 8 Ω resistor with ease. The same pair barely suits a modeled 8 Ω loudspeaker, and 4 Ω at an angle is far outside the steady limit.

The DC line is a harsh judge, since each device conducts for only half of each cycle. At 45° the 4 Ω load stays inside the 100 ms line, but only for a single pulse and with a cool case. At 75 °C the power limits fall by 40%. This is why many amplifiers rated for 4 Ω use parallel pairs, and why protection circuits watch voltage and current together.

The model is a script and not a SPICE run. For SPICE, device models vary in quality. Many reproduce DC behavior well and fail at high-current gain, and hardly any warn when the SOA is exceeded. **A simulated transistor never dies.** SOA has to be checked separately.

*Continues in [SPICE Models and Simulation Resources]({{< relref "spice-models-and-resources" >}}).*

## Experimental Validation

Nothing has been measured yet. These are safe first experiments with loose parts on a bench supply, and no amplifier is involved:

1. **Base-emitter voltage against current** — a small transistor at 0.1, 1, and 10 mA should show about 60 mV for each step of ten.
2. **Base-emitter voltage against temperature** — at a fixed current, warming the part between two fingers should lower the reading by about 2 mV per degree.
3. **Matching** — ten transistors from one reel, measured at the same current and the same temperature. The spread shows how much selection is worth.
4. **Beta droop** — the gain of a power device at 0.1, 1, and 3 A, at a low voltage and in short pulses, so that heating does not hide the result.

> **Hazard:** A power transistor on a bench supply can become hot enough to burn within seconds, and may burst if it fails. Mount it on a heatsink, set the supply's current limit first, and wear eye protection.

## Failure Modes

A power transistor usually fails **short** between collector and emitter. The heat welds the silicon into a solid conductor. The rail then connects to the output, and the protection relay is all that stands between it and the loudspeaker.

| Symptom | Likely cause, and why | What to measure |
|---------|-----------------------|-----------------|
| Fuse blows, or the lamp limiter stays bright | An output device is shorted, collector to emitter | Cold: resistance between collector and emitter, both ways |
| Output stuck at one rail | One output or driver device shorted, or the opposite one open | Cold: both halves of the channel, device by device |
| One half of the wave missing or weak | Open device, or badly reduced gain | Junctions cold; then base-emitter voltage with power on, compared with the good channel |
| Works cold, fails warm, or the reverse | Leakage that rises with heat, or a cracked bond inside the package | The same voltages at both temperatures |
| Distortion that grows into 4 Ω, one channel | Low gain at high current | Drive voltage and base current against the good channel |
| A new part fails within seconds | The original fault remains, a fake part, or no insulator | Every direct-coupled neighbor; collector-to-heatsink resistance |
| Radio-frequency oscillation after a repair | The replacement is faster, or has a different capacitance | Output on an oscilloscope, with and without load |

A symptom suggests where to measure. It is not a diagnosis.

### Testing a Device Out of Circuit

> **Hazard:** Make the amplifier safe first, with the full discharge sequence in [Electrical Safety]({{< relref "electrical-safety" >}}). The metal back or case of a bipolar power transistor is its collector. When powered, it is usually at rail voltage or at the output.

- **Bipolar** — on the diode range, base to emitter and base to collector each read about 0.5–0.7 V one way and open the other. Collector to emitter reads open both ways.
- **MOSFET** — gate to source and gate to drain must read open. Any conduction there means a punctured gate. Drain to source shows the body diode in one direction. If a stored gate charge makes the channel conduct, short the gate to the source and test again.
- **What the test misses** — reduced gain, breakdown at high voltage, and faults that appear only when hot. A part that passes is not proved good.

### Choosing a Replacement

1. **Confirm which terminal is the metal tab.** On bipolar parts it is the collector, and on vertical MOSFETs the drain. On the 2SK1058 it is the **source** (*published*). A part that fits mechanically can still be connected wrongly.
2. **Meet or exceed** voltage, current, power, and SOA. Compare the SOA graphs, not only the headline watts.
3. **Stay close** on f<sub>T</sub>, capacitance, and gain. Better is not always safer here, because the loop was designed around the original.
4. **Replace both halves of a complementary pair**, and every device in a parallel group.
5. **Buy from an authorized distributor.** Popular audio types, especially discontinued ones, are widely counterfeited. A fake may pass a diode test and hold a much smaller chip.
6. **Renew the insulator and thermal compound**, then check for an open circuit from collector to heatsink.
7. **Start at minimum bias**, through a limiter, as in [Bring-Up and Troubleshooting]({{< relref "bring-up-and-troubleshooting" >}}).

MOSFET gates are easily punctured by static, and the 2SK1058's limit is only ±15 V. They stay in conductive packaging until the moment they are fitted, on a grounded bench.

*Continues in [Bias Networks]({{< relref "bias-networks" >}}) and [Reliability and Component Selection]({{< relref "reliability-and-component-selection" >}}).*

## References

- Sanken, [2SC3857 and 2SA1493 datasheets](https://www.ame.cz/2SC3857-2SA1493-Sanken-par-pro-NF-vykonove-zesilovace-a42650712.pdf)
- onsemi, [MJL3281A and MJL1302A datasheet](https://www.onsemi.com/pdf/datasheet/mjl3281a-d.pdf)
- Renesas, [2SK1056, 2SK1057, and 2SK1058 datasheet](https://www.renesas.com/en/document/dst/2sk1056-2sk1057-2sk1058-datasheet)
- Infineon, [*Linear Mode Operation and Safe Operating Diagram of Power-MOSFETs*](https://www.infineon.com/dgdl/Infineon-ApplicationNote_Linear_Mode_Operation_Safe_Operation_Diagram_MOSFETs-AN-v01_00-EN.pdf?fileId=db3a30433e30e4bf013e3646e9381200), AP99007, 2017; and Fairchild (now onsemi), [AN-4161](https://onsemi.com/pub/collateral/an-4161.pdf), 2013, on hot spots in linear use
- Exicon, ECX10N20 datasheet, revision 3.2
- Intersil, [IRFP240 datasheet](https://cdn.shopify.com/s/files/1/2132/9029/files/datasheet_1_240.pdf)
- Mrki (Audiokarma), [Marantz 2275 schematic, redrawn](https://akdatabase.org/AKview/albums/userpics/10007/Marantz%202275%20Schematic%20HiRes%20ALL.pdf); not an official document, checked against the manual's parts list
- *Marantz Service Manual, Model 2275*, parts list; *Onkyo Service Manual, Model A-8170*, schematic; *Carver M-500t Service Manual*, schematic
- `ee-notebook`, *BJTs*, *MOSFETs*, and *PN Junction Fundamentals*
- Further reading, not yet reviewed for this page: Bob Cordell, *Designing Audio Power Amplifiers*, and Douglas Self, *Audio Power Amplifier Design*, on output devices

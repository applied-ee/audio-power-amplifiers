---
title: "Reading Semiconductor Datasheets"
weight: 30
---

{{< katex >}}{{< /katex >}}

# Reading Semiconductor Datasheets

A car's brochure gives its top speed and its fuel economy. Both may be true. They are not true at the same time.

A datasheet is like that. Every number holds under its own conditions, and the largest numbers are on the front page. This page reads one real datasheet, for a pair of output transistors, onsemi's **MJL3281A and MJL1302A**. Datasheet values are *published*, and the rest is *calculated*.

## The Order to Read In

| Step | Section | Question |
|------|---------|----------|
| 1 | Status and revision date | Is it still made? Is this the latest sheet? |
| 2 | Pin drawing | Which terminal is the metal tab? |
| 3 | Maximum ratings | What destroys it? |
| 4 | Thermal resistance | How much heat, really? |
| 5 | Safe operating area | Which voltage and current *together*? |
| 6 | Electrical table | What is promised, and under what conditions? |
| 7 | Graphs | How does it change with current and heat? |
| 8 | Footnotes | What did the front page leave out? |

## Three Kinds of Number

| Kind | Meaning | Use it for |
|------|---------|------------|
| **Absolute maximum** | Beyond this, damage is possible | Never as a design target |
| **Minimum or maximum** | A promise for every part, under the stated conditions | Design |
| **Typical** | What an ordinary part does | Expectations, never promises |

Graphs are usually typical. **A design that needs a typical value will fail with some of its parts.**

## The Headline: 200 W

The front page says 260 V, 15 A, and 200 W. Multiplying the first two gives 3,900 W, so they clearly cannot be used together.

Even 200 W has a condition: the **case** is held at 25 °C. With warm metal, less is allowed:

$$P_{max} = \frac{T_{J(max)} - T_{case}}{R_{JC}} = \frac{150 - 70}{0.625} = 128 \text{ W}$$

| Case temperature | 25 °C | 50 °C | 70 °C | 100 °C |
|---|---|---|---|---|
| Allowed heat | 200 W | 160 W | **128 W** | 80 W |

### When a Datasheet Disagrees with Itself

This sheet also gives a derating figure: 1.43 W less for each °C. But a thermal resistance of 0.625 °C/W means **1.6 W** for each °C.

They cannot both be right. At the 1.43 rate, the transistor would still be allowed 21 W at a case temperature of 150 °C, where the limit should be zero. The other three numbers agree with each other: 200 W, 0.625 °C/W, and 150 °C. So this book uses those, which are also the more cautious choice.

**Two routes to the same number are a good test of any datasheet.**

## The Real Limit: Safe Operating Area

The electrical table lists two points for second breakdown, tested for one second:

| Voltage across the transistor | Current promised | Power |
|-------------------------------|------------------|-------|
| 50 V | 4 A | 200 W |
| 100 V | 1 A | **100 W** |

Double the voltage, and half the power is gone. At 100 V, this is a 100 W transistor.

{{< circuit caption="Published limits, joined by straight lines (an assumption), with load lines for a single output pair (calculated). The scales are logarithmic." >}}
<svg viewBox="0 0 650 315" width="650" role="img" aria-label="One output transistor: published limits at 25 degrees, the lower power limit at 70 degrees, and load lines for 8 and 4 ohms. The 4 ohm line crosses the 70 degree limit" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<g stroke="#64748b" stroke-opacity="0.35" stroke-width="0.8">
<path d="M60.0 30V270"/>
<path d="M124.3 30V270"/>
<path d="M188.7 30V270"/>
<path d="M273.7 30V270"/>
<path d="M338.0 30V270"/>
<path d="M402.4 30V270"/>
<path d="M60 270.0H440"/>
<path d="M60 222.2H440"/>
<path d="M60 186.1H440"/>
<path d="M60 150.0H440"/>
<path d="M60 102.2H440"/>
<path d="M60 66.1H440"/>
<path d="M60 30.0H440"/>
</g>
<text x="60" y="287" text-anchor="middle" fill="currentColor" stroke="none">5</text>
<text x="124" y="287" text-anchor="middle" fill="currentColor" stroke="none">10</text>
<text x="189" y="287" text-anchor="middle" fill="currentColor" stroke="none">20</text>
<text x="274" y="287" text-anchor="middle" fill="currentColor" stroke="none">50</text>
<text x="338" y="287" text-anchor="middle" fill="currentColor" stroke="none">100</text>
<text x="402" y="287" text-anchor="middle" fill="currentColor" stroke="none">200</text>
<text x="53" y="274" text-anchor="end" fill="currentColor" stroke="none">0.2</text>
<text x="53" y="226" text-anchor="end" fill="currentColor" stroke="none">0.5</text>
<text x="53" y="190" text-anchor="end" fill="currentColor" stroke="none">1</text>
<text x="53" y="154" text-anchor="end" fill="currentColor" stroke="none">2</text>
<text x="53" y="106" text-anchor="end" fill="currentColor" stroke="none">5</text>
<text x="53" y="70" text-anchor="end" fill="currentColor" stroke="none">10</text>
<text x="53" y="34" text-anchor="end" fill="currentColor" stroke="none">20</text>
<text x="250" y="306" text-anchor="middle" fill="currentColor" stroke="none">Voltage across the transistor (V)</text>
<text transform="translate(18 150) rotate(-90)" text-anchor="middle" fill="currentColor" stroke="none">Collector current (A)</text>
<path stroke="#dc2626" stroke-width="2.2" d="M60.0 45.0L151.0 45.0L273.7 113.9L338.0 186.1"/>
<path stroke="#dc2626" stroke-width="2" stroke-dasharray="6 4" d="M109.6 45.0L315.1 160.4"/>
<circle cx="273.7" cy="113.9" r="4" fill="#dc2626" stroke="none"/>
<circle cx="338.0" cy="186.1" r="4" fill="#dc2626" stroke="none"/>
<path stroke="#2563eb" stroke-width="2" d="M91.2 102.2L97.6 102.9L103.6 103.6L109.2 104.2L114.6 104.9L119.6 105.6L124.3 106.3L128.9 107.0L133.2 107.7L137.3 108.5L141.3 109.2L145.0 110.0L148.7 110.7L152.2 111.5L155.6 112.3L158.8 113.1L162.0 113.9L165.0 114.7L168.0 115.5L170.8 116.4L173.6 117.2L176.3 118.1L178.9 119.0L181.4 119.9L183.9 120.8L186.3 121.8L188.7 122.7L191.0 123.7L193.2 124.7L195.4 125.7L197.5 126.7L199.6 127.8L201.6 128.9L203.6 130.0L205.6 131.1L207.5 132.2L209.4 133.4L211.2 134.6L213.0 135.8L214.8 137.1L216.5 138.4L218.2 139.7L219.9 141.0L221.5 142.4L223.1 143.9L224.7 145.3L226.3 146.8L227.8 148.4L229.3 150.0L230.8 151.7L232.3 153.4L233.7 155.1L235.1 157.0L236.5 158.9L237.9 160.8L239.3 162.9L240.6 165.0L241.9 167.2L243.2 169.5L244.5 172.0L245.8 174.5L247.0 177.2L248.2 180.0L249.4 183.0L250.6 186.1L251.8 189.5L253.0 193.1L254.1 196.9L255.3 201.1L256.4 205.7L257.5 210.6L258.6 216.1L259.7 222.2L260.8 229.2L261.8 237.2L262.9 246.7L263.9 258.4"/>
<path stroke="#16a34a" stroke-width="2" d="M91.2 66.1L97.6 66.8L103.6 67.4L109.2 68.1L114.6 68.8L119.6 69.5L124.3 70.2L128.9 70.9L133.2 71.6L137.3 72.3L141.3 73.1L145.0 73.8L148.7 74.6L152.2 75.4L155.6 76.1L158.8 76.9L162.0 77.8L165.0 78.6L168.0 79.4L170.8 80.3L173.6 81.1L176.3 82.0L178.9 82.9L181.4 83.8L183.9 84.7L186.3 85.7L188.7 86.6L191.0 87.6L193.2 88.6L195.4 89.6L197.5 90.6L199.6 91.7L201.6 92.7L203.6 93.8L205.6 95.0L207.5 96.1L209.4 97.3L211.2 98.5L213.0 99.7L214.8 101.0L216.5 102.2L218.2 103.6L219.9 104.9L221.5 106.3L223.1 107.7L224.7 109.2L226.3 110.7L227.8 112.3L229.3 113.9L230.8 115.5L232.3 117.2L233.7 119.0L235.1 120.8L236.5 122.7L237.9 124.7L239.3 126.7L240.6 128.9L241.9 131.1L243.2 133.4L244.5 135.8L245.8 138.4L247.0 141.0L248.2 143.9L249.4 146.8L250.6 150.0L251.8 153.4L253.0 157.0L254.1 160.8L255.3 165.0L256.4 169.5L257.5 174.5L258.6 180.0L259.7 186.1L260.8 193.1L261.8 201.1L262.9 210.6L263.9 222.2L265.0 237.2L266.0 258.4"/>
<path stroke="#dc2626" stroke-width="2" d="M452 60h22"/>
<text x="480" y="64" text-anchor="start" fill="currentColor" stroke="none">Limit, case at 25 °C</text>
<path stroke="#dc2626" stroke-width="2" stroke-dasharray="6 4" d="M452 84h22"/>
<text x="480" y="88" text-anchor="start" fill="currentColor" stroke="none">Power limit, case at 70 °C</text>
<path stroke="#16a34a" stroke-width="2" d="M452 108h22"/>
<text x="480" y="112" text-anchor="start" fill="currentColor" stroke="none">4 Ω load, 47 V rails</text>
<path stroke="#2563eb" stroke-width="2" d="M452 132h22"/>
<text x="480" y="136" text-anchor="start" fill="currentColor" stroke="none">8 Ω load, 47 V rails</text>
<text x="346" y="190" text-anchor="start" fill="currentColor" stroke="none">100 V, 1 A</text>
</svg>
{{< /circuit >}}

- **8 Ω** — the most heat at any instant is 69 W. One pair is comfortable.
- **4 Ω** — it reaches 138 W, and crosses the 70 °C limit.

The limits here are for steady heat, or for one second. Audio peaks are shorter, and the sheet's graph allows more for brief pulses. A real loudspeaker pulls the other way: its reactance puts current and high voltage on the transistor together. This is why the [Output Stage]({{< relref "output-stage" >}}) is checked with a reactive load.

## Current Gain

| Collector current | Gain, minimum | Gain, maximum |
|-------------------|---------------|---------------|
| 0.5 to 5 A | 75 | 150 |
| 8 A | **45** | Not stated |

All at 5 V and a case temperature of 25 °C.

- **The range is two to one.** The circuit must work at both ends.
- **The gain falls at high current**, and the driver has to make up the difference. At 8 A it must supply 178 mA.
- **15 A is a survival rating.** No gain is promised there at all.

A minimum with no maximum means that the maker does not control the other end.

## Speed and Capacitance

| Line | Value | The condition that matters |
|------|-------|----------------------------|
| f<sub>T</sub> | 30 MHz minimum | At 1 A and 5 V. It falls at very low and very high currents. |
| Output capacitance | 600 pF maximum | At 10 V. It is larger at low voltage, so it changes *during* each cycle. |

## Reading a MOSFET Sheet

The front page favors three numbers, and each has a catch:

| Headline | The catch | Look for |
|----------|-----------|----------|
| Drain current, such as 100 A | Case at 25 °C, and sometimes limited by the package | Current at 100 °C, then the thermal calculation |
| On-resistance | Junction at 25 °C, and one gate voltage | The graph against temperature. Often about twice as high when hot |
| Threshold voltage | The current is tiny there, often 250 µA. The switch is **not** on | The gate voltage used for the on-resistance |

For [Class D]({{< relref "class-d-subsystems" >}}), these matter as well:

- **Gate charge**, at the gate and drain voltages actually used
- **Body diode recovery charge**, at a stated current and speed
- **Switching times** — mostly a description of the maker's test circuit

For linear use, only the safe operating area matters at first, and it must include a **DC curve**. Many switching MOSFETs have none. Its absence is an answer.

## Other Parts

| Part | The line that is easy to miss |
|------|-------------------------------|
| Small-signal transistor | Gain grade, printed as a letter after the part number |
| JFET | The spread of idle current, which may be five to one or more |
| Op-amp | Output swing *into the load used*, and the lowest gain at which it is stable |
| Zener | The test current. Far below it, the voltage is lower |
| Rectifier | Surge current for one half-cycle, against [inrush]({{< relref "power-sequencing" >}}) |
| Gate driver | The delay's *spread*, more than the delay |
| Capacitor | Life at the rated temperature **and** ripple current |

## Terminal Traps

Two transistors in the same package can have different pinouts. For small types, a Japanese and an American part that look alike often do.

> **Hazard:** The metal tab is usually connected to one terminal: the collector here, the drain on most MOSFETs, and the source on some lateral types. In a working amplifier it may be at full rail voltage. The datasheet drawing settles it, and then a meter confirms the insulator.

## A Worksheet

For each important transistor, six lines on paper are enough:

1. Highest voltage it will see, at high mains, against its rating
2. Highest current, against the current where its **gain** is still promised
3. Heat, and the case temperature, against the *derated* power
4. The worst voltage and current together, against the safe operating area
5. Lowest gain, against what the stage before it can drive
6. The date of the sheet, and whether the part is still in production

| Symptom of a misread datasheet | Likely cause |
|--------------------------------|--------------|
| Output transistors fail into low impedances | Front-page watts used, not the safe operating area |
| Clipping starts early into 4 Ω | Typical gain used, not the minimum |
| One build works, and the next does not | A design that depends on typical values |
| A MOSFET runs far hotter than calculated | On-resistance taken at 25 °C |
| A replacement fails at once | A different pinout |

*Continues in [Semiconductor Devices]({{< relref "semiconductor-devices" >}}) and [Reliability and Component Selection]({{< relref "reliability-and-component-selection" >}}).*

## Sources

- onsemi, [MJL3281A and MJL1302A datasheet](https://www.onsemi.com/pdf/datasheet/mjl3281a-d.pdf), revision 12, October 2024
- Calculations: `tools/appendices/reference_numbers.py`
- The general notes on MOSFETs and other parts are common engineering knowledge, not taken from one datasheet

---
title: "Bias Networks"
weight: 60
---
{{< katex >}}{{< /katex >}}

# Bias Networks

A car waiting at a hill start sits with the clutch just at the biting point. Too little, and it lurches when it should glide. Too much, and it burns the clutch while going nowhere. The right point is narrow, and it moves as the clutch warms up.

An output stage has a biting point too. Both halves need to be slightly on before the signal arrives, so that each can take over smoothly from the other. The bias network holds them there, and it has to follow the temperature to do it.

*Calculated* values come from `tools/bias/`, an idealized script with round-number thermal values. *Published* values come from service manuals, a datasheet, an application note, and an article. Nothing here has been measured.

## The Engineering Problem

[Class AB]({{< relref "class-ab" >}}) explains how much idle current an output stage wants, and what goes wrong without it. This chapter covers the circuit that provides it. In the running example, that circuit must:

- **Hold about 2.5 V** between the bases of the two drivers, enough to keep four base-emitter junctions just conducting
- **Hold it closely**, because 1 mV of error changes the 118 mA idle current by about 1.1 mA
- **Lower it as the amplifier warms**, by about 2 mV per degree for each junction
- **Move with the signal**, since it rides up and down between the rails with the VAS output
- **Fail safely**, because too much bias can destroy the output stage in seconds

The voltage is easy. The temperature is the hard part.

## Theory of Operation

### The Adjustable Diode

Four diodes in series would drop roughly the right voltage, and would fall with temperature as well. But they come only in whole steps, and nobody could trim them.

The usual answer is the **V<sub>BE</sub> multiplier**, also called the bias spreader. It sits between the VAS and its load, so the VAS current flows through it:

{{< circuit caption="A VBE multiplier. The dashed outline marks the part that has to be mounted where it feels the heat." >}}
<svg viewBox="0 0 640 350" width="640" role="img" aria-label="VBE multiplier: a transistor between the VAS load and the VAS, with a two-resistor divider setting its base, a trimmer in the lower arm, a capacitor across it, and connections to the two drivers" fill="none" stroke="currentColor" stroke-width="1.6" font-family="Helvetica,Arial,sans-serif" font-size="13">
<path d="M300 40V152M300 188V310M180 80H470M180 270H470M180 80V104M174 104h12v36h-12zM180 140V184M174 184h12v26h-12zM180 210V224M174 224h12v30h-12zM180 254V270M180 170H284"/>
<circle cx="292" cy="170" r="22"/><path d="M284 156V184M284 164L300 150M284 176L300 190"/><path d="M300 190l-10 -3l5 -6z" fill="currentColor"/>
<path d="M400 80V168M400 182V270M386 168H414M386 182H414"/>
<path d="M462 75L472 80L462 85M462 265L472 270L462 275"/>
<path d="M164 252L196 226M196 226l-8 2M196 226l-3 8" stroke="#2563eb"/>
<path d="M294 52L300 64L306 52M294 290L300 302L306 290" stroke="#2563eb"/>
<rect x="256" y="136" width="66" height="68" rx="6" stroke="#dc2626" stroke-dasharray="5 4"/>
<g fill="currentColor" stroke="none"><circle cx="300" cy="80" r="3"/><circle cx="300" cy="270" r="3"/><circle cx="180" cy="170" r="3"/><circle cx="400" cy="80" r="3"/><circle cx="400" cy="270" r="3"/>
<text x="312" y="36">From the VAS load</text><text x="312" y="322">To the VAS</text><text x="480" y="84">To the upper driver</text><text x="480" y="274">To the lower driver</text><text x="164" y="126" text-anchor="end">Upper arm</text><text x="164" y="202" text-anchor="end">Lower arm</text><text x="424" y="180">Capacitor</text></g>
<text x="152" y="245" text-anchor="end" fill="#2563eb" stroke="none">Trimmer</text><text x="330" y="150" fill="#dc2626" stroke="none">Sensor</text>
</svg>
{{< /circuit >}}

The transistor wants its own base-emitter voltage, about 0.62 V, across the lower arm. The same current flows through the upper arm, so the voltage there is larger in proportion. If the voltage across the whole circuit tries to rise, the base rises too. The transistor conducts more and pulls it back down.

It behaves like a diode with an adjustable voltage, which is why some call it a "rubber diode".

### It Is Also a Thermometer

The transistor's base-emitter voltage falls 2 mV for every degree. The divider multiplies that change along with the voltage. A multiplier set to four times V<sub>BE</sub> therefore falls about 8 mV per degree, the same as the four junctions it feeds.

**One transistor supplies both the voltage and the correction.** All that remains is to keep it at the same temperature as the junctions, and that turns out to be impossible.

### The Sensor Is Always Late

Heat leaves an output junction through its case, then an insulator, then the heatsink. The sensor is usually bolted to the heatsink, at the far end of that path:

{{< graphviz >}}
digraph heatpath {
  bgcolor="transparent";
  rankdir=LR;
  node [shape=box, style="rounded,filled", fillcolor="#ffffff", color="#2563eb", fontcolor="#1e293b", fontname="Helvetica,Arial,sans-serif", fontsize=12, margin="0.18,0.08"];
  edge [color="#2563eb", arrowsize=0.7];

  "Output junction\nmakes the heat" -> "Case\nfollows in seconds" -> "Heatsink\nfollows in minutes" -> "Air";
  "Heatsink\nfollows in minutes" -> "Bias sensor" [style=dashed];
}
{{< /graphviz >}}

Two errors follow, and they are different:

- **Lag** — the heatsink takes minutes to warm, and the sensor follows it.
- **A gap that never closes** — while a device gives off heat, its junction stays hotter than the heatsink. At 25 W and 1.5 °C/W, that is 37 °C, however long one waits.

An application note from ON Semiconductor (*published*) puts the warm-up time of the usual arrangement at up to 30 minutes. It adds that most designers set the bias slightly low to stay clear of runaway.

## Mathematical Model

### The Voltage

$$V_{bias} = V_{BE} \left( 1 + \frac{R_{upper}}{R_{lower}} \right)$$

For 2.53 V from a V<sub>BE</sub> of 0.62 V, the ratio in brackets is 4.1. With 1 kΩ below, the upper arm is about 3.1 kΩ. This ignores the base current, so the trimmer has a little more work to do.

The 2.53 V is made of four junctions at 0.62 V, plus 52 mV across the two emitter resistors. Only 52 mV of it describes the idle current directly. **The bias network controls a small number by setting a large one**, which is why it is so sensitive.

### What an Error Costs

| Error in the bias voltage | Idle current |
|---------------------------|--------------|
| −100 mV | 35 mA |
| −50 mV | 68 mA |
| 0 | 118 mA |
| +50 mV | 181 mA |
| +100 mV | 255 mA |
| +200 mV | 420 mA |
| +0.62 V, a whole junction | 1.25 A |

The last row is 110 W of heat from one channel at idle, before anything warms up and makes it worse.

### The Multiplier Is Not Perfect

If the VAS current changes, so does the voltage across the multiplier. Its slope is its internal resistance:

$$r_{bias} \approx \left( 1 + \frac{R_{upper}}{R_{lower}} \right) \frac{26 \text{ mV}}{I_C} + \frac{R_{upper}}{\beta}$$

With 5 mA from the VAS, a gain of 200, and the values above, that is about 39 Ω. A 10% rise in VAS current adds nearly 20 mV, and the idle current goes from 118 to 141 mA. The VAS current can drift that much with mains voltage or temperature, depending on its [current source]({{< relref "current-sources-and-mirrors" >}}).

The cure costs one resistor. Placed in the collector, with the output taken below it, a resistor equal to r<sub>bias</sub> drops exactly as much as the multiplier gains:

{{< circuit caption="Calculated for the running example, set to 118 mA with 5 mA from the VAS." >}}
<svg viewBox="0 0 600 288" width="600" role="img" aria-label="Idle current against VAS current: rises steeply with a plain multiplier, nearly flat with a collector resistor" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M60 40V240M185 40V240M310 40V240M435 40V240M560 40V240M60 240H560M60 200H560M60 160H560M60 120H560M60 80H560M60 40H560" stroke-width="0.8" opacity="0.25"/>
<path d="M60.0 209.8L70.0 207.7L80.0 205.5L90.0 203.3L100.0 201.0L110.0 198.7L120.0 196.3L130.0 193.9L140.0 191.5L150.0 189.0L160.0 186.5L170.0 183.9L180.0 181.3L190.0 178.7L200.0 176.1L210.0 173.4L220.0 170.7L230.0 168.0L240.0 165.3L250.0 162.5L260.0 159.7L270.0 156.9L280.0 154.1L290.0 151.3L300.0 148.5L310.0 145.6L320.0 142.7L330.0 139.9L340.0 137.0L350.0 134.1L360.0 131.2L370.0 128.3L380.0 125.4L390.0 122.4L400.0 119.5L410.0 116.6L420.0 113.6L430.0 110.7L440.0 107.7L450.0 104.8L460.0 101.8L470.0 98.9L480.0 95.9L490.0 93.0L500.0 90.0L510.0 87.0L520.0 84.1L530.0 81.1L540.0 78.2L550.0 75.2L560.0 72.2" stroke="#dc2626" stroke-width="2.2"/>
<path d="M60.0 159.4L70.0 158.1L80.0 156.9L90.0 155.8L100.0 154.7L110.0 153.8L120.0 152.9L130.0 152.0L140.0 151.3L150.0 150.5L160.0 149.9L170.0 149.3L180.0 148.7L190.0 148.2L200.0 147.8L210.0 147.4L220.0 147.0L230.0 146.7L240.0 146.4L250.0 146.2L260.0 146.0L270.0 145.9L280.0 145.7L290.0 145.7L300.0 145.6L310.0 145.6L320.0 145.6L330.0 145.7L340.0 145.7L350.0 145.8L360.0 146.0L370.0 146.1L380.0 146.3L390.0 146.5L400.0 146.7L410.0 147.0L420.0 147.3L430.0 147.6L440.0 147.9L450.0 148.2L460.0 148.6L470.0 149.0L480.0 149.3L490.0 149.8L500.0 150.2L510.0 150.6L520.0 151.1L530.0 151.5L540.0 152.0L550.0 152.5L560.0 153.0" stroke="#2563eb" stroke-width="2.2"/>
<text x="60" y="258" text-anchor="middle" fill="currentColor" stroke="none">3 mA</text>
<text x="185" y="258" text-anchor="middle" fill="currentColor" stroke="none">4 mA</text>
<text x="310" y="258" text-anchor="middle" fill="currentColor" stroke="none">5 mA</text>
<text x="435" y="258" text-anchor="middle" fill="currentColor" stroke="none">6 mA</text>
<text x="560" y="258" text-anchor="middle" fill="currentColor" stroke="none">7 mA</text>
<text x="52" y="244" text-anchor="end" fill="currentColor" stroke="none">0</text>
<text x="52" y="204" text-anchor="end" fill="currentColor" stroke="none">50 mA</text>
<text x="52" y="164" text-anchor="end" fill="currentColor" stroke="none">100 mA</text>
<text x="52" y="124" text-anchor="end" fill="currentColor" stroke="none">150 mA</text>
<text x="52" y="84" text-anchor="end" fill="currentColor" stroke="none">200 mA</text>
<text x="52" y="44" text-anchor="end" fill="currentColor" stroke="none">250 mA</text>
<text x="60" y="24" text-anchor="start" fill="currentColor" stroke="none">Output-stage idle current</text>
<text x="560" y="278" text-anchor="end" fill="currentColor" stroke="none">Current from the VAS</text>
<text x="70" y="60" text-anchor="start" fill="#dc2626" stroke="none">Plain multiplier</text>
<text x="70" y="78" text-anchor="start" fill="#2563eb" stroke="none">With 39 Ω in the collector</text>
</svg>
{{< /circuit >}}

### Will It Run Away?

*Class AB* derives a stability number, S. It is the share of one degree of extra warmth that returns after a trip around the loop, and runaway begins at 1. A sensor on the heatsink removes everything beyond the heatsink from that loop. What remains is the path from junction to heatsink:

$$S = \frac{2 \text{ mV/°C} \times V_{rail} \times R_{th(j-hs)}}{R_E + r_e}$$

| Case | Thermal resistance in the loop | S |
|------|-------------------------------|---|
| No tracking | 3.5 °C/W, junction to air | 0.72 |
| Tracked, good mounting | 1.5 °C/W | 0.31 |
| Tracked, poor mounting | 4 °C/W | 0.82 |
| Tracked, dry or loose | 6 °C/W | **1.23, runs away** |

The last row matters most in repair. **A perfect sensor on a perfect heatsink cannot protect a transistor that is not properly attached to it.** The transistor overheats, while the heatsink and the sensor on it show almost nothing unusual.

The first row looks safe and is not. S is worked out at 118 mA, where the output device's internal resistance still helps. As the current grows, that help disappears and S rises. The table also counts only the output junctions, while the drivers often warm on the same heatsink. **An S below 1 at the start is therefore no guarantee**, as the lab below shows.

## Circuit Topologies

- **Diode string** — two to four diodes in series. Simple and hard to break, with no adjustment. A small resistor in series is the usual trim.
- **V<sub>BE</sub> multiplier** — the standard. One transistor, adjustable, and easy to bolt to a heatsink.
- **Multiplier with a collector resistor** — the correction shown above.
- **Two-transistor multiplier** — a second transistor adds gain, so the voltage hardly changes with VAS current. It is a small feedback loop of its own and can oscillate.
- **Multiplier plus a fixed drop** — diodes or a reference kept at board temperature supply part of the voltage. The transistor supplies the rest, so less of the total follows the heatsink.
- **Multiplier with a thermistor** — a temperature-dependent resistor in the divider adds to the correction, or trims its size.
- **Diodes inside the output transistors** — the sensor shares a package with the junction it watches. ON Semiconductor's ThermalTrak parts did this, and its application note replaces the multiplier and trimmer with them entirely. The current datasheet for that family's NJL3281D and NJL1302D lists both as discontinued.

### Where the Sensor Belongs

It depends on which junctions set the idle current.

**Emitter followers.** The output devices' own junctions are in the bias path, and they are the ones that heat up. The sensor goes with them: on the heatsink between them, or better, on one of their cases.

**Compound (Sziklai) pairs.** Here only the *driver's* junction is in the path. The output device is inside a small feedback loop around the driver, so its V<sub>BE</sub> hardly matters. Elliott's *simulation*, with 1 Ω emitter resistors, shows the difference:

| Junctions warmed from 25 to 75 °C | Compound pair | Darlington |
|-----------------------------------|---------------|------------|
| None | 41 mA | 41 mA |
| Output device only | 44 mA | 87 mA |
| Driver only | 123 mA | 96 mA |
| Both | 126 mA | 148 mA |

Elliott concludes that the sensor of a compound stage must be in contact with the *driver*, and that this arrangement is the easier of the two to keep steady, because a driver gives off much less heat.

## In the Three Amplifiers

All three use a multiplier with one transistor. What they add to it differs. Values are *published*, and results are *calculated*.

| | Marantz 2275 | Onkyo A-8170 | Carver M-500t |
|---|---|---|---|
| Bias voltage | 1.2 V | 3.4 V | About 3.4 V |
| Junctions to cover | 2 | 6 | 6 |
| Extra temperature-sensitive part | A diode, called a varistor | Diodes in the upper arm | A thermistor in the upper arm |
| Trimmer sits in the | Lower arm | Upper arm | Lower arm |
| Capacitor across it | 0.1 µF | 0.022 µF | 1 µF |
| Warm-up before adjusting | Not stated | About 5 minutes | More than 5 minutes |

### The Marantz 2275

The low voltage confirms the [compound output stage]({{< relref "output-stage" >}}): only the two driver junctions need covering.

There is no resistor in the upper arm. A diode takes its place, so the bias is one transistor junction plus one diode, about 1.2 V. That falls by about 4 mV per degree, which suits two driver junctions.

The trimmer sets the current *through* that diode, and a diode's voltage changes very little with current. Halving the resistance adds only 18 to 36 mV. The adjustment is fine, and cannot go far wrong.

The manual says the sensing parts are coupled to the heatsink that carries the *output* transistors. By Elliott's argument they belong with the drivers. The two agree if the drivers are mounted close by, which the author's unit can settle.

### The Onkyo A-8170

Three emitter followers on each side make six junctions, and 3.4 V. The multiplier has 4.7 kΩ in its lower arm. The upper arm holds 6.2 kΩ, a 4.7 kΩ trimmer, and diodes.

Those diodes reduce the multiplication. Without them, the transistor would be multiplied 5.5 times and would fall about 11 mV per degree. If the diodes drop about 1.5 V in total, the transistor is multiplied only about three times, or 6 mV per degree (*inferred*; their forward voltage is not in the manual).

That makes sense. The output devices heat up the most, while the small first followers hardly do. A sensor that corrected for all six at the heatsink's temperature would correct too much. This is the *multiplier plus a fixed drop* from the list above, provided the diodes are on the circuit board and not on the heatsink.

### The Carver M-500t

The upper arm is 3.3 kΩ in series with a thermistor that has 560 Ω in parallel. The lower arm is 560 Ω plus a 500 Ω trimmer.

The parallel resistor limits the thermistor's influence. Between fully cold and fully hot, it can move the bias by no more than about 0.44 V. The manual does not give its type or position. It presumably falls in resistance as it warms, which lowers the bias (*inferred*).

### Which Way Does the Trimmer Fail?

Trimmers wear out, and the usual fault is a wiper that loses contact.

- **Trimmer in the lower arm.** An open wiper leaves the largest resistance, or opens the arm. The multiplication falls and the bias goes **down**. The amplifier sounds rough, and survives.
- **Trimmer in the upper arm.** An open wiper raises the multiplication and the bias goes **up**. If the whole arm opens, the transistor turns off, and nothing limits the voltage.

As drawn, the Marantz and the Carver fail safely and the Onkyo does not. In the Onkyo, a wiper that fails with the full 4.7 kΩ still in circuit adds about 0.16 V. If the arm opens completely, the VAS current drives the output devices fully on. **The Onkyo's trimmer deserves replacement on suspicion, not on failure.**

## Design Trade-offs

| Choice | Gains | Costs |
|--------|-------|-------|
| Sensor on the heatsink | Easy to mount; protects against slow runaway | Blind to the junctions |
| Sensor on an output device's case | Closer and quicker | Awkward to mount and insulate; can correct too much |
| Full multiplication | Covers every junction | Corrects too much if the drivers stay cool |
| Reduced multiplication | Matches the junctions that really heat up | Has to be worked out for each layout |
| Larger emitter resistors | Forgives errors in everything above | More loss, and more change in gain at the crossover |
| Low bias setting | Margin against runaway | More crossover distortion |

Correcting too much is the safer mistake. The current falls when the amplifier is hot, and the penalty is distortion. Correcting too little can end in smoke.

## Simulation

One channel of the running example, idling at 118 mA. After ten minutes it plays loudly for ten more, giving off 40 W of signal heat, and then goes quiet. The curves show the idle current that the bias network is asking for:

{{< circuit caption="Calculated. Heatsink 1 °C/W and 500 J/°C, junction to heatsink 1.5 °C/W per device, sensor on the heatsink. The heat is averaged; single cycles are not followed." >}}
<svg viewBox="0 0 600 292" width="600" role="img" aria-label="Idle current through ten loud minutes: rises with all sensors, and falls well below its setting afterward when the drivers stay cool" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M185 40H310V240H185Z" fill="currentColor" opacity="0.08" stroke="none"/>
<path d="M60 40V240M185 40V240M310 40V240M435 40V240M560 40V240M60 240H560M60 207H560M60 173H560M60 140H560M60 107H560M60 73H560M60 40H560" stroke-width="0.8" opacity="0.25"/>
<path d="M60.0 161.3L60.6 161.3L61.2 161.3L61.9 161.3L62.5 161.3L63.1 161.3L63.8 161.3L64.4 161.3L65.0 161.3L65.6 161.3L66.2 161.3L66.9 161.3L67.5 161.3L68.1 161.3L68.8 161.3L69.4 161.3L70.0 161.3L70.6 161.3L71.2 161.3L71.9 161.3L72.5 161.3L73.1 161.3L73.8 161.3L74.4 161.3L75.0 161.3L75.6 161.3L76.2 161.3L76.9 161.3L77.5 161.3L78.1 161.3L78.8 161.3L79.4 161.3L80.0 161.3L80.6 161.3L81.2 161.3L81.9 161.3L82.5 161.3L83.1 161.3L83.8 161.3L84.4 161.3L85.0 161.3L85.6 161.3L86.2 161.3L86.9 161.3L87.5 161.3L88.1 161.3L88.8 161.3L89.4 161.3L90.0 161.3L90.6 161.3L91.2 161.3L91.9 161.3L92.5 161.3L93.1 161.3L93.8 161.3L94.4 161.3L95.0 161.3L95.6 161.3L96.2 161.3L96.9 161.3L97.5 161.3L98.1 161.3L98.8 161.3L99.4 161.3L100.0 161.3L100.6 161.3L101.2 161.3L101.9 161.3L102.5 161.3L103.1 161.3L103.8 161.3L104.4 161.3L105.0 161.3L105.6 161.3L106.2 161.3L106.9 161.3L107.5 161.3L108.1 161.3L108.8 161.3L109.4 161.3L110.0 161.3L110.6 161.3L111.2 161.3L111.9 161.3L112.5 161.3L113.1 161.3L113.8 161.3L114.4 161.3L115.0 161.3L115.6 161.3L116.2 161.3L116.9 161.3L117.5 161.3L118.1 161.3L118.8 161.3L119.4 161.3L120.0 161.3L120.6 161.3L121.2 161.3L121.9 161.3L122.5 161.3L123.1 161.3L123.8 161.3L124.4 161.3L125.0 161.3L125.6 161.3L126.2 161.3L126.9 161.3L127.5 161.3L128.1 161.3L128.8 161.3L129.4 161.3L130.0 161.3L130.6 161.3L131.2 161.3L131.9 161.3L132.5 161.3L133.1 161.3L133.8 161.3L134.4 161.3L135.0 161.3L135.6 161.3L136.2 161.3L136.9 161.3L137.5 161.3L138.1 161.3L138.8 161.3L139.4 161.3L140.0 161.3L140.6 161.3L141.2 161.3L141.9 161.3L142.5 161.3L143.1 161.3L143.8 161.3L144.4 161.3L145.0 161.3L145.6 161.3L146.2 161.3L146.9 161.3L147.5 161.3L148.1 161.3L148.8 161.3L149.4 161.3L150.0 161.3L150.6 161.3L151.2 161.3L151.9 161.3L152.5 161.3L153.1 161.3L153.8 161.3L154.4 161.3L155.0 161.3L155.6 161.3L156.2 161.3L156.9 161.3L157.5 161.3L158.1 161.3L158.8 161.3L159.4 161.3L160.0 161.3L160.6 161.3L161.2 161.3L161.9 161.3L162.5 161.3L163.1 161.3L163.8 161.3L164.4 161.3L165.0 161.3L165.6 161.3L166.2 161.3L166.9 161.3L167.5 161.3L168.1 161.3L168.8 161.3L169.4 161.3L170.0 161.3L170.6 161.3L171.2 161.3L171.9 161.3L172.5 161.3L173.1 161.3L173.8 161.3L174.4 161.3L175.0 161.3L175.6 161.3L176.2 161.3L176.9 161.3L177.5 161.3L178.1 161.3L178.8 161.3L179.4 161.3L180.0 161.3L180.6 161.3L181.2 161.3L181.9 161.3L182.5 161.3L183.1 161.3L183.8 161.3L184.4 161.3L185.0 132.6L185.6 72.1L186.2 60.4L186.9 54.9L187.5 51.9L188.1 50.0L188.8 48.7L189.4 47.6L190.0 46.7L190.6 46.0L191.2 45.4L191.9 44.8L192.5 44.4L193.1 44.0L193.8 43.7L194.4 43.5L195.0 43.3L195.6 43.1L196.2 43.0L196.9 42.9L197.5 42.8L198.1 42.7L198.8 42.7L199.4 42.6L200.0 42.6L200.6 42.6L201.2 42.6L201.9 42.7L202.5 42.7L203.1 42.7L203.8 42.8L204.4 42.8L205.0 42.9L205.6 42.9L206.2 43.0L206.9 43.0L207.5 43.1L208.1 43.1L208.8 43.2L209.4 43.3L210.0 43.3L210.6 43.4L211.2 43.4L211.9 43.5L212.5 43.6L213.1 43.6L213.8 43.7L214.4 43.8L215.0 43.8L215.6 43.9L216.2 44.0L216.9 44.0L217.5 44.1L218.1 44.2L218.8 44.2L219.4 44.3L220.0 44.4L220.6 44.4L221.2 44.5L221.9 44.5L222.5 44.6L223.1 44.7L223.8 44.7L224.4 44.8L225.0 44.8L225.6 44.9L226.2 45.0L226.9 45.0L227.5 45.1L228.1 45.2L228.8 45.2L229.4 45.3L230.0 45.3L230.6 45.4L231.2 45.4L231.9 45.5L232.5 45.6L233.1 45.6L233.8 45.7L234.4 45.7L235.0 45.8L235.6 45.8L236.2 45.9L236.9 45.9L237.5 46.0L238.1 46.1L238.8 46.1L239.4 46.2L240.0 46.2L240.6 46.3L241.2 46.3L241.9 46.4L242.5 46.4L243.1 46.5L243.8 46.5L244.4 46.6L245.0 46.6L245.6 46.7L246.2 46.7L246.9 46.8L247.5 46.8L248.1 46.9L248.8 46.9L249.4 47.0L250.0 47.0L250.6 47.1L251.2 47.1L251.9 47.2L252.5 47.2L253.1 47.3L253.8 47.3L254.4 47.4L255.0 47.4L255.6 47.4L256.2 47.5L256.9 47.5L257.5 47.6L258.1 47.6L258.8 47.7L259.4 47.7L260.0 47.8L260.6 47.8L261.2 47.8L261.9 47.9L262.5 47.9L263.1 48.0L263.8 48.0L264.4 48.1L265.0 48.1L265.6 48.1L266.2 48.2L266.9 48.2L267.5 48.3L268.1 48.3L268.8 48.3L269.4 48.4L270.0 48.4L270.6 48.5L271.2 48.5L271.9 48.5L272.5 48.6L273.1 48.6L273.8 48.7L274.4 48.7L275.0 48.7L275.6 48.8L276.2 48.8L276.9 48.9L277.5 48.9L278.1 48.9L278.8 49.0L279.4 49.0L280.0 49.0L280.6 49.1L281.2 49.1L281.9 49.1L282.5 49.2L283.1 49.2L283.8 49.2L284.4 49.3L285.0 49.3L285.6 49.3L286.2 49.4L286.9 49.4L287.5 49.5L288.1 49.5L288.8 49.5L289.4 49.5L290.0 49.6L290.6 49.6L291.2 49.6L291.9 49.7L292.5 49.7L293.1 49.7L293.8 49.8L294.4 49.8L295.0 49.8L295.6 49.9L296.2 49.9L296.9 49.9L297.5 50.0L298.1 50.0L298.8 50.0L299.4 50.1L300.0 50.1L300.6 50.1L301.2 50.1L301.9 50.2L302.5 50.2L303.1 50.2L303.8 50.3L304.4 50.3L305.0 50.3L305.6 50.3L306.2 50.4L306.9 50.4L307.5 50.4L308.1 50.5L308.8 50.5L309.4 50.5L310.0 74.5L310.6 140.4L311.2 151.6L311.9 156.8L312.5 159.7L313.1 161.5L313.8 162.8L314.4 163.8L315.0 164.6L315.6 165.2L316.2 165.8L316.9 166.3L317.5 166.7L318.1 167.0L318.8 167.3L319.4 167.6L320.0 167.8L320.6 168.0L321.2 168.1L321.9 168.2L322.5 168.3L323.1 168.4L323.8 168.5L324.4 168.5L325.0 168.5L325.6 168.6L326.2 168.6L326.9 168.6L327.5 168.6L328.1 168.6L328.8 168.6L329.4 168.6L330.0 168.5L330.6 168.5L331.2 168.5L331.9 168.5L332.5 168.4L333.1 168.4L333.8 168.4L334.4 168.3L335.0 168.3L335.6 168.3L336.2 168.2L336.9 168.2L337.5 168.2L338.1 168.1L338.8 168.1L339.4 168.1L340.0 168.0L340.6 168.0L341.2 168.0L341.9 167.9L342.5 167.9L343.1 167.8L343.8 167.8L344.4 167.8L345.0 167.7L345.6 167.7L346.2 167.7L346.9 167.6L347.5 167.6L348.1 167.5L348.8 167.5L349.4 167.5L350.0 167.4L350.6 167.4L351.2 167.4L351.9 167.3L352.5 167.3L353.1 167.3L353.8 167.2L354.4 167.2L355.0 167.2L355.6 167.1L356.2 167.1L356.9 167.0L357.5 167.0L358.1 167.0L358.8 166.9L359.4 166.9L360.0 166.9L360.6 166.8L361.2 166.8L361.9 166.8L362.5 166.8L363.1 166.7L363.8 166.7L364.4 166.7L365.0 166.6L365.6 166.6L366.2 166.6L366.9 166.5L367.5 166.5L368.1 166.5L368.8 166.4L369.4 166.4L370.0 166.4L370.6 166.3L371.2 166.3L371.9 166.3L372.5 166.3L373.1 166.2L373.8 166.2L374.4 166.2L375.0 166.1L375.6 166.1L376.2 166.1L376.9 166.1L377.5 166.0L378.1 166.0L378.8 166.0L379.4 165.9L380.0 165.9L380.6 165.9L381.2 165.9L381.9 165.8L382.5 165.8L383.1 165.8L383.8 165.8L384.4 165.7L385.0 165.7L385.6 165.7L386.2 165.6L386.9 165.6L387.5 165.6L388.1 165.6L388.8 165.5L389.4 165.5L390.0 165.5L390.6 165.5L391.2 165.4L391.9 165.4L392.5 165.4L393.1 165.4L393.8 165.3L394.4 165.3L395.0 165.3L395.6 165.3L396.2 165.3L396.9 165.2L397.5 165.2L398.1 165.2L398.8 165.2L399.4 165.1L400.0 165.1L400.6 165.1L401.2 165.1L401.9 165.0L402.5 165.0L403.1 165.0L403.8 165.0L404.4 165.0L405.0 164.9L405.6 164.9L406.2 164.9L406.9 164.9L407.5 164.9L408.1 164.8L408.8 164.8L409.4 164.8L410.0 164.8L410.6 164.7L411.2 164.7L411.9 164.7L412.5 164.7L413.1 164.7L413.8 164.6L414.4 164.6L415.0 164.6L415.6 164.6L416.2 164.6L416.9 164.5L417.5 164.5L418.1 164.5L418.8 164.5L419.4 164.5L420.0 164.5L420.6 164.4L421.2 164.4L421.9 164.4L422.5 164.4L423.1 164.4L423.8 164.3L424.4 164.3L425.0 164.3L425.6 164.3L426.2 164.3L426.9 164.3L427.5 164.2L428.1 164.2L428.8 164.2L429.4 164.2L430.0 164.2L430.6 164.1L431.2 164.1L431.9 164.1L432.5 164.1L433.1 164.1L433.8 164.1L434.4 164.0L435.0 164.0L435.6 164.0L436.2 164.0L436.9 164.0L437.5 164.0L438.1 163.9L438.8 163.9L439.4 163.9L440.0 163.9L440.6 163.9L441.2 163.9L441.9 163.9L442.5 163.8L443.1 163.8L443.8 163.8L444.4 163.8L445.0 163.8L445.6 163.8L446.2 163.8L446.9 163.7L447.5 163.7L448.1 163.7L448.8 163.7L449.4 163.7L450.0 163.7L450.6 163.7L451.2 163.6L451.9 163.6L452.5 163.6L453.1 163.6L453.8 163.6L454.4 163.6L455.0 163.6L455.6 163.5L456.2 163.5L456.9 163.5L457.5 163.5L458.1 163.5L458.8 163.5L459.4 163.5L460.0 163.4L460.6 163.4L461.2 163.4L461.9 163.4L462.5 163.4L463.1 163.4L463.7 163.4L464.4 163.4L465.0 163.3L465.6 163.3L466.2 163.3L466.9 163.3L467.5 163.3L468.1 163.3L468.8 163.3L469.4 163.3L470.0 163.3L470.6 163.2L471.2 163.2L471.9 163.2L472.5 163.2L473.1 163.2L473.8 163.2L474.4 163.2L475.0 163.2L475.6 163.2L476.2 163.1L476.9 163.1L477.5 163.1L478.1 163.1L478.8 163.1L479.4 163.1L480.0 163.1L480.6 163.1L481.2 163.1L481.9 163.0L482.5 163.0L483.1 163.0L483.8 163.0L484.4 163.0L485.0 163.0L485.6 163.0L486.2 163.0L486.9 163.0L487.5 163.0L488.1 162.9L488.8 162.9L489.4 162.9L490.0 162.9L490.6 162.9L491.2 162.9L491.9 162.9L492.5 162.9L493.1 162.9L493.8 162.9L494.4 162.8L495.0 162.8L495.6 162.8L496.2 162.8L496.9 162.8L497.5 162.8L498.1 162.8L498.8 162.8L499.4 162.8L500.0 162.8L500.6 162.8L501.2 162.7L501.9 162.7L502.5 162.7L503.1 162.7L503.8 162.7L504.4 162.7L505.0 162.7L505.6 162.7L506.2 162.7L506.9 162.7L507.5 162.7L508.1 162.7L508.8 162.6L509.4 162.6L510.0 162.6L510.6 162.6L511.2 162.6L511.9 162.6L512.5 162.6L513.1 162.6L513.8 162.6L514.4 162.6L515.0 162.6L515.6 162.6L516.2 162.6L516.9 162.5L517.5 162.5L518.1 162.5L518.8 162.5L519.4 162.5L520.0 162.5L520.6 162.5L521.2 162.5L521.9 162.5L522.5 162.5L523.1 162.5L523.8 162.5L524.4 162.5L525.0 162.5L525.6 162.4L526.2 162.4L526.9 162.4L527.5 162.4L528.1 162.4L528.8 162.4L529.4 162.4L530.0 162.4L530.6 162.4L531.2 162.4L531.9 162.4L532.5 162.4L533.1 162.4L533.8 162.4L534.4 162.4L535.0 162.4L535.6 162.3L536.2 162.3L536.9 162.3L537.5 162.3L538.1 162.3L538.8 162.3L539.4 162.3L540.0 162.3L540.6 162.3L541.2 162.3L541.9 162.3L542.5 162.3L543.1 162.3L543.8 162.3L544.4 162.3L545.0 162.3L545.6 162.3L546.2 162.2L546.9 162.2L547.5 162.2L548.1 162.2L548.8 162.2L549.4 162.2L550.0 162.2L550.6 162.2L551.2 162.2L551.9 162.2L552.5 162.2L553.1 162.2L553.8 162.2L554.4 162.2L555.0 162.2L555.6 162.2L556.2 162.2L556.9 162.2L557.5 162.2L558.1 162.1L558.8 162.1L559.4 162.1" stroke="#2563eb" stroke-width="2.2"/>
<path d="M60.0 161.3L60.6 161.3L61.2 161.3L61.9 161.3L62.5 161.3L63.1 161.3L63.8 161.3L64.4 161.3L65.0 161.3L65.6 161.3L66.2 161.3L66.9 161.3L67.5 161.3L68.1 161.3L68.8 161.3L69.4 161.3L70.0 161.3L70.6 161.3L71.2 161.3L71.9 161.3L72.5 161.3L73.1 161.3L73.8 161.3L74.4 161.3L75.0 161.3L75.6 161.3L76.2 161.3L76.9 161.3L77.5 161.3L78.1 161.3L78.8 161.3L79.4 161.3L80.0 161.3L80.6 161.3L81.2 161.3L81.9 161.3L82.5 161.3L83.1 161.3L83.8 161.3L84.4 161.3L85.0 161.3L85.6 161.3L86.2 161.3L86.9 161.3L87.5 161.3L88.1 161.3L88.8 161.3L89.4 161.3L90.0 161.3L90.6 161.3L91.2 161.3L91.9 161.3L92.5 161.3L93.1 161.3L93.8 161.3L94.4 161.3L95.0 161.3L95.6 161.3L96.2 161.3L96.9 161.3L97.5 161.3L98.1 161.3L98.8 161.3L99.4 161.3L100.0 161.3L100.6 161.3L101.2 161.3L101.9 161.3L102.5 161.3L103.1 161.3L103.8 161.3L104.4 161.3L105.0 161.3L105.6 161.3L106.2 161.3L106.9 161.3L107.5 161.3L108.1 161.3L108.8 161.3L109.4 161.3L110.0 161.3L110.6 161.3L111.2 161.3L111.9 161.3L112.5 161.3L113.1 161.3L113.8 161.3L114.4 161.3L115.0 161.3L115.6 161.3L116.2 161.3L116.9 161.3L117.5 161.3L118.1 161.3L118.8 161.3L119.4 161.3L120.0 161.3L120.6 161.3L121.2 161.3L121.9 161.3L122.5 161.3L123.1 161.3L123.8 161.3L124.4 161.3L125.0 161.3L125.6 161.3L126.2 161.3L126.9 161.3L127.5 161.3L128.1 161.3L128.8 161.3L129.4 161.3L130.0 161.3L130.6 161.3L131.2 161.3L131.9 161.3L132.5 161.3L133.1 161.3L133.8 161.3L134.4 161.3L135.0 161.3L135.6 161.3L136.2 161.3L136.9 161.3L137.5 161.3L138.1 161.3L138.8 161.3L139.4 161.3L140.0 161.3L140.6 161.3L141.2 161.3L141.9 161.3L142.5 161.3L143.1 161.3L143.8 161.3L144.4 161.3L145.0 161.3L145.6 161.3L146.2 161.3L146.9 161.3L147.5 161.3L148.1 161.3L148.8 161.3L149.4 161.3L150.0 161.3L150.6 161.3L151.2 161.3L151.9 161.3L152.5 161.3L153.1 161.3L153.8 161.3L154.4 161.3L155.0 161.3L155.6 161.3L156.2 161.3L156.9 161.3L157.5 161.3L158.1 161.3L158.8 161.3L159.4 161.3L160.0 161.3L160.6 161.3L161.2 161.3L161.9 161.3L162.5 161.3L163.1 161.3L163.8 161.3L164.4 161.3L165.0 161.3L165.6 161.3L166.2 161.3L166.9 161.3L167.5 161.3L168.1 161.3L168.8 161.3L169.4 161.3L170.0 161.3L170.6 161.3L171.2 161.3L171.9 161.3L172.5 161.3L173.1 161.3L173.8 161.3L174.4 161.3L175.0 161.3L175.6 161.3L176.2 161.3L176.9 161.3L177.5 161.3L178.1 161.3L178.8 161.3L179.4 161.3L180.0 161.3L180.6 161.3L181.2 161.3L181.9 161.3L182.5 161.3L183.1 161.3L183.8 161.3L184.4 161.3L185.0 132.6L185.6 72.5L186.2 61.6L186.9 57.1L187.5 55.2L188.1 54.4L188.8 54.1L189.4 54.2L190.0 54.4L190.6 54.8L191.2 55.2L191.9 55.8L192.5 56.4L193.1 57.1L193.8 57.9L194.4 58.7L195.0 59.5L195.6 60.4L196.2 61.2L196.9 62.1L197.5 63.1L198.1 64.0L198.8 64.9L199.4 65.9L200.0 66.8L200.6 67.8L201.2 68.7L201.9 69.7L202.5 70.6L203.1 71.6L203.8 72.5L204.4 73.5L205.0 74.4L205.6 75.4L206.2 76.3L206.9 77.2L207.5 78.1L208.1 79.0L208.8 79.9L209.4 80.8L210.0 81.7L210.6 82.6L211.2 83.4L211.9 84.3L212.5 85.2L213.1 86.0L213.8 86.8L214.4 87.7L215.0 88.5L215.6 89.3L216.2 90.1L216.9 90.9L217.5 91.7L218.1 92.5L218.8 93.3L219.4 94.1L220.0 94.8L220.6 95.6L221.2 96.3L221.9 97.1L222.5 97.8L223.1 98.6L223.8 99.3L224.4 100.0L225.0 100.7L225.6 101.4L226.2 102.1L226.9 102.8L227.5 103.5L228.1 104.2L228.8 104.8L229.4 105.5L230.0 106.2L230.6 106.8L231.2 107.5L231.9 108.1L232.5 108.8L233.1 109.4L233.8 110.0L234.4 110.6L235.0 111.2L235.6 111.8L236.2 112.4L236.9 113.0L237.5 113.6L238.1 114.2L238.8 114.8L239.4 115.4L240.0 115.9L240.6 116.5L241.2 117.1L241.9 117.6L242.5 118.2L243.1 118.7L243.8 119.2L244.4 119.8L245.0 120.3L245.6 120.8L246.2 121.3L246.9 121.9L247.5 122.4L248.1 122.9L248.8 123.4L249.4 123.9L250.0 124.4L250.6 124.8L251.2 125.3L251.9 125.8L252.5 126.3L253.1 126.7L253.8 127.2L254.4 127.7L255.0 128.1L255.6 128.6L256.2 129.0L256.9 129.5L257.5 129.9L258.1 130.4L258.8 130.8L259.4 131.2L260.0 131.6L260.6 132.1L261.2 132.5L261.9 132.9L262.5 133.3L263.1 133.7L263.8 134.1L264.4 134.5L265.0 134.9L265.6 135.3L266.2 135.7L266.9 136.1L267.5 136.4L268.1 136.8L268.8 137.2L269.4 137.6L270.0 137.9L270.6 138.3L271.2 138.7L271.9 139.0L272.5 139.4L273.1 139.7L273.8 140.1L274.4 140.4L275.0 140.8L275.6 141.1L276.2 141.4L276.9 141.8L277.5 142.1L278.1 142.4L278.8 142.8L279.4 143.1L280.0 143.4L280.6 143.7L281.2 144.0L281.9 144.4L282.5 144.7L283.1 145.0L283.8 145.3L284.4 145.6L285.0 145.9L285.6 146.2L286.2 146.5L286.9 146.8L287.5 147.0L288.1 147.3L288.8 147.6L289.4 147.9L290.0 148.2L290.6 148.4L291.2 148.7L291.9 149.0L292.5 149.3L293.1 149.5L293.8 149.8L294.4 150.1L295.0 150.3L295.6 150.6L296.2 150.8L296.9 151.1L297.5 151.3L298.1 151.6L298.8 151.8L299.4 152.1L300.0 152.3L300.6 152.6L301.2 152.8L301.9 153.0L302.5 153.3L303.1 153.5L303.8 153.7L304.4 154.0L305.0 154.2L305.6 154.4L306.2 154.6L306.9 154.9L307.5 155.1L308.1 155.3L308.8 155.5L309.4 155.7L310.0 177.4L310.6 217.0L311.2 220.7L311.9 222.1L312.5 222.7L313.1 223.0L313.8 223.1L314.4 223.2L315.0 223.2L315.6 223.1L316.2 223.1L316.9 223.0L317.5 222.9L318.1 222.8L318.8 222.6L319.4 222.5L320.0 222.3L320.6 222.2L321.2 222.0L321.9 221.8L322.5 221.6L323.1 221.4L323.8 221.2L324.4 221.0L325.0 220.8L325.6 220.5L326.2 220.3L326.9 220.1L327.5 219.9L328.1 219.6L328.8 219.4L329.4 219.1L330.0 218.9L330.6 218.7L331.2 218.4L331.9 218.2L332.5 217.9L333.1 217.7L333.8 217.4L334.4 217.2L335.0 216.9L335.6 216.7L336.2 216.4L336.9 216.1L337.5 215.9L338.1 215.6L338.8 215.4L339.4 215.1L340.0 214.8L340.6 214.6L341.2 214.3L341.9 214.1L342.5 213.8L343.1 213.5L343.8 213.3L344.4 213.0L345.0 212.7L345.6 212.5L346.2 212.2L346.9 211.9L347.5 211.7L348.1 211.4L348.8 211.1L349.4 210.9L350.0 210.6L350.6 210.3L351.2 210.1L351.9 209.8L352.5 209.5L353.1 209.3L353.8 209.0L354.4 208.7L355.0 208.5L355.6 208.2L356.2 207.9L356.9 207.7L357.5 207.4L358.1 207.1L358.8 206.9L359.4 206.6L360.0 206.3L360.6 206.1L361.2 205.8L361.9 205.5L362.5 205.3L363.1 205.0L363.8 204.7L364.4 204.5L365.0 204.2L365.6 203.9L366.2 203.7L366.9 203.4L367.5 203.1L368.1 202.9L368.8 202.6L369.4 202.4L370.0 202.1L370.6 201.8L371.2 201.6L371.9 201.3L372.5 201.1L373.1 200.8L373.8 200.5L374.4 200.3L375.0 200.0L375.6 199.8L376.2 199.5L376.9 199.3L377.5 199.0L378.1 198.8L378.8 198.5L379.4 198.3L380.0 198.0L380.6 197.8L381.2 197.5L381.9 197.3L382.5 197.0L383.1 196.8L383.8 196.5L384.4 196.3L385.0 196.0L385.6 195.8L386.2 195.5L386.9 195.3L387.5 195.1L388.1 194.8L388.8 194.6L389.4 194.3L390.0 194.1L390.6 193.9L391.2 193.6L391.9 193.4L392.5 193.2L393.1 192.9L393.8 192.7L394.4 192.5L395.0 192.2L395.6 192.0L396.2 191.8L396.9 191.6L397.5 191.3L398.1 191.1L398.8 190.9L399.4 190.7L400.0 190.5L400.6 190.2L401.2 190.0L401.9 189.8L402.5 189.6L403.1 189.4L403.8 189.2L404.4 188.9L405.0 188.7L405.6 188.5L406.2 188.3L406.9 188.1L407.5 187.9L408.1 187.7L408.8 187.5L409.4 187.3L410.0 187.1L410.6 186.9L411.2 186.7L411.9 186.5L412.5 186.3L413.1 186.1L413.8 185.9L414.4 185.7L415.0 185.5L415.6 185.3L416.2 185.1L416.9 184.9L417.5 184.7L418.1 184.6L418.8 184.4L419.4 184.2L420.0 184.0L420.6 183.8L421.2 183.6L421.9 183.4L422.5 183.3L423.1 183.1L423.8 182.9L424.4 182.7L425.0 182.6L425.6 182.4L426.2 182.2L426.9 182.0L427.5 181.9L428.1 181.7L428.8 181.5L429.4 181.4L430.0 181.2L430.6 181.0L431.2 180.9L431.9 180.7L432.5 180.5L433.1 180.4L433.8 180.2L434.4 180.1L435.0 179.9L435.6 179.7L436.2 179.6L436.9 179.4L437.5 179.3L438.1 179.1L438.8 179.0L439.4 178.8L440.0 178.7L440.6 178.5L441.2 178.4L441.9 178.2L442.5 178.1L443.1 178.0L443.8 177.8L444.4 177.7L445.0 177.5L445.6 177.4L446.2 177.3L446.9 177.1L447.5 177.0L448.1 176.8L448.8 176.7L449.4 176.6L450.0 176.4L450.6 176.3L451.2 176.2L451.9 176.1L452.5 175.9L453.1 175.8L453.8 175.7L454.4 175.5L455.0 175.4L455.6 175.3L456.2 175.2L456.9 175.1L457.5 174.9L458.1 174.8L458.8 174.7L459.4 174.6L460.0 174.5L460.6 174.3L461.2 174.2L461.9 174.1L462.5 174.0L463.1 173.9L463.7 173.8L464.4 173.7L465.0 173.6L465.6 173.4L466.2 173.3L466.9 173.2L467.5 173.1L468.1 173.0L468.8 172.9L469.4 172.8L470.0 172.7L470.6 172.6L471.2 172.5L471.9 172.4L472.5 172.3L473.1 172.2L473.8 172.1L474.4 172.0L475.0 171.9L475.6 171.8L476.2 171.7L476.9 171.6L477.5 171.5L478.1 171.4L478.8 171.3L479.4 171.3L480.0 171.2L480.6 171.1L481.2 171.0L481.9 170.9L482.5 170.8L483.1 170.7L483.8 170.6L484.4 170.6L485.0 170.5L485.6 170.4L486.2 170.3L486.9 170.2L487.5 170.1L488.1 170.1L488.8 170.0L489.4 169.9L490.0 169.8L490.6 169.7L491.2 169.7L491.9 169.6L492.5 169.5L493.1 169.4L493.8 169.4L494.4 169.3L495.0 169.2L495.6 169.1L496.2 169.1L496.9 169.0L497.5 168.9L498.1 168.9L498.8 168.8L499.4 168.7L500.0 168.7L500.6 168.6L501.2 168.5L501.9 168.5L502.5 168.4L503.1 168.3L503.8 168.3L504.4 168.2L505.0 168.1L505.6 168.1L506.2 168.0L506.9 167.9L507.5 167.9L508.1 167.8L508.8 167.8L509.4 167.7L510.0 167.6L510.6 167.6L511.2 167.5L511.9 167.5L512.5 167.4L513.1 167.3L513.8 167.3L514.4 167.2L515.0 167.2L515.6 167.1L516.2 167.1L516.9 167.0L517.5 167.0L518.1 166.9L518.8 166.9L519.4 166.8L520.0 166.8L520.6 166.7L521.2 166.7L521.9 166.6L522.5 166.6L523.1 166.5L523.8 166.5L524.4 166.4L525.0 166.4L525.6 166.3L526.2 166.3L526.9 166.2L527.5 166.2L528.1 166.1L528.8 166.1L529.4 166.0L530.0 166.0L530.6 165.9L531.2 165.9L531.9 165.9L532.5 165.8L533.1 165.8L533.8 165.7L534.4 165.7L535.0 165.6L535.6 165.6L536.2 165.6L536.9 165.5L537.5 165.5L538.1 165.4L538.8 165.4L539.4 165.4L540.0 165.3L540.6 165.3L541.2 165.3L541.9 165.2L542.5 165.2L543.1 165.1L543.8 165.1L544.4 165.1L545.0 165.0L545.6 165.0L546.2 165.0L546.9 164.9L547.5 164.9L548.1 164.9L548.8 164.8L549.4 164.8L550.0 164.8L550.6 164.7L551.2 164.7L551.9 164.7L552.5 164.6L553.1 164.6L553.8 164.6L554.4 164.5L555.0 164.5L555.6 164.5L556.2 164.4L556.9 164.4L557.5 164.4L558.1 164.4L558.8 164.3L559.4 164.3" stroke="#dc2626" stroke-width="2.2"/>
<path d="M60.0 161.3L60.6 161.3L61.2 161.3L61.9 161.3L62.5 161.3L63.1 161.3L63.8 161.3L64.4 161.3L65.0 161.3L65.6 161.3L66.2 161.3L66.9 161.3L67.5 161.3L68.1 161.3L68.8 161.3L69.4 161.3L70.0 161.3L70.6 161.3L71.2 161.3L71.9 161.3L72.5 161.3L73.1 161.3L73.8 161.3L74.4 161.3L75.0 161.3L75.6 161.3L76.2 161.3L76.9 161.3L77.5 161.3L78.1 161.3L78.8 161.3L79.4 161.3L80.0 161.3L80.6 161.3L81.2 161.3L81.9 161.3L82.5 161.3L83.1 161.3L83.8 161.3L84.4 161.3L85.0 161.3L85.6 161.3L86.2 161.3L86.9 161.3L87.5 161.3L88.1 161.3L88.8 161.3L89.4 161.3L90.0 161.3L90.6 161.3L91.2 161.3L91.9 161.3L92.5 161.3L93.1 161.3L93.8 161.3L94.4 161.3L95.0 161.3L95.6 161.3L96.2 161.3L96.9 161.3L97.5 161.3L98.1 161.3L98.8 161.3L99.4 161.3L100.0 161.3L100.6 161.3L101.2 161.3L101.9 161.3L102.5 161.3L103.1 161.3L103.8 161.3L104.4 161.3L105.0 161.3L105.6 161.3L106.2 161.3L106.9 161.3L107.5 161.3L108.1 161.3L108.8 161.3L109.4 161.3L110.0 161.3L110.6 161.3L111.2 161.3L111.9 161.3L112.5 161.3L113.1 161.3L113.8 161.3L114.4 161.3L115.0 161.3L115.6 161.3L116.2 161.3L116.9 161.3L117.5 161.3L118.1 161.3L118.8 161.3L119.4 161.3L120.0 161.3L120.6 161.3L121.2 161.3L121.9 161.3L122.5 161.3L123.1 161.3L123.8 161.3L124.4 161.3L125.0 161.3L125.6 161.3L126.2 161.3L126.9 161.3L127.5 161.3L128.1 161.3L128.8 161.3L129.4 161.3L130.0 161.3L130.6 161.3L131.2 161.3L131.9 161.3L132.5 161.3L133.1 161.3L133.8 161.3L134.4 161.3L135.0 161.3L135.6 161.3L136.2 161.3L136.9 161.3L137.5 161.3L138.1 161.3L138.8 161.3L139.4 161.3L140.0 161.3L140.6 161.3L141.2 161.3L141.9 161.3L142.5 161.3L143.1 161.3L143.8 161.3L144.4 161.3L145.0 161.3L145.6 161.3L146.2 161.3L146.9 161.3L147.5 161.3L148.1 161.3L148.8 161.3L149.4 161.3L150.0 161.3L150.6 161.3L151.2 161.3L151.9 161.3L152.5 161.3L153.1 161.3L153.8 161.3L154.4 161.3L155.0 161.3L155.6 161.3L156.2 161.3L156.9 161.3L157.5 161.3L158.1 161.3L158.8 161.3L159.4 161.3L160.0 161.3L160.6 161.3L161.2 161.3L161.9 161.3L162.5 161.3L163.1 161.3L163.8 161.3L164.4 161.3L165.0 161.3L165.6 161.3L166.2 161.3L166.9 161.3L167.5 161.3L168.1 161.3L168.8 161.3L169.4 161.3L170.0 161.3L170.6 161.3L171.2 161.3L171.9 161.3L172.5 161.3L173.1 161.3L173.8 161.3L174.4 161.3L175.0 161.3L175.6 161.3L176.2 161.3L176.9 161.3L177.5 161.3L178.1 161.3L178.8 161.3L179.4 161.3L180.0 161.3L180.6 161.3L181.2 161.3L181.9 161.3L182.5 161.3L183.1 161.3L183.8 161.3L184.4 161.3L185.0 132.6L185.6 72.5L186.2 61.5L186.9 56.7L187.5 54.5L188.1 53.3L188.8 52.5L189.4 51.9L190.0 51.5L190.6 51.1L191.2 50.8L191.9 50.5L192.5 50.3L193.1 50.1L193.8 50.0L194.4 49.9L195.0 49.8L195.6 49.7L196.2 49.6L196.9 49.5L197.5 49.5L198.1 49.5L198.8 49.5L199.4 49.4L200.0 49.4L200.6 49.4L201.2 49.4L201.9 49.4L202.5 49.4L203.1 49.5L203.8 49.5L204.4 49.5L205.0 49.5L205.6 49.5L206.2 49.6L206.9 49.6L207.5 49.6L208.1 49.6L208.8 49.7L209.4 49.7L210.0 49.7L210.6 49.7L211.2 49.8L211.9 49.8L212.5 49.8L213.1 49.9L213.8 49.9L214.4 49.9L215.0 49.9L215.6 50.0L216.2 50.0L216.9 50.0L217.5 50.1L218.1 50.1L218.8 50.1L219.4 50.2L220.0 50.2L220.6 50.2L221.2 50.2L221.9 50.3L222.5 50.3L223.1 50.3L223.8 50.3L224.4 50.4L225.0 50.4L225.6 50.4L226.2 50.5L226.9 50.5L227.5 50.5L228.1 50.5L228.8 50.6L229.4 50.6L230.0 50.6L230.6 50.6L231.2 50.7L231.9 50.7L232.5 50.7L233.1 50.7L233.8 50.8L234.4 50.8L235.0 50.8L235.6 50.8L236.2 50.9L236.9 50.9L237.5 50.9L238.1 50.9L238.8 51.0L239.4 51.0L240.0 51.0L240.6 51.0L241.2 51.1L241.9 51.1L242.5 51.1L243.1 51.1L243.8 51.2L244.4 51.2L245.0 51.2L245.6 51.2L246.2 51.2L246.9 51.3L247.5 51.3L248.1 51.3L248.8 51.3L249.4 51.4L250.0 51.4L250.6 51.4L251.2 51.4L251.9 51.4L252.5 51.5L253.1 51.5L253.8 51.5L254.4 51.5L255.0 51.6L255.6 51.6L256.2 51.6L256.9 51.6L257.5 51.6L258.1 51.7L258.8 51.7L259.4 51.7L260.0 51.7L260.6 51.7L261.2 51.8L261.9 51.8L262.5 51.8L263.1 51.8L263.8 51.8L264.4 51.8L265.0 51.9L265.6 51.9L266.2 51.9L266.9 51.9L267.5 51.9L268.1 52.0L268.8 52.0L269.4 52.0L270.0 52.0L270.6 52.0L271.2 52.0L271.9 52.1L272.5 52.1L273.1 52.1L273.8 52.1L274.4 52.1L275.0 52.2L275.6 52.2L276.2 52.2L276.9 52.2L277.5 52.2L278.1 52.2L278.8 52.3L279.4 52.3L280.0 52.3L280.6 52.3L281.2 52.3L281.9 52.3L282.5 52.3L283.1 52.4L283.8 52.4L284.4 52.4L285.0 52.4L285.6 52.4L286.2 52.4L286.9 52.5L287.5 52.5L288.1 52.5L288.8 52.5L289.4 52.5L290.0 52.5L290.6 52.5L291.2 52.6L291.9 52.6L292.5 52.6L293.1 52.6L293.8 52.6L294.4 52.6L295.0 52.6L295.6 52.7L296.2 52.7L296.9 52.7L297.5 52.7L298.1 52.7L298.8 52.7L299.4 52.7L300.0 52.8L300.6 52.8L301.2 52.8L301.9 52.8L302.5 52.8L303.1 52.8L303.8 52.8L304.4 52.9L305.0 52.9L305.6 52.9L306.2 52.9L306.9 52.9L307.5 52.9L308.1 52.9L308.8 52.9L309.4 53.0L310.0 77.0L310.6 142.5L311.2 152.9L311.9 157.5L312.5 159.7L313.1 160.9L313.8 161.6L314.4 162.2L315.0 162.6L315.6 163.0L316.2 163.2L316.9 163.5L317.5 163.7L318.1 163.9L318.8 164.0L319.4 164.1L320.0 164.2L320.6 164.3L321.2 164.4L321.9 164.5L322.5 164.5L323.1 164.5L323.8 164.6L324.4 164.6L325.0 164.6L325.6 164.6L326.2 164.6L326.9 164.6L327.5 164.6L328.1 164.6L328.8 164.6L329.4 164.6L330.0 164.6L330.6 164.6L331.2 164.6L331.9 164.6L332.5 164.6L333.1 164.6L333.8 164.6L334.4 164.5L335.0 164.5L335.6 164.5L336.2 164.5L336.9 164.5L337.5 164.5L338.1 164.4L338.8 164.4L339.4 164.4L340.0 164.4L340.6 164.4L341.2 164.4L341.9 164.3L342.5 164.3L343.1 164.3L343.8 164.3L344.4 164.3L345.0 164.3L345.6 164.2L346.2 164.2L346.9 164.2L347.5 164.2L348.1 164.2L348.8 164.2L349.4 164.1L350.0 164.1L350.6 164.1L351.2 164.1L351.9 164.1L352.5 164.1L353.1 164.0L353.8 164.0L354.4 164.0L355.0 164.0L355.6 164.0L356.2 164.0L356.9 163.9L357.5 163.9L358.1 163.9L358.8 163.9L359.4 163.9L360.0 163.9L360.6 163.9L361.2 163.8L361.9 163.8L362.5 163.8L363.1 163.8L363.8 163.8L364.4 163.8L365.0 163.8L365.6 163.7L366.2 163.7L366.9 163.7L367.5 163.7L368.1 163.7L368.8 163.7L369.4 163.7L370.0 163.6L370.6 163.6L371.2 163.6L371.9 163.6L372.5 163.6L373.1 163.6L373.8 163.6L374.4 163.5L375.0 163.5L375.6 163.5L376.2 163.5L376.9 163.5L377.5 163.5L378.1 163.5L378.8 163.5L379.4 163.4L380.0 163.4L380.6 163.4L381.2 163.4L381.9 163.4L382.5 163.4L383.1 163.4L383.8 163.4L384.4 163.3L385.0 163.3L385.6 163.3L386.2 163.3L386.9 163.3L387.5 163.3L388.1 163.3L388.8 163.3L389.4 163.3L390.0 163.2L390.6 163.2L391.2 163.2L391.9 163.2L392.5 163.2L393.1 163.2L393.8 163.2L394.4 163.2L395.0 163.2L395.6 163.1L396.2 163.1L396.9 163.1L397.5 163.1L398.1 163.1L398.8 163.1L399.4 163.1L400.0 163.1L400.6 163.1L401.2 163.1L401.9 163.0L402.5 163.0L403.1 163.0L403.8 163.0L404.4 163.0L405.0 163.0L405.6 163.0L406.2 163.0L406.9 163.0L407.5 163.0L408.1 162.9L408.8 162.9L409.4 162.9L410.0 162.9L410.6 162.9L411.2 162.9L411.9 162.9L412.5 162.9L413.1 162.9L413.8 162.9L414.4 162.8L415.0 162.8L415.6 162.8L416.2 162.8L416.9 162.8L417.5 162.8L418.1 162.8L418.8 162.8L419.4 162.8L420.0 162.8L420.6 162.8L421.2 162.8L421.9 162.7L422.5 162.7L423.1 162.7L423.8 162.7L424.4 162.7L425.0 162.7L425.6 162.7L426.2 162.7L426.9 162.7L427.5 162.7L428.1 162.7L428.8 162.7L429.4 162.6L430.0 162.6L430.6 162.6L431.2 162.6L431.9 162.6L432.5 162.6L433.1 162.6L433.8 162.6L434.4 162.6L435.0 162.6L435.6 162.6L436.2 162.6L436.9 162.6L437.5 162.5L438.1 162.5L438.8 162.5L439.4 162.5L440.0 162.5L440.6 162.5L441.2 162.5L441.9 162.5L442.5 162.5L443.1 162.5L443.8 162.5L444.4 162.5L445.0 162.5L445.6 162.5L446.2 162.5L446.9 162.4L447.5 162.4L448.1 162.4L448.8 162.4L449.4 162.4L450.0 162.4L450.6 162.4L451.2 162.4L451.9 162.4L452.5 162.4L453.1 162.4L453.8 162.4L454.4 162.4L455.0 162.4L455.6 162.4L456.2 162.4L456.9 162.3L457.5 162.3L458.1 162.3L458.8 162.3L459.4 162.3L460.0 162.3L460.6 162.3L461.2 162.3L461.9 162.3L462.5 162.3L463.1 162.3L463.7 162.3L464.4 162.3L465.0 162.3L465.6 162.3L466.2 162.3L466.9 162.3L467.5 162.2L468.1 162.2L468.8 162.2L469.4 162.2L470.0 162.2L470.6 162.2L471.2 162.2L471.9 162.2L472.5 162.2L473.1 162.2L473.8 162.2L474.4 162.2L475.0 162.2L475.6 162.2L476.2 162.2L476.9 162.2L477.5 162.2L478.1 162.2L478.8 162.2L479.4 162.1L480.0 162.1L480.6 162.1L481.2 162.1L481.9 162.1L482.5 162.1L483.1 162.1L483.8 162.1L484.4 162.1L485.0 162.1L485.6 162.1L486.2 162.1L486.9 162.1L487.5 162.1L488.1 162.1L488.8 162.1L489.4 162.1L490.0 162.1L490.6 162.1L491.2 162.1L491.9 162.1L492.5 162.1L493.1 162.0L493.8 162.0L494.4 162.0L495.0 162.0L495.6 162.0L496.2 162.0L496.9 162.0L497.5 162.0L498.1 162.0L498.8 162.0L499.4 162.0L500.0 162.0L500.6 162.0L501.2 162.0L501.9 162.0L502.5 162.0L503.1 162.0L503.8 162.0L504.4 162.0L505.0 162.0L505.6 162.0L506.2 162.0L506.9 162.0L507.5 162.0L508.1 162.0L508.8 161.9L509.4 161.9L510.0 161.9L510.6 161.9L511.2 161.9L511.9 161.9L512.5 161.9L513.1 161.9L513.8 161.9L514.4 161.9L515.0 161.9L515.6 161.9L516.2 161.9L516.9 161.9L517.5 161.9L518.1 161.9L518.8 161.9L519.4 161.9L520.0 161.9L520.6 161.9L521.2 161.9L521.9 161.9L522.5 161.9L523.1 161.9L523.8 161.9L524.4 161.9L525.0 161.9L525.6 161.9L526.2 161.9L526.9 161.9L527.5 161.8L528.1 161.8L528.8 161.8L529.4 161.8L530.0 161.8L530.6 161.8L531.2 161.8L531.9 161.8L532.5 161.8L533.1 161.8L533.8 161.8L534.4 161.8L535.0 161.8L535.6 161.8L536.2 161.8L536.9 161.8L537.5 161.8L538.1 161.8L538.8 161.8L539.4 161.8L540.0 161.8L540.6 161.8L541.2 161.8L541.9 161.8L542.5 161.8L543.1 161.8L543.8 161.8L544.4 161.8L545.0 161.8L545.6 161.8L546.2 161.8L546.9 161.8L547.5 161.8L548.1 161.8L548.8 161.8L549.4 161.8L550.0 161.7L550.6 161.7L551.2 161.7L551.9 161.7L552.5 161.7L553.1 161.7L553.8 161.7L554.4 161.7L555.0 161.7L555.6 161.7L556.2 161.7L556.9 161.7L557.5 161.7L558.1 161.7L558.8 161.7L559.4 161.7" stroke="#16a34a" stroke-width="2.2" stroke-dasharray="6 4"/>
<text x="60" y="258" text-anchor="middle" fill="currentColor" stroke="none">0 min</text>
<text x="185" y="258" text-anchor="middle" fill="currentColor" stroke="none">10 min</text>
<text x="310" y="258" text-anchor="middle" fill="currentColor" stroke="none">20 min</text>
<text x="435" y="258" text-anchor="middle" fill="currentColor" stroke="none">30 min</text>
<text x="560" y="258" text-anchor="middle" fill="currentColor" stroke="none">40 min</text>
<text x="52" y="244" text-anchor="end" fill="currentColor" stroke="none">0</text>
<text x="52" y="211" text-anchor="end" fill="currentColor" stroke="none">50 mA</text>
<text x="52" y="177" text-anchor="end" fill="currentColor" stroke="none">100 mA</text>
<text x="52" y="144" text-anchor="end" fill="currentColor" stroke="none">150 mA</text>
<text x="52" y="111" text-anchor="end" fill="currentColor" stroke="none">200 mA</text>
<text x="52" y="77" text-anchor="end" fill="currentColor" stroke="none">250 mA</text>
<text x="52" y="44" text-anchor="end" fill="currentColor" stroke="none">300 mA</text>
<text x="60" y="24" text-anchor="start" fill="currentColor" stroke="none">Idle current</text>
<text x="248" y="228" text-anchor="middle" fill="currentColor" stroke="none">Loud</text>
<text x="60" y="282" text-anchor="start" fill="#2563eb" stroke="none">Drivers on the heatsink</text>
<text x="250" y="282" text-anchor="start" fill="#dc2626" stroke="none">Drivers kept cool</text>
<text x="410" y="282" text-anchor="start" fill="#16a34a" stroke="none">Cool, corrected sensor</text>
</svg>
{{< /circuit >}}

| Arrangement | After 1 loud minute | After 10 loud minutes | 1 minute after it ends |
|-------------|--------------------|-----------------------|------------------------|
| No tracking | 340 mA | 890 mA | 1.3 A, and rising |
| Sensor on heatsink, drivers on heatsink | 296 mA | 284 mA | 108 mA |
| Sensor on heatsink, drivers kept cool | 265 mA | 127 mA | **28 mA** |
| The same, with half the correction | 286 mA | 281 mA | 113 mA |
| Sensor on an output device, drivers on heatsink | 165 mA | 162 mA | 115 mA |

- **Without tracking, the amplifier destroys itself.** The current keeps climbing after the music stops, and the table above explains only part of it. Its S of 0.72 counts the output junctions alone. Two drivers warming on the same heatsink raise it to 1.13, so this stage was never stable, even at idle.
- **With tracking it more than doubles, and then recovers.** The junctions are hotter than the sensor knows. The rise is survivable.
- **Correcting for cool drivers is a mistake.** The sensor lowers the bias for four hot junctions when only two are hot. The current reads nearly perfect at the end of the loud passage, by accident: two errors cancel. One minute later the stage is underbiased, just when a quiet passage would reveal it. Recovery takes most of 20 minutes.
- **The sensor's position is worth more than any refinement of the circuit.** On the device's case, the rise shrinks from about 170 mA to about 45 mA.

The thermal values are plausible, not measured, so the pattern matters more than the numbers. A SPICE run with a thermal network is the next step.

### Try It: Can It Be Saved?

This is the same amplifier, running live. Everything can be changed while it runs. Its trimmer was set correctly when it was healthy and warm.

{{< lab name="runaway" models="thermal" caption="Calculated live from the model behind the table above. One second shows one minute, unless changed." >}}
**Included:** two output transistors, each with a junction and a case, on one heatsink that also carries the drivers. Heat moves between them, and the bias sensor follows the metal that it touches, a little late. The conditions are ±45 V, 0.22 Ω emitter resistors, and air at 25 °C.

**Sensor contact** is the share of the metal's temperature rise that reaches the sensor. **Transistor mounting** is the thermal resistance between each case and the heatsink. Lower is better.

**Left out:**

- **Anything that would step in.** No fuse, relay, current limit, or sagging supply is modeled. A real amplifier may stop earlier.
- **Differences between transistors.** Both share the same mounting fault. In practice one usually fails first.
- **The music itself.** Its heat is averaged. Moderate and loud are 20 W and 40 W.
- **The exact end.** The transistors are called destroyed when a junction reaches 200 °C, which is *assumed*. Many are rated for 150 °C, and damage can begin sooner.

The drawing is not to scale. The times depend on the assumed heatsink, so another amplifier could take much longer, or much less.
{{< /lab >}}

1. **[Healthy](#lab=runaway&preset=ok).** Set *Music* to *Loud* for ten minutes, then back to *Silence*. The current more than doubles, dips below its setting, and recovers.
2. **[The sensor has fallen off](#lab=runaway&preset=off).** Leave the music silent. The amplifier destroys itself in about 9 minutes, only by being switched on.
3. **[The sensor is half loose](#lab=runaway&preset=half&pace=300).** S starts at a comfortable 0.72. The current creeps instead of racing: 246 mA after 5 minutes, 409 mA after 20. It fails after about 47.
4. **[The same fault, hidden by the trimmer](#lab=runaway&preset=half&trim=-45&pace=300).** With the trimmer turned down by 45 mV, the current settles near its correct value, and the amplifier looks repaired. Now play *Loud* for 30 minutes, then choose *Silence*. The current falls at first, then climbs again. The amplifier destroys itself about 26 minutes after the music has stopped.
5. **[The transistors are badly mounted](#lab=runaway&preset=dry&pace=10).** This is the fast one: about a minute and a half. The heatsink is still only warm at the end, so a hand on it gives no warning.
6. **Save it.** Start the fallen sensor again, and act when the current passes 1 A. Turning the trimmer fully down works, and so do pushing the sensor back and switching off. Now wait until 1.4 A. The trimmer is no longer enough.

> **Hazard:** On a real amplifier, only switching off is a safe answer. A transistor that fails from heat usually shorts, and can put the full supply voltage on the loudspeaker.

**What this means at the bench.** A bias current that has drifted is a symptom. Turning the trimmer back can hide a loose sensor, and leave an amplifier that idles perfectly and fails after its first loud evening. Before adjusting, check the mounting of the sensor and of every output transistor. Afterward, watch the current until the heatsink stops warming, and again after a loud passage into a dummy load.

## Experimental Validation

Nothing has been measured yet. The multiplier can be studied safely on its own, with a 12 V supply and a 5 mA current source:

1. **Voltage and range** — vary the trimmer and compare with the formula.
2. **Slope** — change the current from 4 to 6 mA. The voltage should move by roughly 80 mV. Add a 39 Ω resistor to the collector and measure again below it.
3. **Temperature** — hold the transistor between two fingers. A multiplier set to 2.5 V should fall about 8 mV for each degree, so even this is easy to see.
4. **Failure** — open each arm in turn, with the supply's current limit set to 10 mA, and watch which way the voltage goes.

On a working amplifier, one test is worth more than any other: log the voltage across an emitter resistor for 20 minutes after a loud passage *into a dummy load*. It shows whether the tracking is too weak, too strong, or late.

## Failure Modes

> **Hazard:** This circuit controls the output devices directly. A probe that slips and joins base to emitter, or an opened arm, can turn them fully on and destroy them at once. Attach insulated clips with the power off and the reservoir capacitors discharged. Work through a supply limiter, with no loudspeaker connected. [Electrical Safety]({{< relref "electrical-safety" >}}) gives the full procedure.

> **Hazard:** The bias transistor often carries both the signal voltage and part of the supply voltage while bolted to a grounded heatsink. Its insulator has to be intact. Check for an open circuit from each lead to the heatsink before applying power.

### Open or Shorted?

The two directions of failure are opposites, and only one of them is dangerous. For a plain multiplier with resistors in both arms:

| Fault | Effect on bias |
|-------|----------------|
| Transistor shorted, collector to emitter | None at all: rough sound, cold heatsink |
| Transistor open | **Maximum** |
| Upper arm open, or gone high | **High to maximum** |
| Lower arm open | Low, not much more than one junction |
| Lower arm gone low, or shorted | **High to maximum** |
| Sensor loose from the heatsink | Normal when cold, **rising when hot** |

The Marantz differs in one row. With a diode for its upper arm, a shorted lower arm leaves only the diode, and the bias falls.

Its manual follows the same logic. It sends the reader to the bias transistor *and* its diode for two opposite complaints: excessive power consumption, and zero bias (*published*, page 6).

### A Safe First Test

After an output-stage repair, the bias network is not yet trusted. With the power off, a short wire link is soldered across it, from collector to emitter. That forces zero bias, whatever the network's condition. The amplifier can then be powered through a limiter to check its DC voltages with cold output devices.

It will show crossover distortion, which is expected. The link is removed with the power off, the trimmer is set for minimum bias, and the adjustment starts from there. The link protects against a bias fault only. It does nothing about a shorted output device or a faulty VAS.

### Symptoms

| Symptom | Likely cause, and why | What to measure |
|---------|-----------------------|-----------------|
| Hot at idle, trimmer has no effect | The multiplier is open, or its upper arm is | **Switch off.** Then each arm and both junctions, out of circuit |
| Rough at low level, no idle current | The multiplier is shorted, or the trimmer has failed in the lower arm | Voltage across the multiplier: expect the published value, not near zero |
| Set correctly cold, runs away when played | The sensor is loose, or its thermal compound has dried | Mounting of the sensor, then of every output device |
| One output device much hotter than its partner | Poor contact with the heatsink, which the sensor cannot see | Insulator, compound, screw, and case temperatures |
| Current jumps when the board is tapped | Worn trimmer, or a cracked joint in the divider | Trimmer through its full travel; the joints |
| Current wanders by a large amount as music plays | The tracking does not match the layout, or the wrong sensor was fitted | Emitter-resistor voltage logged after a loud passage |
| The two channels settle at different currents | A drifted resistor, or a changed VAS current | VAS current first, then the voltage across the multiplier |

A symptom suggests where to measure. It is not a diagnosis.

### Replacing Parts

1. **Keep the sensor's package and position.** Its thermal contact is part of the circuit.
2. **Renew the insulator and compound** whenever a transistor is removed, on the sensor and the output devices alike.
3. **Replace diodes and thermistors with the same type.** An ordinary diode in place of a multiple-junction part changes the voltage by half a volt or more, and half a volt is about an ampere.
4. **Fit a sealed trimmer, and set it for minimum bias before fitting it.** Use a meter, since "minimum bias" is maximum resistance in one arm and minimum in the other.
5. **Use the published setting and warm-up time.** The Marantz manual starts from the trimmer fully counterclockwise. The Onkyo manual asks for clearance underneath and no breeze.
6. **Check again after an hour**, and once more after a loud passage.

*Continues in [Driver Stage]({{< relref "driver-stage" >}}), [Output Stage]({{< relref "output-stage" >}}), and [Thermal Engineering]({{< relref "thermal-engineering" >}}).*

## References

- ON Semiconductor, [*ThermalTrak Audio Output Transistors*](https://mikrocontroller.net/attachment/369622/AND8196-D.PDF), AND8196/D, 2005, and the [NJL3281D datasheet](https://www.onsemi.com/download/data-sheet/pdf/njl3281d-d.pdf); a maker's account of its own product
- Rod Elliott, [*Compound Pair vs. Darlington Pairs*](https://sound-au.com/articles/cmpd-vs-darl.htm), 2011, on thermal stability and sensor position; simulated values
- Mrki (Audiokarma), [Marantz 2275 schematic, redrawn](https://akdatabase.org/AKview/albums/userpics/10007/Marantz%202275%20Schematic%20HiRes%20ALL.pdf); not an official document, checked against the manual's parts list
- *Marantz Service Manual, Model 2275*, pages 5, 6, and 9; *Onkyo Service Manual, Model A-8170*, page 4 and schematic; *Carver M-500t Service Manual*, pages 3 and 13
- `ee-notebook`, *Class AB Output Stage* and *Temperature and Drift*
- Further reading, not yet reviewed for this page: Douglas Self, *Audio Power Amplifier Design*, and Bob Cordell, *Designing Audio Power Amplifiers*, on thermal compensation

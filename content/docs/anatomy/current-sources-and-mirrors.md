---
title: "Current Sources and Mirrors"
weight: 40
---
{{< katex >}}{{< /katex >}}

# Current Sources and Mirrors

A shower whose flow changes whenever someone opens another tap is hard to set. A small flow regulator in the pipe cures it. The pressure can move, and the water does not.

Amplifiers need the same thing. The rails sag, the signal swings, and the air inside the box warms up, but certain currents have to stay where they were set. This chapter covers the small circuits that do it. None of them handles the music directly, and when one fails, the whole channel stops.

*Calculated* values come from `tools/current-sources/`, which assumes round-number transistors: a current gain of 200 and an Early voltage of 100 V, explained below. *Published* values come from datasheets, articles, and service manuals. Nothing here has been measured.

## The Engineering Problem

Three places in a conventional amplifier want a current that does not change:

| Place | Why |
|-------|-----|
| The input pair's tail | Any change upsets the balance, and hum on the rail becomes hum in the signal |
| The load of the VAS | A steady current lets the VAS reach its full gain, with less distortion |
| The feed to a voltage reference | A steadier feed gives a steadier reference |

A fourth place wants a current *copied*. The two halves of the input pair should carry equal currents, and both should contribute to the output. That is the mirror's job.

### What Is Wrong with a Resistor?

A resistor's current follows its voltage. In the running example, take a 5 mA VAS loaded by 9 kΩ to the −45 V rail:

| Output voltage | Current in a 9 kΩ resistor | Current in a source |
|----------------|----------------------------|---------------------|
| +40 V | 9.4 mA | 5 mA |
| 0 V | 5 mA | 5 mA |
| −40 V | 0.6 mA | 5 mA |

The VAS transistor would have to work over a range of 17 to 1 in the course of one cycle, and its gain would change all the way.

## Theory of Operation

### A Transistor Is Nearly a Current Source Already

Hold a transistor's base-emitter voltage steady, and its collector current hardly depends on the collector voltage. Everything else is detail: how to hold that voltage steady, and how to deal with "hardly".

The usual method puts a resistor in the emitter and a fixed voltage on the base. If the current tries to rise, the resistor's voltage rises, less is left for the base-emitter junction, and the current falls back. **It is a small feedback loop with one part.**

{{< circuit caption="Two ways to hold the current. On the left, an LED sets the voltage. On the right, a second transistor senses the current and steals base drive when there is too much." >}}
<svg viewBox="0 0 640 340" width="640" role="img" aria-label="Two current sources: one holds the base with an LED, the other uses a second transistor to sense the emitter resistor voltage" fill="none" stroke="currentColor" stroke-width="1.6" font-family="Helvetica,Arial,sans-serif" font-size="13">
<path d="M80 40V62M74 62h12v36h-12zM80 98V212M80 232V300M80 150H190"/>
<path d="M68 212H92L80 232ZM68 232H92" stroke="#dc2626" fill="#dc2626"/><path d="M96 214l12 -8M100 224l12 -8M103 206l5 0l-2 5M107 216l5 0l-2 5" stroke="#dc2626"/>
<circle cx="198" cy="150" r="22"/><path d="M190 136V164M190 144L206 130M190 156L206 170M206 130V60M206 170V214"/><path d="M206 170l-10 -3l5 -6z" fill="currentColor"/>
<path d="M200 214h12v36h-12zM206 250V300M60 300H260" />
<path d="M200 72L206 84L212 72" stroke="#2563eb"/>
<path d="M390 40V62M384 62h12v36h-12zM390 98V206M390 120H510"/>
<circle cx="518" cy="120" r="22"/><path d="M510 106V134M510 114L526 100M510 126L526 140M526 100V50M526 140V222"/><path d="M526 140l-10 -3l5 -6z" fill="currentColor"/>
<circle cx="398" cy="226" r="22"/><path d="M406 212V240M406 220L390 206M406 232L390 246M390 246V300M406 226H470V190H526"/><path d="M390 246l10 -3l-5 -6z" fill="currentColor"/>
<path d="M520 222h12v36h-12zM526 258V300M370 300H580"/><path d="M520 62L526 74L532 62" stroke="#2563eb"/>
<g fill="currentColor" stroke="none"><circle cx="80" cy="150" r="3"/><circle cx="390" cy="120" r="3"/><circle cx="526" cy="190" r="3"/>
<text x="60" y="22" font-weight="bold">LED reference</text><text x="370" y="22" font-weight="bold">Two transistors</text>
<text x="92" y="84">Feed</text><text x="402" y="84">Feed</text><text x="220" y="237">Sets the current</text><text x="540" y="245">Sets the</text><text x="540" y="260">current</text>
<text x="60" y="320">Negative rail</text><text x="370" y="320">Negative rail</text><text x="370" y="230" text-anchor="end">Sensor</text></g>
<g fill="#2563eb" stroke="none"><text x="216" y="70">Constant current</text><text x="536" y="62">Constant</text><text x="536" y="77">current</text></g><text x="60" y="228" text-anchor="end" fill="#dc2626" stroke="none">LED</text>
</svg>
{{< /circuit >}}

### The Mirror

If two identical transistors have the same base-emitter voltage, they carry the same current. In a mirror, the first transistor's base is joined to its own collector. The current pushed through it creates exactly the base-emitter voltage it needs, and the second transistor, sharing that voltage, copies the current. The figure in [Input Stage]({{< relref "input-stage" >}}) shows one above the input pair.

It works only if the two are matched and equally warm.

### Three Imperfections

- **The Early effect** — as collector voltage rises, current rises a little. This is what "hardly" meant. The Early voltage measures it, and a higher one is better.
- **Temperature** — the base-emitter voltage falls about 2 mV per degree. The voltage reference moves as well, and the two may cancel or add.
- **Minimum voltage** — below a volt or two, the circuit stops regulating. This is its **compliance** limit.

## Mathematical Model

### The Current

$$I = \frac{V_{ref} - V_{BE}}{R_E}$$

For 2 mA from an LED at 1.6 V:

$$R_E = \frac{1.6 - 0.6}{0.002} = 500 \text{ Ω}$$

### How Constant Is It?

A bare transistor at 2 mA behaves like a perfect source in parallel with 50 kΩ:

$$r_o = \frac{V_A}{I} = \frac{100}{0.002} = 50 \text{ kΩ}$$

The emitter resistor multiplies that. With 500 Ω, the result is about 1.7 MΩ:

{{< circuit caption="Calculated. Both are set to 2 mA at 45 V." >}}
<svg viewBox="0 0 600 288" width="600" role="img" aria-label="Current against voltage: a 22 kilohm resistor rises in a straight line from zero to 4 milliamps, while a transistor current source stays at 2 milliamps from about 1.2 volts upward" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M60 40V240M143 40V240M227 40V240M310 40V240M393 40V240M477 40V240M560 40V240M60 240H560M60 190H560M60 140H560M60 90H560M60 40H560" stroke-width="0.8" opacity="0.25"/>
<path d="M60.0 240.0L548.9 40.0" stroke="#dc2626" stroke-width="2.2"/>
<path d="M60.0 240.0L66.7 143.0L67.8 141.3L310.0 140.0L560.0 138.6" stroke="#2563eb" stroke-width="2.2"/>
<text x="60" y="258" text-anchor="middle" fill="currentColor" stroke="none">0 V</text>
<text x="143" y="258" text-anchor="middle" fill="currentColor" stroke="none">15 V</text>
<text x="227" y="258" text-anchor="middle" fill="currentColor" stroke="none">30 V</text>
<text x="310" y="258" text-anchor="middle" fill="currentColor" stroke="none">45 V</text>
<text x="393" y="258" text-anchor="middle" fill="currentColor" stroke="none">60 V</text>
<text x="477" y="258" text-anchor="middle" fill="currentColor" stroke="none">75 V</text>
<text x="560" y="258" text-anchor="middle" fill="currentColor" stroke="none">90 V</text>
<text x="52" y="244" text-anchor="end" fill="currentColor" stroke="none">0 mA</text>
<text x="52" y="194" text-anchor="end" fill="currentColor" stroke="none">1 mA</text>
<text x="52" y="144" text-anchor="end" fill="currentColor" stroke="none">2 mA</text>
<text x="52" y="94" text-anchor="end" fill="currentColor" stroke="none">3 mA</text>
<text x="52" y="44" text-anchor="end" fill="currentColor" stroke="none">4 mA</text>
<text x="60" y="24" text-anchor="start" fill="currentColor" stroke="none">Current</text>
<text x="560" y="278" text-anchor="end" fill="currentColor" stroke="none">Voltage across the source</text>
<text x="404" y="72" text-anchor="end" fill="#dc2626" stroke="none">22 kΩ resistor</text>
<text x="127" y="132" text-anchor="start" fill="#2563eb" stroke="none">Transistor source with one LED</text>
</svg>
{{< /circuit >}}

| 2 mA tail | Change for 1.41 V on the inputs | Change for 1 V of rail ripple |
|-----------|----------------------------------|-------------------------------|
| 22 kΩ resistor | 64 µA | 45 µA |
| Source with one LED | 0.9 µA | 1.8 µA |

The second column is improved about 75 times and the third 25 times. The ripple figure depends on the reference more than on the transistor. Ripple changes the current in the LED, and the LED's voltage moves slightly. Feeding the reference from a filtered rail improves it again.

### Capacitance Takes Over

Those megohms apply at low frequencies only. The transistor's output capacitance sits in parallel. For the Onkyo's 2SC2229 it is typically 3.5 pF (*published*), which is 2.3 MΩ at 20 kHz, about the same size as the source's own resistance. Above that, a better reference achieves nothing, and only a transistor with less capacitance helps.

### Temperature

| Reference | Across the emitter resistor | Change when 30 °C warmer |
|-----------|------------------------------|--------------------------|
| Two silicon diodes | 0.6 V | −10% |
| Second transistor as sensor | 0.6 V | −10% |
| Red LED | 1.0 V | Under 1% |
| Red LED and one diode | 1.8 V | −3% |

A red LED's forward voltage falls by about 1.9 mV per degree (*published*, Kingbright), almost the same as a base-emitter junction. The two effects cancel, and the voltage left for the resistor barely moves. That assumes the LED and transistor are equally warm.

### Mirror Errors

**Mismatch** is the largest. With nothing in the emitters, a difference of 2 mV between the two junctions is an 8% error. One degree of temperature difference does the same. Emitter resistors reduce it:

{{< circuit caption="Calculated error for two sizes of mismatch. Self suggests about 60 mV." >}}
<svg viewBox="0 0 600 288" width="600" role="img" aria-label="Mirror error against emitter resistor voltage: a 2 millivolt mismatch causes 8 percent error with no resistor and about 2 percent with 60 millivolts" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M60 40V240M143 40V240M227 40V240M310 40V240M393 40V240M477 40V240M560 40V240M60 240H560M60 190H560M60 140H560M60 90H560M60 40H560" stroke-width="0.8" opacity="0.25"/>
<path d="M60.0 159.6L65.0 168.5L70.0 175.6L75.0 181.4L80.0 186.2L85.0 190.3L90.0 193.8L95.0 196.8L100.0 199.5L105.0 201.8L110.0 203.9L115.0 205.8L120.0 207.4L125.0 209.0L130.0 210.4L135.0 211.6L140.0 212.8L145.0 213.9L150.0 214.9L155.0 215.8L160.0 216.6L165.0 217.4L170.0 218.2L175.0 218.9L180.0 219.5L185.0 220.1L190.0 220.7L195.0 221.2L200.0 221.8L205.0 222.2L210.0 222.7L215.0 223.1L220.0 223.6L225.0 224.0L230.0 224.3L235.0 224.7L240.0 225.0L245.0 225.4L250.0 225.7L255.0 226.0L260.0 226.3L265.0 226.5L270.0 226.8L275.0 227.1L280.0 227.3L285.0 227.6L290.0 227.8L295.0 228.0L300.0 228.2L305.0 228.4L310.0 228.6L315.0 228.8L320.0 229.0L325.0 229.2L330.0 229.3L335.0 229.5L340.0 229.7L345.0 229.8L350.0 230.0L355.0 230.1L360.0 230.3L365.0 230.4L370.0 230.6L375.0 230.7L380.0 230.8L385.0 230.9L390.0 231.1L395.0 231.2L400.0 231.3L405.0 231.4L410.0 231.5L415.0 231.6L420.0 231.7L425.0 231.8L430.0 231.9L435.0 232.0L440.0 232.1L445.0 232.2L450.0 232.3L455.0 232.4L460.0 232.5L465.0 232.6L470.0 232.6L475.0 232.7L480.0 232.8L485.0 232.9L490.0 233.0L495.0 233.0L500.0 233.1L505.0 233.2L510.0 233.2L515.0 233.3L520.0 233.4L525.0 233.4L530.0 233.5L535.0 233.6L540.0 233.6L545.0 233.7L550.0 233.7L555.0 233.8L560.0 233.9" stroke="#2563eb" stroke-width="2.2"/>
<path d="M65.0 52.7L70.0 72.8L75.0 88.8L80.0 101.9L85.0 112.9L90.0 122.2L95.0 130.2L100.0 137.1L105.0 143.2L110.0 148.7L115.0 153.5L120.0 157.8L125.0 161.7L130.0 165.3L135.0 168.5L140.0 171.5L145.0 174.2L150.0 176.8L155.0 179.1L160.0 181.3L165.0 183.3L170.0 185.2L175.0 186.9L180.0 188.6L185.0 190.1L190.0 191.6L195.0 192.9L200.0 194.2L205.0 195.5L210.0 196.6L215.0 197.7L220.0 198.8L225.0 199.8L230.0 200.7L235.0 201.6L240.0 202.5L245.0 203.3L250.0 204.1L255.0 204.9L260.0 205.6L265.0 206.3L270.0 207.0L275.0 207.6L280.0 208.2L285.0 208.8L290.0 209.4L295.0 210.0L300.0 210.5L305.0 211.0L310.0 211.5L315.0 212.0L320.0 212.5L325.0 212.9L330.0 213.3L335.0 213.8L340.0 214.2L345.0 214.6L350.0 214.9L355.0 215.3L360.0 215.7L365.0 216.0L370.0 216.4L375.0 216.7L380.0 217.0L385.0 217.3L390.0 217.6L395.0 217.9L400.0 218.2L405.0 218.5L410.0 218.8L415.0 219.0L420.0 219.3L425.0 219.6L430.0 219.8L435.0 220.0L440.0 220.3L445.0 220.5L450.0 220.7L455.0 221.0L460.0 221.2L465.0 221.4L470.0 221.6L475.0 221.8L480.0 222.0L485.0 222.2L490.0 222.4L495.0 222.6L500.0 222.7L505.0 222.9L510.0 223.1L515.0 223.3L520.0 223.4L525.0 223.6L530.0 223.7L535.0 223.9L540.0 224.1L545.0 224.2L550.0 224.4L555.0 224.5L560.0 224.6" stroke="#dc2626" stroke-width="2.2"/>
<path d="M160 40V240" stroke="#16a34a" stroke-width="1.6" stroke-dasharray="5 4"/>
<text x="60" y="258" text-anchor="middle" fill="currentColor" stroke="none">0 mV</text>
<text x="143" y="258" text-anchor="middle" fill="currentColor" stroke="none">50 mV</text>
<text x="227" y="258" text-anchor="middle" fill="currentColor" stroke="none">100 mV</text>
<text x="310" y="258" text-anchor="middle" fill="currentColor" stroke="none">150 mV</text>
<text x="393" y="258" text-anchor="middle" fill="currentColor" stroke="none">200 mV</text>
<text x="477" y="258" text-anchor="middle" fill="currentColor" stroke="none">250 mV</text>
<text x="560" y="258" text-anchor="middle" fill="currentColor" stroke="none">300 mV</text>
<text x="52" y="244" text-anchor="end" fill="currentColor" stroke="none">0%</text>
<text x="52" y="194" text-anchor="end" fill="currentColor" stroke="none">5%</text>
<text x="52" y="144" text-anchor="end" fill="currentColor" stroke="none">10%</text>
<text x="52" y="94" text-anchor="end" fill="currentColor" stroke="none">15%</text>
<text x="52" y="44" text-anchor="end" fill="currentColor" stroke="none">20%</text>
<text x="60" y="24" text-anchor="start" fill="currentColor" stroke="none">Error in the copied current</text>
<text x="560" y="278" text-anchor="end" fill="currentColor" stroke="none">Voltage across each emitter resistor</text>
<text x="170" y="56" text-anchor="start" fill="#16a34a" stroke="none">60 mV</text>
<text x="243" y="188" text-anchor="start" fill="#dc2626" stroke="none">5 mV mismatch</text>
<text x="65" y="233" text-anchor="start" fill="#2563eb" stroke="none">2 mV mismatch</text>
</svg>
{{< /circuit >}}

**Base current** is the second. Both bases are fed from the input side, so the copy is always slightly low:

$$\frac{I_{out}}{I_{in}} = \frac{1}{1 + 2/\beta}$$

With a gain of 200, it is 1% low. The VAS adds its own base current at the same point. In a pair with 1 mA per side feeding a 5 mA VAS, that is another 25 µA, or 2.5%.

**The Early effect** is third, at about 1% for each volt of difference between the two collectors, without emitter resistors. In an input stage it nearly vanishes by itself. One collector sits a base-emitter drop below the rail because of the mirror, and the other does because of the VAS.

These numbers are small, but [Input Stage]({{< relref "input-stage" >}}) showed that a 51/49 split is already enough to add 2nd harmonic.

## Circuit Topologies

### Choosing a Reference

| Reference | Good | Less good |
|-----------|------|-----------|
| Two diodes | Cheap, low minimum voltage | Large drift |
| LED | Cancels drift, quiet, low resistance | Voltage varies with type and color |
| Zener, 5 V or more | Large voltage across the resistor | Noisier; uses up several volts |
| Second transistor | Corrects its own output; ignores changes in its feed | Large drift; a two-transistor loop can oscillate |

"Quiet" has been measured. Jung found under 3 nV/√Hz for a common green LED at 1 mA, and noted that the true value is probably lower, since the test set was near its limit. The same article gives about 120 nV/√Hz for the TL431, a popular 2.5 V reference chip. Red and green types were quiet, and the few white and blue ones tried did poorly.

A capacitor across the reference removes much of its noise and ripple. It also slows the start, which has to suit the rest of the amplifier.

### Active Load

A current source used as a stage's load is called an **active load**. The VAS sees about 1 MΩ in place of 9 kΩ. Its gain rises until something else, usually the input of the driver stage, becomes the limit.

*Continues in [Voltage Amplification Stage]({{< relref "voltage-amplification-stage" >}}), with the older alternative, the bootstrapped resistor.*

### Mirrors

| Mirror | Transistors | Base-current error, gain of 200 | Notes |
|--------|-------------|---------------------------------|-------|
| Plain | 2 | 1% | Common in discrete amplifiers |
| With a helper | 3 | Under 0.01% | The third transistor supplies the base current |
| Wilson | 3 | Under 0.01% | Also has much higher output resistance; needs one more base-emitter drop |

All of them benefit from emitter resistors.

### The Onkyo A-8170

One string of parts between the rails serves the whole voltage section of a channel:

{{< graphviz >}}
digraph onkyo {
  bgcolor="transparent";
  rankdir=LR;
  node [shape=box, style="rounded,filled", fillcolor="#ffffff", color="#2563eb", fontcolor="#1e293b", fontname="Helvetica,Arial,sans-serif", fontsize=12, margin="0.18,0.08"];
  edge [color="#2563eb", arrowsize=0.7];

  "Upper LED\n+ diode" -> "47 kΩ" -> "Lower LED\n+ diode" [label=" 2.1 mA ", fontname="Helvetica,Arial,sans-serif", fontsize=11, fontcolor="#1e293b"];
  "Upper LED\n+ diode" -> "VAS cascode\nbase voltage" [style=dashed];
  "Lower LED\n+ diode" -> "Tail source\n430 Ω, 4.2 mA" [style=dashed];
  "Lower LED\n+ diode" -> "VAS load\n560 Ω, 3.2 mA" [style=dashed];
}
{{< /graphviz >}}

Part values are *published* and the currents are *calculated* from the marked voltages.

- **One reference, two currents** — the tail and the VAS load share a base voltage. Each has its own emitter resistor, which sets its own current.
- **An LED *and* a diode** — this leaves 1.8 V across the resistors and not 1.0 V. The drift is a little worse, about −3% for 30 °C. In exchange, differences between transistors matter less.
- **A shared failure** — if the string opens, the tail, the VAS cascode, and the VAS load all stop together.
- **The mirror** — a dual PNP, 2SA995, with 10 Ω in each emitter. That drops only about 20 mV, less than Self's 60 mV. A dual part starts out better matched and equally warm, so it needs less help.

### The Other Two

The Marantz has one current source in each channel, as the load of its first voltage-gain stage. Two resistors across a zener-regulated −15 V supply set the base voltage, and 100 Ω in the emitter sets about 6 mA (*calculated*, from a redrawn schematic). The zener does the work of the LED. The input pair's tail is a plain resistor, and there is no mirror.

The Carver uses a transistor to carry *information*. In its supply control, Q502 takes a current of about 1 mA set by the voltage between two rails, and passes it to a 10 kΩ resistor elsewhere. A voltage measured in one place becomes a current, travels to another voltage level, and becomes a voltage again. This is a common trick wherever a circuit spans high rails.

## Design Trade-offs

- **More voltage across the emitter resistor** — steadier current, less sensitivity to parts, and lower noise. The cost is voltage. For a tail source it is nearly free, with tens of volts to spare. For a VAS load, every volt comes off the output swing, unless its supply is higher than the output stage's.
- **More current in the reference** — lower noise and lower resistance, but more heat. A 47 kΩ resistor across the Onkyo's rails already dissipates about 0.2 W.
- **One shared reference or several** — sharing saves parts. It also couples the stages, and it makes one failure look like many.
- **Emitter resistors in a mirror** — about 60 mV is enough. Much more reduces the voltage available to the pair for little return.

### Which Transistor?

The tail source and the VAS load both face high voltage. The VAS load is the harder case: it sees almost the full rail-to-rail voltage once per cycle. At 5 mA and 45 V, it dissipates 0.23 W with no signal. The Onkyo uses a 2SC2229 there, rated 150 V and 0.8 W, with low capacitance (*published*).

## Simulation

The figures and tables above are the simulation so far, and they come from a script. A SPICE version should test four things that the script assumes:

1. The Early voltage of real models, which varies widely between types and between model files
2. Output resistance against frequency, where the capacitance takes over
3. The two-transistor source's stability, with a pulse at its output
4. Start-up, with the rails rising over 100 ms

A single-temperature run hides the main weakness of these circuits. A sweep from 25 to 75 °C belongs in every one.

*Continues in [SPICE Models and Simulation Resources]({{< relref "spice-models-and-resources" >}}).*

## Experimental Validation

Nothing has been measured yet. These need a breadboard and a ±12 V or single 24 V bench supply:

1. **LED voltages** — several colors at 1, 2, and 5 mA. The spread shows why one cannot replace another at random.
2. **Flatness** — a 2 mA source with a variable voltage across it, from 0 to 20 V. The current should level off just above 1 V. For the slope to be visible, measure the voltage across the emitter resistor to 0.1 mV.
3. **Drift** — warm the transistor alone, then the LED alone, then both. The first two should move the current in opposite directions.
4. **Mirror matching** — two random transistors, then a matched pair, each with 0 Ω and 47 Ω in the emitters at 2 mA.
5. **Touch** — hold one transistor of the mirror and watch the copy drift.

## Failure Modes

> **Hazard:** These circuits connect to the supply rails, and both ends of the reference string are near them. In the Onkyo they are about 100 V apart. Clip the probe on with the power off, measure with one hand, and disconnect the loudspeakers. [Electrical Safety]({{< relref "electrical-safety" >}}) gives the full procedure.

### Start with One Resistor

The voltage across a source's emitter resistor, divided by its value, is the current. No connection has to be broken. In the Onkyo, about 1.8 V should appear across both the 430 Ω and the 560 Ω resistors.

If the voltage is wrong, the reference is next:

| Reference | Emitter resistor | Conclusion |
|-----------|------------------|------------|
| Correct | Correct | The source probably works. Check the resistor's value with the power off, because one that has gone high still shows the right voltage |
| Correct | Near zero | The transistor is open, or its collector has no supply |
| Correct | Too high | The transistor is shorted from collector to emitter |
| Low or zero | Near zero | The reference, its feed, or a shorted base-emitter junction |
| Too high | Too high | An open LED or diode in the reference |

An LED reference adds a clue of its own. It should glow, perhaps faintly, whenever the string carries current. A glow does not prove the voltage is right, and a dark LED does not prove which part has failed.

### Symptoms

| Symptom | Likely cause, and why | What to measure |
|---------|-----------------------|-----------------|
| Channel dead or output at a rail, with several stages wrong at once | A shared reference has failed, and everything that depends on it has stopped | The reference string first |
| Output stuck at one rail | The VAS load has opened or shorted, so nothing opposes the VAS, or nothing stops the load | Voltage across the VAS load's emitter resistor |
| One half of the wave clips early, or flattens at high frequency | The VAS load's current is low | The same, against the good channel |
| Hum at 120 Hz in one channel | The capacitor across the reference or its filtered supply has failed | Ripple across the reference |
| Offset that drifts with temperature | A mirror with unequal temperatures, or changing current in the tail | Voltages across the two mirror resistors, cold and warm |
| Hiss or crackle | A noisy reference or a poor joint in the string | Compare channels; cool one part at a time |
| Burned emitter resistor | The source's transistor has shorted from collector to emitter | Transistor and resistor, cold; then what the extra current passed through |

A symptom suggests where to measure. It is not a diagnosis.

The last row can be estimated. If the Onkyo's tail transistor shorted, the shared sources would be pulled far below the gates, which would then conduct. Through the 360 Ω feedback resistor and one gate alone, about 64 mA could flow (*calculated*). That is 1.8 W in the half-watt 430 Ω resistor, and more than six times the 2SK389's 10 mA gate limit. **A failed tail source can take the input pair with it.**

### Replacing an LED

An LED in this position is a voltage reference that happens to light. Its color is part of its value.

| Replacement in the Onkyo's string | Change in tail and VAS current |
|-----------------------------------|--------------------------------|
| Forward voltage 0.2 V higher, such as a different red type | +11% |
| A white or blue LED, about 3 V | About +70% |

*Calculated*, for an original of about 1.7 V. The forward voltage is measured at the string's own current, about 2 mA, before the new part is fitted. The transistors are replaced with parts of at least the same voltage rating and similar capacitance, and both halves of a mirror are replaced together.

*Continues in [Voltage Amplification Stage]({{< relref "voltage-amplification-stage" >}}) and [Bias Networks]({{< relref "bias-networks" >}}).*

## References

- Walt Jung, [*LEDs as DIY Audio Voltage References*, Part 1](https://refsnregs.waltjung.org/LEDs_as_Audio_Voltage_References_P1.pdf), for LED voltages, resistance, and noise measurements
- Douglas Self, [*Distortion in Power Amplifiers*](http://www.douglas-self.com/ampins/dipa/dipa.htm), section 5.1.2, on mirrors and their emitter resistors
- Kingbright, [WP7113ID datasheet](https://www.kingbrightusa.com/images/catalog/SPEC/WP7113ID.pdf), for the temperature coefficient of a red LED
- Toshiba, [2SC2229 datasheet](https://doc.platan.ru/pdf/datasheets/toshiba/2SC2229.pdf)
- Mrki (Audiokarma), [Marantz 2275 schematic, redrawn](https://akdatabase.org/AKview/albums/userpics/10007/Marantz%202275%20Schematic%20HiRes%20ALL.pdf); not an official document, checked against the manual's parts list
- *Onkyo Service Manual, Model A-8170*, schematic; *Carver M-500t Service Manual*, schematic
- `ee-notebook`, *DC Biasing*, *Temperature and Drift*, and *Integrated Analog Devices*

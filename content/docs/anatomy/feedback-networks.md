---
title: "Feedback Networks"
weight: 100
---
{{< katex >}}{{< /katex >}}

# Feedback Networks

A ship's compass is a small, cheap instrument next to the engines. But the whole ship goes where the compass says. If it reads three degrees wrong, the engines will drive the ship three degrees off course, with full power and perfect obedience.

The feedback network is an amplifier's compass. It is often two resistors and a capacitor. The amplifier uses all its gain to make the output agree with what these parts report. **Whatever error they contain, the amplifier copies faithfully.**

*Calculated* values come from `tools/feedback/network_model.py`. *Published* values come from service manuals and articles. Nothing here has been measured.

## The Engineering Problem

[Negative Feedback]({{< relref "negative-feedback" >}}) explains why the loop exists. This chapter is about the few parts that close it. They have to:

- **Set the gain** exactly, and equally in both channels
- **Report the output honestly**, without adding distortion of their own
- **Add little noise**, since they connect to the most sensitive point in the amplifier
- **Hold the output at 0 V DC**, so that no steady current flows in the loudspeaker

The last one conflicts with the first. Music needs a gain of about 28. DC errors should have a gain of 1, or none at all.

## Theory of Operation

### A Divider That Sets the Gain

Two resistors divide the output down. The input stage compares the result with the input signal, and the loop drives the output until they match. If the divider returns 1/28 of the output, the output must be 28 times the input.

The transistors do not appear in that sentence. With enough loop gain, the gain depends on the resistors and nothing else.

### Local and Global

This network closes the *global* loop, around the whole amplifier. Smaller loops work inside it:

| Loop | Surrounds | Chapter |
|------|-----------|---------|
| Emitter resistors | One transistor | [Input Stage]({{< relref "input-stage" >}}) |
| Miller capacitor | The VAS | [Frequency Compensation]({{< relref "frequency-compensation" >}}) |
| Compound pair | A driver and its output device | [Output Stage]({{< relref "output-stage" >}}) |
| Feedback network | Everything up to the takeoff point | This one |

Local loops are fast and correct one stage. The global loop is slower, and corrects everything at once.

### Three Ways to Hold Zero

1. **A capacitor in the lower arm.** It blocks DC, so the lower resistor seems to be missing. All of the DC output returns, and the DC gain falls to 1.
2. **A trimmer.** It adds a small, steady correction that cancels the error on the day it is set.
3. **A servo.** An op-amp watches the average output and keeps correcting it.

## Mathematical Model

### Gain

$$G = 1 + \frac{R_F}{R_G}$$

R<sub>F</sub> is the upper resistor, from the output. R<sub>G</sub> is the lower one, to ground. The running example uses 22 kΩ and 806 Ω for a gain of 28.3.

If both resistors are off in opposite directions, 1% parts can shift the gain by 0.17 dB and 5% parts by 0.84 dB. The first is inaudible. The second, in one channel only, can pull the stereo image to one side.

### Noise

To the input stage, the two resistors look like one resistor of their parallel value. It makes hiss like any other, and the amplifier multiplies it by the full gain:

| R<sub>F</sub> and R<sub>G</sub> | Network noise | Output noise, with the input pair | Power in R<sub>F</sub> at 100 W | Offset from 2.5 µA of base current |
|---|---|---|---|---|
| 2.2 kΩ and 81 Ω | 1.1 nV/√Hz | 9 µV | 0.36 W | 6 mV |
| **22 kΩ and 806 Ω** | **3.6 nV/√Hz** | **16 µV** | **0.036 W** | **55 mV** |
| 220 kΩ and 8.1 kΩ | 11 nV/√Hz | 46 µV | 0.004 W | 550 mV |

The input pair is the degenerated bipolar one from *Input Stage*, at 1.9 nV/√Hz. With the usual middle values, **the resistors are noisier than the transistors.** Lower values are quieter, but they heat up and need a very large capacitor. That is the central trade of this chapter.

The offset column assumes no matching resistor at the other input. Making the input's own DC resistance equal to R<sub>F</sub> cancels most of it, which is why the two are so often the same value.

### The Capacitor

Its corner frequency depends on R<sub>G</sub>, not on R<sub>F</sub>:

$$f = \frac{1}{2 \pi R_G C}$$

| Capacitor with 806 Ω | Corner | Loss at 20 Hz | Peak voltage across it, 20 Hz, 100 W |
|----------------------|--------|---------------|---------------------------------------|
| 47 µF | 4.2 Hz | 0.19 dB | 0.29 V |
| 220 µF | 0.9 Hz | 0.01 dB | 0.06 V |
| 1000 µF | 0.2 Hz | None | 0.01 V |

The last column matters more than the others. Self shows that an electrolytic capacitor distorts when a significant AC voltage appears across it, and that the distortion begins while the frequency response still looks fine. In that test, a 47 µF part with 2.6 V peak across it gave 0.01% (*published*). The rule is to choose the capacitor by its voltage, and not by its corner.

## Circuit Topologies

{{< circuit caption="Three ways to control DC, simplified. The triangle is the whole power amplifier. The parts that control DC are red." >}}
<svg viewBox="0 0 690 300" width="690" role="img" aria-label="Three feedback networks: a capacitor under the lower resistor; the same with an offset trimmer; and a direct-coupled network with a servo op-amp feeding the same point" fill="none" stroke="currentColor" stroke-width="1.6" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M15 80H50M50 55V125L115 90ZM115 90H200M170 90V160H128M88 160H35V100H50M35 160V175M35 211V228M88 154H128V166H88ZM29 175H41V211H29Z"/>
<path d="M22 228H48M22 236H48M35 236V255M25 255H45M29 260H41M33 265H37" stroke="#dc2626"/>
<path d="M245 80H280M280 55V125L345 90ZM345 90H430M400 90V160H358M318 160H265V100H280M265 160V170M265 206V228M318 154H358V166H318ZM259 170H271V206H259Z"/>
<path d="M252 228H278M252 236H278M265 236V255M255 255H275M259 260H271M263 265H267"/>
<path d="M265 217H310M310 211H346V223H310ZM346 217H374M382 195V239H394V195ZM374 217H381M388 195V182M388 239V252" stroke="#dc2626"/><path d="M382 217l-9 -4v8z" fill="#dc2626" stroke="none"/>
<path d="M480 80H515M515 55V125L580 90ZM580 90H665M635 90V160H593M553 160H500V100H515M500 160V175M500 211V255M490 255H510M494 260H506M498 265H502M553 154H593V166H553ZM494 175H506V211H494Z"/>
<path d="M650 90V225H630M630 200V250L575 225ZM575 225H565M529 219H565V231H529ZM529 225H520V160" stroke="#dc2626"/>
<g fill="currentColor" stroke="none"><circle cx="170" cy="90" r="3"/><circle cx="35" cy="160" r="3"/><circle cx="400" cy="90" r="3"/><circle cx="265" cy="160" r="3"/><circle cx="265" cy="217" r="3"/><circle cx="635" cy="90" r="3"/><circle cx="650" cy="90" r="3"/><circle cx="500" cy="160" r="3"/><circle cx="520" cy="160" r="3"/>
<text x="15" y="24" font-weight="bold">Capacitor</text><text x="245" y="24" font-weight="bold">Capacitor and trimmer</text><text x="480" y="24" font-weight="bold">Servo</text>
<text x="108" y="148" text-anchor="middle">RF</text><text x="50" y="198">RG</text><text x="338" y="148" text-anchor="middle">RF</text><text x="280" y="193">RG</text><text x="573" y="148" text-anchor="middle">RF</text><text x="484" y="198" text-anchor="end">RG</text>
<text x="388" y="176" text-anchor="middle">+15 V</text><text x="388" y="267" text-anchor="middle">−15 V</text><text x="612" y="268" text-anchor="middle">Slow op-amp</text><text x="56" y="84">+</text><text x="56" y="105">−</text><text x="286" y="84">+</text><text x="286" y="105">−</text><text x="521" y="84">+</text><text x="521" y="105">−</text></g>
</svg>
{{< /circuit >}}

**Capacitor.** One part and no adjustment. A 2 mV mismatch in the input pair stays 2 mV at the output, instead of becoming 57 mV. The input pair must be reasonably matched, and the capacitor is an electrolytic that will age.

**Capacitor and trimmer.** The trimmer removes what the capacitor leaves. It is right only at the temperature where it was set.

**Servo.** An op-amp integrates the output and feeds back the correction. It has no large capacitor in the signal's path, it follows drift, and it allows a JFET pair with a large mismatch. It also adds an active circuit that can fail, and that can hide other faults.

**No DC control at all.** Used only where the input stage is excellent, or an earlier stage guarantees zero.

### Inverting, and the T-Network

In an inverting amplifier the signal enters through a resistor to the feedback point, and the gain is R<sub>F</sub>/R<sub>IN</sub>. High gain then needs either a very low R<sub>IN</sub>, which loads the source, or a very high R<sub>F</sub>. A **T-network** avoids both. Three ordinary resistors behave as one large one:

$$R_{eq} = R_1 + R_2 + \frac{R_1 R_2}{R_3}$$

### Where the Loop Ends

{{< circuit caption="The takeoff point. Each red wire carries half-waves of current, so its voltage drop is a distorted signal. Feedback belongs after they have joined." >}}
<svg viewBox="0 0 560 230" width="560" role="img" aria-label="Two emitter resistors joining at a point, then an output wire. Feedback taken from the output wire beyond the junction is correct; taken from one arm of the junction it is wrong" fill="none" stroke="currentColor" stroke-width="1.6" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M200 20V40M194 40H206V72H194ZM194 148H206V180H194ZM200 180V200M200 110H500"/>
<path d="M200 72V110M200 110V148" stroke="#dc2626" stroke-width="3"/>
<path d="M370 110V170H420" stroke="#16a34a" stroke-width="2"/><path d="M420 170l-10 -4v8z" fill="#16a34a" stroke="none"/>
<path d="M200 134H100" stroke="#dc2626" stroke-dasharray="5 4"/>
<g fill="currentColor" stroke="none"><circle cx="200" cy="110" r="4"/><circle cx="370" cy="110" r="3"/>
<text x="216" y="60">From the positive half</text><text x="216" y="170">From the negative half</text><text x="500" y="100" text-anchor="end">To the coil and loudspeaker</text><text x="428" y="174" fill="#16a34a">Right: feedback</text><text x="92" y="138" text-anchor="end" fill="#dc2626">Wrong</text></g>
</svg>
{{< /circuit >}}

The two halves of the output stage take turns, so the wire from each carries half-waves. Even a few millimeters of wire has some resistance. If feedback is taken from the wrong side of the junction, that small half-wave voltage is left outside the loop, and goes straight to the loudspeaker.

One milliohm at 5 A adds 5 mV, or 0.003% distortion. Five milliohms add 0.014% (*calculated*). Self demonstrated the effect with 6 mm of resistor lead, and recommends a point a little way along the output wire.

The same care applies to the other end. R<sub>G</sub> belongs at the quiet ground used by the input, never at a ground that carries supply or loudspeaker current. In Self's test, returning the supply decoupling capacitors to the wrong ground raised distortion more than ten times at 1 kHz and about a hundred times at 20 Hz (*published*).

## In the Three Amplifiers

Component values are *published*. Gains and corners are *calculated*.

| | Marantz 2275 | Onkyo A-8170 | Carver M-500t, left | Carver, right |
|---|---|---|---|---|
| Type | Non-inverting | Non-inverting | Non-inverting | Inverting, T-network |
| Upper resistor | 100 kΩ | 68 kΩ | 22 kΩ | 22 kΩ and 13 kΩ |
| Lower resistor | 4.3 kΩ | 360 Ω | 1.1 kΩ | 1 kΩ |
| Gain from the parts | 24.3 | 190 | 20.4 | 21.4 |
| Gain from the ratings | 24.5 | 169 | 20 | 20 |
| DC control | 47 µF and a trimmer | Servo | 470 µF | 470 µF |
| Corner frequency | 0.8 Hz | 0.8 Hz | 0.3 Hz | 0.3 Hz |
| Noise of the network | 8.3 nV/√Hz | 2.4 nV/√Hz | 4.2 nV/√Hz | Not calculated |

The Carver's left gain includes a small loss in its input resistors.

### Trimmer Against Servo

**The Marantz** has a trimmer that reaches its feedback node through 220 kΩ. Its full range moves the output by about ±0.6 V (*calculated*). The 100 kΩ from its input to ground equals the 100 kΩ from the output, so both transistors of the input pair see the same DC resistance. It is a tidy, self-contained design. It relies on a person to set it, and on parts not drifting afterward.

**The Onkyo** has a gain of 190 at DC and could not work that way. A mismatch of 20 mV, which its JFETs are allowed, would put 3.8 V at the output. The servo cancels it, continuously. It reaches the feedback point through 68 kΩ, the same as the feedback resistor, so each volt from the servo moves the output by one volt in the opposite direction.

The low 360 Ω is what makes that high gain quiet. It would have needed about 550 µF to reach the same 0.8 Hz corner around a capacitor instead. The servo does it with two 22 µF parts.

**The Carver** uses neither. No trimmer or servo appears on its schematic. An op-amp input with a DC gain of 1 or a little more has an offset small enough to leave alone (*inferred*).

### Two Channels, Two Circuits

The Carver's channels differ on purpose. For bridged use, one must invert. The left channel is the ordinary circuit. The right takes its input through 15 kΩ and uses a T-network of 22 kΩ, 13 kΩ, and 1 kΩ:

$$R_{eq} = 22 + 13 + \frac{22 \times 13}{1} = 321 \text{ k}\Omega \qquad G = \frac{321}{15} = 21.4$$

The two gains differ by 0.4 dB, less than the resistors' own 5% tolerance allows. **On this amplifier, comparing the right channel with the left does not work around the input op-amp.** The voltages there are supposed to differ.

One detail of its parts list is worth copying. On the page that lists this board's small resistors, nearly all are carbon. The two 22 kΩ feedback resistors, one in each channel, are metal film.

## Design Trade-offs

| Choice | In favor | Against |
|--------|----------|---------|
| Lower resistances | Less noise and offset | More heat, larger capacitor |
| Capacitor | Simple, fails gently | Large, ages, distorts if too small |
| Trimmer | Cheap, precise on the day | Drifts; one more thing to set wrongly |
| Servo | Corrects drift, no large capacitor | More parts, can hide or cause faults |
| Takeoff before the output coil | Easier to keep stable into difficult loads | Coil, relay, and wiring are not corrected |

### Which Resistors?

Metal film is the normal choice. Its value changes little with heat, voltage, or age.

The upper resistor does the hard work, with the full output voltage across it. In the running example it dissipates 36 mW and warms by about 5 °C. If its value followed that heat through each cycle, the result would be 3rd harmonic of up to 0.03%, assuming 100 parts per million per °C and 150 °C/W (*calculated*). The resistor's body needs seconds to warm, so only a small part of that remains even in the bass. The usual answer costs almost nothing: a resistor rated far above its load, or two in series.

The Onkyo's 360 Ω resistor is printed as a 1 W part, although it handles almost no power. Low self-heating is a possible reason (*inferred*).

## Simulation

{{< circuit caption="Calculated for the running example. More voltage across an electrolytic means more distortion. A larger capacitor simply has less voltage to distort." >}}
<svg viewBox="0 0 600 306" width="600" role="img" aria-label="Voltage across the feedback capacitor at full power against frequency, for 47, 220 and 1000 microfarads" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M60 40V240M135 40V240M211 40V240M310 40V240M385 40V240M461 40V240M560 40V240M60 240H560M60 190H560M60 140H560M60 90H560M60 40H560" stroke-width="0.8" opacity="0.25"/>
<path d="M60.0 58.1L65.0 63.0L70.0 68.0L75.0 73.0L80.0 78.0L85.0 83.0L90.0 88.0L95.0 93.0L100.0 97.9L105.0 102.8L110.0 107.6L115.0 112.3L120.0 116.9L125.0 121.5L130.0 125.9L135.0 130.3L140.0 134.5L145.0 138.6L150.0 142.6L155.0 146.5L160.0 150.3L165.0 154.0L170.0 157.5L175.0 160.9L180.0 164.2L185.0 167.4L190.0 170.5L195.0 173.4L200.0 176.3L205.0 179.0L210.0 181.6L215.0 184.1L220.0 186.6L225.0 188.9L230.0 191.1L235.0 193.3L240.0 195.3L245.0 197.3L250.0 199.1L255.0 201.0L260.0 202.7L265.0 204.3L270.0 205.9L275.0 207.4L280.0 208.9L285.0 210.3L290.0 211.6L295.0 212.8L300.0 214.1L305.0 215.2L310.0 216.3L315.0 217.4L320.0 218.4L325.0 219.4L330.0 220.3L335.0 221.2L340.0 222.0L345.0 222.8L350.0 223.6L355.0 224.3L360.0 225.0L365.0 225.7L370.0 226.3L375.0 227.0L380.0 227.5L385.0 228.1L390.0 228.6L395.0 229.1L400.0 229.6L405.0 230.1L410.0 230.5L415.0 231.0L420.0 231.4L425.0 231.8L430.0 232.1L435.0 232.5L440.0 232.8L445.0 233.2L450.0 233.5L455.0 233.8L460.0 234.0L465.0 234.3L470.0 234.6L475.0 234.8L480.0 235.0L485.0 235.3L490.0 235.5L495.0 235.7L500.0 235.9L505.0 236.1L510.0 236.2L515.0 236.4L520.0 236.6L525.0 236.7L530.0 236.9L535.0 237.0L540.0 237.1L545.0 237.3L550.0 237.4L555.0 237.5L560.0 237.6" stroke="#dc2626" stroke-width="2"/>
<path d="M60.0 190.0L65.0 192.2L70.0 194.3L75.0 196.3L80.0 198.2L85.0 200.1L90.0 201.9L95.0 203.5L100.0 205.2L105.0 206.7L110.0 208.2L115.0 209.6L120.0 210.9L125.0 212.2L130.0 213.5L135.0 214.7L140.0 215.8L145.0 216.9L150.0 217.9L155.0 218.9L160.0 219.8L165.0 220.7L170.0 221.6L175.0 222.4L180.0 223.2L185.0 224.0L190.0 224.7L195.0 225.4L200.0 226.0L205.0 226.7L210.0 227.3L215.0 227.8L220.0 228.4L225.0 228.9L230.0 229.4L235.0 229.9L240.0 230.3L245.0 230.8L250.0 231.2L255.0 231.6L260.0 232.0L265.0 232.3L270.0 232.7L275.0 233.0L280.0 233.3L285.0 233.6L290.0 233.9L295.0 234.2L300.0 234.4L305.0 234.7L310.0 234.9L315.0 235.2L320.0 235.4L325.0 235.6L330.0 235.8L335.0 236.0L340.0 236.2L345.0 236.3L350.0 236.5L355.0 236.6L360.0 236.8L365.0 236.9L370.0 237.1L375.0 237.2L380.0 237.3L385.0 237.5L390.0 237.6L395.0 237.7L400.0 237.8L405.0 237.9L410.0 238.0L415.0 238.1L420.0 238.2L425.0 238.2L430.0 238.3L435.0 238.4L440.0 238.5L445.0 238.5L450.0 238.6L455.0 238.7L460.0 238.7L465.0 238.8L470.0 238.8L475.0 238.9L480.0 238.9L485.0 239.0L490.0 239.0L495.0 239.1L500.0 239.1L505.0 239.2L510.0 239.2L515.0 239.2L520.0 239.3L525.0 239.3L530.0 239.3L535.0 239.4L540.0 239.4L545.0 239.4L550.0 239.4L555.0 239.5L560.0 239.5" stroke="#2563eb" stroke-width="2"/>
<path d="M60.0 228.8L65.0 229.3L70.0 229.8L75.0 230.3L80.0 230.7L85.0 231.1L90.0 231.5L95.0 231.9L100.0 232.3L105.0 232.6L110.0 233.0L115.0 233.3L120.0 233.6L125.0 233.9L130.0 234.1L135.0 234.4L140.0 234.7L145.0 234.9L150.0 235.1L155.0 235.3L160.0 235.6L165.0 235.8L170.0 235.9L175.0 236.1L180.0 236.3L185.0 236.5L190.0 236.6L195.0 236.8L200.0 236.9L205.0 237.1L210.0 237.2L215.0 237.3L220.0 237.4L225.0 237.6L230.0 237.7L235.0 237.8L240.0 237.9L245.0 238.0L250.0 238.1L255.0 238.1L260.0 238.2L265.0 238.3L270.0 238.4L275.0 238.5L280.0 238.5L285.0 238.6L290.0 238.7L295.0 238.7L300.0 238.8L305.0 238.8L310.0 238.9L315.0 238.9L320.0 239.0L325.0 239.0L330.0 239.1L335.0 239.1L340.0 239.2L345.0 239.2L350.0 239.2L355.0 239.3L360.0 239.3L365.0 239.3L370.0 239.4L375.0 239.4L380.0 239.4L385.0 239.4L390.0 239.5L395.0 239.5L400.0 239.5L405.0 239.5L410.0 239.6L415.0 239.6L420.0 239.6L425.0 239.6L430.0 239.6L435.0 239.6L440.0 239.7L445.0 239.7L450.0 239.7L455.0 239.7L460.0 239.7L465.0 239.7L470.0 239.7L475.0 239.8L480.0 239.8L485.0 239.8L490.0 239.8L495.0 239.8L500.0 239.8L505.0 239.8L510.0 239.8L515.0 239.8L520.0 239.8L525.0 239.8L530.0 239.9L535.0 239.9L540.0 239.9L545.0 239.9L550.0 239.9L555.0 239.9L560.0 239.9" stroke="#16a34a" stroke-width="2"/>
<text x="60" y="258" text-anchor="middle" fill="currentColor" stroke="none">5 Hz</text>
<text x="135" y="258" text-anchor="middle" fill="currentColor" stroke="none">10 Hz</text>
<text x="211" y="258" text-anchor="middle" fill="currentColor" stroke="none">20 Hz</text>
<text x="310" y="258" text-anchor="middle" fill="currentColor" stroke="none">50 Hz</text>
<text x="385" y="258" text-anchor="middle" fill="currentColor" stroke="none">100 Hz</text>
<text x="461" y="258" text-anchor="middle" fill="currentColor" stroke="none">200 Hz</text>
<text x="560" y="258" text-anchor="middle" fill="currentColor" stroke="none">500 Hz</text>
<text x="52" y="244" text-anchor="end" fill="currentColor" stroke="none">0 V</text>
<text x="52" y="194" text-anchor="end" fill="currentColor" stroke="none">0.25 V</text>
<text x="52" y="144" text-anchor="end" fill="currentColor" stroke="none">0.5 V</text>
<text x="52" y="94" text-anchor="end" fill="currentColor" stroke="none">0.75 V</text>
<text x="52" y="44" text-anchor="end" fill="currentColor" stroke="none">1 V</text>
<text x="60" y="24" text-anchor="start" fill="currentColor" stroke="none">Peak voltage across the capacitor at full power</text><text x="60" y="292" text-anchor="start" fill="#dc2626" stroke="none">47 µF</text><text x="130" y="292" text-anchor="start" fill="#2563eb" stroke="none">220 µF</text><text x="210" y="292" text-anchor="start" fill="#16a34a" stroke="none">1000 µF</text>
</svg>
{{< /circuit >}}

At 20 Hz, a 47 µF capacitor costs only 0.19 dB, which no listener would notice. Yet it has nearly five times the voltage of the 220 µF part. A frequency-response measurement would call both acceptable.

The Marantz does well here, in spite of its small 47 µF. Its lower resistor is large, so only 0.06 V appears across the capacitor at 20 Hz and full power. The price is in the noise row above.

These are ideal calculations that treat loop gain as infinite. A SPICE run adds the finite loop gain, but its capacitors are perfect, so **it will not show capacitor distortion.**

## Experimental Validation

Nothing has been measured yet. Useful checks on a working amplifier:

1. **Gain**, 1 kHz at a few volts, both channels. Agreement within the resistors' tolerance confirms the network.
2. **DC offset** at the output, cold and again after 30 minutes. The change matters as much as the value.
3. **Response below 20 Hz**, to find the actual corner. An aged capacitor raises it.
4. **Distortion at 20 Hz against 1 kHz.** A steep rise at low frequency points to the capacitor. Self gives 12 to 18 dB per octave for a capacitor, and about 6 for badly routed decoupling.
5. **Resistors**, powered off and with one leg lifted. Parallel paths make in-circuit readings low.

## Failure Modes

> **Hazard:** An open feedback path sends the output to a supply rail. That can destroy a loudspeaker at once and overheat the output stage. Never lift, probe, or resolder these parts with the power on. First power after any work here is through a limiter, with no loudspeaker connected.

| Symptom | Likely cause, and why | What to measure |
|---------|-----------------------|-----------------|
| Output at a rail | R<sub>F</sub> open: no report comes back | R<sub>F</sub>, power off; then both input voltages |
| Output near 0 V DC, but very quiet | R<sub>G</sub> or its capacitor open: the gain falls to 1 | Both, and the joints between them |
| Weak bass, distorted at high level | The capacitor has lost its value | The capacitor, out of circuit |
| Steady offset of tens or hundreds of millivolts | A shorted or leaky capacitor: DC now gets the full gain | DC across the capacitor; then its leakage |
| Offset that wanders with temperature | Mismatched input pair, worn trimmer, or leaky capacitor | Offset while warming each part gently, one at a time |
| Offset of several volts in a servo design | Servo faulty, at its limit, or without its supply | Servo output and supply voltages |
| Channels differ in level | A resistor has drifted | Both networks, one leg lifted |
| Hum in one channel | R<sub>G</sub>'s ground connection is broken or moved | Resistance from R<sub>G</sub> to the input ground |

A symptom suggests where to measure. It is not a diagnosis.

### Servos Fail in Two Directions

A servo that dies quietly leaves the raw offset, up to several volts in the Onkyo. A servo that fails *hard* is worse. If its output sticks near ±22 V, the regulated supply that appears to feed it, it can order the output toward the opposite polarity by a similar amount (*calculated*). The protection relay should then open. For this reason, an offset fault in a servo design begins with the servo's supply voltages, and not with the output stage.

### Replacing Parts

1. **Metal film, 1% or better, of the same value.** Replace both channels if the value or type changes.
2. **Replace an electrolytic lower-arm capacitor with the same or a larger value.** Going from 47 to 100 µF is safe for the response. Far larger values take longer to settle and can cause a thump at switch-on.
3. **Watch the polarity.** The voltage across this capacitor is only the offset, and may have either sign. A bipolar (non-polar) type is a sound choice where it fits.
4. **After an output-stage failure, suspect this capacitor.** The output may have stood at a rail, forcing it well beyond its rating or backward.
5. **Return every ground to its original point.** A tidier ground may be a noisier one.
6. **Set the offset last**, after the bias, with the amplifier warm.

*Continues in [Output Networks]({{< relref "output-networks" >}}), [Grounding and Signal Integrity]({{< relref "grounding-and-signal-integrity" >}}), and [Bring-Up and Troubleshooting]({{< relref "bring-up-and-troubleshooting" >}}).*

## References

- Douglas Self, [*Distortion in Power Amplifiers*](http://www.douglas-self.com/ampins/dipa/dipa.htm), sections 5.5 to 5.8, on decoupling, induction, the takeoff point, and capacitor distortion
- *Carver M-500t Service Manual*, pages 7, 8, and 13; *Onkyo Service Manual, Model A-8170*, schematic; *Marantz Service Manual, Model 2275*, page 5
- Mrki (Audiokarma), [Marantz 2275 schematic, redrawn](https://akdatabase.org/AKview/albums/userpics/10007/Marantz%202275%20Schematic%20HiRes%20ALL.pdf); not an official document, checked against the manual's parts list
- `ee-notebook`, *Feedback & Loop Intuition*
- Further reading, not yet reviewed for this page: Bob Cordell, *Designing Audio Power Amplifiers*, on DC servos and feedback resistors

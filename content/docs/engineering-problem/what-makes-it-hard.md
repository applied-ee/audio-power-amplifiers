---
title: "What Makes It Hard?"
weight: 10
---
{{< katex >}}{{< /katex >}}

# What Makes It Hard?

Start with a requirement that fits in one sentence:

> Design an amplifier that accepts a 1 V RMS audio signal and delivers 100 W into an 8 Ω loudspeaker without significantly altering the waveform.

Nothing in it sounds difficult. The voltage has to go up, some current has to be available, and the shape has to stay the same. A few lines of arithmetic turn the sentence into a specification, and for a moment the problem looks solved.

## The Arithmetic

Power into a resistance fixes the output voltage:

$$V_{RMS} = \sqrt{P R} = \sqrt{100 \times 8} = 28.28 \text{ V}$$

A sine wave peaks at √2 times its RMS value, which sets how far the output has to swing in each direction:

$$V_{peak} = \sqrt{2} \times 28.28 = 40 \text{ V}$$

The load turns that voltage into a current:

$$I_{peak} = \frac{V_{peak}}{R} = \frac{40}{8} = 5 \text{ A}$$

And with 1 V RMS at the input, the voltage gain follows:

$$A_v = 20 \log_{10}(28.28) = 29.03 \text{ dB}$$

| Quantity | Value |
|----------|-------|
| Output voltage | 28.28 V RMS |
| Peak output voltage | ±40 V |
| Peak output current | ±5 A |
| Voltage gain | 28.28× (29.03 dB) |

So the amplifier needs a gain of about 28, supply rails somewhat beyond ±40 V, and output devices good for 5 A. The examples below assume ±45 V rails, which leaves 5 V of headroom. All of the figures on this page are calculated from idealized conditions; none are measurements.

Every number in that table is correct, and an amplifier designed from the table alone would probably not survive its first evening. The arithmetic quietly assumed a resistor for a load, perfect devices, a rigid supply, and a constant temperature. The rest of this page removes those assumptions one at a time.

## The Loudspeaker Is Not a Resistor

"8 Ω" is a nominal rating. A real loudspeaker is a motor attached to a mechanical resonance, often fed through a crossover network, and its impedance moves with frequency. It climbs well above nominal at the bass resonance, rises again at high frequencies because the voice coil is an inductor, and dips below nominal in between.

The dips cost current. If the impedance falls to 4 Ω at some frequency, the same 40 V peak demands 10 A rather than 5 A.

The phase angle costs heat, and it is easier to overlook. With a resistor, peak current arrives when the output is close to the supply rail, so little voltage is left across the output device. With a reactive load, current and voltage peak at different times. In the extreme case of a purely reactive 8 Ω load, 5 A flows as the output passes through zero, with the full 45 V across the device: 225 W at that instant, and the peak elsewhere in the cycle is higher still. Into a resistor, the same ideal output stage never exceeds about 63 W per device at any instant.

*Continues in [Understanding the Load]({{< relref "understanding-the-load" >}}) and [Output Stage]({{< relref "output-stage" >}}).*

## Transistors Are Not Linear

A bipolar transistor's collector current depends exponentially on its base-emitter voltage. At room temperature, about 18 mV more doubles the current and about 60 mV more multiplies it by ten. A MOSFET follows a different curve, but it is still a curve.

Amplifying with a curved device bends the waveform, and a bent sine wave contains frequencies that were not in the original. The usual countermeasures are to keep each device working over a small part of its curve, to pair devices so their curvatures partly cancel, and to compare the output with the input and correct the difference. Much of a power amplifier's schematic exists for one of those three reasons.

*Continues in [Understanding Distortion]({{< relref "understanding-distortion" >}}) and [Semiconductor Devices]({{< relref "semiconductor-devices" >}}).*

## The Supply Voltage Moves

The simplest and most common linear supply is a transformer, a rectifier, and a pair of large reservoir capacitors. On 60 Hz mains the capacitors are topped up 120 times a second and are on their own in between. Drawing 5 A from a 10,000 µF capacitor for one of those 8.3 ms intervals pulls the rail down by roughly 4 V, most of the headroom allowed above.

The rail therefore carries ripple at twice the mains frequency, plus a sagging image of the music itself. The amplifier has to reject both. Otherwise the supply becomes a second, unwanted input.

*Continues in [Power Supplies]({{< relref "power-supplies" >}}).*

## Everything Changes With Temperature

For a fixed collector current, a silicon transistor's base-emitter voltage falls by about 2 mV for each degree Celsius of warming. Read the other way around: hold the voltage fixed, warm the junction by 10 °C, and the current roughly doubles.

In an output stage that is a trap. More current makes more heat, and more heat makes more current. Unless something intervenes, the loop runs until the device fails. This is thermal runaway, and preventing it is why the bias circuit has to sense the temperature of the devices it controls.

Heat is also unavoidable. An ideal Class B stage on ±45 V rails delivering 100 W into 8 Ω dissipates about 43 W. Its worst case, about 51 W, comes at a *lower* output power. The heatsink has to be sized for the middle of the range, not the top.

*Continues in [Bias Networks]({{< relref "bias-networks" >}}) and [Thermal Engineering]({{< relref "thermal-engineering" >}}).*

## Feedback Can Turn on Its Owner

Negative feedback is the most powerful tool available. Build far more gain than needed, compare a scaled copy of the output with the input, and let the surplus gain drive the difference toward zero. Distortion, supply ripple, and drift inside the loop all shrink together.

The correction takes time, though. Every stage adds delay, and delay is phase shift that grows with frequency. If the shift around the loop accumulates another 180° while there is still gain to spare, the correction arrives upside down. The feedback then reinforces the error, and the amplifier becomes an oscillator, often at a frequency far too high to hear, while its output devices overheat.

Taming that means deliberately rolling the gain off, which has its own price: less correction at high frequencies, and a limit on how fast the output can move. A 40 V peak at 20 kHz already needs about 5 V/µs.

*Continues in [Negative Feedback]({{< relref "negative-feedback" >}}) and [Frequency Compensation]({{< relref "frequency-compensation" >}}).*

## Wires Are Components

On a schematic a line is a perfect connection. On a board it is a resistor and an inductor, with some capacitance to its neighbors. A trace 1 mm wide and 100 mm long in standard 1 oz copper is about 50 mΩ, and drops 0.25 V at 5 A.

The drop itself is rarely the problem. Sharing it is. If the loudspeaker's return current and the input's ground reference have just 1 mΩ in common, 5 A develops 5 mV across it, only 78 dB below the 40 V output peak. An error of that size can dominate the distortion of an otherwise excellent amplifier, and no component on the schematic is responsible for it.

*Continues in [Grounding and Signal Integrity]({{< relref "grounding-and-signal-integrity" >}}) and [PCB Design]({{< relref "pcb-design" >}}).*

## The Quiet Parts Count Too

An amplifier rated at 100 W spends most of its life delivering far less. One milliwatt, 50 dB below full power, is only 89 mV RMS across the load, and music has detail well below that.

This changes what "low distortion" has to mean. Clipping happens at the top of the range, but crossover distortion happens around zero volts, where every signal has to pass. As the signal gets smaller, a fixed-size kink at zero becomes a *larger* fraction of it. An amplifier can look excellent at full power and poor at the level where it is normally used.

*Continues in [Noise and Dynamic Range]({{< relref "noise-and-dynamic-range" >}}) and [Class AB]({{< relref "class-ab" >}}).*

## Something Will Go Wrong

Speaker leads get shorted, vents get blocked, and parts age. An amplifier stands between a high-energy supply and an expensive loudspeaker, so its failures travel.

The classic case is an output transistor that fails short. The loudspeaker is then connected straight to the supply rail. A nominal 8 Ω driver might have a DC resistance near 6 Ω, and 45 V across that is over 300 W of steady DC heating in a coil that is no longer moving to cool itself. The transistor may cost a few dollars; the driver costs much more, and an overheated voice coil can start a fire.

*Continues in [Protection Circuits]({{< relref "protection-circuits" >}}) and [Electrical Safety]({{< relref "electrical-safety" >}}).*

## The Instruments Have Limits

Suppose the finished amplifier is meant to have 0.001% distortion. At full output that is about 280 µV of error riding on 28 V. Seeing it requires a signal source cleaner than the amplifier, an analyzer quieter than the residue, and a hookup that does not add a ground loop of its own.

Without those, the result describes the test setup rather than the amplifier. Knowing what the bench can resolve is part of knowing what the amplifier does.

*Continues in [Measuring Amplifier Performance]({{< relref "measuring-amplifier-performance" >}}) and [The Amplifier Workbench]({{< relref "the-amplifier-workbench" >}}).*

## The Fixes Fight Each Other

Each of these problems has a well-known answer. What makes the design hard is that the answers interfere:

| Improving... | ...by | Costs |
|--------------|-------|-------|
| Crossover linearity | More standing current in the output stage | Heat at idle, thinner margin against thermal runaway |
| Distortion | More feedback | Stability margin, especially into reactive loads |
| Stability | Heavier compensation | High-frequency correction, slew rate |
| Headroom | Higher supply rails | Dissipation, voltage stress on every device |
| Current capability | Paralleled output devices | More capacitance to drive, current sharing to manage |
| Ripple | Larger reservoir capacitors | Inrush current, stored energy, stress on the rectifier |
| Survival | Protection circuits | Risk of tripping on legitimate reactive loads |

There is no setting that wins every row. A design is a chosen position among these compromises, and it can only be defended against a stated requirement. That is why this part of the book is about requirements and measurement, and circuits wait until the next one.

## Design and Repair Ask the Same Question

The table reads in both directions. A designer uses it to decide what to give up. On a repair bench, it explains what is being seen: a hot heatsink at idle points toward the bias circuit, hum toward the reservoir capacitors or the grounding, and a cooked output network toward oscillation. Each is a place to begin measuring rather than a diagnosis.

In both cases the useful question is the same: *what is this part of the circuit for, and what happens when it stops doing it?* The rest of the book answers that one subsystem at a time.

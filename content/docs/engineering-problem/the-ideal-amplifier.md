---
title: "The Ideal Amplifier"
weight: 20
---
{{< katex >}}{{< /katex >}}

# The Ideal Amplifier

The previous chapter asked for 1 V RMS in, 100 W into 8 Ω out, and no significant change to the waveform. Before asking how close a circuit can come, it helps to describe the amplifier that meets the requirement exactly.

It takes one line:

$$v_{out}(t) = A_v \times v_{in}(t)$$

The output is the input multiplied by a constant. The constant does not depend on signal size, frequency, temperature, the source, or the load. No such amplifier can be built, but it is still useful. Most of the specifications on a data sheet describe one way a real amplifier departs from that line.

Unless marked *published*, the figures on this page are calculated. None are measurements.

## Three Numbers Describe It

From the outside, an amplifier can be modeled with three parts: a resistance across the input, a voltage source controlled by the input voltage, and a resistance in series with the output.

{{< circuit caption="A source, an amplifier, and a load. The ideal amplifier has infinite input impedance and zero output impedance, so both voltage dividers disappear." >}}
<svg viewBox="0 0 680 250" width="680" role="img" aria-label="Signal source with series resistance R s driving an amplifier modeled as input impedance Z in, a controlled voltage source A v times v in, and series output impedance Z out, connected to load R L" fill="none" stroke="currentColor" stroke-width="1.6" font-family="Helvetica,Arial,sans-serif" font-size="14">
  <rect x="215" y="30" width="300" height="190" rx="8" stroke="#2563eb" stroke-dasharray="6 4"/>
  <path d="M50 105V70H100M160 70H260V105M260 165V200H50V145"/>
  <circle cx="50" cy="125" r="20"/>
  <path d="M40 125q5 -10 10 0t10 0"/>
  <rect x="100" y="60" width="60" height="20"/>
  <rect x="250" y="105" width="20" height="60"/>
  <path d="M370 107V70H410M470 70H610V105M610 165V200H370V163"/>
  <path d="M370 107L398 135L370 163L342 135Z"/>
  <path d="M365 124h10M370 119v10M365 147h10"/>
  <rect x="410" y="60" width="60" height="20"/>
  <rect x="600" y="105" width="20" height="60"/>
  <g fill="currentColor" stroke="none">
    <text x="8" y="130">vs</text>
    <text x="122" y="50">Rs</text>
    <text x="278" y="140">Zin</text>
    <text x="222" y="93">vin</text>
    <text x="404" y="140">Av · vin</text>
    <text x="426" y="50">Zout</text>
    <text x="555" y="93">vout</text>
    <text x="628" y="140">RL</text>
    <circle cx="215" cy="70" r="3.5"/><circle cx="215" cy="200" r="3.5"/>
    <circle cx="515" cy="70" r="3.5"/><circle cx="515" cy="200" r="3.5"/>
    <text x="365" y="242" text-anchor="middle" fill="#2563eb">Amplifier</text>
  </g>
</svg>
{{< /circuit >}}

| Property | Ideal value | What it guarantees |
|----------|-------------|--------------------|
| Voltage gain | Constant | The output has the input's shape |
| Input impedance | Infinite | The amplifier does not disturb the source |
| Output impedance | Zero | The load does not disturb the amplifier |

Combining the two dividers with the gain gives the overall result:

$$\frac{v_{out}}{v_s} = \frac{Z_{in}}{R_s + Z_{in}} \times A_v \times \frac{R_L}{Z_{out} + R_L}$$

In the ideal case the first and last fractions are exactly 1. The gain from source to load is then the voltage gain alone, whatever is connected at either end.

## Voltage Gain

The running example needs 28.28 V RMS from a 1 V RMS input, a gain of 28.28, or 29.03 dB. Plotted as output against input, an ideal amplifier is a straight line through the origin, and its slope is the gain.

{{< circuit caption="Transfer curve for a gain of 28.28. The ideal line continues forever. A real amplifier must flatten near its supply rails, drawn here as an idealized limit at ±45 V." >}}
<svg viewBox="0 0 480 320" width="480" role="img" aria-label="Output voltage against input voltage: a straight ideal line, and a real curve that follows it until it flattens at plus and minus 45 volts" fill="none" stroke="currentColor" stroke-width="1.6" font-family="Helvetica,Arial,sans-serif" font-size="13">
  <path d="M40 160H440M240 20V300" opacity="0.6"/>
  <path d="M60 70H420M60 250H420" stroke-dasharray="3 5" opacity="0.6"/>
  <path d="M116.3 300L363.7 20" stroke="#2563eb" stroke-dasharray="7 4" stroke-width="2"/>
  <path d="M70 250H160.4L319.6 70H410" stroke-width="2.4"/>
  <g fill="currentColor" stroke="none">
    <text x="444" y="164">vin</text>
    <text x="246" y="18">vout</text>
    <text x="64" y="62">+45 V</text>
    <text x="374" y="268">−45 V</text>
    <text x="372" y="34" fill="#2563eb">Ideal</text>
    <text x="350" y="90">Real</text>
  </g>
</svg>
{{< /circuit >}}

The line makes three separate promises:

- **It is straight** — the gain is the same for a large signal as for a small one. Any curve or kink creates frequencies that were not in the input. That is [distortion]({{< relref "understanding-distortion" >}}).
- **It passes through zero** — no input means no output. A real amplifier has a small DC offset, which pushes a steady current through the loudspeaker.
- **It never ends** — the ideal has no supply rails. A real output stops near its rails, and the waveform is flattened. That is clipping.

The same line has to hold at every audio frequency. If the gain changes with frequency, the tonal balance changes, even though a single sine wave still comes out as a sine wave.

Two changes are harmless to the shape. A constant delay moves the waveform later without altering it, and an inverting amplifier turns it upside down. Polarity still matters when two channels play together, because one inverted channel cancels bass from the other.

### Gain Is a Choice, Not a Score

The three case studies show how widely the gain can vary. Each value is calculated from the *published* rated power into 8 Ω and the *published* input for that power.

| | Input | Output for rated power | Voltage gain |
|---|-------|------------------------|--------------|
| Running example | 1 V | 28.28 V (100 W) | 28.3 (29.0 dB) |
| Marantz 2275 | 1 V at MAIN IN | 24.49 V (75 W) | 24.5 (27.8 dB) |
| Onkyo A-8170 | 150 mV at CD Direct | 25.30 V (80 W) | 169 (44.5 dB) |
| Carver M-500t | 2.0 V | 40.00 V (200 W) | 20 (26.0 dB) |

The most powerful amplifier has the lowest gain. Gain says how much input is needed to reach full output. The supply rails and output devices decide how much output there is.

The Onkyo's figure is high because in CD Direct only the volume control comes before the power amplifier. The other two are designed to follow a preamp that supplies some of the gain. High gain has a cost: noise at the input is multiplied along with the music, so 1 µV of input noise becomes about 169 µV at the Onkyo's gain and about 25 µV at the Marantz's.

## Input Impedance

Infinite input impedance means the amplifier senses the source's voltage and draws no current from it. A real input draws a little, and the source's own resistance then loses some of the signal.

The running example uses 22 kΩ, for a reason given in [Designing a Class AB Amplifier]({{< relref "designing-a-class-ab-amplifier" >}}):

| Source resistance | Signal reaching the input | Loss |
|-------------------|---------------------------|------|
| 100 Ω | 99.5% | 0.04 dB |
| 1 kΩ | 95.7% | 0.39 dB |
| 10 kΩ | 68.8% | 3.25 dB |

A small, constant loss is only a slight change in volume. The larger concern is a loss that varies. Cable and input capacitance lower the input impedance as frequency rises, so a high-resistance source loses treble first. An input impedance that varies with signal level is worse, because it bends the waveform before the amplifier has done anything.

The usual target is therefore an input impedance at least ten times the source's, not a matched one.

## Output Impedance

Zero output impedance means the output voltage stays put regardless of the current drawn. This is a voltage source: the amplifier chooses the voltage, and the load chooses the current.

That matters because a loudspeaker's impedance changes with frequency. With any output impedance in the way, the voltage at the loudspeaker follows those changes. For an illustrative load that swings between 4 Ω and 30 Ω:

| Output impedance | Level at 4 Ω | Level at 30 Ω | Variation |
|------------------|--------------|---------------|-----------|
| 0 Ω | 0 dB | 0 dB | None |
| 0.16 Ω | −0.34 dB | −0.05 dB | 0.3 dB |
| 2 Ω | −3.52 dB | −0.56 dB | 3.0 dB |

With 2 Ω, the loudspeaker's impedance curve becomes a 3 dB error in the frequency response.

### Damping Factor

Output impedance is usually published as damping factor, the ratio of the load to the output impedance:

$$DF = \frac{R_L}{Z_{out}}$$

Working backward from the *published* figures, and assuming they refer to 8 Ω:

| | Damping factor | Output impedance |
|---|----------------|------------------|
| Marantz 2275 | 60 | 0.13 Ω |
| Onkyo A-8170 | 50 | 0.16 Ω |
| Carver M-500t | More than 30 | Less than 0.27 Ω |

None of these is zero, but all are small next to the load. Cable resistance and the loudspeaker's own voice coil, often around 6 Ω, are in the same path, so shaving the last fraction of an ohm soon stops mattering.

*Continues in [Understanding the Load]({{< relref "understanding-the-load" >}}).*

### Two Common Confusions

- **"8 Ω output" does not mean 8 Ω of output impedance** — it is the load the amplifier is rated to drive. Matching the two would give maximum power transfer from a fixed source, but half of the power would become heat inside the amplifier and the output voltage would fall by half.
- **Low output impedance does not mean unlimited current** — output impedance describes how the voltage shifts while the amplifier is working normally. Maximum current is a separate limit, set by the supply, the output devices, and the protection circuit.

## Current Gain and Power Gain

Voltage gain is only part of the job. With its 22 kΩ input, the running example draws about 45 µA from the source and delivers 3.54 A to the load.

| Quantity | Input | Output | Gain |
|----------|-------|--------|------|
| Voltage | 1 V RMS | 28.28 V RMS | 28.3 (29.0 dB) |
| Current | 45.5 µA RMS | 3.54 A RMS | 78,000 (97.8 dB) |
| Power | 45.5 µW | 100 W | 2.2 million (63.4 dB) |

In decibels, voltage and current gain are 20 times the base-10 logarithm of the ratio, while power gain is 10 times.

The current gain is thousands of times larger than the voltage gain. This is why so much of a power amplifier is devoted to [drivers]({{< relref "driver-stage" >}}) and [output devices]({{< relref "output-stage" >}}) that add almost no voltage gain.

These two gains are results, not design targets. They depend on the load and the input impedance, and an ideal amplifier drawing no input current would have infinite current and power gain. Voltage gain is the one that is specified.

### Where the Power Comes From

Almost none of the 100 W comes from the input. An amplifier does not enlarge a signal so much as use a small signal to control power from its supply. The ideal version would pass that power to the load without waste. A real one turns part of it into heat, and the [architectures]({{< relref "/docs/architectures" >}}) differ largely in how much.

## Testing the Ideal Against a Rating

A voltage source with unlimited current makes a clear prediction: halve the load resistance and the power doubles.

$$P = \frac{V_{RMS}^2}{R_L}$$

For the running example, 100 W into 8 Ω becomes 200 W into 4 Ω and 400 W into 2 Ω. The peak current rises from 5 A to 10 A to 20 A.

The Marantz's *published* ratings show where a real amplifier leaves that path:

| Load | Published power | Output voltage | Output current |
|------|-----------------|----------------|----------------|
| 16 Ω | 40 W | 25.3 V RMS | 1.6 A RMS |
| 8 Ω | 75 W | 24.5 V RMS | 3.1 A RMS |
| 4 Ω | 75 W | 17.3 V RMS | 4.3 A RMS |

From 16 Ω to 8 Ω the voltage barely changes and the power nearly doubles, as the ideal predicts. From 8 Ω to 4 Ω the power does not rise at all. Something other than voltage has become the limit. The rating alone does not say what: supply sag, device current, heat, and protection are all candidates.

This is a comparison of rated output, not of small-signal output impedance. The same amplifier can hold its voltage closely at 1 W and still run out of capability into 4 Ω at full power.

## Checking a Real Amplifier

Gain and output impedance can both be found from the terminals, without opening the case. A signal generator, a true-RMS meter that is accurate at the test frequency, and an 8 Ω resistor are enough. A 1 kHz tone and about 1 V RMS at the output are convenient. That is only 0.125 W in the resistor.

> **Hazard:** Do not assume the negative speaker terminal is ground. In a bridged amplifier, and in some others, it is driven. Connecting the ground clip of a mains-powered oscilloscope there can short the output stage. Check the schematic first, or use a battery-powered meter.

1. **Check for DC first** — with no signal and no load, measure DC volts at the speaker terminals. The ideal is zero, and a healthy amplifier typically reads within some tens of millivolts. Do not connect a loudspeaker if there are volts present.
2. **Find the voltage gain** — with the resistor connected, divide the output voltage by the input voltage. Record the volume and tone settings, since they are part of the result.
3. **Find the output impedance** — measure the output with the resistor disconnected, then connected, without touching the input level:

$$Z_{out} = R_L \times \frac{V_{unloaded} - V_{loaded}}{V_{loaded}}$$

For 0.16 Ω and an 8 Ω load, 1.000 V loaded would read 1.020 V unloaded. The answer depends on a 20 mV difference, so both readings should be taken directly at the amplifier's terminals. Otherwise the test leads become part of the measurement.

### When the Numbers Are Wrong

In a stereo amplifier the other channel is often the best reference available. A difference between channels narrows the search, but it is not yet a diagnosis.

| Symptom | A likely cause | What to measure next |
|---------|----------------|----------------------|
| One channel is quieter, with or without a load | A dirty control or switch, or a changed resistor in the feedback network | Signal level before and after the control; feedback resistor values, with power off and capacitors discharged |
| One channel drops much more under load | Resistance in the output path, such as a worn relay contact or cracked solder joint | AC voltage across the closed relay contact while driving the test resistor; a healthy contact drops very little |
| Steady DC with no input | A fault in a direct-coupled stage, the offset adjustment, or the servo | Supply rails first, then DC voltages stage by stage, compared with the good channel |
| Peaks flatten far below rated power | A low supply rail, or protection limiting early | Both rails under load, and whether one or both peaks are clipped |

The second row shows how sensitive the output is. A relay contact that has worn to 0.5 Ω, outside the feedback loop and in series with 0.16 Ω, cuts the damping factor from 50 to about 12.

> **Hazard:** The follow-up checks inside the case expose mains wiring, supply rails, and reservoir capacitors that can stay charged after the power is disconnected. Read [Electrical Safety]({{< relref "electrical-safety" >}}) and [Bring-Up and Troubleshooting]({{< relref "bring-up-and-troubleshooting" >}}) before removing a cover.

## What the Ideal Leaves Out

Each promise the ideal makes corresponds to a specification, and to a part of this book that deals with breaking it.

| The ideal... | A real amplifier has... | Continues in |
|--------------|-------------------------|--------------|
| Has constant gain at every level | Distortion | [Understanding Distortion]({{< relref "understanding-distortion" >}}) |
| Adds nothing of its own | Noise and hum | [Noise and Dynamic Range]({{< relref "noise-and-dynamic-range" >}}) |
| Has constant gain at every frequency | Limited bandwidth and slew rate | [Frequency Compensation]({{< relref "frequency-compensation" >}}) |
| Gives zero out for zero in | DC offset | [Input Stage]({{< relref "input-stage" >}}), [Feedback Networks]({{< relref "feedback-networks" >}}) |
| Ignores the load | Output impedance and current limits | [Understanding the Load]({{< relref "understanding-the-load" >}}) |
| Ignores its supply | Rails that sag, ripple, and run out | [Power Supplies]({{< relref "power-supplies" >}}) |
| Wastes nothing | Heat | [Thermal Engineering]({{< relref "thermal-engineering" >}}) |

No single part can keep all of these promises. The most common approach is to build an amplifier with far more gain than it needs, then spend the surplus on pulling the result back toward the ideal line. That is [Negative Feedback]({{< relref "negative-feedback" >}}), and most of the circuits in this book are arranged around it.

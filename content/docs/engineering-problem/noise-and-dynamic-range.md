---
title: "Noise and Dynamic Range"
weight: 50
---
{{< katex >}}{{< /katex >}}

# Noise and Dynamic Range

Distortion needs a signal. Noise does not. Turn an amplifier on, play nothing, and put an ear near the tweeter: whatever is there belongs to the amplifier.

Noise sets the bottom of the usable range, just as the supply rails set the top. The distance between them is the **dynamic range**. This chapter asks what sits at the bottom, how much of it can be avoided, and how to tell a normal hiss from a fault.

Unless marked *published*, the values on this page are calculated. None are measurements. The script is in `tools/noise/`.

## Two Kinds of Unwanted Sound

The first question is always which kind it is, because the two have different causes and different cures.

| | Hiss | Hum and buzz |
|---|------|--------------|
| Sounds like | Steady rushing, no pitch | A low note, or a harsher buzz |
| Spectrum | Spread over all frequencies | Narrow lines at the mains frequency and its multiples |
| Source | Physics, inside the components | The mains, leaking in through wiring, supply, or magnetic fields |
| Can it be removed? | Reduced, never eliminated | In principle, yes |

{{< circuit caption="A sketch, not a measurement: a broad floor of hiss, with hum standing above it as separate lines. Frequencies are for 60 Hz mains." >}}
<svg viewBox="0 0 620 270" width="620" role="img" aria-label="Sketch of a noise spectrum: a broad hiss floor with narrow hum lines at 60 and 120 hertz and their multiples" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M60 40V240M181 40V240M354 40V240M528 40V240M580 40V240" stroke-width="0.6" opacity="0.3"/>
<path d="M60 240H580" stroke-width="1"/>
<path d="M60.0 174.5L62.0 177.9L64.0 176.4L66.0 179.1L68.0 179.6L70.0 174.3L72.0 174.1L74.0 182.6L76.0 177.1L78.0 177.2L80.0 185.1L82.0 180.1L84.0 184.1L86.0 180.8L88.0 182.7L90.0 178.1L92.0 183.2L94.0 185.8L96.0 182.7L98.0 185.1L100.0 184.7L102.0 178.9L104.0 186.2L106.0 184.8L108.0 182.1L110.0 179.7L112.0 188.3L114.0 184.7L116.0 187.4L118.0 189.3L120.0 187.9L122.0 190.2L124.0 185.2L126.0 189.6L128.0 186.3L130.0 191.4L132.0 191.1L134.0 183.6L136.0 184.2L138.0 185.3L140.0 193.0L142.0 188.0L144.0 190.1L146.0 187.1L148.0 189.4L150.0 188.4L152.0 188.3L154.0 190.9L156.0 191.1L158.0 194.6L160.0 192.6L162.0 195.3L164.0 194.8L166.0 196.3L168.0 193.4L170.0 188.5L172.0 195.7L174.0 197.0L176.0 196.6L178.0 193.4L180.0 195.1L182.0 190.3L184.0 196.7L186.0 194.3L188.0 191.6L190.0 189.6L192.0 197.7L194.0 199.2L196.0 190.4L198.0 197.7L200.0 194.0L202.0 191.6L204.0 193.2L206.0 198.2L208.0 199.4L210.0 191.3L212.0 197.1L214.0 191.6L216.0 198.5L218.0 194.8L220.0 200.5L222.0 201.6L224.0 197.0L226.0 202.1L228.0 195.4L230.0 193.2L232.0 198.6L234.0 193.1L236.0 194.9L238.0 197.1L240.0 199.3L242.0 194.9L244.0 193.9L246.0 202.3L248.0 196.9L250.0 203.5L252.0 203.0L254.0 197.9L256.0 198.9L258.0 199.6L260.0 200.9L262.0 200.6L264.0 200.3L266.0 201.0L268.0 204.4L270.0 200.1L272.0 199.5L274.0 202.5L276.0 197.8L278.0 198.5L280.0 205.4L282.0 200.9L284.0 201.3L286.0 196.0L288.0 200.1L290.0 201.9L292.0 196.3L294.0 202.4L296.0 202.6L298.0 197.0L300.0 202.8L302.0 201.2L304.0 203.4L306.0 200.3L308.0 203.9L310.0 204.3L312.0 197.2L314.0 197.6L316.0 203.9L318.0 206.8L320.0 199.7L322.0 201.9L324.0 203.3L326.0 200.6L328.0 201.1L330.0 200.7L332.0 201.3L334.0 203.6L336.0 200.7L338.0 201.5L340.0 205.5L342.0 198.1L344.0 203.6L346.0 205.3L348.0 201.1L350.0 200.3L352.0 206.2L354.0 200.6L356.0 200.1L358.0 202.6L360.0 205.3L362.0 199.4L364.0 201.6L366.0 201.8L368.0 206.8L370.0 202.9L372.0 207.1L374.0 200.3L376.0 202.0L378.0 205.1L380.0 207.5L382.0 203.2L384.0 201.0L386.0 200.0L388.0 204.1L390.0 200.7L392.0 206.9L394.0 207.3L396.0 200.8L398.0 201.7L400.0 207.0L402.0 205.4L404.0 207.1L406.0 202.5L408.0 200.4L410.0 202.0L412.0 207.1L414.0 201.9L416.0 202.6L418.0 203.4L420.0 203.4L422.0 203.3L424.0 208.5L426.0 200.8L428.0 199.3L430.0 208.7L432.0 208.1L434.0 209.2L436.0 203.7L438.0 208.9L440.0 208.7L442.0 201.6L444.0 206.9L446.0 207.8L448.0 206.1L450.0 204.7L452.0 202.4L454.0 202.9L456.0 201.8L458.0 200.2L460.0 205.4L462.0 202.4L464.0 207.7L466.0 200.0L468.0 208.6L470.0 206.5L472.0 208.8L474.0 208.6L476.0 208.6L478.0 205.4L480.0 199.8L482.0 207.1L484.0 201.4L486.0 202.7L488.0 206.3L490.0 204.9L492.0 203.8L494.0 209.1L496.0 205.8L498.0 203.1L500.0 202.2L502.0 208.3L504.0 204.5L506.0 207.6L508.0 203.3L510.0 201.7L512.0 205.1L514.0 207.9L516.0 201.5L518.0 207.7L520.0 209.0L522.0 207.9L524.0 208.0L526.0 199.9L528.0 206.1L530.0 208.4L532.0 200.3L534.0 202.5L536.0 202.5L538.0 205.1L540.0 204.1L542.0 204.6L544.0 207.6L546.0 199.9L548.0 200.4L550.0 201.1L552.0 201.1L554.0 200.5L556.0 209.6L558.0 208.4L560.0 200.7L562.0 204.9L564.0 203.0L566.0 203.0L568.0 203.4L570.0 206.4L572.0 205.8L574.0 203.5L576.0 201.8L578.0 203.2L580.0 201.1" stroke="#64748b" stroke-width="1.6"/>
<path d="M142.7 215V95" stroke="#dc2626" stroke-width="3"/>
<path d="M194.9 215V70" stroke="#2563eb" stroke-width="3"/>
<path d="M247.1 215V115" stroke="#2563eb" stroke-width="3"/>
<path d="M277.6 215V140" stroke="#2563eb" stroke-width="3"/>
<path d="M299.2 215V157" stroke="#2563eb" stroke-width="3"/>
<path d="M225.4 215V145" stroke="#dc2626" stroke-width="3"/>
<text x="60" y="258" text-anchor="middle" fill="currentColor" stroke="none" >20 Hz</text>
<text x="181" y="258" text-anchor="middle" fill="currentColor" stroke="none" >100 Hz</text>
<text x="354" y="258" text-anchor="middle" fill="currentColor" stroke="none" >1 kHz</text>
<text x="528" y="258" text-anchor="middle" fill="currentColor" stroke="none" >10 kHz</text>
<text x="137" y="90" text-anchor="end" fill="currentColor" stroke="none" >60 Hz</text>
<text x="203" y="74" text-anchor="start" fill="currentColor" stroke="none" >120 Hz and multiples</text>
<text x="423" y="180" text-anchor="middle" fill="currentColor" stroke="none" >Hiss</text>
<text x="60" y="26" text-anchor="start" fill="currentColor" stroke="none" >Noise level, by frequency</text>
</svg>
{{< /circuit >}}

## Where Hiss Comes From

### Thermal Noise

The electrons in any resistor are in constant random motion because of heat. That motion produces a small random voltage, even in a perfect resistor connected to nothing:

$$e_n = \sqrt{4 k T R B}$$

Here k is Boltzmann's constant, T is the absolute temperature, R is the resistance, and B is the bandwidth. No manufacturer can sell a resistor without it.

| Resistance | Noise density | Total, 20 Hz to 20 kHz |
|------------|---------------|------------------------|
| 100 Ω | 1.3 nV/√Hz | 0.18 µV |
| 1 kΩ | 4.1 nV/√Hz | 0.57 µV |
| 10 kΩ | 12.8 nV/√Hz | 1.8 µV |
| 47 kΩ | 27.8 nV/√Hz | 3.9 µV |

Noise rises with the square root of resistance, so 100 times the resistance gives 10 times the noise. This is why low-noise circuits use low resistor values wherever the signal is small.

### Transistor Noise

- **Shot noise** — current crossing a junction arrives as individual electrons, not a smooth flow. The noise grows with the square root of the current. In a bipolar transistor the base current's shot noise flows through the source resistance and becomes a voltage, so a higher source resistance makes it worse.
- **Flicker noise** — an extra noise that rises toward low frequencies, also called 1/f noise. It depends on how the part was made, and so varies between types and between samples.

A JFET has almost no gate current, so it avoids the first problem nearly completely. That is one reason a designer might choose one for an input fed through a volume control. A good bipolar transistor can be quieter when the source resistance is low.

### Noise Adds as Squares

Independent noise sources do not add directly. Their powers add:

$$e_{total} = \sqrt{e_1^2 + e_2^2 + \cdots}$$

Combining 100 µV with 30 µV gives 104 µV, not 130 µV. **The largest source dominates**, and improving any of the others achieves almost nothing. Finding the largest one is most of the work, in design and repair alike.

## Why the First Stage Matters Most

Everything at the input is multiplied by the full gain. Noise that arises later is multiplied by less. So the input stage and the few resistors around it usually set the hiss of the whole amplifier.

[Negative feedback]({{< relref "negative-feedback" >}}) does not rescue it. Feedback compares the output with the input and corrects the difference, but it cannot tell input-stage noise from music. The resistors in the feedback network add their own thermal noise at that same sensitive point, which explains why they are often surprisingly small values.

### Gain Multiplies Noise

The same input noise gives very different results in the three case studies. As an illustration, take a volume control that presents 12.5 kΩ to the amplifier, the highest value a 50 kΩ control can have when its source is a low resistance. Its thermal noise alone is 2.0 µV:

| Amplifier | Voltage gain | That noise at the output |
|-----------|--------------|--------------------------|
| Marantz 2275 | 24.5 | 50 µV |
| Onkyo A-8170 | 169 | 340 µV |

The Marantz number is not the whole story, since its preamp supplies the rest of the gain and adds noise of its own. The Onkyo in CD Direct has no preamp stage to blame: the power amplifier's input takes the signal straight from the volume control, so its input stage has to be quiet. That puts its dual-JFET input in context.

*Continues in [Input Stage]({{< relref "input-stage" >}}) and [Feedback Networks]({{< relref "feedback-networks" >}}).*

## Where Hum Comes From

Hum is the mains finding a way in. Its frequency is the best clue.

**Twice the mains frequency** (120 Hz on 60 Hz mains, with multiples) points toward the **power supply**. A full-wave rectifier refills the reservoir capacitors twice per cycle, so ripple has that frequency.

**The mains frequency itself** (60 Hz) points toward **wiring and fields**:

- **Ground loops** — two pieces of equipment joined by both a signal cable and a second ground path form a loop. Mains-related current flows around it, and part of it flows in the cable's shield. The voltage that current creates is added directly to the signal.
- **Magnetic pickup** — a power transformer's field induces a voltage in any loop of wire nearby.
- **Electric pickup** — a high-resistance, unshielded input acts as an antenna. An open input is the extreme case.

These are strong hints and not proof. A faulty rectifier can produce ripple at the mains frequency, and ground-loop current usually contains harmonics.

### How Little It Takes

Suppose 1 mA of mains current flows through 0.1 Ω of cable shield. That is 0.1 mV of hum in series with the signal:

| Amplifier | Hum at the output | Below rated output |
|-----------|-------------------|--------------------|
| Onkyo A-8170, volume fully up | 17 mV | 64 dB |
| Marantz 2275, at MAIN IN | 2.5 mV | 80 dB |
| Carver M-500t | 2.0 mV | 86 dB |

At the Onkyo's output that is about 150 times its rated noise. A tiny wiring error can bury an excellent circuit. It also shows an advantage of running signals between boxes at a high level: the same hum is a smaller fraction of 1 V than of 150 mV.

> **Hazard:** Never cure hum by removing a protective earth connection. The hum may stop, and the chassis may become lethal after the next fault. [Electrical Safety]({{< relref "electrical-safety" >}}) explains why.

*Continues in [Grounding and Signal Integrity]({{< relref "grounding-and-signal-integrity" >}}) and [Power Supplies]({{< relref "power-supplies" >}}).*

## Signal-to-Noise Ratio

Signal-to-noise ratio (SNR) compares a reference level with the noise:

$$SNR = 20 \log_{10} \frac{V_{reference}}{V_{noise}}$$

The figure means little without three conditions, and data sheets often omit at least one.

- **The reference level** — the same noise measured against 100 W gives a figure 20 dB better than against 1 W.
- **What was connected to the input** — a shorted input is quieter than a real source with its own resistance.
- **The weighting** — many figures use the **A-weighting** curve, which imitates the ear's reduced sensitivity to quiet low and very high tones.

### What A-Weighting Hides

| Noise | Reduction by A-weighting |
|-------|--------------------------|
| White noise, 20 Hz to 20 kHz | 2 dB |
| 120 Hz hum | 17 dB |
| 60 Hz hum | 27 dB |

An A-weighted figure barely changes for hiss, but it almost ignores hum. An amplifier with an audible 60 Hz hum can still show a respectable A-weighted number. On a repair bench, the unweighted reading and the spectrum are more useful.

## Reading the Three Specifications

All ratings are *published*.

| Amplifier | Rating | Conditions given |
|-----------|--------|------------------|
| Onkyo A-8170 | 107 dB, CD Direct | "IHF-A" |
| Carver M-500t | More than 100 dB; residual noise 300 µV | "IHF-A", input shorted |
| Marantz 2275 | 82 dB, Aux input | None |

**The Carver can be checked against itself.** Its rated 200 W into 8 Ω is 40 V. Compared with 300 µV, that is 102.5 dB, which agrees with "more than 100 dB". The rating is therefore relative to full power.

**The Onkyo's reference can be worked out.** Its page does not say whether 107 dB is relative to 80 W or to 1 W. Physics can decide:

| If the reference is | Output noise | Noise density at the input |
|---------------------|--------------|----------------------------|
| 80 W | 113 µV | 6.0 nV/√Hz |
| 1 W | 12.6 µV | 0.67 nV/√Hz |

The schematic shows a 360 Ω feedback resistor at the input stage (*published*), and that resistor alone produces 2.4 nV/√Hz. The second row is quieter than one of its own resistors, so it cannot be right. The first row leaves room for the resistor and the transistors. The figure must be relative to **full power**. This assumes the gain of 169 calculated earlier and evenly spread noise, but the margin is wide enough not to depend on the details.

**The Marantz figure should not be ranked against the others.** It includes the preamp, and neither the reference nor the weighting is stated. The manual gives no separate noise figure for MAIN IN.

This is also a useful habit: before comparing two specifications, confirm that they describe the same thing.

## Dynamic Range

Dynamic range is the distance from the loudest clean output to the noise floor. For the Onkyo, its published ratings make a ladder:

{{< circuit caption="The Onkyo A-8170's usable range, calculated from its published ratings. Each step is relative to rated power." >}}
<svg viewBox="0 0 560 395" width="560" role="img" aria-label="Level ladder for the Onkyo A-8170 from rated power down to its rated noise" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<rect x="150" y="30" width="60" height="321" fill="#2563eb" fill-opacity="0.12" stroke="#2563eb"/>
<rect x="150" y="351" width="60" height="30" fill="#64748b" fill-opacity="0.35" stroke="none"/>
<path d="M144 30H222"/>
<text x="136" y="34" text-anchor="end" fill="currentColor" stroke="none" >0 dB</text>
<text x="230" y="34" text-anchor="start" fill="currentColor" stroke="none" >80 W rated power, 25.3 V</text>
<path d="M144 87H222"/>
<text x="136" y="91" text-anchor="end" fill="currentColor" stroke="none" >−19 dB</text>
<text x="230" y="91" text-anchor="start" fill="currentColor" stroke="none" >1 W, 2.83 V</text>
<path d="M144 177H222"/>
<text x="136" y="181" text-anchor="end" fill="currentColor" stroke="none" >−49 dB</text>
<text x="230" y="181" text-anchor="start" fill="currentColor" stroke="none" >1 mW, 89 mV</text>
<path d="M144 276H222"/>
<text x="136" y="280" text-anchor="end" fill="currentColor" stroke="none" >−82 dB</text>
<text x="230" y="280" text-anchor="start" fill="currentColor" stroke="none" >Rated distortion limit at 80 W, 2.0 mV</text>
<path d="M144 351H222"/>
<text x="136" y="355" text-anchor="end" fill="currentColor" stroke="none" >−107 dB</text>
<text x="230" y="355" text-anchor="start" fill="currentColor" stroke="none" >Rated noise, A-weighted, 0.11 mV</text>
</svg>
{{< /circuit >}}

The full span is 107 dB, a voltage ratio of more than 200,000 to 1. For comparison, 16-bit digital audio has a theoretical range of about 98 dB, though the two figures are not weighted the same way.

### Is It Audible?

Noise in volts means little until it reaches a loudspeaker. Assume one that produces 88 dB SPL at 1 m from 1 W, a typical home figure:

| Amplifier | Rated noise | Sound level at 1 m |
|-----------|-------------|--------------------|
| Onkyo A-8170 | 113 µV | About 0 dB SPL |
| Carver M-500t | 300 µV | About 9 dB SPL |

0 dB SPL is close to the threshold of hearing in ideal silence, and a quiet room is commonly 25–35 dB SPL. At these ratings, hiss from the power amplifier alone would not be heard from a chair. It might be heard with an ear against the tweeter, and a very sensitive loudspeaker raises it: 100 dB SPL per watt adds 12 dB.

Real use can be somewhat worse than the rating. The volume-control example above adds about 340 µV (unweighted) at the Onkyo's output, roughly 10 dB more than its rated noise, with the control at its noisiest position. The Onkyo's actual volume network differs from the example, so this is an estimate of scale. The rating's volume setting is not stated. Even so, about 10 dB SPL at 1 m remains well below a quiet room.

Two consequences follow:

- **A clearly audible hiss at the listening position is a finding.** It usually comes from an earlier stage, a source, or a fault.
- **More watts do not mean a quieter amplifier.** Full power raises the top of the ladder. A listener at 1 W hears the noise floor in volts, whatever the maximum is.

## Finding Noise on the Bench

Noise tracing works by subtraction: remove one contributor at a time and listen or measure for the change.

> **Hazard:** Make each connection with the amplifier off and the volume at minimum. Unplugging an input cable from a live amplifier can send a full-power burst of hum to the loudspeakers. Short only an amplifier's **input**, never its output.

1. **Set the volume to minimum, with the sources disconnected.** Noise that remains comes from the power amplifier or its supply.
2. **Turn the volume up, with the selected input shorted by a plug.** Noise that appears now comes from the stages before the control, or the control itself.
3. **Reconnect one source at a time.** Hum that arrives with a particular cable is a ground loop or the source, and not the amplifier.
4. **Compare channels.** Equal hiss in both is probably the design. More in one is probably a fault.
5. **Look at the spectrum.** Lines at 60 Hz, lines at 120 Hz, or an even floor each point to a different place.

The Marantz makes the first division easy, since its MAIN IN jacks allow the power amplifier to be tested alone.

A normal meter is not enough here. The Onkyo's 0.11 mV of rated noise is near or below the smallest AC reading of most handheld meters. A low-noise preamp or audio interface is needed. Take the loopback reading first, so the bench's own noise is known.

| Symptom | Likely cause, and why | What to measure |
|---------|-----------------------|-----------------|
| Hum at 120 Hz in both channels, at any volume setting | Aged reservoir capacitors allow more ripple | Ripple on both rails, at idle and under load |
| Hum at 60 Hz that changes when a cable is moved or removed | Ground loop, or a broken cable shield | Shield continuity; hum with that source disconnected |
| Loud hum on one input only | An open ground or shield turns the input into an antenna | Continuity from the jack's shell to signal ground |
| Steady hiss in one channel only | A noisy input transistor or resistor | Compare channels with inputs shorted; DC voltages around the input stage |
| Popping, sputtering, or a "frying" sound | A failing transistor, a leaky capacitor, or a cracked joint | Whether warming or cooling one small part changes it |
| Scratching when a control is turned | Dirt on the control, or DC across it | DC voltage across the control; then clean it |
| Buzz that follows a lamp dimmer or appliance | Mains interference from outside | Whether it stops when that device is off |

> **Hazard:** Heating or cooling parts means working inside a live amplifier. Use insulated tools, stay well away from the mains side, and follow [Electrical Safety]({{< relref "electrical-safety" >}}).

Replacing every capacitor and transistor is not a diagnosis. The largest source dominates, so the repair is finished when that one is found.

## What to Carry Forward

- Hiss is physics and can only be reduced. Hum is an intruder and can be tracked down.
- The input stage and its resistors set the hiss, and feedback does not reduce it.
- High gain makes the input stage's job harder.
- An SNR figure needs its reference, input condition, and weighting.

Noise and distortion are the two errors the amplifier adds. The next chapter covers the most powerful tool against one of them, and why it has limits.

*Continues in [Negative Feedback]({{< relref "negative-feedback" >}}).*

## Sources

- *Onkyo Service Manual, Integrated Stereo Amplifier Model A-8170*, page 2 and schematic
- *Marantz Service Manual, Model 2275*, page 33
- *Carver M-500t Power Amplifier Service Manual*, page 2

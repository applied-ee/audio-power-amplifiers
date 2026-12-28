---
title: "Alternative Architectures"
weight: 60
---
{{< katex >}}{{< /katex >}}

# Alternative Architectures

Most roads between two towns follow the same valley, because it is the easiest way through. A few climb over the ridge instead. Knowing why they were built says something about the ridge, and about the valley.

The classes in the earlier chapters share an outline: transistors, a low-impedance output, and one feedback loop around the whole. This chapter covers four departures from it. Each one began as an answer to a specific problem:

| Approach | The problem it answers |
|----------|------------------------|
| Vacuum tubes | How to amplify at all, before power transistors existed |
| Hybrids | How to combine a tube's voltage gain with a transistor's current |
| Current-mode designs | Bandwidth that shrinks as gain rises; a voice coil that changes as it heats |
| Feedforward | Feedback that weakens at high frequency |

Unless a source is named, the values on this page are calculated from idealized parts with assumed values. None are measurements. The script is `tools/architectures/alternatives_model.py`.

## Vacuum Tubes

A tube controls a stream of electrons through a vacuum. A heated cathode releases them, a positive plate attracts them, and a grid between the two holds them back by an amount that depends on its voltage. Almost no current flows into the grid.

That makes a tube a good voltage amplifier. As a loudspeaker driver it has the wrong proportions: it is comfortable with hundreds of volts and a fraction of an amp, while 100 W into 8 Ω needs 40 V and 5 A.

### The Transformer Makes the Match

{{< circuit caption="A simplified push-pull tube output stage. Both tubes pull current from the center of the transformer, in opposite directions." >}}
<svg viewBox="0 0 560 350" width="560" role="img" aria-label="Push-pull tube output stage: two tubes drive opposite ends of a transformer's center-tapped primary, and the secondary drives the loudspeaker" fill="none" stroke="currentColor" stroke-width="1.6" font-family="Helvetica,Arial,sans-serif" font-size="13">
  <text x="40" y="64" text-anchor="start" fill="currentColor" stroke="none">Input</text>
  <path d="M80 60H196"/>
  <circle cx="230" cy="60" r="22"/><path d="M218 50H242M230 50V26M220 71q10 -7 20 0M230 68V94"/><path d="M196 60H243" stroke-dasharray="4 3"/>
  <text x="40" y="294" text-anchor="start" fill="currentColor" stroke="none">Input,</text>
  <text x="40" y="311" text-anchor="start" fill="currentColor" stroke="none">inverted</text>
  <path d="M100 290H196"/>
  <circle cx="230" cy="290" r="22"/><path d="M218 280H242M230 280V256M220 301q10 -7 20 0M230 298V324"/><path d="M196 290H243" stroke-dasharray="4 3"/>
  <path d="M230 26V14H330V111"/>
  <path d="M330 111q14 8 0 16q14 8 0 16q14 8 0 16q14 8 0 16"/>
  <path d="M330 175V175"/>
  <path d="M330 175q14 8 0 16q14 8 0 16q14 8 0 16q14 8 0 16"/>
  <path d="M330 239V245H230V256"/>
  <circle cx="330" cy="175" r="3" fill="currentColor" stroke="none"/>
  <path d="M330 175H268"/>
  <text x="262" y="172" text-anchor="end" fill="currentColor" stroke="none">High-voltage</text>
  <text x="262" y="188" text-anchor="end" fill="currentColor" stroke="none">supply</text>
  <path d="M352 105V245M358 105V245"/>
  <path d="M380 135q-14 8 0 16q-14 8 0 16q-14 8 0 16q-14 8 0 16q-14 8 0 16"/>
  <path d="M380 135H450V155M450 195V215H380"/>
  <rect x="442" y="155" width="16" height="40"/>
  <text x="466" y="180" text-anchor="start" fill="currentColor" stroke="none">8 Ω</text>
  <path d="M230 94V112"/>
  <path d="M218 112h24M223 117h14M227 122h6"/>
  <path d="M230 324V332"/>
  <path d="M218 332h24M223 337h14M227 342h6"/>
  <text x="355" y="268" text-anchor="middle" fill="currentColor" stroke="none">Output transformer</text>
</svg>
{{< /circuit >}}

An output transformer exchanges voltage for current. Its impedance changes with the *square* of the turns ratio. To make 8 Ω look like an assumed 6,600 Ω:

$$n = \sqrt{\frac{6600}{8}} = 28.7$$

| At 100 W | Primary, plate to plate | Secondary |
|----------|-------------------------|-----------|
| Voltage, peak | 1,149 V | 40 V |
| Current, peak | 0.17 A | 5 A |

Each plate swings about 574 V either side of the supply voltage, so the supply must be somewhat higher than that. There is no complementary tube equivalent to a PNP transistor. Both tubes are the same type, and the stage before them has to provide two copies of the signal, one inverted.

The classes still apply. A tube stage can be Class A, AB, or B, by conduction angle, exactly as in the [earlier chapters]({{< relref "class-a" >}}).

### What the Transformer Costs

- **Bass needs iron** — the primary's inductance is in parallel with the load. For its reactance to equal 6,600 Ω at 20 Hz, it must be about 52 H. That takes a large core and many turns, and the core saturates if driven too hard at low frequency.
- **Treble needs care** — many turns also bring leakage inductance and capacitance, which limit the top end.
- **Both limit feedback** — each end adds phase shift. A loop that encloses the transformer can use much less feedback than a transistor amplifier's before it becomes unstable, as [Negative Feedback]({{< relref "negative-feedback" >}}) explains.

### What Is Different at the Loudspeaker

With less feedback, tube amplifiers usually have a higher output impedance. The Genalex KT88 datasheet shows where they start, because it lists the output impedance of a complete push-pull stage without feedback:

| Two KT88s | Rating | Output impedance, and intended load | Seen from 8 Ω | Damping factor |
|---|---|---|---|---|
| Ultra-linear, fixed bias | 100 W, 2% THD | 7 kΩ, for 4.5 kΩ | 12 Ω | 0.6 |
| Ultra-linear, cathode bias | 50 W, 1.5% THD | 4.8 kΩ, for 6 kΩ | 6.4 Ω | 1.3 |
| Triode | 31 W, 1.5% THD | 1.9 kΩ, for 4 kΩ | 3.8 Ω | 2.1 |

The ratings and impedances are *published*. The last two columns are *calculated*, for a perfect transformer. "Ultra-linear" means that each screen grid is fed from a tap on the transformer, which is feedback inside the tube.

Negative feedback around the whole amplifier does the rest. How much is used varies greatly, so there is no typical figure. The McIntosh MC275, a design with unusually strong feedback for its type (*inferred*), is specified at a damping factor above 14 and distortion of at most 0.5% (*published*, Mk IV manual).

An amplifier with modest feedback might reach 2 Ω, a damping factor of 4 (*assumed*). Into the modeled loudspeaker of [Understanding the Load]({{< relref "understanding-the-load" >}}), that alone changes the frequency response by 2.5 dB, against 0.2 dB for the Onkyo's 0.16 Ω.

This is a measurable reason for one amplifier to sound different from another. It depends on the loudspeaker, and a resistor in series with a solid-state amplifier would do much the same.

Distortion often differs too. It tends to be higher, lower in order, and to rise gradually toward clipping, because there is less loop gain to hold the output straight until the last moment. A push-pull stage cancels much of its even-order part, as it does with transistors.

### Working on One

> **Hazard:** Tube amplifiers carry several hundred volts DC, often over 500 V, on many exposed points. The reservoir capacitors can hold it after the power is disconnected. Experience with ±45 V amplifiers is not preparation for this. Discharge through a suitable resistor, confirm with a meter rated for the voltage, and read [Electrical Safety]({{< relref "electrical-safety" >}}) first.

Two habits have to be reversed:

- **Do not run a transformer-coupled tube amplifier without a load.** A solid-state amplifier is generally safe with nothing connected and endangered by a short. With a tube amplifier, a missing load is the greater danger: the energy in the transformer has nowhere to go, and the voltage can rise until something arcs. One maker's manual forbids both an open and a shorted output, and warns of damage to transformers or tubes (*published*). Another forbids running with no load. Connect the dummy load first.
- **Expect wear.** Tubes are consumable, and lose emission with use. A push-pull pair must be reasonably matched, because unequal currents push the transformer's core toward saturation.

| Symptom | Likely cause, and why | What to measure |
|---------|-----------------------|-----------------|
| One output tube's plate glows red | Too much current: lost grid bias, or a leaky coupling capacitor making the grid positive | **Switch off.** Then the coupling capacitor for leakage, and the bias supply |
| Low power and early clipping | Worn output tubes, or a low supply | Supply voltage, cathode current of each tube, then substitution |
| Hum that comes and goes with one tube | Leakage between heater and cathode | Substitute the tube; check the heater wiring |
| Rattle or ringing when tapped | A microphonic tube, with loose internal parts | Swap it with its partner in the other channel |
| Blown fuse with the output tubes fitted, not without | A shorted tube, or a transformer damaged by arcing | Tubes first; then the transformer's winding and insulation resistance |

## Hybrids

If tubes suit voltage and transistors suit current, each can do its own job. The usual hybrid has a tube input or voltage stage followed by a transistor output stage. The output transformer disappears, and with it most of the weight and the limit on feedback.

The parts do not fit together without effort:

- **Different supplies** — the tubes want a high-voltage rail and heater power, while the output stage wants high current at tens of volts.
- **Different levels** — a tube's plate sits at a high DC voltage. A capacitor or a level-shifting circuit is needed between it and the output stage.
- **Different start-up times** — transistors work at once and tubes take tens of seconds. The voltages drift while the heaters warm, so the output relay should stay open until they settle.

A coupling capacitor between the sections also deserves respect in a repair. If it leaks, tube-level DC reaches the transistors.

What a hybrid preserves of "tube" behavior depends on the circuit, not on the presence of a tube. A low-gain tube stage outside the feedback loop keeps its own distortion. The same tube inside a strong loop has most of it corrected.

## Current-Mode Designs

"Current-mode" describes two unrelated ideas. One changes how feedback enters the amplifier. The other changes what comes out.

### Current Feedback

In a conventional amplifier, the feedback goes to the high-impedance input of a differential pair, and the pair responds to a *voltage* difference. In a current-feedback amplifier, it goes to a low-impedance point, often the emitters of an input buffer. The amplifier responds to the *current* flowing there.

This changes what sets the bandwidth. In a voltage-feedback amplifier with fixed compensation, more gain means less bandwidth. With current feedback, the bandwidth depends mainly on the feedback resistor:

| Closed-loop gain | Voltage feedback | Current feedback |
|------------------|------------------|------------------|
| 2 | 7,070 kHz | 646 kHz |
| 10 | 1,414 kHz | 593 kHz |
| 28.28 | 500 kHz | 500 kHz |

Both are set to 500 kHz at the running example's gain. The current-feedback column assumes a 2.2 kΩ feedback resistor and a 25 Ω input. The left column shows the trade clearly, although a real amplifier could not use 7 MHz: its output devices would add too much delay to be stable.

The other benefit is slew rate. A differential pair can supply no more than its tail current to charge the compensation capacitor. A current-feedback input can supply more when the error is larger, so it does not reach a hard limit in the same way.

There are costs. The two inputs are no longer alike, so DC offset and drift are harder to control and usually need a servo. And the feedback resistor cannot be chosen freely, because it sets stability.

A power amplifier works at one fixed gain, so constant bandwidth is less useful here than in a general-purpose op-amp. The slew rate is the stronger argument, and a conventional amplifier can be made fast enough for audio.

### Current Drive

The second idea turns the output around. Instead of holding the *voltage* steady and letting the loudspeaker take what current it likes, the amplifier holds the *current* and lets the voltage follow. Its output impedance is very high instead of very low.

The reasoning is sound. The force on a voice coil is proportional to current. When a copper coil warms by 100 °C, its resistance rises by 39%. Under voltage drive the current falls, by up to 2.9 dB in this case. Current drive removes that effect, and the errors caused by the coil's changing inductance as well. Mills and Hawksford set out this case in 1989.

The obstacle is the loudspeaker itself:

{{< circuit caption="Calculated voltage across the modeled loudspeaker, relative to an 8 Ω resistor. Loudspeakers are designed on the assumption of the flat line." >}}
<svg viewBox="0 0 600 325" width="600" role="img" aria-label="Voltage across a modeled loudspeaker: flat from a low output impedance, a few decibels of variation from 2 ohms, and a large bass peak from a current source" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M70 40V265M184 40V265M347 40V265M511 40V265M560 40V265M70 40H560M70 130H560M70 220H560M70 265H560" stroke-width="0.6" opacity="0.3"/>
<path d="M70.0 219.7L72.0 219.6L74.1 219.6L76.1 219.6L78.2 219.5L80.2 219.5L82.2 219.5L84.3 219.4L86.3 219.4L88.4 219.3L90.4 219.3L92.5 219.3L94.5 219.2L96.5 219.2L98.6 219.1L100.6 219.1L102.7 219.1L104.7 219.0L106.8 219.0L108.8 219.0L110.8 218.9L112.9 218.9L114.9 218.9L117.0 218.9L119.0 218.8L121.0 218.8L123.1 218.8L125.1 218.8L127.2 218.7L129.2 218.7L131.2 218.7L133.3 218.7L135.3 218.7L137.4 218.7L139.4 218.7L141.5 218.7L143.5 218.7L145.5 218.7L147.6 218.7L149.6 218.7L151.7 218.7L153.7 218.7L155.8 218.8L157.8 218.8L159.8 218.8L161.9 218.8L163.9 218.9L166.0 218.9L168.0 218.9L170.0 218.9L172.1 219.0L174.1 219.0L176.2 219.1L178.2 219.1L180.2 219.1L182.3 219.2L184.3 219.2L186.4 219.3L188.4 219.3L190.5 219.4L192.5 219.4L194.5 219.5L196.6 219.5L198.6 219.6L200.7 219.6L202.7 219.7L204.8 219.7L206.8 219.8L208.8 219.8L210.9 219.9L212.9 219.9L215.0 220.0L217.0 220.0L219.0 220.0L221.1 220.1L223.1 220.1L225.2 220.2L227.2 220.2L229.2 220.3L231.3 220.3L233.3 220.3L235.4 220.4L237.4 220.4L239.5 220.4L241.5 220.4L243.5 220.5L245.6 220.5L247.6 220.5L249.7 220.5L251.7 220.6L253.8 220.6L255.8 220.6L257.8 220.6L259.9 220.6L261.9 220.6L264.0 220.6L266.0 220.6L268.0 220.6L270.1 220.6L272.1 220.6L274.2 220.6L276.2 220.6L278.2 220.6L280.3 220.6L282.3 220.6L284.4 220.6L286.4 220.6L288.5 220.6L290.5 220.6L292.5 220.6L294.6 220.5L296.6 220.5L298.7 220.5L300.7 220.5L302.8 220.5L304.8 220.4L306.8 220.4L308.9 220.4L310.9 220.4L313.0 220.3L315.0 220.3L317.0 220.3L319.1 220.2L321.1 220.2L323.2 220.2L325.2 220.1L327.2 220.1L329.3 220.1L331.3 220.0L333.4 220.0L335.4 220.0L337.5 219.9L339.5 219.9L341.5 219.9L343.6 219.8L345.6 219.8L347.7 219.8L349.7 219.8L351.8 219.7L353.8 219.7L355.8 219.7L357.9 219.7L359.9 219.6L362.0 219.6L364.0 219.6L366.0 219.6L368.1 219.6L370.1 219.6L372.2 219.6L374.2 219.6L376.2 219.6L378.3 219.6L380.3 219.6L382.4 219.6L384.4 219.6L386.5 219.6L388.5 219.6L390.5 219.6L392.6 219.7L394.6 219.7L396.7 219.7L398.7 219.7L400.8 219.8L402.8 219.8L404.8 219.9L406.9 219.9L408.9 219.9L411.0 220.0L413.0 220.1L415.0 220.1L417.1 220.2L419.1 220.2L421.2 220.3L423.2 220.4L425.2 220.4L427.3 220.5L429.3 220.5L431.4 220.5L433.4 220.4L435.5 220.4L437.5 220.3L439.5 220.2L441.6 220.2L443.6 220.1L445.7 220.1L447.7 220.1L449.8 220.1L451.8 220.1L453.8 220.1L455.9 220.1L457.9 220.2L460.0 220.2L462.0 220.2L464.0 220.3L466.1 220.3L468.1 220.3L470.2 220.4L472.2 220.4L474.2 220.5L476.3 220.5L478.3 220.5L480.4 220.6L482.4 220.6L484.5 220.6L486.5 220.6L488.5 220.7L490.6 220.7L492.6 220.7L494.7 220.7L496.7 220.8L498.8 220.8L500.8 220.8L502.8 220.8L504.9 220.8L506.9 220.8L509.0 220.8L511.0 220.8L513.0 220.9L515.1 220.9L517.1 220.9L519.2 220.8L521.2 220.8L523.2 220.8L525.3 220.8L527.3 220.8L529.4 220.8L531.4 220.8L533.5 220.8L535.5 220.8L537.5 220.7L539.6 220.7L541.6 220.7L543.7 220.7L545.7 220.6L547.8 220.6L549.8 220.6L551.8 220.5L553.9 220.5L555.9 220.5L558.0 220.4L560.0 220.4" stroke="#2563eb" stroke-width="2.2"/>
<path d="M70.0 217.2L72.0 216.8L74.1 216.4L76.1 216.0L78.2 215.6L80.2 215.2L82.2 214.8L84.3 214.4L86.3 214.0L88.4 213.5L90.4 213.1L92.5 212.6L94.5 212.2L96.5 211.8L98.6 211.3L100.6 210.9L102.7 210.4L104.7 210.0L106.8 209.6L108.8 209.2L110.8 208.8L112.9 208.4L114.9 208.0L117.0 207.7L119.0 207.4L121.0 207.1L123.1 206.8L125.1 206.5L127.2 206.3L129.2 206.1L131.2 205.9L133.3 205.7L135.3 205.6L137.4 205.6L139.4 205.5L141.5 205.5L143.5 205.5L145.5 205.6L147.6 205.7L149.6 205.8L151.7 206.0L153.7 206.2L155.8 206.4L157.8 206.7L159.8 207.0L161.9 207.3L163.9 207.7L166.0 208.1L168.0 208.5L170.0 208.9L172.1 209.4L174.1 209.8L176.2 210.3L178.2 210.8L180.2 211.3L182.3 211.9L184.3 212.4L186.4 212.9L188.4 213.5L190.5 214.0L192.5 214.6L194.5 215.1L196.6 215.7L198.6 216.2L200.7 216.7L202.7 217.3L204.8 217.8L206.8 218.3L208.8 218.8L210.9 219.3L212.9 219.7L215.0 220.2L217.0 220.6L219.0 221.1L221.1 221.5L223.1 221.9L225.2 222.2L227.2 222.6L229.2 223.0L231.3 223.3L233.3 223.6L235.4 223.9L237.4 224.2L239.5 224.5L241.5 224.7L243.5 224.9L245.6 225.1L247.6 225.3L249.7 225.5L251.7 225.7L253.8 225.8L255.8 226.0L257.8 226.1L259.9 226.2L261.9 226.2L264.0 226.3L266.0 226.3L268.0 226.4L270.1 226.4L272.1 226.4L274.2 226.4L276.2 226.3L278.2 226.3L280.3 226.2L282.3 226.1L284.4 226.1L286.4 225.9L288.5 225.8L290.5 225.7L292.5 225.5L294.6 225.4L296.6 225.2L298.7 225.0L300.7 224.8L302.8 224.6L304.8 224.4L306.8 224.1L308.9 223.9L310.9 223.6L313.0 223.3L315.0 223.1L317.0 222.8L319.1 222.5L321.1 222.2L323.2 221.9L325.2 221.5L327.2 221.2L329.3 220.9L331.3 220.5L333.4 220.2L335.4 219.9L337.5 219.5L339.5 219.2L341.5 218.8L343.6 218.5L345.6 218.2L347.7 217.8L349.7 217.5L351.8 217.2L353.8 217.0L355.8 216.7L357.9 216.5L359.9 216.2L362.0 216.0L364.0 215.9L366.0 215.7L368.1 215.6L370.1 215.5L372.2 215.5L374.2 215.5L376.2 215.5L378.3 215.5L380.3 215.6L382.4 215.7L384.4 215.8L386.5 215.9L388.5 216.1L390.5 216.3L392.6 216.6L394.6 216.8L396.7 217.1L398.7 217.4L400.8 217.8L402.8 218.2L404.8 218.6L406.9 219.1L408.9 219.6L411.0 220.2L413.0 220.8L415.0 221.4L417.1 222.0L419.1 222.7L421.2 223.3L423.2 223.9L425.2 224.5L427.3 224.8L429.3 224.9L431.4 224.8L433.4 224.4L435.5 223.8L437.5 223.1L439.5 222.4L441.6 221.8L443.6 221.3L445.7 221.1L447.7 220.9L449.8 220.9L451.8 221.1L453.8 221.3L455.9 221.5L457.9 221.8L460.0 222.1L462.0 222.5L464.0 222.8L466.1 223.2L468.1 223.6L470.2 223.9L472.2 224.3L474.2 224.6L476.3 224.9L478.3 225.3L480.4 225.6L482.4 225.9L484.5 226.1L486.5 226.4L488.5 226.7L490.6 226.9L492.6 227.1L494.7 227.3L496.7 227.5L498.8 227.6L500.8 227.8L502.8 227.9L504.9 228.0L506.9 228.1L509.0 228.2L511.0 228.3L513.0 228.3L515.1 228.3L517.1 228.3L519.2 228.3L521.2 228.3L523.2 228.2L525.3 228.2L527.3 228.1L529.4 228.0L531.4 227.9L533.5 227.7L535.5 227.6L537.5 227.4L539.6 227.2L541.6 227.0L543.7 226.8L545.7 226.6L547.8 226.3L549.8 226.1L551.8 225.8L553.9 225.5L555.9 225.2L558.0 224.9L560.0 224.5" stroke="#16a34a" stroke-width="2.2"/>
<path d="M70.0 219.2L72.0 217.8L74.1 216.2L76.1 214.6L78.2 212.9L80.2 211.1L82.2 209.2L84.3 207.1L86.3 205.0L88.4 202.7L90.4 200.4L92.5 197.8L94.5 195.1L96.5 192.3L98.6 189.3L100.6 186.1L102.7 182.7L104.7 179.0L106.8 175.2L108.8 171.0L110.8 166.6L112.9 161.9L114.9 156.8L117.0 151.3L119.0 145.4L121.0 139.0L123.1 132.1L125.1 124.7L127.2 116.7L129.2 108.1L131.2 99.3L133.3 90.5L135.3 82.5L137.4 76.4L139.4 73.7L141.5 75.2L143.5 80.4L145.5 88.2L147.6 97.1L149.6 106.3L151.7 115.3L153.7 123.8L155.8 131.8L157.8 139.2L159.8 146.1L161.9 152.5L163.9 158.4L166.0 164.0L168.0 169.2L170.0 174.0L172.1 178.5L174.1 182.8L176.2 186.8L178.2 190.6L180.2 194.2L182.3 197.5L184.3 200.7L186.4 203.7L188.4 206.6L190.5 209.3L192.5 211.8L194.5 214.3L196.6 216.6L198.6 218.7L200.7 220.8L202.7 222.8L204.8 224.6L206.8 226.4L208.8 228.1L210.9 229.6L212.9 231.1L215.0 232.6L217.0 233.9L219.0 235.2L221.1 236.3L223.1 237.5L225.2 238.5L227.2 239.5L229.2 240.4L231.3 241.3L233.3 242.1L235.4 242.8L237.4 243.5L239.5 244.2L241.5 244.7L243.5 245.3L245.6 245.8L247.6 246.2L249.7 246.6L251.7 246.9L253.8 247.2L255.8 247.5L257.8 247.7L259.9 247.8L261.9 248.0L264.0 248.0L266.0 248.1L268.0 248.1L270.1 248.0L272.1 247.9L274.2 247.8L276.2 247.6L278.2 247.4L280.3 247.1L282.3 246.8L284.4 246.5L286.4 246.1L288.5 245.6L290.5 245.2L292.5 244.6L294.6 244.1L296.6 243.4L298.7 242.8L300.7 242.1L302.8 241.3L304.8 240.5L306.8 239.6L308.9 238.7L310.9 237.8L313.0 236.7L315.0 235.7L317.0 234.6L319.1 233.4L321.1 232.1L323.2 230.8L325.2 229.5L327.2 228.1L329.3 226.6L331.3 225.1L333.4 223.5L335.4 221.9L337.5 220.2L339.5 218.4L341.5 216.6L343.6 214.8L345.6 212.9L347.7 211.0L349.7 209.1L351.8 207.2L353.8 205.3L355.8 203.5L357.9 201.7L359.9 200.1L362.0 198.6L364.0 197.3L366.0 196.2L368.1 195.3L370.1 194.6L372.2 194.3L374.2 194.1L376.2 194.3L378.3 194.7L380.3 195.4L382.4 196.3L384.4 197.4L386.5 198.8L388.5 200.3L390.5 202.0L392.6 203.8L394.6 205.8L396.7 208.0L398.7 210.2L400.8 212.5L402.8 215.0L404.8 217.5L406.9 220.1L408.9 222.7L411.0 225.4L413.0 228.0L415.0 230.7L417.1 233.3L419.1 235.8L421.2 238.1L423.2 240.1L425.2 241.6L427.3 242.5L429.3 242.7L431.4 241.8L433.4 240.0L435.5 237.5L437.5 234.4L439.5 231.3L441.6 228.6L443.6 226.6L445.7 225.4L447.7 224.9L449.8 225.2L451.8 225.9L453.8 227.0L455.9 228.4L457.9 229.9L460.0 231.5L462.0 233.1L464.0 234.7L466.1 236.2L468.1 237.7L470.2 239.2L472.2 240.5L474.2 241.8L476.3 243.1L478.3 244.2L480.4 245.3L482.4 246.4L484.5 247.3L486.5 248.2L488.5 249.1L490.6 249.9L492.6 250.6L494.7 251.3L496.7 251.9L498.8 252.4L500.8 252.9L502.8 253.4L504.9 253.8L506.9 254.2L509.0 254.5L511.0 254.7L513.0 255.0L515.1 255.1L517.1 255.3L519.2 255.4L521.2 255.4L523.2 255.4L525.3 255.4L527.3 255.3L529.4 255.1L531.4 255.0L533.5 254.8L535.5 254.5L537.5 254.2L539.6 253.9L541.6 253.5L543.7 253.1L545.7 252.6L547.8 252.1L549.8 251.6L551.8 251.0L553.9 250.4L555.9 249.8L558.0 249.1L560.0 248.3" stroke="#dc2626" stroke-width="2.2"/>
<text x="62" y="44" text-anchor="end" fill="currentColor" stroke="none">20 dB</text>
<text x="62" y="134" text-anchor="end" fill="currentColor" stroke="none">10 dB</text>
<text x="62" y="224" text-anchor="end" fill="currentColor" stroke="none">0 dB</text>
<text x="62" y="269" text-anchor="end" fill="currentColor" stroke="none">−5 dB</text>
<text x="70" y="283" text-anchor="middle" fill="currentColor" stroke="none">20 Hz</text>
<text x="184" y="283" text-anchor="middle" fill="currentColor" stroke="none">100</text>
<text x="347" y="283" text-anchor="middle" fill="currentColor" stroke="none">1k</text>
<text x="511" y="283" text-anchor="middle" fill="currentColor" stroke="none">10k</text>
<text x="70" y="26" text-anchor="start" fill="currentColor" stroke="none">Voltage across the loudspeaker, relative to an 8 Ω resistor</text>
<text x="70" y="310" text-anchor="start" fill="#2563eb" stroke="none">0.16 Ω output impedance</text>
<text x="265" y="310" text-anchor="start" fill="#16a34a" stroke="none">2 Ω</text>
<text x="330" y="310" text-anchor="start" fill="#dc2626" stroke="none">Current source</text>
</svg>
{{< /circuit >}}

The current source follows the impedance curve. Between its lowest and highest points the variation is 20 dB. It also removes electrical damping, leaving the modeled woofer's total Q at about 4, the same as when it is disconnected.

So current drive works only as part of a complete design, with a dedicated amplifier for each driver and some other means of controlling the bass resonance. **It is not an improvement that can be added to an existing loudspeaker.** With a passive crossover, it does not work as the crossover was designed to.

> **Hazard:** A current source with nothing connected drives its output to a supply rail while trying to make current flow. Connecting a loudspeaker at that moment releases the full rail into it.

## Feedforward Correction

Feedback measures an error after it has reached the output, then corrects it. Feedforward finds the error and cancels it on the way out. Nothing goes around a loop, so there is no loop to become unstable.

The idea is older than negative feedback in amplifiers. Harold Black worked on it first, in the 1920s, for telephone repeaters, before the feedback amplifier that made him famous.

{{< circuit caption="Error feedforward. Subtracting the input from a scaled copy of the output leaves only the error. A second amplifier brings the error up to size, and it is subtracted from the output." >}}
<svg viewBox="0 0 680 270" width="680" role="img" aria-label="Error feedforward: the main amplifier's error is found by subtraction, amplified separately, and subtracted from a delayed copy of the output" fill="none" stroke="currentColor" stroke-width="1.6" font-family="Helvetica,Arial,sans-serif" font-size="13">
  <text x="10" y="74" text-anchor="start" fill="currentColor" stroke="none">Input</text>
  <path d="M50 70H110"/>
  <circle cx="80" cy="70" r="3" fill="currentColor" stroke="none"/>
  <rect x="110" y="45" width="100" height="50"/><text x="160.0" y="66.5" text-anchor="middle" fill="currentColor" stroke="none">Main</text><text x="160.0" y="83.5" text-anchor="middle" fill="currentColor" stroke="none">amplifier</text>
  <path d="M210 70H390"/>
  <circle cx="260" cy="70" r="3" fill="currentColor" stroke="none"/>
  <rect x="390" y="45" width="80" height="50"/><text x="430.0" y="75.0" text-anchor="middle" fill="currentColor" stroke="none">Delay</text>
  <path d="M470 70H567"/>
  <circle cx="580" cy="70" r="13"/><text x="580" y="75" text-anchor="middle" fill="currentColor" stroke="none">Σ</text>
  <path d="M593 70H625"/>
  <text x="632" y="74" text-anchor="start" fill="currentColor" stroke="none">Output</text>
  <path d="M80 70V200H110"/>
  <rect x="110" y="175" width="100" height="50"/><text x="160.0" y="205.0" text-anchor="middle" fill="currentColor" stroke="none">Delay</text>
  <path d="M210 200H247"/>
  <circle cx="260" cy="200" r="13"/><text x="260" y="205" text-anchor="middle" fill="currentColor" stroke="none">Σ</text>
  <path d="M260 70V95"/>
  <rect x="225" y="95" width="70" height="34"/><text x="260.0" y="117.0" text-anchor="middle" fill="currentColor" stroke="none">÷ gain</text>
  <path d="M260 129V187"/>
  <path d="M273 200H390"/>
  <text x="331" y="192" text-anchor="middle" fill="#2563eb" stroke="none">Error only</text>
  <rect x="390" y="175" width="100" height="50"/><text x="440.0" y="196.5" text-anchor="middle" fill="currentColor" stroke="none">Error</text><text x="440.0" y="213.5" text-anchor="middle" fill="currentColor" stroke="none">amplifier</text>
  <path d="M490 200H580V83"/>
  <text x="562" y="62" text-anchor="end" fill="currentColor" stroke="none">+</text>
  <text x="590" y="100" text-anchor="start" fill="currentColor" stroke="none">−</text>
  <text x="240" y="192" text-anchor="end" fill="currentColor" stroke="none">−</text>
  <text x="268" y="182" text-anchor="start" fill="currentColor" stroke="none">+</text>
</svg>
{{< /circuit >}}

The error amplifier handles only the error, so it can be small and accurate. The delays keep the paths in step.

### Everything Depends on Matching

Feedback needs gain, and does not much care how much. Feedforward needs *equality*. What remains after subtraction is whatever the two paths did not have in common:

| Mismatch | Error reduced by |
|----------|------------------|
| 10% in level | 20 dB |
| 1% in level | 40 dB |
| 0.1% in level | 60 dB |
| 1° in phase | 35 dB |
| 10° in phase | 15 dB |

Nothing checks the result. If a part drifts with heat or age, the cancellation gets worse and the amplifier does not know. Black met this problem himself: his feedforward amplifier worked in the laboratory but needed frequent adjustment, and was too complicated for commercial use.

{{< circuit caption="Calculated error reduction for the loop in the Negative Feedback chapter, and for feedforward with assumed errors of 1% in level and 100 ns in timing." >}}
<svg viewBox="0 0 600 340" width="600" role="img" aria-label="Error reduction against frequency: feedback is stronger at low frequency and falls steadily, feedforward is constant until its timing error takes over" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M70 40V280M192 40V280M315 40V280M438 40V280M560 40V280M70 280H560M70 220H560M70 160H560M70 100H560M70 40H560" stroke-width="0.6" opacity="0.3"/>
<path d="M352 40V280" stroke-dasharray="3 4" stroke-width="1" opacity="0.7"/>
<path d="M70.0 72.4L73.1 72.9L76.1 73.4L79.2 74.0L82.2 74.7L85.3 75.4L88.4 76.1L91.4 76.9L94.5 77.7L97.6 78.5L100.6 79.4L103.7 80.4L106.8 81.4L109.8 82.4L112.9 83.4L115.9 84.5L119.0 85.6L122.1 86.8L125.1 88.0L128.2 89.2L131.2 90.4L134.3 91.7L137.4 93.0L140.4 94.3L143.5 95.6L146.6 96.9L149.6 98.3L152.7 99.7L155.8 101.1L158.8 102.4L161.9 103.9L164.9 105.3L168.0 106.7L171.1 108.1L174.1 109.6L177.2 111.0L180.2 112.5L183.3 113.9L186.4 115.4L189.4 116.8L192.5 118.3L195.6 119.8L198.6 121.3L201.7 122.7L204.8 124.2L207.8 125.7L210.9 127.2L213.9 128.7L217.0 130.2L220.1 131.6L223.1 133.1L226.2 134.6L229.2 136.1L232.3 137.6L235.4 139.1L238.4 140.6L241.5 142.1L244.6 143.6L247.6 145.1L250.7 146.6L253.8 148.1L256.8 149.6L259.9 151.1L262.9 152.6L266.0 154.1L269.1 155.6L272.1 157.1L275.2 158.6L278.2 160.1L281.3 161.6L284.4 163.1L287.4 164.6L290.5 166.1L293.6 167.6L296.6 169.1L299.7 170.6L302.8 172.1L305.8 173.6L308.9 175.1L311.9 176.6L315.0 178.1L318.1 179.6L321.1 181.1L324.2 182.6L327.2 184.1L330.3 185.6L333.4 187.1L336.4 188.6L339.5 190.0L342.6 191.5L345.6 193.0L348.7 194.5L351.8 196.0L354.8 197.5L357.9 199.0L360.9 200.5L364.0 202.0L367.1 203.5L370.1 205.0L373.2 206.5L376.2 208.0L379.3 209.5L382.4 211.0L385.4 212.5L388.5 214.0L391.6 215.5L394.6 217.0L397.7 218.5L400.8 220.0L403.8 221.5L406.9 223.0L409.9 224.5L413.0 226.0L416.1 227.5L419.1 228.9L422.2 230.4L425.2 231.9L428.3 233.4L431.4 234.9L434.4 236.4L437.5 237.8L440.6 239.3L443.6 240.8L446.7 242.2L449.8 243.7L452.8 245.2L455.9 246.6L458.9 248.1L462.0 249.5L465.1 250.9L468.1 252.3L471.2 253.8L474.2 255.2L477.3 256.6L480.4 257.9L483.4 259.3L486.5 260.7L489.6 262.0L492.6 263.3L495.7 264.6L498.8 265.9L501.8 267.1L504.9 268.4L507.9 269.6L511.0 270.7L514.1 271.9L517.1 273.0L520.2 274.0L523.2 275.0L526.3 276.0L529.4 276.9L532.4 277.8L535.5 278.6L538.6 279.3L541.6 280.0L544.7 280.0L547.8 280.0L550.8 280.0L553.9 280.0L556.9 280.0L560.0 280.0" stroke="#2563eb" stroke-width="2.2"/>
<path d="M70.0 160.0L73.1 160.0L76.1 160.0L79.2 160.0L82.2 160.0L85.3 160.0L88.4 160.0L91.4 160.0L94.5 160.0L97.6 160.0L100.6 160.0L103.7 160.0L106.8 160.0L109.8 160.0L112.9 160.0L115.9 160.0L119.0 160.0L122.1 160.0L125.1 160.0L128.2 160.0L131.2 160.0L134.3 160.0L137.4 160.0L140.4 160.0L143.5 160.0L146.6 160.0L149.6 160.0L152.7 160.0L155.8 160.0L158.8 160.0L161.9 160.0L164.9 160.0L168.0 160.0L171.1 160.0L174.1 160.0L177.2 160.0L180.2 160.0L183.3 160.0L186.4 160.0L189.4 160.0L192.5 160.1L195.6 160.1L198.6 160.1L201.7 160.1L204.8 160.1L207.8 160.1L210.9 160.1L213.9 160.1L217.0 160.1L220.1 160.1L223.1 160.2L226.2 160.2L229.2 160.2L232.3 160.2L235.4 160.3L238.4 160.3L241.5 160.3L244.6 160.4L247.6 160.4L250.7 160.4L253.8 160.5L256.8 160.6L259.9 160.6L262.9 160.7L266.0 160.8L269.1 160.9L272.1 161.0L275.2 161.1L278.2 161.2L281.3 161.4L284.4 161.5L287.4 161.7L290.5 161.9L293.6 162.1L296.6 162.3L299.7 162.6L302.8 162.9L305.8 163.2L308.9 163.5L311.9 163.9L315.0 164.3L318.1 164.7L321.1 165.2L324.2 165.7L327.2 166.3L330.3 166.9L333.4 167.5L336.4 168.2L339.5 168.9L342.6 169.7L345.6 170.5L348.7 171.3L351.8 172.2L354.8 173.2L357.9 174.1L360.9 175.1L364.0 176.2L367.1 177.3L370.1 178.4L373.2 179.5L376.2 180.7L379.3 181.9L382.4 183.2L385.4 184.4L388.5 185.7L391.6 187.0L394.6 188.3L397.7 189.7L400.8 191.0L403.8 192.4L406.9 193.8L409.9 195.2L413.0 196.6L416.1 198.0L419.1 199.4L422.2 200.8L425.2 202.3L428.3 203.7L431.4 205.2L434.4 206.6L437.5 208.1L440.6 209.5L443.6 211.0L446.7 212.5L449.8 214.0L452.8 215.4L455.9 216.9L458.9 218.4L462.0 219.9L465.1 221.4L468.1 222.9L471.2 224.3L474.2 225.8L477.3 227.3L480.4 228.8L483.4 230.3L486.5 231.8L489.6 233.3L492.6 234.8L495.7 236.3L498.8 237.8L501.8 239.2L504.9 240.7L507.9 242.2L511.0 243.7L514.1 245.2L517.1 246.7L520.2 248.2L523.2 249.7L526.3 251.2L529.4 252.6L532.4 254.1L535.5 255.6L538.6 257.1L541.6 258.6L544.7 260.0L547.8 261.5L550.8 263.0L553.9 264.4L556.9 265.9L560.0 267.3" stroke="#dc2626" stroke-width="2.2"/>
<text x="62" y="284" text-anchor="end" fill="currentColor" stroke="none">0 dB</text>
<text x="62" y="224" text-anchor="end" fill="currentColor" stroke="none">20 dB</text>
<text x="62" y="164" text-anchor="end" fill="currentColor" stroke="none">40 dB</text>
<text x="62" y="104" text-anchor="end" fill="currentColor" stroke="none">60 dB</text>
<text x="62" y="44" text-anchor="end" fill="currentColor" stroke="none">80 dB</text>
<text x="70" y="298" text-anchor="middle" fill="currentColor" stroke="none">100 Hz</text>
<text x="192" y="298" text-anchor="middle" fill="currentColor" stroke="none">1 kHz</text>
<text x="315" y="298" text-anchor="middle" fill="currentColor" stroke="none">10 kHz</text>
<text x="352" y="298" text-anchor="middle" fill="currentColor" stroke="none">20</text>
<text x="438" y="298" text-anchor="middle" fill="currentColor" stroke="none">100 kHz</text>
<text x="560" y="298" text-anchor="middle" fill="currentColor" stroke="none">1 MHz</text>
<text x="70" y="26" text-anchor="start" fill="currentColor" stroke="none">Reduction of the output stage's error</text>
<text x="70" y="325" text-anchor="start" fill="#2563eb" stroke="none">Feedback</text>
<text x="150" y="325" text-anchor="start" fill="#dc2626" stroke="none">Feedforward, 1% mismatch and 100 ns delay</text>
</svg>
{{< /circuit >}}

| Frequency | Feedback | Feedforward |
|-----------|----------|-------------|
| 1 kHz | 54 dB | 40 dB |
| 5 kHz | 40 dB | 40 dB |
| 20 kHz | 28 dB | 36 dB |
| 100 kHz | 14 dB | 24 dB |

The two complement each other. Feedback is strongest at low frequency, and feedforward holds up where feedback fades. This is why the combination is attractive, and why pure feedforward is more common in radio transmitters, where frequencies leave little time for a loop.

For a power amplifier the hard part is the last subtraction. It has to be done at full output, into a loudspeaker, without wasting power.

### Current Dumping

The best-known answer in audio came from Peter Walker and M. P. Albinson of the Acoustical Manufacturing Company, makers of Quad amplifiers. They presented it in 1975, and the Quad 405 used it.

{{< circuit caption="A simplified current-dumping stage. The small Class A amplifier is always in control. The dumpers supply most of the current and are allowed to be inaccurate." >}}
<svg viewBox="0 0 600 300" width="600" role="img" aria-label="Current dumping: a small Class A amplifier feeds the load through a resistor and drives a pair of unbiased dumper transistors that feed the load through an inductor" fill="none" stroke="currentColor" stroke-width="1.6" font-family="Helvetica,Arial,sans-serif" font-size="13">
  <text x="10" y="134" text-anchor="start" fill="currentColor" stroke="none">Input</text>
  <path d="M50 130H110"/>
  <circle cx="85" cy="130" r="3" fill="currentColor" stroke="none"/>
  <path d="M110 90V170L190 130Z"/>
  <text x="136" y="134" text-anchor="middle" fill="currentColor" stroke="none">Class A</text>
  <path d="M190 130H270"/>
  <circle cx="230" cy="130" r="3" fill="currentColor" stroke="none"/>
  <path d="M85 130V40H140M150 40H230V130M140 28v24M150 28v24"/>
  <text x="145" y="20" text-anchor="middle" fill="currentColor" stroke="none">C</text>
  <rect x="270" y="170" width="100" height="50"/><text x="320.0" y="191.5" text-anchor="middle" fill="currentColor" stroke="none">Dumpers,</text><text x="320.0" y="208.5" text-anchor="middle" fill="currentColor" stroke="none">no bias</text>
  <path d="M230 130V195H270M370 195H420"/>
  <circle cx="395" cy="195" r="3" fill="currentColor" stroke="none"/>
  <path d="M420 195q8 -16 16 0q8 -16 16 0q8 -16 16 0H500V130"/>
  <text x="444" y="220" text-anchor="middle" fill="currentColor" stroke="none">L</text>
  <rect x="310" y="122" width="50" height="16"/>
  <path d="M270 130H310M360 130H540"/>
  <text x="335" y="112" text-anchor="middle" fill="currentColor" stroke="none">R3</text>
  <circle cx="500" cy="130" r="3" fill="currentColor" stroke="none"/>
  <path d="M540 130v20M540 190v20"/><rect x="532" y="150" width="16" height="40"/><path d="M528 210h24M533 215h14M537 220h6"/><text x="554" y="175" text-anchor="start" fill="currentColor" stroke="none">8 Ω</text>
  <path d="M395 195V265H250M200 265H85V130"/>
  <rect x="200" y="257" width="50" height="16"/>
  <text x="225" y="290" text-anchor="middle" fill="currentColor" stroke="none">R1</text>
</svg>
{{< /circuit >}}

A small, accurate Class A amplifier is connected to the load through a resistor. A pair of large transistors, the **dumpers**, provides the heavy current through a small inductor. The dumpers have **no bias at all**. They are plain Class B, with the full gap described in [Class B]({{< relref "class-b" >}}).

When the dumpers make an error, two things happen. The error reaches the load through L. It is also sensed through R1, and the Class A amplifier responds through R3 in the opposite direction. The two cancel if:

$$L = R_1 \times R_3 \times C$$

Frequency does not appear in the condition, so in principle the cancellation holds at every frequency. It follows from setting the two error currents equal and opposite, with the Class A amplifier treated as ideal. With assumed values of 500 Ω, 47 Ω, and 120 pF, the inductor is 2.8 µH.

Matching still rules. In the same model, an inductor 5% away from the ideal value lets 5% of the dumpers' error through, a reduction of 26 dB. At 20% it is only 14 dB.

The attraction is practical. With no quiescent current in the output devices there is **no bias to set, no thermal tracking, and nothing to run away.** Everything in the second half of the [Class AB]({{< relref "class-ab" >}}) chapter disappears.

Whether this is feedforward or a clever form of feedback has been argued in print ever since. The circuit has features of both, and the argument is about how to draw the boundary. The balance condition is the same either way.

For repair, one consequence matters: a cold output stage with no idle current is **correct** in this design. Searching for the missing bias adjustment would be time wasted. The parts that form the balance, on the other hand, should be replaced only with the specified values.

## What the Alternatives Teach

None of the three case studies uses any of these for its output, and the conventional outline has clearly won in ordinary amplifiers. The alternatives remain useful because each one takes away something the others take for granted:

- **Tubes** show what output devices and feedback were being asked to do, by managing with less of each.
- **Hybrids** show that voltage gain and current gain are separate jobs.
- **Current drive** shows that low output impedance is an agreement with the loudspeaker's designer, not a law.
- **Feedforward** shows that correction does not have to go around a loop, and what it costs when it does not.

They also give a practical warning. The first question on the bench is what kind of amplifier it is. Running without a load, a missing idle current, and a high output impedance are each a fault in one design and normal, or harmless, in another.

*Continues in [Comparing Architectures]({{< relref "comparing-architectures" >}}).*

## Sources

The article on Black, the KT88 datasheet, and the relevant parts of the three amplifier manuals have been read for this page. The others are listed from library and search records, and their full texts have not yet been reviewed. The table of tube faults is general knowledge, and still needs a repair text to support it.

- P. J. Walker and M. P. Albinson, ["Current Dumping Audio Amplifier"](https://aes2.org/publications/elibrary-page/?id=2440), Audio Engineering Society 50th Convention, 1975; also *Wireless World*, December 1975
- P. G. Mills and M. J. Hawksford, ["Distortion Reduction in Moving-Coil Loudspeaker Systems Using Current-Drive Technology"](https://aes2.org/publications/elibrary-page/?id=6099), *Journal of the Audio Engineering Society*, vol. 37, no. 3, 1989
- Genalex, [KT88 datasheet](https://img.audiomania.ru/data/genalex_kt88_gold_lion_matched.pdf), a "draft of new spec sheet" dated 2002
- McIntosh, [MC275 Mk IV owner's manual](https://cdn.shopify.com/s/files/1/0478/4884/9576/files/MC275MK4_own.pdf), page 14
- Running without a load: [Neo Classic SEPP 300B manual](https://moon-audio.com/cdn/shop/files/Neo_Classic_SEPP_300B_Manual.pdf); [VAC Phi 300.1 manual](https://www.manualslib.com/manual/975666/Vac-Phi-300-1.html?page=6), page 6
- Harold Black's early feedforward work: ["Scanning the Past"](https://ieeecincinnati.org/?p=690), IEEE Cincinnati Section, reprinted from *Proceedings of the IEEE*, August 1997
- Current feedback: Analog Devices, [MT-034](https://www-cce.cldnet.analog.com/media/en/training-seminars/tutorials/MT-034.pdf)

---
title: "Frequency Compensation"
weight: 90
---
{{< katex >}}{{< /katex >}}

# Frequency Compensation

In an old hotel, the shower takes ten seconds to answer the tap. The water is cold, so the tap goes further toward hot. Nothing happens, so it goes further still. Then the water scalds, and the tap is wrenched the other way. The person is correcting every error, and making it worse, because the corrections arrive late.

The cure is to turn the tap more slowly. Frequency compensation is that cure for an amplifier. It is usually one tiny capacitor, and without it nothing else in this book would work.

*Calculated* values come from `tools/compensation/`, a small-signal model of the running example. Its output-stage delay and stray capacitances are assumed. *Published* values come from service manuals and articles. Nothing here has been measured.

## The Engineering Problem

[Negative Feedback]({{< relref "negative-feedback" >}}) gave the rule: the loop gain must fall below 1 before the extra phase shift reaches 180°. The angle still in hand at that point is the **phase margin**.

An amplifier does not obey that rule by itself. In the model, with no compensation:

- The loop gain is still above 1 at 4.3 MHz.
- The phase ran out long before, near 1.1 MHz.
- The margin is **−57°**. This is an oscillator with a loudspeaker attached.

Compensation has to fix that while giving up as little as possible, because the gain it removes is the gain that corrects distortion.

## Theory of Operation

### Every Stage Is Late

Each stage has some resistance and some capacitance, so each has a frequency where its gain starts to fall. That is a **pole**. Well above it, the gain halves each time the frequency doubles, and the signal is 90° late.

| Where | Frequency in the model |
|-------|------------------------|
| VAS collector | 80 kHz |
| VAS base | 510 kHz |
| Output stage | 2 MHz (assumed) |

One pole can never cost more than 90°, so a loop with only one is always stable. Two poles approach 180°. Three pass it.

### Make One Pole Dominate

The answer is to force one pole so low that the gain has fallen to 1 before the others matter. It is called the **dominant pole**.

### Why the Capacitor Goes Around the VAS

A capacitor from the VAS collector to ground could do it. It would have to be huge. To give the same loop gain at 20 kHz as an 89 pF Miller capacitor, it needs about **18 nF**, two hundred times more. It has two serious faults:

- At 5 V/µs, the VAS would have to supply 89 mA just to charge it.
- The phase margin is only 43°, because the pole at the base is still there.

Connected *around* the VAS, from collector to base, a small capacitor does more. The VAS amplifies its effect, so 89 pF behaves like a far larger one. And it moves both poles at once:

| | Collector and base poles, before | After 89 pF |
|---|---|---|
| Lower pole | 80 kHz | 450 Hz |
| Higher pole | 510 kHz | About 42 MHz |

This is **pole splitting**. The low pole moves down, where it is wanted. The other moves up, out of the way.

Lundberg offers a simpler view. The capacitor is a feedback loop of its own, inside the main one. At high frequency it takes control of the VAS and turns it into a clean integrator. Self makes the same point about distortion: feedback the main loop can no longer use is handed to the VAS.

## Mathematical Model

### Crossover Frequency

Once the Miller capacitor is in control, only three things set the frequency at which the loop gain reaches 1:

$$f_c = \frac{g_m}{2 \pi C G}$$

Here g<sub>m</sub> is the input stage's transconductance and G is the closed-loop gain. For 7.9 mS, 89 pF, and 28.28, that is 500 kHz. The full model gives 465 kHz, because the output stage does not quite have a gain of 1 and is beginning to slow down.

### Phase Margin

The dominant pole uses 90° of the 180°. Each later pole takes a little more:

$$\phi_m \approx 90^\circ - \arctan \frac{f_c}{f_2} - \arctan \frac{f_c}{f_3}$$

With the output stage at 2 MHz, 465 kHz costs 13°, leaving 76°.

### Choosing the Capacitor

| Capacitor | Crossover | Phase margin | Overshoot on a step | Loop gain at 20 kHz |
|-----------|-----------|--------------|---------------------|---------------------|
| None | 4.3 MHz | −57° | Oscillates | — |
| 22 pF | 1.5 MHz | 48° | 20% | 39 dB |
| 47 pF | 840 kHz | 66° | 4% | 33 dB |
| **89 pF** | **465 kHz** | **76°** | **None** | **28 dB** |
| 220 pF | 190 kHz | 84° | None | 20 dB |

**Every halving of the capacitor buys 6 dB of correction and spends phase margin.** That is the whole trade in one line.

### Slew Rate

The same capacitor has to be charged by the input stage's current. [Input Stage]({{< relref "input-stage" >}}) shows that emitter resistors raise the slew rate because they allow a smaller capacitor, and [Voltage Amplification Stage]({{< relref "voltage-amplification-stage" >}}) covers the limit set by the VAS's own current. The lowest of these limits is the one that counts.

### A Zero on the Wrong Side

The capacitor also lets a little signal leak *forward*, past the VAS. At high enough frequency the leak wins, and it arrives with the opposite sign. This happens at:

$$f_z = \frac{g_{VAS}}{2 \pi C}$$

In this example it is at 350 MHz and does not matter. Lundberg reaches the same conclusion for bipolar op-amps in general. An emitter resistor of 100 Ω in the VAS brings it down to 17 MHz. A MOSFET VAS, with its lower transconductance, brings it lower too. A resistor in series with the capacitor moves it out of the way.

## Circuit Topologies

{{< circuit caption="Four places to put the capacitors, all simplified. The input stage and VAS are drawn as triangles, and the output stage as ×1." >}}
<svg viewBox="0 0 690 430" width="690" role="img" aria-label="Four compensation methods: a Miller capacitor around the voltage amplification stage; the same capacitor taken from the output; two capacitors in series with a resistor to ground; and a lead capacitor across the upper feedback resistor" fill="none" stroke="currentColor" stroke-width="1.6" font-family="Helvetica,Arial,sans-serif" font-size="12">
<g id="a"><path d="M20 130H60M60 105V155L105 130ZM105 130H150M150 105V155L195 130ZM195 130H235M235 112H275V148H235ZM275 130H320"/></g>
<path d="M125 130V70H165M175 70H215V130" stroke="#dc2626"/><path d="M165 58V82M175 58V82" stroke="#dc2626"/>
<path d="M370 130H410M410 105V155L455 130ZM455 130H500M500 105V155L545 130ZM545 130H585M585 112H625V148H585ZM625 130H670"/>
<path d="M475 130V70H555M565 70H645V130" stroke="#dc2626"/><path d="M555 58V82M565 58V82" stroke="#dc2626"/>
<path d="M20 340H60M60 315V365L105 340ZM105 340H150M150 315V365L195 340ZM195 340H235M235 322H275V358H235ZM275 340H320"/>
<path d="M125 340V270H143M153 270H187M197 270H215V340M170 270V262M170 238V230H190M190 222V238M196 225V235M202 228V232" stroke="#dc2626"/><path d="M143 258V282M153 258V282M187 258V282M197 258V282M165 238H175V262H165Z" stroke="#dc2626"/>
<path d="M370 325H410M410 300V350L455 325ZM455 325H500M500 300V350L545 325ZM545 325H585M585 307H625V343H585ZM625 325H670M475 325V275H517M527 275H565V325M517 263V287M527 263V287M395 338H410M395 338V395H495M525 395H645V325M495 389H525V401H495Z"/>
<path d="M450 395V415H505M515 415H570V395M505 405V425M515 405V425" stroke="#dc2626"/>
<g fill="currentColor" stroke="none"><circle cx="645" cy="130" r="3"/><circle cx="645" cy="325" r="3"/>
<text x="20" y="30" font-weight="bold">Miller</text><text x="370" y="30" font-weight="bold">Output-inclusive</text><text x="20" y="215" font-weight="bold">Two-pole</text><text x="370" y="215" font-weight="bold">Miller with a lead capacitor</text>
<text x="80" y="175" text-anchor="middle">Input</text><text x="168" y="175" text-anchor="middle">VAS</text><text x="255" y="134" text-anchor="middle">×1</text><text x="430" y="175" text-anchor="middle">Input</text><text x="518" y="175" text-anchor="middle">VAS</text><text x="605" y="134" text-anchor="middle">×1</text>
<text x="80" y="385" text-anchor="middle">Input</text><text x="168" y="385" text-anchor="middle">VAS</text><text x="255" y="344" text-anchor="middle">×1</text><text x="430" y="368" text-anchor="middle">Input</text><text x="518" y="368" text-anchor="middle">VAS</text><text x="605" y="329" text-anchor="middle">×1</text></g>
</svg>
{{< /circuit >}}

**Miller.** One capacitor around the VAS. Predictable, cheap, and by far the most common. The output stage is outside the capacitor's loop, so its crossover distortion gets help only from the main loop.

**Output-inclusive.** The same capacitor taken from the *output*. The output stage now shares the inner loop and its feedback. But the output stage's delay is inside that loop too, which can make the inner loop oscillate. Practical versions change back to a plain Miller connection at high frequency.

**Two-pole.** Two capacitors in series, with a resistor from their junction to ground or a rail. Over part of the range the loop gain falls twice as fast, so it can stay high for longer and still reach 1 at the same place. The price is less phase in hand along the way, and more overshoot.

**Lead capacitor.** A few picofarads across the upper feedback resistor. It gives the returning signal a head start at high frequency and restores some phase. In the model, with a slower 1 MHz output stage, 5 pF across 22 kΩ raises the margin from 66° to 82°. Too much raises the crossover and undoes the benefit.

**Series resistor.** Often added to the Miller capacitor to deal with the forward leak described above.

**Shunt network.** A capacitor and resistor across the input stage's load. It lowers gain before the VAS instead of around it. It is common in older designs, and does nothing to linearize the VAS.

### Small Local Fixes

Not every oscillation involves the main loop. A single follower can oscillate alone, at tens of megahertz, when its base sees the inductance of a wire. The usual cures are a few ohms in series with each base or gate, a few tens of picofarads from base to collector, and supply decoupling close to the devices.

*Continues in [Driver Stage]({{< relref "driver-stage" >}}), and in [Output Networks]({{< relref "output-networks" >}}) for the parts between amplifier and loudspeaker.*

## In the Three Amplifiers

Component values are *published*. Corner frequencies are *calculated*. The purposes are *inferred*, because none of the manuals explains them.

| | Marantz 2275 | Onkyo A-8170 | Carver M-500t |
|---|---|---|---|
| Around the voltage gain | 150 pF with 47 kΩ, taken from the output | 12 pF | 100 pF with 1 kΩ in series, on each half |
| Elsewhere in the early stages | 220 pF with 1 kΩ, and 1 nF with 150 Ω | None found | 22 pF from the VAS output to the feedback input |
| Across the upper feedback resistor | 5 pF with 100 kΩ | None found | 56 pF with 22 kΩ |

**The Onkyo is the textbook.** One 12 pF capacitor surrounds the VAS and its cascode. So small a value works because the closed-loop gain is so high. With about 18 mS from its JFET pair and a gain of 190:

$$f_c = \frac{0.018}{2 \pi \times 12 \text{ pF} \times 190} \approx 1.3 \text{ MHz}$$

That is fast. The three-stage output with 20 MHz devices is part of what allows it. A few picofarads of stray capacitance would lower the figure noticeably.

Such a small capacitor suggests an enormous slew rate, 270 V/µs from the 3.2 mA VAS current. It is misleading. Two 47 pF capacitors at the first followers hang on the same point, and the VAS has to charge them as well. With 106 pF in all, the limit in one direction is about **30 V/µs**. That is still almost seven times what 80 W at 20 kHz needs.

**The Marantz closes its inner loop at the output.** Its 150 pF and 47 kΩ start at the center point of the output stage, not at the VAS. That is output-inclusive feedback, in a receiver from the 1970s. The resistor dominates below 23 kHz, and the capacitor above. A second small loop, 220 pF and 1 kΩ, surrounds the first two stages, and the 1 nF and 150 Ω form a shunt network at the input stage's load. An extra gain stage means an extra pole, which is probably why it needs all three.

**The Carver uses nearly every method.** Each half of its push-pull VAS has 100 pF with 1 kΩ in series. The 56 pF lead capacitor starts to act at 130 kHz. The 22 pF is the interesting one. It returns the signal to the input op-amp from the VAS, *before* the output stage. At high frequency, the main loop partly bypasses the slow output devices and their delay.

## Design Trade-offs

| Choice | Gain | Cost |
|--------|------|------|
| Smaller Miller capacitor | More loop gain at 20 kHz, higher slew rate | Less phase margin, less tolerance of loads and substitute parts |
| Larger Miller capacitor | Very stable | More distortion at high frequency, lower slew rate |
| Lower transconductance and a smaller capacitor | Same crossover, faster slewing | More noise |
| Output-inclusive | Less crossover distortion | An inner loop that must itself be stable |
| Two-pole | Far more loop gain in the treble | Overshoot, and a loop that is less forgiving |
| Faster output devices | Room for a higher crossover | More risk of local oscillation |

### How Much Margin?

A calculated 60° or more is a sensible target. It has to cover device spread, temperature, signal level, and loads nobody anticipated. Self warns that a model without a real output stage gives misleadingly optimistic results for stability. That applies to this chapter's model too.

## Simulation

{{< circuit caption="Calculated loop gain and remaining phase for the running example. What matters is the height of each lower curve at its dot." >}}
<svg viewBox="0 0 600 576" width="600" role="img" aria-label="Loop gain and remaining phase against frequency for no compensation, Miller compensation and two-pole compensation" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M60 40V280M160 40V280M260 40V280M360 40V280M460 40V280M560 40V280M60 280H560M60 240H560M60 200H560M60 160H560M60 120H560M60 80H560M60 40H560" stroke-width="0.8" opacity="0.25"/>
<path d="M60 340V520M160 340V520M260 340V520M360 340V520M460 340V520M560 340V520M60 340H560M60 385H560M60 430H560M60 475H560M60 520H560" stroke-width="0.8" opacity="0.25"/>
<path d="M60 200H560M60 475H560" stroke-width="1.6"/>
<path d="M60.0 78.7L64.0 78.7L68.0 78.7L72.0 78.7L76.0 78.7L80.0 78.7L84.0 78.7L88.0 78.7L92.0 78.7L96.0 78.7L100.0 78.7L104.0 78.7L108.0 78.7L112.0 78.7L116.0 78.7L120.0 78.7L124.0 78.7L128.0 78.7L132.0 78.7L136.0 78.7L140.0 78.7L144.0 78.7L148.0 78.7L152.0 78.7L156.0 78.7L160.0 78.7L164.0 78.7L168.0 78.7L172.0 78.7L176.0 78.7L180.0 78.7L184.0 78.7L188.0 78.7L192.0 78.7L196.0 78.7L200.0 78.7L204.0 78.7L208.0 78.7L212.0 78.7L216.0 78.7L220.0 78.7L224.0 78.7L228.0 78.7L232.0 78.7L236.0 78.7L240.0 78.7L244.0 78.8L248.0 78.8L252.0 78.8L256.0 78.8L260.0 78.8L264.0 78.9L268.0 78.9L272.0 78.9L276.0 79.0L280.0 79.0L284.0 79.1L288.0 79.2L292.0 79.3L296.0 79.4L300.0 79.5L304.0 79.7L308.0 79.9L312.0 80.1L316.0 80.4L320.0 80.7L324.0 81.0L328.0 81.5L332.0 81.9L336.0 82.5L340.0 83.1L344.0 83.7L348.0 84.5L352.0 85.3L356.0 86.3L360.0 87.3L364.0 88.3L368.0 89.5L372.0 90.8L376.0 92.1L380.0 93.5L384.0 94.9L388.0 96.5L392.0 98.1L396.0 99.7L400.0 101.5L404.0 103.3L408.0 105.2L412.0 107.2L416.0 109.3L420.0 111.4L424.0 113.7L428.0 116.0L432.0 118.5L436.0 121.0L440.0 123.6L444.0 126.4L448.0 129.2L452.0 132.1L456.0 135.1L460.0 138.3L464.0 141.5L468.0 144.8L472.0 148.2L476.0 151.8L480.0 155.4L484.0 159.1L488.0 162.9L492.0 166.8L496.0 170.8L500.0 174.8L504.0 179.0L508.0 183.2L512.0 187.5L516.0 191.9L520.0 196.3L524.0 200.8L528.0 205.3L532.0 209.9L536.0 214.5L540.0 219.1L544.0 223.8L548.0 228.4L552.0 233.1L556.0 237.8L560.0 242.6" stroke="#dc2626" stroke-width="2"/>
<path d="M60.0 340.1L64.0 340.1L68.0 340.1L72.0 340.1L76.0 340.1L80.0 340.1L84.0 340.1L88.0 340.1L92.0 340.1L96.0 340.1L100.0 340.2L104.0 340.2L108.0 340.2L112.0 340.2L116.0 340.2L120.0 340.3L124.0 340.3L128.0 340.3L132.0 340.3L136.0 340.4L140.0 340.4L144.0 340.4L148.0 340.5L152.0 340.5L156.0 340.6L160.0 340.6L164.0 340.7L168.0 340.8L172.0 340.9L176.0 340.9L180.0 341.0L184.0 341.1L188.0 341.2L192.0 341.3L196.0 341.5L200.0 341.6L204.0 341.8L208.0 341.9L212.0 342.1L216.0 342.3L220.0 342.6L224.0 342.8L228.0 343.1L232.0 343.4L236.0 343.7L240.0 344.1L244.0 344.5L248.0 344.9L252.0 345.4L256.0 345.9L260.0 346.4L264.0 347.0L268.0 347.7L272.0 348.4L276.0 349.2L280.0 350.1L284.0 351.1L288.0 352.1L292.0 353.2L296.0 354.5L300.0 355.8L304.0 357.2L308.0 358.8L312.0 360.4L316.0 362.2L320.0 364.1L324.0 366.1L328.0 368.3L332.0 370.6L336.0 372.9L340.0 375.4L344.0 378.0L348.0 380.7L352.0 383.4L356.0 386.2L360.0 389.0L364.0 391.9L368.0 394.8L372.0 397.8L376.0 400.8L380.0 403.8L384.0 406.8L388.0 409.9L392.0 413.0L396.0 416.1L400.0 419.2L404.0 422.5L408.0 425.7L412.0 429.0L416.0 432.4L420.0 435.8L424.0 439.3L428.0 442.8L432.0 446.3L436.0 449.8L440.0 453.4L444.0 457.0L448.0 460.5L452.0 464.1L456.0 467.6L460.0 471.1L464.0 474.6L468.0 478.1L472.0 481.5L476.0 484.9L480.0 488.2L484.0 491.4L488.0 494.6L492.0 497.7L496.0 500.7L500.0 503.6L504.0 506.4L508.0 509.0L512.0 511.5L516.0 513.9L520.0 516.1L524.0 518.2" stroke="#dc2626" stroke-width="2"/>
<circle cx="523.5" cy="200" r="4" fill="#dc2626" stroke="none"/>
<circle cx="523.5" cy="518.0" r="4" fill="#dc2626" stroke="none"/>
<path d="M60.0 79.1L64.0 79.2L68.0 79.3L72.0 79.4L76.0 79.6L80.0 79.7L84.0 79.9L88.0 80.2L92.0 80.4L96.0 80.8L100.0 81.1L104.0 81.5L108.0 82.0L112.0 82.6L116.0 83.2L120.0 83.9L124.0 84.6L128.0 85.4L132.0 86.3L136.0 87.3L140.0 88.3L144.0 89.4L148.0 90.6L152.0 91.8L156.0 93.1L160.0 94.4L164.0 95.8L168.0 97.2L172.0 98.6L176.0 100.1L180.0 101.5L184.0 103.0L188.0 104.5L192.0 106.1L196.0 107.6L200.0 109.1L204.0 110.7L208.0 112.3L212.0 113.8L216.0 115.4L220.0 117.0L224.0 118.6L228.0 120.2L232.0 121.7L236.0 123.3L240.0 124.9L244.0 126.5L248.0 128.1L252.0 129.7L256.0 131.3L260.0 132.9L264.0 134.5L268.0 136.1L272.0 137.7L276.0 139.3L280.0 140.9L284.0 142.5L288.0 144.1L292.0 145.7L296.0 147.3L300.0 148.9L304.0 150.5L308.0 152.1L312.0 153.7L316.0 155.3L320.0 156.9L324.0 158.5L328.0 160.1L332.0 161.7L336.0 163.3L340.0 164.9L344.0 166.5L348.0 168.1L352.0 169.7L356.0 171.3L360.0 172.9L364.0 174.5L368.0 176.1L372.0 177.7L376.0 179.3L380.0 180.9L384.0 182.5L388.0 184.2L392.0 185.8L396.0 187.4L400.0 189.0L404.0 190.6L408.0 192.3L412.0 193.9L416.0 195.6L420.0 197.2L424.0 198.9L428.0 200.6L432.0 202.3L436.0 204.0L440.0 205.7L444.0 207.5L448.0 209.2L452.0 211.1L456.0 212.9L460.0 214.8L464.0 216.8L468.0 218.8L472.0 220.8L476.0 222.9L480.0 225.1L484.0 227.4L488.0 229.7L492.0 232.1L496.0 234.6L500.0 237.1L504.0 239.8L508.0 242.4L512.0 245.2L516.0 248.0L520.0 250.9L524.0 253.8L528.0 256.7L532.0 259.7L536.0 262.8L540.0 265.9L544.0 269.0L548.0 272.1L552.0 275.3L556.0 278.4" stroke="#2563eb" stroke-width="2"/>
<path d="M60.0 349.6L64.0 350.5L68.0 351.4L72.0 352.5L76.0 353.6L80.0 354.8L84.0 356.1L88.0 357.5L92.0 359.0L96.0 360.6L100.0 362.2L104.0 364.0L108.0 365.8L112.0 367.6L116.0 369.6L120.0 371.5L124.0 373.5L128.0 375.5L132.0 377.4L136.0 379.4L140.0 381.3L144.0 383.1L148.0 384.9L152.0 386.5L156.0 388.1L160.0 389.6L164.0 391.1L168.0 392.4L172.0 393.6L176.0 394.8L180.0 395.9L184.0 396.8L188.0 397.8L192.0 398.6L196.0 399.4L200.0 400.1L204.0 400.7L208.0 401.3L212.0 401.9L216.0 402.4L220.0 402.8L224.0 403.3L228.0 403.7L232.0 404.0L236.0 404.3L240.0 404.6L244.0 404.9L248.0 405.2L252.0 405.4L256.0 405.6L260.0 405.8L264.0 406.0L268.0 406.2L272.0 406.4L276.0 406.5L280.0 406.7L284.0 406.8L288.0 406.9L292.0 407.1L296.0 407.2L300.0 407.3L304.0 407.4L308.0 407.6L312.0 407.7L316.0 407.8L320.0 407.9L324.0 408.1L328.0 408.2L332.0 408.3L336.0 408.5L340.0 408.6L344.0 408.8L348.0 409.0L352.0 409.2L356.0 409.4L360.0 409.6L364.0 409.8L368.0 410.1L372.0 410.3L376.0 410.6L380.0 411.0L384.0 411.3L388.0 411.7L392.0 412.1L396.0 412.6L400.0 413.1L404.0 413.6L408.0 414.2L412.0 414.9L416.0 415.6L420.0 416.3L424.0 417.2L428.0 418.1L432.0 419.1L436.0 420.2L440.0 421.3L444.0 422.6L448.0 423.9L452.0 425.4L456.0 426.9L460.0 428.5L464.0 430.3L468.0 432.1L472.0 434.0L476.0 436.0L480.0 438.1L484.0 440.2L488.0 442.4L492.0 444.6L496.0 446.8L500.0 449.0L504.0 451.1L508.0 453.3L512.0 455.4L516.0 457.5L520.0 459.5L524.0 461.5L528.0 463.4L532.0 465.3L536.0 467.2L540.0 469.0L544.0 470.7L548.0 472.5L552.0 474.2L556.0 476.0L560.0 477.7" stroke="#2563eb" stroke-width="2"/>
<circle cx="426.7" cy="200" r="4" fill="#2563eb" stroke="none"/>
<circle cx="426.7" cy="417.8" r="4" fill="#2563eb" stroke="none"/>
<path d="M60.0 78.7L64.0 78.7L68.0 78.7L72.0 78.7L76.0 78.7L80.0 78.7L84.0 78.7L88.0 78.7L92.0 78.7L96.0 78.7L100.0 78.7L104.0 78.7L108.0 78.7L112.0 78.6L116.0 78.6L120.0 78.6L124.0 78.6L128.0 78.6L132.0 78.6L136.0 78.6L140.0 78.5L144.0 78.5L148.0 78.5L152.0 78.4L156.0 78.4L160.0 78.3L164.0 78.2L168.0 78.1L172.0 78.0L176.0 77.9L180.0 77.7L184.0 77.5L188.0 77.3L192.0 77.0L196.0 76.6L200.0 76.2L204.0 75.6L208.0 74.9L212.0 74.1L216.0 73.0L220.0 71.7L224.0 69.9L228.0 67.7L232.0 64.8L236.0 61.4L240.0 58.7L244.0 60.1L248.0 65.8L252.0 72.4L256.0 78.5L260.0 84.0L264.0 88.9L268.0 93.5L272.0 97.7L276.0 101.8L280.0 105.6L284.0 109.3L288.0 112.9L292.0 116.5L296.0 119.9L300.0 123.2L304.0 126.5L308.0 129.8L312.0 133.0L316.0 136.1L320.0 139.2L324.0 142.3L328.0 145.3L332.0 148.2L336.0 151.1L340.0 153.9L344.0 156.6L348.0 159.3L352.0 161.9L356.0 164.4L360.0 166.9L364.0 169.3L368.0 171.6L372.0 173.8L376.0 176.0L380.0 178.1L384.0 180.1L388.0 182.1L392.0 184.0L396.0 185.9L400.0 187.8L404.0 189.6L408.0 191.4L412.0 193.2L416.0 195.0L420.0 196.8L424.0 198.5L428.0 200.3L432.0 202.0L436.0 203.8L440.0 205.6L444.0 207.4L448.0 209.2L452.0 211.0L456.0 212.9L460.0 214.8L464.0 216.8L468.0 218.8L472.0 220.8L476.0 223.0L480.0 225.2L484.0 227.4L488.0 229.8L492.0 232.2L496.0 234.6L500.0 237.2L504.0 239.8L508.0 242.5L512.0 245.3L516.0 248.1L520.0 250.9L524.0 253.9L528.0 256.8L532.0 259.8L536.0 262.9L540.0 265.9L544.0 269.0L548.0 272.2L552.0 275.3L556.0 278.5" stroke="#16a34a" stroke-width="2"/>
<path d="M60.0 340.2L64.0 340.2L68.0 340.2L72.0 340.2L76.0 340.2L80.0 340.3L84.0 340.3L88.0 340.3L92.0 340.3L96.0 340.4L100.0 340.4L104.0 340.5L108.0 340.5L112.0 340.6L116.0 340.6L120.0 340.7L124.0 340.7L128.0 340.8L132.0 340.9L136.0 341.0L140.0 341.1L144.0 341.2L148.0 341.3L152.0 341.4L156.0 341.5L160.0 341.7L164.0 341.9L168.0 342.1L172.0 342.3L176.0 342.5L180.0 342.8L184.0 343.1L188.0 343.5L192.0 343.9L196.0 344.4L200.0 345.0L204.0 345.7L208.0 346.5L212.0 347.6L216.0 349.0L220.0 350.9L224.0 353.4L228.0 357.3L232.0 363.4L236.0 373.8L240.0 391.9L244.0 415.9L248.0 434.6L252.0 445.5L256.0 451.7L260.0 455.5L264.0 457.9L268.0 459.5L272.0 460.6L276.0 461.3L280.0 461.7L284.0 461.9L288.0 461.9L292.0 461.8L296.0 461.5L300.0 461.1L304.0 460.6L308.0 459.9L312.0 459.2L316.0 458.3L320.0 457.3L324.0 456.2L328.0 455.0L332.0 453.7L336.0 452.3L340.0 450.8L344.0 449.2L348.0 447.6L352.0 446.0L356.0 444.3L360.0 442.6L364.0 440.9L368.0 439.3L372.0 437.7L376.0 436.1L380.0 434.7L384.0 433.3L388.0 432.1L392.0 431.0L396.0 429.9L400.0 429.1L404.0 428.3L408.0 427.7L412.0 427.3L416.0 426.9L420.0 426.7L424.0 426.7L428.0 426.8L432.0 427.0L436.0 427.4L440.0 428.0L444.0 428.6L448.0 429.5L452.0 430.4L456.0 431.5L460.0 432.8L464.0 434.1L468.0 435.6L472.0 437.2L476.0 438.9L480.0 440.7L484.0 442.6L488.0 444.6L492.0 446.6L496.0 448.6L500.0 450.6L504.0 452.7L508.0 454.7L512.0 456.7L516.0 458.6L520.0 460.6L524.0 462.4L528.0 464.3L532.0 466.1L536.0 467.9L540.0 469.6L544.0 471.3L548.0 473.0L552.0 474.7L556.0 476.4L560.0 478.1" stroke="#16a34a" stroke-width="2"/>
<circle cx="427.6" cy="200" r="4" fill="#16a34a" stroke="none"/>
<circle cx="427.6" cy="426.8" r="4" fill="#16a34a" stroke="none"/>
<text x="52" y="284" text-anchor="end" fill="currentColor" stroke="none">−40 dB</text>
<text x="52" y="204" text-anchor="end" fill="currentColor" stroke="none">0 dB</text>
<text x="52" y="124" text-anchor="end" fill="currentColor" stroke="none">40 dB</text>
<text x="52" y="44" text-anchor="end" fill="currentColor" stroke="none">80 dB</text>
<text x="52" y="344" text-anchor="end" fill="currentColor" stroke="none">180°</text>
<text x="52" y="389" text-anchor="end" fill="currentColor" stroke="none">120°</text>
<text x="52" y="434" text-anchor="end" fill="currentColor" stroke="none">60°</text>
<text x="52" y="479" text-anchor="end" fill="currentColor" stroke="none">0°</text>
<text x="52" y="524" text-anchor="end" fill="currentColor" stroke="none">−60°</text>
<text x="60" y="538" text-anchor="middle" fill="currentColor" stroke="none">100 Hz</text>
<text x="160" y="538" text-anchor="middle" fill="currentColor" stroke="none">1 kHz</text>
<text x="260" y="538" text-anchor="middle" fill="currentColor" stroke="none">10 kHz</text>
<text x="360" y="538" text-anchor="middle" fill="currentColor" stroke="none">100 kHz</text>
<text x="460" y="538" text-anchor="middle" fill="currentColor" stroke="none">1 MHz</text>
<text x="560" y="538" text-anchor="middle" fill="currentColor" stroke="none">10 MHz</text>
<text x="60" y="24" text-anchor="start" fill="currentColor" stroke="none">Loop gain</text>
<text x="60" y="324" text-anchor="start" fill="currentColor" stroke="none">Phase in hand before the feedback turns upside down</text>
<text x="60" y="564" text-anchor="start" fill="#dc2626" stroke="none">No compensation</text>
<text x="190" y="564" text-anchor="start" fill="#2563eb" stroke="none">Miller, 89 pF</text>
<text x="300" y="564" text-anchor="start" fill="#16a34a" stroke="none">Two-pole</text>
<text x="385" y="564" text-anchor="start" fill="currentColor" stroke="none">Dots: loop gain of one</text>
</svg>
{{< /circuit >}}

| | Miller, 89 pF | Two-pole |
|---|---|---|
| Crossover | 465 kHz | 474 kHz |
| Phase margin | 76° | 64° |
| Loop gain at 1 kHz | 53 dB | 61 dB |
| Loop gain at 20 kHz | 28 dB | **43 dB** |
| Overshoot on a step | None | 15% |

The two-pole version uses two 178 pF capacitors and 4.5 kΩ. It offers 15 dB more correction at 20 kHz from the same crossover. On paper, that divides high-frequency distortion by almost six. The green curve also shows the unease: around 20 kHz, only about 20° remains. Phase matters most where the gain is 1, so the loop is stable. But if clipping or slewing lowers the gain for a moment, the crossover moves down into that dip.

### Loads

A capacitive load works against the output stage's own resistance and adds one more pole:

{{< circuit caption="Calculated response to a small step, with the 89 pF Miller capacitor and no output coil." >}}
<svg viewBox="0 0 600 308" width="600" role="img" aria-label="Step response into 8 ohms alone, with 0.22 microfarads, and with 1 microfarad, which rings" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M60 30V250M143 30V250M227 30V250M310 30V250M393 30V250M477 30V250M560 30V250M60 250H560M60 185H560M60 120H560M60 55H560" stroke-width="0.8" opacity="0.25"/>
<path d="M60.0 250.0L62.5 248.5L65.0 243.9L67.5 237.3L70.0 229.4L72.5 220.9L75.0 212.1L77.5 203.5L80.0 195.3L82.5 187.4L85.0 180.1L87.5 173.4L90.0 167.3L92.5 161.7L95.0 156.7L97.5 152.2L100.0 148.2L102.5 144.7L105.0 141.6L107.5 138.8L110.0 136.4L112.5 134.2L115.0 132.3L117.5 130.7L120.0 129.3L122.5 128.0L125.0 127.0L127.5 126.0L130.0 125.2L132.5 124.5L135.0 123.9L137.5 123.4L140.0 122.9L142.5 122.5L145.0 122.2L147.5 121.9L150.0 121.7L152.5 121.4L155.0 121.2L157.5 121.1L160.0 121.0L162.5 120.8L165.0 120.7L167.5 120.6L170.0 120.6L172.5 120.5L175.0 120.4L177.5 120.4L180.0 120.4L182.5 120.3L185.0 120.3L187.5 120.3L190.0 120.2L192.5 120.2L195.0 120.2L197.5 120.2L200.0 120.2L202.5 120.2L205.0 120.2L207.5 120.2L210.0 120.2L212.5 120.2L215.0 120.1L217.5 120.1L220.0 120.1L222.5 120.1L225.0 120.1L227.5 120.1L230.0 120.1L232.5 120.1L235.0 120.1L237.5 120.1L240.0 120.1L242.5 120.1L245.0 120.1L247.5 120.1L250.0 120.1L252.5 120.1L255.0 120.1L257.5 120.1L260.0 120.1L262.5 120.1L265.0 120.1L267.5 120.1L270.0 120.1L272.5 120.1L275.0 120.1L277.5 120.1L280.0 120.1L282.5 120.1L285.0 120.1L287.5 120.1L290.0 120.1L292.5 120.1L295.0 120.1L297.5 120.1L300.0 120.1L302.5 120.1L305.0 120.1L307.5 120.1L310.0 120.1L312.5 120.1L315.0 120.1L317.5 120.1L320.0 120.1L322.5 120.1L325.0 120.1L327.5 120.1L330.0 120.1L332.5 120.1L335.0 120.1L337.5 120.1L340.0 120.1L342.5 120.1L345.0 120.1L347.5 120.1L350.0 120.1L352.5 120.1L355.0 120.1L357.5 120.1L360.0 120.1L362.5 120.1L365.0 120.1L367.5 120.1L370.0 120.1L372.5 120.1L375.0 120.1L377.5 120.1L380.0 120.1L382.5 120.1L385.0 120.1L387.5 120.1L390.0 120.1L392.5 120.1L395.0 120.1L397.5 120.1L400.0 120.1L402.5 120.1L405.0 120.1L407.5 120.1L410.0 120.1L412.5 120.1L415.0 120.1L417.5 120.1L420.0 120.1L422.5 120.1L425.0 120.1L427.5 120.1L430.0 120.1L432.5 120.1L435.0 120.1L437.5 120.1L440.0 120.1L442.5 120.1L445.0 120.1L447.5 120.1L450.0 120.1L452.5 120.1L455.0 120.1L457.5 120.1L460.0 120.1L462.5 120.1L465.0 120.1L467.5 120.1L470.0 120.1L472.5 120.1L475.0 120.1L477.5 120.1L480.0 120.1L482.5 120.1L485.0 120.1L487.5 120.1L490.0 120.1L492.5 120.1L495.0 120.1L497.5 120.1L500.0 120.1L502.5 120.1L505.0 120.1L507.5 120.1L510.0 120.1L512.5 120.1L515.0 120.1L517.5 120.1L520.0 120.1L522.5 120.1L525.0 120.1L527.5 120.1L530.0 120.1L532.5 120.1L535.0 120.1L537.5 120.1L540.0 120.1L542.5 120.1L545.0 120.1L547.5 120.1L550.0 120.1L552.5 120.1L555.0 120.1L557.5 120.1L560.0 120.1" stroke="#2563eb" stroke-width="2"/>
<path d="M60.0 250.0L62.5 249.8L65.0 248.4L67.5 245.3L70.0 240.5L72.5 234.1L75.0 226.7L77.5 218.4L80.0 209.7L82.5 200.8L85.0 192.1L87.5 183.5L90.0 175.4L92.5 167.7L95.0 160.7L97.5 154.2L100.0 148.4L102.5 143.2L105.0 138.6L107.5 134.6L110.0 131.2L112.5 128.2L115.0 125.7L117.5 123.7L120.0 122.0L122.5 120.6L125.0 119.6L127.5 118.7L130.0 118.1L132.5 117.7L135.0 117.5L137.5 117.3L140.0 117.3L142.5 117.3L145.0 117.4L147.5 117.5L150.0 117.7L152.5 117.9L155.0 118.1L157.5 118.3L160.0 118.5L162.5 118.7L165.0 118.9L167.5 119.0L170.0 119.2L172.5 119.4L175.0 119.5L177.5 119.6L180.0 119.7L182.5 119.8L185.0 119.9L187.5 119.9L190.0 120.0L192.5 120.0L195.0 120.1L197.5 120.1L200.0 120.1L202.5 120.2L205.0 120.2L207.5 120.2L210.0 120.2L212.5 120.2L215.0 120.2L217.5 120.2L220.0 120.2L222.5 120.2L225.0 120.2L227.5 120.2L230.0 120.2L232.5 120.2L235.0 120.2L237.5 120.2L240.0 120.1L242.5 120.1L245.0 120.1L247.5 120.1L250.0 120.1L252.5 120.1L255.0 120.1L257.5 120.1L260.0 120.1L262.5 120.1L265.0 120.1L267.5 120.1L270.0 120.1L272.5 120.1L275.0 120.1L277.5 120.1L280.0 120.1L282.5 120.1L285.0 120.1L287.5 120.1L290.0 120.1L292.5 120.1L295.0 120.1L297.5 120.1L300.0 120.1L302.5 120.1L305.0 120.1L307.5 120.1L310.0 120.1L312.5 120.1L315.0 120.1L317.5 120.1L320.0 120.1L322.5 120.1L325.0 120.1L327.5 120.1L330.0 120.1L332.5 120.1L335.0 120.1L337.5 120.1L340.0 120.1L342.5 120.1L345.0 120.1L347.5 120.1L350.0 120.1L352.5 120.1L355.0 120.1L357.5 120.1L360.0 120.1L362.5 120.1L365.0 120.1L367.5 120.1L370.0 120.1L372.5 120.1L375.0 120.1L377.5 120.1L380.0 120.1L382.5 120.1L385.0 120.1L387.5 120.1L390.0 120.1L392.5 120.1L395.0 120.1L397.5 120.1L400.0 120.1L402.5 120.1L405.0 120.1L407.5 120.1L410.0 120.1L412.5 120.1L415.0 120.1L417.5 120.1L420.0 120.1L422.5 120.1L425.0 120.1L427.5 120.1L430.0 120.1L432.5 120.1L435.0 120.1L437.5 120.1L440.0 120.1L442.5 120.1L445.0 120.1L447.5 120.1L450.0 120.1L452.5 120.1L455.0 120.1L457.5 120.1L460.0 120.1L462.5 120.1L465.0 120.1L467.5 120.1L470.0 120.1L472.5 120.1L475.0 120.1L477.5 120.1L480.0 120.1L482.5 120.1L485.0 120.1L487.5 120.1L490.0 120.1L492.5 120.1L495.0 120.1L497.5 120.1L500.0 120.1L502.5 120.1L505.0 120.1L507.5 120.1L510.0 120.1L512.5 120.1L515.0 120.1L517.5 120.1L520.0 120.1L522.5 120.1L525.0 120.1L527.5 120.1L530.0 120.1L532.5 120.1L535.0 120.1L537.5 120.1L540.0 120.1L542.5 120.1L545.0 120.1L547.5 120.1L550.0 120.1L552.5 120.1L555.0 120.1L557.5 120.1L560.0 120.1" stroke="#16a34a" stroke-width="2"/>
<path d="M60.0 250.0L62.5 250.0L65.0 249.6L67.5 248.7L70.0 247.1L72.5 244.7L75.0 241.7L77.5 237.9L80.0 233.4L82.5 228.4L85.0 222.8L87.5 216.8L90.0 210.3L92.5 203.7L95.0 196.7L97.5 189.7L100.0 182.5L102.5 175.4L105.0 168.3L107.5 161.3L110.0 154.5L112.5 147.9L115.0 141.5L117.5 135.4L120.0 129.6L122.5 124.2L125.0 119.1L127.5 114.4L130.0 110.1L132.5 106.2L135.0 102.7L137.5 99.6L140.0 97.0L142.5 94.7L145.0 92.8L147.5 91.2L150.0 90.0L152.5 89.2L155.0 88.7L157.5 88.5L160.0 88.6L162.5 89.0L165.0 89.5L167.5 90.4L170.0 91.4L172.5 92.5L175.0 93.9L177.5 95.3L180.0 96.9L182.5 98.5L185.0 100.2L187.5 102.0L190.0 103.8L192.5 105.6L195.0 107.4L197.5 109.1L200.0 110.8L202.5 112.5L205.0 114.1L207.5 115.7L210.0 117.2L212.5 118.6L215.0 119.9L217.5 121.1L220.0 122.2L222.5 123.2L225.0 124.1L227.5 125.0L230.0 125.7L232.5 126.3L235.0 126.8L237.5 127.2L240.0 127.6L242.5 127.8L245.0 128.0L247.5 128.0L250.0 128.0L252.5 128.0L255.0 127.9L257.5 127.7L260.0 127.4L262.5 127.2L265.0 126.8L267.5 126.5L270.0 126.1L272.5 125.7L275.0 125.3L277.5 124.8L280.0 124.4L282.5 123.9L285.0 123.5L287.5 123.1L290.0 122.6L292.5 122.2L295.0 121.8L297.5 121.4L300.0 121.0L302.5 120.6L305.0 120.3L307.5 120.0L310.0 119.7L312.5 119.4L315.0 119.2L317.5 119.0L320.0 118.8L322.5 118.6L325.0 118.5L327.5 118.4L330.0 118.3L332.5 118.2L335.0 118.2L337.5 118.1L340.0 118.1L342.5 118.1L345.0 118.2L347.5 118.2L350.0 118.3L352.5 118.3L355.0 118.4L357.5 118.5L360.0 118.6L362.5 118.7L365.0 118.8L367.5 118.9L370.0 119.0L372.5 119.1L375.0 119.2L377.5 119.3L380.0 119.5L382.5 119.6L385.0 119.7L387.5 119.8L390.0 119.9L392.5 120.0L395.0 120.0L397.5 120.1L400.0 120.2L402.5 120.3L405.0 120.3L407.5 120.4L410.0 120.4L412.5 120.5L415.0 120.5L417.5 120.5L420.0 120.6L422.5 120.6L425.0 120.6L427.5 120.6L430.0 120.6L432.5 120.6L435.0 120.6L437.5 120.6L440.0 120.6L442.5 120.6L445.0 120.6L447.5 120.5L450.0 120.5L452.5 120.5L455.0 120.5L457.5 120.4L460.0 120.4L462.5 120.4L465.0 120.4L467.5 120.3L470.0 120.3L472.5 120.3L475.0 120.2L477.5 120.2L480.0 120.2L482.5 120.2L485.0 120.1L487.5 120.1L490.0 120.1L492.5 120.1L495.0 120.1L497.5 120.1L500.0 120.0L502.5 120.0L505.0 120.0L507.5 120.0L510.0 120.0L512.5 120.0L515.0 120.0L517.5 120.0L520.0 120.0L522.5 120.0L525.0 120.0L527.5 120.0L530.0 120.0L532.5 120.0L535.0 120.0L537.5 120.0L540.0 120.0L542.5 120.0L545.0 120.0L547.5 120.0L550.0 120.0L552.5 120.1L555.0 120.1L557.5 120.1L560.0 120.1" stroke="#dc2626" stroke-width="2"/>
<text x="60" y="268" text-anchor="middle" fill="currentColor" stroke="none">0 µs</text>
<text x="143" y="268" text-anchor="middle" fill="currentColor" stroke="none">1 µs</text>
<text x="227" y="268" text-anchor="middle" fill="currentColor" stroke="none">2 µs</text>
<text x="310" y="268" text-anchor="middle" fill="currentColor" stroke="none">3 µs</text>
<text x="393" y="268" text-anchor="middle" fill="currentColor" stroke="none">4 µs</text>
<text x="477" y="268" text-anchor="middle" fill="currentColor" stroke="none">5 µs</text>
<text x="560" y="268" text-anchor="middle" fill="currentColor" stroke="none">6 µs</text>
<text x="52" y="254" text-anchor="end" fill="currentColor" stroke="none">0%</text>
<text x="52" y="189" text-anchor="end" fill="currentColor" stroke="none">50%</text>
<text x="52" y="124" text-anchor="end" fill="currentColor" stroke="none">100%</text>
<text x="52" y="59" text-anchor="end" fill="currentColor" stroke="none">150%</text>
<text x="60" y="20" text-anchor="start" fill="currentColor" stroke="none">Output after a small, sudden step</text>
<text x="60" y="296" text-anchor="start" fill="#2563eb" stroke="none">8 Ω alone</text>
<text x="150" y="296" text-anchor="start" fill="#16a34a" stroke="none">8 Ω and 0.22 µF</text>
<text x="280" y="296" text-anchor="start" fill="#dc2626" stroke="none">8 Ω and 1 µF</text>
</svg>
{{< /circuit >}}

| Load | Phase margin | Overshoot |
|------|--------------|-----------|
| 8 Ω | 76° | None |
| With 0.1 µF | 72° | None |
| With 0.47 µF | 57° | 10% |
| With 1 µF | 44° | 24% |
| With 2 µF | 32° | 38% |

The model's 0.29 Ω of output resistance is a low-frequency value. A real output stage's impedance rises with frequency, so real amplifiers do worse. [Output Networks]({{< relref "output-networks" >}}) adds that rise, and the same amplifier then oscillates with less than 0.4 µF. That is the reason for the output coil.

### A Slower Transistor

A replacement output device can be slower than the original. Here only the output stage's pole changes:

| Output-stage pole | Miller, 89 pF | Two-pole |
|-------------------|---------------|----------|
| 4 MHz | 83° | 71° |
| 2 MHz | 76° | 64° |
| 1 MHz | 66° | 53° |
| 0.5 MHz | 52° | 37° |

A conservative design forgives a slow part. An ambitious one may not.

### Try It: Choose the Capacitor

The circuit shows what is fitted. The left side shows the loop gain, and the phase in hand. The dot marks where the loop gain is 1, and **the thick bar below it is the phase margin**. The right side shows the output after a small, sudden step. Gray dashes are the book's design, for comparison.

{{< lab name="loop" models="loop" caption="Calculated live, for the running example. Small signals only." >}}
**Included:** the input stage's gain, the VAS as a two-node circuit, one pole in the output stage, the output network, and the load. The result is exact for this circuit. There is no time step.

**Left out:**

- **Clipping and slewing.** The model is linear, so an oscillation grows forever. In a real amplifier it grows until the rails or the slew rate stop it, or something burns.
- **The input stage's own delay**, base stoppers, and wiring. These make a real loop less stable than this one.
- **A follower oscillating alone.** The Zobel network's most important job is therefore not shown.

**Assumed:** the output stage's speed, its 0.1 µH, and the stray capacitances.
{{< /lab >}}

The tables above leave out the output network and the output stage's inductance. The lab includes both, so its margins are a few degrees lower.

1. **[Make the capacitor smaller](#lab=loop&preset=book).** Move *Miller capacitor* slowly down from 89 pF. The whole gain curve moves to the right, and *Correction left at 20 kHz* rises. Each halving buys 6 dB. By 22 pF the margin is 41°, and the output overshoots by 28%.
2. **[Go too far](#lab=loop&preset=small).** At 10 pF the loop is still stable, with 13° in hand, but it rings badly. Below about 7 pF it oscillates.
3. **[Take the capacitor out](#lab=loop&preset=raw).** The bar now points down: the margin is −78°. The output grows, turning at 3.4 MHz and doubling every 0.07 µs.
4. **[Fit slower output transistors](#lab=loop&preset=book).** Put the capacitor back, then move *Output stage speed* down to 0.5 MHz. The margin falls from 74° to 50°. This is what a wrong replacement part can do.
5. **[Try two-pole compensation](#lab=loop&comp=1).** At 20 kHz there is 15 dB more correction from almost the same crossover. The phase curve dips deeply on the way there. Now [slow the output stage](#lab=loop&comp=1&pole=-0.3) as well: the margin is only 35°, and the overshoot is 43%.

**The lesson:** correction at 20 kHz and phase margin come out of the same purse.

**A trap to notice:** with 22 pF, the overshoot is 28% at the amplifier and none at the loudspeaker. The output coil has smoothed it away. **A stability test must probe the amplifier side of the coil.**

*The same lab continues in [Output Networks]({{< relref "output-networks#try-it-keep-the-load-out-of-the-loop" >}}), with awkward loads.*

## Experimental Validation

Nothing has been measured yet. These tests suit a working amplifier with a dummy load:

1. **Small square wave, 10 kHz, about 1 V at the output, into 8 Ω** — clean corners, or slight overshoot that settles at once, mean a healthy margin.
2. **The same with added capacitance** — 10 nF, then 100 nF, then 1 µF, across the 8 Ω load. Some ringing is expected with an output coil. Ringing that does not die away is not.
3. **Large square wave** — the slope shows the slew rate. A large square wave at high frequency also overheats the Zobel resistor, so the test is kept to a few seconds.
4. **Sine wave from low level up to clipping** — bursts of fuzz on one part of the wave reveal instability that depends on level.

> **Hazard:** An amplifier that starts to oscillate can destroy its output devices and burn its Zobel resistor in seconds, often with no sound at all. Use a current-limited supply or lamp limiter, never a loudspeaker, start small, and watch the supply current. Switch off at the first unexplained rise.

The probe is part of the experiment. A few picofarads on a VAS base or feedback node can start or stop an oscillation. The output is the safe place to look, with a ×10 probe and a short ground lead, and only where the output's negative terminal is truly ground. In a bridged amplifier, such as the Carver in mono, it is not.

## Failure Modes

| Symptom | Likely cause, and why | What to measure |
|---------|-----------------------|-----------------|
| Hot at idle, or high supply current, with normal DC voltages | Oscillation above hearing | Output on an oscilloscope of 50 MHz or more |
| Zobel resistor scorched | The same: it absorbs high-frequency power | That resistor, then the output waveform |
| Fuzz on part of a sine wave | Local oscillation that depends on current or voltage | The same level with and without load; base and gate resistors |
| Rings or oscillates only with loudspeakers | Output coil or Zobel open, or unusual cable | Coil continuity; Zobel capacitor and resistor |
| Oscillates after a repair | A different transistor, a wrong capacitor value, or wiring moved | Compare parts and lead routing with the good channel |
| Oscillates with old supply capacitors | Decoupling lost, so the stages couple through the rails | Ripple and high-frequency noise on the rails; small capacitors near the output devices |
| Dull, or distorted treble | A compensation capacitor too large, or leaky | Slew rate and 20 kHz response against the good channel |
| DC fault with a hot VAS | The Miller capacitor is shorted | Resistance from VAS base to collector, power off |

A symptom suggests where to measure. It is not a diagnosis.

### Replacing Parts

1. **Use the same value.** This is not a place for upgrades. A "faster" capacitor value may be an oscillator.
2. **Use a stable type**: C0G/NP0 ceramic, silver mica, or polystyrene. Ordinary high-value ceramics change with voltage.
3. **Check the voltage rating.** A Miller capacitor sees nearly the full rail-to-rail voltage. That is about 105 V in the Onkyo.
4. **Keep the leads short**, and return the part to its original position.
5. **Do not trust a small capacitor's reading in circuit.** A dozen picofarads disappears among everything connected to it. Lift one leg, and subtract the meter leads' own capacitance.
6. **After changing any output device, driver, or VAS transistor**, repeat the square-wave test before connecting a loudspeaker.

*Continues in [Feedback Networks]({{< relref "feedback-networks" >}}) and [Output Networks]({{< relref "output-networks" >}}).*

## References

- Kent H. Lundberg, [*Internal and External Op-Amp Compensation: A Control-Centric Tutorial*](https://skoge.folk.ntnu.no/prost/proceedings/acc04/Papers/0926_FrP01.1.pdf), American Control Conference, 2004, on pole splitting, the inner-loop view, two-pole compensation, and capacitive loads
- Douglas Self, [*Distortion in Power Amplifiers*](http://www.douglas-self.com/ampins/dipa/dipa.htm), sections 4 and 5.2, on dominant-pole compensation
- *Onkyo Service Manual, Model A-8170*, schematic; *Carver M-500t Service Manual*, page 13
- Mrki (Audiokarma), [Marantz 2275 schematic, redrawn](https://akdatabase.org/AKview/albums/userpics/10007/Marantz%202275%20Schematic%20HiRes%20ALL.pdf); not an official document, checked against the manual's parts list
- `ee-notebook`, *Feedback & Loop Intuition*
- Further reading, not yet reviewed for this page: Bob Cordell, *Designing Audio Power Amplifiers*, and Douglas Self, *Audio Power Amplifier Design*, on two-pole and output-inclusive compensation

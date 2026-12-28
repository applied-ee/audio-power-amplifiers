---
title: "Understanding the Load"
weight: 30
---
{{< katex >}}{{< /katex >}}

# Understanding the Load

The [ideal amplifier]({{< relref "the-ideal-amplifier" >}}) sets a voltage and lets the load decide the current. That makes the loudspeaker half of the design. It decides how many amps the output stage must deliver, when in the cycle it must deliver them, and how much heat results.

The label says "8 Ω". A loudspeaker is 8 Ω at only a few frequencies, and even there it may not behave like a resistor.

Unless marked *published*, the values on this page are calculated. The loudspeaker curves come from an illustrative model with invented round-number parts, not from a real product or a measurement. The script is in `tools/loudspeaker-load/`.

## A Motor, Not a Resistor

A conventional driver is a coil of wire attached to a cone and suspended in a magnet's field. Current through the coil makes a force, and the force moves the cone. Three things appear at its terminals:

- **Resistance** — the coil is a long, thin wire. An "8 Ω" driver commonly measures about 5.5–7 Ω with a DC ohmmeter.
- **Inductance** — the coil surrounds iron, so its impedance rises at high frequencies.
- **Motion** — a coil moving through a magnetic field generates a voltage. This is back EMF, and it opposes the current that caused the movement.

The third is the interesting one. The cone has mass and its suspension is a spring, so it has a natural resonance. Near that frequency a small force produces a large movement, the back EMF is large, and little current flows. From the amplifier's side, that looks like a **high impedance**.

{{< circuit caption="Electrical model of a single driver. The three parts on the right are not real components. They represent the moving cone as seen from the terminals." >}}
<svg viewBox="0 0 640 230" width="640" role="img" aria-label="Voice coil resistance R e and inductance L e in series with a parallel resistor, inductor, and capacitor representing the moving cone" fill="none" stroke="currentColor" stroke-width="1.6" font-family="Helvetica,Arial,sans-serif" font-size="14">
  <rect x="340" y="28" width="285" height="172" rx="8" stroke="#2563eb" stroke-dasharray="6 4"/>
  <path d="M30 60H80M140 60H180M244 60H580M30 180H580"/>
  <rect x="80" y="50" width="60" height="20"/>
  <path d="M180 60a8 8 0 0 1 16 0a8 8 0 0 1 16 0a8 8 0 0 1 16 0a8 8 0 0 1 16 0"/>
  <path d="M390 60V90M390 150V180M480 60V88M480 152V180M580 60V114M580 126V180"/>
  <rect x="380" y="90" width="20" height="60"/>
  <path d="M480 88a8 8 0 0 1 0 16a8 8 0 0 1 0 16a8 8 0 0 1 0 16a8 8 0 0 1 0 16"/>
  <path d="M564 114H596M564 126H596"/>
  <g fill="currentColor" stroke="none">
    <circle cx="30" cy="60" r="4"/><circle cx="30" cy="180" r="4"/>
    <circle cx="390" cy="60" r="3"/><circle cx="390" cy="180" r="3"/>
    <circle cx="480" cy="60" r="3"/><circle cx="480" cy="180" r="3"/>
    <text x="66" y="40">Coil resistance</text>
    <text x="184" y="40">Coil inductance</text>
    <text x="408" y="125">Losses</text>
    <text x="498" y="110">Spring</text>
    <text x="528" y="150">Mass</text>
    <text x="482" y="220" text-anchor="middle" fill="#2563eb">Moving cone</text>
  </g>
</svg>
{{< /circuit >}}

## The Impedance Curve

A complete loudspeaker usually has two or more drivers and a crossover network that divides the signal between them. The crossover's capacitors and inductors add bumps and dips of their own. This is the modeled two-way loudspeaker:

{{< circuit caption="Calculated impedance of the illustrative two-way loudspeaker. Real curves differ in detail, but the peak at resonance, the dips, and the swinging phase are typical." >}}
<svg viewBox="0 0 620 470" width="620" role="img" aria-label="Impedance magnitude and phase of a modeled two-way loudspeaker from 20 hertz to 20 kilohertz" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
  <path d="M60 250H580M60 215H580M60 180H580M60 145H580M60 110H580M60 75H580M60 40H580M60 440H580M60 405H580M60 370H580M60 335H580M60 300H580M60 40V250M60 300V440M181 40V250M181 300V440M354 40V250M354 300V440M528 40V250M528 300V440M580 40V250M580 300V440" stroke-width="0.6" opacity="0.3"/>
  <path d="M60 222H580" stroke-dasharray="6 4" stroke-width="1.2"/>
  <path d="M60.0 221.7L62.0 221.2L64.0 220.7L66.0 220.1L68.0 219.5L70.0 218.9L72.0 218.2L74.0 217.5L76.0 216.6L78.0 215.8L80.0 214.8L82.0 213.8L84.0 212.7L86.0 211.5L88.0 210.2L90.0 208.8L92.0 207.2L94.0 205.5L96.0 203.6L98.0 201.5L100.0 199.1L102.0 196.5L104.0 193.6L106.0 190.2L108.0 186.5L110.0 182.2L112.0 177.3L114.0 171.6L116.0 165.0L118.0 157.3L120.0 148.3L122.0 137.8L124.0 125.6L126.0 111.8L128.0 97.0L130.0 82.9L132.0 72.1L134.0 68.0L136.0 72.2L138.0 83.0L140.0 97.5L142.0 112.6L144.0 126.8L146.0 139.3L148.0 150.1L150.0 159.4L152.0 167.2L154.0 174.0L156.0 179.8L158.0 184.8L160.0 189.1L162.0 193.0L164.0 196.3L166.0 199.3L168.0 202.0L170.0 204.4L172.0 206.5L174.0 208.5L176.0 210.2L178.0 211.8L180.0 213.3L182.0 214.6L184.0 215.8L186.0 216.9L188.0 218.0L190.0 218.9L192.0 219.8L194.0 220.6L196.0 221.4L198.0 222.1L200.0 222.7L202.0 223.3L204.0 223.9L206.0 224.4L208.0 224.9L210.0 225.4L212.0 225.8L214.0 226.2L216.0 226.6L218.0 226.9L220.0 227.2L222.0 227.5L224.0 227.8L226.0 228.1L228.0 228.3L230.0 228.5L232.0 228.8L234.0 229.0L236.0 229.1L238.0 229.3L240.0 229.5L242.0 229.6L244.0 229.7L246.0 229.8L248.0 229.9L250.0 230.0L252.0 230.1L254.0 230.2L256.0 230.3L258.0 230.3L260.0 230.4L262.0 230.4L264.0 230.4L266.0 230.4L268.0 230.4L270.0 230.4L272.0 230.4L274.0 230.4L276.0 230.4L278.0 230.3L280.0 230.3L282.0 230.2L284.0 230.2L286.0 230.1L288.0 230.0L290.0 229.9L292.0 229.8L294.0 229.7L296.0 229.6L298.0 229.4L300.0 229.3L302.0 229.1L304.0 229.0L306.0 228.8L308.0 228.6L310.0 228.4L312.0 228.1L314.0 227.9L316.0 227.6L318.0 227.4L320.0 227.1L322.0 226.8L324.0 226.5L326.0 226.1L328.0 225.8L330.0 225.4L332.0 225.0L334.0 224.5L336.0 224.1L338.0 223.6L340.0 223.1L342.0 222.6L344.0 222.0L346.0 221.4L348.0 220.8L350.0 220.2L352.0 219.5L354.0 218.8L356.0 218.1L358.0 217.4L360.0 216.6L362.0 215.9L364.0 215.2L366.0 214.5L368.0 213.8L370.0 213.1L372.0 212.6L374.0 212.1L376.0 211.6L378.0 211.3L380.0 211.1L382.0 211.0L384.0 211.0L386.0 211.2L388.0 211.4L390.0 211.8L392.0 212.2L394.0 212.7L396.0 213.3L398.0 214.0L400.0 214.7L402.0 215.4L404.0 216.2L406.0 217.1L408.0 217.9L410.0 218.8L412.0 219.6L414.0 220.5L416.0 221.4L418.0 222.2L420.0 223.1L422.0 223.9L424.0 224.7L426.0 225.5L428.0 226.3L430.0 227.0L432.0 227.6L434.0 228.1L436.0 228.6L438.0 228.9L440.0 229.1L442.0 229.0L444.0 228.7L446.0 228.2L448.0 227.5L450.0 226.7L452.0 225.8L454.0 225.0L456.0 224.4L458.0 224.0L460.0 223.7L462.0 223.7L464.0 223.9L466.0 224.2L468.0 224.5L470.0 225.0L472.0 225.4L474.0 225.9L476.0 226.3L478.0 226.8L480.0 227.2L482.0 227.6L484.0 228.0L486.0 228.3L488.0 228.7L490.0 229.0L492.0 229.3L494.0 229.6L496.0 229.8L498.0 230.1L500.0 230.3L502.0 230.5L504.0 230.7L506.0 230.9L508.0 231.0L510.0 231.2L512.0 231.3L514.0 231.5L516.0 231.6L518.0 231.7L520.0 231.8L522.0 231.9L524.0 231.9L526.0 232.0L528.0 232.0L530.0 232.1L532.0 232.1L534.0 232.2L536.0 232.2L538.0 232.2L540.0 232.2L542.0 232.2L544.0 232.2L546.0 232.2L548.0 232.1L550.0 232.1L552.0 232.0L554.0 232.0L556.0 231.9L558.0 231.9L560.0 231.8L562.0 231.7L564.0 231.6L566.0 231.5L568.0 231.4L570.0 231.3L572.0 231.1L574.0 231.0L576.0 230.8L578.0 230.7L580.0 230.5" stroke="#2563eb" stroke-width="2.2"/>
  <path d="M60.0 340.8L62.0 340.3L64.0 339.7L66.0 339.1L68.0 338.5L70.0 337.9L72.0 337.3L74.0 336.7L76.0 336.1L78.0 335.5L80.0 334.9L82.0 334.3L84.0 333.8L86.0 333.2L88.0 332.7L90.0 332.2L92.0 331.7L94.0 331.3L96.0 330.9L98.0 330.6L100.0 330.3L102.0 330.0L104.0 329.9L106.0 329.8L108.0 329.9L110.0 330.1L112.0 330.4L114.0 331.0L116.0 331.9L118.0 333.1L120.0 334.8L122.0 337.0L124.0 340.0L126.0 343.9L128.0 349.0L130.0 355.4L132.0 363.1L134.0 371.6L136.0 380.1L138.0 387.8L140.0 394.3L142.0 399.5L144.0 403.5L146.0 406.5L148.0 408.8L150.0 410.5L152.0 411.7L154.0 412.5L156.0 413.1L158.0 413.4L160.0 413.5L162.0 413.5L164.0 413.4L166.0 413.2L168.0 412.9L170.0 412.5L172.0 412.0L174.0 411.5L176.0 411.0L178.0 410.4L180.0 409.8L182.0 409.1L184.0 408.4L186.0 407.7L188.0 407.0L190.0 406.3L192.0 405.5L194.0 404.8L196.0 404.0L198.0 403.2L200.0 402.4L202.0 401.6L204.0 400.8L206.0 400.0L208.0 399.2L210.0 398.4L212.0 397.6L214.0 396.8L216.0 396.0L218.0 395.2L220.0 394.4L222.0 393.6L224.0 392.8L226.0 391.9L228.0 391.1L230.0 390.3L232.0 389.5L234.0 388.7L236.0 388.0L238.0 387.2L240.0 386.4L242.0 385.6L244.0 384.8L246.0 384.1L248.0 383.3L250.0 382.5L252.0 381.8L254.0 381.0L256.0 380.3L258.0 379.6L260.0 378.8L262.0 378.1L264.0 377.4L266.0 376.7L268.0 375.9L270.0 375.2L272.0 374.5L274.0 373.9L276.0 373.2L278.0 372.5L280.0 371.8L282.0 371.1L284.0 370.5L286.0 369.8L288.0 369.2L290.0 368.5L292.0 367.9L294.0 367.3L296.0 366.7L298.0 366.1L300.0 365.5L302.0 364.9L304.0 364.3L306.0 363.8L308.0 363.2L310.0 362.7L312.0 362.2L314.0 361.7L316.0 361.2L318.0 360.7L320.0 360.3L322.0 359.9L324.0 359.5L326.0 359.1L328.0 358.7L330.0 358.4L332.0 358.1L334.0 357.8L336.0 357.6L338.0 357.4L340.0 357.3L342.0 357.2L344.0 357.1L346.0 357.1L348.0 357.2L350.0 357.3L352.0 357.5L354.0 357.8L356.0 358.1L358.0 358.5L360.0 359.1L362.0 359.7L364.0 360.4L366.0 361.3L368.0 362.2L370.0 363.2L372.0 364.3L374.0 365.5L376.0 366.8L378.0 368.1L380.0 369.4L382.0 370.8L384.0 372.2L386.0 373.5L388.0 374.9L390.0 376.2L392.0 377.5L394.0 378.7L396.0 379.9L398.0 380.9L400.0 381.9L402.0 382.9L404.0 383.7L406.0 384.5L408.0 385.1L410.0 385.7L412.0 386.2L414.0 386.5L416.0 386.8L418.0 386.9L420.0 386.9L422.0 386.8L424.0 386.5L426.0 386.1L428.0 385.4L430.0 384.6L432.0 383.6L434.0 382.4L436.0 381.0L438.0 379.4L440.0 377.6L442.0 375.8L444.0 374.0L446.0 372.5L448.0 371.4L450.0 370.8L452.0 370.7L454.0 371.2L456.0 372.0L458.0 373.1L460.0 374.2L462.0 375.4L464.0 376.4L466.0 377.3L468.0 378.1L470.0 378.6L472.0 379.1L474.0 379.3L476.0 379.5L478.0 379.6L480.0 379.5L482.0 379.4L484.0 379.2L486.0 378.9L488.0 378.6L490.0 378.3L492.0 377.9L494.0 377.4L496.0 377.0L498.0 376.5L500.0 375.9L502.0 375.4L504.0 374.8L506.0 374.2L508.0 373.6L510.0 373.0L512.0 372.4L514.0 371.7L516.0 371.1L518.0 370.4L520.0 369.7L522.0 369.0L524.0 368.3L526.0 367.6L528.0 366.9L530.0 366.2L532.0 365.5L534.0 364.8L536.0 364.0L538.0 363.3L540.0 362.6L542.0 361.8L544.0 361.1L546.0 360.3L548.0 359.5L550.0 358.8L552.0 358.0L554.0 357.2L556.0 356.5L558.0 355.7L560.0 354.9L562.0 354.1L564.0 353.4L566.0 352.6L568.0 351.8L570.0 351.0L572.0 350.3L574.0 349.5L576.0 348.7L578.0 347.9L580.0 347.1" stroke="#dc2626" stroke-width="2.2"/>
  <g fill="currentColor" stroke="none">
    <text x="60" y="28">Impedance magnitude (dashed: 8 Ω)</text>
    <text x="60" y="290">Phase angle (positive: inductive)</text>
    <text x="52" y="254" text-anchor="end">0 Ω</text><text x="52" y="184" text-anchor="end">20 Ω</text><text x="52" y="114" text-anchor="end">40 Ω</text><text x="52" y="44" text-anchor="end">60 Ω</text><text x="52" y="444" text-anchor="end">−90°</text><text x="52" y="374" text-anchor="end">0°</text><text x="52" y="304" text-anchor="end">90°</text><text x="60" y="460" text-anchor="middle">20 Hz</text><text x="181" y="460" text-anchor="middle">100 Hz</text><text x="354" y="460" text-anchor="middle">1 kHz</text><text x="528" y="460" text-anchor="middle">10 kHz</text>
  </g>
</svg>
{{< /circuit >}}

| Frequency | Impedance | Phase | Cause |
|-----------|-----------|-------|-------|
| 20 Hz | 8.1 Ω | +37° | Below resonance: the suspension dominates |
| 53 Hz | 52 Ω | About 0° | Resonance: back EMF opposes the current |
| 100 Hz | 10.3 Ω | −51° | Above resonance: the cone's mass dominates |
| 300 Hz | 5.6 Ω | −10° | Little motion or inductance: nearly bare coil resistance |
| 2 kHz | 9.3 Ω | −19° | The crossover hands over between drivers |
| 11.8 kHz | 5.1 Ω | +10° | The minimum: tweeter resistance, plus the crossover |

It covers a range of ten to one. A sealed box gives one bass peak, as here. A ported box usually gives two, with a dip between them near the port's tuning frequency.

### What "8 Ω" Means

The rating is a **nominal** value, a round number to design around. A commonly cited convention, attributed to IEC 60268-5, is that the impedance should not fall below 80% of the rating, which is 6.4 Ω for an 8 Ω loudspeaker. The model dips to 5.1 Ω, so by that rule it should be sold as 6 Ω. Published ratings are not always so careful.

The useful specification is therefore the **minimum impedance and the frequency where it occurs**, ideally with the phase angle.

### Two Pairs of Loudspeakers

Many amplifiers can drive an A and a B pair together. If the pairs are wired in parallel, two 8 Ω loudspeakers become 4 Ω, and any dips combine. The amplifier's manual gives the minimum it accepts in that mode.

## Low Impedance Costs Current

At a fixed output voltage, current is inversely proportional to impedance. For the running example's 40 V peak:

$$I_{peak} = \frac{V_{peak}}{|Z|}$$

| Impedance | Peak current |
|-----------|--------------|
| 52 Ω, at resonance | 0.77 A |
| 8 Ω, nominal | 5.0 A |
| 5.1 Ω, the model's minimum | 7.9 A |
| 4 Ω | 10 A |
| 2 Ω | 20 A |

A bass resonance may look alarming on the graph, but it is the easy part for a solid-state amplifier. The dips are the hard part.

## Phase Angle Costs Heat

With a resistor, current and voltage peak together. With a reactive load they do not, and this matters more than the impedance figure suggests.

An output transistor's heat at any instant is the current through it times the voltage across it. The voltage across it is what remains between the rail and the output:

$$p(t) = \left(V_{rail} - v_{out}(t)\right) \times i(t)$$

A resistive load is kind to the transistor. When the current is highest, the output is close to the rail, so little voltage is left across the device. Shift the current in time and the peak arrives while the output is lower and more voltage remains.

For an ideal Class B output stage on ±45 V rails, delivering a 40 V peak sine wave into 8 Ω at different phase angles:

| Phase angle | Power reaching the load | Average heat, both devices | Peak heat, one device |
|-------------|-------------------------|----------------------------|-----------------------|
| 0° | 100 W | 43 W | 63 W |
| 30° | 87 W | 57 W | 123 W |
| 45° | 71 W | 73 W | 160 W |
| 60° | 50 W | 93 W | 199 W |
| 90° | 0 W | 143 W | 282 W |

Every row has the same voltage, the same current, and the same 8 Ω. At 45° the loudspeaker receives *less* power than the resistor did, while the peak stress on each transistor is two and a half times higher.

At 90° no net power reaches the load at all. Energy flows out during part of the cycle and returns during the rest, and everything drawn from the supply becomes heat in the output stage.

### An Equivalent Resistor

One way to combine magnitude and phase is to ask which plain resistor would cause the same peak heating. This is called the **equivalent peak dissipation resistance (EPDR)**. For the ideal stage, a resistor's peak heating is:

$$P_{peak} = \frac{V_{rail}^2}{4R}$$

This applies when the output swings past half the rail voltage, as it does here. Rearranged, it converts any peak figure into an equivalent resistance:

| Load on the running example | Peak heat, one device | Equivalent resistor |
|-----------------------------|-----------------------|---------------------|
| 8 Ω, 0° | 63 W | 8 Ω |
| 8 Ω, 45° | 160 W | 3.2 Ω |
| Model at 200 Hz: 6.0 Ω, −24° | 146 W | 3.5 Ω |
| 4 Ω, 45° | 319 W | 1.6 Ω |

At 200 Hz the modeled "8 Ω" loudspeaker stresses each output transistor like a 3.5 Ω resistor. A bench test into an 8 Ω dummy load would never show it.

High phase angles often occur where the impedance is also high, which softens the effect. The model reaches −56° at 76 Hz, where it is 17 Ω, and the peak heat is about 88 W. That is more than the 8 Ω resistor causes, but well below the 146 W at 200 Hz. The difficult places are where a sizable angle and a low impedance coincide.

A lab in [Protection Circuits]({{< relref "protection-circuits" >}}#try-it-load-safe-area-and-limiter) draws this heat live, for any impedance and angle.

These are steady sine waves at full output. Music spends most of its time far lower, but its peaks arrive with the same angles, and a transistor can fail in milliseconds if it leaves its safe operating area. That is why output stages use larger or paralleled devices than the resistor arithmetic suggests, and why protection circuits that watch both voltage and current can trip on a legitimate loudspeaker.

*Continues in [Output Stage]({{< relref "output-stage" >}}), [Thermal Engineering]({{< relref "thermal-engineering" >}}), and [Protection Circuits]({{< relref "protection-circuits" >}}).*

## Back EMF and Damping

When the signal stops, the cone does not stop at once. It keeps moving on its suspension, and the moving coil becomes a generator. If the amplifier's output impedance is low, that generator is nearly short-circuited, current flows, and the current brakes the cone. This is **electrical damping**.

Damping factor compares the load to the amplifier's output impedance, but the braking current flows through everything in the loop: the output impedance, the cable, any crossover inductor, and the voice coil itself. The coil is by far the largest.

The model's woofer has a coil resistance of 5.8 Ω. Its total Q is a measure of how long it rings, and a lower value stops sooner:

| Resistance outside the driver | Damping factor (8 Ω) | Woofer's total Q |
|-------------------------------|----------------------|------------------|
| 0 Ω | Infinite | 0.444 |
| 0.016 Ω | 500 | 0.446 |
| 0.16 Ω, the Onkyo's calculated value | 50 | 0.455 |
| 2 Ω | 4 | 0.576 |
| Disconnected | — | 4.0 |

Going from 50 to 500 changes the Q by about 2%. Going from 4 to 50 changes it by about a quarter. A low damping factor is a real defect. A very high one is mostly a number.

Cable joins the same loop. A 3 m run of 1.5 mm² copper is 6 m of wire there and back, or about 0.07 Ω. With the Onkyo's 0.16 Ω, the damping factor at the loudspeaker falls from 50 to about 35.

Back EMF does not normally "push back" and harm an amplifier. It is already included in the impedance curve, as the peak at resonance and part of the phase angle. A sudden interruption of current is different: an inductive load can then drive the output beyond a rail, and many designs include catch diodes to give that energy a safe path.

## What the Case Studies Claim

Peak currents are calculated from the *published* powers.

| Amplifier | Load | Published power | Peak current |
|-----------|------|-----------------|--------------|
| Marantz 2275 | 8 Ω | 75 W | 4.3 A |
| | 4 Ω | 75 W | 6.1 A |
| Onkyo A-8170 | 8 Ω | 80 W | 4.5 A |
| | 4 Ω | 170 W, dynamic | 9.2 A |
| | 2 Ω | 224 W, dynamic | 15 A |
| Carver M-500t | 8 Ω | 200 W | 7.1 A |

The Onkyo's 4 Ω and 2 Ω figures are **dynamic** ratings, made with short bursts. They show that the output stage can supply large peaks briefly. They do not promise that the heatsink or transformer can sustain them, and they cannot be compared directly with the Marantz's continuous 4 Ω rating.

The Carver's specification lists only an 8 Ω load. Its manual says nothing about lower impedances, so nothing should be assumed.

None of the three states a limit on phase angle. That is normal, and it leaves the most demanding part of a real load out of the specification.

## Looking at a Real Loudspeaker

### Resistance

An ohmmeter across a disconnected loudspeaker is the quickest check. A reading a little below the nominal value is healthy.

- **Open circuit** — a burned voice coil, a broken lead, or an open crossover part. In a multi-way loudspeaker, the meter usually sees only the woofer, because a capacitor blocks DC from the tweeter. A dead tweeter will not show.
- **Near zero** — a shorted cable or coil. It should not be connected to an amplifier.
- **Scraping when the cone is moved gently by hand** — the coil may be warped from overheating or out of alignment, even if its resistance is normal.

### Impedance

Impedance can be measured with a signal source, a known resistor in series, and a meter that is accurate at the test frequencies. With a resistor of around 100 Ω, both parts carry the same current, so:

$$|Z| = R \times \frac{V_{speaker}}{V_{R}}$$

Measure at many frequencies, closely spaced near the bass resonance and any dip. A third reading, across the whole series pair, gives the size of the phase angle:

$$\cos\varphi = \frac{V_{total}^2 - V_R^2 - V_{speaker}^2}{2 \times V_R \times V_{speaker}}$$

It does not give the sign. An impedance that is rising with frequency is generally inductive, and one that is falling is generally capacitive.

> **Hazard:** Keep the level low, well under 1 V at the loudspeaker. Continuous tones can overheat a tweeter at levels that do not sound loud, and can damage hearing. If the source is a power amplifier, a slipped lead can short its output.

## Load or Amplifier?

Load problems and amplifier faults look alike. Swapping the left and right loudspeakers separates them quickly: if the problem moves with the loudspeaker, the amplifier is not the cause. Make every swap with the power off. If the amplifier may have DC at its output, check that first, because the swap could destroy a second loudspeaker.

| Symptom | Likely cause, and why | What to measure |
|---------|-----------------------|-----------------|
| Protection trips only when loud | Low impedance or a large phase angle demands more than the limiter allows, or the limiter has drifted | Loudspeaker resistance and impedance; then the same level into a dummy load |
| Protection trips at once with one loudspeaker connected | A shorted cable, coil, or crossover part | Resistance of the loudspeaker and cable, disconnected |
| Works into a dummy load, misbehaves with a loudspeaker | Cable or crossover reactance upsets a marginal feedback loop | Output on an oscilloscope with the loudspeaker connected; the output-network parts |
| Runs much hotter than expected | Two pairs in parallel, or a low-impedance loudspeaker | The combined load; idle voltage across the emitter resistors |
| Repeated tweeter failures | Heavy clipping, or oscillation too high to hear | Output waveform at the usual listening level |
| Woofer cone held in or out | DC at the amplifier's output | **Switch off.** Disconnect the loudspeaker, then measure DC offset |

[Bring-Up and Troubleshooting]({{< relref "bring-up-and-troubleshooting" >}}) continues from there.

## What the Load Asks of the Design

A resistor is the right load for a repeatable measurement, and it remains the right first test. It is also an unusually easy one, because its phase angle is always zero. A design for real loudspeakers has to allow for more:

- **Current** — for the lowest impedance expected, not the nominal one.
- **Dissipation** — for the angle as well as the magnitude.
- **Low output impedance** — so that the impedance curve does not become a frequency response.
- **Stability** — into cable capacitance and crossover networks, not only into 8 Ω.

The first two size the output devices, heatsink, and supply. The last two belong mostly to the feedback loop. All four return in later chapters as requirements to meet.

*Continues in [Understanding Distortion]({{< relref "understanding-distortion" >}}), which asks how the amplifier's own curves alter the signal. Load stability continues in [Output Networks]({{< relref "output-networks" >}}).*

## Sources

- *Marantz Service Manual, Model 2275*, page 33
- *Onkyo Service Manual, Integrated Stereo Amplifier Model A-8170*, page 2
- *Carver M-500t Power Amplifier Service Manual*, page 2
- Further reading on EPDR, not yet reviewed for this page: Eric Benjamin, "Audio Power Amplifiers for Loudspeaker Loads," *Journal of the Audio Engineering Society*, 1994; and Keith Howard, "Heavy Load," *Stereophile*, 2007

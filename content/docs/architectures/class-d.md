---
title: "Class D"
weight: 40
---
{{< katex >}}{{< /katex >}}

# Class D

A room can be kept at a steady temperature by a heater with no dial, only an on-off switch. On for half of each minute gives half the heat. The room responds too slowly to notice the switching, and settles at the average.

Class D does that with a loudspeaker. The output devices are only ever fully on or fully off. The audio is carried in *how long* they stay on, and a filter averages the result back into a smooth wave.

The "D" does not stand for "digital". It was simply the next letter. The input is often analog, and the timing of the pulses can vary continuously.

The conditions are the same as elsewhere in this part: 100 W into 8 Ω from ±45 V rails. This chapter also assumes a 400 kHz switching frequency. Values are calculated from idealized parts. None are measurements. The script is in `tools/architectures/`.

## Why Switching Saves Heat

A device's heat is the voltage across it times the current through it. A linear output stage always has both. A switch has one or the other:

| State | Voltage across it | Current through it | Heat |
|-------|-------------------|--------------------|------|
| Off | Up to 90 V | Almost none | Almost none |
| On | A fraction of a volt | Up to 5 A | Small |
| Changing | Both, briefly | Both, briefly | Large, for nanoseconds |

The first two rows are the reason to do it. The third is what has to be kept short.

## From Audio to Pulses

{{< circuit caption="A simplified Class D amplifier with a half-bridge output. The filter values are calculated below." >}}
<svg viewBox="0 0 690 330" width="690" role="img" aria-label="Class D amplifier: comparator, gate driver, two switches between the rails, and an inductor and capacitor filter feeding the load" fill="none" stroke="currentColor" stroke-width="1.6" font-family="Helvetica,Arial,sans-serif" font-size="13">
  <path d="M110 110V210L190 160Z"/>
  <text x="118" y="140" text-anchor="start" fill="currentColor" stroke="none">+</text>
  <text x="118" y="190" text-anchor="start" fill="currentColor" stroke="none">−</text>
  <text x="150" y="232" text-anchor="middle" fill="currentColor" stroke="none">Comparator</text>
  <path d="M60 135H110M60 185H110"/>
  <text x="8" y="139" text-anchor="start" fill="currentColor" stroke="none">Audio</text>
  <path d="M14 190l8 -12l8 12l8 -12l8 12l8 -12"/>
  <path d="M190 160H220"/>
  <rect x="220" y="110" width="80" height="100"/>
  <text x="260" y="156" text-anchor="middle" fill="currentColor" stroke="none">Gate driver,</text>
  <text x="260" y="174" text-anchor="middle" fill="currentColor" stroke="none">dead time</text>
  <path d="M348 50h44"/><text x="370" y="42" text-anchor="middle" fill="currentColor" stroke="none">+45 V</text>
  <path d="M370 50V85M370 115V205M370 235V280"/>
  <path d="M370 85h-0M370 115l-16 -28M370 235l-16 -28"/>
  <circle cx="370" cy="115" r="3" fill="currentColor" stroke="none"/>
  <circle cx="370" cy="235" r="3" fill="currentColor" stroke="none"/>
  <path d="M300 125H330V100H358" stroke-dasharray="4 3"/>
  <path d="M300 195H330V220H358" stroke-dasharray="4 3"/>
  <path d="M348 280h44"/><text x="370" y="298" text-anchor="middle" fill="currentColor" stroke="none">−45 V</text>
  <circle cx="370" cy="160" r="3" fill="currentColor" stroke="none"/>
  <path d="M370 160H420q8 -16 16 0q8 -16 16 0q8 -16 16 0q8 -16 16 0H630M540 160V200M526 200h28M526 208h28M540 208V240"/>
  <circle cx="540" cy="160" r="3" fill="currentColor" stroke="none"/>
  <path d="M528 240h24M533 245h14M537 250h6"/>
  <path d="M630 160v20M630 220v20"/><rect x="622" y="180" width="16" height="40"/><path d="M618 240h24M623 245h14M627 250h6"/><text x="644" y="205" text-anchor="start" fill="currentColor" stroke="none">8 Ω</text>
  <text x="452" y="138" text-anchor="middle" fill="currentColor" stroke="none">45 µH</text>
  <text x="562" y="210" text-anchor="start" fill="currentColor" stroke="none">0.35 µF</text>
  <text x="385" y="190" text-anchor="start" fill="currentColor" stroke="none">Switching</text>
  <text x="385" y="206" text-anchor="start" fill="currentColor" stroke="none">node</text>
</svg>
{{< /circuit >}}

A comparator receives the audio at one input and a fast triangle wave at the other. Its output is high whenever the audio is above the triangle. A louder positive signal stays above for longer, so the pulse is wider. This is **pulse-width modulation (PWM)**.

{{< circuit caption="Pulse-width modulation, with the triangle wave drawn far slower than in a real amplifier. In the running example there would be 400 pulses in one cycle of a 1 kHz tone." >}}
<svg viewBox="0 0 600 380" width="600" role="img" aria-label="Audio compared with a triangle wave gives pulses whose width follows the audio, and a filter recovers it" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<text x="40" y="20" text-anchor="start" fill="currentColor" stroke="none" font-weight="bold">Audio and triangle, at the comparator</text>
<path d="M40.0 125L55.0 35L70.0 125L85.0 35L100.0 125L115.0 35L130.0 125L145.0 35L160.0 125L175.0 35L190.0 125L205.0 35L220.0 125L235.0 35L250.0 125L265.0 35L280.0 125L295.0 35L310.0 125L325.0 35L340.0 125L355.0 35L370.0 125L385.0 35L400.0 125L415.0 35L430.0 125L445.0 35L460.0 125L475.0 35L490.0 125L505.0 35L520.0 125L535.0 35L550.0 125L565.0 35L580.0 125" stroke="#64748b" stroke-width="1.2"/>
<path d="M40.0 80.0L44.5 78.0L49.0 76.0L53.5 74.0L58.0 72.0L62.5 70.1L67.0 68.2L71.5 66.3L76.0 64.4L80.5 62.6L85.0 60.9L89.5 59.2L94.0 57.5L98.5 55.9L103.0 54.4L107.5 53.0L112.0 51.6L116.5 50.3L121.0 49.1L125.5 47.9L130.0 46.9L134.5 45.9L139.0 45.1L143.5 44.3L148.0 43.6L152.5 43.1L157.0 42.6L161.5 42.2L166.0 42.0L170.5 41.8L175.0 41.8L179.5 41.8L184.0 42.0L188.5 42.2L193.0 42.6L197.5 43.1L202.0 43.6L206.5 44.3L211.0 45.1L215.5 45.9L220.0 46.9L224.5 47.9L229.0 49.1L233.5 50.3L238.0 51.6L242.5 53.0L247.0 54.4L251.5 55.9L256.0 57.5L260.5 59.2L265.0 60.9L269.5 62.6L274.0 64.4L278.5 66.3L283.0 68.2L287.5 70.1L292.0 72.0L296.5 74.0L301.0 76.0L305.5 78.0L310.0 80.0L314.5 82.0L319.0 84.0L323.5 86.0L328.0 88.0L332.5 89.9L337.0 91.8L341.5 93.7L346.0 95.6L350.5 97.4L355.0 99.1L359.5 100.8L364.0 102.5L368.5 104.1L373.0 105.6L377.5 107.0L382.0 108.4L386.5 109.7L391.0 110.9L395.5 112.1L400.0 113.1L404.5 114.1L409.0 114.9L413.5 115.7L418.0 116.4L422.5 116.9L427.0 117.4L431.5 117.8L436.0 118.0L440.5 118.2L445.0 118.2L449.5 118.2L454.0 118.0L458.5 117.8L463.0 117.4L467.5 116.9L472.0 116.4L476.5 115.7L481.0 114.9L485.5 114.1L490.0 113.1L494.5 112.1L499.0 110.9L503.5 109.7L508.0 108.4L512.5 107.0L517.0 105.6L521.5 104.1L526.0 102.5L530.5 100.8L535.0 99.1L539.5 97.4L544.0 95.6L548.5 93.7L553.0 91.8L557.5 89.9L562.0 88.0L566.5 86.0L571.0 84.0L575.5 82.0L580.0 80.0" stroke="#2563eb" stroke-width="2.2"/>
<text x="40" y="150" text-anchor="start" fill="currentColor" stroke="none" font-weight="bold">Switching node: only ever at one rail or the other</text>
<path d="M40.0 165.0L48.1 165.0L48.1 245.0L61.0 245.0L61.0 165.0L80.4 165.0L80.4 245.0L89.1 245.0L89.1 165.0L112.3 165.0L112.3 245.0L117.5 245.0L117.5 165.0L143.5 165.0L143.5 245.0L146.5 245.0L146.5 165.0L173.9 165.0L173.9 245.0L176.1 245.0L176.1 165.0L203.5 165.0L203.5 245.0L206.6 245.0L206.6 165.0L232.5 165.0L232.5 245.0L237.8 245.0L237.8 165.0L261.0 165.0L261.0 245.0L269.6 245.0L269.6 165.0L289.1 165.0L289.1 245.0L301.9 245.0L301.9 165.0L317.0 165.0L317.0 245.0L334.3 245.0L334.3 165.0L345.0 165.0L345.0 245.0L366.4 245.0L366.4 165.0L373.2 165.0L373.2 245.0L398.0 245.0L398.0 165.0L401.9 165.0L401.9 245.0L428.8 245.0L428.8 165.0L431.2 165.0L431.2 245.0L458.8 245.0L458.8 165.0L461.3 165.0L461.3 245.0L488.1 245.0L488.1 165.0L492.1 165.0L492.1 245.0L516.8 245.0L516.8 165.0L523.6 165.0L523.6 245.0L545.0 245.0L545.0 165.0L555.7 165.0L555.7 245.0L573.0 245.0L573.0 165.0L580.0 165.0" stroke="currentColor" stroke-width="1.4"/>
<text x="34" y="169" text-anchor="end" fill="currentColor" stroke="none">+45</text>
<text x="34" y="249" text-anchor="end" fill="currentColor" stroke="none">−45</text>
<text x="40" y="280" text-anchor="start" fill="currentColor" stroke="none" font-weight="bold">After the filter</text>
<path d="M40 330H580" stroke-width="0.8" opacity="0.35"/>
<path d="M40.0 330.0L44.5 328.2L49.0 326.4L53.5 324.7L58.0 322.9L62.5 321.2L67.0 319.5L71.5 317.8L76.0 316.2L80.5 314.6L85.0 313.0L89.5 311.5L94.0 310.0L98.5 308.6L103.0 307.2L107.5 306.0L112.0 304.7L116.5 303.6L121.0 302.5L125.5 301.5L130.0 300.6L134.5 299.7L139.0 298.9L143.5 298.3L148.0 297.7L152.5 297.2L157.0 296.7L161.5 296.4L166.0 296.2L170.5 296.0L175.0 296.0L179.5 296.0L184.0 296.2L188.5 296.4L193.0 296.7L197.5 297.2L202.0 297.7L206.5 298.3L211.0 298.9L215.5 299.7L220.0 300.6L224.5 301.5L229.0 302.5L233.5 303.6L238.0 304.7L242.5 306.0L247.0 307.2L251.5 308.6L256.0 310.0L260.5 311.5L265.0 313.0L269.5 314.6L274.0 316.2L278.5 317.8L283.0 319.5L287.5 321.2L292.0 322.9L296.5 324.7L301.0 326.4L305.5 328.2L310.0 330.0L314.5 331.8L319.0 333.6L323.5 335.3L328.0 337.1L332.5 338.8L337.0 340.5L341.5 342.2L346.0 343.8L350.5 345.4L355.0 347.0L359.5 348.5L364.0 350.0L368.5 351.4L373.0 352.8L377.5 354.0L382.0 355.3L386.5 356.4L391.0 357.5L395.5 358.5L400.0 359.4L404.5 360.3L409.0 361.1L413.5 361.7L418.0 362.3L422.5 362.8L427.0 363.3L431.5 363.6L436.0 363.8L440.5 364.0L445.0 364.0L449.5 364.0L454.0 363.8L458.5 363.6L463.0 363.3L467.5 362.8L472.0 362.3L476.5 361.7L481.0 361.1L485.5 360.3L490.0 359.4L494.5 358.5L499.0 357.5L503.5 356.4L508.0 355.3L512.5 354.0L517.0 352.8L521.5 351.4L526.0 350.0L530.5 348.5L535.0 347.0L539.5 345.4L544.0 343.8L548.5 342.2L553.0 340.5L557.5 338.8L562.0 337.1L566.5 335.3L571.0 333.6L575.5 331.8L580.0 330.0" stroke="#2563eb" stroke-width="2.2"/>
</svg>
{{< /circuit >}}

The fraction of time spent high is the **duty cycle**, D. The average voltage at the switching node is:

$$V_{out} = V_{rail} \times (2D - 1)$$

| Output wanted | Duty cycle |
|---------------|------------|
| 0 V | 50% |
| +20 V | 72% |
| +40 V | 94% |
| −40 V | 6% |

Silence is not the absence of switching. It is a perfectly even square wave, swinging the full 90 V, 400,000 times a second.

### The Supply Is in the Equation

The output is proportional to the rail voltage. If the rail sags 4 V, the gain falls by 9%, and ripple on the supply multiplies the music directly. A linear stage has some natural resistance to this. A simple open-loop Class D stage has almost none, so it needs either a very quiet supply or feedback.

### Other Modulators

- **Self-oscillating** — there is no triangle generator. The feedback loop is deliberately made to oscillate, and the audio shifts the timing of the oscillation. It is simple, and gives high loop gain, but the switching frequency varies with the signal.
- **Delta-sigma** — produces pulses of fixed length and varies how many there are. It suits digital inputs.
- **Digital PWM** — calculates the pulse widths from the audio data directly, with no analog stage before the output. Errors in the output stage and supply then need separate correction.

## The Switches

The output devices are nearly always MOSFETs. They switch in nanoseconds and act as a small resistance when on. Between the modulator and their gates sits a gate driver, which must deliver short pulses of an amp or more to charge the gate quickly.

There are two arrangements:

| | Half-bridge | Full bridge |
|---|-------------|-------------|
| Switches | 2 | 4 |
| Supply | Two rails, ±45 V | One rail, about 45 V, for the same output |
| Loudspeaker | Between output and ground | Between two active outputs |
| Weak point | Can pump the supply | Neither loudspeaker terminal is ground |

**Supply pumping** deserves explanation. The filter inductor keeps current moving in the same direction even when the opposite switch is on. That current then flows *back* into the other rail. At low bass frequencies this can go on long enough to raise the rail well above normal. In a full bridge, the two halves cancel most of the effect.

### Where the Losses Go

For assumed MOSFETs of 0.05 Ω with 20 ns transitions, and an inductor of 0.03 Ω:

| Loss at 100 W | Heat |
|---------------|------|
| Resistance of the switches | 0.6 W |
| Resistance of the inductor | 0.4 W |
| Overlap of voltage and current during transitions | 2.3 W |
| Gate drive, device capacitance, and core loss (assumed fixed) | 2.0 W |
| **Total** | **5.3 W** |

That is 95% efficiency, against 70% for ideal Class B.

{{< circuit caption="Calculated heat in the Class D stage and in an ideal Class B stage. Class D's advantage is largest across the middle of the range." >}}
<svg viewBox="0 0 600 360" width="600" role="img" aria-label="Heat against output power: Class D, Class B" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M70 40V280M233 40V280M397 40V280M560 40V280M70 280H560M70 220H560M70 160H560M70 100H560M70 40H560" stroke-width="0.6" opacity="0.3"/>
<path d="M70.0 271.7L73.3 271.7L76.5 271.7L79.8 271.7L83.1 271.7L86.3 271.7L89.6 271.7L92.9 271.7L96.1 271.6L99.4 271.6L102.7 271.6L105.9 271.6L109.2 271.6L112.5 271.6L115.7 271.6L119.0 271.6L122.3 271.6L125.5 271.6L128.8 271.6L132.1 271.5L135.3 271.5L138.6 271.5L141.9 271.5L145.1 271.5L148.4 271.5L151.7 271.5L154.9 271.5L158.2 271.4L161.5 271.4L164.7 271.4L168.0 271.4L171.3 271.4L174.5 271.4L177.8 271.4L181.1 271.3L184.3 271.3L187.6 271.3L190.9 271.3L194.1 271.3L197.4 271.3L200.7 271.2L203.9 271.2L207.2 271.2L210.5 271.2L213.7 271.2L217.0 271.2L220.3 271.1L223.5 271.1L226.8 271.1L230.1 271.1L233.3 271.0L236.6 271.0L239.9 271.0L243.1 271.0L246.4 270.9L249.7 270.9L252.9 270.9L256.2 270.9L259.5 270.8L262.7 270.8L266.0 270.8L269.3 270.8L272.5 270.7L275.8 270.7L279.1 270.7L282.3 270.6L285.6 270.6L288.9 270.6L292.1 270.5L295.4 270.5L298.7 270.4L301.9 270.4L305.2 270.4L308.5 270.3L311.7 270.3L315.0 270.2L318.3 270.2L321.5 270.2L324.8 270.1L328.1 270.1L331.3 270.0L334.6 270.0L337.9 269.9L341.1 269.9L344.4 269.8L347.7 269.7L350.9 269.7L354.2 269.6L357.5 269.6L360.7 269.5L364.0 269.4L367.3 269.4L370.5 269.3L373.8 269.2L377.1 269.2L380.3 269.1L383.6 269.0L386.9 268.9L390.1 268.9L393.4 268.8L396.7 268.7L399.9 268.6L403.2 268.5L406.5 268.4L409.7 268.3L413.0 268.2L416.3 268.1L419.5 268.0L422.8 267.9L426.1 267.8L429.3 267.7L432.6 267.6L435.9 267.5L439.1 267.4L442.4 267.2L445.7 267.1L448.9 267.0L452.2 266.8L455.5 266.7L458.7 266.6L462.0 266.4L465.3 266.2L468.5 266.1L471.8 265.9L475.1 265.8L478.3 265.6L481.6 265.4L484.9 265.2L488.1 265.0L491.4 264.8L494.7 264.6L497.9 264.4L501.2 264.2L504.5 264.0L507.7 263.7L511.0 263.5L514.3 263.3L517.5 263.0L520.8 262.7L524.1 262.5L527.3 262.2L530.6 261.9L533.9 261.6L537.1 261.3L540.4 261.0L543.7 260.7L546.9 260.3L550.2 260.0L553.5 259.6L556.7 259.2L560.0 258.8" stroke="#2563eb" stroke-width="2.2"/>
<path d="M70.0 262.3L73.3 261.9L76.5 261.5L79.8 261.0L83.1 260.6L86.3 260.2L89.6 259.7L92.9 259.3L96.1 258.8L99.4 258.3L102.7 257.8L105.9 257.3L109.2 256.8L112.5 256.3L115.7 255.8L119.0 255.2L122.3 254.6L125.5 254.1L128.8 253.5L132.1 252.9L135.3 252.3L138.6 251.7L141.9 251.0L145.1 250.4L148.4 249.7L151.7 249.0L154.9 248.4L158.2 247.6L161.5 246.9L164.7 246.2L168.0 245.4L171.3 244.7L174.5 243.9L177.8 243.1L181.1 242.3L184.3 241.4L187.6 240.6L190.9 239.7L194.1 238.8L197.4 237.9L200.7 237.0L203.9 236.1L207.2 235.1L210.5 234.1L213.7 233.1L217.0 232.1L220.3 231.1L223.5 230.0L226.8 228.9L230.1 227.8L233.3 226.7L236.6 225.6L239.9 224.4L243.1 223.2L246.4 222.0L249.7 220.7L252.9 219.5L256.2 218.2L259.5 216.9L262.7 215.6L266.0 214.2L269.3 212.8L272.5 211.4L275.8 210.0L279.1 208.5L282.3 207.0L285.6 205.5L288.9 204.0L292.1 202.4L295.4 200.9L298.7 199.2L301.9 197.6L305.2 195.9L308.5 194.2L311.7 192.5L315.0 190.8L318.3 189.0L321.5 187.2L324.8 185.3L328.1 183.5L331.3 181.6L334.6 179.7L337.9 177.8L341.1 175.8L344.4 173.8L347.7 171.8L350.9 169.7L354.2 167.7L357.5 165.6L360.7 163.5L364.0 161.3L367.3 159.2L370.5 157.0L373.8 154.8L377.1 152.5L380.3 150.3L383.6 148.0L386.9 145.7L390.1 143.5L393.4 141.1L396.7 138.8L399.9 136.5L403.2 134.1L406.5 131.8L409.7 129.4L413.0 127.1L416.3 124.7L419.5 122.3L422.8 120.0L426.1 117.6L429.3 115.3L432.6 113.0L435.9 110.7L439.1 108.4L442.4 106.1L445.7 103.9L448.9 101.7L452.2 99.5L455.5 97.4L458.7 95.3L462.0 93.3L465.3 91.4L468.5 89.5L471.8 87.7L475.1 85.9L478.3 84.3L481.6 82.7L484.9 81.3L488.1 80.0L491.4 78.8L494.7 77.7L497.9 76.8L501.2 76.1L504.5 75.5L507.7 75.1L511.0 74.9L514.3 74.9L517.5 75.1L520.8 75.5L524.1 76.3L527.3 77.3L530.6 78.6L533.9 80.2L537.1 82.1L540.4 84.4L543.7 87.1L546.9 90.2L550.2 93.7L553.5 97.6L556.7 102.1L560.0 107.0" stroke="#64748b" stroke-width="2.2" stroke-dasharray="6 4"/>
<text x="62" y="284" text-anchor="end" fill="currentColor" stroke="none">0 W</text>
<text x="62" y="224" text-anchor="end" fill="currentColor" stroke="none">15 W</text>
<text x="62" y="164" text-anchor="end" fill="currentColor" stroke="none">30 W</text>
<text x="62" y="104" text-anchor="end" fill="currentColor" stroke="none">45 W</text>
<text x="62" y="44" text-anchor="end" fill="currentColor" stroke="none">60 W</text>
<text x="70" y="298" text-anchor="middle" fill="currentColor" stroke="none">0.1 W</text>
<text x="233" y="298" text-anchor="middle" fill="currentColor" stroke="none">1 W</text>
<text x="397" y="298" text-anchor="middle" fill="currentColor" stroke="none">10 W</text>
<text x="560" y="298" text-anchor="middle" fill="currentColor" stroke="none">100 W</text>
<text x="70" y="26" text-anchor="start" fill="currentColor" stroke="none">Heat in the output stage</text>
<text x="315" y="320" text-anchor="middle" fill="currentColor" stroke="none">Output power into 8 Ω</text>
<text x="70" y="345" text-anchor="start" fill="#2563eb" stroke="none">Class D</text>
<text x="173" y="345" text-anchor="start" fill="#64748b" stroke="none">Class B</text>
</svg>
{{< /circuit >}}

The fixed loss sets a limit at the bottom. At 0.1 W out, Class D uses about 2 W to do it. This is why idle consumption is an important specification for products that are always on.

Switching faster makes the filter easier and the overlap loss greater. The usual range is a few hundred kilohertz to about 1 MHz.

## Dead Time

If both switches are on at once, they short one rail to the other. This is **shoot-through**. It can destroy the devices in microseconds.

To prevent it, the driver waits a few nanoseconds after turning one off before turning the other on. During this **dead time** neither switch is in control. The inductor's current decides where the switching node goes, usually through a MOSFET's body diode.

Each slice of lost time is an error in the average. With an assumed 20 ns:

$$V_{error} = 90 \text{ V} \times 20 \text{ ns} \times 400 \text{ kHz} = 0.72 \text{ V}$$

The error opposes the output current, so it changes sign when the current does. That resembles a crossover step, and it is often described as one. There is an important difference in *where* it happens.

### Not Quite at Zero

The inductor carries a triangular ripple current even in silence, here 1.25 A from peak to peak. While the audio current is smaller than half of that, the total current reverses during every switching cycle. The inductor then swings the node to the correct rail by itself, at both edges, and the first-order error disappears.

In this idealized model:

| Output | Distortion from dead time, no feedback |
|--------|----------------------------------------|
| 0.1 W | None |
| 1 W | None |
| 3 W | 4.9% |
| 10 W | 2.0% |
| 100 W | 0.9% |

So the step appears above about 1.5 W, not at zero. An application note from International Rectifier describes the same distortion-free middle region. [Class D Subsystems]({{< relref "class-d-subsystems" >}}) follows each switching edge, and agrees. A real circuit has a softer transition and other errors at low level. The model does show why ripple current is not simply waste, and why shorter dead time is worth a great deal: 5 ns in place of 20 ns would cut the error to a quarter.

## The Filter

At the switching node the audio is accompanied by a 90 V square wave. An inductor and a capacitor pass the first and block most of the second.

For a smooth response into 8 Ω with a 40 kHz corner, the values are about 45 µH and 0.35 µF. At 400 kHz the filter attenuates by 40 dB, a factor of 100, which leaves about 0.4 V RMS of switching residue at the output. It cannot be heard, and a loudspeaker mostly ignores it. A measuring instrument may not.

{{< circuit caption="Calculated response of the same filter with three loads. It is flat only into the resistance it was designed for. The no-load peak runs off the top of the graph." >}}
<svg viewBox="0 0 600 315" width="600" role="img" aria-label="Class D output filter response into 4 ohms, 8 ohms, and no load, which gives a very large peak near 40 kilohertz" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M70 40V280M252 40V280M433 40V280M70 40H560M70 100H560M70 160H560M70 220H560M70 280H560" stroke-width="0.6" opacity="0.3"/>
<path d="M306 40V280M542 40V280" stroke-dasharray="3 4" stroke-width="1" opacity="0.7"/>
<path d="M70.0 100.3L74.9 100.3L79.8 100.3L84.7 100.4L89.6 100.4L94.5 100.4L99.4 100.4L104.3 100.4L109.2 100.4L114.1 100.5L119.0 100.5L123.9 100.5L128.8 100.5L133.7 100.6L138.6 100.6L143.5 100.7L148.4 100.7L153.3 100.8L158.2 100.9L163.1 100.9L168.0 101.0L172.9 101.1L177.8 101.2L182.7 101.3L187.6 101.5L192.5 101.6L197.4 101.8L202.3 102.0L207.2 102.2L212.1 102.5L217.0 102.8L221.9 103.1L226.8 103.4L231.7 103.8L236.6 104.2L241.5 104.7L246.4 105.2L251.3 105.7L256.2 106.4L261.1 107.0L266.0 107.8L270.9 108.6L275.8 109.4L280.7 110.4L285.6 111.4L290.5 112.5L295.4 113.6L300.3 114.9L305.2 116.2L310.1 117.6L315.0 119.0L319.9 120.5L324.8 122.2L329.7 123.8L334.6 125.6L339.5 127.4L344.4 129.3L349.3 131.3L354.2 133.3L359.1 135.4L364.0 137.6L368.9 139.8L373.8 142.1L378.7 144.5L383.6 146.9L388.5 149.4L393.4 152.0L398.3 154.6L403.2 157.4L408.1 160.1L413.0 163.0L417.9 166.0L422.8 169.0L427.7 172.1L432.6 175.3L437.5 178.5L442.4 181.8L447.3 185.2L452.2 188.7L457.1 192.2L462.0 195.8L466.9 199.5L471.8 203.2L476.7 206.9L481.6 210.7L486.5 214.6L491.4 218.5L496.3 222.5L501.2 226.4L506.1 230.5L511.0 234.5L515.9 238.6L520.8 242.7L525.7 246.8L530.6 251.0L535.5 255.1L540.4 259.3L545.3 263.5L550.2 267.7L555.1 271.9L560.0 276.2" stroke="#16a34a" stroke-width="2.2"/>
<path d="M70.0 100.1L74.9 100.1L79.8 100.1L84.7 100.1L89.6 100.1L94.5 100.1L99.4 100.1L104.3 100.1L109.2 100.1L114.1 100.1L119.0 100.1L123.9 100.1L128.8 100.1L133.7 100.1L138.6 100.1L143.5 100.1L148.4 100.1L153.3 100.1L158.2 100.1L163.1 100.1L168.0 100.1L172.9 100.1L177.8 100.1L182.7 100.1L187.6 100.1L192.5 100.1L197.4 100.1L202.3 100.1L207.2 100.1L212.1 100.1L217.0 100.1L221.9 100.1L226.8 100.1L231.7 100.2L236.6 100.2L241.5 100.2L246.4 100.2L251.3 100.2L256.2 100.2L261.1 100.2L266.0 100.3L270.9 100.3L275.8 100.4L280.7 100.4L285.6 100.5L290.5 100.6L295.4 100.7L300.3 100.9L305.2 101.1L310.1 101.4L315.0 101.7L319.9 102.2L324.8 102.7L329.7 103.4L334.6 104.2L339.5 105.2L344.4 106.4L349.3 107.8L354.2 109.4L359.1 111.4L364.0 113.5L368.9 116.0L373.8 118.7L378.7 121.7L383.6 124.8L388.5 128.2L393.4 131.8L398.3 135.4L403.2 139.2L408.1 143.2L413.0 147.2L417.9 151.2L422.8 155.3L427.7 159.5L432.6 163.7L437.5 167.9L442.4 172.1L447.3 176.4L452.2 180.7L457.1 185.0L462.0 189.2L466.9 193.5L471.8 197.8L476.7 202.1L481.6 206.5L486.5 210.8L491.4 215.1L496.3 219.4L501.2 223.7L506.1 228.0L511.0 232.3L515.9 236.6L520.8 241.0L525.7 245.3L530.6 249.6L535.5 253.9L540.4 258.2L545.3 262.6L550.2 266.9L555.1 271.2L560.0 275.5" stroke="#2563eb" stroke-width="2.2"/>
<path d="M70.0 100.0L74.9 100.0L79.8 100.0L84.7 100.0L89.6 100.0L94.5 100.0L99.4 100.0L104.3 99.9L109.2 99.9L114.1 99.9L119.0 99.9L123.9 99.9L128.8 99.9L133.7 99.9L138.6 99.9L143.5 99.9L148.4 99.8L153.3 99.8L158.2 99.8L163.1 99.8L168.0 99.7L172.9 99.7L177.8 99.7L182.7 99.6L187.6 99.6L192.5 99.5L197.4 99.4L202.3 99.4L207.2 99.3L212.1 99.2L217.0 99.1L221.9 99.0L226.8 98.8L231.7 98.7L236.6 98.5L241.5 98.3L246.4 98.0L251.3 97.8L256.2 97.5L261.1 97.1L266.0 96.7L270.9 96.3L275.8 95.7L280.7 95.1L285.6 94.4L290.5 93.6L295.4 92.7L300.3 91.6L305.2 90.3L310.1 88.8L315.0 87.0L319.9 84.8L324.8 82.2L329.7 79.0L334.6 74.9L338.2 71.3L339.5 69.7L339.5 69.7L340.8 68.1L342.0 66.4L343.3 64.5L344.4 62.6L344.5 62.5L345.7 60.3L346.9 58.0L348.0 55.5L349.2 52.7L349.3 52.4L350.3 49.6L351.4 46.2L352.5 42.3L353.6 40.0L354.2 40.0L354.7 40.0L355.8 40.0L356.8 40.0L357.8 40.0L358.9 40.0L359.1 40.0L359.9 40.0L360.9 40.0L361.8 40.0L362.8 40.0L363.8 40.0L364.0 40.0L364.7 40.0L365.6 40.0L366.6 40.0L367.5 40.9L368.4 45.8L368.9 48.4L369.3 50.1L370.1 53.9L371.0 57.5L371.9 60.7L372.7 63.7L373.6 66.4L373.8 67.2L374.4 69.0L375.2 71.5L376.0 73.8L376.9 76.0L377.7 78.0L378.4 80.0L378.7 80.6L383.6 91.4L388.5 100.6L393.4 108.7L398.3 116.0L403.2 122.8L408.1 129.2L413.0 135.2L417.9 141.0L422.8 146.5L427.7 151.9L432.6 157.1L437.5 162.2L442.4 167.2L447.3 172.1L452.2 176.9L457.1 181.7L462.0 186.4L466.9 191.0L471.8 195.6L476.7 200.2L481.6 204.7L486.5 209.3L491.4 213.8L496.3 218.2L501.2 222.7L506.1 227.1L511.0 231.5L515.9 236.0L520.8 240.4L525.7 244.7L530.6 249.1L535.5 253.5L540.4 257.9L545.3 262.2L550.2 266.6L555.1 270.9L560.0 275.3" stroke="#dc2626" stroke-width="2.2"/>
<text x="62" y="44" text-anchor="end" fill="currentColor" stroke="none">15 dB</text>
<text x="62" y="104" text-anchor="end" fill="currentColor" stroke="none">0 dB</text>
<text x="62" y="164" text-anchor="end" fill="currentColor" stroke="none">−15 dB</text>
<text x="62" y="224" text-anchor="end" fill="currentColor" stroke="none">−30 dB</text>
<text x="62" y="284" text-anchor="end" fill="currentColor" stroke="none">−45 dB</text>
<text x="70" y="298" text-anchor="middle" fill="currentColor" stroke="none">1 kHz</text>
<text x="252" y="298" text-anchor="middle" fill="currentColor" stroke="none">10</text>
<text x="306" y="298" text-anchor="middle" fill="currentColor" stroke="none">20</text>
<text x="433" y="298" text-anchor="middle" fill="currentColor" stroke="none">100</text>
<text x="542" y="298" text-anchor="middle" fill="currentColor" stroke="none">400</text>
<text x="80" y="215" text-anchor="start" fill="#16a34a" stroke="none">4 Ω</text>
<text x="80" y="235" text-anchor="start" fill="#2563eb" stroke="none">8 Ω, as designed</text>
<text x="80" y="255" text-anchor="start" fill="#dc2626" stroke="none">No load</text>
<text x="70" y="26" text-anchor="start" fill="currentColor" stroke="none">Filter output</text>
</svg>
{{< /circuit >}}

### The Load Is Part of the Filter

| Load | Level at 20 kHz |
|------|-----------------|
| 4 Ω | −4.1 dB |
| 8 Ω | −0.3 dB |
| 16 Ω | +1.6 dB |
| None | +2.5 dB, and a very large peak near 40 kHz |

[Understanding the Load]({{< relref "understanding-the-load" >}}) showed that no loudspeaker is 8 Ω at 20 kHz. If feedback is taken *before* the filter, the treble therefore depends on the loudspeaker. Taking it *after* the filter corrects the response, and lowers the output impedance as well.

The unloaded peak is a practical warning. A Class D amplifier driven hard at high frequency with nothing connected can ring enough to damage its own output. Many include a resistor and capacitor across the output to tame it.

The inductor is also an audio component. Its core saturates if the current is too high, its inductance falls, and the current rises faster still. It must be rated for the peak load current plus the ripple.

### Try It: Magnify the Switching

Audio and switching differ in speed by hundreds of times, so no single graph can show both. The upper graph is one cycle of audio. The green frame marks the place that is magnified below it. The magnifier plays two switching cycles in slow motion, and then moves on.

{{< lab name="class-d" models="switching" caption="Calculated live, for the running example without feedback. The magnifier runs hundreds of thousands of times slower than the amplifier." >}}
**Included:** every switching edge, the dead time after it, the filter's exact response, and rails that can be pumped. The heat comes from the formula in [Class D]({{< relref "class-d#where-the-losses-go" >}}).

**Left out:**

- **Feedback.** This is the raw stage. A finished amplifier has far less distortion.
- **What happens if the switches overlap.** With no dead time the lab looks perfect. A real stage would short its rails and be destroyed.
- **The resistance and capacitance of the switches, and the time they take.** Edges are instant.
- **A real loudspeaker.** The load is a resistor.

**Assumed:** the clock is fixed, and the supply can charge a rail but never discharge it. The 2 W of fixed loss does not change with the switching frequency. In a real stage it would.
{{< /lab >}}

1. **[Look at silence](#lab=class-d&preset=quiet).** The node still swings the full 90 V, high for 50% of the time. The current sways in and out of the inductor, and its average is zero. The filter leaves 0.41 V of switching.
2. **[Play a tone](#lab=class-d&preset=tone).** Watch *high for* in the magnifier. It climbs to about 71% near the top of the wave, and falls to 29% near the bottom. The audio is in that number and nowhere else.
3. **[Use very few pulses](#lab=class-d&preset=coarse).** At 20 kHz audio and 200 kHz switching, ten pulses must describe a whole cycle, and they can be counted. The output is visibly rough. Now [switch at 800 kHz](#lab=class-d&preset=coarse&fsw=800). It is smooth, but the heat rises from 3.4 W to 6 W.
4. **[Change the loudspeaker at 20 kHz](#lab=class-d&f0=20000&dead=0&load=4).** Into 4 Ω the treble is 4 dB too low. Into [16 Ω](#lab=class-d&f0=20000&dead=0&load=16) it is 1.6 dB too high. The filter suits one load only.
5. **[Compare the heat](#lab=class-d&preset=tone&peak=40).** At full power this stage makes 5.3 W, and an ideal Class B stage makes 43 W.

**The lesson:** the pulses carry the audio in their width, and the filter turns width back into voltage.

*The same lab continues in [Class D Subsystems]({{< relref "class-d-subsystems#try-it-dead-time-and-pumping" >}}), with the faults.*

## Feedback

Feedback has much to correct here: supply sag, dead time, and the filter. It also has less time in which to do it:

- **The filter shifts phase** by up to 180° above its corner. A loop closed around it must allow for that.
- **The modulator adds delay**, because a new pulse width can only take effect at the next edge.
- **The loop bandwidth is capped** at a fraction of the switching frequency. Beyond that, the ripple itself disturbs the comparator.

Early designs often left the filter outside the loop. Good modern ones enclose it and use loops of higher order that hold a large loop gain across the whole audio band. Low distortion in Class D comes mainly from this, not from perfect switching.

*Continues in [Class D Subsystems]({{< relref "class-d-subsystems" >}}) and [Negative Feedback]({{< relref "negative-feedback" >}}).*

## The Layout Is the Circuit

A node that moves 90 V in 20 ns changes at 4,500 V/µs, about 900 times faster than the running example's audio output ever does. At that speed, a centimeter of trace matters.

The current that jumps between the two switches flows in a loop through the nearest supply capacitor. Any inductance in the loop causes ringing beyond the rails, which stresses the MOSFETs and radiates interference. Loudspeaker cables are good antennas for whatever the filter lets through.

The rule is to keep that loop as small as possible and the switching node compact. In a linear amplifier a poor layout costs performance. Here it can cost the output stage.

*Continues in [PCB Design]({{< relref "pcb-design" >}}) and [Electromagnetic Compatibility]({{< relref "electromagnetic-compatibility" >}}).*

## Measuring and Repairing One

None of the three case studies is Class D, so this section is general.

> **Hazard:** In a full-bridge amplifier **both** loudspeaker terminals are driven. Connecting the ground clip of a mains-powered oscilloscope to either one shorts half of the output stage to earth. Use two probes and subtract, or a differential probe.

> **Hazard:** Many Class D amplifiers have a switch-mode supply. Its primary side is connected directly to the mains, and its capacitor may hold over 300 V after unplugging. A discharged output rail does not show that the primary is safe.

Three habits from linear amplifiers need changing:

- **Filter before measuring** — the 0.4 V of residue can overload an analyzer or be mistaken for noise. A 20 kHz low-pass measurement filter is standard practice.
- **Load it** — the output filter is designed to work with a load.
- **Do not judge by temperature** — a cool heatsink says little, since the healthy state is nearly cold.

| Symptom | Likely cause, and why | What to measure |
|---------|-----------------------|-----------------|
| Dead, and the supply shuts down or a fuse blows | A shorted output MOSFET, often taking the gate driver with it | With power off and capacitors discharged: resistance from the switching node to each rail |
| Clicks on and off repeatedly | Protection tripping and retrying: a short, DC at the output, or a weak supply | Supply rail during a retry; loudspeaker and cable resistance |
| Hot at idle | Wrong dead time, slow gate drive, or a failing gate resistor | Gate and switching-node waveforms, with a short ground lead |
| Whistle or tones that change with the signal | Two switching frequencies beating together, or supply noise | Output spectrum; the clock frequency of each channel and of the supply |
| Treble wrong with one loudspeaker only | Filter interacting with the load | Response into 4 Ω and 8 Ω dummy loads |
| Radio interference nearby | A failed filter part, or a ringing switching node | Filter capacitor values; the switching-node edges |

Replace the gate driver together with a shorted MOSFET unless it can be shown to be good. A damaged driver can destroy the new part on the first pulse.

## What It Costs

Class D exchanges heat for speed. The heatsink, the heavy transformer, and the bias adjustment go away, or shrink. In their place come fast layout, a filter that must carry the full output, interference that has to be contained, and a feedback loop with a short deadline.

It is also hard to repair at component level. Much of the circuit may be inside one chip, and its behavior depends on the board around it.

Where size, weight, or battery life matters, the exchange is clearly worth making. Where they do not, the older approach of keeping the output linear still has one more improvement available.

*Continues in [Class G and H]({{< relref "class-g-and-h" >}}).*

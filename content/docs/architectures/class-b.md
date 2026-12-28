---
title: "Class B"
weight: 20
---
{{< katex >}}{{< /katex >}}

# Class B

Two people saw a log with a two-handed saw, and each only pulls. Neither wastes effort during the other's stroke. The work goes smoothly as long as one starts at the exact moment the other stops.

Class B divides an output stage the same way. One device handles the positive half of the wave and the other the negative half, and each rests while its partner works. With no signal, neither draws any current. The heat problem of [Class A]({{< relref "class-a" >}}) nearly disappears, and the moment of handover becomes the problem instead.

The conditions are the same as in the other chapters of this part: 100 W into 8 Ω from ±45 V rails. Values are calculated from idealized devices unless marked *published*. None are measurements. The script is in `tools/architectures/`.

## The Complementary Pair

{{< circuit caption="A simplified Class B output stage. The bases are joined, so at most one device is on at a time." >}}
<svg viewBox="0 0 470 330" width="470" role="img" aria-label="Class B output stage: an NPN and a PNP emitter follower with their bases joined directly" fill="none" stroke="currentColor" stroke-width="1.6" font-family="Helvetica,Arial,sans-serif" font-size="13">
  <path d="M216 50h44"/><text x="238" y="42" text-anchor="middle" fill="currentColor" stroke="none">+45 V</text>
  <path d="M238 50V70"/>
  <circle cx="230" cy="100" r="19"/><path d="M200 100H224M224 89V111M224 95L238 86V70M224 105L238 114V130"/><path d="M238 114l-8 -1l4 -6z" fill="currentColor"/>
  <path d="M238 130V190M238 160H350"/>
  <circle cx="238" cy="160" r="3" fill="currentColor" stroke="none"/>
  <path d="M350 160v20M350 220v20"/><rect x="342" y="180" width="16" height="40"/><path d="M338 240h24M343 245h14M347 250h6"/><text x="364" y="205" text-anchor="start" fill="currentColor" stroke="none">8 Ω</text>
  <circle cx="230" cy="220" r="19"/><path d="M200 220H224M224 209V231M224 215L238 206V190M224 225L238 234V250"/><path d="M225 214.5l8 -1l-4 -6z" fill="currentColor"/>
  <path d="M238 250V280"/>
  <path d="M216 280h44"/><text x="238" y="298" text-anchor="middle" fill="currentColor" stroke="none">−45 V</text>
  <path d="M200 100H170V220H200M110 160H170"/>
  <circle cx="170" cy="160" r="3" fill="currentColor" stroke="none"/>
  <text x="70" y="164" text-anchor="start" fill="currentColor" stroke="none">Input</text>
  <text x="262" y="104" text-anchor="start" fill="currentColor" stroke="none">Pushes: output above zero</text>
  <text x="262" y="272" text-anchor="start" fill="currentColor" stroke="none">Pulls: output below zero</text>
</svg>
{{< /circuit >}}

The upper transistor is NPN and the lower one PNP. They are mirror images, a **complementary pair**. Each is an emitter follower:

- **Input above zero** — the NPN conducts and pushes current from the positive rail into the load.
- **Input below zero** — the PNP conducts and pulls current out of the load into the negative rail.

{{< circuit caption="Calculated device currents for an ideal Class B stage at 100 W. Each device conducts for half the cycle, a conduction angle of 180°." >}}
<svg viewBox="0 0 600 275" width="600" role="img" aria-label="Class B device currents over one cycle: each device carries one half and is off for the other" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<text x="60" y="23" text-anchor="start" fill="currentColor" stroke="none" font-weight="bold">Class B, 100 W into 8 Ω</text>
<path d="M60 135H560M60 35H560M60 235H560" stroke-width="0.8" opacity="0.35"/>
<path d="M60.0 135.0L62.5 131.9L65.0 128.7L67.5 125.6L70.0 122.5L72.5 119.4L75.0 116.3L77.5 113.2L80.0 110.1L82.5 107.1L85.0 104.1L87.5 101.1L90.0 98.2L92.5 95.3L95.0 92.4L97.5 89.6L100.0 86.8L102.5 84.1L105.0 81.4L107.5 78.8L110.0 76.2L112.5 73.7L115.0 71.3L117.5 68.9L120.0 66.5L122.5 64.3L125.0 62.1L127.5 60.0L130.0 57.9L132.5 56.0L135.0 54.1L137.5 52.3L140.0 50.6L142.5 48.9L145.0 47.4L147.5 45.9L150.0 44.5L152.5 43.2L155.0 42.0L157.5 40.9L160.0 39.9L162.5 39.0L165.0 38.1L167.5 37.4L170.0 36.8L172.5 36.2L175.0 35.8L177.5 35.4L180.0 35.2L182.5 35.0L185.0 35.0L187.5 35.0L190.0 35.2L192.5 35.4L195.0 35.8L197.5 36.2L200.0 36.8L202.5 37.4L205.0 38.1L207.5 39.0L210.0 39.9L212.5 40.9L215.0 42.0L217.5 43.2L220.0 44.5L222.5 45.9L225.0 47.4L227.5 48.9L230.0 50.6L232.5 52.3L235.0 54.1L237.5 56.0L240.0 57.9L242.5 60.0L245.0 62.1L247.5 64.3L250.0 66.5L252.5 68.9L255.0 71.3L257.5 73.7L260.0 76.2L262.5 78.8L265.0 81.4L267.5 84.1L270.0 86.8L272.5 89.6L275.0 92.4L277.5 95.3L280.0 98.2L282.5 101.1L285.0 104.1L287.5 107.1L290.0 110.1L292.5 113.2L295.0 116.3L297.5 119.4L300.0 122.5L302.5 125.6L305.0 128.7L307.5 131.9L310.0 135.0L312.5 135.0L315.0 135.0L317.5 135.0L320.0 135.0L322.5 135.0L325.0 135.0L327.5 135.0L330.0 135.0L332.5 135.0L335.0 135.0L337.5 135.0L340.0 135.0L342.5 135.0L345.0 135.0L347.5 135.0L350.0 135.0L352.5 135.0L355.0 135.0L357.5 135.0L360.0 135.0L362.5 135.0L365.0 135.0L367.5 135.0L370.0 135.0L372.5 135.0L375.0 135.0L377.5 135.0L380.0 135.0L382.5 135.0L385.0 135.0L387.5 135.0L390.0 135.0L392.5 135.0L395.0 135.0L397.5 135.0L400.0 135.0L402.5 135.0L405.0 135.0L407.5 135.0L410.0 135.0L412.5 135.0L415.0 135.0L417.5 135.0L420.0 135.0L422.5 135.0L425.0 135.0L427.5 135.0L430.0 135.0L432.5 135.0L435.0 135.0L437.5 135.0L440.0 135.0L442.5 135.0L445.0 135.0L447.5 135.0L450.0 135.0L452.5 135.0L455.0 135.0L457.5 135.0L460.0 135.0L462.5 135.0L465.0 135.0L467.5 135.0L470.0 135.0L472.5 135.0L475.0 135.0L477.5 135.0L480.0 135.0L482.5 135.0L485.0 135.0L487.5 135.0L490.0 135.0L492.5 135.0L495.0 135.0L497.5 135.0L500.0 135.0L502.5 135.0L505.0 135.0L507.5 135.0L510.0 135.0L512.5 135.0L515.0 135.0L517.5 135.0L520.0 135.0L522.5 135.0L525.0 135.0L527.5 135.0L530.0 135.0L532.5 135.0L535.0 135.0L537.5 135.0L540.0 135.0L542.5 135.0L545.0 135.0L547.5 135.0L550.0 135.0L552.5 135.0L555.0 135.0L557.5 135.0L560.0 135.0" stroke="#2563eb" stroke-width="2.2"/>
<path d="M60.0 135.0L62.5 135.0L65.0 135.0L67.5 135.0L70.0 135.0L72.5 135.0L75.0 135.0L77.5 135.0L80.0 135.0L82.5 135.0L85.0 135.0L87.5 135.0L90.0 135.0L92.5 135.0L95.0 135.0L97.5 135.0L100.0 135.0L102.5 135.0L105.0 135.0L107.5 135.0L110.0 135.0L112.5 135.0L115.0 135.0L117.5 135.0L120.0 135.0L122.5 135.0L125.0 135.0L127.5 135.0L130.0 135.0L132.5 135.0L135.0 135.0L137.5 135.0L140.0 135.0L142.5 135.0L145.0 135.0L147.5 135.0L150.0 135.0L152.5 135.0L155.0 135.0L157.5 135.0L160.0 135.0L162.5 135.0L165.0 135.0L167.5 135.0L170.0 135.0L172.5 135.0L175.0 135.0L177.5 135.0L180.0 135.0L182.5 135.0L185.0 135.0L187.5 135.0L190.0 135.0L192.5 135.0L195.0 135.0L197.5 135.0L200.0 135.0L202.5 135.0L205.0 135.0L207.5 135.0L210.0 135.0L212.5 135.0L215.0 135.0L217.5 135.0L220.0 135.0L222.5 135.0L225.0 135.0L227.5 135.0L230.0 135.0L232.5 135.0L235.0 135.0L237.5 135.0L240.0 135.0L242.5 135.0L245.0 135.0L247.5 135.0L250.0 135.0L252.5 135.0L255.0 135.0L257.5 135.0L260.0 135.0L262.5 135.0L265.0 135.0L267.5 135.0L270.0 135.0L272.5 135.0L275.0 135.0L277.5 135.0L280.0 135.0L282.5 135.0L285.0 135.0L287.5 135.0L290.0 135.0L292.5 135.0L295.0 135.0L297.5 135.0L300.0 135.0L302.5 135.0L305.0 135.0L307.5 135.0L310.0 135.0L312.5 138.1L315.0 141.3L317.5 144.4L320.0 147.5L322.5 150.6L325.0 153.7L327.5 156.8L330.0 159.9L332.5 162.9L335.0 165.9L337.5 168.9L340.0 171.8L342.5 174.7L345.0 177.6L347.5 180.4L350.0 183.2L352.5 185.9L355.0 188.6L357.5 191.2L360.0 193.8L362.5 196.3L365.0 198.7L367.5 201.1L370.0 203.5L372.5 205.7L375.0 207.9L377.5 210.0L380.0 212.1L382.5 214.0L385.0 215.9L387.5 217.7L390.0 219.4L392.5 221.1L395.0 222.6L397.5 224.1L400.0 225.5L402.5 226.8L405.0 228.0L407.5 229.1L410.0 230.1L412.5 231.0L415.0 231.9L417.5 232.6L420.0 233.2L422.5 233.8L425.0 234.2L427.5 234.6L430.0 234.8L432.5 235.0L435.0 235.0L437.5 235.0L440.0 234.8L442.5 234.6L445.0 234.2L447.5 233.8L450.0 233.2L452.5 232.6L455.0 231.9L457.5 231.0L460.0 230.1L462.5 229.1L465.0 228.0L467.5 226.8L470.0 225.5L472.5 224.1L475.0 222.6L477.5 221.1L480.0 219.4L482.5 217.7L485.0 215.9L487.5 214.0L490.0 212.1L492.5 210.0L495.0 207.9L497.5 205.7L500.0 203.5L502.5 201.1L505.0 198.7L507.5 196.3L510.0 193.8L512.5 191.2L515.0 188.6L517.5 185.9L520.0 183.2L522.5 180.4L525.0 177.6L527.5 174.7L530.0 171.8L532.5 168.9L535.0 165.9L537.5 162.9L540.0 159.9L542.5 156.8L545.0 153.7L547.5 150.6L550.0 147.5L552.5 144.4L555.0 141.3L557.5 138.1L560.0 135.0" stroke="#dc2626" stroke-width="2.2"/>
<text x="52" y="39" text-anchor="end" fill="currentColor" stroke="none">5 A</text>
<text x="52" y="139" text-anchor="end" fill="currentColor" stroke="none">0</text>
<text x="52" y="239" text-anchor="end" fill="currentColor" stroke="none">5 A</text>
<text x="560" y="23" text-anchor="end" fill="#64748b" stroke="none">No standing current</text>
<text x="60" y="260" text-anchor="start" fill="#2563eb" stroke="none">Upper device</text>
<text x="150" y="260" text-anchor="start" fill="#dc2626" stroke="none">Lower device (drawn downward)</text>
<text x="560" y="260" text-anchor="end" fill="currentColor" stroke="none">One cycle</text>
</svg>
{{< /circuit >}}

The two do not have to be NPN and PNP. Before good PNP power transistors were available, many amplifiers used two NPN devices, with extra circuitry to make one half behave like its opposite. That arrangement is called **quasi-complementary**. Its two halves do not match exactly, which adds some even-order distortion.

No transistor pair is a perfect mirror, in fact. PNP and NPN power devices sold as complements still differ somewhat in gain and speed.

## What It Saves

Each rail supplies current only while its device is conducting. For a sine wave, the average power taken from both rails is:

$$P_{supply} = \frac{2 \times V_{rail} \times V_{peak}}{\pi \times R_L}$$

and the efficiency works out to a simple ratio:

$$\eta = \frac{\pi}{4} \times \frac{V_{peak}}{V_{rail}}$$

If the output could reach the rail, that would be π/4, or **78.5%**. The running example reaches 40 V of 45 V, and gets 69.8%.

| Output power | From the supply | Heat, both devices | Efficiency |
|--------------|-----------------|--------------------|------------|
| 0 W | 0 W | 0 W | — |
| 1 W | 14 W | 13 W | 7% |
| 10 W | 45 W | 35 W | 22% |
| 25 W | 72 W | 47 W | 35% |
| 51 W | 103 W | **51 W** | 50% |
| 100 W | 143 W | 43 W | 70% |

Compare that with push-pull Class A, which gives off 225 W in silence and 125 W at full power.

{{< circuit caption="Calculated heat in an ideal Class B output stage. It peaks at about half of full power, not at full power." >}}
<svg viewBox="0 0 600 360" width="600" role="img" aria-label="Heat against output power: Class B" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M70 40V280M233 40V280M397 40V280M560 40V280M70 280H560M70 220H560M70 160H560M70 100H560M70 40H560" stroke-width="0.6" opacity="0.3"/>
<path d="M70.0 262.3L73.3 261.9L76.5 261.5L79.8 261.0L83.1 260.6L86.3 260.2L89.6 259.7L92.9 259.3L96.1 258.8L99.4 258.3L102.7 257.8L105.9 257.3L109.2 256.8L112.5 256.3L115.7 255.8L119.0 255.2L122.3 254.6L125.5 254.1L128.8 253.5L132.1 252.9L135.3 252.3L138.6 251.7L141.9 251.0L145.1 250.4L148.4 249.7L151.7 249.0L154.9 248.4L158.2 247.6L161.5 246.9L164.7 246.2L168.0 245.4L171.3 244.7L174.5 243.9L177.8 243.1L181.1 242.3L184.3 241.4L187.6 240.6L190.9 239.7L194.1 238.8L197.4 237.9L200.7 237.0L203.9 236.1L207.2 235.1L210.5 234.1L213.7 233.1L217.0 232.1L220.3 231.1L223.5 230.0L226.8 228.9L230.1 227.8L233.3 226.7L236.6 225.6L239.9 224.4L243.1 223.2L246.4 222.0L249.7 220.7L252.9 219.5L256.2 218.2L259.5 216.9L262.7 215.6L266.0 214.2L269.3 212.8L272.5 211.4L275.8 210.0L279.1 208.5L282.3 207.0L285.6 205.5L288.9 204.0L292.1 202.4L295.4 200.9L298.7 199.2L301.9 197.6L305.2 195.9L308.5 194.2L311.7 192.5L315.0 190.8L318.3 189.0L321.5 187.2L324.8 185.3L328.1 183.5L331.3 181.6L334.6 179.7L337.9 177.8L341.1 175.8L344.4 173.8L347.7 171.8L350.9 169.7L354.2 167.7L357.5 165.6L360.7 163.5L364.0 161.3L367.3 159.2L370.5 157.0L373.8 154.8L377.1 152.5L380.3 150.3L383.6 148.0L386.9 145.7L390.1 143.5L393.4 141.1L396.7 138.8L399.9 136.5L403.2 134.1L406.5 131.8L409.7 129.4L413.0 127.1L416.3 124.7L419.5 122.3L422.8 120.0L426.1 117.6L429.3 115.3L432.6 113.0L435.9 110.7L439.1 108.4L442.4 106.1L445.7 103.9L448.9 101.7L452.2 99.5L455.5 97.4L458.7 95.3L462.0 93.3L465.3 91.4L468.5 89.5L471.8 87.7L475.1 85.9L478.3 84.3L481.6 82.7L484.9 81.3L488.1 80.0L491.4 78.8L494.7 77.7L497.9 76.8L501.2 76.1L504.5 75.5L507.7 75.1L511.0 74.9L514.3 74.9L517.5 75.1L520.8 75.5L524.1 76.3L527.3 77.3L530.6 78.6L533.9 80.2L537.1 82.1L540.4 84.4L543.7 87.1L546.9 90.2L550.2 93.7L553.5 97.6L556.7 102.1L560.0 107.0" stroke="#2563eb" stroke-width="2.2"/>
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
<text x="70" y="345" text-anchor="start" fill="#2563eb" stroke="none">Class B</text>
</svg>
{{< /circuit >}}

### The Worst Case Is in the Middle

At low power there is little current. Near full power there is plenty of current but little voltage left across the devices. The most heat arises in between:

$$P_{heat(max)} = \frac{2 V_{rail}^2}{\pi^2 R_L} = 51 \text{ W}$$

This happens when the output peak is 2/π, about 64%, of the rail voltage. For the running example that is 28.6 V, or 51 W into the load.

Two consequences follow. A heatsink sized from the full-power figure is too small. And an amplifier tested at only full power has not been tested at its hottest.

The formula also contains the *square* of the rail voltage and the load resistance. Raising the rails by 10% adds 21% to the worst-case heat, and halving the load doubles it.

These figures assume a resistor. A real loudspeaker's phase angle makes them worse, as [Understanding the Load]({{< relref "understanding-the-load" >}}) shows.

## The Gap

The picture so far assumed that one device takes over at the instant the other stops. A silicon transistor does not cooperate. Its current is exponential in base-emitter voltage, and it carries almost nothing until that voltage nears 0.6 V.

With the bases joined, the input must rise about 0.6 V above the output before the NPN helps, and fall about 0.6 V below before the PNP does. Between those, neither device is working. The output is not connected to anything that controls it.

The result is **crossover distortion**: a flat step in the waveform each time it passes through zero.

### Why It Is Worse Than It Looks

The table models the stage in the figure, with 0.22 Ω in series with each emitter and no feedback:

| Demanded output | Peak voltage | Distortion, no bias |
|-----------------|--------------|---------------------|
| 100 W | 40 V | 1.0% |
| 10 W | 12.6 V | 3.0% |
| 1 W | 4 V | 9% |
| 100 mW | 1.26 V | 30% |
| 10 mW | 0.4 V | Almost no output at all |

The gap is a fixed size in volts, so it is a small part of a loud signal and all of a quiet one. An amplifier spends most of its time at the quiet end.

Its shape matters as well. A step has sharp corners, and sharp corners produce harmonics that stay strong to high orders. [Understanding Distortion]({{< relref "understanding-distortion" >}}) compares this signature with others.

### Why Feedback Alone Is Not the Answer

[Negative feedback]({{< relref "negative-feedback" >}}) reduces any error inside its loop, so it seems the natural cure. It helps, but it is weakest exactly here, for two reasons:

- **In the gap, the output stage has almost no gain** — feedback works by having gain to spare. While neither device conducts, the loop has lost most of it.
- **The gap has to be crossed in time** — the stage before must jump more than a volt to get from one device to the other. It can only move so fast. At 20 kHz the signal passes through zero quickly, and the jump arrives late.

Feedback therefore turns a wide gap into a narrow spike. The average distortion falls a great deal, but what is left is made of high harmonics, where the least loop gain remains to deal with it.

The better plan is to shrink the gap before feedback is asked to help.

*Class AB has a working model of this stage. It can [start with no bias]({{< relref "class-ab" >}}#lab=push-pull&preset=none&level=-1), and the gap closes as the bias slider moves. The next lab on that page plays [the sound of it]({{< relref "class-ab" >}}#lab=hear-it&preset=none).*

## Turning Off Takes Time

A second handover problem appears at high frequencies. A bipolar power transistor that has been conducting stores charge in its base, and does not stop at once when told to. If its partner starts first, both conduct together for a moment and current passes straight from rail to rail.

This is **cross-conduction**. It wastes power, heats the devices, and adds distortion that rises with frequency. It does not show at 1 kHz.

A typical sign is supply current that climbs when a high-frequency sine wave is raised in frequency at a constant output level. Drivers that can actively pull charge out of the output device's base make it smaller. This is one of the reasons the [driver stage]({{< relref "driver-stage" >}}) matters.

> **Hazard:** Sustained full-power tests at 20 kHz can destroy a healthy amplifier. Cross-conduction heats the output devices, and the output network's resistor may be sized only for music. Keep such tests brief, at reduced power, with the supply current monitored.

## Where Pure Class B Is Used

An unbiased stage is rare in hi-fi, but it appears where efficiency or simplicity matters more than low distortion: small intercoms, sirens, motor drives, and some op-amp boosters.

## Two Meanings of "Class B"

The name causes confusion, because two definitions are in use. Douglas Self's is based on *distortion*. What Self calls "my definition of Class-B" is the one bias voltage at which the two output devices overlap most smoothly, and so make the least crossover distortion. With more bias than that, the stage becomes Class AB (*published*).

This book's is based on *conduction angle*: **Class B has no useful standing current, and Class AB has some.**

| Bias, in the running example | This book | Self |
|------|-----------|------|
| None | Class B | Below Class B: underbiased |
| About 26 mV across each emitter resistor, 118 mA | Class AB, at its best setting | **Class B** |
| Much more, such as 500 mA | Class AB, with too much bias | **Class AB** |

So a stage that Self would call Class AB is one that this book would call *over*biased. Both books want the same setting. The bias table in [Class AB]({{< relref "class-ab" >}}) shows why: at 10 W and above, 500 mA gives more distortion than 118 mA. Only the names differ.

## When an Amplifier Becomes Class B by Accident

This is the practical reason to understand Class B. None of the three case studies is meant to run this way, but a faulty Class AB amplifier can.

> **Hazard:** Bias is measured with the amplifier live. A probe that slips between a transistor's base and collector can destroy the output stage at once. Attach clips with the power off, and read [Bring-Up and Troubleshooting]({{< relref "bring-up-and-troubleshooting" >}}) first.

| Symptom | Likely cause, and why | What to measure |
|---------|-----------------------|-----------------|
| Quiet passages sound rough, loud ones seem normal | Lost bias has opened the gap, and it matters most at low level | Idle voltage across the emitter resistors, against the service manual's value |
| A visible step at zero on the oscilloscope at low level | The same | THD at 100 mW or less, compared with 10 W. A figure that rises as the level falls points to crossover |
| Heatsink cold at idle after an hour | No standing current | The same idle voltage, then the bias circuit: its trimmer, transistor, and connections |
| One half of the wave missing | One output device, its driver, or an emitter resistor is open | With power off and capacitors discharged: junctions and emitter resistors, compared with the good channel |

A cold heatsink is not proof of a fault. Some designs idle at only a few tens of milliamps and stay barely warm. The service manual's figure decides.

## The Pressure It Creates

Class B trades 225 W of idle heat for none, and pays with a gap at the one voltage that every signal must cross.

The gap is about 1.2 V wide, half for each device. If something held the two bases 1.2 V apart, each device would already be on the edge of conducting, and the gap would close. That one change makes the amplifier most people own.

*Continues in [Class AB]({{< relref "class-ab" >}}).*

## Sources

- Douglas Self, *Audio Power Amplifier Design*, 6th edition, for the definitions of Class B and Class AB

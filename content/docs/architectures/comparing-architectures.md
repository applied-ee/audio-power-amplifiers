---
title: "Comparing Architectures"
weight: 70
---
{{< katex >}}{{< /katex >}}

# Comparing Architectures

Asking which amplifier class is best is like asking which vehicle is best. A van, a bicycle, and a train each win easily, once somebody says what has to be moved, how far, and who is paying.

This chapter puts the classes side by side, then judges them against stated requirements.

Every row describes **one channel** at the conditions used throughout this part: 100 W into an 8 Ω resistor from ±45 V rails. Values are calculated from idealized devices. None are measurements. The script is in `tools/architectures/`.

## Making It Fair

Three choices affect the results:

- **The same bias** — Classes AB, G, and H all use 118 mA of quiescent current here. The [Class G and H]({{< relref "class-g-and-h" >}}) chapter left bias out to show the effect of the rails alone, so some of its figures are slightly lower.
- **The output stage only** — supplies, drivers, and input stages are not counted. That flatters Class H the most, because the converter that makes its tracking rail has losses of its own.
- **Assumed parts for Class D** — its figures depend on the switches, frequency, and 2 W fixed loss chosen in the [Class D]({{< relref "class-d" >}}) chapter.

Class B is left out of the tables. Without bias its crossover distortion rules it out for this job, and its heat is almost the same as Class AB's above a few watts.

## Efficiency

The usual comparison quotes efficiency at full power. It is the least useful column here:

| | At 100 W | At 1 W |
|---|----------|--------|
| Class A, single-ended | 22% | 0.2% |
| Class A, push-pull | 44% | 0.4% |
| Class AB | 70% | 6% |
| Class G, two rails | 75% | 12% |
| Class H, tracking | 86% | 27% |
| Class D | 95% | 31% |

At full power, Class G looks barely better than Class AB. At 1 W, it is twice as efficient. Amplifiers spend most of their time near the second column.

Nothing is efficient at 1 W. For Class D, the fixed 2 W dominates there. At low level, **the heat in watts says more than the percentage.**

{{< circuit caption="Calculated heat in one channel's output stage. Both scales are logarithmic, so each main vertical step is roughly a factor of three." >}}
<svg viewBox="0 0 600 355" width="600" role="img" aria-label="Heat against output power for six output stages on a logarithmic scale: Class A highest and flat, Class D lowest, the others between and rising with power" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M70 40V300M162 40V300M255 40V300M348 40V300M440 40V300M70 300H440M70 254H440M70 204H440M70 158H440M70 107H440M70 61H440" stroke-width="0.6" opacity="0.3"/>
<path d="M70.0 44.4L73.7 44.4L77.4 44.4L81.1 44.4L84.8 44.4L88.5 44.4L92.2 44.4L95.9 44.4L99.6 44.4L103.3 44.4L107.0 44.4L110.7 44.4L114.4 44.4L118.1 44.4L121.8 44.4L125.5 44.4L129.2 44.4L132.9 44.4L136.6 44.4L140.3 44.4L144.0 44.4L147.7 44.4L151.4 44.4L155.1 44.4L158.8 44.4L162.5 44.4L166.2 44.4L169.9 44.4L173.6 44.4L177.3 44.4L181.0 44.4L184.7 44.4L188.4 44.4L192.1 44.4L195.8 44.4L199.5 44.4L203.2 44.4L206.9 44.4L210.6 44.4L214.3 44.4L218.0 44.4L221.7 44.4L225.4 44.5L229.1 44.5L232.8 44.5L236.5 44.5L240.2 44.5L243.9 44.5L247.6 44.5L251.3 44.5L255.0 44.5L258.7 44.5L262.4 44.5L266.1 44.5L269.8 44.5L273.5 44.6L277.2 44.6L280.9 44.6L284.6 44.6L288.3 44.6L292.0 44.6L295.7 44.7L299.4 44.7L303.1 44.7L306.8 44.7L310.5 44.8L314.2 44.8L317.9 44.9L321.6 44.9L325.3 44.9L329.0 45.0L332.7 45.1L336.4 45.1L340.1 45.2L343.8 45.3L347.5 45.3L351.2 45.4L354.9 45.5L358.6 45.7L362.3 45.8L366.0 45.9L369.7 46.1L373.4 46.2L377.1 46.4L380.8 46.6L384.5 46.8L388.2 47.1L391.9 47.3L395.6 47.6L399.3 47.9L403.0 48.3L406.7 48.7L410.4 49.1L414.1 49.6L417.8 50.1L421.5 50.7L425.2 51.4L428.9 52.1L432.6 53.0L436.3 53.9L440.0 54.9" stroke="#dc2626" stroke-width="2.2"/>
<text x="448" y="59" text-anchor="start" fill="#dc2626" stroke="none">Class A, single-ended</text>
<path d="M70.0 73.4L73.7 73.4L77.4 73.4L81.1 73.4L84.8 73.4L88.5 73.4L92.2 73.4L95.9 73.4L99.6 73.4L103.3 73.4L107.0 73.4L110.7 73.4L114.4 73.4L118.1 73.4L121.8 73.4L125.5 73.4L129.2 73.4L132.9 73.4L136.6 73.4L140.3 73.4L144.0 73.4L147.7 73.4L151.4 73.4L155.1 73.4L158.8 73.4L162.5 73.4L166.2 73.4L169.9 73.4L173.6 73.4L177.3 73.4L181.0 73.4L184.7 73.4L188.4 73.4L192.1 73.4L195.8 73.4L199.5 73.5L203.2 73.5L206.9 73.5L210.6 73.5L214.3 73.5L218.0 73.5L221.7 73.5L225.4 73.5L229.1 73.5L232.8 73.5L236.5 73.5L240.2 73.5L243.9 73.5L247.6 73.6L251.3 73.6L255.0 73.6L258.7 73.6L262.4 73.6L266.1 73.7L269.8 73.7L273.5 73.7L277.2 73.7L280.9 73.8L284.6 73.8L288.3 73.8L292.0 73.9L295.7 73.9L299.4 74.0L303.1 74.0L306.8 74.1L310.5 74.2L314.2 74.2L317.9 74.3L321.6 74.4L325.3 74.5L329.0 74.6L332.7 74.7L336.4 74.8L340.1 75.0L343.8 75.1L347.5 75.3L351.2 75.5L354.9 75.7L358.6 75.9L362.3 76.2L366.0 76.5L369.7 76.8L373.4 77.1L377.1 77.5L380.8 77.9L384.5 78.4L388.2 78.9L391.9 79.4L395.6 80.1L399.3 80.8L403.0 81.6L406.7 82.4L410.4 83.4L414.1 84.5L417.8 85.8L421.5 87.2L425.2 88.8L428.9 90.6L432.6 92.7L436.3 95.2L440.0 98.0" stroke="#ea580c" stroke-width="2.2"/>
<text x="448" y="102" text-anchor="start" fill="#ea580c" stroke="none">Class A, push-pull</text>
<path d="M70.0 201.1L73.7 201.1L77.4 201.1L81.1 201.1L84.8 201.0L88.5 201.0L92.2 201.0L95.9 201.0L99.6 200.9L103.3 200.9L107.0 200.8L110.7 200.8L114.4 200.7L118.1 200.7L121.8 200.6L125.5 200.5L129.2 200.5L132.9 200.4L136.6 200.3L140.3 200.2L144.0 200.1L147.7 200.0L151.4 199.8L155.1 199.7L158.8 199.5L162.5 199.4L166.2 199.2L169.9 199.0L173.6 198.7L177.3 198.5L181.0 198.2L184.7 197.9L188.4 197.6L192.1 197.2L195.8 196.8L199.5 196.4L203.2 196.0L206.9 195.5L210.6 194.9L214.3 194.3L218.0 193.7L221.7 193.0L225.4 192.3L229.1 191.5L232.8 190.7L236.5 189.8L240.2 188.8L243.9 187.9L247.6 186.8L251.3 185.7L255.0 184.6L258.7 183.4L262.4 182.2L266.1 180.9L269.8 179.6L273.5 178.3L277.2 176.9L280.9 175.6L284.6 174.2L288.3 172.8L292.0 171.3L295.7 169.9L299.4 168.4L303.1 167.0L306.8 165.5L310.5 164.1L314.2 162.6L317.9 161.2L321.6 159.8L325.3 158.3L329.0 156.9L332.7 155.5L336.4 154.1L340.1 152.7L343.8 151.4L347.5 150.1L351.2 148.8L354.9 147.5L358.6 146.2L362.3 145.0L366.0 143.9L369.7 142.8L373.4 141.7L377.1 140.7L380.8 139.7L384.5 138.8L388.2 138.0L391.9 137.2L395.6 136.6L399.3 136.0L403.0 135.6L406.7 135.2L410.4 135.0L414.1 135.0L417.8 135.2L421.5 135.5L425.2 136.1L428.9 137.0L432.6 138.3L436.3 140.0L440.0 142.2" stroke="#2563eb" stroke-width="2.2"/>
<text x="448" y="146" text-anchor="start" fill="#2563eb" stroke="none">Class AB</text>
<path d="M70.0 230.2L73.7 230.2L77.4 230.1L81.1 230.1L84.8 230.1L88.5 230.1L92.2 230.1L95.9 230.0L99.6 230.0L103.3 230.0L107.0 229.9L110.7 229.9L114.4 229.8L118.1 229.8L121.8 229.8L125.5 229.7L129.2 229.6L132.9 229.6L136.6 229.5L140.3 229.4L144.0 229.3L147.7 229.2L151.4 229.1L155.1 229.0L158.8 228.9L162.5 228.7L166.2 228.6L169.9 228.4L173.6 228.2L177.3 228.0L181.0 227.8L184.7 227.6L188.4 227.3L192.1 227.0L195.8 226.7L199.5 226.3L203.2 225.9L206.9 225.5L210.6 225.1L214.3 224.6L218.0 224.0L221.7 223.5L225.4 222.9L229.1 222.2L232.8 221.5L236.5 220.7L240.2 219.9L243.9 219.1L247.6 218.2L251.3 217.3L255.0 216.3L258.7 215.3L262.4 214.3L266.1 213.2L269.8 212.2L273.5 211.1L277.2 210.0L280.9 208.8L284.6 207.7L288.3 206.6L292.0 205.5L295.7 204.4L299.4 203.3L303.1 202.2L306.8 201.1L310.5 200.1L314.2 199.1L317.9 198.2L321.6 197.2L325.3 196.4L329.0 195.6L332.7 194.8L336.4 194.2L340.1 193.6L343.8 193.1L347.5 192.7L351.2 192.4L354.9 192.2L358.6 192.3L362.3 192.5L366.0 192.9L369.7 193.5L373.4 194.4L377.1 195.7L380.8 197.4L384.5 191.2L388.2 171.3L391.9 164.2L395.6 159.6L399.3 156.2L403.0 153.6L406.7 151.5L410.4 150.0L414.1 148.8L417.8 148.0L421.5 147.6L425.2 147.7L428.9 148.1L432.6 149.1L436.3 150.5L440.0 152.7" stroke="#9333ea" stroke-width="2.2"/>
<text x="448" y="162" text-anchor="start" fill="#9333ea" stroke="none">Class G</text>
<path d="M70.0 264.2L73.7 264.2L77.4 264.2L81.1 264.2L84.8 264.2L88.5 264.2L92.2 264.1L95.9 264.1L99.6 264.1L103.3 264.1L107.0 264.1L110.7 264.1L114.4 264.1L118.1 264.1L121.8 264.0L125.5 264.0L129.2 264.0L132.9 264.0L136.6 263.9L140.3 263.9L144.0 263.9L147.7 263.8L151.4 263.8L155.1 263.7L158.8 263.7L162.5 263.6L166.2 263.6L169.9 263.5L173.6 263.4L177.3 263.3L181.0 263.2L184.7 263.1L188.4 263.0L192.1 262.9L195.8 262.7L199.5 262.6L203.2 262.4L206.9 262.2L210.6 262.0L214.3 261.8L218.0 261.5L221.7 261.2L225.4 260.9L229.1 260.6L232.8 260.3L236.5 259.9L240.2 259.6L243.9 259.2L247.6 258.8L251.3 258.4L255.0 258.0L258.7 257.6L262.4 257.2L266.1 256.9L269.8 256.6L273.5 256.3L277.2 255.7L280.9 255.0L284.6 254.1L288.3 253.1L292.0 252.1L295.7 250.9L299.4 249.7L303.1 248.5L306.8 247.2L310.5 245.8L314.2 244.4L317.9 242.9L321.6 241.4L325.3 239.9L329.0 238.3L332.7 236.7L336.4 235.1L340.1 233.4L343.8 231.7L347.5 230.0L351.2 228.3L354.9 226.6L358.6 224.8L362.3 223.0L366.0 221.3L369.7 219.5L373.4 217.6L377.1 215.8L380.8 214.0L384.5 212.2L388.2 210.3L391.9 208.5L395.6 206.6L399.3 204.8L403.0 202.9L406.7 201.0L410.4 199.1L414.1 197.3L417.8 195.4L421.5 193.5L425.2 191.6L428.9 189.7L432.6 187.8L436.3 185.9L440.0 184.0" stroke="#16a34a" stroke-width="2.2"/>
<text x="448" y="188" text-anchor="start" fill="#16a34a" stroke="none">Class H</text>
<path d="M70.0 270.5L73.7 270.5L77.4 270.5L81.1 270.5L84.8 270.4L88.5 270.4L92.2 270.4L95.9 270.3L99.6 270.3L103.3 270.3L107.0 270.2L110.7 270.2L114.4 270.2L118.1 270.1L121.8 270.1L125.5 270.0L129.2 270.0L132.9 270.0L136.6 269.9L140.3 269.9L144.0 269.8L147.7 269.7L151.4 269.7L155.1 269.6L158.8 269.6L162.5 269.5L166.2 269.4L169.9 269.3L173.6 269.3L177.3 269.2L181.0 269.1L184.7 269.0L188.4 268.9L192.1 268.8L195.8 268.7L199.5 268.6L203.2 268.5L206.9 268.4L210.6 268.3L214.3 268.1L218.0 268.0L221.7 267.9L225.4 267.7L229.1 267.6L232.8 267.4L236.5 267.2L240.2 267.1L243.9 266.9L247.6 266.7L251.3 266.5L255.0 266.3L258.7 266.1L262.4 265.8L266.1 265.6L269.8 265.3L273.5 265.1L277.2 264.8L280.9 264.5L284.6 264.2L288.3 263.9L292.0 263.6L295.7 263.2L299.4 262.9L303.1 262.5L306.8 262.1L310.5 261.7L314.2 261.3L317.9 260.8L321.6 260.4L325.3 259.9L329.0 259.4L332.7 258.9L336.4 258.3L340.1 257.8L343.8 257.2L347.5 256.6L351.2 255.9L354.9 255.2L358.6 254.5L362.3 253.8L366.0 253.1L369.7 252.3L373.4 251.5L377.1 250.6L380.8 249.7L384.5 248.8L388.2 247.8L391.9 246.9L395.6 245.8L399.3 244.8L403.0 243.7L406.7 242.5L410.4 241.3L414.1 240.1L417.8 238.8L421.5 237.5L425.2 236.2L428.9 234.8L432.6 233.3L436.3 231.8L440.0 230.3" stroke="#64748b" stroke-width="2.2"/>
<text x="448" y="234" text-anchor="start" fill="#64748b" stroke="none">Class D</text>
<text x="62" y="304" text-anchor="end" fill="currentColor" stroke="none">1 W</text>
<text x="62" y="258" text-anchor="end" fill="currentColor" stroke="none">3 W</text>
<text x="62" y="208" text-anchor="end" fill="currentColor" stroke="none">10 W</text>
<text x="62" y="162" text-anchor="end" fill="currentColor" stroke="none">30 W</text>
<text x="62" y="111" text-anchor="end" fill="currentColor" stroke="none">100 W</text>
<text x="62" y="65" text-anchor="end" fill="currentColor" stroke="none">300 W</text>
<text x="70" y="318" text-anchor="middle" fill="currentColor" stroke="none">10 mW</text>
<text x="162" y="318" text-anchor="middle" fill="currentColor" stroke="none">0.1 W</text>
<text x="255" y="318" text-anchor="middle" fill="currentColor" stroke="none">1 W</text>
<text x="348" y="318" text-anchor="middle" fill="currentColor" stroke="none">10 W</text>
<text x="440" y="318" text-anchor="middle" fill="currentColor" stroke="none">100 W</text>
<text x="70" y="26" text-anchor="start" fill="currentColor" stroke="none">Heat in the output stage</text>
<text x="255" y="340" text-anchor="middle" fill="currentColor" stroke="none">Output power into 8 Ω, sine wave</text>
</svg>
{{< /circuit >}}

Three kinds of behavior appear:

- **Flat and high** — Class A. The heat is set by the design, not by the music.
- **Rising with level** — Classes AB, G, and H, above their idle heat.
- **Nearly flat and low** — Class D, where fixed losses dominate until the output is large.

## Heat and Size

Two different questions decide the heatsink and the running temperature. The first is the worst case, and the second is ordinary use. For the second, the table uses the random, music-like signal from the Class G and H chapter, at an average of 1.25 W:

| | Idle | Music, 1.25 W average | Worst steady sine wave | Heatsink for the worst case |
|---|------|-----------------------|------------------------|-----------------------------|
| Class A, single-ended | 450 W | 449 W | 450 W, at idle | 0.09 °C/W |
| Class A, push-pull | 225 W | 224 W | 225 W, at idle | 0.18 °C/W |
| Class AB | 11 W | 16 W | 52 W, at about 51 W out | 0.8 °C/W |
| Class G | 5 W | 8 W | 38 W, at about 68 W out | 1.0 °C/W |
| Class H | 2 W | 3 W | 16 W, at 100 W out | 2.5 °C/W |
| Class D | 2 W | 2 W | 5 W, at 100 W out | 7.6 °C/W |

The last column allows the heatsink to run 40 °C above the room. A *smaller* number means a *larger* heatsink. Class A needs one that is more than four times as effective as Class AB's.

The figures assume a resistor. As [Understanding the Load]({{< relref "understanding-the-load" >}}) shows, a real loudspeaker's phase angle can raise the heat of Classes AB, G, and H well beyond these values. Class A is already at its maximum when idle. Class D is affected much less, because returned energy mostly goes back to the supply.

Heat also has a running cost. For two channels playing at that level three hours a day, the output stages alone would use about 490 kWh a year in push-pull Class A, 38 kWh in Class AB, and 8 kWh in Class D.

*Continues in [Thermal Engineering]({{< relref "thermal-engineering" >}}).*

## Distortion

This is where rankings do the most harm. Each class makes its errors by a different mechanism, at a different level:

| | Main error of the output stage | Where it is worst |
|---|--------------------------------|-------------------|
| Class A | Smooth curvature | Near full output |
| Class AB | Crossover: gain changes as the devices hand over | Low to middle levels; rises sharply if underbiased |
| Class G | Class AB's, plus a disturbance when the rail switches | Around the changeover level |
| Class H | Class AB's, plus whatever the moving rail lets through | Fast signals, if the rail falls behind |
| Class D | Dead time, supply variation, and the filter | Above the level where ripple current stops hiding dead time |

Two of these can be compared with the same model, without feedback:

| Output stage | 10 mW | 1 W | 10 W | 100 W |
|--------------|-------|-----|------|-------|
| Class A, push-pull | Below 0.001% | Below 0.001% | Below 0.001% | 0.01% |
| Class AB, 118 mA | 0.001% | 0.06% | 0.02% | 0.03% |

Class A's output stage is clearly better, as expected. Real devices would narrow the gap, because their gain falls at high current and the two halves never match perfectly. This model leaves both out.

But an output stage is not an amplifier. [Negative feedback]({{< relref "negative-feedback" >}}) divides these errors, and the input and voltage amplification stages add their own. **How well the whole loop is designed can matter more than the letter.** A careful Class AB or Class D amplifier can measure better than a careless Class A one.

A useful comparison between real amplifiers therefore needs distortion *against level and frequency*, not one number at full power.

## Complexity and Cost

Prices change, so this table compares where the money and effort go:

| | Added parts | Largest cost | Hardest thing to get right |
|---|-------------|--------------|----------------------------|
| Class A | Few | Heatsinks, transformer, enclosure | Removing the heat |
| Class AB | Bias circuit | Heatsinks and transformer | Bias that tracks temperature |
| Class G | Second supply, switches, diodes, comparators | More of every supply part | A clean changeover |
| Class H | A fast tracking converter | The converter | Keeping the rail ahead of the signal |
| Class D | Modulator, gate drivers, filter | Filter inductors and board design | Layout, timing, and interference |

Class A is the simplest circuit and one of the most expensive to build at this power. Class D is the reverse: complex inside, but with little metal. Integrated circuits hide much of its complexity, which is why it is cheap in large quantities.

For a one-off project, the balance is different again. A Class AB error usually shows up slowly enough to be seen on a meter. A Class D layout error may need a new board.

## Living With It

| | Repair and access | Aging |
|---|-------------------|-------|
| Class A | Simple circuit, usually discrete | Constant heat dries out capacitors near the heatsinks |
| Class AB | Best documented; parts often have substitutes | Bias trimmers, thermal compound, reservoir capacitors |
| Class G | More places to look; can fail while still playing | As Class AB, with more supplies |
| Class H | Two amplifiers' worth of theory | Depends mostly on the converter |
| Class D | Often repaired by replacing a module | Filter and supply capacitors; chips that go out of production |

### Reading an Unknown Amplifier

The class is also a clue on the bench, because it sets what "normal" looks like:

| Observation | Suggests |
|-------------|----------|
| Very hot at idle, by design, with large heatsinks | Class A |
| One pair of large reservoir capacitors, warm heatsinks, emitter resistors, a bias trimmer | Class AB |
| Two or more pairs of rails, with diodes and extra power transistors | Class G |
| Large inductors beside the speaker terminals, small heatsinks | Class D |

A stage that is hot at idle is a fault in a Class AB amplifier and correct in a Class A one. **Identify the class before judging the temperature.**

> **Hazard:** Several rails means several sets of reservoir capacitors, and each has to be discharged and measured separately. Read [Electrical Safety]({{< relref "electrical-safety" >}}) before opening any amplifier.

## Judged Against Requirements

| Requirement | Reasonable choice | Why |
|-------------|-------------------|-----|
| A few watts for headphones or very sensitive loudspeakers | Class A | At this power, the heat is affordable and the handover problem disappears |
| 50–100 W, one-off, to learn from and repair | Class AB | Well documented, measurable at every stage, moderate heat |
| Several hundred watts with a linear output | Class G | The rails are needed for peaks but rarely used |
| Battery-powered or portable | Class D | Every watt of heat is also a watt from the battery |
| Subwoofer or active loudspeaker in a closed box | Class D | Nowhere for heat to go; limited bandwidth also makes the filter's job easier |
| A bench where stray radio-frequency energy would disturb measurements | Class AB or A | No switching at the output |

These are starting points. A different budget, a particular loudspeaker, or a part already in the drawer can change any of them.

The three case studies show the same logic. At 75 and 80 W, the Marantz and Onkyo accept Class AB's heat. At 200 W, on rails of ±74 V, the Carver could not have done that at 10.5 kg.

### Where This Book Goes

Class AB is the central project. It is not the winner of every table, or of most of them. It is chosen because its problems, bias, heat, feedback, and protection, are the ones a repairer meets most often, and each can be seen with ordinary instruments.

A low-power Class A design comes first, since it removes the handover and leaves a simple circuit. Class D comes last, when layout and timing can be given full attention.

## What the Letters Leave Out

The class describes how the output devices conduct and what supplies them. It does not describe the input stage, the loop, the power supply, the protection, or the quality of the layout. Those decide much of what is measured, and most of what fails.

The classes answer one question: how much heat is acceptable in exchange for how much linearity. The rest of the amplifier is where that answer is made to work, and it is the subject of the next part.

*Continues in [Anatomy of a Power Amplifier]({{< relref "/docs/anatomy" >}}).*

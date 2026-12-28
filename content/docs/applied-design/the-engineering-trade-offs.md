---
title: "The Engineering Trade-offs"
weight: 90
---

# The Engineering Trade-offs

Packing for a journey is easy until the suitcase has to close. Every item is useful. The skill is in knowing what the journey is.

This book began with one sentence:

> Design an amplifier that accepts a 1 V RMS audio signal and delivers 100 W into an 8 Ω loudspeaker without significantly altering the waveform.

There are now three complete designs to hold against it. This chapter puts them in the same room, playing the same music. Then it asks what the sentence should have said.

> **Nothing here has been measured.** This chapter was planned around measured results, and none of the three amplifiers has been built. The figures are *simulated*, or *calculated* from simulated results, except where marked *published*. The script is in `tools/trade-offs/`. The section on [what a bench could overturn](#what-a-bench-could-overturn) says which conclusions are most at risk.

## The Three Answers

| One channel | Class A | Class AB | Class D |
|---|---------|----------|---------|
| Rated power, 8 Ω | 10 W | 100 W | 100 W |
| Meets the opening sentence | No, by 10 dB | Yes | Yes |
| Heat at idle | 41 W | 27 W | **2.6 W** |
| Heat at rated power | 31 W | 53 W | **7.3 W** |
| Distortion at rated power, 1 kHz | **0.0004%** | 0.002% | 0.011% |
| Noise | **11 µV** | 27 µV | About 200 µV (*published*, for the controller) |
| Output impedance, 1 kHz | **0.013 Ω** | **0.013 Ω** | 0.3 Ω |
| Heatsink | 0.5 °C/W | 0.5 °C/W | 5 °C/W |

The designs are in [Class A]({{< relref "designing-a-class-a-amplifier" >}}), [Class AB]({{< relref "designing-a-class-ab-amplifier" >}}), and [Class D]({{< relref "designing-a-class-d-amplifier" >}}).

No column wins every row. No column loses every row either. If one did, that design could be crossed out, and there would be nothing to trade.

{{< circuit caption="Each design placed by its heat at idle and its error at 1 W. Lower and further left is better. The error combines noise with distortion at high frequency." >}}
<svg viewBox="0 0 560 288" width="560" role="img" aria-label="The reference designs placed by idle heat and by error at one watt" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M70 51H510" opacity="0.2"/><text x="62" y="55" text-anchor="end" fill="currentColor" stroke="none">0.01%</text>
<path d="M70 127H510" opacity="0.2"/><text x="62" y="131" text-anchor="end" fill="currentColor" stroke="none">0.003%</text>
<path d="M70 196H510" opacity="0.2"/><text x="62" y="200" text-anchor="end" fill="currentColor" stroke="none">0.001%</text>
<path d="M104 40V240" opacity="0.15"/><text x="104" y="258" text-anchor="middle" fill="currentColor" stroke="none">2 W</text>
<path d="M210 40V240" opacity="0.15"/><text x="210" y="258" text-anchor="middle" fill="currentColor" stroke="none">5 W</text>
<path d="M291 40V240" opacity="0.15"/><text x="291" y="258" text-anchor="middle" fill="currentColor" stroke="none">10 W</text>
<path d="M372 40V240" opacity="0.15"/><text x="372" y="258" text-anchor="middle" fill="currentColor" stroke="none">20 W</text>
<path d="M479 40V240" opacity="0.15"/><text x="479" y="258" text-anchor="middle" fill="currentColor" stroke="none">50 W</text>
<circle cx="134" cy="66" r="7" fill="#2563eb" stroke="none"/>
<text x="146" y="58" text-anchor="start" fill="#2563eb" stroke="none">Class D, 100 W</text>
<circle cx="407" cy="126" r="7" fill="#dc2626" stroke="none"/>
<text x="419" y="118" text-anchor="start" fill="#dc2626" stroke="none">Class AB, 100 W</text>
<circle cx="456" cy="210" r="7" fill="#16a34a" stroke="none"/>
<text x="456" y="232" text-anchor="middle" fill="#16a34a" stroke="none">Class A, 10 W</text>
<circle cx="158" cy="78" r="7" fill="#64748b" stroke="none"/>
<text x="170" y="92" text-anchor="start" fill="#64748b" stroke="none">Class A circuit at 60 mA, 10 W</text>
<text x="70" y="22" text-anchor="start" fill="currentColor" stroke="none" font-weight="bold">Noise and distortion at 1 W</text>
<text x="290" y="278" text-anchor="middle" fill="currentColor" stroke="none">Heat at idle, one channel</text>
</svg>
{{< /circuit >}}

The distortion part was simulated at 20 kHz, except for Class D at 6.6 kHz, so the heights are a guide and not an exact ranking.

The gray point is the Class A circuit with its standing current turned down from 1 A to 60 mA. That makes it a small Class AB amplifier. It becomes important below.

## The Same Music in the Same Room

Full power is a test condition. This is nearer to use: random, music-like sound averaging **1.25 W**, with peaks 12 dB higher. From a loudspeaker giving 88 dB for 1 W at 1 m (*assumed*), that averages 89 dB, which is loud. Its highest peaks reach 12.6 V, just within the 10 W design's rating.

| Design | Heat, one channel | Two channels, 3 hours a day, for a year |
|--------|------|------|
| Class A, 10 W | 40 W | 87 kWh |
| Class AB, 100 W | 32 W | 70 kWh |
| Class A circuit at 60 mA, 10 W | 6.5 W | 14 kWh |
| Class D, 100 W | 3 W | 7 kWh |

*Calculated.* The Class AB formula agrees with the simulated heat within about 8%. Losses in the transformer and rectifier would add to every row.

Two things stand out:

- **The Class AB amplifier runs nearly as hot as the Class A one.** It is efficient compared with a 100 W Class A amplifier. Here, most of its heat comes from being *ready* for 100 W.
- **The small Class AB circuit is close to Class D.** It has no switching node and no output filter. It simply does less.

## Ask for Less Power First

The choice of class gets most of the attention. The choice of power often matters more.

| Power | Louder than 1 W by | Rails needed, about | Worst heat, ideal Class B | Heat, ideal Class A |
|-------|--------------------|---------------|---------------------------|---------------------|
| 1 W | 0 dB | ±11 V | 3 W | 6 W |
| 10 W | 10 dB | ±20 V | 10 W | 31 W |
| 20 W | 13 dB | ±25 V | 16 W | 56 W |
| 50 W | 17 dB | ±35 V | 32 W | 125 W |
| 100 W | 20 dB | ±47 V | 56 W | 235 W |
| 200 W | 23 dB | ±64 V | 102 W | 449 W |

*Calculated*, with 7 V allowed for losses in the output stage and supply.

From 50 to 100 W is **3 dB**, a modest change in loudness. It costs higher rails, about 75% more heat, and devices with a stronger [safe operating area]({{< relref "output-stage" >}}).

A loudspeaker that is 3 dB more sensitive gives the same benefit for no heat at all. **The loudspeaker is part of the amplifier's design**, even when somebody else chose it.

This does not make 100 W foolish. Music has peaks, some loudspeakers are insensitive, and some rooms are large. It means that the number should come from those facts, and not from habit.

## What Reaches the Loudspeaker

The three designs were tested into 8 Ω resistors. Into the model loudspeaker from [Understanding the Load]({{< relref "understanding-the-load" >}}), they differ in a way that a distortion figure never shows:

{{< circuit caption="Calculated, relative to 1 kHz, into the book's model loudspeaker. It is 9 Ω at 1 kHz and 5.6 Ω at 20 kHz." >}}
<svg viewBox="0 0 550 214" width="550" role="img" aria-label="Calculated level at the model loudspeaker for the three designs" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M60 42H520" opacity="0.2"/><text x="52" y="46" text-anchor="end" fill="currentColor" stroke="none">+1 dB</text>
<path d="M60 70H520" opacity="0.45"/><text x="52" y="74" text-anchor="end" fill="currentColor" stroke="none">0 dB</text>
<path d="M60 98H520" opacity="0.2"/><text x="52" y="102" text-anchor="end" fill="currentColor" stroke="none">−1 dB</text>
<path d="M60 126H520" opacity="0.2"/><text x="52" y="130" text-anchor="end" fill="currentColor" stroke="none">−2 dB</text>
<path d="M60 154H520" opacity="0.2"/><text x="52" y="158" text-anchor="end" fill="currentColor" stroke="none">−3 dB</text>
<path d="M60 182H520" opacity="0.2"/><text x="52" y="186" text-anchor="end" fill="currentColor" stroke="none">−4 dB</text>
<path d="M60 36V186" opacity="0.12"/><text x="60" y="204" text-anchor="middle" fill="currentColor" stroke="none">20 Hz</text>
<path d="M213 36V186" opacity="0.12"/><text x="213" y="204" text-anchor="middle" fill="currentColor" stroke="none">200</text>
<path d="M367 36V186" opacity="0.12"/><text x="367" y="204" text-anchor="middle" fill="currentColor" stroke="none">2 kHz</text>
<path d="M520 36V186" opacity="0.12"/><text x="520" y="204" text-anchor="middle" fill="currentColor" stroke="none">20 kHz</text>
<path d="M60.0 68.0L61.9 68.0L63.8 67.9L65.8 67.9L67.7 67.9L69.6 67.9L71.5 67.9L73.4 67.8L75.3 67.8L77.2 67.8L79.2 67.8L81.1 67.8L83.0 67.7L84.9 67.7L86.8 67.7L88.8 67.7L90.7 67.6L92.6 67.6L94.5 67.6L96.4 67.6L98.3 67.6L100.2 67.5L102.2 67.5L104.1 67.5L106.0 67.5L107.9 67.5L109.8 67.4L111.8 67.4L113.7 67.4L115.6 67.4L117.5 67.4L119.4 67.3L121.3 67.3L123.3 67.3L125.2 67.3L127.1 67.3L129.0 67.3L130.9 67.2L132.8 67.2L134.8 67.2L136.7 67.2L138.6 67.2L140.5 67.2L142.4 67.2L144.3 67.1L146.2 67.1L148.2 67.1L150.1 67.1L152.0 67.1L153.9 67.1L155.8 67.1L157.8 67.1L159.7 67.1L161.6 67.1L163.5 67.1L165.4 67.1L167.3 67.1L169.2 67.1L171.2 67.1L173.1 67.1L175.0 67.1L176.9 67.1L178.8 67.1L180.8 67.1L182.7 67.1L184.6 67.1L186.5 67.1L188.4 67.1L190.3 67.1L192.2 67.1L194.2 67.1L196.1 67.1L198.0 67.1L199.9 67.1L201.8 67.2L203.8 67.2L205.7 67.2L207.6 67.2L209.5 67.2L211.4 67.2L213.3 67.3L215.3 67.3L217.2 67.3L219.1 67.4L221.0 67.4L222.9 67.4L224.8 67.5L226.8 67.5L228.7 67.5L230.6 67.6L232.5 67.6L234.4 67.7L236.3 67.7L238.2 67.8L240.2 67.8L242.1 67.9L244.0 67.9L245.9 68.0L247.8 68.0L249.7 68.1L251.7 68.2L253.6 68.2L255.5 68.3L257.4 68.4L259.3 68.4L261.2 68.5L263.2 68.6L265.1 68.7L267.0 68.8L268.9 68.8L270.8 68.9L272.8 69.0L274.7 69.1L276.6 69.2L278.5 69.3L280.4 69.3L282.3 69.4L284.2 69.5L286.2 69.6L288.1 69.7L290.0 69.7L291.9 69.8L293.8 69.9L295.8 69.9L297.7 70.0L299.6 70.0L301.5 70.1L303.4 70.1L305.3 70.2L307.2 70.2L309.2 70.2L311.1 70.2L313.0 70.2L314.9 70.2L316.8 70.1L318.8 70.1L320.7 70.0L322.6 69.9L324.5 69.8L326.4 69.7L328.3 69.5L330.2 69.4L332.2 69.2L334.1 69.0L336.0 68.7L337.9 68.5L339.8 68.2L341.8 67.9L343.7 67.6L345.6 67.3L347.5 66.9L349.4 66.6L351.3 66.2L353.2 65.8L355.2 65.4L357.1 64.9L359.0 64.5L360.9 64.0L362.8 63.6L364.8 63.1L366.7 62.5L368.6 62.0L370.5 61.5L372.4 61.0L374.3 60.5L376.2 60.0L378.2 59.6L380.1 59.2L382.0 58.9L383.9 58.7L385.8 58.6L387.8 58.8L389.7 59.2L391.6 60.0L393.5 61.0L395.4 62.4L397.3 64.0L399.3 65.6L401.2 66.9L403.1 67.8L405.0 68.2L406.9 68.0L408.8 67.3L410.7 66.3L412.7 65.1L414.6 63.9L416.5 62.7L418.4 61.5L420.3 60.5L422.2 59.6L424.2 58.8L426.1 58.2L428.0 57.8L429.9 57.5L431.8 57.4L433.8 57.4L435.7 57.7L437.6 58.0L439.5 58.6L441.4 59.3L443.3 60.2L445.2 61.3L447.2 62.5L449.1 63.9L451.0 65.5L452.9 67.3L454.8 69.2L456.8 71.2L458.7 73.4L460.6 75.8L462.5 78.3L464.4 80.9L466.3 83.7L468.3 86.6L470.2 89.5L472.1 92.6L474.0 95.8L475.9 99.0L477.8 102.3L479.8 105.7L481.7 109.0L483.6 112.5L485.5 115.9L487.4 119.4L489.3 122.9L491.2 126.3L493.2 129.7L495.1 133.1L497.0 136.5L498.9 139.8L500.8 143.1L502.8 146.2L504.7 149.3L506.6 152.3L508.5 155.2L510.4 158.0L512.3 160.7L514.2 163.2L516.2 165.6L518.1 167.8L520.0 169.9" stroke="#2563eb" stroke-width="2.2"/>
<path d="M60.0 69.9L61.9 69.9L63.8 69.9L65.8 69.9L67.7 69.9L69.6 69.9L71.5 69.9L73.4 69.9L75.3 69.9L77.2 69.9L79.2 69.9L81.1 69.9L83.0 69.9L84.9 69.9L86.8 69.9L88.8 69.9L90.7 69.9L92.6 69.9L94.5 69.9L96.4 69.9L98.3 69.9L100.2 69.9L102.2 69.9L104.1 69.9L106.0 69.9L107.9 69.9L109.8 69.9L111.8 69.9L113.7 69.9L115.6 69.9L117.5 69.9L119.4 69.9L121.3 69.9L123.3 69.9L125.2 69.9L127.1 69.9L129.0 69.9L130.9 69.9L132.8 69.9L134.8 69.9L136.7 69.9L138.6 69.9L140.5 69.9L142.4 69.9L144.3 69.9L146.2 69.9L148.2 69.9L150.1 69.9L152.0 69.9L153.9 69.9L155.8 69.9L157.8 69.9L159.7 69.9L161.6 69.9L163.5 69.9L165.4 69.9L167.3 69.9L169.2 69.9L171.2 69.9L173.1 69.9L175.0 69.9L176.9 69.9L178.8 69.9L180.8 69.9L182.7 69.9L184.6 69.9L186.5 69.9L188.4 69.9L190.3 69.9L192.2 69.9L194.2 69.9L196.1 69.9L198.0 69.9L199.9 69.9L201.8 69.9L203.8 69.9L205.7 69.9L207.6 69.9L209.5 69.9L211.4 69.9L213.3 69.9L215.3 69.9L217.2 69.9L219.1 69.9L221.0 69.9L222.9 69.9L224.8 69.9L226.8 69.9L228.7 69.9L230.6 69.9L232.5 69.9L234.4 69.9L236.3 69.9L238.2 69.9L240.2 69.9L242.1 69.9L244.0 69.9L245.9 69.9L247.8 69.9L249.7 69.9L251.7 69.9L253.6 69.9L255.5 69.9L257.4 69.9L259.3 69.9L261.2 69.9L263.2 69.9L265.1 69.9L267.0 69.9L268.9 69.9L270.8 69.9L272.8 69.9L274.7 69.9L276.6 69.9L278.5 69.9L280.4 70.0L282.3 70.0L284.2 70.0L286.2 70.0L288.1 70.0L290.0 70.0L291.9 70.0L293.8 70.0L295.8 70.0L297.7 70.0L299.6 70.0L301.5 70.0L303.4 70.0L305.3 70.0L307.2 70.0L309.2 70.0L311.1 70.0L313.0 70.0L314.9 70.0L316.8 70.0L318.8 70.0L320.7 70.0L322.6 70.0L324.5 70.0L326.4 70.0L328.3 70.0L330.2 70.0L332.2 70.0L334.1 70.0L336.0 70.0L337.9 69.9L339.8 69.9L341.8 69.9L343.7 69.9L345.6 69.9L347.5 69.9L349.4 69.9L351.3 69.9L353.2 69.8L355.2 69.8L357.1 69.8L359.0 69.8L360.9 69.8L362.8 69.7L364.8 69.7L366.7 69.7L368.6 69.7L370.5 69.7L372.4 69.6L374.3 69.6L376.2 69.6L378.2 69.6L380.1 69.5L382.0 69.5L383.9 69.5L385.8 69.5L387.8 69.5L389.7 69.5L391.6 69.5L393.5 69.6L395.4 69.6L397.3 69.7L399.3 69.7L401.2 69.8L403.1 69.9L405.0 69.9L406.9 69.9L408.8 69.9L410.7 69.8L412.7 69.8L414.6 69.7L416.5 69.7L418.4 69.6L420.3 69.6L422.2 69.5L424.2 69.5L426.1 69.5L428.0 69.4L429.9 69.4L431.8 69.4L433.8 69.4L435.7 69.4L437.6 69.4L439.5 69.4L441.4 69.4L443.3 69.4L445.2 69.4L447.2 69.4L449.1 69.4L451.0 69.5L452.9 69.5L454.8 69.6L456.8 69.6L458.7 69.7L460.6 69.7L462.5 69.8L464.4 69.9L466.3 70.0L468.3 70.1L470.2 70.2L472.1 70.3L474.0 70.4L475.9 70.5L477.8 70.6L479.8 70.8L481.7 70.9L483.6 71.1L485.5 71.3L487.4 71.4L489.3 71.6L491.2 71.8L493.2 72.0L495.1 72.2L497.0 72.4L498.9 72.6L500.8 72.8L502.8 73.1L504.7 73.3L506.6 73.6L508.5 73.8L510.4 74.1L512.3 74.3L514.2 74.6L516.2 74.9L518.1 75.1L520.0 75.4" stroke="#dc2626" stroke-width="2.2"/>
<text x="480" y="132" text-anchor="end" fill="#2563eb" stroke="none">Class D</text>
<text x="240" y="83" text-anchor="start" fill="#dc2626" stroke="none">Class A and Class AB</text>
<text x="60" y="20" text-anchor="start" fill="currentColor" stroke="none" font-weight="bold">Level at the loudspeaker</text>
</svg>
{{< /circuit >}}

| | Change in level, 20 Hz to 20 kHz |
|---|---|
| Class A or Class AB, with a 2 µH output coil | 0.2 dB |
| Loudspeaker cable of 0.1 Ω, by itself | 0.15 dB |
| Class D, with feedback before the filter | **4 dB**, most of it above 10 kHz |

The Class D filter was designed for 8 Ω, and this loudspeaker is not 8 Ω at 20 kHz. **This is probably the largest audible difference between the three designs.** It is a matter of tone, not of distortion, and it would change with every loudspeaker.

The noise figures look dramatic, but matter less in a room:

| Design | Noise at the loudspeaker | Sound at 1 m |
|--------|-------|--------------|
| Class A | 11 µV | −20 dB SPL |
| Class AB | 27 µV | −12 dB SPL |
| Class D | 200 µV | 5 dB SPL |

*Calculated*, for 88 dB at 1 W. A quiet room is 25 to 35 dB SPL. All three should be silent from a chair. With a horn loudspeaker 15 dB more sensitive, the Class D design would be near 20 dB SPL, and might be heard close by.

## What One More Step Costs

A trade-off is most useful as a price. Each row changes one thing and leaves the rest alone:

| Change | Gain | Price |
|--------|------|-------|
| Class A: 60 mA to 1 A | 1 W, 20 kHz: 0.0065% to 0.0007% | 38 W more heat, always |
| Class AB: 10 mV to 20 mV of bias | 1 W, 20 kHz: 0.011% to 0.003% | 9 W more heat, always |
| Class AB: 26 mV to 50 mV | 1 W improves; **100 W gets worse** | 22 W more heat |
| Class D: 40 ns to 65 ns of dead time | Idle switching loss of 0.4 W almost vanishes, with unlucky MOSFETs | A quarter more switching loss when loud |
| Class D: an inductor losing 5% at 5 A, not 20% | 100 W, 1 kHz: 0.19% to 0.05% | A larger inductor |
| Class AB: 5 nH of badly placed wiring removed | 100 W, 20 kHz: 0.1% to 0.008% | **Care, and nothing else** |

*Simulated*; the Class AB heat is *calculated*.

The prices differ enormously. The first step of bias is a bargain. The last step is a loss for both sides. And the best bargain in the table is layout, which adds no parts and no heat.

This suggests an order for improving any design:

1. **Fix what costs nothing** — wiring, grounding, and the position of parts.
2. **Spend where the first step is large** — enough bias, enough gain in the loop, a good inductor.
3. **Stop at the knee** — where the next step costs the same and gives little.
4. **Then question the requirement** — the largest savings are often there.

## Changing the Sentence

The opening sentence named a voltage, a power, and a load. It said nothing about heat, size, cost, or repair. Those were left for the designer to assume. Each addition below leads to a different amplifier:

| "...and it must..." | Choice | What is given up |
|--------------------|--------|------------------|
| ...run cool in a closed cabinet | Class D | Flat response into any loudspeaker; easy repair |
| ...drive any loudspeaker with the same tone | Class AB | 27 W of heat at idle |
| ...be the lowest in distortion at low level, and 10 W is enough | Class A | 41 W of heat for each channel |
| ...be cheap to run, quiet, and simple, and 10 W is enough | The small Class AB circuit | 10 dB of loudness |
| ...be repairable in thirty years | Class AB, with common discrete parts | Size and weight |
| ...work on a bench beside a sensitive radio receiver | Class A or AB | Efficiency |
| ...deliver 200 W without a large heatsink | Class D, or [Class G]({{< relref "class-g-and-h" >}}) | Simplicity |

**None of these rows says which amplifier is best.** Each says what has to be known before the question can be answered.

"Without significantly altering the waveform" is the weakest phrase of all, because *significantly* was never defined. The Class AB design set 0.01%. That is a sensible engineering goal, and not a proven limit of hearing. A weaker goal would have made the Class D design look better. A stricter one would have ruled it out.

## Where the First Answer Was Wrong

The three designs were not worked out in a straight line. Some of the reasonable expectations failed:

| Expected | Found | Chapter |
|----------|-------|---------|
| More standing current is always cleaner | Halfway to Class A can be **worse** than ordinary Class AB | Class A |
| A bias spreader that tracks temperature keeps the current steady | In Class A it *over*-corrects, and the current sags | Class A |
| Drivers belong apart from the output heatsink | The answer depends on which transistor senses the heat | Class AB |
| The best part on paper is the best choice | It was going out of production, twice | Class AB, Class D |
| Longer dead time is safer and only costs distortion | It also makes a loud amplifier hotter | Class D |
| Short board traces cure ringing | In the model, the MOSFETs' own leads mattered more | Class D |

Every one of these came from testing an assumption that seemed too obvious to test. All but the production status were found **by simulation**, which has assumptions of its own.

## What a Bench Could Overturn

Some conclusions rest on simple arithmetic, and would be hard to upset. Others lean on a model at its weakest point.

| Conclusion | Confidence | Why, and what would test it |
|------------|-----------|------------------|
| Less power saves the most heat | High | It follows from the rail voltages |
| The order of heat at idle | High | Supply current and voltage, on any meter |
| Class D's tone depends on the loudspeaker | High | Level at 20 kHz into 4, 8, and 16 Ω |
| Class AB reaches 0.002% | **Low** | Real wiring is usually worse. A distortion test at 20 kHz, with the leads moved |
| Class A's current stays within 4% | Medium | A log of current against heatsink temperature |
| Class D edges stay below 200 V | **Unknown** | The model reached breakdown, and its diode is too abrupt. The switching node, at low voltage first |
| Class D noise of 200 µV | Medium | It belongs to the controller's own test circuit. The output with the input shorted, after a steep filter |

If only one amplifier can be built, the **Class A circuit at low standing current** is a good first choice. It runs from a bench supply at ±20 V, tests most of the Class AB design's voltage stages, and can be turned up later to become Class A. One board can then test the strangest prediction in the book: that distortion rises, and then falls, on the way.

A result that disagrees with these pages would be worth more than one that agrees. It would show where a model stops being useful.

## The Same Questions on a Repair Bench

A repair involves trade-offs too, made by somebody else, perhaps fifty years ago. Three questions help before changing anything:

- **What was this part chosen to protect?** A small capacitor across a transistor may look unnecessary, and may be what keeps the amplifier stable.
- **What does the "improvement" cost?** A faster output transistor can oscillate. A larger reservoir strains the rectifier and the fuse.
- **What was the requirement?** Restoring an amplifier and redesigning it are different jobs, and mixing them makes faults hard to trace.

> **Hazard:** Raising the bias to "improve" an old amplifier raises its idle heat in proportion, for as long as it is switched on. If it is beyond what the heatsink was designed for, it can start thermal runaway. The service manual's value is the place to begin.

## The Sentence, Rewritten

After all these chapters, the requirement might read:

> Design an amplifier that accepts 1 V RMS and delivers **the power this loudspeaker needs in this room**, into **its real impedance**, with errors below **a stated limit at 1 W and at full power, from 20 Hz to 20 kHz**, using no more than **a stated heat at idle**, surviving **a shorted output**, and built from parts that **can be bought and replaced**.

It is longer and less elegant. It can also be designed for, tested, and argued with. The first sentence asked for an amplifier. This one says what the amplifier is *for*, and that is where the engineering begins.

*Continues in [Performance Characterization]({{< relref "performance-characterization" >}}), for the tests, and [Reverse Engineering Commercial Amplifiers]({{< relref "reverse-engineering-commercial-amplifiers" >}}), for the choices other designers made.*

## Sources

- Simulated results: `simulations/class-a/`, `simulations/class-ab/`, `simulations/class-d/`, and `simulations/methods/`. Combined in `tools/trade-offs/`
- Class D noise: Infineon, [IRS2092 datasheet](https://www.infineon.com/assets/row/public/documents/24/49/infineon-irs2092spbf-datasheet-en.pdf), residual noise with its recommended circuit

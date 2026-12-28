---
title: "Designing a Class A Amplifier"
weight: 30
---
{{< katex >}}{{< /katex >}}

# Designing a Class A Amplifier

A wood stove heats the room, boils the kettle, and gives a pleasant light. Nobody would choose it for the light alone.

A Class A amplifier is much the same. It turns nearly all its power into heat, and a little of it into very clean sound. This chapter designs one for 10 W, and then asks a fair question: **what did the heat buy?**

> **This amplifier has not been built.** Values marked *simulated* come from ngspice 47 with onsemi's device models, corrected as described in [Designing a Class AB Amplifier]({{< relref "designing-a-class-ab-amplifier" >}}). The netlist and tests are in `simulations/class-a/`. Nothing here has been measured.

> **Hazard:** The rails are low, but the reservoirs can still weld a tool, and the transformer's mains side can kill. The heatsink is hot whenever the power is on. Read [Electrical Safety]({{< relref "electrical-safety" >}}) first. This page explains a design, and is not a set of building instructions.

## Requirements

| Requirement | Value | Why |
|-------------|-------|-----|
| Power | 10 W into 8 Ω, in Class A throughout | Enough for a small room or efficient loudspeakers |
| Input | 1 V RMS | Gain of 9 |
| 4 Ω loads | Safe, and may leave Class A | [Push-pull stages]({{< relref "class-a" >}}) do this gently |
| Heatsink | Below 50 °C in a 25 °C room | It may be touched |
| Parts | The Class AB design's, wherever possible | Two designs can then be compared fairly |

## Choosing the Standing Current

10 W into 8 Ω is 12.6 V and 1.58 A at the peak. A push-pull stage needs half of that, 0.79 A.

*Class A* suggested 0.8 A and ±17 V as a first sketch. This design uses **1.0 A**, because loudspeakers dip below 8 Ω. It stays in Class A to a peak of 2 A, which is 16 W into 8 Ω or 8 W into 4 Ω.

{{< circuit caption="Simulated output transistor currents. Into 4 Ω at 16 W, the stage leaves Class A and carries on." >}}
<svg viewBox="0 0 600 252" width="600" role="img" aria-label="Simulated output transistor currents in Class A into 8 ohms and leaving Class A into 4 ohms" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M50 200h230" opacity="0.25"/><text x="42" y="204" text-anchor="end" fill="currentColor" stroke="none">0 A</text>
<path d="M50 150h230" opacity="0.25"/><text x="42" y="154" text-anchor="end" fill="currentColor" stroke="none">1 A</text>
<path d="M50 100h230" opacity="0.25"/><text x="42" y="104" text-anchor="end" fill="currentColor" stroke="none">2 A</text>
<path d="M50 50h230" opacity="0.25"/><text x="42" y="54" text-anchor="end" fill="currentColor" stroke="none">3 A</text>
<path d="M50.0 151.7L51.8 149.7L53.6 147.7L55.4 145.7L57.2 143.7L59.0 141.8L60.8 139.8L62.6 137.9L64.4 136.1L66.2 134.2L68.0 132.5L69.8 130.7L71.6 129.0L73.4 127.4L75.2 125.8L77.0 124.3L78.8 122.8L80.5 121.5L82.3 120.1L84.1 118.9L85.9 117.7L87.7 116.6L89.5 115.6L91.3 114.7L93.1 113.8L94.9 113.1L96.7 112.4L98.5 111.8L100.3 111.3L102.1 111.0L103.9 110.7L105.7 110.5L107.5 110.4L109.3 110.4L111.1 110.6L112.9 110.8L114.7 111.1L116.5 111.5L118.3 112.0L120.1 112.6L121.9 113.3L123.7 114.1L125.5 114.9L127.3 115.9L129.1 116.9L130.9 118.0L132.7 119.2L134.5 120.4L136.2 121.8L138.0 123.1L139.8 124.6L141.6 126.1L143.4 127.7L145.2 129.3L147.0 130.9L148.8 132.7L150.6 134.4L152.4 136.2L154.2 138.1L156.0 140.0L157.8 141.9L159.6 143.8L161.4 145.7L163.2 147.7L165.0 149.7L166.8 151.7L168.6 153.6L170.4 155.6L172.2 157.6L174.0 159.6L175.8 161.5L177.6 163.5L179.4 165.4L181.2 167.2L183.0 169.1L184.8 170.9L186.6 172.6L188.4 174.3L190.2 176.0L192.0 177.6L193.8 179.1L195.5 180.5L197.3 181.9L199.1 183.2L200.9 184.5L202.7 185.6L204.5 186.7L206.3 187.6L208.1 188.5L209.9 189.3L211.7 190.0L213.5 190.6L215.3 191.0L217.1 191.4L218.9 191.7L220.7 192.0L222.5 192.1L224.3 192.1L226.1 192.0L227.9 191.8L229.7 191.6L231.5 191.2L233.3 190.7L235.1 190.2L236.9 189.5L238.7 188.8L240.5 187.9L242.3 187.0L244.1 185.9L245.9 184.8L247.7 183.6L249.5 182.3L251.2 180.9L253.0 179.4L254.8 177.9L256.6 176.3L258.4 174.7L260.2 172.9L262.0 171.2L263.8 169.3L265.6 167.5L267.4 165.6L269.2 163.7L271.0 161.7L272.8 159.7L274.6 157.7L276.4 155.7L278.2 153.7" stroke="#dc2626" stroke-width="2.2"/>
<path d="M50.0 151.7L51.8 153.6L53.6 155.4L55.4 157.3L57.2 159.1L59.0 160.9L60.8 162.7L62.6 164.5L64.4 166.3L66.2 168.0L68.0 169.7L69.8 171.3L71.6 172.9L73.4 174.4L75.2 175.9L77.0 177.3L78.8 178.6L80.5 179.9L82.3 181.1L84.1 182.2L85.9 183.3L87.7 184.2L89.5 185.1L91.3 185.9L93.1 186.6L94.9 187.3L96.7 187.8L98.5 188.2L100.3 188.6L102.1 188.9L103.9 189.0L105.7 189.1L107.5 189.1L109.3 189.0L111.1 188.9L112.9 188.6L114.7 188.2L116.5 187.8L118.3 187.2L120.1 186.6L121.9 185.9L123.7 185.1L125.5 184.2L127.3 183.2L129.1 182.2L130.9 181.0L132.7 179.8L134.5 178.5L136.2 177.1L138.0 175.7L139.8 174.2L141.6 172.6L143.4 171.0L145.2 169.4L147.0 167.7L148.8 165.9L150.6 164.1L152.4 162.3L154.2 160.5L156.0 158.6L157.8 156.7L159.6 154.8L161.4 152.9L163.2 151.0L165.0 149.1L166.8 147.2L168.6 145.3L170.4 143.5L172.2 141.6L174.0 139.8L175.8 138.0L177.6 136.3L179.4 134.6L181.2 132.9L183.0 131.3L184.8 129.7L186.6 128.2L188.4 126.7L190.2 125.3L192.0 124.0L193.8 122.7L195.5 121.5L197.3 120.4L199.1 119.3L200.9 118.3L202.7 117.4L204.5 116.6L206.3 115.8L208.1 115.1L209.9 114.5L211.7 114.0L213.5 113.6L215.3 113.2L217.1 113.0L218.9 112.8L220.7 112.7L222.5 112.8L224.3 112.9L226.1 113.1L227.9 113.4L229.7 113.8L231.5 114.3L233.3 114.9L235.1 115.6L236.9 116.3L238.7 117.2L240.5 118.1L242.3 119.1L244.1 120.1L245.9 121.2L247.7 122.4L249.5 123.6L251.2 124.9L253.0 126.3L254.8 127.7L256.6 129.2L258.4 130.7L260.2 132.3L262.0 133.9L263.8 135.5L265.6 137.2L267.4 139.0L269.2 140.7L271.0 142.5L272.8 144.3L274.6 146.1L276.4 148.0L278.2 149.8" stroke="#2563eb" stroke-width="2.2"/>
<text x="50" y="28" text-anchor="start" fill="currentColor" stroke="none" font-weight="bold">10 W into 8 Ω</text>
<text x="165" y="222" text-anchor="middle" fill="currentColor" stroke="none">One cycle</text>
<path d="M330 200h230" opacity="0.25"/>
<path d="M330 150h230" opacity="0.25"/>
<path d="M330 100h230" opacity="0.25"/>
<path d="M330 50h230" opacity="0.25"/>
<path d="M330.0 152.3L331.8 148.7L333.6 145.2L335.4 141.6L337.2 138.1L339.0 134.6L340.8 131.2L342.6 127.8L344.4 124.4L346.2 121.1L348.0 117.8L349.8 114.5L351.6 111.3L353.4 108.1L355.2 104.9L357.0 101.6L358.8 98.2L360.5 94.6L362.3 90.8L364.1 86.9L365.9 83.0L367.7 79.3L369.5 75.9L371.3 72.8L373.1 70.0L374.9 67.5L376.7 65.3L378.5 63.5L380.3 62.0L382.1 60.8L383.9 59.9L385.7 59.4L387.5 59.2L389.3 59.4L391.1 59.9L392.9 60.7L394.7 61.9L396.5 63.4L398.3 65.3L400.1 67.4L401.9 69.9L403.7 72.7L405.5 75.8L407.3 79.2L409.1 82.9L410.9 86.7L412.7 90.4L414.5 94.0L416.2 97.3L418.0 100.4L419.8 103.5L421.6 106.6L423.4 109.6L425.2 112.7L427.0 115.9L428.8 119.1L430.6 122.3L432.4 125.6L434.2 129.0L436.0 132.4L437.8 135.8L439.6 139.2L441.4 142.7L443.2 146.2L445.0 149.7L446.8 153.2L448.6 156.6L450.4 160.1L452.2 163.6L454.0 167.0L455.8 170.3L457.6 173.6L459.4 176.9L461.2 180.0L463.0 183.1L464.8 186.0L466.6 188.8L468.4 191.4L470.2 193.9L472.0 196.0L473.8 197.7L475.5 199.0L477.3 199.6L479.1 199.9L480.9 200.0L482.7 200.0L484.5 200.0L486.3 200.0L488.1 200.0L489.9 200.0L491.7 200.0L493.5 200.0L495.3 200.0L497.1 200.0L498.9 200.0L500.7 200.0L502.5 200.0L504.3 200.0L506.1 200.0L507.9 200.0L509.7 200.0L511.5 200.0L513.3 200.0L515.1 200.0L516.9 200.0L518.7 200.0L520.5 200.0L522.3 200.0L524.1 200.0L525.9 200.0L527.7 199.9L529.5 199.6L531.2 199.0L533.0 197.7L534.8 195.9L536.6 193.7L538.4 191.2L540.2 188.5L542.0 185.7L543.8 182.7L545.6 179.6L547.4 176.3L549.2 173.0L551.0 169.7L552.8 166.3L554.6 162.8L556.4 159.3L558.2 155.8" stroke="#dc2626" stroke-width="2.2"/>
<path d="M330.0 151.7L331.8 155.0L333.6 158.4L335.4 161.8L337.2 165.1L339.0 168.4L340.8 171.6L342.6 174.8L344.4 177.9L346.2 180.9L348.0 183.8L349.8 186.6L351.6 189.2L353.4 191.7L355.2 193.9L357.0 195.9L358.8 197.6L360.5 198.8L362.3 199.5L364.1 199.8L365.9 199.9L367.7 200.0L369.5 200.0L371.3 200.0L373.1 200.0L374.9 200.0L376.7 200.0L378.5 200.0L380.3 200.0L382.1 200.0L383.9 200.0L385.7 200.0L387.5 200.0L389.3 200.0L391.1 200.0L392.9 200.0L394.7 200.0L396.5 200.0L398.3 200.0L400.1 200.0L401.9 200.0L403.7 200.0L405.5 200.0L407.3 200.0L409.1 199.9L410.9 199.7L412.7 199.2L414.5 198.2L416.2 196.7L418.0 194.9L419.8 192.7L421.6 190.3L423.4 187.7L425.2 184.9L427.0 182.1L428.8 179.1L430.6 176.0L432.4 172.8L434.2 169.6L436.0 166.2L437.8 162.9L439.6 159.5L441.4 156.1L443.2 152.7L445.0 149.2L446.8 145.8L448.6 142.4L450.4 138.9L452.2 135.5L454.0 132.2L455.8 128.9L457.6 125.6L459.4 122.4L461.2 119.2L463.0 116.0L464.8 112.9L466.6 109.9L468.4 106.8L470.2 103.8L472.0 100.6L473.8 97.4L475.5 93.8L477.3 89.9L479.1 85.9L480.9 82.0L482.7 78.3L484.5 74.9L486.3 71.8L488.1 69.0L489.9 66.5L491.7 64.3L493.5 62.4L495.3 60.9L497.1 59.7L498.9 58.9L500.7 58.4L502.5 58.2L504.3 58.4L506.1 58.9L507.9 59.7L509.7 60.9L511.5 62.4L513.3 64.2L515.1 66.4L516.9 68.9L518.7 71.7L520.5 74.8L522.3 78.2L524.1 81.9L525.9 85.9L527.7 90.1L529.5 94.4L531.2 98.5L533.0 102.2L534.8 105.7L536.6 109.0L538.4 112.1L540.2 115.3L542.0 118.5L543.8 121.7L545.6 124.9L547.4 128.2L549.2 131.4L551.0 134.8L552.8 138.1L554.6 141.5L556.4 144.9L558.2 148.3" stroke="#2563eb" stroke-width="2.2"/>
<text x="330" y="28" text-anchor="start" fill="currentColor" stroke="none" font-weight="bold">16 W into 4 Ω</text>
<text x="445" y="222" text-anchor="middle" fill="currentColor" stroke="none">One cycle</text>
<text x="62" y="72" text-anchor="start" fill="#dc2626" stroke="none">Upper</text>
<text x="236" y="72" text-anchor="start" fill="#2563eb" stroke="none">Lower</text>
<text x="445" y="243" text-anchor="middle" fill="currentColor" stroke="none">Each transistor turns off for a time: Class AB</text>
<text x="165" y="243" text-anchor="middle" fill="currentColor" stroke="none">Neither turns off: Class A</text>
</svg>
{{< /circuit >}}

## The Supply Runs Flat Out, Always

| Choice | Value | Reason |
|--------|-------|--------|
| Transformer, for two channels | 15-0-15 V, **225 VA** | See below |
| Rails | ±20 V at 1 A per channel (*calculated*) | 12.6 V peak, and about 4 V of losses, with low mains |
| Reservoirs | 22,000 µF, 35 V, each rail | 0.7 V of ripple |
| Rectifier | 25 A bridge, on metal | About 4 W, continuously |

The loads take 82 W of DC. The transformer looks generous at 225 VA, but a rectifier draws its current in pulses. Each winding carries 4.3 A RMS to deliver 2.05 A, so 82 W of DC asks for about **130 VA** of transformer (*calculated*).

Each reservoir also carries nearly 4 A of ripple current all day. Its ripple rating matters here more than its capacitance, as [Reliability]({{< relref "reliability-and-component-selection" >}}) explains.

A 12-0-12 V transformer would be too low on a bad day. So 15 V is the next standard size, and the extra voltage becomes extra heat.

### Is More Filtering Needed?

Class A has a reputation for hum, because the ripple never stops. The feedback amplifier rejects ripple on the positive rail by 85 dB at 120 Hz (*simulated*). That leaves about 11 µV at the loudspeaker, equal to the amplifier's own noise. No regulator is needed.

## The Heat

$$ P = 2 \times 20\text{ V} \times 1.03\text{ A} \approx 41\text{ W for each channel} $$

A heatsink of **0.5 °C/W** for each channel then sits at about 46 °C, and the output transistors' junctions at about 68 °C (*calculated*).

That is the same heatsink the 100 W Class AB design needs. **This amplifier has a tenth of the power, and idles half as hot again.**

One MJL3281A and one MJL1302A do the work, at 20 W each. Two pairs would run cooler, but one is well inside its limits at these voltages.

## The Circuit

The voltage stages come from the Class AB design, with a few changes:

| Part | Class AB, 100 W | Class A, 10 W | Why |
|------|-----------------|---------------|-----|
| R32, feedback | 806 Ω | 2.74 kΩ | Gain of 9 in place of 28 |
| C5, Miller | 100 pF | 270 pF | Lower gain leaves more loop gain, so the crossover must be brought back |
| R6 and R7, LED feed | 11 kΩ each | 3.9 kΩ each | Lower rails |
| Emitter resistors | 0.22 Ω | 0.33 Ω | Steadier current |
| Limiter | Follows voltage | Fixed, about 4 A | Low rails need no slope |

$$ f_c = \frac{g_m}{2\pi C G} = \frac{7.9\text{ mS}}{2\pi \times 270\text{ pF} \times 9.03} \approx 516\text{ kHz} $$

The simulation gives 489 kHz, with 79° of phase margin. The slew rate is 7.6 V/µs, and full power at 20 kHz needs only 1.6.

{{< circuit caption="The output half. The green parts set the standing current. The current limiter and rail diodes are left out." >}}
<svg viewBox="0 0 670 435" width="670" role="img" aria-label="Class A output half: bias spreader with a fixed resistor, drivers, and one pair of output transistors" fill="none" stroke="currentColor" stroke-width="1.4" font-family="Helvetica,Arial,sans-serif" font-size="11">
<path d="M250 30L470 30"/>
<text x="476" y="34" text-anchor="start" fill="currentColor" stroke="none">+20 V</text>
<path d="M250 420L470 420"/>
<text x="476" y="424" text-anchor="start" fill="currentColor" stroke="none">−20 V</text>
<text x="110" y="24" text-anchor="middle" fill="currentColor" stroke="none">From Q7, 5.4 mA</text>
<path d="M110 30L110 80"/>
<circle cx="110" cy="80" r="2.8" fill="currentColor" stroke="none"/>
<path d="M110 80L110 100.0" stroke="#16a34a"/>
<path d="M110 130.0L110 150" stroke="#16a34a"/>
<rect x="105" y="100.0" width="10" height="30" stroke="#16a34a"/>
<text x="100" y="119.0" text-anchor="end" fill="#16a34a" stroke="none">180 Ω</text>
<path d="M92 202V228M76 215H92M92 210L110 199V191M92 220L110 231V239" stroke="#16a34a"/>
<path d="M110 231l-9 -1.5l4.5 -7z" stroke="#16a34a" fill="#16a34a"/>
<text x="118" y="212" text-anchor="start" fill="#16a34a" stroke="none">Q10</text>
<text x="118" y="225" text-anchor="start" fill="#16a34a" stroke="none">on the</text>
<text x="118" y="238" text-anchor="start" fill="#16a34a" stroke="none">heatsink</text>
<path d="M110 150L110 191" stroke="#16a34a"/>
<path d="M110 239L110 360" stroke="#16a34a"/>
<circle cx="110" cy="160" r="2.8" fill="currentColor" stroke="none"/>
<circle cx="110" cy="290" r="2.8" fill="currentColor" stroke="none"/>
<path d="M110 160L56 160" stroke="#16a34a"/>
<path d="M56 160L56 172.5" stroke="#16a34a"/>
<path d="M56 202.5L56 215" stroke="#16a34a"/>
<rect x="51" y="172.5" width="10" height="30" stroke="#16a34a"/>
<text x="46" y="191.5" text-anchor="end" fill="#16a34a" stroke="none">3.3 kΩ</text>
<path d="M56 215L76 215" stroke="#16a34a"/>
<path d="M56 215L56 237.5" stroke="#16a34a"/>
<path d="M56 267.5L56 290" stroke="#16a34a"/>
<rect x="51" y="237.5" width="10" height="30" stroke="#16a34a"/>
<text x="46" y="256.5" text-anchor="end" fill="#16a34a" stroke="none">trimmer</text>
<path d="M56 290L110 290" stroke="#16a34a"/>
<circle cx="56" cy="215" r="2.8" fill="currentColor" stroke="none"/>
<circle cx="110" cy="360" r="2.8" fill="currentColor" stroke="none"/>
<path d="M110 360L110 410"/>
<text x="110" y="424" text-anchor="middle" fill="currentColor" stroke="none">To Q9</text>
<path d="M200 80V217.0M190 217.0H210M190 223.0H210M200 223.0V360"/>
<text x="214" y="224.0" text-anchor="start" fill="currentColor" stroke="none">1 µF</text>
<circle cx="200" cy="80" r="2.8" fill="currentColor" stroke="none"/>
<circle cx="200" cy="360" r="2.8" fill="currentColor" stroke="none"/>
<path d="M110 80L200 80"/>
<path d="M110 360L200 360"/>
<path d="M200 80L215.0 80"/>
<path d="M245.0 80L260 80"/>
<rect x="215.0" y="75" width="30" height="10"/>
<text x="230.0" y="70" text-anchor="middle" fill="currentColor" stroke="none">47 Ω</text>
<path d="M200 360L215.0 360"/>
<path d="M245.0 360L260 360"/>
<rect x="215.0" y="355" width="30" height="10"/>
<text x="230.0" y="378" text-anchor="middle" fill="currentColor" stroke="none">47 Ω</text>
<path d="M276 67V93M260 80H276M276 75L294 64V56M276 85L294 96V104"/>
<path d="M294 96l-9 -1.5l4.5 -7z" fill="currentColor"/>
<text x="302" y="84" text-anchor="start" fill="currentColor" stroke="none">Q11</text>
<path d="M294 30L294 56"/>
<path d="M294 104L294 140"/>
<path d="M276 347V373M260 360H276M276 355L294 344V336M276 365L294 376V384"/>
<path d="M279 353l9 -1.5l-4.5 -6z" fill="currentColor"/>
<text x="302" y="364" text-anchor="start" fill="currentColor" stroke="none">Q12</text>
<path d="M294 384L294 420"/>
<path d="M294 336L294 300"/>
<path d="M294 140L294 205.0"/>
<path d="M294 235.0L294 300"/>
<rect x="289" y="205.0" width="10" height="30"/>
<text x="284" y="224.0" text-anchor="end" fill="currentColor" stroke="none">100 Ω</text>
<circle cx="294" cy="140" r="2.8" fill="currentColor" stroke="none"/>
<circle cx="294" cy="300" r="2.8" fill="currentColor" stroke="none"/>
<path d="M294 140L332.0 140"/>
<path d="M362.0 140L400 140"/>
<rect x="332.0" y="135" width="30" height="10"/>
<text x="347.0" y="130" text-anchor="middle" fill="currentColor" stroke="none">2.2 Ω</text>
<path d="M294 300L332.0 300"/>
<path d="M362.0 300L400 300"/>
<rect x="332.0" y="295" width="30" height="10"/>
<text x="347.0" y="318" text-anchor="middle" fill="currentColor" stroke="none">2.2 Ω</text>
<path d="M416 127V153M400 140H416M416 135L434 124V116M416 145L434 156V164"/>
<path d="M434 156l-9 -1.5l4.5 -7z" fill="currentColor"/>
<text x="442" y="144" text-anchor="start" fill="currentColor" stroke="none">Q13</text>
<path d="M434 30L434 116"/>
<path d="M434 164L434 177.0"/>
<path d="M434 207.0L434 220"/>
<rect x="429" y="177.0" width="10" height="30"/>
<text x="444" y="196.0" text-anchor="start" fill="currentColor" stroke="none">0.33 Ω</text>
<path d="M416 287V313M400 300H416M416 295L434 284V276M416 305L434 316V324"/>
<path d="M419 293l9 -1.5l-4.5 -6z" fill="currentColor"/>
<text x="442" y="304" text-anchor="start" fill="currentColor" stroke="none">Q14</text>
<path d="M434 324L434 420"/>
<path d="M434 220L434 233.0"/>
<path d="M434 263.0L434 276"/>
<rect x="429" y="233.0" width="10" height="30"/>
<text x="444" y="252.0" text-anchor="start" fill="currentColor" stroke="none">0.33 Ω</text>
<circle cx="434" cy="220" r="2.8" fill="currentColor" stroke="none"/>
<path d="M434 220L580 220"/>
<circle cx="510" cy="220" r="2.8" fill="currentColor" stroke="none"/>
<path d="M510 220L510 190"/>
<text x="510" y="182" text-anchor="middle" fill="#2563eb" stroke="none">To feedback</text>
<text x="586" y="218" text-anchor="start" fill="currentColor" stroke="none">Zobel, coil,</text>
<text x="586" y="232" text-anchor="start" fill="currentColor" stroke="none">relay</text>
</svg>
{{< /circuit >}}

## Holding One Amp Steady

In Class A, the standing current *is* the design. If it falls, the stage leaves Class A early. If it climbs with heat, the amplifier can destroy itself.

The spreader must supply about 2.9 V. That voltage has two parts, and they behave differently:

| Part of the 2.9 V | Size | When everything warms |
|-------------------|------|-----------------------|
| Four base-emitter junctions | About 2.3 V | Falls |
| Two emitter resistors at 1 A | 0.66 V | **Stays the same** |

A plain spreader multiplies one junction, so *all* of its voltage falls with heat. It corrects for a part that needed no correction, and the current sags as the amplifier warms.

The cure is to build the spreader the same way: a junction part that falls, and a resistor part that does not. The 5.4 mA from the voltage stage makes a constant 0.95 V across **180 Ω**.

{{< circuit caption="Simulated, with the junctions heating themselves above the heatsink. Both circuits were set to 1 A at 45 °C." >}}
<svg viewBox="0 0 570 268" width="570" role="img" aria-label="Simulated standing current against heatsink temperature, with and without a fixed resistor in the spreader" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M70 220H450" opacity="0.25"/><text x="62" y="224" text-anchor="end" fill="currentColor" stroke="none">0.8 A</text>
<path d="M70 178H450" opacity="0.25"/><text x="62" y="182" text-anchor="end" fill="currentColor" stroke="none">0.9 A</text>
<path d="M70 135H450" opacity="0.25"/><text x="62" y="139" text-anchor="end" fill="currentColor" stroke="none">1.0 A</text>
<path d="M70 92H450" opacity="0.25"/><text x="62" y="96" text-anchor="end" fill="currentColor" stroke="none">1.1 A</text>
<path d="M70 50H450" opacity="0.25"/><text x="62" y="54" text-anchor="end" fill="currentColor" stroke="none">1.2 A</text>
<text x="70" y="240" text-anchor="middle" fill="currentColor" stroke="none">15 °C</text>
<text x="133" y="240" text-anchor="middle" fill="currentColor" stroke="none">25</text>
<text x="197" y="240" text-anchor="middle" fill="currentColor" stroke="none">35</text>
<text x="260" y="240" text-anchor="middle" fill="currentColor" stroke="none">45</text>
<text x="323" y="240" text-anchor="middle" fill="currentColor" stroke="none">55</text>
<text x="387" y="240" text-anchor="middle" fill="currentColor" stroke="none">65</text>
<text x="450" y="240" text-anchor="middle" fill="currentColor" stroke="none">75</text>
<path d="M70.0 68.2L133.3 92.4L196.7 114.5L260.0 135.0L323.3 153.9L386.7 171.4L450.0 187.7" stroke="#dc2626" stroke-width="2.2"/>
<text x="458" y="192" text-anchor="start" fill="#dc2626" stroke="none">Plain spreader</text>
<path d="M70.0 127.6L133.3 132.2L196.7 134.6L260.0 135.0L323.3 133.8L386.7 131.1L450.0 127.0" stroke="#16a34a" stroke-width="2.2"/>
<text x="458" y="131" text-anchor="start" fill="#16a34a" stroke="none">With 180 Ω</text>
<text x="260" y="260" text-anchor="middle" fill="currentColor" stroke="none">Heatsink temperature</text>
<text x="70" y="28" text-anchor="start" fill="currentColor" stroke="none" font-weight="bold">Standing current</text>
</svg>
{{< /circuit >}}

| Heatsink | Plain spreader | With 180 Ω |
|----------|----------------|------------|
| 25 °C | 1.10 A | 1.01 A |
| 45 °C | 1.00 A | 1.00 A |
| 75 °C | 0.88 A | 1.02 A |

The best value is a little more than the 0.66 V would suggest, since the sensor's multiplied voltage also falls slightly too fast.

With the sensor's base voltage 40 mV higher or lower than its model, the current still stays within about 4% from 25 to 75 °C. The final value belongs on the bench, with a log of current against temperature.

The Class AB design does not need this. Its emitter resistors drop only 52 mV in total.

## What Did the Heat Buy?

The two designs can now be compared at the same power into 8 Ω (*simulated*):

| Test | Class A, 10 W | Class AB, 100 W |
|------|---------------|-----------------|
| 1 W, 1 kHz | Below 0.0001% | 0.0002% |
| 1 W, 20 kHz | **0.0007%** | 0.0029% |
| 10 W, 1 kHz | 0.0004% | 0.0005% |
| 10 W, 20 kHz | 0.0039% | 0.0052% |
| Heat at idle, one channel | 41 W | 27 W |

Class A wins everywhere. But the gap is widest at low power and nearly closes at 10 W, where this amplifier is close to its limit and the other has barely started.

### One Circuit, Every Class

A fairer test changes only the standing current. It is the same circuit, same parts, and same feedback, from 30 mA to 1.25 A:

{{< circuit caption="Simulated. The road from Class AB to Class A goes over a hill." >}}
<svg viewBox="0 0 560 306" width="560" role="img" aria-label="Simulated distortion at 20 kHz against standing current, with a poor region between Class AB and Class A" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M80 40H490" opacity="0.25"/><text x="72" y="44" text-anchor="end" fill="currentColor" stroke="none">0.1%</text>
<path d="M80 113H490" opacity="0.25"/><text x="72" y="117" text-anchor="end" fill="currentColor" stroke="none">0.01%</text>
<path d="M80 187H490" opacity="0.25"/><text x="72" y="191" text-anchor="end" fill="currentColor" stroke="none">0.001%</text>
<path d="M80 260H490" opacity="0.25"/><text x="72" y="264" text-anchor="end" fill="currentColor" stroke="none">0.0001%</text>
<path d="M80 40V260" opacity="0.12"/><text x="80" y="278" text-anchor="middle" fill="currentColor" stroke="none">30 mA</text>
<path d="M203 40V260" opacity="0.12"/><text x="203" y="278" text-anchor="middle" fill="currentColor" stroke="none">100 mA</text>
<path d="M315 40V260" opacity="0.12"/><text x="315" y="278" text-anchor="middle" fill="currentColor" stroke="none">300 mA</text>
<path d="M438 40V260" opacity="0.12"/><text x="438" y="278" text-anchor="middle" fill="currentColor" stroke="none">1 A</text>
<path d="M80.0 72.4L109.4 82.5L132.2 93.3L150.8 105.2L173.6 121.7L192.3 119.7L221.7 99.5L257.3 83.7L296.7 74.1L331.0 70.7L367.5 74.3L401.9 98.7L421.7 128.8L438.3 143.5L461.1 149.1" stroke="#dc2626" stroke-width="2.2"/>
<path d="M80.0 69.8L109.4 88.9L132.2 112.1L150.8 126.9L173.6 108.3L192.3 97.2L221.7 90.2L257.3 96.0L296.7 122.8L331.0 154.5L367.5 184.2L401.9 197.8L421.7 199.4L438.3 199.3L461.1 198.2" stroke="#2563eb" stroke-width="2.2"/>
<text x="469" y="153" text-anchor="start" fill="#dc2626" stroke="none">10 W</text>
<text x="469" y="202" text-anchor="start" fill="#2563eb" stroke="none">1 W</text>
<text x="285" y="298" text-anchor="middle" fill="currentColor" stroke="none">Standing current</text>
<text x="80" y="24" text-anchor="start" fill="currentColor" stroke="none" font-weight="bold">Distortion at 20 kHz, 8 Ω</text>
</svg>
{{< /circuit >}}

| Standing current | Heat | 1 W, 20 kHz | 10 W, 20 kHz |
|------------------|------|-------------|--------------|
| 60 mA, good Class AB | 2 W | 0.0065% | 0.013% |
| 250 mA | 10 W | 0.0074% | 0.034% |
| 500 mA | 20 W | 0.0011% | **0.034%** |
| 1 A, Class A | 41 W | **0.0007%** | **0.0039%** |

**Halfway to Class A can be worse than not starting.** With too much bias, both transistors share the load near zero and one drops out on the peaks. Each handover is a change in gain, and it moves from the quiet part of the wave to the loud part. [Class AB]({{< relref "class-ab" >}}) describes this.

So the honest answers are:

- **At 1 W**, the last 39 W of heat buys about ten times less distortion.
- **At 10 W**, it buys about half the distortion of the best Class AB setting, which is near 75 mA.
- **Whether it can be heard** is another matter. Every figure in the 60 mA row is already small, and most loudspeakers distort far more.

Feedback does much of the work in both. Class A's own gift is that the remaining error is smooth, mostly 2nd and 3rd harmonic, and shrinks as the music gets quieter.

## Final Performance

| Test | *Simulated* |
|------|-----------|
| Power at 0.1% THD, 8 Ω | 18 W; 14 W with mains 10% low |
| Power at 0.1% THD, 4 Ω | 26 W, leaving Class A above 8 W |
| Distortion at 10 W into 4 Ω, 20 kHz | 0.026%, for the reason in the last section |
| Noise, 20 Hz to 20 kHz | 11 µV, 118 dB below 10 W |
| Bandwidth | −0.12 dB at 20 Hz, −3 dB at 250 kHz |
| Step into 2 µF | 2% overshoot at the amplifier |
| Shorted output | 3.7 A, steady, with no oscillation |

The short circuit is almost gentle. The upper transistor averages 35 W, against 20 W at idle. Low rails make many problems small.

As before, a real build will do worse. Wiring, layout, and the models' own errors are described in [Modeling and Simulation]({{< relref "modeling-and-simulation" >}}).

## Living with It

Two channels take 82 W from the rails, and roughly 100 W from the wall (*estimated*), playing or silent. Four hours a day comes to about 150 kWh in a year.

Three things follow:

- **It needs air.** The heatsinks must be outside the case, with fins upright, and nothing on top.
- **Its capacitors age every hour it is on.** They belong far from the heatsinks.
- **It needs time.** The distortion at switch-on is already good, thanks to the 180 Ω resistor, but the offset and current should be judged only after a full warm-up.

## First Power

The low rails give this design one great advantage. **It can be brought up entirely on a bench supply**, set to ±20 V with a current limit. No mains wiring is needed until the amplifier has proved itself. That makes it the better first build of the two.

> **Hazard:** The trimmer starts at **maximum resistance**. At its minimum, the standing current would be nearly 2 A, and the heat 75 W for each channel.

| R15, 1 kΩ fixed plus 5 kΩ trimmer | Standing current (*simulated*) |
|---------|------|
| 6 kΩ, trimmer at full | 0.15 A |
| 3 kΩ | 0.45 A |
| 1.68 kΩ | 1.0 A |
| 1.3 kΩ | 1.4 A |
| 1 kΩ, trimmer at zero | 1.9 A |

The current is raised in steps, on the final heatsink, with a pause at each.

**A lamp limiter gives a confusing answer here.** A healthy Class A amplifier draws 100 W, so the lamp glows brightly when nothing is wrong. The lamp is useful for the supply alone, and with the trimmer still at maximum resistance.

These are the values to compare with, at ±20 V and 1 A:

| Between | *Simulated* |
|---------|-----------|
| Output and ground | Within about 20 mV |
| Across each 0.33 Ω | 330 mV |
| Across R37, 180 Ω | About 0.95 V |
| Across the whole spreader | 2.95 V |
| Across R18, 100 Ω | 1.9 V |
| Across R5, 560 Ω | 1.15 V |
| Across R13, 200 Ω | 1.07 V |
| Across R12, 47 Ω | 0.26 V |

The loudspeaker still needs a [relay and DC detector]({{< relref "protection-circuits" >}}). Twenty volts across a voice coil is 50 W of heat.

## What Would Change the Design?

- **True Class A into 4 Ω at 10 W** — 1.2 A of standing current, and 48 W of heat for each channel.
- **Much less heat** — 75 mA of standing current. It is then a good Class AB amplifier, and the honest choice for most uses.
- **More power** — heat rises in proportion to power, at about 4 W for each watt of Class A output. At 50 W it needs a fan or a very large case.
- **Something simpler** — a single-ended stage has fewer parts and twice the heat.

## Failure Modes

> **Hazard:** These checks are made with the power on. In a fault the heatsink can become hot enough to burn, and output transistor cases may be at rail voltage.

| Symptom | Likely cause, and why | What to measure |
|---------|-----------------------|-----------------|
| Current climbs without settling | Q10 has poor contact with the heatsink, so it reads too cool | **Switch off.** Q10's mounting |
| Current sags as it warms | R37 bypassed or too small, so the spreader over-corrects | Voltage across R37 |
| Distortion worse at 10 W than at 1 W by far more than predicted | Standing current halfway between the classes | 330 mV across each 0.33 Ω, warm |
| One transistor much hotter | Oscillation, or a poor insulator | Oscilloscope at the output; both case temperatures |
| Hum | Ripple reaching the input through ground wiring, more likely than through the rails | Hum with the input shorted, and with leads moved |
| Supply fuse fails after months | Fuse too close to the constant current | Mains current, warm |

A symptom suggests where to measure. It is not a diagnosis.

*Continues in [Designing a Class AB Amplifier]({{< relref "designing-a-class-ab-amplifier" >}}) and [Performance Characterization]({{< relref "performance-characterization" >}}).*

## Sources

- onsemi datasheets: [MJL3281A and MJL1302A](https://www.onsemi.com/pdf/datasheet/mjl3281a-d.pdf), [MJE15032 and MJE15033](https://www.onsemi.com/pdf/datasheet/mje15032-d.pdf), and [MJE340](https://www.onsemi.com/pdf/datasheet/mje340-d.pdf); and onsemi's SPICE models
- [ngspice](https://ngspice.sourceforge.io/), version 47. Supply figures: `tools/power-supply/`

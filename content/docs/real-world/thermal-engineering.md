---
title: "Thermal Engineering"
weight: 10
---
{{< katex >}}{{< /katex >}}

# Thermal Engineering

A crowd leaves a theater through three doors in a row: one from the hall, one from the lobby, and one to the street. If the lobby door is narrow, the crowd builds up behind it. Widening the street outside does not help.

Heat leaves a transistor in the same way: through its case, across the joint, and off the heatsink. Each step holds it back. **The useful question is which door is the narrow one.** It is often not the heatsink.

The running example is one channel with ±45 V rails, one output pair, and 100 W into 8 Ω. *Calculated* values come from `tools/thermal/`. *Published* values come from datasheets, an application note, and service manuals. Nothing here has been measured.

## Thermal Resistance

A stream of heat raises the temperature on one side of whatever it passes through:

$$\Delta T = P \times R_{th}$$

It is Ohm's law with other names. Heat in watts takes the place of current, and temperature the place of voltage. Thermal resistance is in degrees per watt, and resistances in series add:

$$T_J = T_{air} + P_{total} R_{SA} + P_{device} (R_{CS} + R_{JC})$$

| Step | Symbol | Decided by | In the running example |
|------|--------|------------|------------------------|
| Junction to case | R<sub>JC</sub> | The transistor's maker | 0.83 °C/W |
| Case to heatsink | R<sub>CS</sub> | Whoever mounts it | 0.36 °C/W |
| Heatsink to air | R<sub>SA</sub> | Size, fins, and airflow | 1.0 °C/W, *assumed* |

The first two steps carry the heat of **one device**. The last carries the heat of **every device on the heatsink**. That difference decides which cure works.

## How Much Heat?

| Condition | Heat, one channel | Heatsink | Case | Junction |
|-----------|-------------------|----------|------|----------|
| Idle, 118 mA | 11 W | 36 °C | 38 °C | 42 °C |
| Sine wave at 1/8 power, 12.5 W | 38 W | 63 °C | 70 °C | 86 °C |
| Worst sine wave into 8 Ω, about 51 W out | 51 W | 76 °C | 86 °C | 107 °C |
| Worst sine wave into 4 Ω | 103 W | 128 °C | 146 °C | **189 °C** |

These are settled temperatures in a 25 °C room, for ideal Class B on a rail that does not sag. A sagging rail would lower the 4 Ω figure. With 10% of sag it would still exceed the 150 °C limit of a typical plastic power transistor.

**One-eighth power is nearly as hot as full power.** At 100 W out, the heat is 43 W. The test for US power ratings begins with an hour at one-eighth of rated power, in still air at 25 °C or more (*published*, 16 CFR 432.3).

Music is much easier. At an average of 1.25 W, *Comparing Architectures* puts the heat at 16 W. A heatsink chosen for music alone is smaller and cheaper, and it relies on nobody playing test tones or a party into 4 Ω.

A loudspeaker can also be harder than a resistor. [Understanding the Load]({{< relref "understanding-the-load" >}}) shows its phase angle raising the heat at the same current.

### The Air Is Not at Room Temperature

The heatsink's air may be inside a cabinet, above a warm transformer, or beneath another amplifier. **Every degree added to the air is added to the junction.** At 40 °C, the worst 8 Ω case rises from 107 °C to 122 °C.

## The Joint

A machined metal surface looks flat and touches its neighbor at only a few points. The rest is air, one of the best insulators there is. Thermal compound fills the gaps.

Most power transistors also need electrical insulation, because the case is the collector or drain. That adds a layer of mica or plastic, and a second surface to fill. The measurements below are onsemi's, from application note AN1040 (*published*). The junction column is for the worst 8 Ω case (*calculated*, with the same 0.83 °C/W inside every package):

| Mounting | Case to heatsink | Junction |
|----------|------------------|----------|
| TO-3, bare metal, compound | 0.1 °C/W | 100 °C |
| TO-3, mica, compound | 0.36 °C/W | 107 °C |
| TO-3, bare metal, dry | 0.5 °C/W | 110 °C |
| TO-3, mica, **dry** | 1.3 °C/W | **131 °C** |
| TO-220, mica, compound | 1.6 °C/W | 139 °C |
| TO-220, mica, **dry** | 3.4 °C/W | **185 °C** |

Two lessons for repair:

- **Mica without compound is the real mistake.** It costs 24 °C in a TO-3 package. The transistor still works, and fails later.
- **Package size is part of the rating.** A smaller package may promise similar watts on its first page. It cannot get them across the joint.

The compound's only job is to fill gaps. Metal in contact conducts far better, so a thin, even film is right and a thick layer is worse.

Soft pads need no compound and are cleaner. Their figures vary widely between types and with pressure, so the one to use is the maker's figure at a realistic pressure.

> **Hazard:** Some older or high-power equipment uses beryllium oxide insulators, which look like ordinary white ceramic. Their **dust** is toxic when breathed. An unidentified ceramic washer should never be filed, sanded, broken, or drilled.

## The Heatsink

A heatsink in still air is a chimney. Air warms between the fins, rises, and draws cool air in below. Three rules follow.

**The fins must be vertical.** Laid flat, the channels no longer draw.

**The fins must not be too close.** The slow layers of air on facing fins meet and block the channel:

{{< circuit caption="Calculated: a heatsink 200 mm wide with fins 40 mm deep, running 40 °C above the air, for three heights." >}}
<svg viewBox="0 0 600 310" width="600" role="img" aria-label="Calculated thermal resistance against fin gap for heatsinks of three heights. Each curve has a shallow minimum and rises steeply when the fins are close together" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<text x="60" y="18" text-anchor="start" fill="currentColor" stroke="none">Thermal resistance, °C/W (lower is better)</text>
<path d="M60 260.0H560" opacity="0.25"/>
<text x="52" y="264" text-anchor="end" fill="currentColor" stroke="none">0</text>
<path d="M60 202.5H560" opacity="0.25"/>
<text x="52" y="206.5" text-anchor="end" fill="currentColor" stroke="none">0.5</text>
<path d="M60 145.0H560" opacity="0.25"/>
<text x="52" y="149" text-anchor="end" fill="currentColor" stroke="none">1</text>
<path d="M60 87.5H560" opacity="0.25"/>
<text x="52" y="91.5" text-anchor="end" fill="currentColor" stroke="none">1.5</text>
<path d="M60 30.0H560" opacity="0.25"/>
<text x="52" y="34" text-anchor="end" fill="currentColor" stroke="none">2</text>
<path d="M60.0 30V260" opacity="0.25"/>
<text x="60" y="278" text-anchor="middle" fill="currentColor" stroke="none">2</text>
<path d="M115.6 30V260" opacity="0.25"/>
<text x="115.6" y="278" text-anchor="middle" fill="currentColor" stroke="none">4</text>
<path d="M171.1 30V260" opacity="0.25"/>
<text x="171.1" y="278" text-anchor="middle" fill="currentColor" stroke="none">6</text>
<path d="M226.7 30V260" opacity="0.25"/>
<text x="226.7" y="278" text-anchor="middle" fill="currentColor" stroke="none">8</text>
<path d="M282.2 30V260" opacity="0.25"/>
<text x="282.2" y="278" text-anchor="middle" fill="currentColor" stroke="none">10</text>
<path d="M337.8 30V260" opacity="0.25"/>
<text x="337.8" y="278" text-anchor="middle" fill="currentColor" stroke="none">12</text>
<path d="M393.3 30V260" opacity="0.25"/>
<text x="393.3" y="278" text-anchor="middle" fill="currentColor" stroke="none">14</text>
<path d="M448.9 30V260" opacity="0.25"/>
<text x="448.9" y="278" text-anchor="middle" fill="currentColor" stroke="none">16</text>
<path d="M504.4 30V260" opacity="0.25"/>
<text x="504.4" y="278" text-anchor="middle" fill="currentColor" stroke="none">18</text>
<path d="M560.0 30V260" opacity="0.25"/>
<text x="560" y="278" text-anchor="middle" fill="currentColor" stroke="none">20</text>
<text x="560" y="300" text-anchor="end" fill="currentColor" stroke="none">Gap between fins, mm</text>
<polyline points="93.3,40.1 98.9,58.0 104.4,73.3 110.0,86.3 115.6,97.2 121.1,106.2 126.7,113.5 132.2,119.3 137.8,123.8 143.3,127.2 148.9,129.6 154.4,131.3 160.0,132.3 165.6,132.8 171.1,132.8 176.7,132.5 182.2,131.8 187.8,131.0 193.3,129.9 198.9,128.7 204.4,127.3 210.0,125.9 215.6,124.4 221.1,122.8 226.7,121.1 232.2,119.5 237.8,117.8 243.3,116.0 248.9,114.3 254.4,112.6 260.0,110.8 265.6,109.1 271.1,107.3 276.7,105.6 282.2,103.8 287.8,102.1 293.3,100.4 298.9,98.6 304.4,96.9 310.0,95.2 315.6,93.5 321.1,91.9 326.7,90.2 332.2,88.6 337.8,86.9 343.3,85.3 348.9,83.7 354.4,82.1 360.0,80.5 365.6,78.9 371.1,77.4 376.7,75.8 382.2,74.3 387.8,72.7 393.3,71.2 398.9,69.7 404.4,68.3 410.0,66.8 415.6,65.3 421.1,63.9 426.7,62.4 432.2,61.0 437.8,59.6 443.3,58.2 448.9,56.8 454.4,55.4 460.0,54.1 465.6,52.7 471.1,51.4 476.7,50.0 482.2,48.7 487.8,47.4 493.3,46.1 498.9,44.8 504.4,43.5 510.0,42.3 515.6,41.0 521.1,39.8 526.7,38.5 532.2,37.3 537.8,36.1 543.3,34.9 548.9,33.7 554.4,32.5 560.0,31.3" stroke="#dc2626" stroke-width="2"/>
<text x="60" y="300" text-anchor="start" fill="#dc2626" stroke="none">50 mm tall</text>
<polyline points="82.2,41.1 87.8,58.3 93.3,74.0 98.9,88.3 104.4,101.1 110.0,112.6 115.6,122.8 121.1,131.7 126.7,139.5 132.2,146.2 137.8,151.9 143.3,156.8 148.9,160.9 154.4,164.3 160.0,167.0 165.6,169.2 171.1,170.9 176.7,172.1 182.2,173.0 187.8,173.6 193.3,173.9 198.9,174.0 204.4,173.9 210.0,173.6 215.6,173.2 221.1,172.7 226.7,172.0 232.2,171.3 237.8,170.6 243.3,169.8 248.9,168.9 254.4,168.0 260.0,167.1 265.6,166.1 271.1,165.1 276.7,164.1 282.2,163.1 287.8,162.1 293.3,161.1 298.9,160.1 304.4,159.1 310.0,158.0 315.6,157.0 321.1,156.0 326.7,155.0 332.2,153.9 337.8,152.9 343.3,151.9 348.9,150.9 354.4,149.9 360.0,148.9 365.6,147.9 371.1,146.9 376.7,145.9 382.2,145.0 387.8,144.0 393.3,143.0 398.9,142.1 404.4,141.1 410.0,140.2 415.6,139.3 421.1,138.3 426.7,137.4 432.2,136.5 437.8,135.6 443.3,134.7 448.9,133.8 454.4,132.9 460.0,132.0 465.6,131.1 471.1,130.3 476.7,129.4 482.2,128.6 487.8,127.7 493.3,126.9 498.9,126.0 504.4,125.2 510.0,124.4 515.6,123.6 521.1,122.7 526.7,121.9 532.2,121.1 537.8,120.3 543.3,119.6 548.9,118.8 554.4,118.0 560.0,117.2" stroke="#2563eb" stroke-width="2"/>
<text x="160" y="300" text-anchor="start" fill="#2563eb" stroke="none">100 mm tall</text>
<polyline points="65.6,30.3 71.1,44.7 76.7,58.9 82.2,72.4 87.8,85.4 93.3,97.5 98.9,108.8 104.4,119.2 110.0,128.7 115.6,137.4 121.1,145.2 126.7,152.3 132.2,158.5 137.8,164.1 143.3,169.0 148.9,173.3 154.4,177.0 160.0,180.2 165.6,182.9 171.1,185.1 176.7,187.0 182.2,188.5 187.8,189.7 193.3,190.6 198.9,191.3 204.4,191.8 210.0,192.1 215.6,192.2 221.1,192.2 226.7,192.1 232.2,191.9 237.8,191.6 243.3,191.2 248.9,190.7 254.4,190.2 260.0,189.7 265.6,189.1 271.1,188.5 276.7,187.9 282.2,187.2 287.8,186.6 293.3,185.9 298.9,185.2 304.4,184.5 310.0,183.8 315.6,183.0 321.1,182.3 326.7,181.6 332.2,180.9 337.8,180.1 343.3,179.4 348.9,178.7 354.4,177.9 360.0,177.2 365.6,176.5 371.1,175.8 376.7,175.0 382.2,174.3 387.8,173.6 393.3,172.9 398.9,172.2 404.4,171.5 410.0,170.8 415.6,170.1 421.1,169.4 426.7,168.7 432.2,168.1 437.8,167.4 443.3,166.7 448.9,166.1 454.4,165.4 460.0,164.7 465.6,164.1 471.1,163.4 476.7,162.8 482.2,162.1 487.8,161.5 493.3,160.9 498.9,160.3 504.4,159.6 510.0,159.0 515.6,158.4 521.1,157.8 526.7,157.2 532.2,156.6 537.8,156.0 543.3,155.4 548.9,154.8 554.4,154.2 560.0,153.6" stroke="#16a34a" stroke-width="2"/>
<text x="260" y="300" text-anchor="start" fill="#16a34a" stroke="none">150 mm tall</text>
</svg>
{{< /circuit >}}

The best gap is about 6 to 8 mm. At 3 mm there are far more fins, and the result is more than twice as bad. Closely spaced fins belong with a **fan**, so a heatsink from a computer makes a poor one for a silent amplifier.

**Height helps less than width.** Doubling the height from 50 to 100 mm improves the result by a third, not a half, because the upper part sits in air that is already warm.

### Two Smaller Effects

- **A dark or anodized surface radiates.** In the model that is about a fifth of the heat. Shiny bare metal would be about a quarter worse. Any color of paint or anodizing works, because the radiation is infrared.
- **Heatsinks improve as they get hotter.** The 100 mm example has 1.3 °C/W at a 10 °C rise and 0.76 °C/W at 40 °C. A quoted figure means little without its temperature rise.

## Which Part to Improve

Take the hardest case: 4 Ω, with 40 °C air.

| Change | Heatsink | Junction |
|--------|----------|----------|
| As it is | 143 °C | 204 °C |
| Two output pairs | 143 °C | 173 °C |
| Twice the heatsink | 91 °C | 152 °C |
| Both | 91 °C | **122 °C** |

**More transistors do nothing for the heatsink, and a bigger heatsink does nothing for the gap between it and the junction.** Neither change is enough here on its own.

Extra pairs bring other benefits: less current in each device, more [safe operating area]({{< relref "semiconductor-devices" >}}), and lower distortion into low impedances.

### What Temperature Is Acceptable?

- **Junction** — the absolute limit is usually 150 °C for plastic packages and 200 °C for metal ones. A common design target is 125 °C or less. Onsemi's note reports that the failure rate of most silicon parts roughly halves when the junction runs at 135 °C rather than 160 °C.
- **Heatsink** — about 60 °C is a sensible limit if a hand can reach it. To stay there at 1/8 power, the example needs 0.9 °C/W.
- **Neighbors** — electrolytic capacitors age fastest of all. A common rule of thumb doubles their life for each 10 °C cooler.

## Heat Takes Time

{{< circuit caption="Calculated: the worst 8 Ω signal, switched on at a cold start. The time scale is logarithmic." >}}
<svg viewBox="0 0 600 325" width="600" role="img" aria-label="Calculated warm-up on a logarithmic time scale. The junction rises about 20 degrees within seconds, the case follows, and the heatsink takes over half an hour to settle" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<text x="60" y="18" text-anchor="start" fill="currentColor" stroke="none">Temperature, starting at 25 °C</text>
<path d="M60 270.0H560" opacity="0.25"/>
<text x="52" y="274" text-anchor="end" fill="currentColor" stroke="none">0 °C</text>
<path d="M60 230.0H560" opacity="0.25"/>
<text x="52" y="234" text-anchor="end" fill="currentColor" stroke="none">20 °C</text>
<path d="M60 190.0H560" opacity="0.25"/>
<text x="52" y="194" text-anchor="end" fill="currentColor" stroke="none">40 °C</text>
<path d="M60 150.0H560" opacity="0.25"/>
<text x="52" y="154" text-anchor="end" fill="currentColor" stroke="none">60 °C</text>
<path d="M60 110.0H560" opacity="0.25"/>
<text x="52" y="114" text-anchor="end" fill="currentColor" stroke="none">80 °C</text>
<path d="M60 70.0H560" opacity="0.25"/>
<text x="52" y="74" text-anchor="end" fill="currentColor" stroke="none">100 °C</text>
<path d="M60 30.0H560" opacity="0.25"/>
<text x="52" y="34" text-anchor="end" fill="currentColor" stroke="none">120 °C</text>
<path d="M60.0 30V270" opacity="0.25"/>
<text x="60" y="288" text-anchor="middle" fill="currentColor" stroke="none">10 ms</text>
<path d="M145.4 30V270" opacity="0.25"/>
<text x="145.4" y="288" text-anchor="middle" fill="currentColor" stroke="none">100 ms</text>
<path d="M230.7 30V270" opacity="0.25"/>
<text x="230.7" y="288" text-anchor="middle" fill="currentColor" stroke="none">1 s</text>
<path d="M316.1 30V270" opacity="0.25"/>
<text x="316.1" y="288" text-anchor="middle" fill="currentColor" stroke="none">10 s</text>
<path d="M382.5 30V270" opacity="0.25"/>
<text x="382.5" y="288" text-anchor="middle" fill="currentColor" stroke="none">1 min</text>
<path d="M467.9 30V270" opacity="0.25"/>
<text x="467.9" y="288" text-anchor="middle" fill="currentColor" stroke="none">10 min</text>
<path d="M534.3 30V270" opacity="0.25"/>
<text x="534.3" y="288" text-anchor="middle" fill="currentColor" stroke="none">1 h</text>
<polyline points="60.0,214.4 63.5,214.2 66.8,214.1 69.7,213.9 72.5,213.7 75.0,213.5 77.4,213.4 79.7,213.2 81.8,213.0 83.8,212.9 85.7,212.7 87.5,212.5 89.2,212.4 90.9,212.2 94.0,211.9 98.2,211.5 101.9,211.1 106.4,210.6 110.5,210.1 114.1,209.6 118.2,209.1 122.5,208.4 126.4,207.9 131.1,207.2 135.2,206.5 139.3,205.9 143.5,205.2 148.9,204.3 152.1,203.8 157.8,202.8 160.4,202.3 165.0,201.5 169.2,200.7 172.9,200.0 177.8,198.9 182.2,197.9 186.1,197.0 189.6,196.1 193.9,195.0 198.6,193.6 202.7,192.3 206.5,191.1 210.5,189.8 214.8,188.3 219.1,186.7 223.4,185.1 227.2,183.6 231.5,182.0 235.9,180.3 239.9,178.8 244.2,177.2 248.4,175.7 252.5,174.3 256.8,172.9 261.0,171.7 265.1,170.5 269.3,169.4 273.5,168.4 277.7,167.4 281.8,166.5 286.1,165.6 290.2,164.7 294.5,163.9 298.7,163.1 302.9,162.3 307.1,161.6 311.3,160.9 315.5,160.2 319.7,159.6 323.9,159.0 328.1,158.5 332.3,158.0 336.5,157.5 340.7,157.0 344.9,156.5 349.1,155.9 353.3,155.4 358.0,154.7 362.0,154.0 366.1,153.2 370.2,152.4 374.6,151.4 378.6,150.4 382.8,149.2 386.9,148.0 391.3,146.5 395.4,145.0 399.6,143.3 403.8,141.4 407.9,139.4 412.2,137.1 416.4,134.7 420.6,132.0 424.8,129.2 429.0,126.1 433.1,122.8 437.3,119.3 441.5,115.6 445.7,111.7 449.9,107.7 454.1,103.5 458.3,99.2 462.5,94.9 466.7,90.5 470.9,86.3 475.1,82.1 479.3,78.1 483.5,74.4 487.7,71.0 491.9,67.9 496.1,65.2 500.3,63.0 504.5,61.1 508.7,59.6 512.9,58.5 517.1,57.7 521.3,57.2 525.5,56.8 529.7,56.6 533.9,56.5 538.1,56.4 542.3,56.4 546.5,56.4 550.7,56.4 554.9,56.4 559.1,56.4" stroke="#dc2626" stroke-width="2"/>
<text x="60" y="312" text-anchor="start" fill="#dc2626" stroke="none">Junction</text>
<polyline points="60.0,220.0 63.5,220.0 66.8,219.9 69.7,219.9 72.5,219.9 75.0,219.9 77.4,219.9 79.7,219.9 81.8,219.9 83.8,219.9 85.7,219.9 87.5,219.9 89.2,219.9 90.9,219.9 94.0,219.9 98.2,219.9 101.9,219.9 106.4,219.9 110.5,219.8 114.1,219.8 118.2,219.8 122.5,219.8 126.4,219.7 131.1,219.7 135.2,219.7 139.3,219.6 143.5,219.6 148.9,219.5 152.1,219.5 157.8,219.4 160.4,219.4 165.0,219.3 169.2,219.2 172.9,219.1 177.8,219.0 182.2,218.9 186.1,218.8 189.6,218.6 193.9,218.5 198.6,218.3 202.7,218.1 206.5,217.9 210.5,217.7 214.8,217.4 219.1,217.1 223.4,216.8 227.2,216.5 231.5,216.1 235.9,215.7 239.9,215.3 244.2,214.8 248.4,214.2 252.5,213.7 256.8,213.1 261.0,212.5 265.1,211.8 269.3,211.1 273.5,210.4 277.7,209.6 281.8,208.8 286.1,208.0 290.2,207.2 294.5,206.4 298.7,205.6 302.9,204.9 307.1,204.2 311.3,203.5 315.5,202.8 319.7,202.2 323.9,201.6 328.1,201.1 332.3,200.6 336.5,200.1 340.7,199.6 344.9,199.1 349.1,198.5 353.3,197.9 358.0,197.2 362.0,196.6 366.1,195.8 370.2,195.0 374.6,194.0 378.6,193.0 382.8,191.8 386.9,190.6 391.3,189.1 395.4,187.5 399.6,185.9 403.8,184.0 407.9,182.0 412.2,179.7 416.4,177.2 420.6,174.6 424.8,171.7 429.0,168.7 433.1,165.4 437.3,161.9 441.5,158.2 445.7,154.3 449.9,150.3 454.1,146.1 458.3,141.8 462.5,137.5 466.7,133.1 470.9,128.9 475.1,124.7 479.3,120.7 483.5,117.0 487.7,113.6 491.9,110.5 496.1,107.8 500.3,105.5 504.5,103.7 508.7,102.2 512.9,101.1 517.1,100.3 521.3,99.7 525.5,99.4 529.7,99.2 533.9,99.1 538.1,99.0 542.3,99.0 546.5,99.0 550.7,98.9 554.9,98.9 559.1,98.9" stroke="#2563eb" stroke-width="2"/>
<text x="150" y="312" text-anchor="start" fill="#2563eb" stroke="none">Case</text>
<polyline points="60.0,220.0 63.5,220.0 66.8,220.0 69.7,220.0 72.5,220.0 75.0,220.0 77.4,220.0 79.7,220.0 81.8,220.0 83.8,220.0 85.7,220.0 87.5,220.0 89.2,220.0 90.9,220.0 94.0,220.0 98.2,220.0 101.9,220.0 106.4,220.0 110.5,220.0 114.1,220.0 118.2,220.0 122.5,220.0 126.4,220.0 131.1,220.0 135.2,220.0 139.3,220.0 143.5,220.0 148.9,220.0 152.1,220.0 157.8,220.0 160.4,220.0 165.0,220.0 169.2,220.0 172.9,220.0 177.8,220.0 182.2,220.0 186.1,220.0 189.6,220.0 193.9,220.0 198.6,220.0 202.7,220.0 206.5,220.0 210.5,220.0 214.8,220.0 219.1,220.0 223.4,220.0 227.2,220.0 231.5,220.0 235.9,220.0 239.9,220.0 244.2,220.0 248.4,219.9 252.5,219.9 256.8,219.9 261.0,219.9 265.1,219.9 269.3,219.8 273.5,219.8 277.7,219.8 281.8,219.7 286.1,219.7 290.2,219.6 294.5,219.5 298.7,219.4 302.9,219.3 307.1,219.2 311.3,219.0 315.5,218.8 319.7,218.6 323.9,218.4 328.1,218.1 332.3,217.8 336.5,217.4 340.7,217.0 344.9,216.6 349.1,216.1 353.3,215.6 358.0,214.9 362.0,214.2 366.1,213.5 370.2,212.7 374.6,211.7 378.6,210.7 382.8,209.5 386.9,208.3 391.3,206.8 395.4,205.3 399.6,203.6 403.8,201.7 407.9,199.7 412.2,197.5 416.4,195.0 420.6,192.4 424.8,189.6 429.0,186.5 433.1,183.3 437.3,179.9 441.5,176.2 445.7,172.3 449.9,168.3 454.1,164.1 458.3,159.9 462.5,155.6 466.7,151.3 470.9,147.1 475.1,142.9 479.3,139.0 483.5,135.3 487.7,131.9 491.9,128.9 496.1,126.2 500.3,124.0 504.5,122.1 508.7,120.7 512.9,119.6 517.1,118.8 521.3,118.2 525.5,117.9 529.7,117.6 533.9,117.5 538.1,117.5 542.3,117.4 546.5,117.4 550.7,117.4 554.9,117.4 559.1,117.4" stroke="#16a34a" stroke-width="2"/>
<text x="220" y="312" text-anchor="start" fill="#16a34a" stroke="none">Heatsink</text>
</svg>
{{< /circuit >}}

| Time after switching on | Junction | Case | Heatsink |
|-------------------------|----------|------|----------|
| 1 second | 44 °C | 27 °C | 25 °C |
| 1 minute | **60 °C** | 39 °C | **30 °C** |
| 10 minutes | 90 °C | 68 °C | 59 °C |
| 1 hour | 107 °C | 85 °C | 76 °C |

After a minute the heatsink feels cool, and the junction is already 30 °C hotter than it. **A cool heatsink does not show a cool transistor.** With a badly mounted transistor the gap is larger still, and the heatsink gives no sign of it: the same heat arrives in the end.

Three consequences:

- **Bias must be set after the wait the manual specifies.** The heatsink takes most of an hour to settle, so a setting made too early drifts.
- **Short tests prove little.** Ten minutes reaches only about two-thirds of the heatsink's final rise.
- **Short overloads do not spread.** In the first hundredth of a second, almost no heat has left the package. A larger heatsink cannot save a transistor from a shorted output.

### Within One Cycle

At low frequencies the junction follows the music. At 51 W out, its temperature swings by about 7 °C in each cycle at 20 Hz, 4 °C at 100 Hz, and 0.5 °C at 1 kHz. Each device's gain and base voltage follow. That is one source of low-frequency distortion, and more output pairs reduce it.

The split of the 0.83 °C/W into fast and slow parts is *assumed*. It was chosen to agree with the 100 ms limit in the 2SC3857's datasheet.

## In the Three Amplifiers

None of the manuals gives a thermal resistance. They do show how each maker arranged the heat:

| | Marantz 2275 | Onkyo A-8170 | Carver M-500t |
|---|--------------|--------------|----------------|
| Heatsinks | Finned, along both sides of the chassis | One, inside the case, vertical fins, shared by both channels | Three listed, of two types |
| Output devices per channel | One pair | One pair | Two pairs |
| Worst sine wave into 8 Ω, per channel | 56 W | 69 W | Lower than its power suggests; see below |
| Thermal cutout | Not found | Thermal fuse in the transformer | Thermal fuse in the transformer; brackets for two thermal relays |

The heat figures are *calculated* for ideal Class B, from the unloaded rails of 47 V and 52 V. Rail sag lowers them.

**The Marantz** has a separate finned heatsink on each side, probably one for each channel (*inferred* from the photograph on page 36). Each warms only its own channel.

**The Onkyo** has one row of four output transistors, with a small bias sensor between each pair (page 6). That is the arrangement [Bias Networks]({{< relref "bias-networks" >}}) recommends. Sharing one heatsink means that a loud channel warms the quiet one. Its manual asks for two things before the bias is set: a **15 mm gap** under the amplifier for air, and **no breeze**. Both would change the heatsink's temperature.

**The Carver** gives 200 W per channel from a 10.5 kg amplifier (*published*). Two features make that possible. Its [switched rails]({{< relref "class-g-and-h" >}}) make less heat with music, and two pairs share what remains. The parts list has eight identical mica insulators, which matches eight output transistors. It also lists "Fittings (Thermal Relay)", so something appears to watch the temperature. Which circuit those relays open has not been traced.

## Measuring Temperature

> **Hazard:** The case of a power transistor is usually its collector, at full rail voltage. A bare thermocouple or a metal probe on it connects the meter to that rail. Attach the sensor with the power off and the reservoirs discharged, use insulating tape, and keep hands clear while it runs. Heatsinks can burn, and in some amplifiers they are live too.

1. **Tape a thermocouple** to the heatsink beside a transistor, and another to the transistor's case.
2. **Set a known heat.** At idle, heat is the rail-to-rail voltage times the bias current. With a signal, it is the supply's DC power less the output power.
3. **Wait** until the reading changes by less than a degree in five minutes.
4. **Calculate:**

$$R_{SA} = \frac{T_{sink} - T_{air}}{P_{total}} \qquad R_{CS} = \frac{T_{case} - T_{sink}}{P_{device}} \qquad T_J = T_{case} + P_{device} R_{JC}$$

A single case-to-heatsink reading has a large error, because the case is not at one temperature. **Comparing matched transistors is more reliable.** At the same heat, one that is 10 °C hotter than its partners probably has a mounting fault.

Infrared thermometers misread shiny metal, often by tens of degrees. A patch of matte tape gives a surface that can be trusted.

## Failure Modes

| Symptom | Likely cause, and why | What to measure |
|---------|-----------------------|-----------------|
| One transistor much hotter than its twin | Dry or cracked compound, loose screw, or grit under the insulator; or it carries more current | Case temperatures, then the voltage across each emitter resistor |
| Transistor fails, heatsink only warm | A poor joint: the junction was far hotter than the heatsink showed | The mounting, before fitting the new part |
| Shuts off after an hour, recovers when cool | A thermal cutout doing its job; blocked vents or high bias | Bias, airflow, heatsink temperature |
| Hot at idle in one channel | Bias too high, or oscillation | Bias voltage; output on an oscilloscope |
| Blows a fuse at once after a repair | Insulator pierced by a burr or left out | Resistance from collector to heatsink, power off |
| Bias drifts with the weather or the shelf | Poor airflow, or a sensor that is loose | Bias against heatsink temperature |
| Dead for good after overheating | A one-time thermal fuse in the transformer has opened | Primary winding resistance, unplugged |

A symptom suggests where to measure. It is not a diagnosis.

> **Hazard:** A thermal fuse is a fire-safety part. Bypassing it, even for a test, removes the last protection against an overheated transformer.

### Mounting a Power Transistor

1. **Disconnect the mains, and discharge and measure the reservoirs.**
2. **Clean both surfaces** down to bare metal or anodizing. Remove all of the old compound.
3. **Feel for burrs** around each hole. A burr lifts the transistor and can pierce the insulator.
4. **Replace the insulator** with the same shape and type. Old mica splits and cracks when lifted.
5. **Apply a thin, even film** of compound to both sides of a mica washer. A soft pad gets none unless its maker says so.
6. **Fit the insulating bushes**, so that the screws cannot touch the collector.
7. **Tighten evenly** to the maker's torque, in turns for a two-screw package. Too loose raises the resistance. Too tight can bend a tab or crack the chip.
8. **Check for an open circuit** from collector to heatsink, before soldering if possible.
9. **Reattach the bias sensor**, with fresh compound.
10. **Compare case temperatures** after the first warm-up.

*Continues in [Protection Circuits]({{< relref "protection-circuits" >}}) and [Reliability and Component Selection]({{< relref "reliability-and-component-selection" >}}).*

## Sources

- Bill Roehr, [*Mounting Considerations for Power Semiconductors*](https://www.onsemi.com/pub/Collateral/AN1040-D.PDF), application note AN1040/D, onsemi: Table 1, mounting practice, and failure rates
- US Federal Trade Commission, [16 CFR 432.3](https://www.law.cornell.edu/cfr/text/16/432.3), standard test conditions for amplifier power ratings
- Sanken, 2SC3857 datasheet, and onsemi, [MJ15003 datasheet](https://www.onsemi.com/pdf/datasheet/mj15003-d.pdf): junction limits and thermal resistance
- A. Bar-Cohen and W. M. Rohsenow, "Thermally Optimum Spacing of Vertical, Natural Convection Cooled, Parallel Plates", *Journal of Heat Transfer*, vol. 106, 1984: the fin model's formula, not read directly for this page
- *Marantz Service Manual, Model 2275*, page 36; *Onkyo Service Manual, Model A-8170*, pages 4, 6, and 7; *Carver M-500t Service Manual*, pages 2, 10, and 11
- Further reading, not yet reviewed for this page: Douglas Self, *Audio Power Amplifier Design*, on thermal design

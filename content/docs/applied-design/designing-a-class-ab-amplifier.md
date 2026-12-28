---
title: "Designing a Class AB Amplifier"
weight: 40
---
{{< katex >}}{{< /katex >}}

# Designing a Class AB Amplifier

An architect's drawing of a house looks finished long before anyone has stood in a doorway. The numbers agree, the rooms fit, and the staircase still meets a beam.

This chapter takes the running example of the whole book, 100 W into 8 Ω from 1 V, and makes one complete circuit of it. Each earlier chapter supplies a part. Then the circuit is simulated as a whole, and it meets a beam or two.

> **This amplifier has not been built.** It is a design on paper and in a simulator. The numbers below show what to expect, and where to look when a real one disagrees.

> **Hazard:** The supply described here holds more than 100 V between rails, with enough energy to weld a tool. The mains side can kill. Read [Electrical Safety]({{< relref "electrical-safety" >}}) first. This page explains a design, and is not a set of building instructions.

*Calculated* values come from formulas in the earlier chapters. *Simulated* values come from ngspice 47 with onsemi's device models, some of them corrected as described below. The netlist and test script are in `simulations/class-ab/`. Nothing here has been measured.

## Requirements

| Requirement | Value | Why |
|-------------|-------|-----|
| Power | 100 W into 8 Ω, both channels | The book's example |
| Input | 1 V RMS | Gain of 28.3 |
| Load | 8 Ω loudspeaker; 4 Ω at reduced level | Decides the output stage |
| Distortion | Below 0.01%, 20 Hz to 20 kHz | A sensible goal for this circuit |
| Stability | No oscillation into any passive load | Cables and loudspeakers vary |
| Faults | Survives a shorted output long enough to disconnect | It will happen |
| Parts | In production, from known makers | [Counterfeits]({{< relref "reliability-and-component-selection" >}}) |

## Working Backward from the Loudspeaker

The design starts at the output, because each stage sets the task of the one before it.

### 1. The Supply

100 W into 8 Ω needs 40 V and 5 A at the peak. *Power Supplies* showed that rails of 45 V at idle are not enough, since they sag. A **35-0-35 V, 300 VA** transformer gives 51.7 V at idle and 47.1 V with one channel at full power (*calculated*).

- **Reservoirs:** 10,000 µF each, rated **80 V**. With the mains 10% high, the rails reach 57 V.
- **Soft start:** 10 Ω for at least 0.2 s, as in [Power Sequencing]({{< relref "power-sequencing" >}}). A larger transformer needs the sum repeated.

### 2. The Output Devices

One pair could deliver 5 A. **Two pairs** are used, for the reason given in [Protection Circuits]({{< relref "protection-circuits" >}}): a loudspeaker's current and voltage do not peak together.

The MJL3281A and MJL1302A are rated for 260 V, 15 A, and 200 W, with at least 4 A at 50 V for one second (*published*). Their gain hardly changes up to 5 A, which the older parts in the case studies cannot match.

Emitter resistors are 0.22 Ω. The idle target is 26 mV across each, or 118 mA per pair.

### 3. The Heatsink

| Condition, one channel | Heat (*simulated*) | Heatsink at 0.5 °C/W |
|------------------------|------|---------|
| Idle | 27 W | 38 °C |
| 12.5 W, loud music | 49 W | 49 °C |
| 50 W sine, about the worst | 62 W | 56 °C |

Each channel needs **0.5 °C/W**, starting from 25 °C air. That is a large heatsink. About half of the heat at ordinary levels is the price of the idle current.

### 4. The Drivers

At 5 A, two output devices with a gain of about 100 need 50 mA between them. MJE15032 and MJE15033 supply it, with 100 Ω between their emitters to keep 11 mA flowing. Each gives off about 0.7 W. They share **the main heatsink**, for a reason that comes later.

{{< circuit caption="The output half. The V-I limiter and the diodes to each rail are left out here." >}}
<svg viewBox="0 0 720 415" width="720" role="img" aria-label="Drivers, two pairs of output transistors, emitter resistors, Zobel network, output coil, and relay" fill="none" stroke="currentColor" stroke-width="1.4" font-family="Helvetica,Arial,sans-serif" font-size="11">
<path d="M150 30L400 30"/>
<text x="406" y="34" text-anchor="start" fill="currentColor" stroke="none">+ rail</text>
<path d="M150 400L400 400"/>
<text x="406" y="404" text-anchor="start" fill="currentColor" stroke="none">− rail</text>
<text x="6" y="94" text-anchor="start" fill="currentColor" stroke="none">From Q7</text>
<path d="M56 90L71.0 90"/>
<path d="M101.0 90L116 90"/>
<rect x="71.0" y="85" width="30" height="10"/>
<text x="86.0" y="80" text-anchor="middle" fill="currentColor" stroke="none">47 Ω</text>
<path d="M116 90L154 90"/>
<text x="6" y="344" text-anchor="start" fill="currentColor" stroke="none">From Q9</text>
<path d="M56 340L71.0 340"/>
<path d="M101.0 340L116 340"/>
<rect x="71.0" y="335" width="30" height="10"/>
<text x="86.0" y="330" text-anchor="middle" fill="currentColor" stroke="none">47 Ω</text>
<path d="M116 340L154 340"/>
<path d="M170 77V103M154 90H170M170 85L188 74V66M170 95L188 106V114"/>
<path d="M188 106l-9 -1.5l4.5 -7z" fill="currentColor"/>
<text x="196" y="94" text-anchor="start" fill="currentColor" stroke="none">Q11</text>
<path d="M188 30L188 66"/>
<path d="M188 114L188 140"/>
<path d="M170 327V353M154 340H170M170 335L188 324V316M170 345L188 356V364"/>
<path d="M173 333l9 -1.5l-4.5 -6z" fill="currentColor"/>
<text x="196" y="344" text-anchor="start" fill="currentColor" stroke="none">Q12</text>
<path d="M188 364L188 400"/>
<path d="M188 316L188 290"/>
<path d="M188 140L188 200.0"/>
<path d="M188 230.0L188 290"/>
<rect x="183" y="200.0" width="10" height="30"/>
<text x="178" y="219.0" text-anchor="end" fill="currentColor" stroke="none">100 Ω</text>
<path d="M188 160L224 160"/>
<path d="M188 270L224 270"/>
<path d="M224 160V212.0M214 212.0H234M214 218.0H234M224 218.0V270"/>
<text x="238" y="219.0" text-anchor="start" fill="currentColor" stroke="none">1 µF</text>
<circle cx="188" cy="160" r="2.8" fill="currentColor" stroke="none"/>
<circle cx="188" cy="270" r="2.8" fill="currentColor" stroke="none"/>
<circle cx="188" cy="140" r="2.8" fill="currentColor" stroke="none"/>
<circle cx="188" cy="290" r="2.8" fill="currentColor" stroke="none"/>
<path d="M188 140L236.0 140"/>
<path d="M266.0 140L314 140"/>
<rect x="236.0" y="135" width="30" height="10"/>
<text x="251.0" y="130" text-anchor="middle" fill="currentColor" stroke="none">2.2 Ω</text>
<path d="M188 290L236.0 290"/>
<path d="M266.0 290L314 290"/>
<rect x="236.0" y="285" width="30" height="10"/>
<text x="251.0" y="308" text-anchor="middle" fill="currentColor" stroke="none">2.2 Ω</text>
<path d="M330 127V153M314 140H330M330 135L348 124V116M330 145L348 156V164"/>
<path d="M348 156l-9 -1.5l4.5 -7z" fill="currentColor"/>
<text x="356" y="144" text-anchor="start" fill="currentColor" stroke="none">Q13, Q14</text>
<path d="M348 30L348 116"/>
<path d="M348 164L348 174.5"/>
<path d="M348 204.5L348 215"/>
<rect x="343" y="174.5" width="10" height="30"/>
<text x="358" y="193.5" text-anchor="start" fill="currentColor" stroke="none">0.22 Ω</text>
<path d="M330 277V303M314 290H330M330 285L348 274V266M330 295L348 306V314"/>
<path d="M333 283l9 -1.5l-4.5 -6z" fill="currentColor"/>
<text x="356" y="294" text-anchor="start" fill="currentColor" stroke="none">Q15, Q16</text>
<path d="M348 314L348 400"/>
<path d="M348 215L348 225.5"/>
<path d="M348 255.5L348 266"/>
<rect x="343" y="225.5" width="10" height="30"/>
<text x="358" y="244.5" text-anchor="start" fill="currentColor" stroke="none">0.22 Ω</text>
<circle cx="348" cy="215" r="2.8" fill="currentColor" stroke="none"/>
<path d="M348 215L560 215"/>
<circle cx="430" cy="215" r="2.8" fill="currentColor" stroke="none"/>
<path d="M430 215L430 185"/>
<text x="430" y="178" text-anchor="middle" fill="#2563eb" stroke="none">To feedback</text>
<circle cx="470" cy="215" r="2.8" fill="currentColor" stroke="none"/>
<path d="M470 215L470 227.5"/>
<path d="M470 257.5L470 270"/>
<rect x="465" y="227.5" width="10" height="30"/>
<text x="480" y="246.5" text-anchor="start" fill="currentColor" stroke="none">10 Ω</text>
<path d="M470 270V287.0M460 287.0H480M460 293.0H480M470 293.0V310"/>
<text x="484" y="294.0" text-anchor="start" fill="currentColor" stroke="none">0.1 µF</text>
<path d="M460 310H480M464 314H476M468 318H472"/>
<path d="M560 215c0 -10 12 -10 12 0c0 -10 12 -10 12 0c0 -10 12 -10 12 0c0 -10 12 -10 12 0"/>
<circle cx="550" cy="215" r="2.8" fill="currentColor" stroke="none"/>
<circle cx="618" cy="215" r="2.8" fill="currentColor" stroke="none"/>
<path d="M608 215L640 215"/>
<path d="M550 215L550 185"/>
<path d="M550 185L569.0 185"/>
<path d="M599.0 185L618 185"/>
<rect x="569.0" y="180" width="30" height="10"/>
<text x="584.0" y="175" text-anchor="middle" fill="currentColor" stroke="none">10 Ω</text>
<path d="M618 185L618 215"/>
<text x="584" y="236" text-anchor="middle" fill="currentColor" stroke="none">2 µH</text>
<circle cx="640" cy="215" r="2.8" fill="currentColor" stroke="none"/>
<path d="M640 215L664 204"/>
<circle cx="668" cy="215" r="2.8" fill="currentColor" stroke="none"/>
<path d="M668 215L684 215"/>
<text x="654" y="236" text-anchor="middle" fill="currentColor" stroke="none">Relay</text>
<path d="M684 206V224H693L706 236V194L693 206Z"/>
</svg>
{{< /circuit >}}

### 5. The Voltage Stage

It must swing 42 V each way at a few milliamps, with little capacitance of its own. The PZTA92 and PZTA42 suit this: 300 V and a few picofarads, in a surface-mount package.

- **5.3 mA** from a current source is several times what the drivers ask for.
- **A follower, Q6,** in front of it keeps the input stage from being loaded.
- **Q8** (not drawn) limits its current to about 12 mA. Without that, the V-I limiter would destroy it.

### 6. The Input Pair and Compensation

| Choice | Value | Reason |
|--------|-------|--------|
| Tail current | 2 mA | Slew rate |
| Emitter resistors | 100 Ω | Linear input, and g<sub>m</sub> of 7.9 mS |
| Current mirror | 68 Ω each side | Balance, and twice the gain |
| Miller capacitor | 100 pF | Crossover near 450 kHz |

$$ f_c = \frac{g_m}{2\pi C G} = \frac{7.9\text{ mS}}{2\pi \times 100\text{ pF} \times 28.3} \approx 444\text{ kHz} $$

The slew rate is 2 mA divided by 100 pF, about 20 V/µs. Full power at 20 kHz needs 5.

### 7. Feedback and Input

The feedback network is the book's usual 22 kΩ and 806 Ω, with 220 µF. **The input resistor is also 22 kΩ.** Both sides of the input pair then see the same resistance at DC, and their base currents cancel. Earlier chapters assumed an input impedance of 47 kΩ. That would leave about 30 mV of offset.

{{< circuit caption="The voltage half. Points marked A are joined. The LED holds both current sources steady. Q8 and small parts are left out." >}}
<svg viewBox="0 0 750 455" width="750" role="img" aria-label="Input pair with mirror, follower and voltage stage with Miller capacitor, bias spreader, current sources, and feedback network" fill="none" stroke="currentColor" stroke-width="1.4" font-family="Helvetica,Arial,sans-serif" font-size="11">
<path d="M100 40L640 40"/>
<path d="M100 440L640 440"/>
<text x="646" y="44" text-anchor="start" fill="currentColor" stroke="none">+ rail</text>
<text x="646" y="444" text-anchor="start" fill="currentColor" stroke="none">− rail</text>
<text x="6" y="239" text-anchor="start" fill="currentColor" stroke="none">In</text>
<path d="M22 235H39.0M39.0 225V245M45.0 225V245M45.0 235H62"/>
<text x="42.0" y="221" text-anchor="middle" fill="currentColor" stroke="none">2.2 µF</text>
<path d="M74 235L89.0 235"/>
<path d="M119.0 235L134 235"/>
<rect x="89.0" y="230" width="30" height="10"/>
<text x="104.0" y="225" text-anchor="middle" fill="currentColor" stroke="none">1 kΩ</text>
<path d="M62 235L74 235"/>
<path d="M134 235L154 235"/>
<circle cx="70" cy="235" r="2.8" fill="currentColor" stroke="none"/>
<path d="M70 235L70 247.5"/>
<path d="M70 277.5L70 290"/>
<rect x="65" y="247.5" width="10" height="30"/>
<text x="60" y="266.5" text-anchor="end" fill="currentColor" stroke="none">22 kΩ</text>
<path d="M60 290H80M64 294H76M68 298H72"/>
<path d="M170 222V248M154 235H170M170 230L188 219V211M170 240L188 251V259"/>
<path d="M188 251l-9 -1.5l4.5 -7z" fill="currentColor"/>
<text x="196" y="239" text-anchor="start" fill="currentColor" stroke="none">Q1</text>
<path d="M290 222V248M306 235H290M290 230L272 219V211M290 240L272 251V259"/>
<path d="M272 251l9 -1.5l-4.5 -7z" fill="currentColor"/>
<text x="264" y="239" text-anchor="end" fill="currentColor" stroke="none">Q2</text>
<path d="M188 259L188 264.5"/>
<path d="M188 294.5L188 300"/>
<rect x="183" y="264.5" width="10" height="30"/>
<text x="178" y="283.5" text-anchor="end" fill="currentColor" stroke="none">100 Ω</text>
<path d="M272 259L272 264.5"/>
<path d="M272 294.5L272 300"/>
<rect x="267" y="264.5" width="10" height="30"/>
<text x="282" y="283.5" text-anchor="start" fill="currentColor" stroke="none">100 Ω</text>
<path d="M188 300L272 300"/>
<circle cx="230" cy="300" r="2.8" fill="currentColor" stroke="none"/>
<path d="M230 300L230 326"/>
<path d="M212 337V363M196 350H212M212 345L230 334V326M212 355L230 366V374"/>
<path d="M230 366l-9 -1.5l4.5 -7z" fill="currentColor"/>
<text x="238" y="354" text-anchor="start" fill="currentColor" stroke="none">Q3, 2 mA</text>
<path d="M230 374L230 392.0"/>
<path d="M230 422.0L230 440"/>
<rect x="225" y="392.0" width="10" height="30"/>
<text x="240" y="411.0" text-anchor="start" fill="currentColor" stroke="none">560 Ω</text>
<path d="M110 305L110 312.5"/>
<path d="M110 342.5L110 350"/>
<rect x="105" y="312.5" width="10" height="30"/>
<text x="120" y="331.5" text-anchor="start" fill="currentColor" stroke="none">22 kΩ</text>
<path d="M110 305L110 300"/>
<path d="M102 300L118 300"/>
<text x="122" y="304" text-anchor="start" fill="currentColor" stroke="none">0 V</text>
<circle cx="110" cy="350" r="2.8" fill="currentColor" stroke="none"/>
<path d="M110 350L196 350"/>
<path d="M110 350V389.0M110 401.0V440M103 389.0H117L110 401.0ZM103 401.0H117"/>
<path d="M120 392.0l8 -6M120 399.0l8 -6"/>
<text x="134" y="392" text-anchor="start" fill="currentColor" stroke="none">LED</text>
<text x="98" y="354" text-anchor="end" fill="#2563eb" stroke="none">A</text>
<path d="M206 97V123M222 110H206M206 105L188 94V86M206 115L188 126V134"/>
<path d="M203 103l-9 -1.5l4.5 -6z" fill="currentColor"/>
<text x="180" y="114" text-anchor="end" fill="currentColor" stroke="none">Q5</text>
<path d="M254 97V123M238 110H254M254 105L272 94V86M254 115L272 126V134"/>
<path d="M257 103l9 -1.5l-4.5 -6z" fill="currentColor"/>
<text x="280" y="114" text-anchor="start" fill="currentColor" stroke="none">Q4</text>
<path d="M222 110L238 110"/>
<circle cx="230" cy="110" r="2.8" fill="currentColor" stroke="none"/>
<path d="M230 110L230 148L272 148"/>
<circle cx="272" cy="148" r="2.8" fill="currentColor" stroke="none"/>
<path d="M188 40L188 48.0"/>
<path d="M188 78.0L188 86"/>
<rect x="183" y="48.0" width="10" height="30"/>
<text x="178" y="67.0" text-anchor="end" fill="currentColor" stroke="none">68 Ω</text>
<path d="M272 40L272 48.0"/>
<path d="M272 78.0L272 86"/>
<rect x="267" y="48.0" width="10" height="30"/>
<text x="282" y="67.0" text-anchor="start" fill="currentColor" stroke="none">68 Ω</text>
<path d="M188 134L188 211"/>
<path d="M272 134L272 211"/>
<circle cx="188" cy="180" r="2.8" fill="currentColor" stroke="none"/>
<path d="M188 180L384 180"/>
<path d="M400 167V193M384 180H400M400 175L418 164V156M400 185L418 196V204"/>
<path d="M403 173l9 -1.5l-4.5 -6z" fill="currentColor"/>
<text x="426" y="184" text-anchor="start" fill="currentColor" stroke="none">Q6</text>
<path d="M418 204L418 208"/>
<path d="M408 208H428M412 212H424M416 216H420"/>
<path d="M418 40L418 75.0"/>
<path d="M418 105.0L418 140"/>
<rect x="413" y="75.0" width="10" height="30"/>
<text x="408" y="94.0" text-anchor="end" fill="currentColor" stroke="none">2.2 kΩ</text>
<path d="M418 140L418 156"/>
<circle cx="418" cy="140" r="2.8" fill="currentColor" stroke="none"/>
<path d="M418 140L506 140"/>
<path d="M522 127V153M506 140H522M522 135L540 124V116M522 145L540 156V164"/>
<path d="M525 133l9 -1.5l-4.5 -6z" fill="currentColor"/>
<text x="548" y="144" text-anchor="start" fill="currentColor" stroke="none">Q7</text>
<path d="M540 40L540 63.0"/>
<path d="M540 93.0L540 116"/>
<rect x="535" y="63.0" width="10" height="30"/>
<text x="550" y="82.0" text-anchor="start" fill="currentColor" stroke="none">47 Ω</text>
<path d="M540 164L540 266"/>
<circle cx="360" cy="180" r="2.8" fill="currentColor" stroke="none"/>
<path d="M360 180L360 238L440 238" stroke="#dc2626"/>
<path d="M440 238H457.0M457.0 228V248M463.0 228V248M463.0 238H480" stroke="#dc2626"/>
<text x="460.0" y="224" text-anchor="middle" fill="#dc2626" stroke="none">100 pF</text>
<path d="M480 238L540 238" stroke="#dc2626"/>
<circle cx="540" cy="238" r="2.8" fill="currentColor" stroke="none"/>
<path d="M522 277V303M506 290H522M522 285L540 274V266M522 295L540 306V314" stroke="#16a34a"/>
<path d="M540 306l-9 -1.5l4.5 -7z" stroke="#16a34a" fill="#16a34a"/>
<text x="546" y="294" text-anchor="start" fill="#16a34a" stroke="none">Q10</text>
<text x="546" y="307" text-anchor="start" fill="#16a34a" stroke="none">on the heatsink</text>
<circle cx="540" cy="255" r="2.8" fill="currentColor" stroke="none"/>
<circle cx="540" cy="332" r="2.8" fill="currentColor" stroke="none"/>
<path d="M540 255L486 255" stroke="#16a34a"/>
<path d="M486 255L486 258.0" stroke="#16a34a"/>
<path d="M486 287.0L486 290" stroke="#16a34a"/>
<rect x="481" y="258.0" width="10" height="29.0" stroke="#16a34a"/>
<text x="476" y="276.5" text-anchor="end" fill="#16a34a" stroke="none">3.3 kΩ</text>
<path d="M486 290L506 290" stroke="#16a34a"/>
<path d="M486 290L486 296.0" stroke="#16a34a"/>
<path d="M486 326.0L486 332" stroke="#16a34a"/>
<rect x="481" y="296.0" width="10" height="30" stroke="#16a34a"/>
<text x="476" y="315.0" text-anchor="end" fill="#16a34a" stroke="none">trimmer</text>
<path d="M486 332L540 332" stroke="#16a34a"/>
<path d="M540 314L540 351"/>
<path d="M540 255L690 255"/>
<path d="M540 332L690 332"/>
<path d="M660 255V290.5M650 290.5H670M650 296.5H670M660 296.5V332"/>
<text x="674" y="297.5" text-anchor="start" fill="currentColor" stroke="none">1 µF</text>
<circle cx="660" cy="255" r="2.8" fill="currentColor" stroke="none"/>
<circle cx="660" cy="332" r="2.8" fill="currentColor" stroke="none"/>
<text x="696" y="259" text-anchor="start" fill="currentColor" stroke="none">To Q11</text>
<text x="696" y="336" text-anchor="start" fill="currentColor" stroke="none">To Q12</text>
<path d="M522 362V388M506 375H522M522 370L540 359V351M522 380L540 391V399"/>
<path d="M540 391l-9 -1.5l4.5 -7z" fill="currentColor"/>
<text x="548" y="379" text-anchor="start" fill="currentColor" stroke="none">Q9, 5 mA</text>
<path d="M540 399L540 404.5"/>
<path d="M540 434.5L540 440"/>
<rect x="535" y="404.5" width="10" height="30"/>
<text x="550" y="423.5" text-anchor="start" fill="currentColor" stroke="none">200 Ω</text>
<text x="500" y="379" text-anchor="end" fill="#2563eb" stroke="none">A</text>
<path d="M306 235L314 235L314 322"/>
<circle cx="314" cy="322" r="2.8" fill="currentColor" stroke="none"/>
<path d="M314 322L337.0 322"/>
<path d="M367.0 322L390 322"/>
<rect x="337.0" y="317" width="30" height="10"/>
<text x="352.0" y="312" text-anchor="middle" fill="currentColor" stroke="none">22 kΩ</text>
<text x="395" y="326" text-anchor="start" fill="currentColor" stroke="none">Output</text>
<path d="M314 322L314 328.5"/>
<path d="M314 358.5L314 365"/>
<rect x="309" y="328.5" width="10" height="30"/>
<text x="324" y="347.5" text-anchor="start" fill="currentColor" stroke="none">806 Ω</text>
<path d="M314 365V379.5M304 379.5H324M304 385.5H324M314 385.5V400"/>
<text x="328" y="386.5" text-anchor="start" fill="currentColor" stroke="none">220 µF</text>
<path d="M304 400H324M308 404H320M312 408H316"/>
</svg>
{{< /circuit >}}

## The First Simulation

| | *Calculated* | *Simulated* |
|---|------------|-----------|
| Crossover | 444 kHz | 440 kHz |
| Phase margin | | 84° |
| Slew rate | 20 V/µs | 20 V/µs |
| Heat at idle | 26 W | 27 W |
| Offset | A few mV | 3 mV |
| Gain | 28.3 | 28.29 |
| Noise, 20 Hz to 20 kHz | | 27 µV, 120 dB below 100 W |
| Bandwidth | | 3.5 Hz to 250 kHz |

The hand calculations hold up well. That is encouraging, and not surprising: the simulator uses the same physics.

{{< circuit caption="Simulated, 8 Ω load. The slope is steady all the way through the crossing, which is what a single Miller capacitor is for." >}}
<svg viewBox="0 0 620 270" width="620" role="img" aria-label="Simulated loop gain falling to one at 440 kHz" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M60 200.0H560" opacity="0.25"/><text x="52" y="204" text-anchor="end" fill="currentColor" stroke="none">0 dB</text>
<path d="M60 166.0H560" opacity="0.25"/><text x="52" y="170" text-anchor="end" fill="currentColor" stroke="none">20 dB</text>
<path d="M60 132.0H560" opacity="0.25"/><text x="52" y="136" text-anchor="end" fill="currentColor" stroke="none">40 dB</text>
<path d="M60 98.0H560" opacity="0.25"/><text x="52" y="102" text-anchor="end" fill="currentColor" stroke="none">60 dB</text>
<path d="M60 64.0H560" opacity="0.25"/><text x="52" y="68" text-anchor="end" fill="currentColor" stroke="none">80 dB</text>
<text x="60" y="262" text-anchor="middle" fill="currentColor" stroke="none">10 Hz</text><path d="M60 40V240" opacity="0.12"/>
<text x="143" y="262" text-anchor="middle" fill="currentColor" stroke="none">100</text><path d="M143 40V240" opacity="0.12"/>
<text x="227" y="262" text-anchor="middle" fill="currentColor" stroke="none">1 kHz</text><path d="M227 40V240" opacity="0.12"/>
<text x="310" y="262" text-anchor="middle" fill="currentColor" stroke="none">10 kHz</text><path d="M310 40V240" opacity="0.12"/>
<text x="393" y="262" text-anchor="middle" fill="currentColor" stroke="none">100 kHz</text><path d="M393 40V240" opacity="0.12"/>
<text x="477" y="262" text-anchor="middle" fill="currentColor" stroke="none">1 MHz</text><path d="M477 40V240" opacity="0.12"/>
<text x="560" y="262" text-anchor="middle" fill="currentColor" stroke="none">10 MHz</text><path d="M560 40V240" opacity="0.12"/>
<path d="M60.0 51.9L62.1 52.1L64.2 52.3L66.3 52.6L68.3 52.9L70.4 53.2L72.5 53.5L74.6 53.9L76.7 54.3L78.8 54.7L80.8 55.1L82.9 55.6L85.0 56.1L87.1 56.6L89.2 57.2L91.3 57.8L93.3 58.4L95.4 59.0L97.5 59.6L99.6 60.3L101.7 60.9L103.7 61.6L105.8 62.3L107.9 63.0L110.0 63.8L112.1 64.5L114.2 65.2L116.3 66.0L118.3 66.8L120.4 67.5L122.5 68.3L124.6 69.1L126.7 69.9L128.8 70.7L130.8 71.5L132.9 72.3L135.0 73.2L137.1 74.0L139.2 74.8L141.2 75.6L143.3 76.4L145.4 77.3L147.5 78.1L149.6 78.9L151.7 79.8L153.7 80.6L155.8 81.5L157.9 82.3L160.0 83.1L162.1 84.0L164.2 84.8L166.3 85.7L168.3 86.5L170.4 87.4L172.5 88.2L174.6 89.0L176.7 89.9L178.8 90.7L180.8 91.6L182.9 92.4L185.0 93.3L187.1 94.1L189.2 95.0L191.2 95.8L193.3 96.7L195.4 97.5L197.5 98.4L199.6 99.2L201.7 100.1L203.7 100.9L205.8 101.8L207.9 102.6L210.0 103.5L212.1 104.3L214.2 105.2L216.2 106.0L218.3 106.9L220.4 107.7L222.5 108.6L224.6 109.4L226.7 110.3L228.8 111.1L230.8 112.0L232.9 112.8L235.0 113.7L237.1 114.5L239.2 115.4L241.3 116.2L243.3 117.1L245.4 117.9L247.5 118.8L249.6 119.6L251.7 120.5L253.8 121.3L255.8 122.2L257.9 123.0L260.0 123.9L262.1 124.7L264.2 125.6L266.3 126.4L268.3 127.3L270.4 128.1L272.5 129.0L274.6 129.8L276.7 130.7L278.7 131.5L280.8 132.4L282.9 133.2L285.0 134.1L287.1 134.9L289.2 135.8L291.3 136.6L293.3 137.5L295.4 138.3L297.5 139.2L299.6 140.0L301.7 140.9L303.8 141.7L305.8 142.6L307.9 143.4L310.0 144.3L312.1 145.1L314.2 146.0L316.3 146.8L318.3 147.7L320.4 148.5L322.5 149.4L324.6 150.2L326.7 151.1L328.8 151.9L330.8 152.8L332.9 153.6L335.0 154.5L337.1 155.3L339.2 156.2L341.3 157.0L343.3 157.9L345.4 158.7L347.5 159.6L349.6 160.4L351.7 161.3L353.7 162.1L355.8 163.0L357.9 163.8L360.0 164.7L362.1 165.5L364.2 166.4L366.3 167.2L368.3 168.1L370.4 168.9L372.5 169.8L374.6 170.6L376.7 171.5L378.8 172.3L380.8 173.2L382.9 174.0L385.0 174.9L387.1 175.7L389.2 176.6L391.2 177.4L393.3 178.3L395.4 179.1L397.5 180.0L399.6 180.8L401.7 181.7L403.7 182.5L405.8 183.4L407.9 184.2L410.0 185.1L412.1 185.9L414.2 186.8L416.3 187.6L418.3 188.5L420.4 189.3L422.5 190.2L424.6 191.0L426.7 191.9L428.8 192.7L430.8 193.6L432.9 194.4L435.0 195.2L437.1 196.1L439.2 196.9L441.2 197.7L443.3 198.6L445.4 199.4L447.5 200.2L449.6 201.0L451.7 201.8L453.7 202.7L455.8 203.5L457.9 204.3L460.0 205.0L462.1 205.8L464.2 206.6L466.2 207.4L468.3 208.1L470.4 208.8L472.5 209.6L474.6 210.3L476.7 211.0L478.8 211.6L480.8 212.3L482.9 212.9L485.0 213.5L487.1 214.0L489.2 214.5L491.3 215.0L493.3 215.4L495.4 215.8L497.5 216.1L499.6 216.5L501.7 216.7L503.8 217.0L505.8 217.4L507.9 217.8L510.0 218.5L512.1 219.5L514.2 220.8L516.3 222.7L518.3 224.9L520.4 227.5L522.5 230.2L524.6 233.1L526.7 236.1L528.7 239.0L530.8 241.9L532.9 244.7" stroke="#2563eb" stroke-width="2.2"/>
<circle cx="447" cy="200" r="5" fill="#dc2626" stroke="none"/>
<text x="457" y="190" text-anchor="start" fill="#dc2626" stroke="none">440 kHz, 84° of margin</text>
<text x="60" y="24" text-anchor="start" fill="currentColor" stroke="none" font-weight="bold">Loop gain</text>
</svg>
{{< /circuit >}}

The phase margin barely moves with 100 nF or 2 µF at the terminals. The output coil is doing its job.

Then came the parts that did not work.

## What the Simulation Taught

### Lesson 1: Distortion That Was Not There

The first run gave 0.0022% at 1 W and 1 kHz. That would be a fine result, so it was tempting to write it down.

The harmonics gave it away. They fell off slowly and smoothly: −97, −101, −103, −105 dB. A real amplifier rarely does that. A sawtooth does.

The feedback capacitor was still settling after switch-on. Each cycle ended a fraction of a millivolt from where it began, and the arithmetic saw a small step. With the drift removed, the result is **0.0002%**, ten times lower.

**A suspicious pattern deserves the same attention as a bad number.** The same error can happen on the bench, when a measurement starts before the amplifier has settled.

### Lesson 2: Transistors Made of Something Else

The first version used a KSA1381, and KSC3503s as current source and bias sensor. Its idle current was tested at different temperatures. A rise of 15 °C more than doubled it, from 118 to 265 mA.

Before changing the design, each transistor was tested alone:

| Device model | Change of base voltage, as published | A real junction |
|--------------|------------------------|---------------|
| KSC3503, the first bias sensor | −0.9 mV/°C | About −2 mV/°C |
| KSA1381 | −0.2 mV/°C | About −2 mV/°C |
| MJE15032 | −3.3 mV/°C | About −2 mV/°C |
| MJL3281A | −3.2 mV/°C | About −2 mV/°C |

The models were fitted to curves at 25 °C, and nobody promised more. The bias sensor's hardly responds to heat at all. **A simulator uses such a model without complaint.**

The script corrects two or three parameters in each of the larger transistors' models, and leaves the base voltage unchanged at the working current. All other results here use the corrected models. Distortion hardly changes. The thermal behavior changes completely.

### Lesson 3: The Part That Was Going Away

The requirements ask for parts in production. A last look at the datasheets, in December 2026, found the KSA1381 marked *Obsolete* and the KSC3503 marked *Last Shipments*. Both are popular in amplifier designs, and any still on sale invite [counterfeits]({{< relref "reliability-and-component-selection" >}}).

A PZTA92, a PZTA42, and an MJE340 took their places. Loop gain, distortion, and clipping hardly moved. That is feedback and good margins at work.

One result did change.

### Lesson 4: Where the Drivers Belong

Should the drivers share the main heatsink with the output devices and the bias sensor, Q10? Each version was set to 118 mA with the heatsink at 45 °C:

| Heatsink | First sensor, drivers on the main heatsink | First sensor, drivers apart | MJE340, drivers on the main heatsink | MJE340, drivers apart |
|----------|------|------|------|------|
| 25 °C | 54 mA | 54 mA | **98 mA** | 98 mA |
| 45 °C | 118 mA | 118 mA | **118 mA** | 118 mA |
| 60 °C | 162 mA | 91 mA | **125 mA** | 64 mA |
| 75 °C | 212 mA | 69 mA | **138 mA** | 33 mA |

With the first sensor, the safer choice was to keep the drivers apart. With the MJE340, that choice starves the output stage, and the shared heatsink is nearly ideal. **The right answer belongs to the sensor, and not to a rule.**

The reason is the sensor's own base voltage. The spreader multiplies it to reach 2.1 V, and multiplies its temperature change by the same factor. The MJE340's voltage is lower in the model, 0.57 V. So the factor is larger, 3.7, and close to the four junctions it must follow.

The result held when the sensor's voltage was moved 40 mV either way. It still rests on a model, so a real build needs the idle current logged as it warms.

One case is not cured. Just after loud music, the junctions are still far hotter than the heatsink. With junctions at 85 °C and the heatsink at 60 °C, the current is briefly near 230 mA. This is the [late sensor]({{< relref "bias-networks" >}}) at work.

### Lesson 5: The Limiter That Fought Back

The V-I limiter was copied from *Protection Circuits*, and should hold a shorted output to about 6 A. The first simulation peaked at **35 A**.

{{< circuit caption="Simulated: current in the output stage, with 0.1 Ω across the loudspeaker terminals." >}}
<svg viewBox="0 0 600 240" width="600" role="img" aria-label="Simulated output-stage current into a short circuit, before and after changing the limiter" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M60 210h240" opacity="0.25"/><text x="52" y="214" text-anchor="end" fill="currentColor" stroke="none">0 A</text>
<path d="M60 170h240" opacity="0.25"/><text x="52" y="174" text-anchor="end" fill="currentColor" stroke="none">10 A</text>
<path d="M60 130h240" opacity="0.25"/><text x="52" y="134" text-anchor="end" fill="currentColor" stroke="none">20 A</text>
<path d="M60 90h240" opacity="0.25"/><text x="52" y="94" text-anchor="end" fill="currentColor" stroke="none">30 A</text>
<path d="M60 50h240" opacity="0.25"/><text x="52" y="54" text-anchor="end" fill="currentColor" stroke="none">40 A</text>
<text x="60" y="34" text-anchor="start" fill="#dc2626" stroke="none" font-weight="bold">First attempt</text>
<text x="180" y="230" text-anchor="middle" fill="currentColor" stroke="none">One cycle, 1 ms</text>
<path d="M60.1 196.2L60.4 197.5L60.8 199.8L61.1 203.0L61.5 206.8L61.7 209.7L61.8 208.2L61.9 207.8L62.0 206.8L62.0 205.8L62.1 205.0L62.2 203.8L62.3 201.9L62.4 199.0L62.7 193.9L63.1 186.8L63.4 179.2L63.8 171.3L64.1 202.6L64.1 209.6L64.2 207.7L64.2 205.5L64.2 204.8L64.2 204.4L64.2 203.9L64.2 203.5L64.2 203.0L64.2 202.5L64.2 201.9L64.2 200.6L64.2 198.2L64.4 196.3L64.6 200.8L64.7 204.7L64.8 208.9L64.9 206.8L65.0 205.1L65.0 205.0L65.0 204.6L65.1 202.4L65.1 199.9L65.2 195.1L65.5 184.5L65.8 173.4L66.0 163.9L66.2 160.1L66.3 189.4L66.3 207.6L66.4 209.2L66.4 206.7L66.4 203.6L66.4 201.3L66.4 200.1L66.4 199.2L66.4 198.3L66.4 197.4L66.4 196.7L66.4 195.8L66.4 193.7L66.5 187.4L66.6 177.8L66.7 171.9L66.9 179.9L67.1 190.6L67.4 203.4L67.5 209.4L67.6 202.2L67.6 200.0L67.7 196.9L67.8 192.3L67.9 183.3L68.3 163.4L68.5 148.7L68.7 203.0L68.8 209.2L68.8 205.1L68.8 201.6L68.8 200.2L68.8 199.5L68.8 198.7L68.8 197.8L68.8 196.9L68.8 195.8L68.8 194.7L68.8 192.6L68.8 187.2L68.9 175.5L69.0 163.9L69.1 155.7L69.4 164.7L69.6 182.1L69.8 201.1L70.0 209.3L70.1 200.6L70.1 197.8L70.1 196.7L70.1 196.2L70.1 195.6L70.2 193.2L70.3 180.7L70.7 153.3L70.9 146.2L71.1 206.1L71.1 209.2L71.1 208.9L71.1 207.8L71.1 206.4L71.1 203.6L71.1 201.4L71.1 200.3L71.1 199.4L71.1 198.6L71.2 197.8L71.2 197.0L71.2 196.1L71.2 195.1L71.2 193.5L71.2 190.6L71.2 181.3L71.3 166.4L71.4 151.7L71.6 148.9L71.9 168.6L72.0 198.1L72.1 207.5L72.1 209.5L72.1 209.7L72.1 208.1L72.1 205.0L72.2 203.2L72.2 202.2L72.2 201.0L72.2 199.3L72.3 194.7L72.3 188.2L72.5 176.0L72.7 150.1L73.1 161.1L73.2 205.5L73.3 192.8L73.3 188.5L73.3 185.8L73.3 180.3L73.4 166.0L73.5 147.7L73.7 134.8L74.0 163.9L74.1 204.9L74.1 208.0L74.2 202.8L74.2 197.0L74.3 188.3L74.4 175.1L74.6 146.8L75.0 145.4L75.1 193.9L75.1 198.5L75.1 200.3L75.1 202.0L75.1 204.7L75.1 209.3L75.1 206.3L75.2 201.0L75.2 194.6L75.2 186.9L75.2 181.2L75.3 168.9L75.4 148.4L75.6 133.4L75.9 175.7L76.0 201.9L76.0 207.9L76.0 205.8L76.1 198.3L76.1 190.5L76.2 181.3L76.4 163.4L76.7 121.5L77.0 186.0L77.1 207.1L77.1 198.3L77.1 193.7L77.1 189.6L77.1 182.6L77.2 173.6L77.2 165.3L77.2 154.5L77.3 136.7L77.5 120.1L77.7 117.2L77.8 148.5L77.8 174.1L77.8 179.2L77.8 182.2L77.8 187.1L77.9 197.7L77.9 207.1L77.9 202.1L78.0 192.5L78.0 182.1L78.1 167.9L78.4 136.4L78.7 131.5L78.8 178.8L78.8 183.9L78.8 184.7L78.8 186.0L78.8 187.5L78.8 190.1L78.8 195.3L78.9 207.9L78.9 198.4L78.9 192.1L79.0 183.1L79.0 175.4L79.0 171.4L79.0 170.0L79.0 168.7L79.0 167.7L79.0 166.9L79.0 165.7L79.0 161.3L79.1 151.2L79.2 129.0L79.4 115.2L79.5 125.7L79.6 172.3L79.7 183.6L79.7 188.2L79.7 192.4L79.7 199.3L79.8 206.3L79.8 197.3L79.8 188.5L79.9 179.0L79.9 170.2L80.1 150.7L80.4 105.3L80.6 175.7L80.7 199.1L80.7 208.6L80.7 205.3L80.7 204.3L80.7 204.0L80.7 203.8L80.7 203.6L80.7 202.9L80.8 198.0L80.8 187.0L80.8 181.3L80.8 177.6L80.8 174.8L80.9 169.6L81.0 150.0L81.2 131.4L81.5 154.5L81.6 192.6L81.6 200.9L81.6 205.8L81.7 202.7L81.7 195.4L81.8 185.8L81.9 168.5L82.2 115.9L82.6 170.6L82.6 194.2L82.7 200.9L82.7 201.8L82.7 203.0L82.7 204.6L82.7 206.4L82.7 193.0L82.8 173.9L82.8 169.0L82.8 159.9L82.9 150.4L83.0 133.5L83.1 116.8L83.4 130.0L83.5 180.4L83.5 185.7L83.5 189.4L83.5 191.8L83.6 204.1L83.6 194.7L83.7 183.9L83.8 168.5L84.0 125.2L84.4 126.0L84.6 192.2L84.6 200.7L84.6 203.3L84.6 204.3L84.6 204.7L84.6 204.9L84.6 205.6L84.6 206.4L84.6 207.3L84.6 205.0L84.7 190.1L84.7 180.9L84.7 172.9L84.7 172.5L84.7 169.7L84.8 165.2L84.8 150.2L85.0 129.2L85.2 117.9L85.4 155.5L85.5 187.0L85.5 200.9L85.6 200.3L85.7 187.5L85.8 168.7L86.0 121.2L86.3 122.3L86.5 177.4L86.5 183.2L86.5 185.2L86.5 185.9L86.5 188.1L86.5 194.6L86.6 191.3L86.7 162.5L86.8 139.0L87.0 121.0L87.3 140.4L87.4 187.9L87.5 200.2L87.5 203.6L87.5 203.1L87.5 201.4L87.6 197.0L87.6 184.8L87.8 149.0L88.2 86.5L88.4 160.8L88.5 179.9L88.5 186.5L88.5 186.2L88.5 188.3L88.5 188.1L88.5 190.8L88.5 191.8L88.5 199.1L88.6 201.9L88.6 187.0L88.6 184.8L88.7 172.5L88.7 162.3L88.9 129.2L89.3 148.9L89.5 195.8L89.5 199.8L89.6 189.7L89.7 173.2L89.9 136.0L90.2 94.9L90.3 168.1L90.4 178.0L90.4 188.4L90.4 188.9L90.4 191.9L90.4 195.9L90.5 196.3L90.6 185.8L90.6 171.7L90.6 171.3L90.6 159.6L90.7 152.9L90.9 119.7L91.2 148.5L91.3 183.6L91.4 201.8L91.5 199.6L91.6 183.4L91.7 156.5L92.0 93.7L92.3 155.9L92.4 171.3L92.4 181.5L92.4 186.7L92.4 195.6L92.5 204.3L92.6 174.0L92.6 175.0L92.6 174.0L92.6 172.0L92.6 168.5L92.6 161.3L92.6 156.1L92.7 143.6L92.8 129.1L92.9 119.0L93.0 115.7L93.2 139.3L93.3 170.4L93.3 184.8L93.3 193.3L93.4 200.6L93.4 198.5L93.5 193.1L93.5 181.7L93.6 165.7L93.8 115.0L94.2 152.2L94.3 190.7L94.4 201.5L94.4 202.6L94.4 197.1L94.4 198.7L94.4 190.8L94.5 182.5L94.6 164.2L94.7 152.9L94.9 138.1L95.1 164.3L95.4 199.8L95.6 169.2L95.7 144.4L96.0 103.3L96.2 156.5L96.3 165.2L96.3 167.5L96.3 168.0L96.3 168.1L96.3 168.2L96.3 168.5L96.3 169.6L96.3 172.2L96.3 180.8L96.4 204.6L96.5 199.0L96.5 189.8L96.5 185.2L96.5 180.2L96.5 173.9L96.6 164.4L96.6 149.8L96.8 130.7L97.0 118.7L97.3 168.9L97.3 195.7L97.4 200.6L97.4 198.3L97.5 185.0L97.6 163.8L97.8 114.3L98.2 143.6L98.3 184.7L98.3 190.7L98.3 191.8L98.3 191.9L98.3 192.0L98.3 192.6L98.3 195.4L98.4 202.7L98.4 205.6L98.4 197.4L98.5 186.3L98.5 175.1L98.5 166.1L98.6 155.1L98.7 136.8L98.9 122.7L99.2 169.6L99.2 194.2L99.3 201.9L99.4 190.8L99.5 171.7L99.6 139.6L99.9 76.7L100.2 154.2L100.3 183.4L100.3 188.9L100.3 189.0L100.3 190.2L100.3 191.8L100.3 201.5L100.4 191.3L100.4 181.5L100.5 173.9L100.5 169.7L100.5 165.6L100.5 155.0L100.6 145.9L100.7 128.1L100.8 116.6L101.0 123.6L101.1 162.1L101.2 185.4L101.2 196.0L101.3 201.2L101.3 193.3L101.4 176.9L101.5 148.3L101.7 104.4L102.0 152.9L102.1 160.4L102.1 162.3L102.1 164.1L102.1 164.3L102.1 166.9L102.1 176.0L102.2 201.5L102.3 176.6L102.4 161.0L102.5 147.7L102.6 124.8L102.9 121.7L103.1 180.2L103.2 195.2L103.3 195.2L103.4 164.5L103.6 120.5L103.8 82.7L103.9 89.5L104.0 144.4L104.0 151.2L104.0 152.1L104.0 153.2L104.0 152.9L104.0 153.2L104.0 153.2L104.0 154.0L104.0 160.1L104.1 163.7L104.1 166.0L104.1 177.2L104.2 202.4L104.3 183.8L104.3 164.1L104.4 150.7L104.5 131.9L104.8 118.5L105.0 182.6L105.1 196.5L105.2 191.2L105.4 149.5L105.6 97.3L105.8 71.3L105.9 138.4L105.9 146.2L105.9 147.8L105.9 147.9L105.9 148.6L105.9 148.8L105.9 149.3L105.9 149.6L105.9 150.4L106.0 153.0L106.0 162.0L106.0 166.1L106.0 168.3L106.0 172.2L106.1 185.0L106.2 191.6L106.3 163.6L106.4 146.2L106.5 128.6L106.7 117.1L106.9 158.2L107.0 187.5L107.1 196.8L107.1 197.0L107.2 175.0L107.4 124.8L107.8 89.1L107.9 152.0L107.9 153.9L107.9 154.2L107.9 154.5L107.9 154.7L107.9 154.9L107.9 155.5L107.9 157.9L107.9 162.4L108.0 180.7L108.1 201.3L108.1 188.9L108.2 177.5L108.2 166.8L108.3 152.7L108.4 129.5L108.6 119.9L109.0 169.9L109.1 198.9L109.1 194.4L109.2 189.7L109.2 173.3L109.4 126.1L109.7 78.5L109.9 152.5L109.9 154.2L109.9 154.7L109.9 156.2L109.9 156.4L109.9 157.0L109.9 157.6L109.9 158.9L109.9 162.9L109.9 178.1L110.0 200.2L110.1 193.2L110.1 182.9L110.1 176.8L110.2 171.8L110.2 166.0L110.2 159.7L110.3 148.2L110.4 127.4L110.6 119.7L110.8 142.4L110.9 169.0L110.9 181.5L110.9 187.5L111.0 194.6L111.0 197.1L111.1 178.9L111.3 139.4L111.6 74.0L111.8 152.1L111.9 164.2L111.9 167.6L111.9 168.0L111.9 169.7L111.9 175.4L112.0 199.7L112.1 182.0L112.1 168.9L112.2 162.1L112.2 150.1L112.3 136.5L112.5 117.7L112.8 143.1L113.0 193.2L113.1 193.3L113.2 171.6L113.3 134.5L113.6 85.4L113.8 157.9L113.9 166.7L113.9 169.8L113.9 170.4L113.9 171.1L113.9 170.9L113.9 172.4L113.9 173.5L114.0 184.8L114.1 194.3L114.1 175.9L114.2 163.8L114.3 136.7L114.7 129.2L115.0 193.9L115.2 171.5L115.4 109.6L115.8 172.3L115.9 181.0L115.9 186.2L115.9 190.4L115.9 190.4L115.9 196.7L116.0 198.7L116.1 175.3L116.1 171.5L116.1 166.9L116.1 162.3L116.1 160.0L116.2 156.4L116.2 141.5L116.3 126.9L116.4 119.0L116.5 116.1L116.7 133.7L116.7 157.8L116.8 172.0L116.8 178.5L116.8 182.5L116.8 187.6L116.9 192.6L116.9 197.9L117.0 194.0L117.0 173.8L117.3 121.0L117.6 85.6L117.8 162.1L117.8 162.2L117.8 165.6L117.8 166.4L117.8 166.5L117.8 167.0L117.8 168.3L117.8 173.8L117.9 193.8L117.9 200.0L118.0 191.0L118.0 180.9L118.0 175.8L118.1 168.9L118.1 159.8L118.2 148.1L118.2 132.6L118.4 119.6L118.6 131.4L118.7 149.4L118.7 166.7L118.8 175.3L118.8 180.8L118.8 182.4L118.8 183.3L118.8 183.4L118.8 183.9L118.8 184.2L118.8 187.6L118.9 194.4L118.9 196.2L119.0 177.4L119.2 129.5L119.6 87.4L119.7 171.9L119.7 177.1L119.7 175.8L119.7 178.6L119.7 178.8L119.8 182.2L119.8 183.2L119.8 189.7L119.8 197.9L119.9 176.4L120.0 155.1L120.2 127.5L120.5 121.3L120.7 180.4L120.8 194.7L121.0 153.0L121.4 78.4L121.6 139.4L121.7 166.6L121.7 177.8L121.7 178.6L121.7 184.9L121.7 193.9L121.8 183.4L121.9 161.2L121.9 157.9L122.0 156.7L122.0 155.3L122.0 150.3L122.1 134.2L122.2 121.7L122.3 115.0L122.4 124.1L122.5 151.4L122.6 161.9L122.6 170.6L122.6 177.5L122.7 182.5L122.7 183.3L122.7 184.0L122.7 185.6L122.7 191.1L122.7 197.2L122.8 190.5L123.0 149.6L123.3 84.4L123.5 140.9L123.6 148.3L123.6 150.7L123.6 153.6L123.6 154.9L123.6 157.2L123.6 163.2L123.7 192.3L123.8 194.7L123.8 180.7L123.9 176.3L123.9 172.1L123.9 169.0L123.9 162.7L124.0 152.1L124.1 130.7L124.3 120.7L124.5 150.6L124.6 173.6L124.7 184.9L124.7 193.3L124.7 198.2L124.8 196.3L124.8 192.5L124.9 174.0L125.1 128.8L125.4 82.8L125.6 177.3L125.6 179.2L125.6 178.3L125.6 180.7L125.6 180.6L125.6 185.0L125.7 192.6L125.8 182.7L125.9 156.1L126.0 132.2L126.0 133.6L126.0 131.4L126.0 128.1L126.1 119.5L126.2 111.7L126.4 125.5L126.5 146.7L126.5 154.8L126.5 162.9L126.5 170.3L126.5 172.8L126.5 173.5L126.5 174.1L126.5 174.8L126.5 175.6L126.6 176.7L126.6 179.2L126.6 184.1L126.6 189.7L126.7 195.1L126.7 192.9L126.8 170.7L127.0 117.0L127.4 80.0L127.5 163.0L127.5 162.3L127.5 167.1L127.6 168.8L127.6 170.8L127.6 179.5L127.6 196.1L127.8 180.1L127.8 163.4L127.9 148.5L128.0 139.2L128.1 118.9L128.4 134.5L128.5 175.2L128.5 185.3L128.6 183.2L128.6 188.0L128.6 186.6L128.6 195.8L128.7 194.2L128.8 164.0L129.1 99.6L129.4 178.7L129.6 180.4L129.6 186.7L129.6 187.7L129.6 187.6L129.6 188.3L129.6 188.5L129.6 189.6L129.6 191.8L129.7 198.2L129.7 187.3L129.8 173.2L129.8 160.4L129.9 145.1L130.0 130.2L130.1 120.9L130.4 134.7L130.5 166.0L130.5 175.6L130.5 179.4L130.5 181.5L130.5 184.2L130.6 188.9L130.6 194.2L130.7 193.3L130.8 163.0L131.1 102.3L131.4 171.9L131.5 177.6L131.5 184.9L131.5 185.5L131.5 186.1L131.6 188.5L131.6 193.7L131.7 190.6L131.8 169.2L131.8 150.2L132.0 131.0L132.3 126.1L132.6 193.2L132.8 173.4L133.0 110.3L133.4 109.4L133.5 169.5L133.5 173.1L133.5 174.3L133.5 174.3L133.5 174.9L133.5 175.7L133.5 181.6L133.6 198.8L133.7 187.5L133.8 170.0L133.8 156.1L133.9 144.4L134.0 125.9L134.2 118.3L134.4 144.3L134.5 176.7L134.5 189.0L134.5 193.0L134.6 193.4L134.6 197.9L134.6 191.5L134.8 151.3L135.1 86.0L135.4 147.5L135.4 170.0L135.4 173.5L135.4 174.1L135.4 174.1L135.4 175.1L135.5 177.7L135.5 197.9L135.6 182.6L135.7 160.0L135.8 150.2L135.8 137.2L136.0 124.6L136.3 135.2L136.4 172.0L136.4 185.8L136.5 194.4L136.5 197.4L136.5 199.3L136.5 197.7L136.6 192.2L136.7 175.5L136.8 144.6L136.9 127.5L136.9 112.9L137.1 87.4L137.3 142.4L137.3 153.0L137.4 159.4L137.4 162.0L137.4 162.8L137.4 168.1L137.5 193.7L137.6 178.9L137.7 151.0L137.8 134.0L138.1 114.6L138.4 182.5L138.5 196.6L138.7 164.7L139.0 104.4L139.3 135.7L139.3 155.4L139.3 160.2L139.3 160.6L139.3 160.9L139.3 161.0L139.3 161.4L139.3 162.1L139.4 165.9L139.4 182.3L139.5 201.0L139.6 188.4L139.6 177.7L139.6 168.5L139.7 161.6L139.7 152.2L139.8 135.6L140.0 121.5L140.2 147.8L140.3 174.3L140.4 185.2L140.4 192.8L140.4 197.9L140.5 195.6L140.6 176.1L140.8 136.0L141.1 79.5L141.3 170.6L141.4 189.1L141.4 192.8L141.4 193.8L141.4 193.9L141.4 194.7L141.4 195.9L141.4 200.8L141.5 199.2L141.5 191.2L141.5 185.0L141.6 177.2L141.6 170.6L141.6 164.0L141.7 152.3L141.8 133.4L142.0 124.2L142.2 152.8L142.3 181.9L142.3 189.0L142.4 192.8L142.4 196.6L142.4 200.6L142.5 193.1L142.6 173.1L142.7 146.3L143.0 86.6L143.2 148.9L143.3 173.0L143.3 179.9L143.3 180.5L143.3 180.1L143.3 181.3L143.3 180.3L143.3 181.6L143.3 181.1L143.3 185.3L143.4 197.8L143.5 184.8L143.5 170.1L143.6 154.9L143.6 144.4L143.8 125.1L144.1 132.9L144.2 162.3L144.3 189.8L144.3 195.3L144.4 200.5L144.5 190.5L144.6 149.7L145.0 86.8L145.2 146.8L145.2 166.6L145.2 170.7L145.2 172.1L145.2 172.2L145.3 176.0L145.3 192.8L145.4 187.1L145.5 166.3L145.6 151.0L145.7 136.4L145.8 119.2L146.1 138.0L146.2 160.6L146.2 174.0L146.2 179.1L146.2 185.1L146.3 190.6L146.3 197.6L146.4 200.2L146.4 191.9L146.5 177.3L146.5 173.4L146.5 169.1L146.6 162.6L146.6 150.8L146.8 122.8L147.1 93.2L147.2 178.7L147.3 174.7L147.3 179.2L147.3 178.9L147.3 179.5L147.3 179.0L147.3 180.0L147.3 181.1L147.3 187.6L147.4 201.6L147.4 180.4L147.5 165.4L147.6 149.0L147.7 130.4L147.9 120.8L148.2 171.1L148.2 184.4L148.3 192.8L148.3 196.8L148.4 195.8L148.5 181.6L148.6 157.7L148.8 114.2L149.1 148.9L149.2 184.8L149.3 193.6L149.3 195.6L149.3 195.6L149.3 196.5L149.3 197.3L149.3 201.8L149.3 197.0L149.4 182.2L149.4 171.2L149.5 162.8L149.5 155.0L149.6 137.8L149.8 123.6L150.0 139.0L150.2 187.2L150.3 200.3L150.4 184.9L150.7 125.4L151.1 106.0L151.2 175.5L151.2 175.5L151.2 178.1L151.2 178.4L151.3 179.1L151.3 181.6L151.3 193.7L151.4 187.2L151.5 175.3L151.5 171.0L151.5 165.6L151.5 153.7L151.6 135.8L151.8 118.7L152.1 140.5L152.3 189.9L152.4 201.3L152.5 191.5L152.5 175.5L152.7 152.7L153.0 96.3L153.2 171.2L153.3 194.4L153.3 198.0L153.3 199.5L153.3 200.2L153.3 200.9L153.3 200.6L153.3 201.7L153.4 201.7L153.4 180.0L153.5 167.6L153.6 151.5L153.7 130.7L153.9 122.3L154.1 149.8L154.2 180.7L154.3 195.6L154.4 199.6L154.5 186.4L154.6 155.7L155.0 95.2L155.2 169.8L155.3 181.7L155.3 183.0L155.3 183.1L155.3 183.6L155.3 184.1L155.3 185.2L155.3 189.0L155.4 201.6L155.5 176.9L155.5 172.5L155.5 163.1L155.6 142.6L155.8 122.9L156.1 156.3L156.3 191.4L156.4 197.7L156.8 141.8L157.1 97.6L157.3 179.5L157.4 193.5L157.4 198.8L157.4 200.2L157.4 202.1L157.4 198.6L157.5 182.9L157.5 171.3L157.6 160.2L157.7 144.9L157.8 126.7L158.2 152.8L158.4 197.3L158.5 196.5L158.7 180.5L158.8 155.3L159.0 121.1L159.3 148.7L159.4 180.1L159.4 184.4L159.4 186.6L159.4 190.3L159.4 194.5L159.5 201.8L159.6 194.2L159.7 172.4L159.8 162.6L160.0 164.1L160.2 182.4L160.5 200.4L160.7 178.6L160.8 162.3L161.0 143.6L161.2 111.9L161.5 190.0L161.5 201.3L161.6 194.5L161.6 189.2L161.6 179.6L161.7 167.9L161.9 145.9L162.3 167.5L162.5 198.7L162.7 197.6L162.9 177.1L163.2 139.5L163.5 154.2L163.6 204.6L163.7 189.6L163.8 174.6L163.9 167.3L163.9 161.3L164.2 158.8L164.4 178.4L164.6 202.8L165.0 177.1L165.2 157.6L165.3 146.6L165.4 130.6L165.6 168.1L165.7 204.5L165.9 184.7L165.9 166.6L166.0 160.7L166.1 153.9L166.1 149.2L166.3 148.4L166.4 161.0L166.6 177.7L166.8 196.3L166.9 204.3L167.0 201.8L167.1 186.9L167.4 160.0L167.8 134.4L168.0 206.7L168.1 191.9L168.1 186.6L168.2 182.1L168.2 176.8L168.3 166.7L168.6 164.1L168.8 183.5L169.1 202.6L169.2 202.1L169.5 182.6L169.8 158.9L170.1 153.9L170.3 205.3L170.4 194.7L170.5 182.8L170.6 176.9L170.8 183.5L171.1 199.7L171.4 203.2L171.7 183.4L171.9 169.3L172.3 150.0L172.5 204.3L172.7 178.0L172.7 167.4L172.8 163.7L172.8 158.9L172.9 155.6L173.1 163.0L173.4 176.2L173.6 195.1L173.8 207.3L174.1 196.2L174.4 181.2L174.8 167.8L175.1 169.9L175.3 209.0L175.4 199.0L175.4 192.9L175.5 188.8L175.7 190.4L175.8 195.3L176.1 201.8L176.5 207.6L176.7 201.4L177.0 195.1L177.3 188.6L177.7 183.4L178.1 179.4L178.4 183.9L178.7 205.4L179.0 205.2L179.2 204.9L179.4 204.7L179.6 204.5L180.0 204.8L180.3 206.0L180.7 208.3L181.0 208.3L181.4 204.9L181.8 199.6L182.1 194.8L182.5 188.0L182.8 181.8L183.2 173.9L183.4 186.2L183.5 209.4L183.6 201.1L183.7 198.3L183.8 200.7L184.0 204.2L184.2 210.0L184.4 202.2L184.5 198.8L184.6 195.8L184.7 194.0L184.7 190.1L184.8 187.2L185.0 181.9L185.2 175.4L185.4 164.5L185.6 184.4L185.7 208.7L185.8 200.6L185.8 198.3L185.8 196.8L185.9 193.1L185.9 188.5L186.0 187.2L186.2 193.3L186.3 200.4L186.6 204.7L186.8 195.2L186.9 192.0L187.0 187.7L187.0 183.9L187.1 178.3L187.2 173.2L187.4 165.2L187.6 152.4L187.8 189.2L187.8 200.4L187.8 207.3L187.8 208.5L187.9 204.0L187.9 199.3L188.0 188.5L188.1 182.2L188.2 180.6L188.4 191.4L188.6 205.0L188.8 200.9L188.9 192.6L189.0 189.6L189.0 184.6L189.1 180.9L189.1 175.4L189.2 170.4L189.3 163.0L189.5 153.9L189.6 142.6L189.7 153.9L189.7 180.1L189.8 200.1L189.8 208.0L189.8 206.6L189.9 200.6L189.9 190.0L190.0 178.5L190.1 169.4L190.3 166.7L190.5 183.8L190.8 209.1L191.2 185.4L191.2 175.2L191.3 172.0L191.3 166.8L191.4 162.2L191.5 156.4L191.5 150.4L191.6 142.2L191.8 141.8L191.8 167.3L191.9 182.0L191.9 187.8L191.9 195.5L191.9 202.2L191.9 207.3L192.0 205.4L192.0 195.6L192.1 178.3L192.2 165.9L192.4 156.4L192.7 177.1L193.0 207.1L193.3 182.8L193.4 166.9L193.5 158.5L193.6 153.3L193.6 149.6L193.7 143.4L193.7 136.7L193.9 126.8L193.9 150.5L194.0 177.1L194.0 193.0L194.0 195.4L194.0 198.1L194.0 201.5L194.1 207.9L194.1 204.7L194.1 192.3L194.3 167.7L194.5 149.7L194.8 170.5L195.1 210.0L195.5 167.3L195.8 126.2L196.1 181.6L196.1 204.9L196.2 206.2L196.2 193.2L196.3 175.1L196.5 154.2L196.9 175.4L197.2 200.8L197.4 176.7L197.5 167.1L197.5 161.6L197.6 154.0L197.7 139.4L197.9 113.1L198.0 175.9L198.1 187.0L198.1 194.9L198.1 204.2L198.1 207.7L198.2 203.6L198.2 195.0L198.3 182.1L198.3 166.7L198.6 145.5L198.9 169.5L199.2 202.9L199.4 177.1L199.5 163.7L199.6 153.3L199.6 144.2L199.7 133.5L199.8 118.8L200.0 121.5L200.0 167.7L200.1 173.1L200.1 179.7L200.1 187.0L200.1 195.4L200.1 197.4L200.1 200.2L200.2 202.8L200.2 207.2L200.2 199.2L200.2 190.0L200.3 178.6L200.4 164.5L200.5 148.5L200.8 154.3L201.1 195.3L201.2 208.7L201.2 200.9L201.3 193.7L201.3 183.3L201.4 174.7L201.5 164.7L201.5 154.6L201.6 142.9L201.7 128.2L201.9 103.7L202.0 112.5L202.0 157.5L202.0 165.5L202.0 167.6L202.1 169.6L202.1 172.8L202.1 185.3L202.2 204.6L202.2 205.9L202.2 200.6L202.2 194.9L202.3 185.6L202.3 174.2L202.4 161.0L202.5 147.5L202.8 155.3L203.1 199.3L203.2 208.7L203.2 202.9L203.3 195.2L203.3 189.1L203.3 182.9L203.4 179.3L203.4 169.6L203.5 158.2L203.6 138.6L203.9 95.8L204.0 168.4L204.0 168.8L204.0 168.9L204.0 169.0L204.0 169.1L204.0 169.4L204.0 169.7L204.1 170.8L204.1 171.7L204.1 171.8L204.1 173.5L204.1 177.0L204.1 186.9L204.1 198.2L204.2 206.1L204.2 201.9L204.2 191.0L204.3 180.2L204.4 166.8L204.5 152.4L204.8 164.5L205.0 189.7L205.2 206.3L205.3 193.8L205.3 184.2L205.4 170.0L205.5 157.1L205.5 144.0L205.6 133.2L205.7 116.7L205.8 99.9L205.9 86.8L205.9 118.8L205.9 136.9L206.0 150.2L206.0 152.8L206.0 153.9L206.0 154.6L206.0 157.1L206.0 163.5L206.0 164.5L206.0 165.3L206.0 166.6L206.0 169.1L206.1 178.8L206.1 196.6L206.1 202.1L206.2 202.6L206.2 191.8L206.3 182.8L206.3 172.2L206.4 159.3L206.5 145.8L206.7 145.5L206.9 172.8L207.1 199.1L207.2 201.1L207.3 184.7L207.3 173.5L207.4 161.4L207.5 145.6L207.6 122.1L207.8 90.6L207.9 81.9L207.9 119.1L207.9 138.0L207.9 146.1L207.9 148.7L207.9 150.7L207.9 153.6L208.0 159.9L208.0 166.5L208.0 166.8L208.0 168.1L208.0 168.4L208.0 170.3L208.0 171.8L208.0 175.7L208.0 179.8L208.1 184.9L208.1 188.4L208.1 193.8L208.1 200.5L208.2 200.7L208.2 187.3L208.3 173.3L208.3 162.9L208.4 150.4L208.6 143.3L209.0 177.9L209.2 205.1L209.3 167.5L209.5 132.4L209.7 102.3L209.8 85.6L209.9 152.4L209.9 152.5L209.9 152.6L209.9 152.7L209.9 152.8L209.9 152.9L209.9 153.0L209.9 153.3L209.9 153.6L209.9 153.8L209.9 154.1L209.9 154.3L209.9 154.9L210.0 156.6L210.0 163.3L210.0 166.4L210.0 170.3L210.0 174.7L210.1 192.7L210.1 203.9L210.2 199.4L210.2 191.0L210.3 170.1L210.4 151.8L210.7 155.5L211.1 198.3L211.4 159.5L211.8 84.1L212.0 160.1L212.0 175.0L212.0 175.9L212.0 176.0L212.0 176.8L212.0 177.1L212.0 177.6L212.0 178.4L212.0 181.3L212.1 188.2L212.1 198.1L212.1 203.7L212.2 196.9L212.3 186.9L212.3 178.1L212.4 165.8L212.7 166.8L212.9 191.5L213.1 204.5L213.2 186.8L213.3 172.1L213.4 155.4L213.4 134.4L213.6 107.0L213.7 84.4L213.8 72.8L213.8 115.8L213.8 129.3L213.8 137.9L213.9 144.2L213.9 148.5L213.9 153.5L213.9 162.7L213.9 165.9L213.9 165.8L213.9 167.0L213.9 167.0L213.9 168.8L214.0 170.6L214.0 180.9L214.0 198.5L214.1 198.9L214.1 194.0L214.1 190.6L214.2 188.1L214.2 185.9L214.2 184.4L214.2 179.6L214.3 167.4L214.5 144.2L214.8 171.4L215.1 206.5L215.4 143.7L215.8 88.4L215.9 159.4L216.0 175.4L216.0 178.2L216.0 180.9L216.0 182.8L216.0 190.0L216.1 200.8L216.1 199.3L216.2 191.8L216.2 181.9L216.3 171.6L216.4 158.8L216.7 165.4L217.0 195.5L217.2 187.8L217.3 171.9L217.3 166.1L217.3 159.6L217.5 119.7L217.8 81.2L217.9 144.9L217.9 145.5L217.9 145.7L217.9 145.9L217.9 146.1L217.9 146.5L217.9 147.0L217.9 147.5L217.9 148.1L217.9 149.0L217.9 149.9L217.9 150.9L217.9 154.5L217.9 161.6L217.9 163.8L217.9 166.9L218.0 174.4L218.0 187.6L218.0 199.0L218.1 200.9L218.1 196.3L218.2 189.8L218.2 181.9L218.2 172.4L218.3 161.0L218.6 150.9L218.9 184.6L219.1 203.2L219.2 189.9L219.4 148.1L219.8 76.5L220.0 154.8L220.0 160.8L220.0 163.2L220.0 164.7L220.0 167.3L220.0 173.0L220.1 189.3L220.1 200.1L220.2 199.0L220.2 188.4L220.3 170.4L220.5 153.0L220.8 174.4L221.2 206.0L221.5 135.1L221.8 77.2L221.9 148.6L221.9 149.4L221.9 149.7L221.9 149.8L221.9 150.2L221.9 150.9L221.9 151.3L221.9 151.6L222.0 152.0L222.0 153.2L222.0 156.5L222.0 158.8L222.0 159.8L222.0 162.2L222.0 172.7L222.1 183.0L222.1 190.3L222.1 200.0L222.1 203.2L222.2 198.0L222.2 190.9L222.3 181.8L222.3 171.4L222.5 158.5L222.8 173.8L223.1 199.0L223.3 174.6L223.7 97.6L223.9 137.1L224.0 156.2L224.0 156.5L224.0 156.8L224.0 157.0L224.0 157.2L224.0 157.4L224.0 157.7L224.0 158.3L224.0 159.7L224.0 164.1L224.0 165.5L224.0 166.2L224.0 169.6L224.1 178.2L224.1 189.6L224.2 202.6L224.3 189.0L224.4 173.7L224.5 162.2L224.8 182.4L225.1 205.4L225.5 135.9L225.8 90.1L225.9 153.8L225.9 154.2L225.9 154.5L225.9 154.7L225.9 154.9L225.9 155.2L225.9 155.4L225.9 155.5L225.9 155.9L225.9 157.2L226.0 160.6L226.0 162.8L226.0 163.2L226.0 167.0L226.0 176.2L226.1 196.3L226.2 190.4L226.5 164.2L226.6 163.0L226.6 163.7L226.6 164.4L226.6 165.9L226.7 169.6L226.7 177.8L226.8 180.3L226.8 181.5L226.8 184.7L226.9 189.4L227.0 200.3L227.2 187.0L227.4 155.1L227.5 129.0L227.6 99.5L227.8 75.5L227.9 142.1L227.9 149.2L227.9 150.2L227.9 152.7L227.9 155.1L227.9 156.0L227.9 156.0L227.9 156.2L227.9 156.4L227.9 156.6L227.9 157.1L227.9 159.6L227.9 165.7L228.0 177.2L228.0 184.1L228.0 196.4L228.1 202.2L228.1 197.7L228.2 190.3L228.2 181.1L228.3 171.1L228.4 159.1L228.7 169.9L228.9 193.6L229.1 204.8L229.3 175.1L229.4 143.8L229.5 134.7L229.5 131.9L229.5 129.6L229.5 126.8L229.5 120.6L229.6 98.6L229.9 145.1L230.0 163.2L230.0 164.4L230.0 165.6L230.0 166.6L230.0 168.2L230.0 169.9L230.0 175.6L230.1 184.4L230.1 197.4L230.2 201.7L230.2 199.6L230.3 193.3L230.3 183.9L230.4 175.7L230.7 180.4L230.8 190.6L230.9 197.5L231.1 203.1L231.3 159.5L231.7 87.9L231.9 152.3L231.9 160.5L231.9 161.0L231.9 161.1L231.9 161.3L231.9 161.7L231.9 163.2L231.9 164.4L231.9 166.8L231.9 169.4L231.9 170.8L231.9 174.7L232.0 188.1L232.1 199.0L232.1 202.1L232.1 202.0L232.1 201.6L232.1 200.9L232.1 199.7L232.1 198.6L232.1 198.1L232.2 197.4L232.2 194.5L232.3 187.9L232.3 183.4L232.5 188.0L232.7 195.7L232.8 200.6L232.9 203.7L233.0 198.3L233.1 187.9L233.1 169.8L233.2 160.1L233.2 153.9L233.3 134.2L233.5 94.8L233.7 137.6L233.7 160.3L233.7 162.5L233.7 162.7L233.8 163.0L233.8 163.1L233.8 163.4L233.8 164.3L233.8 167.3L233.8 175.5L233.8 185.0L233.9 199.6L234.0 198.2L234.0 188.8L234.1 180.0L234.2 172.1L234.4 178.5L234.7 197.2L234.9 202.3L235.0 186.6L235.1 172.5L235.2 150.9L235.2 145.2L235.2 137.0L235.2 128.3L235.3 117.6L235.4 94.2L235.6 124.5L235.6 142.6L235.6 142.7L235.6 142.9L235.6 143.2L235.6 143.4L235.6 144.0L235.6 144.6L235.6 145.1L235.6 145.4L235.6 145.9L235.6 146.7L235.6 147.7L235.6 150.0L235.7 155.5L235.7 156.9L235.7 159.1L235.7 166.5L235.7 174.8L235.8 183.1L235.8 194.6L235.8 200.5L235.9 198.8L235.9 191.5L236.0 182.4L236.0 175.3L236.1 167.8L236.4 173.1L236.6 195.3L236.9 202.5L237.2 133.7L237.5 81.9L237.7 160.3L237.7 162.7L237.7 164.6L237.7 163.9L237.7 165.3L237.7 164.9L237.7 167.0L237.7 167.9L237.7 169.9L237.7 174.9L237.8 192.8L237.9 201.2L238.1 192.8L238.3 195.3L238.6 203.5L238.9 159.1L239.3 88.2L239.5 161.2L239.5 171.7L239.5 175.3L239.5 176.9L239.5 176.7L239.5 177.5L239.5 177.1L239.5 178.1L239.6 179.9L239.6 188.6L239.7 203.3L239.9 192.5L240.1 195.4L240.4 203.9L240.8 156.8L241.1 86.8L241.3 155.5L241.3 160.9L241.3 162.2L241.3 163.2L241.3 165.7L241.3 168.2L241.4 178.1L241.4 188.1L241.5 202.3L241.7 188.9L241.9 192.9L242.2 202.0L242.5 169.9L242.9 92.5L243.1 142.5L243.1 157.1L243.1 161.3L243.1 163.6L243.1 167.5L243.1 174.2L243.2 191.3L243.3 196.0L243.5 180.2L243.6 169.9L243.8 180.0L244.2 201.9L244.5 152.6L244.9 79.9L245.0 146.0L245.0 146.1L245.0 146.4L245.0 146.6L245.0 146.9L245.0 147.5L245.0 147.9L245.0 148.2L245.0 149.0L245.0 150.8L245.0 155.2L245.1 157.7L245.1 160.1L245.1 166.1L245.1 176.4L245.2 188.6L245.2 201.1L245.2 202.0L245.3 199.6L245.3 195.2L245.4 182.3L245.5 172.8L245.6 164.7L245.9 188.4L246.2 202.5L246.2 204.8L246.2 203.2L246.3 198.7L246.3 195.2L246.3 190.8L246.4 184.7L246.4 177.7L246.4 174.1L246.4 173.1L246.4 172.0L246.4 170.3L246.4 165.3L246.5 155.8L246.6 136.6L246.7 106.9L246.9 97.8L247.0 147.9L247.0 153.4L247.0 157.4L247.0 158.3L247.1 158.5L247.1 158.7L247.1 159.0L247.1 159.8L247.1 165.5L247.1 175.4L247.1 184.8L247.2 196.8L247.2 201.4L247.2 201.4L247.3 194.4L247.4 182.7L247.4 174.3L247.6 163.9L247.8 174.3L248.0 190.8L248.1 200.6L248.4 184.4L248.4 169.6L248.5 161.2L248.5 155.3L248.6 140.6L248.8 85.7L249.0 159.3L249.1 168.7L249.1 174.4L249.1 173.3L249.1 177.0L249.1 175.7L249.1 179.2L249.1 176.8L249.1 179.7L249.1 178.2L249.1 183.5L249.2 188.9L249.2 201.3L249.3 202.1L249.5 189.9L249.8 199.8L250.1 200.1L250.3 171.7L250.4 151.6L250.4 135.2L250.7 87.1L250.9 153.7L250.9 155.2L250.9 155.3L250.9 155.5L250.9 155.8L250.9 156.2L250.9 157.2L250.9 157.4L250.9 158.1L250.9 158.5L250.9 160.0L250.9 161.4L250.9 164.0L250.9 170.0L251.0 195.0L251.2 198.2L251.2 190.0L251.4 182.0L251.6 190.4L251.7 197.5L252.0 200.6L252.3 137.5L252.6 83.3L252.8 146.2L252.8 146.7L252.8 146.9L252.8 147.4L252.8 147.9L252.8 148.5L252.8 149.2L252.8 150.1L252.8 151.4L252.8 152.6L252.8 154.7L252.8 158.4L252.8 165.3L252.8 173.3L252.9 182.7L252.9 195.4L253.0 201.4L253.0 202.4L253.0 203.1L253.0 202.1L253.0 199.0L253.1 195.6L253.1 189.6L253.1 184.2L253.2 179.0L253.4 176.6L253.6 189.4L253.7 196.6L253.9 204.7L254.0 195.9L254.0 190.6L254.1 182.3L254.1 165.6L254.2 146.5L254.4 102.8L254.7 126.7L254.7 154.3L254.7 161.0L254.8 166.8L254.8 170.0L254.8 171.1L254.8 171.6L254.8 171.7L254.8 172.2L254.8 173.0L254.8 179.7L254.9 196.5L254.9 202.2L255.0 195.5L255.1 182.6L255.2 170.7L255.5 176.3L255.7 199.4L256.1 175.0L256.4 99.9L256.6 113.6L256.7 141.8L256.7 145.6L256.7 148.9L256.7 151.0L256.7 156.5L256.7 158.9L256.7 163.0L256.7 170.0L256.8 182.5L256.9 199.5L257.0 194.6L257.1 176.8L257.3 164.9L257.6 187.5L257.8 203.0L258.1 158.4L258.5 85.4L258.7 146.7L258.7 147.3L258.7 147.6L258.7 147.8L258.7 148.4L258.7 149.0L258.7 149.2L258.7 149.6L258.7 150.7L258.7 152.5L258.7 154.0L258.7 156.5L258.7 161.8L258.7 168.9L258.8 177.8L258.8 186.3L258.9 197.9L258.9 201.0L258.9 201.8L259.0 197.9L259.0 194.7L259.0 189.9L259.1 184.9L259.2 180.7L259.3 181.5L259.5 191.0L259.6 197.6L259.8 200.9L260.1 154.5L260.2 133.0L260.2 127.2L260.2 124.4L260.2 123.0L260.2 119.6L260.3 96.5L260.5 79.3L260.5 121.7L260.6 140.4L260.6 143.4L260.6 145.5L260.6 147.5L260.6 149.2L260.6 149.9L260.6 151.7L260.6 155.9L260.6 157.1L260.6 157.5L260.6 158.8L260.6 160.6L260.6 164.4L260.7 171.0L260.7 180.8L260.7 192.2L260.8 200.3L260.8 199.1L260.9 191.7L260.9 184.9L261.0 177.5L261.1 170.2L261.4 180.9L261.4 189.0L261.6 198.2L261.8 200.5L261.9 188.1L261.9 180.8L262.0 170.7L262.0 160.4L262.1 143.6L262.3 95.1L262.5 121.0L262.6 142.7L262.6 142.9L262.6 143.2L262.6 143.6L262.6 144.7L262.6 145.6L262.6 148.0L262.6 149.9L262.6 150.6L262.6 151.3L262.6 152.8L262.6 156.3L262.6 163.1L262.7 170.5L262.7 179.7L262.7 194.5L262.8 201.0L262.9 195.5L262.9 189.0L263.0 182.1L263.1 175.8L263.3 184.8L263.5 193.8L263.6 200.3L263.8 200.7L263.9 181.9L264.0 166.9L264.0 159.9L264.0 155.8L264.0 151.0L264.1 135.7L264.4 81.7L264.6 151.0L264.6 162.6L264.6 163.2L264.6 163.5L264.6 164.0L264.6 165.2L264.6 167.8L264.6 170.1L264.6 172.0L264.7 176.0L264.7 184.0L264.7 195.3L264.8 201.4L264.8 199.4L264.9 193.6L265.0 185.6L265.1 179.3L265.3 183.3L265.4 191.3L265.5 196.6L265.6 201.0L265.7 203.6L265.8 195.2L265.9 181.3L265.9 165.9L266.0 157.8L266.1 135.4L266.2 108.7L266.3 93.1L266.3 83.0L266.4 77.7L266.4 95.1L266.4 103.3L266.4 112.0L266.5 140.3L266.5 151.5L266.5 156.7L266.5 160.7L266.5 166.2L266.6 176.6L266.7 197.1L266.8 189.2L267.0 172.2L267.3 180.7L267.5 201.0L267.8 194.3L268.1 123.9L268.4 143.7L268.5 171.3L268.5 171.9L268.5 172.1L268.5 172.3L268.5 173.0L268.5 174.4L268.5 175.7L268.5 176.4L268.5 177.4L268.5 179.8L268.5 187.9L268.6 195.7L268.6 201.8L268.7 198.6L268.7 192.3L268.8 181.6L269.0 175.3L269.2 187.0L269.3 194.0L269.3 195.5L269.3 196.4L269.4 200.0L269.6 201.8L269.8 174.1L269.9 146.5L270.0 123.1L270.2 89.3L270.3 94.1L270.3 115.0L270.3 127.8L270.3 132.4L270.3 136.7L270.4 148.4L270.4 157.3L270.4 159.8L270.4 164.4L270.4 171.0L270.5 180.2L270.5 194.2L270.6 202.5L270.6 199.6L270.7 193.4L270.8 180.8L270.9 175.0L271.1 184.9L271.2 188.2L271.2 191.0L271.4 200.6L271.6 188.6L271.9 140.4L272.1 108.0L272.2 87.6L272.2 102.9L272.2 111.2L272.2 117.0L272.3 126.8L272.3 153.9L272.3 166.0L272.4 171.1L272.4 177.2L272.4 191.9L272.5 202.5L272.6 199.8L272.6 193.6L272.7 182.9L272.9 180.4L273.1 189.6L273.1 192.5L273.1 193.3L273.1 194.0L273.2 196.0L273.4 203.9L273.7 166.2L273.7 152.6L273.8 143.7L273.8 134.6L273.9 124.2L274.0 108.6L274.1 93.0L274.2 117.3L274.2 126.5L274.2 134.0L274.2 142.2L274.2 154.5L274.3 168.0L274.3 170.7L274.3 174.6L274.3 183.3L274.4 193.6L274.4 202.2L274.5 202.1L274.5 198.9L274.6 195.1L274.6 189.0L274.7 185.9L274.9 192.7L275.0 198.8L275.2 204.7L275.4 186.2L275.5 168.7L275.6 161.1L275.6 154.0L275.7 144.6L275.7 133.6L275.8 115.5L275.9 98.9L276.0 105.9L276.0 114.8L276.0 124.9L276.1 147.0L276.1 171.2L276.2 180.0L276.2 192.3L276.3 202.5L276.3 202.5L276.4 201.7L276.4 201.1L276.4 198.8L276.4 195.1L276.5 192.1L276.6 190.6L276.6 191.9L276.7 194.8L276.7 195.2L276.7 195.9L276.8 198.1L276.9 202.1L277.0 205.6L277.2 198.9L277.3 184.2L277.3 175.6L277.3 171.1L277.4 164.7L277.4 158.6L277.5 150.3L277.5 141.5L277.6 130.1L277.7 115.6L277.8 104.4L277.8 104.7L277.8 113.2L277.8 116.6L277.8 118.9L277.9 126.5L277.9 154.5L278.0 174.9L278.0 182.1L278.0 191.7L278.1 202.5L278.2 204.3L278.2 201.0L278.3 196.7L278.4 195.6L278.6 201.6L278.9 201.4L279.2 164.7L279.3 149.8L279.3 143.8L279.4 136.2L279.4 128.5L279.5 119.7L279.6 109.1L279.6 111.7L279.6 117.7L279.6 121.9L279.6 128.3L279.7 149.3L279.7 172.0L279.8 181.5L279.8 188.0L279.9 198.1L279.9 202.9L280.0 204.6L280.1 201.6L280.1 199.6L280.2 200.3L280.3 200.9L280.3 201.3L280.3 201.9L280.4 204.2L280.7 193.7L280.9 169.4L281.0 157.1L281.1 148.3L281.1 139.8L281.2 131.8L281.3 120.9L281.4 119.9L281.4 131.3L281.4 141.9L281.5 161.4L281.5 179.6L281.6 186.9L281.6 196.9L281.7 203.7L281.7 205.5L281.8 205.0L281.8 203.5L281.9 203.1L282.0 203.4L282.0 203.9L282.1 205.1L282.4 202.6L282.6 173.0L282.7 161.1L282.7 156.2L282.8 149.3L282.8 143.4L282.9 136.4L283.0 125.7L283.1 124.3L283.1 131.9L283.1 136.9L283.1 146.8L283.2 165.4L283.2 176.3L283.2 181.5L283.3 186.0L283.3 191.3L283.4 199.5L283.4 203.8L283.5 205.9L283.5 206.1L283.5 206.2L283.5 206.1L283.6 205.2L283.7 205.1L283.9 206.5L284.1 191.2L284.2 179.5L284.3 172.7L284.3 170.0L284.3 167.8L284.4 163.8L284.4 157.7L284.5 150.9L284.6 143.1L284.6 133.8L284.7 128.1L284.8 137.1L284.8 143.5L284.8 154.6L284.9 176.6L284.9 183.4L285.0 188.3L285.0 197.4L285.1 203.6L285.2 205.5L285.2 206.2L285.2 206.8L285.3 206.5L285.5 206.8L285.8 193.5L285.9 179.0L286.0 172.2L286.0 168.8L286.1 164.1L286.1 160.7L286.1 155.3L286.2 150.8L286.3 144.5L286.3 137.3L286.4 132.7L286.4 138.6L286.5 142.8L286.5 143.5L286.5 144.6L286.5 147.6L286.5 155.9L286.6 175.4L286.6 184.9L286.6 188.8L286.7 194.8L286.8 201.7L286.9 204.6L286.9 205.5L287.0 206.1L287.1 206.5L287.3 200.6L287.4 190.1L287.5 184.7L287.6 180.0L287.6 174.4L287.7 168.5L287.7 163.3L287.8 156.1L287.9 149.1L288.0 140.2L288.1 142.3L288.1 148.2L288.1 154.7L288.2 169.5L288.3 186.9L288.3 194.0L288.4 201.2L288.5 204.3L288.6 205.7L288.8 206.1L289.0 192.2L289.2 181.9L289.2 177.1L289.3 172.3L289.4 166.9L289.5 160.9L289.6 153.4L289.7 145.7L289.7 150.5L289.8 154.1L289.8 155.7L289.8 158.9L289.8 169.8L289.9 181.9L289.9 187.1L289.9 192.2L290.1 200.7L290.2 204.8L290.4 205.7L290.6 195.2L290.7 189.4L290.8 186.0L290.8 181.1L290.9 176.9L291.0 172.6L291.1 166.5L291.1 161.1L291.2 155.7L291.3 150.6L291.4 156.9L291.4 161.5L291.5 168.3L291.5 180.9L291.6 189.9L291.6 193.1L291.6 196.3L291.7 201.6L292.0 205.6L292.3 193.1L292.5 184.7L292.5 180.9L292.6 177.8L292.7 174.2L292.7 170.2L292.8 165.8L292.9 160.5L293.1 157.0L293.1 163.1L293.1 164.3L293.1 165.2L293.1 166.7L293.2 170.2L293.2 178.2L293.2 188.3L293.3 191.0L293.3 195.1L293.5 202.7L293.8 205.1L294.0 195.5L294.1 190.6L294.2 188.0L294.2 185.5L294.3 182.7L294.4 179.7L294.5 176.3L294.6 171.9L294.7 167.5L294.8 163.2L294.9 167.3L294.9 170.4L295.0 174.1L295.0 177.7L295.0 181.0L295.0 187.1L295.1 191.7L295.1 194.6L295.2 198.9L295.4 204.5L295.7 200.1L295.8 196.6L295.9 193.6L295.9 193.2L296.0 190.8L296.1 189.3L296.1 187.0L296.2 184.5L296.3 181.5L296.5 178.3L296.6 174.5L296.8 172.2L297.0 180.6L297.0 186.7L297.1 192.2L297.1 198.8L297.4 204.4L297.6 201.0L297.7 200.1L297.8 198.8L297.9 197.4L298.0 196.5L298.1 195.1L298.2 193.6L298.4 191.9L298.6 190.1L298.9 187.9L299.2 186.5L299.6 186.1L299.9 186.8" stroke="#dc2626" stroke-width="1.2"/>
<path d="M340 210h240" opacity="0.25"/>
<path d="M340 170h240" opacity="0.25"/>
<path d="M340 130h240" opacity="0.25"/>
<path d="M340 90h240" opacity="0.25"/>
<path d="M340 50h240" opacity="0.25"/>
<text x="340" y="34" text-anchor="start" fill="#16a34a" stroke="none" font-weight="bold">Final circuit</text>
<text x="460" y="230" text-anchor="middle" fill="currentColor" stroke="none">One cycle, 1 ms</text>
<path d="M340.2 188.3L340.6 190.6L340.9 193.9L341.3 198.1L341.7 203.0L342.0 208.6L342.3 204.8L342.4 203.7L342.4 203.0L342.5 202.1L342.5 201.0L342.7 198.8L342.9 193.4L343.3 185.9L343.5 185.6L343.7 184.9L343.8 185.5L343.8 185.2L343.9 185.3L344.0 185.5L344.1 185.2L344.2 185.6L344.3 185.3L344.4 185.6L344.6 185.4L344.7 185.6L344.9 185.7L345.1 185.6L345.3 185.7L345.6 185.8L345.9 185.8L346.3 185.9L346.6 186.0L347.0 186.1L347.4 186.1L347.7 186.2L348.1 186.2L348.4 186.3L348.8 186.4L349.2 186.4L349.5 186.4L349.9 186.5L350.2 186.5L350.6 186.5L351.0 186.6L351.3 186.6L351.7 186.6L352.0 186.6L352.4 186.7L352.8 186.7L353.1 186.7L353.5 186.7L353.8 186.7L354.2 186.7L354.6 186.7L354.9 186.8L355.3 186.8L355.6 186.8L356.0 186.8L356.4 186.8L356.7 186.8L357.1 186.8L357.4 186.8L357.8 186.8L358.2 186.8L358.5 186.8L358.9 186.8L359.2 186.8L359.6 186.8L360.0 186.9L360.3 186.9L360.7 186.9L361.0 186.9L361.4 186.9L361.8 186.9L362.1 186.9L362.5 186.9L362.8 186.9L363.2 186.9L363.6 186.9L363.9 186.9L364.3 186.9L364.6 186.9L365.0 186.9L365.4 186.9L365.7 186.9L366.1 186.9L366.4 186.9L366.8 186.9L367.2 186.9L367.5 186.9L367.9 186.9L368.2 186.9L368.6 186.9L369.0 186.9L369.3 186.9L369.7 186.9L370.0 186.9L370.4 186.9L370.8 186.9L371.1 186.9L371.5 186.9L371.8 186.9L372.2 186.9L372.6 186.9L372.9 186.9L373.3 186.9L373.6 186.9L374.0 186.9L374.4 186.9L374.7 186.9L375.1 186.9L375.4 186.9L375.8 186.9L376.2 186.9L376.5 186.9L376.9 186.9L377.2 186.9L377.6 186.9L378.0 186.9L378.3 186.9L378.7 186.9L379.0 186.9L379.4 186.9L379.8 186.9L380.1 186.9L380.5 186.9L380.8 186.9L381.2 186.9L381.6 186.9L381.9 186.9L382.3 186.9L382.6 186.9L383.0 186.9L383.4 186.9L383.7 186.9L384.1 186.9L384.4 186.9L384.8 186.9L385.2 186.9L385.5 186.9L385.9 186.9L386.2 186.9L386.6 186.9L387.0 186.9L387.3 186.9L387.7 186.9L388.0 186.9L388.4 186.9L388.8 186.9L389.1 186.9L389.5 186.9L389.8 186.9L390.2 186.9L390.6 186.9L390.9 186.9L391.3 186.9L391.6 186.9L392.0 186.9L392.4 186.9L392.7 186.9L393.1 186.9L393.4 186.9L393.8 186.9L394.2 186.9L394.5 186.9L394.9 186.9L395.2 186.9L395.6 186.9L396.0 186.9L396.3 186.9L396.7 186.9L397.0 186.9L397.4 186.9L397.8 186.9L398.1 186.9L398.5 186.9L398.8 186.9L399.2 186.9L399.6 186.9L399.9 186.9L400.3 186.9L400.6 186.9L401.0 186.9L401.4 186.9L401.7 186.9L402.1 186.9L402.4 186.9L402.8 186.9L403.2 186.9L403.5 186.9L403.9 186.9L404.2 186.9L404.6 186.9L405.0 186.9L405.3 186.9L405.7 186.9L406.0 186.9L406.4 186.9L406.8 186.9L407.1 186.9L407.5 186.9L407.8 186.9L408.2 186.9L408.6 186.9L408.9 186.9L409.3 186.9L409.6 186.9L410.0 186.9L410.4 186.9L410.7 186.9L411.1 186.9L411.4 186.9L411.8 186.9L412.2 186.9L412.5 186.9L412.9 186.9L413.2 186.9L413.6 186.9L414.0 186.9L414.3 186.9L414.7 186.9L415.0 186.9L415.4 186.9L415.8 186.9L416.1 186.9L416.5 186.9L416.8 186.9L417.2 186.9L417.6 186.9L417.9 186.9L418.3 186.9L418.6 186.9L419.0 186.9L419.4 186.9L419.7 186.9L420.1 186.9L420.4 186.9L420.8 186.9L421.2 186.9L421.5 186.9L421.9 186.9L422.2 186.9L422.6 186.9L423.0 186.9L423.3 186.9L423.7 186.9L424.0 186.9L424.4 186.9L424.8 186.9L425.1 186.9L425.5 186.9L425.8 186.9L426.2 186.9L426.6 186.9L426.9 186.9L427.3 186.9L427.6 186.9L428.0 186.9L428.4 186.9L428.7 186.9L429.1 186.9L429.4 186.9L429.8 186.9L430.2 186.9L430.5 186.9L430.9 186.9L431.2 186.9L431.6 186.9L432.0 186.9L432.3 186.9L432.7 186.9L433.0 186.9L433.4 186.9L433.8 186.9L434.1 186.9L434.5 186.9L434.8 186.9L435.2 186.9L435.6 186.9L435.9 186.9L436.3 186.9L436.6 186.9L437.0 186.9L437.4 186.9L437.7 186.9L438.1 186.9L438.4 186.9L438.8 186.9L439.2 186.9L439.5 186.9L439.9 186.9L440.2 186.9L440.6 186.9L441.0 186.9L441.3 186.9L441.7 186.9L442.0 186.9L442.4 186.9L442.8 186.9L443.1 186.9L443.5 186.9L443.8 186.9L444.2 186.9L444.6 186.9L444.9 186.9L445.3 186.9L445.6 186.9L446.0 186.9L446.4 186.9L446.7 186.9L447.1 186.9L447.4 186.9L447.8 186.9L448.2 186.9L448.5 186.9L448.9 186.9L449.2 186.9L449.6 186.9L450.0 186.9L450.3 186.9L450.7 186.9L451.0 186.9L451.4 186.9L451.8 186.9L452.1 186.9L452.5 186.9L452.8 186.9L453.2 186.9L453.6 186.9L453.9 186.9L454.3 186.9L454.6 186.9L455.0 186.9L455.4 187.0L455.7 187.0L456.1 187.0L456.4 187.0L456.8 187.0L457.2 187.0L457.5 187.0L457.9 187.1L458.2 187.1L458.6 187.2L459.0 187.3L459.3 187.5L459.7 188.2L460.0 189.8L460.4 192.4L460.8 195.8L461.1 200.1L461.5 205.1L461.8 208.9L462.2 202.9L462.6 195.9L462.9 188.3L463.2 185.1L463.3 185.2L463.4 185.1L463.4 185.4L463.5 185.2L463.6 185.3L463.6 185.4L463.7 185.2L463.8 185.5L463.9 185.3L464.0 185.5L464.1 185.4L464.2 185.5L464.3 185.5L464.4 185.5L464.6 185.6L464.8 185.7L465.0 185.7L465.2 185.7L465.4 185.8L465.6 185.8L465.9 185.9L466.2 186.0L466.5 186.0L466.9 186.1L467.2 186.2L467.6 186.3L468.0 186.3L468.3 186.4L468.7 186.4L469.0 186.4L469.4 186.5L469.8 186.5L470.1 186.5L470.5 186.6L470.8 186.6L471.2 186.6L471.6 186.7L471.9 186.7L472.3 186.7L472.6 186.7L473.0 186.7L473.4 186.7L473.7 186.8L474.1 186.8L474.4 186.8L474.8 186.8L475.2 186.8L475.5 186.8L475.9 186.8L476.2 186.8L476.6 186.8L477.0 186.8L477.3 186.8L477.7 186.8L478.0 186.9L478.4 186.9L478.8 186.9L479.1 186.9L479.5 186.9L479.8 186.9L480.2 186.9L480.6 186.9L480.9 186.9L481.3 186.9L481.6 186.9L482.0 186.9L482.4 186.9L482.7 186.9L483.1 186.9L483.4 186.9L483.8 186.9L484.2 186.9L484.5 186.9L484.9 186.9L485.2 186.9L485.6 186.9L486.0 186.9L486.3 186.9L486.7 186.9L487.0 186.9L487.4 186.9L487.8 186.9L488.1 186.9L488.5 186.9L488.8 186.9L489.2 186.9L489.6 186.9L489.9 186.9L490.3 186.9L490.6 186.9L491.0 186.9L491.4 186.9L491.7 186.9L492.1 186.9L492.4 186.9L492.8 186.9L493.2 186.9L493.5 186.9L493.9 186.9L494.2 186.9L494.6 186.9L495.0 186.9L495.3 186.9L495.7 186.9L496.0 186.9L496.4 186.9L496.8 186.9L497.1 186.9L497.5 186.9L497.8 186.9L498.2 186.9L498.6 186.9L498.9 186.9L499.3 186.9L499.6 186.9L500.0 186.9L500.4 186.9L500.7 186.9L501.1 186.9L501.4 186.9L501.8 186.9L502.2 186.9L502.5 186.9L502.9 186.9L503.2 186.9L503.6 186.9L504.0 186.9L504.3 186.9L504.7 186.9L505.0 186.9L505.4 186.9L505.8 186.9L506.1 186.9L506.5 186.9L506.8 186.9L507.2 186.9L507.6 186.9L507.9 186.9L508.3 186.9L508.6 186.9L509.0 186.9L509.4 186.9L509.7 186.9L510.1 186.9L510.4 186.9L510.8 186.9L511.2 186.9L511.5 186.9L511.9 186.9L512.2 186.9L512.6 186.9L513.0 186.9L513.3 186.9L513.7 186.9L514.0 186.9L514.4 186.9L514.8 186.9L515.1 186.9L515.5 186.9L515.8 186.9L516.2 186.9L516.6 186.9L516.9 186.9L517.3 186.9L517.6 186.9L518.0 186.9L518.4 186.9L518.7 186.9L519.1 186.9L519.4 186.9L519.8 186.9L520.2 186.9L520.5 186.9L520.9 186.9L521.2 186.9L521.6 186.9L522.0 186.9L522.3 186.9L522.7 186.9L523.0 186.9L523.4 186.9L523.8 186.9L524.1 186.9L524.5 186.9L524.8 186.9L525.2 186.9L525.6 186.9L525.9 186.9L526.3 186.9L526.6 186.9L527.0 186.9L527.4 186.9L527.7 186.9L528.1 186.9L528.4 186.9L528.8 186.9L529.2 186.9L529.5 186.9L529.9 186.9L530.2 186.9L530.6 186.9L531.0 186.9L531.3 186.9L531.7 186.9L532.0 186.9L532.4 186.9L532.8 186.9L533.1 186.9L533.5 186.9L533.8 186.9L534.2 186.9L534.6 186.9L534.9 186.9L535.3 186.9L535.6 186.9L536.0 186.9L536.4 186.9L536.7 186.9L537.1 186.9L537.4 186.9L537.8 186.9L538.2 186.9L538.5 186.9L538.9 186.9L539.2 186.9L539.6 186.9L540.0 186.9L540.3 186.9L540.7 186.9L541.0 186.9L541.4 186.9L541.8 186.9L542.1 186.9L542.5 186.9L542.8 186.9L543.2 186.9L543.6 186.9L543.9 186.9L544.3 186.9L544.6 186.9L545.0 186.9L545.4 186.9L545.7 186.9L546.1 186.9L546.4 186.9L546.8 186.9L547.2 186.9L547.5 186.9L547.9 186.9L548.2 186.9L548.6 186.9L549.0 186.9L549.3 186.9L549.7 186.9L550.0 186.9L550.4 186.9L550.8 186.9L551.1 186.9L551.5 186.9L551.8 186.9L552.2 186.9L552.6 186.9L552.9 186.9L553.3 186.9L553.6 186.9L554.0 186.9L554.4 186.9L554.7 186.9L555.1 186.9L555.4 186.9L555.8 186.9L556.2 186.9L556.5 186.9L556.9 186.9L557.2 186.9L557.6 186.9L558.0 186.9L558.3 186.9L558.7 186.9L559.0 186.9L559.4 186.9L559.8 186.9L560.1 186.9L560.5 186.9L560.8 186.9L561.2 186.9L561.6 186.9L561.9 186.9L562.3 186.9L562.6 186.9L563.0 186.9L563.4 186.9L563.7 186.9L564.1 186.9L564.4 186.9L564.8 186.9L565.2 186.9L565.5 186.9L565.9 186.9L566.2 186.9L566.6 186.9L567.0 186.9L567.3 186.9L567.7 186.9L568.0 186.9L568.4 186.9L568.8 186.9L569.1 186.9L569.5 186.9L569.8 186.9L570.2 186.9L570.6 186.9L570.9 186.9L571.3 186.9L571.6 186.9L572.0 186.9L572.4 186.9L572.7 186.9L573.1 186.9L573.4 186.9L573.8 186.9L574.2 186.9L574.5 186.9L574.9 186.9L575.2 186.9L575.6 186.9L576.0 186.9L576.3 186.9L576.7 186.9L577.0 186.9L577.4 186.9L577.8 186.9L578.1 186.9L578.5 186.9L578.8 186.9L579.2 186.9L579.6 186.9L579.9 187.0" stroke="#16a34a" stroke-width="1.2"/>
</svg>
{{< /circuit >}}

The limiter was oscillating. The output coil makes a short circuit look like an inductor. When the limiter cuts the current, the coil throws the output voltage up. The limiter's slope resistor sees the higher voltage, and *raises* the limit. The current surges, and the cycle repeats.

{{< circuit caption="The upper half of the limiter. The driver between Q7 and Q13 is left out. The red capacitor makes the limit follow the output's slower movements only." >}}
<svg viewBox="0 0 620 325" width="620" role="img" aria-label="Upper half of the limiter with the slope resistor split and a 10 nanofarad capacitor from its middle to the output" fill="none" stroke="currentColor" stroke-width="1.4" font-family="Helvetica,Arial,sans-serif" font-size="11">
<text x="6" y="74" text-anchor="start" fill="currentColor" stroke="none">Drive from Q7</text>
<path d="M90 70L444 70"/>
<path d="M460 57V83M444 70H460M460 65L478 54V46M460 75L478 86V94"/>
<path d="M478 86l-9 -1.5l4.5 -7z" fill="currentColor"/>
<text x="486" y="74" text-anchor="start" fill="currentColor" stroke="none">Q13</text>
<path d="M478 46L478 26"/>
<text x="486" y="30" text-anchor="start" fill="currentColor" stroke="none">+ rail</text>
<path d="M478 94L478 132.0"/>
<path d="M478 162.0L478 200"/>
<rect x="473" y="132.0" width="10" height="30"/>
<text x="488" y="151.0" text-anchor="start" fill="currentColor" stroke="none">0.22 Ω</text>
<circle cx="478" cy="110" r="2.8" fill="currentColor" stroke="none"/>
<path d="M478 200L560 200"/>
<circle cx="478" cy="200" r="2.8" fill="currentColor" stroke="none"/>
<text x="566" y="204" text-anchor="start" fill="currentColor" stroke="none">Output</text>
<path d="M150 200L478 200"/>
<circle cx="150" cy="70" r="2.8" fill="currentColor" stroke="none"/>
<path d="M150 70V84.0M150 96.0V110M143 84.0H157L150 96.0ZM143 96.0H157" stroke="#2563eb"/>
<path d="M168 122V148M184 135H168M168 130L150 119V111M168 140L150 151V159" stroke="#2563eb"/>
<path d="M150 151l9 -1.5l-4.5 -7z" stroke="#2563eb" fill="#2563eb"/>
<text x="142" y="139" text-anchor="end" fill="#2563eb" stroke="none">Q17</text>
<path d="M150 159L150 200" stroke="#2563eb"/>
<circle cx="150" cy="200" r="2.8" fill="currentColor" stroke="none"/>
<path d="M184 135L300 135" stroke="#2563eb"/>
<path d="M300 135L330.0 135" stroke="#2563eb"/>
<path d="M360.0 135L390 135" stroke="#2563eb"/>
<rect x="330.0" y="130" width="30" height="10" stroke="#2563eb"/>
<text x="345.0" y="125" text-anchor="middle" fill="#2563eb" stroke="none">270 Ω</text>
<path d="M390 135L430 135L430 110L478 110" stroke="#2563eb"/>
<circle cx="230" cy="135" r="2.8" fill="currentColor" stroke="none"/>
<path d="M230 135L230 145.5" stroke="#16a34a"/>
<path d="M230 175.5L230 186" stroke="#16a34a"/>
<rect x="225" y="145.5" width="10" height="30" stroke="#16a34a"/>
<text x="240" y="164.5" text-anchor="start" fill="#16a34a" stroke="none">3.3 kΩ</text>
<circle cx="230" cy="222" r="2.8" fill="currentColor" stroke="none"/>
<path d="M230 186L230 230" stroke="#16a34a"/>
<path d="M230 230L230 240.0" stroke="#16a34a"/>
<path d="M230 270.0L230 280" stroke="#16a34a"/>
<rect x="225" y="240.0" width="10" height="30" stroke="#16a34a"/>
<text x="240" y="259.0" text-anchor="start" fill="#16a34a" stroke="none">3.3 kΩ</text>
<path d="M230 280V289.0M230 301.0V310M223 289.0H237L230 301.0ZM223 301.0H237" stroke="#16a34a"/>
<path d="M220 310H240M224 314H236M228 318H232"/>
<path d="M230 222L300 222" stroke="#dc2626"/>
<path d="M380 222L400 222L400 200" stroke="#dc2626"/>
<path d="M300 222H337.0M337.0 212V232M343.0 212V232M343.0 222H380" stroke="#dc2626"/>
<circle cx="400" cy="200" r="2.8" fill="currentColor" stroke="none"/>
<text x="340" y="250" text-anchor="middle" fill="#dc2626" stroke="none">10 nF, the cure</text>
</svg>
{{< /circuit >}}

A 10 nF capacitor from the middle of the slope resistor to the output cured it. The current now holds at 6 A. A second capacitor that had been added across the limiter's input, to make it "more stable", was making matters worse, and was removed.

This cure relies on the output coil. With the coil removed, the limiter oscillates again. A 10 nF capacitor from the limiter transistor's collector to its base is steady either way, and is what the Carver uses. [Protection Circuits]({{< relref "protection-circuits" >}}) compares them. This design keeps its coil, so either would serve.

**No hand calculation in this book would have found this.** It was found because a fault was simulated, and not only a sine wave.

## The Final Design

### Performance

{{< circuit caption="Simulated distortion. A real amplifier will be worse, for the reasons below." >}}
<svg viewBox="0 0 610 278" width="610" role="img" aria-label="Simulated distortion against frequency at 1 and 100 watts" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M70 82H490" opacity="0.25"/><text x="62" y="86" text-anchor="end" fill="currentColor" stroke="none">0.01%</text>
<path d="M70 166H490" opacity="0.25"/><text x="62" y="170" text-anchor="end" fill="currentColor" stroke="none">0.001%</text>
<path d="M70 250H490" opacity="0.25"/><text x="62" y="254" text-anchor="end" fill="currentColor" stroke="none">0.0001%</text>
<text x="70" y="268" text-anchor="middle" fill="currentColor" stroke="none">20 Hz</text><path d="M70 40V250" opacity="0.12"/>
<text x="210" y="268" text-anchor="middle" fill="currentColor" stroke="none">200</text><path d="M210 40V250" opacity="0.12"/>
<text x="350" y="268" text-anchor="middle" fill="currentColor" stroke="none">2 kHz</text><path d="M350 40V250" opacity="0.12"/>
<text x="490" y="268" text-anchor="middle" fill="currentColor" stroke="none">20 kHz</text><path d="M490 40V250" opacity="0.12"/>
<path d="M70.0 144.0L125.7 142.5L210.0 144.4L265.7 141.9L307.9 139.9L350.0 135.2L405.7 119.1L447.9 102.1L490.0 90.7" stroke="#2563eb" stroke-width="2.2"/>
<text x="498" y="105" text-anchor="start" fill="#2563eb" stroke="none">100 W into 8 Ω</text>
<path d="M70.0 138.7L125.7 138.0L210.0 143.0L265.7 138.8L307.9 137.8L350.0 135.8L405.7 125.3L447.9 109.5L490.0 92.7" stroke="#dc2626" stroke-width="2.2"/>
<text x="498" y="89" text-anchor="start" fill="#dc2626" stroke="none">100 W into 4 Ω</text>
<path d="M70.0 242.0L125.7 237.9L210.0 233.6L265.7 242.0L307.9 226.6L350.0 206.9L405.7 175.1L447.9 150.6L490.0 127.1" stroke="#16a34a" stroke-width="2.2"/>
<text x="498" y="135" text-anchor="start" fill="#16a34a" stroke="none">1 W into 8 Ω</text>
<text x="70" y="24" text-anchor="start" fill="currentColor" stroke="none" font-weight="bold">Distortion</text>
</svg>
{{< /circuit >}}

| Test | *Simulated* |
|------|-----------|
| Distortion, 100 W into 8 Ω | 0.002% at 1 kHz, 0.008% at 20 kHz |
| Distortion, 1 W into 8 Ω | 0.0002% at 1 kHz, 0.003% at 20 kHz |
| Clipping into 8 Ω, rails at 47.1 V | 124 W |
| Ripple at the output | 84 dB below the ripple on the positive rail |

### How Much Does the Bias Matter?

| Across each emitter resistor | 1 W, 1 kHz | 1 W, 20 kHz | 100 W, 20 kHz |
|------------------------------|-----------|-------------|---------------|
| 5 mV | 0.0021% | 0.041% | 0.022% |
| 10 mV | 0.0005% | 0.011% | 0.014% |
| 20 mV | 0.0002% | 0.003% | 0.008% |
| **26 mV** | **0.0002%** | **0.003%** | **0.008%** |
| 50 mV | 0.0001% | 0.001% | 0.013% |

Too little is clearly bad. Too much helps at 1 W and harms at full power, as [Class AB]({{< relref "class-ab" >}}) predicted. Anywhere from 20 to 35 mV is good, so the setting is not delicate.

### Loads

At the full 28 V output, the limiter stays out of the way for 8 Ω at any angle tested up to 60°, and for 4 Ω up to 45°. At 4 Ω and 60° it cuts in, with gross distortion. So a difficult 4 Ω loudspeaker is safe with this amplifier, but not at full volume.

Those 4 Ω tests assume rails that do not sag. The real supply would clip first, as it is not large enough for 200 W.

### Into a Short Circuit

Each upper device gives off 67 W on average, with about 135 W while it conducts. That is within its rating for a moment on a warm heatsink, and not for long. **The limiter buys time, and the relay must use it.** The protection board therefore needs to sense limiting as well as DC and heat. That board is not designed here.

## What the Simulation Leaves Out

| Left out | Effect in reality |
|----------|-------------------|
| Wiring inductance and ground resistance | Often the largest cause of distortion at high frequency. Five nanohenries in the wrong place gives 0.1% at 20 kHz ([Modeling and Simulation]({{< relref "modeling-and-simulation" >}})) |
| The feedback capacitor's own distortion | A rise at low frequency |
| Heating within each cycle | More distortion at low frequency |
| Mismatch between devices | Offset that varies by several millivolts, and perhaps more 2nd harmonic |
| Supply ripple and sag | Hum, and earlier clipping |
| Oscillation above 10 MHz | The reason for the 2.2 Ω and 47 Ω base resistors |

The device models add doubt of their own. Two published models of Q7 differ by nearly two to one in distortion at 100 W and 1 kHz. The output transistors' models lose gain at 5 A faster than the datasheet allows, which adds up to a third. A real build that measures 0.005% there would be doing very well.

## Parts That Matter

| Position | Part | Notes |
|----------|------|-------|
| Q1–Q3, Q17 | KSC1845 | Input pair, tail, upper limiter |
| Q4–Q6, Q8, Q18 | KSA992 | Mirror, follower, limits |
| Q7 | PZTA92 | Voltage stage |
| Q9 | PZTA42 | Current source |
| Q10 | MJE340 | Bias sensor, bolted to the main heatsink |
| Q11, Q12 | MJE15032, MJE15033 | On the main heatsink, with insulators |
| Q13–Q16 | MJL3281A, MJL1302A | On the main heatsink, with insulators |
| R23–R26 | 0.22 Ω, 5 W | Kept clear of capacitors |
| R31 | 22 kΩ, 0.5 W, 1% | Has the full output across it |
| C5 | 100 pF, 200 V, C0G or mica | Carries the full output swing |
| R15 | 1 kΩ fixed, plus 2 kΩ trimmer | See below |
| Relay | Rated for at least 60 V **DC** | Or two contacts in series |

**The trimmer is in the lower arm on purpose.** If its wiper opens, the resistance rises, and the bias *falls*. The range is still dangerous at the other end:

| Total resistance | Idle current per pair (*simulated*) |
|------------------|-----------------------|
| 1 kΩ, trimmer at zero | 1,100 mA |
| 1.2 kΩ | 610 mA |
| 1.4 kΩ | 290 mA |
| 1.58 kΩ | 118 mA |
| 1.8 kΩ | 27 mA |
| 3 kΩ, trimmer at full | 0 |

The range looks generous. A sensor whose voltage is 40 mV higher would need 2.7 kΩ, and a narrower trimmer could not have turned the bias down.


> **Hazard:** At zero, the amplifier would make over 200 W of heat with no signal. The trimmer is set to **maximum resistance** and checked with a meter before first power.

## Layout

Five rules from [PCB Design]({{< relref "pcb-design" >}}) and [Grounding]({{< relref "grounding-and-signal-integrity" >}}) carry most of the benefit:

1. Feedback is taken from one point, where the emitter resistors join.
2. Input ground, feedback ground, and the 220 µF capacitor share one quiet return.
3. The two rail wires run together, close to each other and away from the input pair.
4. Local 220 µF and 0.1 µF capacitors sit beside the output devices.
5. Q5, Q6, Q7, and the 100 pF capacitor form the smallest possible loop.

## First Power

The full procedure is in [Bring-Up and Troubleshooting]({{< relref "bring-up-and-troubleshooting" >}}). These are the values to compare with, at ±51.7 V, warm, and with no signal:

| Between | *Simulated* |
|---------|-----------|
| Output and ground | Within about 20 mV; 3 mV with perfect matching |
| Across R5, 560 Ω | 1.16 V |
| Across R13, 200 Ω | 1.09 V |
| Across R8, 68 Ω | 70 mV |
| Across R12, 47 Ω | 0.26 V |
| Across Q10, collector to emitter | 2.1 V |
| Across R18, 100 Ω | 1.1 V |
| Across each 0.22 Ω | 26 mV, once set |

If one reading is wrong, the chapter on that stage is the place to start.

## What Would Change the Design?

- **A 4 Ω loudspeaker at full power** — three output pairs, a 500 VA transformer or larger, and a new limiter calculation.
- **Less heat** — a lower bias costs distortion first at 20 kHz, and 20 mV is still inside the requirement. Halving the supply's excess voltage helps more.
- **Lower distortion at 20 kHz** — two-pole compensation, or a triple output stage. Both cost stability margin, and layout must improve first.
- **No feedback capacitor** — a DC servo, as in the Onkyo.

## Failure Modes of a New Build

| Symptom | Likely cause, and why | What to measure |
|---------|-----------------------|-----------------|
| Output stuck near one rail | A part reversed, or feedback open | The table above, from Q3 onward |
| Heavy current at once | Trimmer at the wrong end, Q10 miswired, or a missing insulator | R15 cold; collector to heatsink |
| Correct DC, but hot and hazy on the oscilloscope | Oscillation | Output with a ×10 probe; C5; the Zobel network |
| Bias climbs steeply with heat | Q10 not touching the heatsink | Its temperature against the heatsink's |
| Clean at low level, harsh with one loudspeaker | Limiter acting | Voltage from base to emitter of Q17 and Q18 |
| Higher distortion than simulated at 20 kHz only | Rail wiring near the input or feedback | Distortion while the wiring is moved |

A symptom suggests where to measure. It is not a diagnosis.

*Continues in [Bring-Up and Troubleshooting]({{< relref "bring-up-and-troubleshooting" >}}) and [Performance Characterization]({{< relref "performance-characterization" >}}).*

## Sources

- onsemi datasheets: [MJL3281A and MJL1302A](https://www.onsemi.com/pdf/datasheet/mjl3281a-d.pdf), [MJE15032 and MJE15033](https://www.onsemi.com/pdf/datasheet/mje15032-d.pdf), [PZTA42](https://www.onsemi.com/pdf/datasheet/pzta42t1-d.pdf), [PZTA92](https://www.onsemi.com/pdf/datasheet/pzta92t1-d.pdf), [MJE340](https://www.onsemi.com/pdf/datasheet/mje340-d.pdf), [KSA1381](https://www.onsemi.com/pdf/datasheet/ksa1381-d.pdf), and [KSC3503](https://www.onsemi.com/pdf/datasheet/ksc3503-d.pdf)
- onsemi's SPICE models. Those for the PZTA42 and PZTA92 are the MMBTA42 and MMBTA92, the same types in a smaller package. A second published model for the PZTA92 gives 0.0035% at 100 W and 1 kHz, in place of 0.002%
- [ngspice](https://ngspice.sourceforge.io/), version 47
- W. Marshall Leach Jr., [*The Protection Circuit*](https://leachlegacy.ece.gatech.edu/lowtim/prot.html), on limiting the voltage stage's current
- Douglas Self, [*Distortion in Power Amplifiers*](http://www.douglas-self.com/ampins/dipa/dipa.htm), for the general form of the circuit

---
title: "Reliability and Component Selection"
weight: 70
---
{{< katex >}}{{< /katex >}}

# Reliability and Component Selection

A bridge rated for ten tons is not used by ten-ton trucks all day. The margin is not waste. It pays for rust, for bad welds, and for the driver who did not read the sign.

Parts in an amplifier are chosen the same way. One that works at its limit works today. One with margin works in the tenth year. For the three amplifiers in this book, it is the fortieth year or later that matters.

*Calculated* values come from `tools/reliability/`. *Published* values come from makers' papers, datasheets, and service manuals. Nothing here has been measured.

## Two Ways to Fail

{{< circuit caption="The usual picture of failures over time. The shape is typical, and not data from an amplifier." >}}
<svg viewBox="0 0 600 220" width="600" role="img" aria-label="Bathtub curve: a falling early failure rate, a long low middle, and a rise at the end as parts wear out" fill="none" stroke="currentColor" stroke-width="1.5" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M60 30V180H570"/><path d="M180 40V180M430 40V180" stroke-dasharray="4 4" opacity="0.4"/>
<path d="M66 44C84 130 120 152 180 154L430 154C490 152 530 120 556 48" stroke="#2563eb" stroke-width="2.5"/>
<g fill="currentColor" stroke="none"><text x="60" y="20">Failure rate</text><text x="565" y="200" text-anchor="end">Age</text><text x="122" y="60" text-anchor="middle">Early faults</text><text x="305" y="60" text-anchor="middle">Chance</text><text x="475" y="60" text-anchor="middle">Wear</text></g>
</svg>
{{< /circuit >}}

- **Chance.** Any part may fail on any day. Good modern parts do so very rarely. With 300 parts at 10 failures per billion hours each (*assumed*), an amplifier used four hours a day would fail this way about once in 230 years (*calculated*).
- **Wear.** Some parts have something in them that is used up. They all fail at about the same age.

**So an old amplifier is not worn out evenly.** A handful of part types account for most of the trouble. The rest can be left alone.

## What Wears

| Part | What is used up | How it shows |
|------|-----------------|--------------|
| **Electrolytic capacitor** | Its electrolyte, which ages. Small or old types also dry out | Internal resistance rises first, then capacitance falls |
| **Relay and switch** | Contact surface | Intermittent, distorted, or weak channel |
| **Trimmer** | Wiper contact | Jumps in bias or offset |
| **Solder joint** | Metal, by bending with heat | A ring-shaped crack; faults cured by tapping |
| **Thermal compound** | Its fluid | Hotter transistors for the same power |
| **Resistor run hot** | Its film, slowly | Value drifts up; the board browns |
| **Power transistor** | Its die bond and wires, with each heating and cooling | Sudden failure |

What hardly wears: film and ceramic capacitors, cool resistors, transformers, and small transistors kept cool.

## Electrolytic Capacitors

Cornell Dubilier publishes a formula for its own parts:

$$ L = L_b \times \left(4.3 - 3.3 \frac{V}{V_R}\right) \times 2^{(T_b - T)/10} $$

The base life *L<sub>b</sub>* and temperature *T<sub>b</sub>* describe the grade. *V* is the voltage in use, *V<sub>R</sub>* is the rated voltage, and *T* is the temperature *inside* the capacitor. Two lessons follow.

**Temperature rules.** Every 10 °C cooler doubles the life. No other choice comes close.

{{< circuit caption="Calculated from that formula. Modern types: 45 V on a 63 V part, rated 3,000 h at 105 °C and 2,000 h at 85 °C. The old can: 45 V on 50 V." >}}
<svg viewBox="0 0 600 295" width="600" role="img" aria-label="Calculated capacitor life against core temperature for three grades. Each falls by half for every 10 degrees" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M70 250H450" opacity="0.25"/><text x="64" y="254" text-anchor="end" fill="currentColor" stroke="none">1,000 h</text>
<path d="M70 166H450" opacity="0.25"/><text x="64" y="170" text-anchor="end" fill="currentColor" stroke="none">10,000 h</text>
<path d="M70 82H450" opacity="0.25"/><text x="64" y="86" text-anchor="end" fill="currentColor" stroke="none">100,000 h</text>
<path d="M70 40V250" opacity="0.15"/><text x="70" y="268" text-anchor="middle" fill="currentColor" stroke="none">35 °C</text>
<path d="M146 40V250" opacity="0.15"/><text x="146" y="268" text-anchor="middle" fill="currentColor" stroke="none">45 °C</text>
<path d="M222 40V250" opacity="0.15"/><text x="222" y="268" text-anchor="middle" fill="currentColor" stroke="none">55 °C</text>
<path d="M298 40V250" opacity="0.15"/><text x="298" y="268" text-anchor="middle" fill="currentColor" stroke="none">65 °C</text>
<path d="M374 40V250" opacity="0.15"/><text x="374" y="268" text-anchor="middle" fill="currentColor" stroke="none">75 °C</text>
<path d="M450 40V250" opacity="0.15"/><text x="450" y="268" text-anchor="middle" fill="currentColor" stroke="none">85 °C</text>
<path d="M168.8 41.6L176.4 44.1L184.0 46.6L191.6 49.1L199.2 51.7L206.8 54.2L214.4 56.7L222.0 59.3L229.6 61.8L237.2 64.3L244.8 66.8L252.4 69.4L260.0 71.9L267.6 74.4L275.2 77.0L282.8 79.5L290.4 82.0L298.0 84.5L305.6 87.1L313.2 89.6L320.8 92.1L328.4 94.7L336.0 97.2L343.6 99.7L351.2 102.2L358.8 104.8L366.4 107.3L374.0 109.8L381.6 112.4L389.2 114.9L396.8 117.4L404.4 119.9L412.0 122.5L419.6 125.0L427.2 127.5L434.8 130.1L442.4 132.6L450.0 135.1" stroke="#2563eb" stroke-width="2.4"/>
<text x="458" y="139" fill="#2563eb" stroke="none">Modern, 105 °C type</text>
<path d="M70.0 74.1L77.6 76.6L85.2 79.1L92.8 81.6L100.4 84.2L108.0 86.7L115.6 89.2L123.2 91.8L130.8 94.3L138.4 96.8L146.0 99.3L153.6 101.9L161.2 104.4L168.8 106.9L176.4 109.5L184.0 112.0L191.6 114.5L199.2 117.0L206.8 119.6L214.4 122.1L222.0 124.6L229.6 127.2L237.2 129.7L244.8 132.2L252.4 134.7L260.0 137.3L267.6 139.8L275.2 142.3L282.8 144.9L290.4 147.4L298.0 149.9L305.6 152.4L313.2 155.0L320.8 157.5L328.4 160.0L336.0 162.6L343.6 165.1L351.2 167.6L358.8 170.1L366.4 172.7L374.0 175.2L381.6 177.7L389.2 180.3L396.8 182.8L404.4 185.3L412.0 187.8L419.6 190.4L427.2 192.9L434.8 195.4L442.4 198.0L450.0 200.5" stroke="#64748b" stroke-width="2.4"/>
<text x="458" y="204" fill="#64748b" stroke="none">85 °C type</text>
<path d="M70.0 163.7L77.6 166.3L85.2 168.8L92.8 171.3L100.4 173.9L108.0 176.4L115.6 178.9L123.2 181.4L130.8 184.0L138.4 186.5L146.0 189.0L153.6 191.6L161.2 194.1L168.8 196.6L176.4 199.1L184.0 201.7L191.6 204.2L199.2 206.7L206.8 209.3L214.4 211.8L222.0 214.3L229.6 216.8L237.2 219.4L244.8 221.9L252.4 224.4L260.0 227.0L267.6 229.5L275.2 232.0L282.8 234.5L290.4 237.1L298.0 239.6L305.6 242.1L313.2 244.7L320.8 247.2L328.4 249.7L336.0 252.2" stroke="#dc2626" stroke-width="2.4"/>
<text x="344" y="248" fill="#dc2626" stroke="none">1960s large can</text>
<text x="260" y="288" text-anchor="middle" fill="currentColor" stroke="none">Temperature inside the capacitor</text>
</svg>
{{< /circuit >}}

**Voltage margin helps a little.** Running at 70% of the rating doubles the life, compared with 100%. The larger benefit is safety when the mains runs high.

### Reading the Figure Honestly

- The modern part at 55 °C comes out at 190,000 hours, or 130 years at four hours a day. **That is not a real promise.** Seals and chemistry age even when the amplifier is off, and no life test lasted a century.
- The same paper says that large capacitors of the 1960s were rated for about 1,000 hours at 65 °C. By the formula, that is only a few years of evenings. Many have lasted decades. **Rated life is when a part leaves its limits**, for example when its internal resistance has doubled. It is not when it stops working.

So a formula cannot condemn an old capacitor. A [measurement]({{< relref "power-supplies" >}}) can.

### Ripple Current

A reservoir's charging pulses heat it from within. The running example puts 2.5 A RMS through each. That is 0.13 W with a healthy 0.02 Ω, and 0.6 W with an aged 0.1 Ω (*calculated*). Aging makes heat, and heat makes aging.

### Choosing a Replacement

| Property | Choose |
|----------|--------|
| Capacitance | The same, or modestly more |
| Voltage | The same or higher |
| Temperature grade | 105 °C |
| Ripple current | Above what the circuit needs |
| Rated life | Longer is better, at equal temperature |
| Size and lead spacing | It must fit without strain, and the vent must have room |

## Derating

Derating is deliberate margin. A sensible starting point:

| Part | Limit | Use at most |
|------|-------|-------------|
| Electrolytic | Voltage | 80%, with high mains included |
| Film capacitor | Voltage | 70% |
| Resistor | Power | 50% |
| Transistor | Voltage | 75% of its rating, rail to rail |
| Power transistor | Junction temperature | 125 °C, for a 150 °C part |
| Transistor | [Safe area]({{< relref "semiconductor-devices" >}}) | Never crossed, at the *hot* rating |
| Relay contact | DC voltage | Its DC rating, not its AC rating |

These percentages are common practice, and *assumed* here. They are not a standard.

**Why half power for a resistor?** Because its rating describes survival, not comfort. Vishay's 2 W PR02 rises 75 °C for each watt (*published*):

- At its full 2 W in 70 °C air, it reaches 220 °C, exactly the maximum allowed. The datasheet allows a drift of 5% after 1,000 hours.
- At 1 W in 50 °C air, it reaches 125 °C.

The board, the solder, and any capacitor beside it all share that heat.

**Silicon follows a similar rule.** With a typical activation energy of 0.7 eV, a junction at 90 °C lasts about 1.8 times as long as one at 100 °C (*calculated*). Heating and cooling also bend the bond between chip and case. onsemi lists both temperature and temperature *cycling* as causes of wire-bond and die-bond failure (*published*).

## Tolerances

A tolerance is a promise about how wrong a part may be. It matters only where the circuit depends on it.

| Where | Effect of tolerance | Worth paying for? |
|-------|---------------------|-------------------|
| Feedback resistors, 5% | Channels may differ by up to 1.7 dB | A false saving |
| Feedback resistors, 1% | Up to 0.3 dB | **Yes** |
| Feedback resistors, 0.1% | 0.03 dB | No |
| Reservoirs, −20% | 25% more ripple | No: allow for it in the design |
| Emitter resistors, ±5% | One pair takes 52.5% instead of 50% | Rarely |
| Transistor gain, often 2 to 1 | Little, in a good circuit | A good design does not depend on it |

**The best cure for tolerance is feedback or a better circuit, not a better part.** The Onkyo's parts list shows this. It allows three gain grades for its input JFETs, and two for many transistors.

## Finding the Part Today

### When the Original Is No Longer Made

Most transistors in the three amplifiers have been discontinued. A substitute must match more than voltage and current:

| Property | Why |
|----------|-----|
| Voltage, current, power | Survival |
| Safe area, at the real voltage | Survival into a loudspeaker |
| Speed | A faster part can make an old circuit oscillate |
| Gain, and how it falls at high current | Drive and distortion |
| Capacitance | Stability |
| Pin order and case | Japanese and American pinouts often differ |
| Mounting tab | May be connected to the collector |

**Output devices are replaced as a set** within a channel, of one type and preferably one batch.

A few parts have modern equivalents. Linear Systems makes the LSK389 to replace the Toshiba 2SK389 that the Onkyo uses. The two are not guaranteed to be identical, so the offset and stability need checking afterwards.

### Counterfeits

Discontinued power transistors are a favorite target. A small, cheap chip is packed in a case marked as a famous part. It works on the bench, and dies at the first loud passage.

- **Buy from an authorized distributor.** If the part has been discontinued for years, a large, cheap supply of "new" ones is itself a warning.
- **Prefer a current part** from a known maker to a rare original from an unknown seller.
- **Compare** weight, printing, and leads with a known good one.
- **Test at power**, with a current limit and a heatsink. A simple tester uses a few milliamps, and cannot show a small chip.

## In the Three Amplifiers

The voltage margin on the main capacitors, from the manuals:

| Amplifier | Rail and rating | Used | With mains 10% high |
|-----------|-----------------|------|---------------------|
| Marantz | 48 V on 55 V | 87% | 96% |
| Onkyo | 52.3 V on 63 V | 83% | 91% |
| Carver, low rails | 40 V on 50 V | 80% | Regulated |
| Carver, high rails | 74 V on 80 V | **92%** | Regulated |

- **Marantz** — the oldest, and the one with the least margin on an unregulated rail. Mains voltage today is often higher than in the 1970s, so the rail should be measured. Replacements of 63 V or more restore the margin.
- **Onkyo** — sensible throughout, with 1/2 W and 1 W metal oxide resistors at the points that run warm. Its TA7317P protection chip and its input JFETs are probably the hardest parts to find.
- **Carver** — the high rails depend on the control loop to stay within 80 V. If the triac or loop fails, they may not. A maker's bulletin also asks for two capacitors to be spaced off the board, because they vent from the *bottom*.

## What to Replace, and What to Leave

Replacing everything is not maintenance. Each joint disturbed is a chance for a new fault, and an old board forgives few of them.

| Group | Parts |
|-------|-------|
| **Replace on sight** | Anything bulging, leaking, burnt, or cracked; mains capacitors of old paper types |
| **Measure, then decide** | Reservoirs; small electrolytics near heat; relay contacts; trimmers; resistors on browned board |
| **Refresh when open** | Thermal compound on any device already removed; doubtful solder joints |
| **Leave alone** | Film and ceramic capacitors, cool resistors, working transistors, the transformer |

> **Hazard:** Fuses, thermal fuses, mains capacitors, and flameproof resistors are safety parts. Each is replaced only with the same type and rating, and the correct safety approval. An ordinary part in its place may work perfectly until the day it starts a fire.

### An Order of Work

1. **Record everything first**: rails, offset, bias, ripple, and photographs.
2. **Repair the fault before renewing parts.** Two changes at once hide each other.
3. **Replace a few parts at a time**, and measure again after each group.
4. **Check polarity twice.** A reversed electrolytic can burst.
5. **Start on a [limiter]({{< relref "bring-up-and-troubleshooting" >}})**, with no loudspeaker.
6. **Leave it running for some hours** into a dummy load, under supervision. New parts and new joints fail early, or not for a long time.
7. **Set the bias again** once warm.

An amplifier that has not been used for years deserves extra care. The insulating layer in its electrolytics thins with disuse, and they leak until it rebuilds. The voltage is raised slowly, with the current watched. This does not apply to the Carver: how its control loop behaves at reduced mains voltage is still an open question.

## Failure Modes

| Symptom | Likely cause, and why | What to measure |
|---------|-----------------------|-----------------|
| Hum in both channels, growing over years | Aged reservoirs | Ripple; capacitance and internal resistance, out of circuit |
| Fault that comes and goes with warmth | Cracked solder joint | Voltage at the suspect joint while warming and gently pressing with an insulated tool |
| Fault cured by working a control or switch | Dirty contacts | Voltage across the contact |
| Bias that jumps | Worn trimmer | Bias while the trimmer is lightly touched with an insulated tool |
| Resistor far above its marked value | Years of heat | Its power, and whether something else overloads it |
| New output devices fail at the first loud passage | Counterfeit, poor mounting, or the first fault still there | Mounting and insulator first; then the old parts against the new |
| New noise or hum after replacing every capacitor | A disturbed ground, lifted copper, or a reversed part | The work itself, against the photographs |

A symptom suggests where to measure. It is not a diagnosis.

*This completes Real-World Engineering. The next part, [Applied Design]({{< relref "applied-design" >}}), puts it to use.*

## Sources

- Sam G. Parler, Jr., [*Reliability of CDE Aluminum Electrolytic Capacitors*](https://www.cde.com/resources/technical-papers/reliability.pdf), Cornell Dubilier, 2004: the life formula, the order in which properties fail, and capacitors of the 1960s
- onsemi, [*Quality & Reliability Handbook*](https://www.onsemi.com/pub/collateral/hbd851-d.pdf), HBD851/D: failure mechanisms and activation energies
- Vishay, [PR01, PR02, and PR03 power resistors](https://www.vishay.com/docs/28729/pr010203.pdf)
- *Onkyo Service Manual, Model A-8170*, pages 10 and 11; *Marantz Model 2275 Service Manual*, parts list; *Carver M-500t Service Manual*, page 14 and bulletin M-500t-1

Further reading, not yet reviewed for this page: Rod Elliott, [*Counterfeit Transistors*](https://sound-au.com/counterfeit.htm)

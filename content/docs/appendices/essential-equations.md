---
title: "Essential Mathematics and Equations"
weight: 10
---

{{< katex >}}{{< /katex >}}

# Essential Mathematics and Equations

A carpenter owns many tools and reaches for about ten. Amplifier work is similar. The equations below do most of it, and the chapters explain where they come from.

Each table has a worked value, from the running example where possible: **1 V in, 100 W into 8 Ω, 40 V peak, 5 A peak**, with 47 V rails where a rail is needed. All values are *calculated*.

> **Every equation here is a simplification.** Its limits are in the chapter it links to. An answer within 20% is usually enough to choose a part or find a fault.

## The Mathematics

### Prefixes

| Prefix | Factor | Prefix | Factor |
|--------|--------|--------|--------|
| p, pico | 10<sup>−12</sup> | k, kilo | 10<sup>3</sup> |
| n, nano | 10<sup>−9</sup> | M, mega | 10<sup>6</sup> |
| µ, micro | 10<sup>−6</sup> | G, giga | 10<sup>9</sup> |
| m, milli | 10<sup>−3</sup> | | |

Some pairs save time: volts over kilohms give milliamps, and kilohms times microfarads give milliseconds.

### Five Ideas

| Idea | In this book it means |
|------|-----------------------|
| **Slope** | Gain is the slope of output against input. If the slope changes, there is distortion. |
| **Logarithm** | Multiplying becomes adding. Decibels rest on it, and so does a transistor's base voltage. |
| **Exponential** | A change in proportion to what is left. Capacitors charge this way, and are 63% done after one *RC*, and 99% after five. |
| **Root of the sum of squares** | How unrelated things add, such as noise, harmonics, and errors. 3 and 4 make 5, not 7. |
| **Phase** | A delay, written as part of a cycle. 90° is a quarter of a cycle. A resistor and a reactance add at right angles, so they also combine as squares. |

### Why a Curve Makes Harmonics

Squaring a sine wave gives a constant and a new sine at twice the frequency:

$$\sin^2 \omega t = \frac{1}{2} - \frac{1}{2} \cos 2 \omega t$$

So a lopsided curve makes a 2nd harmonic and a small DC shift. A cubed term makes a 3rd. [Understanding Distortion]({{< relref "understanding-distortion" >}}) builds on this.

## Circuits

| Quantity | Equation | Worked value |
|----------|----------|--------------|
| Ohm's law | *V* = *I* × *R* | 5 A × 8 Ω = 40 V |
| Power | *P* = *V*<sub>RMS</sub>² / *R* | 28.28² / 8 = 100 W |
| Divider | *V*<sub>out</sub> = *V*<sub>in</sub> × *R*₂ / (*R*₁ + *R*₂) | |
| Parallel resistors | *R* = *R*₁*R*₂ / (*R*₁ + *R*₂) | 8 Ω and 8 Ω: 4 Ω |
| RC corner, −3 dB | *f* = 1 / (2π*RC*) | 22 kΩ, 4.7 µF: 1.5 Hz |
| Capacitor's reactance | *X* = 1 / (2π*fC*) | 100 nF at 20 kHz: 80 Ω |
| Inductor's reactance | *X* = 2π*fL* | 2 µH at 20 kHz: 0.25 Ω |
| Resonance | *f* = 1 / (2π√(*LC*)) | 2 µH and 2 µF: 80 kHz |
| Capacitor's energy | *E* = ½*CV*² | 10,000 µF at 47 V: 11 J |
| Resistor noise | *e* = √(4*kTRB*) | 10 kΩ, 20 kHz bandwidth: 1.8 µV |

## Power, Rails, and Heat

| Quantity | Equation | Worked value |
|----------|----------|--------------|
| Peak from RMS | *V*<sub>peak</sub> = 1.414 × *V*<sub>RMS</sub> | 40 V |
| Average current from each rail, Class B | *I*<sub>peak</sub> / π | 5 / π = 1.6 A |
| Supply power, Class B | 2 × *V*<sub>rail</sub> × *I*<sub>peak</sub> / π | 150 W |
| Heat | Supply power − output power | 50 W |
| Worst heat, Class B | 2*V*<sub>rail</sub>² / (π²*R*<sub>L</sub>) | 56 W |
| Efficiency, Class B | (π/4) × *V*<sub>peak</sub> / *V*<sub>rail</sub> | 67% |
| Standing current, push-pull Class A | *I*<sub>peak</sub> / 2 | 2.5 A |
| Supply ripple, peak to peak | *I* / (2*f*<sub>mains</sub>*C*) | 1.6 A, 10,000 µF, 60 Hz: 1.3 V |
| Junction temperature | *T*<sub>air</sub> + heat × thermal resistance | 25 °C + 25 W × 3 °C/W = 100 °C |

Chapters: [Class AB]({{< relref "class-ab" >}}), [Class A]({{< relref "class-a" >}}), [Power Supplies]({{< relref "power-supplies" >}}), and [Thermal Engineering]({{< relref "thermal-engineering" >}}).

## Transistors

| Quantity | Equation | Worked value |
|----------|----------|--------------|
| Thermal voltage | *V*<sub>T</sub> = *kT* / *q* | About 26 mV near room temperature |
| Base-emitter voltage | Rises about 60 mV for each ten times the current | |
| The same, with heat | Falls about 2 mV for each °C | 50 °C hotter: 0.1 V lower |
| Transconductance | *g*<sub>m</sub> = *I*<sub>C</sub> / *V*<sub>T</sub> | 1 mA: 38 mS |
| Emitter resistance | *r*<sub>e</sub> = *V*<sub>T</sub> / *I*<sub>C</sub> | 1 mA: 26 Ω |
| Base current | *I*<sub>B</sub> = *I*<sub>C</sub> / β | 5 A, gain of 75: 67 mA |
| Voltage across a V<sub>BE</sub> multiplier | *V*<sub>BE</sub> × (1 + *R*<sub>upper</sub> / *R*<sub>lower</sub>) | 0.65 V × 4 = 2.6 V |
| Idle current | Voltage across *R*<sub>E</sub> / *R*<sub>E</sub> | 26 mV across 0.22 Ω: 118 mA |

Chapters: [Semiconductor Devices]({{< relref "semiconductor-devices" >}}), [Bias Networks]({{< relref "bias-networks" >}}), and [Output Stage]({{< relref "output-stage" >}}).

## Feedback and Speed

$$G = \frac{A}{1 + A\beta} \approx \frac{1}{\beta} = 1 + \frac{R_F}{R_G}$$

*A* is the gain without feedback. Here β is the fraction of the output fed back, and not a transistor's current gain. The two share a letter, and nothing else.

| Quantity | Equation | Worked value |
|----------|----------|--------------|
| Distortion with feedback | Open-loop distortion / (1 + *A*β), roughly | 1% with 40 dB: 0.01% |
| Crossover frequency | *f*<sub>c</sub> = *g*<sub>m</sub> / (2π*CG*) | 7.9 mS, 100 pF, 28.3: 444 kHz |
| Slew rate available | *I*<sub>tail</sub> / *C* | 2 mA, 100 pF: 20 V/µs |
| Slew rate needed | 2π*f* × *V*<sub>peak</sub> | 20 kHz, 40 V: 5.0 V/µs |
| Phase margin | 180° − the loop's extra phase at *f*<sub>c</sub> | 60° or more is a common aim |
| Damping factor | *R*<sub>L</sub> / *Z*<sub>out</sub> | 8 / 0.16 = 50 |

Chapters: [Feedback Networks]({{< relref "feedback-networks" >}}), [Frequency Compensation]({{< relref "frequency-compensation" >}}), and [Voltage Amplification Stage]({{< relref "voltage-amplification-stage" >}}).

## Switching Amplifiers

| Quantity | Equation | Worked value |
|----------|----------|--------------|
| Output voltage | *V*<sub>rail</sub> × (2*D* − 1) | Duty cycle 0.9, 47 V: 38 V |
| Filter corner | 1 / (2π√(*LC*)) | 22 µH and 0.47 µF: 49 kHz |
| Gate current | Gate charge / switching time | 30 nC in 30 ns: 1 A |
| Voltage from a stray inductance | *V* = *L* × (change in current / time) | 10 nH, 5 A in 10 ns: 5 V |

Chapter: [Class D Subsystems]({{< relref "class-d-subsystems" >}}).

## Checking an Answer

1. **Check the units.** An answer in seconds is not a frequency.
2. **Guess first.** A surprise is then visible.
3. **Try an extreme.** With no load, or at zero frequency, does the equation still make sense?
4. **Work it out a second way.** Supply power less heat should equal the output.
5. **Drop false digits.** Resistors with 1% tolerance cannot support an answer to five figures.

*Continues in [Decibels, RMS, and Peak Conversions]({{< relref "decibels-and-levels" >}}) and [Reading Semiconductor Datasheets]({{< relref "reading-semiconductor-datasheets" >}}).*

## Sources

- The linked chapters, which derive the equations and list their own sources
- Calculations: `tools/appendices/reference_numbers.py`

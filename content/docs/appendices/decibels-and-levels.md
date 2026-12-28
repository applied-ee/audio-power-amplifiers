---
title: "Decibels, RMS, and Peak Conversions"
weight: 20
---

{{< katex >}}{{< /katex >}}

# Decibels, RMS, and Peak Conversions

A road sign may say 10 km, 6 miles, or 15 minutes. All three describe the same road, and trouble starts only when the unit is left off.

One amplifier output can be called 100 W, 28.28 V, 40 V, 80 V, 20 dBW, or 31.2 dBu. This page converts between them. Values are *calculated*, unless marked otherwise.

## Four Sizes of One Sine Wave

{{< circuit caption="A sine wave that delivers 100 W to 8 Ω, named in four ways." >}}
<svg viewBox="0 0 600 260" width="600" role="img" aria-label="A 100 W sine wave into 8 ohms has a peak of 40 V, an RMS value of 28.28 V, a peak-to-peak value of 80 V, and an average of zero" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<g stroke="#64748b" stroke-width="0.8">
<path d="M60 130.0H360"/>
</g>
<path stroke="#2563eb" stroke-width="2" d="M60.0 130.0L63.0 118.0L66.0 106.1L69.0 94.7L72.0 83.8L75.0 73.6L78.0 64.3L81.0 56.0L84.0 48.9L87.0 43.1L90.0 38.7L93.0 35.7L96.0 34.2L99.0 34.2L102.0 35.7L105.0 38.7L108.0 43.1L111.0 48.9L114.0 56.0L117.0 64.3L120.0 73.6L123.0 83.8L126.0 94.7L129.0 106.1L132.0 118.0L135.0 130.0L138.0 142.0L141.0 153.9L144.0 165.3L147.0 176.2L150.0 186.4L153.0 195.7L156.0 204.0L159.0 211.1L162.0 216.9L165.0 221.3L168.0 224.3L171.0 225.8L174.0 225.8L177.0 224.3L180.0 221.3L183.0 216.9L186.0 211.1L189.0 204.0L192.0 195.7L195.0 186.4L198.0 176.2L201.0 165.3L204.0 153.9L207.0 142.0L210.0 130.0L213.0 118.0L216.0 106.1L219.0 94.7L222.0 83.8L225.0 73.6L228.0 64.3L231.0 56.0L234.0 48.9L237.0 43.1L240.0 38.7L243.0 35.7L246.0 34.2L249.0 34.2L252.0 35.7L255.0 38.7L258.0 43.1L261.0 48.9L264.0 56.0L267.0 64.3L270.0 73.6L273.0 83.8L276.0 94.7L279.0 106.1L282.0 118.0L285.0 130.0L288.0 142.0L291.0 153.9L294.0 165.3L297.0 176.2L300.0 186.4L303.0 195.7L306.0 204.0L309.0 211.1L312.0 216.9L315.0 221.3L318.0 224.3L321.0 225.8L324.0 225.8L327.0 224.3L330.0 221.3L333.0 216.9L336.0 211.1L339.0 204.0L342.0 195.7L345.0 186.4L348.0 176.2L351.0 165.3L354.0 153.9L357.0 142.0L360.0 130.0"/>
<path stroke="#dc2626" stroke-dasharray="5 4" d="M60 34.0H370"/>
<text x="376" y="38" text-anchor="start" fill="#dc2626" stroke="none">Peak: 40 V</text>
<path stroke="#16a34a" stroke-dasharray="5 4" d="M60 62.1H370"/>
<text x="376" y="66" text-anchor="start" fill="#16a34a" stroke="none">RMS: 28.28 V</text>
<path stroke="#dc2626" stroke-dasharray="5 4" d="M60 226.0H370"/>
<path d="M490 34.0V226.0M485 34.0h10M485 226.0h10"/>
<text x="500" y="134" text-anchor="start" fill="currentColor" stroke="none">Peak-to-peak:</text>
<text x="500" y="150" text-anchor="start" fill="currentColor" stroke="none">80 V</text>
<text x="376" y="134" text-anchor="start" fill="currentColor" stroke="none">Average: 0 V</text>
<text x="52" y="134" text-anchor="end" fill="currentColor" stroke="none">0</text>
</svg>
{{< /circuit >}}

| Name | Meaning | Used for |
|------|---------|----------|
| **Peak** | Farthest point from zero | Rail voltage, clipping, peak current |
| **Peak-to-peak** | Lowest point to highest | Oscilloscope readings |
| **RMS** | The DC voltage that would heat a resistor equally | Power, meters, noise |
| **Average** | The mean over whole cycles, zero for a sine wave | DC offset |

**For a sine wave only:**

| To get | From | Multiply by |
|--------|------|-------------|
| Peak | RMS | 1.414 |
| RMS | Peak | 0.707 |
| Peak-to-peak | RMS | 2.828 |
| RMS | Peak-to-peak | 0.354 |

An amplifier's *gain* is the same in any of them, provided the input and output are both given in the same one. Dividing a peak-to-peak output by an RMS input is a classic mistake, and makes a gain of 28 look like 80.

### Other Shapes

The **crest factor** is the peak divided by the RMS value. Simple meters measure an average and assume a sine wave, so other shapes fool them:

| Shape | Crest factor | In decibels | Error of a simple meter |
|-------|--------------|-------------|-------------------------|
| Square | 1.00 | 0 dB | 11% high |
| Sine | 1.41 | 3.0 dB | None |
| Triangle | 1.73 | 4.8 dB | 4% low |

Music has a much higher crest factor, often 10 to 20 dB. That is why an amplifier can clip on peaks while its average power is only a few watts. A meter marked **true RMS** handles other shapes, within its limits of bandwidth and crest factor.

### "RMS Power"

There is no such thing, strictly. RMS voltage is used to work out **average power**, and average power is what heats a load. "100 W RMS" in a brochure nearly always means 100 W of average power from a sine wave.

## Decibels

A decibel describes a **ratio**. It always compares two things.

$$\text{dB} = 10 \log_{10} \frac{P_2}{P_1} \qquad \text{dB} = 20 \log_{10} \frac{V_2}{V_1}$$

The two formulas agree when both voltages are across the same resistance, because power follows voltage squared.

| Decibels | Voltage ratio | Power ratio |
|----------|---------------|-------------|
| 0 dB | 1 | 1 |
| 0.1 dB | 1.012 | 1.023 |
| 1 dB | 1.12 | 1.26 |
| 3 dB | 1.41 | 2 |
| 6 dB | 2 | 4 |
| 10 dB | 3.16 | 10 |
| 20 dB | 10 | 100 |
| 40 dB | 100 | 10,000 |
| 60 dB | 1,000 | 1,000,000 |
| 80 dB | 10,000 | 100,000,000 |

A minus sign turns the ratio over: −20 dB is one tenth of the voltage.

**Decibels add where ratios multiply.** A gain of 28.28 is 29 dB. Put a half-voltage attenuator before it, at −6 dB, and the total is 23 dB. Other values can be built the same way: 26 dB is 20 + 6, so 10 × 2 = 20 times the voltage.

## Decibels That Name a Level

A letter after "dB" fixes the reference, and turns a ratio into a level:

| Unit | 0 dB means | Seen on |
|------|-----------|---------|
| dBW | 1 W | Power ratings |
| dBV | 1 V RMS | Consumer equipment; −10 dBV is 0.316 V |
| dBu | 0.775 V RMS | Professional equipment; +4 dBu is 1.23 V |
| dBm | 1 mW | Radio, and older audio with 600 Ω loads |
| dBFS | Digital full scale | Converters and audio interfaces |
| dBc | The signal itself | Harmonics on a spectrum |
| dB SPL | 20 µPa of sound pressure | Loudspeakers |

A level in dBV is 2.2 dB lower than the same level in dBu.

> **Watch for dBFS.** By the convention in AES17, a full-scale *sine wave* reads 0 dBFS. Some software uses a full-scale *square wave*, and then the same sine reads −3 dBFS. A check tone settles which is in use.

## One Amplifier, Every Unit

Into 8 Ω, for the running example and its neighbors:

| Power | RMS | Peak | Peak-to-peak | dBW | dBu | Below 100 W |
|-------|-----|------|--------------|-----|-----|-------------|
| 1 mW | 0.089 V | 0.126 V | 0.25 V | −30 | −18.8 | 50 dB |
| 100 mW | 0.894 V | 1.26 V | 2.53 V | −10 | 1.2 | 30 dB |
| **1 W** | **2.83 V** | **4.00 V** | **8.00 V** | **0** | **11.2** | **20 dB** |
| 10 W | 8.94 V | 12.6 V | 25.3 V | 10 | 21.2 | 10 dB |
| 50 W | 20.0 V | 28.3 V | 56.6 V | 17 | 28.2 | 3 dB |
| **100 W** | **28.3 V** | **40.0 V** | **80.0 V** | **20** | **31.2** | **0 dB** |
| 200 W | 40.0 V | 56.6 V | 113 V | 23 | 34.3 | −3 dB |

The 2.83 V used in loudspeaker ratings is 1 W into 8 Ω. **Into 4 Ω it is 2 W**, which flatters a 4 Ω loudspeaker by 3 dB.

## Distortion and Noise

| Percent | Decibels |
|---------|----------|
| 10% | −20 dB |
| 1% | −40 dB |
| 0.1% | −60 dB |
| 0.01% | −80 dB |
| 0.008% | −82 dB |
| 0.001% | −100 dB |

### Adding Levels

Decibels of unrelated signals cannot simply be added. Noise and harmonics combine as the root of the sum of the squares:

| Two sources | Total |
|-------------|-------|
| Equal, unrelated, such as two noises | 3 dB above one of them |
| Equal, and exactly in step | 6 dB above one |
| Equal, and exactly opposed | Nothing at all |
| Unrelated, one 10 dB lower | 0.4 dB above the larger |

The last row is useful. **A noise source 10 dB below the largest one is hardly worth fixing.**

### Weighting

A-weighting reduces the frequencies the ear notices least at low levels:

| Frequency | 50 Hz | 60 Hz | 100 Hz | 120 Hz | 1 kHz | 3 kHz | 10 kHz | 20 kHz |
|---|---|---|---|---|---|---|---|---|
| Change | −30 dB | −27 dB | −19 dB | −17 dB | 0 dB | +1 dB | −2 dB | −9 dB |

An amplifier with mostly 60 Hz hum can therefore look 27 dB better on paper after weighting. [Noise and Dynamic Range]({{< relref "noise-and-dynamic-range" >}}) covers the consequences.

## Common Mistakes

| Symptom | Likely mistake |
|---------|----------------|
| Gain wrong by 1.4 or 2.8 times | Peak, peak-to-peak, and RMS mixed |
| Power wrong by exactly 2 | Peak voltage used where RMS belongs |
| A result out by a factor of two *in decibels* | 10 log used for voltage, or 20 log for power |
| A level 2.2 dB out | dBV and dBu confused |
| A digital level 3 dB out | Two meanings of dBFS |
| Power gain does not match voltage gain in dB | Input and output resistances differ |

*Continues in [Essential Mathematics and Equations]({{< relref "essential-equations" >}}).*

## Sources

- Calculations: `tools/appendices/reference_numbers.py`. The A-weighting values use the standard formula, commonly attributed to IEC 61672-1; the standard itself was not read
- The dBFS convention is commonly attributed to AES17; the standard itself was not read

---
title: "Audio Measurement Standards and Methodology"
weight: 50
---

# Audio Measurement Standards and Methodology

Two bakers can each sell "a loaf". Only a rule about weight makes their prices comparable.

Measurement standards are such rules. They do not say whether an amplifier is good. They say how it was tested, so that two numbers can be put side by side.

> **What was read:** The United States rule is public, and the parts described here were read. The IEC, AES, and CTA standards are sold, and **were not read**. For those, this page gives only their scope, from their publishers' or reviewers' summaries.

## Who Writes the Rules

| Document | Covers | Status |
|----------|--------|--------|
| **16 CFR Part 432** | Power claims for home amplifiers sold in the United States | Law. Issued in 1974, last amended in 2024 |
| **IEC 60268-3** | Amplifiers in sound systems: how to specify and measure them | Edition 5, 2018 |
| **ANSI/CTA-490-B** | Test methods for home amplifiers, preamps, and receivers on mains power | 2020, according to CTA |
| **AES17** | Digital audio equipment, and its measuring filter | Revised in 2020 |
| **IHF, and EIA RS-490** | Older American methods, before CTA-490 | Replaced, but found on many vintage specifications |

"IHF" stands for the Institute of High Fidelity. In the Onkyo and Carver manuals, "IHF-A" beside a noise figure most likely means A-weighting (*inferred*).

## The American Power Rule

This is the most useful one to know, because it is exact, public, and short. Since the 2024 amendment, a rated power must be measured like this (*published*):

| Condition | Requirement |
|-----------|-------------|
| Load | 8 Ω |
| Frequencies | Any from 20 Hz to 20 kHz |
| Distortion | THD+N no more than **1.0%** |
| Levels | From 250 mW up to the rated power |
| Channels | At least front left and right together, at full rated power |
| Warm-up | One hour, all channels, at **one eighth** of rated power, 1 kHz |
| Duration | At least five minutes at rated power |
| Air | Still, at 25 °C or more |
| Mains | 120 V, 60 Hz for home use in the United States |

The result carries the label "FTC Power Output Rating". Any other power figure must be less prominent, and must say that it was not tested to this standard. Special terms apply to powered subwoofer systems.

**Older ratings followed a different version.** Before 2024, the maker chose and disclosed the frequency range and the distortion limit. Before the change made in 2000, the warm-up was at one third of rated power. [Reverse Engineering Commercial Amplifiers]({{< relref "reverse-engineering-commercial-amplifiers" >}}) shows what that asked of a heatsink.

> **Hazard:** An hour of warm-up, and five minutes at full power, are hard on an amplifier and on its load. This is a test for a healthy design with a cooled dummy load, and never for a fresh repair. Do not leave it unattended.

## Conditions That Change the Number

A specification that leaves out its conditions cannot be compared:

| Measurement | Must also state | How much it can matter |
|-------------|-----------------|------------------------|
| Power | Load, distortion, frequencies, channels driven, duration | The Onkyo: 80 W continuous into 8 Ω, or 224 W dynamic into 2 Ω |
| THD+N | Level, frequency, bandwidth | At 20 kHz, a 20 kHz limit hides *every* harmonic |
| Noise | Reference level, bandwidth, weighting, input termination | 60 Hz hum drops 27 dB with A-weighting |
| Response | Limits in dB, level, load | "20 Hz to 20 kHz" alone says nothing |
| Damping factor | Load and frequency | Often many times lower at 20 kHz |
| Intermodulation | Both frequencies, and their ratio | Results from different tests cannot be compared |
| Slew rate | Load, and whether the input was filtered | |

### Bandwidth

| Measuring bandwidth | Suits |
|-----------|-------|
| 20 kHz | Noise, and distortion of low and middle tones |
| 80 kHz | Distortion at 10 and 20 kHz |
| Wider still | Finding oscillation |

White noise measured to 80 kHz reads 6 dB higher than to 20 kHz. Neither is wrong.

[Class D]({{< relref "designing-a-class-d-amplifier" >}}) amplifiers need more care, because the remains of the switching frequency can overload an analyzer. Audio Precision recommends a low-pass filter *before* the analyzer for this reason. A steep 20 kHz filter also hides the harmonics of high tones, so the filter is always reported with the result.

### Two Common Pairs of Tones

| Tones | Ratio | Common name | Shows |
|-------|-------|-------------|-------|
| 60 Hz and 7 kHz | 4 to 1 | SMPTE | Whether bass disturbs treble |
| 19 kHz and 20 kHz | 1 to 1 | CCIF, or difference-tone | Curvature at the top of the band |

## This Book's Conditions

Every measurement made for this book will use the same set, unless the page says otherwise. These are a *choice*, close to common practice, and not a claim to meet any standard:

| Item | Condition |
|------|-----------|
| Load | 8 Ω resistive, with its measured value recorded |
| Mains | Measured during the test, and recorded |
| Channels | Both driven for power. One at a time is stated |
| Warm-up | Until the heatsink changes by less than 1 °C in 10 minutes |
| Power | 1 kHz, at 0.1% and at 1% THD+N |
| THD+N | 1 W and rated power; 20 Hz, 1 kHz, and 20 kHz; 20 kHz bandwidth for the first two and 80 kHz for the last |
| Noise | Input shorted, 20 Hz to 20 kHz, no weighting. A-weighted as an extra |
| Response | At 1 W, in dB relative to 1 kHz |
| Output impedance | 1 kHz and 20 kHz, at the terminals |
| Intermodulation | 19 and 20 kHz, with the level stated |

## What a Report Contains

1. **What was tested** — model, serial number, version, and repairs
2. **The setup** — instruments, load, filters, and mains voltage
3. **The bench's own floor**, at the same level
4. **The settings** — tone controls, inputs, and volume
5. **The result, with its uncertainty**
6. **What went wrong** or was left out
7. **The raw data**

A test that could be repeated by a stranger is a good one. [Performance Characterization]({{< relref "performance-characterization" >}}) gives the order of work and a record sheet.

## Reading Someone Else's Specification

| Phrase | What to ask |
|--------|-------------|
| "Peak", "music", or "total" power | Continuous power, for each channel, both driven? |
| "At 10% THD" | How much at 1%? It is already clipping hard |
| "Into 4 Ω" | And into 8 Ω? |
| "Dynamic power" | How long was the burst? |
| "SNR 110 dB" | Relative to what, and weighted? |
| "THD 0.0005%" | At what level and frequency, and to what bandwidth? |
| "1 kHz, one channel driven" | Why only that? |

A missing condition is not proof of bad faith. It does mean that the number cannot be compared.

*Continues in [Measuring Amplifier Performance]({{< relref "measuring-amplifier-performance" >}}) and [Decibels, RMS, and Peak Conversions]({{< relref "decibels-and-levels" >}}).*

## Sources

- US Federal Trade Commission, Amplifier Rule, 16 CFR Part 432: [2024 amendment](https://www.govinfo.gov/content/pkg/FR-2024-06-12/html/2024-12744.htm), [2000 amendment](https://www.govinfo.gov/content/pkg/FR-2000-12-22/html/00-32392.htm), and the [test conditions](https://www.law.cornell.edu/cfr/text/16/432.3)
- IEC, [IEC 60268-3:2018](https://webstore.iec.ch/en/publication/32788), publisher's summary only
- Consumer Technology Association, [ANSI/CTA-490-B](https://www.cta.tech/standards/ansicta-490-b/), publisher's summary only
- Audio Engineering Society, [AES17](https://aes2.org/standards-store/?id=21), catalogue entry only
- Audio Precision, [When to Use a Pre-analyzer Filter](https://www.ap.com/news/when-to-use-a-pre-analyzer-filter)
- *Onkyo Service Manual, Model A-8170*, ratings
- Calculations: `tools/appendices/reference_numbers.py`

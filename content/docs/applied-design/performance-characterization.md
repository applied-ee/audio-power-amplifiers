---
title: "Performance Characterization"
weight: 70
---

# Performance Characterization

A recipe that says "bake until done" works for the cook who wrote it. Someone else needs the oven temperature, the size of the pan, and what "done" looks like.

[Measuring Amplifier Performance]({{< relref "measuring-amplifier-performance" >}}) explains each test and how it can mislead. This chapter puts the tests together: what to measure, in what order, how far to believe the answer, and what to do when it disagrees with the design.

The example is the 100 W amplifier from [Designing a Class AB Amplifier]({{< relref "designing-a-class-ab-amplifier" >}}). It has not been built, so this page holds *predictions* and a plan, and **no measurements**. Predictions are *simulated*. Uncertainties are *calculated* from assumed limits of a modest bench.

> **Hazard:** These tests put full power into a dummy load for minutes at a time, with more than 100 V between the rails. The amplifier must first pass [Bring-Up and Troubleshooting]({{< relref "bring-up-and-troubleshooting" >}}). Read [Electrical Safety]({{< relref "electrical-safety" >}}) before connecting anything.

## Begin with the Question

"Measure the amplifier" has no end. A question does:

| Question | What it is compared with | What matters most |
|----------|--------------------------|-------------------|
| Does it meet its requirement? | A limit | Absolute accuracy |
| Has it changed, or did the repair help? | Itself, earlier | Repeating the same conditions |
| Is this channel, or this part, better? | Its twin | Order, and drift |
| Does the design work as predicted? | A simulation | A prediction written *first* |

The second and third are much easier than the first. An error that is the same both times cancels.

## Write the Prediction First

After a result is known, almost any result can be explained. So the expected value goes on paper before the test.

| Test | *Simulated* prediction | Requirement |
|------|-----------------------|-------------|
| Gain, 1 kHz | 28.29 | |
| Response, 20 Hz and 20 kHz | −0.13 dB, −0.02 dB | ±0.5 dB |
| Noise, 20 Hz to 20 kHz | 27 µV | 283 µV, or 100 dB below 100 W |
| THD+N, 1 W, 1 kHz | 0.001% | 0.01% |
| THD, 100 W, 20 kHz, measured to 80 kHz | 0.006% | 0.01% |
| 19 and 20 kHz together, product at 1 kHz | −114 dB | |
| Output impedance, 1 kHz and 20 kHz | 13 mΩ, 257 mΩ | |
| Power at 0.1% THD, rails at 47.1 V | 124 W | 100 W |
| Heatsink above air at idle, and at 50 W | 13 °C, 31 °C | |

A real amplifier will do worse on distortion, for the reasons in [Modeling and Simulation]({{< relref "modeling-and-simulation" >}}). The prediction is still useful. It shows *how much* worse, and that is where the learning starts.

### Predict What the Instrument Will Show

The simulated distortion at 1 W is 0.0002%. An analyzer will not show that:

{{< circuit caption="Simulated, with 27 µV of noise in a 20 kHz bandwidth. Below about 3 W, the usual reading describes noise." >}}
<svg viewBox="0 0 560 288" width="560" role="img" aria-label="Predicted distortion and noise against power" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M80 40H500" opacity="0.25"/><text x="72" y="44" text-anchor="end" fill="currentColor" stroke="none">0.1%</text>
<path d="M80 113H500" opacity="0.25"/><text x="72" y="117" text-anchor="end" fill="currentColor" stroke="none">0.01%</text>
<path d="M80 187H500" opacity="0.25"/><text x="72" y="191" text-anchor="end" fill="currentColor" stroke="none">0.001%</text>
<path d="M80 260H500" opacity="0.25"/><text x="72" y="264" text-anchor="end" fill="currentColor" stroke="none">0.0001%</text>
<path d="M80 40V260" opacity="0.12"/><text x="80" y="278" text-anchor="middle" fill="currentColor" stroke="none">10 mW</text>
<path d="M178 40V260" opacity="0.12"/><text x="178" y="278" text-anchor="middle" fill="currentColor" stroke="none">100 mW</text>
<path d="M275 40V260" opacity="0.12"/><text x="275" y="278" text-anchor="middle" fill="currentColor" stroke="none">1 W</text>
<path d="M373 40V260" opacity="0.12"/><text x="373" y="278" text-anchor="middle" fill="currentColor" stroke="none">10 W</text>
<path d="M471 40V260" opacity="0.12"/><text x="471" y="278" text-anchor="middle" fill="currentColor" stroke="none">100 W</text>
<path d="M275.3 239.5L322.0 219.1L373.0 211.1L419.6 202.0L449.0 186.5L470.7 163.8L475.5 155.7L477.7 151.0L479.1 115.7L480.5 40.0" stroke="#2563eb" stroke-width="2.2"/>
<path d="M80.0 114.8L126.6 132.3L177.7 151.5L224.3 168.9L275.3 187.5L322.0 200.0L373.0 205.5L419.6 200.8L449.0 186.3L470.7 163.8L475.5 155.6L477.7 151.0L479.1 115.7L480.5 40.0" stroke="#dc2626" stroke-width="2.2"/>
<text x="148" y="105" text-anchor="start" fill="#dc2626" stroke="none">THD+N: distortion and noise</text>
<text x="322" y="241" text-anchor="start" fill="#2563eb" stroke="none">THD: distortion only</text>
<text x="473" y="30" text-anchor="middle" fill="currentColor" stroke="none">Clipping</text>
<text x="80" y="24" text-anchor="start" fill="currentColor" stroke="none" font-weight="bold">1 kHz into 8 Ω</text>
</svg>
{{< /circuit >}}

At 1 W the reading should be near **0.001%**, five times the distortion. An FFT with many averages can separate the two, because the harmonics stay in place while the noise spreads out.

Bandwidth changes the reading as much. This is one amplifier at 100 W:

| Test tone | Measured to 20 kHz | Measured to 80 kHz |
|-----------|--------------------|--------------------|
| 10 kHz | 0.0013% | 0.0057% |
| 20 kHz | **Nothing at all** | 0.0064% |

A 20 kHz tone has no harmonics below 40 kHz. With a 20 kHz limit, the test cannot fail.

## How Sure Is the Number?

Every reading has a range around it. **Uncertainty** is an honest statement of that range. Working it out takes a few lines.

### An Example: 100 W

| Source of error | Limit, *assumed* | Counts | Effect on power |
|-----------------|------------------|--------|-----------------|
| Voltmeter at 1 kHz | ±1% | Twice, as voltage is squared | 1.15% |
| Setting the level | ±0.3% | Twice | 0.35% |
| Load resistance, cold | ±0.5% | Once | 0.29% |
| Load changing as it heats | ±1% | Once | 0.58% |

Each limit is divided by √3, which turns "somewhere inside this limit" into a typical error. Unrelated errors rarely all push the same way, so they are squared, added, and the root is taken. That gives 1.4%. Doubling it covers about 95% of cases:

> **100 W ± 2.7 W**

**The table shows where to spend money.** A better meter helps. A more precise load resistor hardly matters.

### Not Proven Is an Answer

Suppose the requirement is 100 W, and the reading is 101 W. The true value could be anywhere from 98 to 104 W.

| Reading | Verdict |
|---------|---------|
| 104 ± 2.7 W | Meets the requirement |
| 101 ± 2.7 W | **Not proven** |
| 96 ± 2.7 W | Fails |

"Not proven" does not mean "failed". It means that this bench cannot decide, and a better meter or a design with more margin is needed.

### Choosing a Method the Bench Can Manage

The usual test for output impedance compares the output with and without a load. For this amplifier, adding 8 Ω changes 10 V by only 16 mV. An error of 0.1% in the comparison is then **62% of the answer**.

A better method avoids the subtraction. The amplifier under test has its input shorted. The other channel drives 1 A at 1 kHz *into* its output, through the 8 Ω load. The voltage that appears at the output terminal is 13 mV, and it is read directly. Errors of 2% in the voltage and the current give 3% in the answer.

> **Hazard:** This suits only an ordinary stereo amplifier, with both outputs referred to the same ground, and never a bridged one. Both channels must be healthy, and the drive starts from zero. The current is at most 1 A RMS, or 8 V RMS from the driving channel.

The voltage is taken at the terminal itself, with separate wires from those carrying the current. Ten centimeters of ordinary wire can add several milliohms.

## The Bench Has Distortion Too

The loopback test shows the bench's own floor. When the floor and the amplifier make the *same* harmonics, they can add or cancel, depending on phase. For an amplifier whose true distortion is 1:

| Bench floor | The reading can be |
|-------------|--------------------|
| 0.1 | 0.9 to 1.1 |
| 0.3 | 0.7 to 1.3 |
| 1 | **0 to 2** |

At equal sizes, a perfect reading is possible from an imperfect amplifier. **The floor should be at least three times lower, and preferably ten.** The loopback also needs the same level and frequency as the test, because converters have good and bad levels of their own.

If the reading is near the floor, the honest result is "below 0.003%, limited by the bench".

## Drift, and the Order of Tests

Amplifiers warm up. Loads warm up. Mains voltage follows the neighborhood. All of these change slowly through a session, and the order of the tests can turn drift into a false result.

{{< circuit caption="Two identical channels, A and B, while the bench drifts. The colored lines are the averages." >}}
<svg viewBox="0 0 600 220" width="600" role="img" aria-label="Readings of two identical amplifiers in two orders while the bench drifts" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<text x="30" y="24" fill="#dc2626" stroke="none" font-weight="bold">A, A, B, B</text><path d="M30 60L270 148" stroke-dasharray="4 4" opacity="0.5"/>
<circle cx="57" cy="70" r="11" fill="#2563eb" stroke="none"/><text x="57" y="74" text-anchor="middle" fill="#ffffff" stroke="none">A</text>
<circle cx="117" cy="92" r="11" fill="#2563eb" stroke="none"/><text x="117" y="96" text-anchor="middle" fill="#ffffff" stroke="none">A</text>
<circle cx="177" cy="114" r="11" fill="#ea580c" stroke="none"/><text x="177" y="118" text-anchor="middle" fill="#ffffff" stroke="none">B</text>
<circle cx="237" cy="136" r="11" fill="#ea580c" stroke="none"/><text x="237" y="140" text-anchor="middle" fill="#ffffff" stroke="none">B</text>
<path d="M30 81.0H270" stroke="#2563eb" stroke-width="2" opacity="0.8"/>
<path d="M30 125.0H270" stroke="#ea580c" stroke-width="2" opacity="0.8"/>
<path d="M30 40V170H270"/><text x="150" y="188" text-anchor="middle" fill="currentColor" stroke="none">Time</text><text x="150" y="210" text-anchor="middle" fill="#dc2626" stroke="none">B looks better. It is not.</text>
<text x="330" y="24" fill="#16a34a" stroke="none" font-weight="bold">A, B, B, A</text><path d="M330 60L570 148" stroke-dasharray="4 4" opacity="0.5"/>
<circle cx="357" cy="70" r="11" fill="#2563eb" stroke="none"/><text x="357" y="74" text-anchor="middle" fill="#ffffff" stroke="none">A</text>
<circle cx="417" cy="92" r="11" fill="#ea580c" stroke="none"/><text x="417" y="96" text-anchor="middle" fill="#ffffff" stroke="none">B</text>
<circle cx="477" cy="114" r="11" fill="#ea580c" stroke="none"/><text x="477" y="118" text-anchor="middle" fill="#ffffff" stroke="none">B</text>
<circle cx="537" cy="136" r="11" fill="#2563eb" stroke="none"/><text x="537" y="140" text-anchor="middle" fill="#ffffff" stroke="none">A</text>
<path d="M330 103.0H570" stroke="#2563eb" stroke-width="2" opacity="0.8"/>
<path d="M330 107.0H570" stroke="#ea580c" stroke-width="2" opacity="0.8"/>
<path d="M330 40V170H570"/><text x="450" y="188" text-anchor="middle" fill="currentColor" stroke="none">Time</text><text x="450" y="210" text-anchor="middle" fill="#16a34a" stroke="none">The averages agree.</text>
</svg>
{{< /circuit >}}

Testing in the order **A, B, B, A** cancels any steady drift. It costs nothing.

Two more habits help:

- **Warm up by a rule** — not "for a while", but until the heatsink changes by less than 1 °C in 10 minutes.
- **Repeat the first test last** — if it has moved, everything between is in doubt.

## How Often to Repeat

There are three kinds of repeat, and each catches something different:

| Repeat | What it includes |
|--------|------------------|
| Read again | Noise in the reading |
| Disconnect, reconnect, read again | Connections, level setting |
| Another day | Temperature, mains, and memory |

The first makes a result look better than it is. The second is the most useful for its cost.

If single readings scatter by an amount *s*, two sets of readings must differ by at least this much before the difference means anything:

| Readings in each set | Smallest believable difference |
|----------------------|-------------------------------|
| 1 | 2.8 *s* |
| 4 | 1.4 *s* |
| 16 | 0.7 *s* |

Four times the work buys twice the certainty. After about four, fixing the cause of the scatter is usually better.

**No reading is thrown away for being unwelcome.** It may be dropped if a cause is found, such as a loose clip, and the record says so.

## The Test Plan

The order runs from gentle to stressful, so an amplifier with a fault shows it early and cheaply.

| Stage | Tests | Stop if |
|-------|-------|---------|
| 0. Bench | Load resistance, loopback, meter check | The floor is too high for the question |
| 1. Idle, warm | Offset, bias, heatsink, supply current | Offset beyond 50 mV, or bias still climbing |
| 2. Small signal | Gain, response, noise, output impedance | Any sign of oscillation |
| 3. 1 W and 10 W | Distortion at 1 kHz and 20 kHz, spectrum | More than ten times the prediction |
| 4. 12.5 W, one hour | Heatsink, bias afterward | Heatsink above 60 °C |
| 5. High power, brief | Distortion at 100 W, two tones, clipping | Uneven clipping, or a supply fault |
| 6. 50 W, until steady | Heatsink at its hottest | Heatsink above 70 °C |
| 7. Repeat | Bias, and distortion at 10 W | Either has moved |

The stop limits are *assumed*, and suit this design. An older amplifier follows its own manual.

> **Hazard:** Stage 6 puts 50 W into the load and 62 W into the heatsink for as long as it takes to settle. The load is hot enough to burn. Someone stays with it the whole time, with the switch in reach.

Two tests are left out on purpose. The short circuit test can destroy the output stage, and nothing on this page needs it. High-power tests above 20 kHz overheat the resistor in the output network.

## Writing It Down

A filled-in table is a good record. A file that a script can read is better, because it can be checked again years later.

A plan for this amplifier is ready in `measurements/template/class-ab-plan.csv`, with the predictions and limits filled in and the readings blank. After the bench work, this compares them:

```
python3 tools/characterization/characterize.py check my-results.csv
```

For each test it combines the bench's uncertainty with the scatter of the readings. Then it answers *meets limit*, *fails limit*, or *not proven*, and whether the prediction agrees. It gives no verdict when the uncertainty is missing.

| Goes in the record | Why |
|--------------------|-----|
| Raw captures, never edited | Any later sum can be repeated |
| Conditions: mains, air temperature, warm-up, load | They explain most disagreements |
| Loopback result from the same day | It sets what can be claimed |
| Tests that failed or were stopped | They are the useful ones |

## When Prediction and Measurement Disagree

They will. The first suspect is the bench, then the simulation, and then the amplifier. That is the order of cost, not of guilt.

| Disagreement | Likely cause, and why | What to measure |
|--------------|-----------------------|-----------------|
| Distortion higher at 20 kHz, right at 1 kHz | Rail current reaching the input or feedback wiring, which grows with frequency | Again, with the rail wires moved |
| Distortion higher everywhere, by the same amount | The bench's floor | Loopback at the same level |
| Distortion higher at low frequency only | Heating within each cycle, or the feedback capacitor | At 20 Hz and two power levels |
| High 1 W reading, falling as power rises | Noise or hum | The spectrum, with the input shorted |
| Clips early | Rails sag more than expected | Both rails, under load |
| Output impedance too high at 1 kHz | Lead resistance inside the measurement | At the terminal itself |
| Runs hotter than predicted | Idle current high, or the heatsink worse than its rating | Bias, warm; air temperature near the fins |
| **Better than predicted** | An error, until shown otherwise | Everything |

A symptom suggests where to measure. It is not a diagnosis.

The last row deserves respect. Good news is seldom checked, so mistakes that flatter the design survive the longest.

## Another Person's Answer

The final test of a measurement is that someone else, with other equipment, gets the same answer within the stated ranges. Two results agree when their ranges overlap. They do not need to be equal.

> THD+N 0.0040% ± 0.0008%, 1 kHz, 10 W into 8.03 Ω, one channel driven, 20 Hz to 20 kHz bandwidth, heatsink steady at 49 °C, mains 121 V, loopback 0.0008%, four readings with reconnection

That line is an invented example. It is long, and nothing in it can be left out.

*Continues in [Reverse Engineering Commercial Amplifiers]({{< relref "reverse-engineering-commercial-amplifiers" >}}) and [Audio Measurement Standards and Methodology]({{< relref "measurement-standards" >}}).*

## Sources

- Barry N. Taylor and Chris E. Kuyatt, [*Guidelines for Evaluating and Expressing the Uncertainty of NIST Measurement Results*](https://nvlpubs.nist.gov/nistpubs/Legacy/TN/nbstechnicalnote1297.pdf), NIST Technical Note 1297, for combining errors and for treating a limit as a rectangular range
- Predictions: `simulations/class-ab/`, ngspice 47. Calculated tables: `tools/characterization/`

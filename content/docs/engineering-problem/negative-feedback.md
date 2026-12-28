---
title: "Negative Feedback"
weight: 60
---
{{< katex >}}{{< /katex >}}

# Negative Feedback

A driver holding a car in its lane does not know the slope of the road, the pressure in each tire, or the strength of the wind. None of that is needed. The driver compares where the car *is* with where it *should be*, and steers to reduce the difference.

Negative feedback does the same thing in an amplifier. Transistors are curved, vary from part to part, and drift with temperature. Instead of making them perfect, the circuit compares a scaled copy of the output with the input and drives the difference toward zero.

It is the most powerful idea in this book, and it has two conditions. The amplifier must have **gain to spare**, and the correction must arrive **in time**.

Unless marked *published*, the values on this page are calculated from an idealized model. None are measurements. The script is in `tools/feedback/`.

## The Loop

{{< circuit caption="The input stage subtracts the feedback from the input. The amplifier multiplies what is left, the error, by its full gain." >}}
<svg viewBox="0 0 620 210" width="620" role="img" aria-label="Block diagram: input enters a subtractor, the error feeds an amplifier with gain A, and a fraction beta of the output returns to the subtractor" fill="none" stroke="currentColor" stroke-width="1.6" font-family="Helvetica,Arial,sans-serif" font-size="14">
  <path d="M40 70H142M178 70H270M380 70H580M500 70V165H380M270 165H160V88"/>
  <path d="M132 65l10 5l-10 5M260 65l10 5l-10 5M570 65l10 5l-10 5M390 160l-10 5l10 5M155 98l5 -10l5 10"/>
  <circle cx="160" cy="70" r="18" stroke="#2563eb"/>
  <path d="M270 35L380 70L270 105Z" stroke="#2563eb"/>
  <rect x="270" y="145" width="110" height="40" rx="4" stroke="#2563eb"/>
  <g fill="currentColor" stroke="none" text-anchor="middle">
    <text x="60" y="58">Input</text>
    <text x="224" y="58">Error</text>
    <text x="552" y="58">Output</text>
    <text x="304" y="75">A</text>
    <text x="325" y="170">β</text>
    <text x="126" y="60">+</text>
    <text x="146" y="108">−</text>
    <circle cx="500" cy="70" r="3.5"/>
  </g>
</svg>
{{< /circuit >}}

Two quantities describe it. **A** is the open-loop gain, everything the transistors can provide. **β** is the fraction of the output sent back, usually set by two resistors. Working around the loop gives the overall gain:

$$G = \frac{A}{1 + A\beta}$$

The product Aβ is the **loop gain**. When it is much larger than 1, the "1" stops mattering and so does A:

$$G \approx \frac{1}{\beta}$$

The gain now depends on two resistors, not on transistors. For the running example, β = 1/28.28:

| Open-loop gain | Loop gain | Actual gain |
|----------------|-----------|-------------|
| 1,000 | 35 | 27.50 |
| 10,000 | 354 | 28.20 |
| 20,000 | 707 | 28.24 |
| 100,000 | 3,536 | 28.27 |

Doubling the open-loop gain from 10,000 to 20,000 moves the result by 0.14%. Large differences between transistors almost disappear.

## What It Improves

Errors that arise inside the loop are divided by the same factor, 1 + Aβ:

- **Distortion** — a curve in the output stage is corrected along with everything else.
- **Output impedance** — a sag under load looks like an error, and is corrected. An output stage of 0.5 Ω with a loop gain of 500 behaves like 1 mΩ.
- **Supply ripple** — where it enters after the input stage.
- **Bandwidth** — the gain stays flat well past the frequency where the open-loop gain began to fall.

This is why the terms used in earlier chapters, such as THD and damping factor, are largely statements about the loop.

## What It Cannot Do

- **Reduce input noise** — the loop cannot tell input-stage noise from music. This was shown in [Noise and Dynamic Range]({{< relref "noise-and-dynamic-range" >}}).
- **Fix the comparison itself** — an error in the input stage or the feedback resistors is accepted as the truth. The input stage has to be good on its own.
- **Prevent clipping** — an output at its rail cannot go higher, however large the error becomes. The loop drives the earlier stages hard trying, which can make recovery slow and untidy.
- **Correct what is outside** — anything after the feedback connection, such as an output coil, a relay contact, or a cable, gets no help.

## Gain to Spare Runs Out

An amplifier's open-loop gain cannot stay high at all frequencies. It is deliberately made to fall, for reasons given below. The loop gain falls with it:

{{< circuit caption="Calculated gain of the idealized loop. The shaded gap is the loop gain, the surplus available for correction. It narrows steadily as frequency rises." >}}
<svg viewBox="0 0 600 300" width="600" role="img" aria-label="Open-loop gain falling with frequency towards the flat closed-loop gain; the shaded gap between them is the loop gain" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M60 40V270M143 40V270M227 40V270M310 40V270M393 40V270M477 40V270M560 40V270M60 270H560M60 228H560M60 186H560M60 144H560M60 102H560M60 60H560" stroke-width="0.6" opacity="0.3"/>
<path d="M60.0 60.0L62.1 60.1L64.2 60.1L66.2 60.1L68.3 60.1L70.4 60.1L72.5 60.1L74.6 60.1L76.7 60.1L78.8 60.1L80.8 60.1L82.9 60.2L85.0 60.2L87.1 60.2L89.2 60.2L91.2 60.3L93.3 60.3L95.4 60.3L97.5 60.4L99.6 60.4L101.7 60.4L103.8 60.5L105.8 60.6L107.9 60.6L110.0 60.7L112.1 60.8L114.2 60.9L116.2 61.0L118.3 61.1L120.4 61.2L122.5 61.3L124.6 61.5L126.7 61.7L128.8 61.8L130.8 62.0L132.9 62.3L135.0 62.5L137.1 62.8L139.2 63.1L141.2 63.4L143.3 63.7L145.4 64.1L147.5 64.5L149.6 64.9L151.7 65.3L153.8 65.8L155.8 66.3L157.9 66.9L160.0 67.4L162.1 68.0L164.2 68.6L166.2 69.3L168.3 70.0L170.4 70.7L172.5 71.4L174.6 72.2L176.7 73.0L178.8 73.8L180.8 74.6L182.9 75.5L185.0 76.3L187.1 77.2L189.2 78.1L191.3 79.0L193.3 80.0L195.4 80.9L197.5 81.9L199.6 82.8L201.7 83.8L203.8 84.8L205.8 85.7L207.9 86.7L210.0 87.7L212.1 88.7L214.2 89.7L216.2 90.7L218.3 91.8L220.4 92.8L222.5 93.8L224.6 94.8L226.7 95.9L228.8 96.9L230.8 97.9L232.9 99.0L235.0 100.0L237.1 101.0L239.2 102.1L241.2 103.1L243.3 104.2L245.4 105.2L247.5 106.2L249.6 107.3L251.7 108.3L253.8 109.4L255.8 110.4L257.9 111.5L260.0 112.5L262.1 113.6L264.2 114.6L266.2 115.7L268.3 116.7L270.4 117.7L272.5 118.8L274.6 119.8L276.7 120.9L278.8 121.9L280.8 123.0L282.9 124.0L285.0 125.1L287.1 126.1L289.2 127.2L291.2 128.2L293.3 129.3L295.4 130.3L297.5 131.4L299.6 132.4L301.7 133.5L303.8 134.5L305.8 135.6L307.9 136.6L310.0 137.7L312.1 138.7L314.2 139.8L316.2 140.8L318.3 141.9L320.4 142.9L322.5 144.0L324.6 145.0L326.7 146.1L328.7 147.1L330.8 148.2L332.9 149.2L335.0 150.3L337.1 151.3L339.2 152.4L341.2 153.4L343.3 154.5L345.4 155.5L347.5 156.6L349.6 157.6L351.7 158.7L353.8 159.7L355.8 160.8L357.9 161.8L360.0 162.9L362.1 163.9L364.2 165.0L366.2 166.0L368.3 167.1L370.4 168.1L372.5 169.2L374.6 170.2L376.7 171.3L378.8 172.3L380.8 173.4L382.9 174.4L385.0 175.5L387.1 176.5L389.2 177.6L391.2 178.7L393.3 179.7L395.4 180.8L397.5 181.8L399.6 182.9L401.7 183.9L403.8 185.0L405.8 186.0L407.9 187.1L410.0 188.1L412.1 189.2L414.2 190.3L416.2 191.3L418.3 192.4L420.4 193.4L422.5 194.5L424.6 195.6L426.7 196.6L428.8 197.7L430.8 198.8L432.9 199.8L435.0 200.9L437.1 202.0L439.2 203.1L441.2 204.1L443.3 205.2L445.4 206.3L447.5 207.4L449.6 208.5L449.6 209.0L60.0 209.0Z" fill="#2563eb" fill-opacity="0.12" stroke="none"/>
<path d="M60.0 60.0L62.1 60.1L64.2 60.1L66.2 60.1L68.3 60.1L70.4 60.1L72.5 60.1L74.6 60.1L76.7 60.1L78.8 60.1L80.8 60.1L82.9 60.2L85.0 60.2L87.1 60.2L89.2 60.2L91.2 60.3L93.3 60.3L95.4 60.3L97.5 60.4L99.6 60.4L101.7 60.4L103.8 60.5L105.8 60.6L107.9 60.6L110.0 60.7L112.1 60.8L114.2 60.9L116.2 61.0L118.3 61.1L120.4 61.2L122.5 61.3L124.6 61.5L126.7 61.7L128.8 61.8L130.8 62.0L132.9 62.3L135.0 62.5L137.1 62.8L139.2 63.1L141.2 63.4L143.3 63.7L145.4 64.1L147.5 64.5L149.6 64.9L151.7 65.3L153.8 65.8L155.8 66.3L157.9 66.9L160.0 67.4L162.1 68.0L164.2 68.6L166.2 69.3L168.3 70.0L170.4 70.7L172.5 71.4L174.6 72.2L176.7 73.0L178.8 73.8L180.8 74.6L182.9 75.5L185.0 76.3L187.1 77.2L189.2 78.1L191.3 79.0L193.3 80.0L195.4 80.9L197.5 81.9L199.6 82.8L201.7 83.8L203.8 84.8L205.8 85.7L207.9 86.7L210.0 87.7L212.1 88.7L214.2 89.7L216.2 90.7L218.3 91.8L220.4 92.8L222.5 93.8L224.6 94.8L226.7 95.9L228.8 96.9L230.8 97.9L232.9 99.0L235.0 100.0L237.1 101.0L239.2 102.1L241.2 103.1L243.3 104.2L245.4 105.2L247.5 106.2L249.6 107.3L251.7 108.3L253.8 109.4L255.8 110.4L257.9 111.5L260.0 112.5L262.1 113.6L264.2 114.6L266.2 115.7L268.3 116.7L270.4 117.7L272.5 118.8L274.6 119.8L276.7 120.9L278.8 121.9L280.8 123.0L282.9 124.0L285.0 125.1L287.1 126.1L289.2 127.2L291.2 128.2L293.3 129.3L295.4 130.3L297.5 131.4L299.6 132.4L301.7 133.5L303.8 134.5L305.8 135.6L307.9 136.6L310.0 137.7L312.1 138.7L314.2 139.8L316.2 140.8L318.3 141.9L320.4 142.9L322.5 144.0L324.6 145.0L326.7 146.1L328.7 147.1L330.8 148.2L332.9 149.2L335.0 150.3L337.1 151.3L339.2 152.4L341.2 153.4L343.3 154.5L345.4 155.5L347.5 156.6L349.6 157.6L351.7 158.7L353.8 159.7L355.8 160.8L357.9 161.8L360.0 162.9L362.1 163.9L364.2 165.0L366.2 166.0L368.3 167.1L370.4 168.1L372.5 169.2L374.6 170.2L376.7 171.3L378.8 172.3L380.8 173.4L382.9 174.4L385.0 175.5L387.1 176.5L389.2 177.6L391.2 178.7L393.3 179.7L395.4 180.8L397.5 181.8L399.6 182.9L401.7 183.9L403.8 185.0L405.8 186.0L407.9 187.1L410.0 188.1L412.1 189.2L414.2 190.3L416.2 191.3L418.3 192.4L420.4 193.4L422.5 194.5L424.6 195.6L426.7 196.6L428.8 197.7L430.8 198.8L432.9 199.8L435.0 200.9L437.1 202.0L439.2 203.1L441.2 204.1L443.3 205.2L445.4 206.3L447.5 207.4L449.6 208.5L451.7 209.6L453.8 210.8L455.8 211.9L457.9 213.0L460.0 214.1L462.1 215.3L464.2 216.5L466.2 217.6L468.3 218.8L470.4 220.0L472.5 221.2L474.6 222.5L476.7 223.7L478.8 225.0L480.8 226.3L482.9 227.6L485.0 228.9L487.1 230.3L489.2 231.7L491.2 233.1L493.3 234.5L495.4 236.0L497.5 237.5L499.6 239.0L501.7 240.6L503.8 242.2L505.8 243.8L507.9 245.4L510.0 247.1L512.1 248.8L514.2 250.6L516.2 252.3L518.3 254.1L520.4 255.9L522.5 257.8L524.6 259.6L526.7 261.5L528.8 263.4L530.8 265.3L532.9 267.2L535.0 269.2" stroke="#64748b" stroke-width="2"/>
<path d="M60.0 209.0L62.1 209.0L64.2 209.0L66.2 209.0L68.3 209.0L70.4 209.0L72.5 209.0L74.6 209.0L76.7 209.0L78.8 209.0L80.8 209.0L82.9 209.0L85.0 209.0L87.1 209.0L89.2 209.0L91.2 209.0L93.3 209.0L95.4 209.0L97.5 209.0L99.6 209.0L101.7 209.0L103.8 209.0L105.8 209.0L107.9 209.0L110.0 209.0L112.1 209.0L114.2 209.0L116.2 209.0L118.3 209.0L120.4 209.0L122.5 209.0L124.6 209.0L126.7 209.0L128.8 209.0L130.8 209.0L132.9 209.0L135.0 209.0L137.1 209.0L139.2 209.0L141.2 209.0L143.3 209.0L145.4 209.0L147.5 209.0L149.6 209.0L151.7 209.0L153.8 209.0L155.8 209.0L157.9 209.0L160.0 209.0L162.1 209.0L164.2 209.0L166.2 209.0L168.3 209.0L170.4 209.0L172.5 209.0L174.6 209.0L176.7 209.0L178.8 209.0L180.8 209.0L182.9 209.0L185.0 209.0L187.1 209.0L189.2 209.0L191.3 209.0L193.3 209.0L195.4 209.0L197.5 209.0L199.6 209.0L201.7 209.0L203.8 209.0L205.8 209.0L207.9 209.0L210.0 209.0L212.1 209.0L214.2 209.0L216.2 209.0L218.3 209.0L220.4 209.0L222.5 209.0L224.6 209.0L226.7 209.0L228.8 209.0L230.8 209.0L232.9 209.0L235.0 209.0L237.1 209.0L239.2 209.0L241.2 209.0L243.3 209.0L245.4 209.0L247.5 209.0L249.6 209.0L251.7 209.0L253.8 209.0L255.8 209.0L257.9 209.0L260.0 209.0L262.1 209.0L264.2 209.0L266.2 209.0L268.3 209.0L270.4 209.0L272.5 209.0L274.6 209.0L276.7 209.0L278.8 209.0L280.8 209.0L282.9 209.0L285.0 209.0L287.1 209.0L289.2 209.0L291.2 209.0L293.3 209.0L295.4 209.0L297.5 209.0L299.6 209.0L301.7 209.0L303.8 209.0L305.8 209.0L307.9 209.0L310.0 209.0L312.1 209.0L314.2 209.0L316.2 209.0L318.3 209.0L320.4 209.0L322.5 209.0L324.6 209.0L326.7 209.0L328.7 209.0L330.8 209.0L332.9 209.0L335.0 209.1L337.1 209.1L339.2 209.1L341.2 209.1L343.3 209.1L345.4 209.1L347.5 209.1L349.6 209.1L351.7 209.1L353.8 209.1L355.8 209.1L357.9 209.1L360.0 209.1L362.1 209.1L364.2 209.1L366.2 209.1L368.3 209.1L370.4 209.1L372.5 209.1L374.6 209.1L376.7 209.1L378.8 209.1L380.8 209.1L382.9 209.1L385.0 209.2L387.1 209.2L389.2 209.2L391.2 209.2L393.3 209.2L395.4 209.2L397.5 209.3L399.6 209.3L401.7 209.3L403.8 209.4L405.8 209.4L407.9 209.4L410.0 209.5L412.1 209.5L414.2 209.6L416.2 209.7L418.3 209.8L420.4 209.8L422.5 209.9L424.6 210.0L426.7 210.2L428.8 210.3L430.8 210.4L432.9 210.6L435.0 210.8L437.1 211.0L439.2 211.2L441.2 211.5L443.3 211.7L445.4 212.0L447.5 212.4L449.6 212.7L451.7 213.1L453.8 213.6L455.8 214.1L457.9 214.6L460.0 215.2L462.1 215.8L464.2 216.5L466.2 217.2L468.3 218.0L470.4 218.8L472.5 219.7L474.6 220.7L476.7 221.7L478.8 222.8L480.8 223.9L482.9 225.1L485.0 226.4L487.1 227.7L489.2 229.0L491.2 230.5L493.3 232.0L495.4 233.5L497.5 235.1L499.6 236.7L501.7 238.3L503.8 240.0L505.8 241.8L507.9 243.5L510.0 245.3L512.1 247.1L514.2 249.0L516.2 250.9L518.3 252.8L520.4 254.7L522.5 256.6L524.6 258.6L526.7 260.6L528.8 262.5L530.8 264.5L532.9 266.5L535.0 268.5" stroke="#2563eb" stroke-width="2.4"/>
<path d="M335.1 48V270" stroke="#dc2626" stroke-dasharray="4 4"/>
<text x="60" y="288" text-anchor="middle" fill="currentColor" stroke="none">10 Hz</text>
<text x="143" y="288" text-anchor="middle" fill="currentColor" stroke="none">100 Hz</text>
<text x="227" y="288" text-anchor="middle" fill="currentColor" stroke="none">1 kHz</text>
<text x="310" y="288" text-anchor="middle" fill="currentColor" stroke="none">10 kHz</text>
<text x="393" y="288" text-anchor="middle" fill="currentColor" stroke="none">100 kHz</text>
<text x="477" y="288" text-anchor="middle" fill="currentColor" stroke="none">1 MHz</text>
<text x="560" y="288" text-anchor="middle" fill="currentColor" stroke="none">10 MHz</text>
<text x="52" y="274" text-anchor="end" fill="currentColor" stroke="none">0 dB</text>
<text x="52" y="232" text-anchor="end" fill="currentColor" stroke="none">20 dB</text>
<text x="52" y="190" text-anchor="end" fill="currentColor" stroke="none">40 dB</text>
<text x="52" y="148" text-anchor="end" fill="currentColor" stroke="none">60 dB</text>
<text x="52" y="106" text-anchor="end" fill="currentColor" stroke="none">80 dB</text>
<text x="52" y="64" text-anchor="end" fill="currentColor" stroke="none">100 dB</text>
<text x="335" y="40" text-anchor="middle" fill="#dc2626" stroke="none">20 kHz</text>
<text x="85" y="54" text-anchor="start" fill="currentColor" stroke="none">Open-loop gain</text>
<text x="85" y="234" text-anchor="start" fill="#2563eb" stroke="none">Gain with feedback</text>
<text x="194" y="169" text-anchor="middle" fill="#2563eb" stroke="none">Loop gain</text>
</svg>
{{< /circuit >}}

| Frequency | Loop gain | Errors reduced by a factor of |
|-----------|-----------|-------------------------------|
| 20 Hz | 71 dB | 3,500 |
| 1 kHz | 54 dB | 500 |
| 10 kHz | 34 dB | 50 |
| 20 kHz | 28 dB | 25 |

An amplifier described as having "71 dB of feedback" has that only at the bottom of the range. At 20 kHz this one has 28 dB.

This explains two observations from [Understanding Distortion]({{< relref "understanding-distortion" >}}). Distortion usually rises with frequency because the correction weakens. And crossover distortion is hard to remove because its harmonics extend upward: the 9th harmonic of 2 kHz is at 18 kHz, where little loop gain remains.

### High Gain Spends the Surplus

Loop gain is what remains after the closed-loop gain has been taken out. With the same transistors, a higher overall gain leaves less for correction.

The Onkyo's gain of 169, compared with the running example's 28.28, would cost 15.5 dB of loop gain in an otherwise identical amplifier. Its *published* 0.008% distortion is achieved despite that. The cascodes, active load, and extra output stage in its design all help, by raising the open-loop gain or reducing the error before feedback acts.

## A Little Feedback Can Be Worse Than None

Feedback sends the output, distortion included, back through the same curved device. The distortion is then distorted again, which creates harmonics that were not there before.

{{< circuit caption="Calculated harmonics of a purely squared-law curve as feedback is added. Without feedback it makes only 2nd harmonic. The 3rd and 4th appear with a little feedback, and fall once there is enough." >}}
<svg viewBox="0 0 590 315" width="590" role="img" aria-label="Second harmonic falling steadily with feedback while third and fourth harmonics first appear and rise, then fall" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M70.0 40V264M185.0 40V264M300.0 40V264M415.0 40V264M530.0 40V264M70 40H530M70 72H530M70 104H530M70 136H530M70 168H530M70 200H530M70 232H530M70 264H530" stroke-width="0.6" opacity="0.3"/>
<path d="M70.0 81.6L81.5 83.2L93.0 84.8L104.5 86.3L116.0 87.9L127.5 89.4L139.0 91.0L150.5 92.6L162.0 94.1L173.5 95.7L185.0 97.3L196.5 98.8L208.0 100.4L219.5 102.0L231.0 103.5L242.5 105.1L254.0 106.7L265.5 108.3L277.0 109.9L288.5 111.4L300.0 113.0L311.5 114.6L323.0 116.2L334.5 117.8L346.0 119.4L357.5 121.0L369.0 122.6L380.5 124.2L392.0 125.7L403.5 127.3L415.0 128.9L426.5 130.5L438.0 132.1L449.5 133.7L461.0 135.3L472.5 136.9L484.0 138.5L495.5 140.1L507.0 141.7L518.5 143.3L530.0 144.9" stroke="#2563eb" stroke-width="2.2"/>
<text x="538" y="149" text-anchor="start" fill="#2563eb" stroke="none">2nd</text>
<path d="M81.5 146.0L93.0 138.7L104.5 135.4L116.0 133.7L127.5 132.8L139.0 132.5L150.5 132.6L162.0 133.0L173.5 133.6L185.0 134.3L196.5 135.1L208.0 136.1L219.5 137.2L231.0 138.3L242.5 139.5L254.0 140.7L265.5 142.0L277.0 143.3L288.5 144.7L300.0 146.0L311.5 147.5L323.0 148.9L334.5 150.3L346.0 151.8L357.5 153.3L369.0 154.8L380.5 156.3L392.0 157.8L403.5 159.3L415.0 160.9L426.5 162.4L438.0 164.0L449.5 165.5L461.0 167.1L472.5 168.6L484.0 170.2L495.5 171.8L507.0 173.4L518.5 174.9L530.0 176.5" stroke="#dc2626" stroke-width="2.2"/>
<text x="538" y="181" text-anchor="start" fill="#dc2626" stroke="none">3rd</text>
<path d="M81.5 205.8L93.0 189.6L104.5 181.3L116.0 176.3L127.5 173.1L139.0 171.0L150.5 169.6L162.0 168.7L173.5 168.3L185.0 168.2L196.5 168.4L208.0 168.7L219.5 169.2L231.0 169.9L242.5 170.7L254.0 171.6L265.5 172.6L277.0 173.6L288.5 174.8L300.0 176.0L311.5 177.2L323.0 178.5L334.5 179.8L346.0 181.1L357.5 182.5L369.0 183.9L380.5 185.3L392.0 186.7L403.5 188.2L415.0 189.7L426.5 191.2L438.0 192.7L449.5 194.2L461.0 195.7L472.5 197.2L484.0 198.8L495.5 200.3L507.0 201.9L518.5 203.4L530.0 205.0" stroke="#64748b" stroke-width="2.2"/>
<text x="538" y="209" text-anchor="start" fill="#64748b" stroke="none">4th</text>
<text x="62" y="44" text-anchor="end" fill="currentColor" stroke="none">0 dB</text>
<text x="62" y="76" text-anchor="end" fill="currentColor" stroke="none">−20 dB</text>
<text x="62" y="108" text-anchor="end" fill="currentColor" stroke="none">−40 dB</text>
<text x="62" y="140" text-anchor="end" fill="currentColor" stroke="none">−60 dB</text>
<text x="62" y="172" text-anchor="end" fill="currentColor" stroke="none">−80 dB</text>
<text x="62" y="204" text-anchor="end" fill="currentColor" stroke="none">−100 dB</text>
<text x="62" y="236" text-anchor="end" fill="currentColor" stroke="none">−120 dB</text>
<text x="62" y="268" text-anchor="end" fill="currentColor" stroke="none">−140 dB</text>
<text x="70" y="282" text-anchor="middle" fill="currentColor" stroke="none">0 dB</text>
<text x="185" y="282" text-anchor="middle" fill="currentColor" stroke="none">10 dB</text>
<text x="300" y="282" text-anchor="middle" fill="currentColor" stroke="none">20 dB</text>
<text x="415" y="282" text-anchor="middle" fill="currentColor" stroke="none">30 dB</text>
<text x="530" y="282" text-anchor="middle" fill="currentColor" stroke="none">40 dB</text>
<text x="300" y="302" text-anchor="middle" fill="currentColor" stroke="none">Amount of feedback</text>
<text x="70" y="24" text-anchor="start" fill="currentColor" stroke="none">Harmonic level, relative to the signal</text>
</svg>
{{< /circuit >}}

The total still falls at every step here, from 5% to 0.05%. But the first few decibels trade a simple error for a more complicated one. The effect reverses as more is applied: by 40 dB, everything new is at least 85 dB down.

The lesson is not that feedback is harmful. It is that a **good open-loop amplifier with plenty of feedback** beats a poor one relying on feedback to rescue it.

## Arriving in Time

Correction is only useful if it opposes the error. Every stage adds a small delay, and a fixed delay is a larger part of a cycle as frequency rises. Expressed as an angle, that is **phase shift**.

If the total shift around the loop reaches 180°, the correction arrives upside down. It then adds to the error. If there is still loop gain of 1 or more at that frequency, the error grows on each trip around the loop, and the amplifier becomes an oscillator.

So the rule for stability is simple to state: **the loop gain must fall below 1 before the extra phase shift reaches 180°.** The angle still in hand at the point where the loop gain equals 1 is the **phase margin**.

{{< circuit caption="Calculated response of the idealized loop to a sudden step, with later delays increasing from left to right." >}}
<svg viewBox="0 0 610 230" width="610" role="img" aria-label="Three step responses: one settles cleanly, one rings, and one nearly oscillates as phase margin shrinks" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M20 170H195M20 100H195" stroke-width="0.7" opacity="0.4"/>
<path d="M20 170H30V100H195" stroke-dasharray="4 4" opacity="0.6"/>
<path d="M20 170H30L30.0 169.7L30.8 154.9L31.6 136.2L32.5 122.0L33.3 112.9L34.1 107.3L35.0 104.1L35.8 102.3L36.6 101.3L37.4 100.7L38.2 100.4L39.1 100.2L39.9 100.1L40.7 100.1L41.5 100.0L42.4 100.0L43.2 100.0L44.0 100.0L44.9 100.0L45.7 100.0L46.5 100.0L47.3 100.0L48.1 100.0L49.0 100.0L49.8 100.0L50.6 100.0L51.5 100.0L52.3 100.0L53.1 100.0L53.9 100.0L54.8 100.0L55.6 100.0L56.4 100.0L57.2 100.0L58.0 100.0L58.9 100.0L59.7 100.0L60.5 100.0L61.4 100.0L62.2 100.0L63.0 100.0L63.8 100.0L64.7 100.0L65.5 100.0L66.3 100.0L67.1 100.0L68.0 100.0L68.8 100.0L69.6 100.0L70.4 100.0L71.2 100.0L72.1 100.0L72.9 100.0L73.7 100.0L74.5 100.0L75.4 100.0L76.2 100.0L77.0 100.0L77.8 100.0L78.7 100.0L79.5 100.0L80.3 100.0L81.2 100.0L82.0 100.0L82.8 100.0L83.6 100.0L84.5 100.0L85.3 100.0L86.1 100.0L86.9 100.0L87.8 100.0L88.6 100.0L89.4 100.0L90.2 100.0L91.0 100.0L91.9 100.0L92.7 100.0L93.5 100.0L94.3 100.0L95.2 100.0L96.0 100.0L96.8 100.0L97.7 100.0L98.5 100.0L99.3 100.0L100.1 100.0L101.0 100.0L101.8 100.0L102.6 100.0L103.4 100.0L104.2 100.0L105.1 100.0L105.9 100.0L106.7 100.0L107.5 100.0L108.4 100.0L109.2 100.0L110.0 100.0L110.8 100.0L111.7 100.0L112.5 100.0L113.3 100.0L114.2 100.0L115.0 100.0L115.8 100.0L116.6 100.0L117.5 100.0L118.3 100.0L119.1 100.0L119.9 100.0L120.8 100.0L121.6 100.0L122.4 100.0L123.2 100.0L124.0 100.0L124.9 100.0L125.7 100.0L126.5 100.0L127.3 100.0L128.2 100.0L129.0 100.0L129.8 100.0L130.7 100.0L131.5 100.0L132.3 100.0L133.1 100.0L133.9 100.0L134.8 100.0L135.6 100.0L136.4 100.0L137.2 100.0L138.1 100.0L138.9 100.0L139.7 100.0L140.6 100.0L141.4 100.0L142.2 100.0L143.0 100.0L143.8 100.0L144.7 100.0L145.5 100.0L146.3 100.0L147.2 100.0L148.0 100.0L148.8 100.0L149.6 100.0L150.4 100.0L151.3 100.0L152.1 100.0L152.9 100.0L153.8 100.0L154.6 100.0L155.4 100.0L156.2 100.0L157.1 100.0L157.9 100.0L158.7 100.0L159.5 100.0L160.3 100.0L161.2 100.0L162.0 100.0L162.8 100.0L163.7 100.0L164.5 100.0L165.3 100.0L166.1 100.0L166.9 100.0L167.8 100.0L168.6 100.0L169.4 100.0L170.2 100.0L171.1 100.0L171.9 100.0L172.7 100.0L173.6 100.0L174.4 100.0L175.2 100.0L176.0 100.0L176.8 100.0L177.7 100.0L178.5 100.0L179.3 100.0L180.2 100.0L181.0 100.0L181.8 100.0L182.6 100.0L183.4 100.0L184.3 100.0L185.1 100.0L185.9 100.0L186.8 100.0L187.6 100.0L188.4 100.0L189.2 100.0L190.1 100.0L190.9 100.0L191.7 100.0L192.5 100.0L193.3 100.0L194.2 100.0" stroke="#2563eb" stroke-width="2"/>
<text x="107" y="200" text-anchor="middle" fill="currentColor" stroke="none">Settles cleanly</text>
<text x="107" y="218" text-anchor="middle" fill="currentColor" stroke="none">Phase margin 76°</text>
<path d="M220 170H395M220 100H395" stroke-width="0.7" opacity="0.4"/>
<path d="M220 170H230V100H395" stroke-dasharray="4 4" opacity="0.6"/>
<path d="M220 170H230L230.0 170.0L230.8 167.6L231.7 162.0L232.5 153.9L233.3 144.2L234.1 133.4L234.9 122.4L235.8 111.8L236.6 102.0L237.4 93.5L238.2 86.6L239.1 81.3L239.9 77.8L240.7 75.9L241.6 75.6L242.4 76.6L243.2 78.7L244.0 81.6L244.8 85.1L245.7 88.9L246.5 92.7L247.3 96.4L248.2 99.8L249.0 102.7L249.8 105.0L250.6 106.8L251.4 107.9L252.3 108.5L253.1 108.5L253.9 108.1L254.8 107.3L255.6 106.3L256.4 105.0L257.2 103.7L258.1 102.3L258.9 101.1L259.7 99.9L260.5 98.9L261.4 98.1L262.2 97.6L263.0 97.2L263.8 97.0L264.6 97.0L265.5 97.2L266.3 97.5L267.1 97.9L267.9 98.3L268.8 98.8L269.6 99.3L270.4 99.7L271.2 100.1L272.1 100.4L272.9 100.7L273.7 100.9L274.6 101.0L275.4 101.0L276.2 101.0L277.0 101.0L277.9 100.9L278.7 100.7L279.5 100.6L280.3 100.4L281.1 100.2L282.0 100.1L282.8 100.0L283.6 99.8L284.4 99.7L285.3 99.7L286.1 99.6L286.9 99.6L287.8 99.6L288.6 99.7L289.4 99.7L290.2 99.8L291.1 99.8L291.9 99.9L292.7 99.9L293.5 100.0L294.4 100.0L295.2 100.1L296.0 100.1L296.8 100.1L297.6 100.1L298.5 100.1L299.3 100.1L300.1 100.1L300.9 100.1L301.8 100.1L302.6 100.1L303.4 100.0L304.2 100.0L305.1 100.0L305.9 100.0L306.7 100.0L307.6 100.0L308.4 100.0L309.2 100.0L310.0 100.0L310.9 100.0L311.7 100.0L312.5 100.0L313.3 100.0L314.1 100.0L315.0 100.0L315.8 100.0L316.6 100.0L317.4 100.0L318.3 100.0L319.1 100.0L319.9 100.0L320.8 100.0L321.6 100.0L322.4 100.0L323.2 100.0L324.1 100.0L324.9 100.0L325.7 100.0L326.5 100.0L327.4 100.0L328.2 100.0L329.0 100.0L329.8 100.0L330.6 100.0L331.5 100.0L332.3 100.0L333.1 100.0L333.9 100.0L334.8 100.0L335.6 100.0L336.4 100.0L337.2 100.0L338.1 100.0L338.9 100.0L339.7 100.0L340.6 100.0L341.4 100.0L342.2 100.0L343.0 100.0L343.9 100.0L344.7 100.0L345.5 100.0L346.3 100.0L347.1 100.0L348.0 100.0L348.8 100.0L349.6 100.0L350.4 100.0L351.3 100.0L352.1 100.0L352.9 100.0L353.8 100.0L354.6 100.0L355.4 100.0L356.2 100.0L357.1 100.0L357.9 100.0L358.7 100.0L359.5 100.0L360.4 100.0L361.2 100.0L362.0 100.0L362.8 100.0L363.6 100.0L364.5 100.0L365.3 100.0L366.1 100.0L366.9 100.0L367.8 100.0L368.6 100.0L369.4 100.0L370.2 100.0L371.1 100.0L371.9 100.0L372.7 100.0L373.6 100.0L374.4 100.0L375.2 100.0L376.0 100.0L376.9 100.0L377.7 100.0L378.5 100.0L379.3 100.0L380.1 100.0L381.0 100.0L381.8 100.0L382.6 100.0L383.4 100.0L384.3 100.0L385.1 100.0L385.9 100.0L386.8 100.0L387.6 100.0L388.4 100.0L389.2 100.0L390.1 100.0L390.9 100.0L391.7 100.0L392.5 100.0L393.4 100.0L394.2 100.0" stroke="#2563eb" stroke-width="2"/>
<text x="307" y="200" text-anchor="middle" fill="currentColor" stroke="none">Rings</text>
<text x="307" y="218" text-anchor="middle" fill="currentColor" stroke="none">Phase margin 35°</text>
<path d="M420 170H595M420 100H595" stroke-width="0.7" opacity="0.4"/>
<path d="M420 170H430V100H595" stroke-dasharray="4 4" opacity="0.6"/>
<path d="M420 170H430L430.0 170.0L430.8 169.7L431.6 168.9L432.5 167.6L433.3 165.9L434.1 163.8L434.9 161.2L435.8 158.3L436.6 155.0L437.4 151.4L438.2 147.4L439.1 143.3L439.9 138.9L440.7 134.3L441.6 129.5L442.4 124.6L443.2 119.7L444.0 114.7L444.9 109.7L445.7 104.7L446.5 99.8L447.3 95.0L448.1 90.3L449.0 85.7L449.8 81.4L450.6 77.2L451.4 73.3L452.3 69.6L453.1 66.3L453.9 63.2L454.8 60.5L455.6 58.0L456.4 56.0L457.2 54.2L458.1 52.9L458.9 51.8L459.7 51.2L460.5 50.9L461.4 50.9L462.2 51.3L463.0 52.0L463.8 53.1L464.6 54.5L465.5 56.1L466.3 58.0L467.1 60.2L467.9 62.7L468.8 65.3L469.6 68.2L470.4 71.2L471.2 74.4L472.1 77.6L472.9 81.0L473.7 84.5L474.6 88.0L475.4 91.5L476.2 95.0L477.0 98.5L477.9 101.9L478.7 105.2L479.5 108.5L480.3 111.6L481.1 114.6L482.0 117.4L482.8 120.1L483.6 122.5L484.4 124.8L485.3 126.8L486.1 128.7L486.9 130.2L487.8 131.6L488.6 132.7L489.4 133.5L490.2 134.1L491.1 134.4L491.9 134.5L492.7 134.4L493.5 134.0L494.4 133.3L495.2 132.5L496.0 131.4L496.8 130.1L497.6 128.7L498.5 127.1L499.3 125.3L500.1 123.3L500.9 121.3L501.8 119.1L502.6 116.8L503.4 114.5L504.2 112.1L505.1 109.7L505.9 107.2L506.7 104.7L507.6 102.3L508.4 99.8L509.2 97.5L510.0 95.1L510.9 92.9L511.7 90.8L512.5 88.7L513.3 86.8L514.1 85.0L515.0 83.3L515.8 81.8L516.6 80.5L517.5 79.3L518.3 78.3L519.1 77.4L519.9 76.7L520.8 76.2L521.6 75.9L522.4 75.8L523.2 75.8L524.0 76.0L524.9 76.4L525.7 76.9L526.5 77.6L527.4 78.4L528.2 79.3L529.0 80.4L529.8 81.6L530.6 82.9L531.5 84.3L532.3 85.8L533.1 87.4L534.0 89.0L534.8 90.7L535.6 92.4L536.4 94.1L537.2 95.8L538.1 97.6L538.9 99.3L539.7 101.0L540.5 102.6L541.4 104.2L542.2 105.8L543.0 107.2L543.9 108.6L544.7 109.9L545.5 111.1L546.3 112.3L547.1 113.3L548.0 114.2L548.8 114.9L549.6 115.6L550.5 116.1L551.3 116.5L552.1 116.8L552.9 117.0L553.8 117.0L554.6 116.9L555.4 116.7L556.2 116.4L557.0 116.0L557.9 115.5L558.7 114.8L559.5 114.1L560.4 113.3L561.2 112.4L562.0 111.5L562.8 110.5L563.6 109.4L564.5 108.3L565.3 107.1L566.1 105.9L567.0 104.7L567.8 103.5L568.6 102.3L569.4 101.1L570.2 99.9L571.1 98.7L571.9 97.6L572.7 96.5L573.5 95.4L574.4 94.4L575.2 93.5L576.0 92.6L576.9 91.8L577.7 91.0L578.5 90.4L579.3 89.8L580.1 89.3L581.0 88.9L581.8 88.5L582.6 88.3L583.5 88.1L584.3 88.1L585.1 88.1L585.9 88.2L586.8 88.4L587.6 88.6L588.4 88.9L589.2 89.4L590.0 89.8L590.9 90.4L591.7 91.0L592.5 91.6L593.4 92.3L594.2 93.0" stroke="#2563eb" stroke-width="2"/>
<text x="507" y="200" text-anchor="middle" fill="currentColor" stroke="none">Close to oscillation</text>
<text x="507" y="218" text-anchor="middle" fill="currentColor" stroke="none">Phase margin 13°</text>
</svg>
{{< /circuit >}}

An oscillator is the extreme. A small phase margin shows up sooner, as ringing on sharp edges. A margin of 60° or more is a common target.

### The Price of Stability

The usual solution is to make the gain fall early and smoothly, using one small capacitor that dominates all the others. By the time the remaining delays matter, no surplus gain is left to cause trouble. This is **compensation**, and it is the reason the open-loop curve above slopes down from such a low frequency.

It is a direct trade. More compensation gives more phase margin, less loop gain at high frequencies, and often a lower slew rate. In the Onkyo's schematic this part is a 12 pF capacitor around the voltage amplification stage.

### The Load Is in the Loop

The output stage has some impedance of its own before feedback acts. A capacitive load, such as a long cable or some crossovers, combines with it to add another delay. An amplifier that is stable into a resistor can therefore ring or oscillate into a real loudspeaker.

A small coil in series with the output and a resistor-capacitor (Zobel) network help to isolate the loop from the load.

*Continues in [Frequency Compensation]({{< relref "frequency-compensation" >}}) and [Output Networks]({{< relref "output-networks" >}}).*

## In the Three Amplifiers

### Onkyo A-8170

The Onkyo's schematic shows its loop clearly. Component values are *published*; the results are calculated.

**Gain.** A 68 kΩ resistor brings the output back to the input pair, and 360 Ω connects that point to ground:

$$G = 1 + \frac{68{,}000}{360} \approx 190$$

That is about 1 dB above the 169 implied by the published ratings, a small gap that has not been explained.

**A loop that reaches DC.** Many amplifiers place a capacitor in series with the lower resistor, so that the gain falls to 1 at DC. The Onkyo has none there. Its gain of 190 applies to DC as well, so a 5 mV mismatch in the input pair would become almost 1 V at the output.

**A second loop to fix that.** The DC servo, built around an op-amp, watches the output through a slow filter and feeds a correction into the same point. It is another negative-feedback loop, designed to act only on very slow errors. Its 18 kΩ and pair of 22 µF capacitors in series give a corner of:

$$f = \frac{1}{2 \pi \times 18 \text{ k}\Omega \times 11 \text{ µF}} = 0.80 \text{ Hz}$$

Below that, the servo removes the signal as though it were an offset. At 2 Hz it predicts a loss of 0.65 dB, which agrees with the *published* frequency response of 2 Hz to 50 kHz, +0/−1 dB. Music at 20 Hz loses less than 0.01 dB.

**Where the loop ends.** The feedback is taken directly from the output stage, *before* the output coil, the speaker relay, and the speaker switch. Those parts are outside the loop. A worn relay contact is not corrected, which is why it can matter so much in an amplifier that is otherwise excellent.

### Marantz 2275

The Marantz manual describes the same purposes in words: overall feedback for stability and linearity, and a separate path for keeping the DC offset steady (*published*, page 5). A trimmer sets the offset to zero. A redrawn schematic, listed below, gives the values. With 100 kΩ from the output and 4.3 kΩ below it:

$$G = 1 + \frac{100{,}000}{4{,}300} = 24.3$$

The published ratings imply 24.5, so the two agree within 1%.

Unlike the Onkyo, it has a capacitor below the lower resistor, 47 µF. That reduces the gain to about 1.4 at DC, so a small mismatch stays small and a trimmer is enough. The corner is 0.8 Hz, close to that of the Onkyo's servo. **Two different methods solve the same problem at the same frequency.**

The feedback is taken before the output coil here too. A second, local feedback path surrounds the later stages.

### Carver M-500t

The Carver uses feedback around its power supply too. A loop compares the rail voltage with a reference and controls the triac on the mains side. It is the same principle, applied to a different quantity, and it brings the same obligation to be stable.

## Feedback on the Repair Bench

The loop that makes an amplifier accurate also makes it confusing to repair. Every stage responds to a fault in any other, so one bad part can make nearly every voltage wrong.

> **Hazard:** Never disconnect the feedback path of a powered amplifier to "see what happens". Without it, the full open-loop gain acts on any small offset, and the output can slam to a rail. Use no load, no loudspeaker, and current-limited power when a feedback fault is suspected.

Reading it is easier with one idea in mind: **the loop is always trying to make its two inputs equal.** In a healthy amplifier they are within millivolts. If they differ, something between them has stopped obeying, and [Bring-Up and Troubleshooting]({{< relref "bring-up-and-troubleshooting" >}}) shows how to find it.

| Symptom | Likely cause, and why | What to measure |
|---------|-----------------------|-----------------|
| Output stuck at a rail | The return path is open, so nothing opposes the error; or a stage cannot respond | Feedback resistor from output to input stage, power off; then the two input voltages |
| One channel far too quiet, with normal DC | The resistor to ground is open or high, so all of the output returns and the gain falls toward 1 | That resistor, and any capacitor in series with it |
| Bass missing in one channel | A capacitor in series with that resistor has lost value, raising the frequency where gain falls | The capacitor, out of circuit |
| Steady offset of a few volts | Servo fault, or a leaky or shorted capacitor letting DC be amplified | Servo output, and whether it is at its limit |
| Ringing on a square wave, or fuzz on the trace | Lost phase margin: a compensation part, supply decoupling, or a substituted transistor | Compare with the good channel at low level, with and without the load |

The servo deserves a special note, because it can hide trouble. It will quietly cancel a growing offset until it reaches its limit. The Onkyo's schematic marks a range of −4 to +4 V at the servo's output. A reading near either end, with the amplifier's own output still close to zero, is an early warning that something else is drifting.

## How Much Is Enough?

Amplifiers are sometimes advertised by how much or how little feedback they use. Neither is a measure of quality. The useful questions are:

- How good is the circuit before feedback?
- How much loop gain remains at 20 kHz, and not only at 20 Hz?
- How much phase margin is there, into a difficult load as well as a resistor?

A designer controls all three. That makes feedback the point where the whole amplifier meets: the gain comes from the early stages, the errors mostly from the output stage, and the delay from every part of it.

*Continues in [Measuring Amplifier Performance]({{< relref "measuring-amplifier-performance" >}}).*

## Sources

- *Onkyo Service Manual, Integrated Stereo Amplifier Model A-8170*, page 2 and 120 V schematic
- Mrki (Audiokarma), [Marantz 2275 schematic, redrawn](https://akdatabase.org/AKview/albums/userpics/10007/Marantz%202275%20Schematic%20HiRes%20ALL.pdf); not an official document, checked against the manual's parts list
- *Marantz Service Manual, Model 2275*, page 5
- *Carver M-500t Power Amplifier Service Manual*, page 14
- `ee-notebook`, *Feedback & Loop Intuition*

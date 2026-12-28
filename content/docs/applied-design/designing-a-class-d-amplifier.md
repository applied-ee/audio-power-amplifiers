---
title: "Designing a Class D Amplifier"
weight: 50
---
{{< katex >}}{{< /katex >}}

# Designing a Class D Amplifier

A juggler keeps the balls in the air by timing, not by strength. Throw a little early or a little late, and they collide.

A Class D amplifier works the same way. Two MOSFETs take turns, about 400,000 times a second, and must never hold the ball together. This chapter designs one for the same job as the Class AB amplifier, on the same power supply. Then it asks: **what does it cost to stop making heat?**

> **This amplifier has not been built.** Values marked *simulated* come from two models: one that follows every switching edge over whole audio cycles, and one in ngspice 47 that looks at a single edge. Both are in `simulations/class-d/`. Nothing here has been measured.

> **Hazard:** The rails are more than 100 V apart, and the reservoirs hold enough energy to weld a tool. The transformer's mains side can kill. The switching node carries the full voltage at high frequency, and a slipped probe there destroys the amplifier in microseconds. Read [Electrical Safety]({{< relref "electrical-safety" >}}) first. This page explains a design, and is not a set of building instructions.

## Requirements

| Requirement | Value | Why |
|-------------|-------|-----|
| Power | 100 W into 8 Ω from 1 V RMS | Same as [Class AB]({{< relref "designing-a-class-ab-amplifier" >}}), so the two can be compared |
| Supply | The same 35-0-35 V, 300 VA transformer | ±51.7 V at idle, ±47 V at full power |
| Response | Within 0.5 dB to 20 kHz, into 8 Ω | The filter depends on the load |
| Parts | In production, and large enough to solder and probe | A first build should be repairable |

## A Controller That Runs Itself

[Class D Subsystems]({{< relref "class-d-subsystems" >}}) described the blocks. The **IRS2092S** holds most of them: an error amplifier, a comparator, selectable dead time, two gate drivers, and overcurrent sensing. It works with rails up to ±100 V (*published*).

{{< circuit caption="Simplified. The green parts set the switching frequency. Supplies, gate diodes, bootstrap, and current sensing are left out." >}}
<svg viewBox="0 0 810 415" width="810" role="img" aria-label="Simplified Class D reference design: buffer, self-oscillating controller, two MOSFETs, output filter, and feedback from the switching node" fill="none" stroke="currentColor" stroke-width="1.4" font-family="Helvetica,Arial,sans-serif" font-size="11">
<text x="16" y="210" text-anchor="start" fill="currentColor" stroke="none">Input</text>
<path d="M16 220L31.0 220"/>
<path d="M61.0 220L76 220"/>
<rect x="31.0" y="215" width="30" height="10"/>
<text x="46.0" y="238" text-anchor="middle" fill="currentColor" stroke="none">22 kΩ</text>
<circle cx="76" cy="220" r="2.8" fill="currentColor" stroke="none"/>
<path d="M92 205V265L132 235z"/>
<text x="96" y="224" text-anchor="start" fill="currentColor" stroke="none">−</text>
<text x="96" y="254" text-anchor="start" fill="currentColor" stroke="none">+</text>
<path d="M76 220L92 220"/>
<path d="M92 250L80 250L80 262"/>
<path d="M70 262H90M74 266H86M78 270H82"/>
<path d="M76 220L76 175"/>
<path d="M76 175L96.0 175"/>
<path d="M126.0 175L146 175"/>
<rect x="96.0" y="170" width="30" height="10"/>
<text x="111.0" y="165" text-anchor="middle" fill="currentColor" stroke="none">62 kΩ</text>
<path d="M146 175L146 235"/>
<path d="M132 235L146 235"/>
<circle cx="146" cy="235" r="2.8" fill="currentColor" stroke="none"/>
<path d="M146 235L161.0 235"/>
<path d="M191.0 235L206 235"/>
<rect x="161.0" y="230" width="30" height="10"/>
<text x="176.0" y="225" text-anchor="middle" fill="currentColor" stroke="none">4.7 kΩ</text>
<circle cx="206" cy="235" r="2.8" fill="currentColor" stroke="none"/>
<path d="M206 235L250 235"/>
<path d="M206 235L206 150"/>
<circle cx="206" cy="150" r="2.8" fill="currentColor" stroke="none"/>
<path d="M206 150H231.0M231.0 140V160M237.0 140V160M237.0 150H262" stroke="#16a34a"/>
<text x="234.0" y="136" text-anchor="middle" fill="#16a34a" stroke="none">2.2 nF</text>
<circle cx="262" cy="150" r="2.8" fill="currentColor" stroke="none"/>
<path d="M262 150H287.0M287.0 140V160M293.0 140V160M293.0 150H318" stroke="#16a34a"/>
<text x="290.0" y="136" text-anchor="middle" fill="#16a34a" stroke="none">2.2 nF</text>
<path d="M262 150L262 158.0" stroke="#16a34a"/>
<path d="M262 188.0L262 196" stroke="#16a34a"/>
<rect x="257" y="158.0" width="10" height="30" stroke="#16a34a"/>
<text x="272" y="177.0" text-anchor="start" fill="#16a34a" stroke="none">140 Ω</text>
<path d="M252 196H272M256 200H268M260 204H264"/>
<path d="M318 150L318 215L344 215"/>
<text x="349" y="219" text-anchor="start" fill="currentColor" stroke="none">COMP</text>
<path d="M344 200H424V345H344z"/>
<path d="M250 235L344 235"/>
<text x="349" y="239" text-anchor="start" fill="currentColor" stroke="none">IN−</text>
<text x="384" y="274" text-anchor="middle" fill="currentColor" stroke="none">IRS2092S</text>
<text x="384" y="289" text-anchor="middle" fill="currentColor" stroke="none">integrator</text>
<text x="384" y="301" text-anchor="middle" fill="currentColor" stroke="none">comparator</text>
<text x="384" y="313" text-anchor="middle" fill="currentColor" stroke="none">dead time,</text>
<text x="384" y="325" text-anchor="middle" fill="currentColor" stroke="none">drivers</text>
<path d="M424 215L436 215L436 140L456 140"/>
<path d="M456 140L463.0 140"/>
<path d="M493.0 140L500 140"/>
<rect x="463.0" y="135" width="30" height="10"/>
<text x="478.0" y="130" text-anchor="middle" fill="currentColor" stroke="none">10 Ω</text>
<text x="420" y="219" text-anchor="end" fill="currentColor" stroke="none">HO</text>
<path d="M500 140H514M514 118V142M520 116V124M520 126V134M520 136V144M520 120H532V100M520 140H532V160M520 130H532V140"/>
<path d="M521 130l7 -3.5v7z" fill="currentColor"/>
<path d="M532 100L532 60"/>
<text x="532" y="52" text-anchor="middle" fill="currentColor" stroke="none">+B, 47 to 52 V</text>
<text x="545" y="126" text-anchor="start" fill="currentColor" stroke="none">IRFB5620</text>
<path d="M424 330L440 330"/>
<path d="M440 330L455.0 330"/>
<path d="M485.0 330L500 330"/>
<rect x="455.0" y="325" width="30" height="10"/>
<text x="470.0" y="320" text-anchor="middle" fill="currentColor" stroke="none">10 Ω</text>
<text x="420" y="340" text-anchor="end" fill="currentColor" stroke="none">LO</text>
<path d="M500 330H514M514 308V332M520 306V314M520 316V324M520 326V334M520 310H532V290M520 330H532V350M520 320H532V330"/>
<path d="M521 320l7 -3.5v7z" fill="currentColor"/>
<path d="M532 160L532 290"/>
<path d="M532 350L532 390"/>
<text x="532" y="406" text-anchor="middle" fill="currentColor" stroke="none">−B</text>
<text x="545" y="316" text-anchor="start" fill="currentColor" stroke="none">IRFB5620</text>
<circle cx="532" cy="225" r="2.8" fill="currentColor" stroke="none"/>
<path d="M424 250L470 250L470 225L532 225"/>
<text x="420" y="254" text-anchor="end" fill="currentColor" stroke="none">VS</text>
<path d="M470 225L450 225L450 110" stroke="#2563eb"/>
<circle cx="470" cy="225" r="2.8" fill="currentColor" stroke="none"/>
<path d="M350 110L370.0 110" stroke="#2563eb"/>
<path d="M400.0 110L420 110" stroke="#2563eb"/>
<rect x="370.0" y="105" width="30" height="10" stroke="#2563eb"/>
<text x="385.0" y="100" text-anchor="middle" fill="#2563eb" stroke="none">47 kΩ</text>
<path d="M420 110L450 110" stroke="#2563eb"/>
<path d="M350 110L206 110L206 150" stroke="#2563eb"/>
<text x="206" y="84" text-anchor="start" fill="#2563eb" stroke="none">Feedback, taken before the filter</text>
<path d="M532 225L566 225"/>
<path d="M566 225a7 7 0 0 1 14 0a7 7 0 0 1 14 0a7 7 0 0 1 14 0a7 7 0 0 1 14 0"/>
<text x="594" y="210" text-anchor="middle" fill="currentColor" stroke="none">47 µH</text>
<path d="M622 225L730 225"/>
<circle cx="640" cy="225" r="2.8" fill="currentColor" stroke="none"/>
<circle cx="686" cy="225" r="2.8" fill="currentColor" stroke="none"/>
<path d="M640 225V274.5M630 274.5H650M630 280.5H650M640 280.5V330"/>
<text x="626" y="281.5" text-anchor="end" fill="currentColor" stroke="none">0.33 µF</text>
<path d="M630 330H650M634 334H646M638 338H642"/>
<path d="M686 225L686 235.0"/>
<path d="M686 265.0L686 275"/>
<rect x="681" y="235.0" width="10" height="30"/>
<text x="696" y="254.0" text-anchor="start" fill="currentColor" stroke="none">10 Ω</text>
<path d="M686 275V299.5M676 299.5H696M676 305.5H696M686 305.5V330"/>
<text x="700" y="306.5" text-anchor="start" fill="currentColor" stroke="none">0.1 µF</text>
<path d="M676 330H696M680 334H692M684 338H688"/>
<text x="736" y="222" text-anchor="start" fill="currentColor" stroke="none">Relay,</text>
<text x="736" y="236" text-anchor="start" fill="currentColor" stroke="none">loudspeaker</text>
</svg>
{{< /circuit >}}

It has no clock. The loop chases its own error, always slightly late, and that delay makes it oscillate. The frequency depends on the delay and on the green parts.

Infineon publishes a table of those parts. It gave the model its first real test:

| R1, with 2.2 nF | Published | *Simulated*, 347 ns of delay |
|-----------------|-----------|------------------|
| 200 Ω | 500 kHz | 506 kHz |
| 165 Ω | 450 kHz | 457 kHz |
| 141 Ω | 400 kHz | 404 kHz |
| 124 Ω | 350 kHz | 349 kHz |
| 102 Ω | 250 kHz | 239 kHz |

The delay was not a free choice. The datasheet gives 360 ns to switch on and 335 ns to switch off, and 347 ns is their middle. The model does poorly at 200 kHz and below, and is not used there.

This design uses **140 Ω and 2.2 nF**. With the rest of the circuit in place it idles at about 390 kHz.

### Setting the Gain

The loop's gain is 47 kΩ over 4.7 kΩ, or 10. The input needs 28, so an op-amp in front supplies the other 2.8. It also gives a steady 22 kΩ at the input. Both stages invert, so the output has the same polarity as the input.

## Choosing the MOSFETs

| | IRFB4019 | IRFB5615 | **IRFB5620** |
|---|----------|----------|----------|
| Voltage rating | 150 V | 150 V | **200 V** |
| On-resistance, typical | 80 mΩ | 32 mΩ | 60 mΩ |
| Gate charge, typical | 13 nC | 26 nC | 25 nC |
| Status at Infineon, December 2026 | Discontinued | Active | **Active** |

The IRFB4019 looks best on paper, with half the gate charge. It is no longer made.

Between the other two, on-resistance hardly matters. At 5 A peak, 60 mΩ costs about a watt. The voltage matters more. The rails are 103 V apart at idle, pumping can add to that, and the edges ring above it. **The 200 V part is chosen for margin, not for efficiency.**

## Dead Time and the Gate Resistors

Two different things must be true:

- The MOSFET must switch **on** slowly enough to limit ringing.
- It must switch **off** quickly, before the other one starts.

So each gate has 10 Ω in series, with a small diode across it that bypasses the resistor when switching off. The driver adds about 10 Ω of its own.

That diode is not a refinement. At idle, with 40 ns of dead time (*simulated*):

| Gate path | Energy lost in each cycle | At 400 kHz |
|-----------|---------------------------|------------|
| 20 Ω on, 10 Ω off, with the diode | 0.2 µJ | 0.07 W |
| 20 Ω both ways | 22 µJ | **9 W** |
| 32 Ω both ways | 107 µJ | **43 W** |

In the last two rows both MOSFETs conduct at once, for a moment, in every cycle. That is **shoot-through**.

### How Long?

The IRS2092 offers 25, 40, 65, or 105 ns (*published*). Each is a typical value. The 40 ns setting can be anything from 25 to 55 ns, and MOSFET thresholds vary too. The low threshold is the dangerous one, because that part is slow to let go:

| Dead time | Idle loss, typical threshold | Idle loss, threshold 1 V lower | Loss per cycle at 5 A |
|-----------|------|------|------|
| 25 ns | 1.0 µJ | **11 µJ** | 26 µJ |
| **40 ns** | 0.2 µJ | 1.0 µJ | 32 µJ |
| 65 ns | 0.1 µJ | 0.1 µJ | 39 µJ |
| 105 ns | 0.1 µJ | 0.1 µJ | 47 µJ |

*Simulated.* **40 ns** is the choice. In the worst corner, 25 ns with a low threshold, it wastes 4.5 W at idle but survives.

The last column is a surprise. **Longer dead time makes a loud amplifier hotter.** While both switches are off, the current flows through a MOSFET's own body diode. The longer it flows, the more charge the other MOSFET has to sweep out when it switches on.

## What an Edge Looks Like

{{< circuit caption="Simulated: the switching node rising, at idle and at 5 A. The same circuit makes both edges." >}}
<svg viewBox="0 0 600 246" width="600" role="img" aria-label="Simulated switching node at idle and at 5 amps" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M60 198.0H300" opacity="0.25"/>
<path d="M60 150.0H300" opacity="0.25"/>
<path d="M60 102.0H300" opacity="0.25"/>
<text x="52" y="202.0" text-anchor="end" fill="currentColor" stroke="none">−48 V</text>
<text x="52" y="154.0" text-anchor="end" fill="currentColor" stroke="none">0</text>
<text x="52" y="106.0" text-anchor="end" fill="currentColor" stroke="none">+48 V</text>
<path d="M60.6 197.9L61.3 197.9L62.0 197.9L62.7 197.9L63.4 197.9L64.1 197.9L64.8 197.9L65.5 197.9L66.2 197.9L66.9 197.9L67.6 197.9L68.3 197.9L69.0 197.9L69.7 197.9L70.5 197.9L71.2 197.9L71.9 197.9L72.6 197.9L73.3 197.9L74.0 197.9L74.7 197.9L75.4 197.9L76.1 197.9L76.8 197.9L77.5 197.9L78.2 197.9L78.9 197.9L79.6 197.9L80.3 197.9L81.0 197.9L81.7 197.9L82.5 197.9L83.2 197.9L83.9 197.9L84.6 197.9L85.3 197.9L86.0 197.9L86.7 197.9L87.4 197.9L87.8 197.9L88.2 197.9L88.2 197.9L88.3 197.9L88.3 197.9L88.3 197.9L88.3 198.0L88.3 198.0L88.4 198.0L88.4 198.0L88.5 198.0L88.6 198.0L88.7 198.1L88.9 198.2L89.2 198.5L89.6 198.6L89.9 198.7L90.3 198.8L90.6 198.8L91.0 198.9L91.7 199.1L92.5 199.2L93.2 199.4L93.9 199.5L94.6 199.6L94.9 199.7L95.3 199.7L95.4 199.7L95.5 199.7L95.8 199.6L96.3 199.3L97.0 199.0L97.7 198.8L98.4 198.6L99.1 198.3L99.8 198.0L100.5 197.7L101.2 197.4L101.9 197.1L102.6 196.9L103.3 196.8L104.0 196.8L104.7 196.8L105.4 196.9L106.1 197.0L106.8 197.2L107.5 197.5L108.2 197.7L108.9 198.0L109.7 198.2L110.4 198.4L111.1 198.5L111.8 198.6L112.5 198.6L113.2 198.6L113.9 198.5L114.6 198.3L115.3 198.2L116.0 198.0L116.7 197.8L117.4 197.6L118.1 197.4L118.8 197.3L119.5 197.2L120.2 197.2L120.9 197.2L121.7 197.3L122.4 197.4L123.1 197.5L123.8 197.7L124.5 197.8L125.2 198.0L125.9 198.1L126.6 198.2L127.3 198.3L128.0 198.3L128.7 198.2L129.4 198.1L130.1 197.9L130.8 197.7L131.5 197.3L132.2 197.0L132.9 196.5L133.6 196.1L134.3 195.6L135.0 195.1L135.7 194.6L136.4 194.1L137.2 193.6L137.9 193.1L138.6 192.6L139.3 192.1L140.0 191.6L140.7 191.1L141.4 190.6L142.1 190.1L142.8 189.5L143.5 189.0L144.1 188.4L144.7 187.9L144.8 187.9L144.9 187.8L145.2 187.6L145.8 187.2L146.3 186.7L147.1 185.9L147.8 185.0L148.5 184.2L149.2 183.3L149.9 182.5L150.6 181.6L151.2 180.8L151.8 180.1L151.8 180.0L152.0 179.8L152.3 179.3L152.8 178.5L153.5 177.6L154.2 176.7L154.9 175.9L155.6 175.1L156.4 174.2L157.1 173.3L157.8 172.4L158.5 171.4L159.2 170.4L159.9 169.3L160.6 168.3L161.3 167.2L162.0 166.1L162.7 165.0L163.4 163.8L164.1 162.7L164.8 161.6L165.5 160.5L166.2 159.4L166.9 158.3L167.6 157.2L168.4 156.1L169.1 155.0L169.8 153.8L170.5 152.7L171.2 151.6L171.9 150.4L172.6 149.3L173.3 148.2L174.0 147.0L174.7 145.9L175.4 144.8L176.1 143.7L176.8 142.6L177.5 141.5L178.2 140.4L178.9 139.3L179.6 138.2L180.4 137.0L181.1 135.8L181.8 134.4L182.5 133.0L183.2 131.4L183.9 129.8L184.6 128.1L185.3 126.4L186.0 124.6L186.7 122.9L187.4 121.1L188.1 119.3L188.8 117.6L189.5 116.0L190.2 114.4L190.9 113.0L191.6 111.7L192.4 110.6L193.1 109.7L193.8 108.8L194.5 108.2L195.2 107.6L195.9 107.1L196.6 106.7L197.3 106.4L198.0 106.0L198.7 105.7L199.4 105.3L200.1 104.9L200.8 104.5L201.5 104.0L202.2 103.5L202.9 102.9L203.6 102.4L204.0 102.1L204.4 101.8L204.6 101.7L204.8 101.6L205.1 101.4L205.4 101.3L206.0 101.0L206.7 100.8L207.4 100.6L208.1 100.6L208.8 100.6L209.5 100.8L210.2 101.0L210.9 101.3L211.6 101.6L212.3 101.9L213.0 102.3L213.7 102.5L214.5 102.8L215.2 102.9L215.9 103.0L216.6 103.0L217.3 102.9L218.0 102.8L218.7 102.6L219.4 102.3L220.1 102.1L220.8 101.8L221.5 101.6L222.2 101.4L222.9 101.2L223.6 101.1L224.3 101.1L225.0 101.1L225.7 101.2L226.5 101.4L227.2 101.5L227.9 101.8L228.6 102.0L229.3 102.2L230.0 102.3L230.7 102.5L231.4 102.6L232.1 102.6L232.8 102.6L233.5 102.6L234.2 102.5L234.9 102.3L235.6 102.2L236.3 102.0L237.0 101.9L237.7 101.7L238.5 101.6L239.2 101.5L239.9 101.4L240.6 101.4L241.3 101.4L242.0 101.5L242.7 101.6L243.4 101.7L244.1 101.8L244.8 102.0L245.5 102.1L246.2 102.2L246.9 102.3L247.6 102.4L248.3 102.4L249.0 102.4L249.7 102.4L250.5 102.3L251.2 102.2L251.9 102.1L252.6 102.0L253.3 101.9L254.0 101.8L254.7 101.7L255.4 101.7L256.1 101.6L256.8 101.6L257.5 101.6L258.2 101.7L258.9 101.7L259.6 101.8L260.3 101.9L261.0 102.0L261.7 102.1L262.5 102.1L263.2 102.2L263.9 102.2L264.6 102.3L265.3 102.2L266.0 102.2L266.7 102.2L267.4 102.1L268.1 102.1L268.8 102.0L269.5 101.9L270.2 101.9L270.9 101.8L271.6 101.8L272.3 101.7L273.0 101.7L273.7 101.8L274.5 101.8L275.2 101.8L275.9 101.9L276.6 101.9L277.3 102.0L278.0 102.0L278.7 102.1L279.4 102.1L280.1 102.1L280.8 102.2L281.5 102.2L282.2 102.1L282.9 102.1L283.6 102.1L284.3 102.0L285.0 102.0L285.7 101.9L286.5 101.9L287.2 101.9L287.9 101.8L288.6 101.8L289.3 101.8L290.0 101.8L290.7 101.9L291.4 101.9L292.1 101.9L292.8 102.0L293.5 102.0L294.2 102.0L294.9 102.1L295.6 102.1L296.3 102.1L297.0 102.1L297.7 102.1L298.5 102.1L299.2 102.1L299.9 102.0" stroke="#2563eb" stroke-width="2"/>
<text x="60" y="16" fill="#2563eb" stroke="none">Idle: the inductor moves the node, gently</text>
<path d="M201 222H272"/><text x="236" y="238" text-anchor="middle" fill="currentColor" stroke="none">50 ns</text>
<path d="M350 198.0H590" opacity="0.25"/>
<path d="M350 150.0H590" opacity="0.25"/>
<path d="M350 102.0H590" opacity="0.25"/>
<path d="M350.1 198.2L350.8 198.2L351.5 198.2L352.2 198.2L353.0 198.2L353.7 198.2L354.4 198.2L355.1 198.2L355.8 198.2L356.5 198.2L357.2 198.2L357.9 198.2L358.6 198.2L359.3 198.2L360.0 198.2L360.7 198.2L361.4 198.2L362.1 198.2L362.8 198.2L363.5 198.2L364.2 198.2L365.0 198.2L365.7 198.2L366.4 198.2L367.1 198.2L367.8 198.2L368.5 198.2L369.2 198.2L369.9 198.2L370.6 198.2L371.3 198.2L372.0 198.2L372.7 198.2L373.4 198.2L374.1 198.2L374.8 198.2L375.5 198.2L376.2 198.2L377.0 198.2L377.6 198.2L378.2 198.2L378.2 198.2L378.3 198.2L378.3 198.2L378.3 198.2L378.3 198.2L378.4 198.2L378.4 198.3L378.5 198.3L378.5 198.3L378.7 198.4L378.8 198.5L379.2 198.7L379.5 198.9L379.8 199.0L380.1 199.0L380.5 199.1L380.9 199.1L381.5 199.3L382.2 199.5L382.9 199.6L383.6 199.8L384.3 199.9L384.8 200.0L385.3 200.0L385.4 200.0L385.5 200.0L385.8 199.9L386.3 199.6L387.0 199.3L387.7 199.1L388.4 198.9L389.1 198.6L389.8 198.3L390.5 198.0L391.2 197.7L391.9 197.4L392.6 197.2L393.3 197.1L394.0 197.0L394.7 197.1L395.4 197.2L396.1 197.3L396.8 197.5L397.5 197.8L398.2 198.0L398.9 198.3L399.7 198.5L400.4 198.7L401.1 198.8L401.8 198.9L402.5 198.9L403.2 198.9L403.9 198.8L404.6 198.6L405.3 198.5L406.0 198.3L406.7 198.1L407.4 197.9L408.1 197.8L408.8 197.6L409.5 197.6L410.2 197.6L410.9 197.6L411.7 197.6L412.4 197.8L413.1 197.9L413.8 198.0L414.5 198.2L415.2 198.4L415.9 198.5L416.6 198.7L417.3 198.8L418.0 198.9L418.7 198.9L419.4 198.9L420.1 198.9L420.8 198.8L421.5 198.8L422.2 198.7L422.9 198.6L423.7 198.5L424.4 198.4L425.1 198.4L425.8 198.3L426.5 198.3L427.2 198.3L427.9 198.3L428.6 198.4L429.3 198.5L430.0 198.5L430.7 198.6L431.4 198.7L432.1 198.8L432.8 198.8L433.5 198.9L434.1 198.9L434.7 198.9L434.8 198.9L434.9 199.0L435.1 199.1L435.4 199.2L435.7 199.2L436.3 199.3L437.0 199.2L437.7 199.0L438.4 198.9L439.1 198.7L439.8 198.6L440.5 198.5L441.1 198.4L441.8 198.3L441.8 198.3L442.0 198.2L442.3 198.1L442.6 198.0L443.0 197.9L443.5 197.9L444.2 198.1L444.9 198.2L445.6 198.4L446.3 198.6L447.0 198.8L447.7 199.0L448.4 199.2L449.1 199.3L449.8 199.3L450.6 199.4L451.3 199.3L452.0 199.3L452.7 199.2L453.4 199.0L454.1 198.9L454.8 198.7L455.5 198.6L456.2 198.4L456.9 198.3L457.6 198.2L458.3 198.2L459.0 198.2L459.7 198.3L460.4 198.3L461.1 198.2L461.8 197.8L462.6 196.8L463.3 195.4L464.0 193.9L464.7 192.6L465.4 191.4L466.1 190.4L466.8 189.6L467.5 188.9L468.2 188.2L468.9 187.7L469.6 187.2L470.3 186.7L471.0 186.3L471.7 185.9L472.4 185.6L473.1 185.3L473.8 185.0L474.6 184.7L475.3 184.5L476.0 184.3L476.7 184.1L477.4 183.9L478.1 183.7L478.8 183.6L479.5 183.5L480.2 183.3L480.9 183.2L481.6 183.1L482.3 183.0L483.0 182.9L483.7 182.9L484.4 182.8L485.1 182.7L485.8 182.7L486.6 182.6L487.3 182.6L488.0 182.5L488.7 182.5L489.4 182.4L490.1 182.4L490.8 182.4L491.5 182.3L492.2 182.3L492.9 182.3L493.6 182.3L494.3 182.2L495.0 182.2L495.7 182.2L496.4 182.2L497.1 182.2L497.8 182.1L498.6 182.1L499.1 181.5L499.5 178.4L499.9 171.0L500.3 156.0L500.7 131.9L501.4 78.8L501.8 56.0L502.3 47.8L502.9 50.6L503.5 54.1L504.1 52.3L504.8 47.3L505.6 49.6L506.0 59.8L506.3 70.1L506.7 77.4L507.1 80.2L507.7 80.4L508.0 80.2L508.3 81.2L508.5 82.5L508.8 85.3L509.1 88.8L509.7 95.1L510.4 101.2L511.1 106.5L511.8 111.4L512.6 115.3L513.3 118.1L514.0 119.6L514.7 120.1L515.4 119.6L516.1 118.2L516.8 115.8L517.5 112.4L518.2 108.4L518.9 103.8L519.6 99.0L520.3 94.4L521.0 90.6L521.7 87.8L522.4 86.2L523.1 85.9L523.8 86.9L524.6 89.2L525.3 92.4L526.0 96.2L526.7 100.3L527.4 104.3L528.1 107.8L528.8 110.6L529.5 112.6L530.2 113.9L530.9 114.4L531.6 114.1L532.3 113.1L533.0 111.4L533.7 109.1L534.4 106.3L535.1 103.2L535.8 100.1L536.6 97.2L537.3 94.8L538.0 93.0L538.7 91.9L539.4 91.6L540.1 92.2L540.8 93.6L541.5 95.6L542.2 98.1L542.9 100.7L543.6 103.3L544.3 105.7L545.0 107.7L545.7 109.2L546.4 110.1L547.1 110.4L547.8 110.2L548.6 109.5L549.3 108.3L550.0 106.7L550.7 104.8L551.4 102.8L552.1 100.7L552.8 98.9L553.5 97.3L554.2 96.2L554.9 95.5L555.6 95.3L556.3 95.7L557.0 96.6L557.7 97.9L558.4 99.4L559.1 101.1L559.8 102.9L560.6 104.5L561.3 105.8L562.0 106.9L562.7 107.5L563.4 107.7L564.1 107.6L564.8 107.1L565.5 106.3L566.2 105.2L566.9 103.9L567.6 102.5L568.3 101.2L569.0 100.0L569.7 99.0L570.4 98.2L571.1 97.8L571.8 97.7L572.6 97.9L573.3 98.5L574.0 99.4L574.7 100.4L575.4 101.5L576.1 102.6L576.8 103.7L577.5 104.6L578.2 105.3L578.9 105.8L579.6 105.9L580.3 105.8L581.0 105.5L581.7 104.9L582.4 104.2L583.1 103.3L583.8 102.4L584.6 101.5L585.3 100.7L586.0 100.1L586.7 99.6L587.4 99.3L588.1 99.2L588.8 99.4L589.5 99.8" stroke="#dc2626" stroke-width="2"/>
<text x="350" y="16" fill="#dc2626" stroke="none">5 A out: the upper MOSFET forces it</text>
<path d="M491 222H562"/><text x="526" y="238" text-anchor="middle" fill="currentColor" stroke="none">50 ns</text>
</svg>
{{< /circuit >}}

At idle, the inductor's ripple current carries the node across during the dead time, and nothing is forced. At 5 A, the current flows the wrong way for that. The upper MOSFET must drag the node up, against a diode that is still conducting.

The overshoot has a cause that is easy to miss:

| Changed, at 5 A | Peak across a MOSFET |
|-----------------|------|
| As designed, TO-220 parts, 15 nH of board wiring | 216 V, at breakdown |
| Board wiring reduced to 5 nH | 216 V |
| Package leads reduced from 24 nH to 4 nH in total | **136 V** |
| No charge stored in the body diode | **117 V** |

*Simulated.* The ringing comes mostly from the leads of the MOSFETs themselves, and from the diode's stored charge. Shortening the board traces alone does not cure it.

**The 216 V should not be taken as a prediction.** The simple diode model stops conducting very suddenly, and real diodes are usually gentler. It is a worst case and a warning. The peak must be measured on the first board, at low voltage, before the rails are raised.

A snubber is not a free cure either. With 1,000 pF across each MOSFET, the peak hardly moved, to 214 V, and the loss at 5 A rose by a quarter.

> **Hazard:** An overshoot that reaches breakdown may do no damage at first. It adds heat in every cycle and leaves no margin for a high mains voltage. A quiet first test does not prove that the edges are safe.

### Layout Rules That Follow

1. MOSFET leads cut as short as the heatsink allows. Surface-mount packages do better, if they can be cooled.
2. A ceramic capacitor directly from the upper drain to the lower source. The reservoirs are far too distant to help.
3. The gate resistor and diode at the gate, with their return at that MOSFET's own source.
4. The switching node small. It is the noisiest copper in the amplifier.
5. The green parts next to the controller, and on its quiet side.

[PCB Design]({{< relref "pcb-design" >}}) and [Electromagnetic Compatibility]({{< relref "electromagnetic-compatibility" >}}) explain the reasons.

## The Output Filter

**47 µH and 0.33 µF** are standard values, with a corner at 40 kHz. The idle ripple current is 1.3 A from peak to peak, and 0.4 V RMS of the switching frequency remains at the loudspeaker (*calculated*).

10 Ω with 0.1 µF damps the filter. A larger capacitor would damp it better, but the resistor's heat at 20 kHz would grow quickly: 1.2 W with 0.1 µF, and 21 W with 0.47 µF.

{{< circuit caption="Calculated. The filter is designed for 8 Ω, and shows it." >}}
<svg viewBox="0 0 530 268" width="530" role="img" aria-label="Calculated response of the output filter into 4, 8 and 16 ohms" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M60 56H490" opacity="0.2"/><text x="52" y="60" text-anchor="end" fill="currentColor" stroke="none">+6 dB</text>
<path d="M60 110H490" opacity="0.45"/><text x="52" y="114" text-anchor="end" fill="currentColor" stroke="none">0 dB</text>
<path d="M60 164H490" opacity="0.2"/><text x="52" y="168" text-anchor="end" fill="currentColor" stroke="none">−6 dB</text>
<path d="M60 218H490" opacity="0.2"/><text x="52" y="222" text-anchor="end" fill="currentColor" stroke="none">−12 dB</text>
<path d="M60 40V240" opacity="0.12"/><text x="60" y="258" text-anchor="middle" fill="currentColor" stroke="none">1 kHz</text>
<path d="M275 40V240" opacity="0.12"/><text x="275" y="258" text-anchor="middle" fill="currentColor" stroke="none">10 kHz</text>
<path d="M340 40V240" opacity="0.12"/><text x="340" y="258" text-anchor="middle" fill="currentColor" stroke="none">20 kHz</text>
<path d="M490 40V240" opacity="0.12"/><text x="490" y="258" text-anchor="middle" fill="currentColor" stroke="none">100 kHz</text>
<path d="M60.0 110.7L62.7 110.7L65.4 110.8L68.1 110.8L70.7 110.8L73.4 110.8L76.1 110.8L78.8 110.8L81.5 110.8L84.2 110.8L86.9 110.8L89.6 110.9L92.2 110.9L94.9 110.9L97.6 110.9L100.3 110.9L103.0 111.0L105.7 111.0L108.4 111.0L111.1 111.0L113.8 111.1L116.4 111.1L119.1 111.1L121.8 111.1L124.5 111.2L127.2 111.2L129.9 111.2L132.6 111.3L135.2 111.3L137.9 111.4L140.6 111.4L143.3 111.5L146.0 111.5L148.7 111.6L151.4 111.6L154.1 111.7L156.8 111.7L159.4 111.8L162.1 111.9L164.8 112.0L167.5 112.0L170.2 112.1L172.9 112.2L175.6 112.3L178.2 112.4L180.9 112.5L183.6 112.6L186.3 112.8L189.0 112.9L191.7 113.0L194.4 113.1L197.1 113.3L199.8 113.5L202.4 113.6L205.1 113.8L207.8 114.0L210.5 114.2L213.2 114.4L215.9 114.6L218.6 114.8L221.2 115.0L223.9 115.3L226.6 115.6L229.3 115.8L232.0 116.1L234.7 116.4L237.4 116.8L240.1 117.1L242.8 117.5L245.4 117.8L248.1 118.2L250.8 118.6L253.5 119.1L256.2 119.5L258.9 120.0L261.6 120.5L264.2 121.0L266.9 121.6L269.6 122.2L272.3 122.8L275.0 123.4L277.7 124.1L280.4 124.7L283.1 125.5L285.8 126.2L288.4 127.0L291.1 127.8L293.8 128.6L296.5 129.5L299.2 130.4L301.9 131.3L304.6 132.3L307.2 133.3L309.9 134.4L312.6 135.5L315.3 136.6L318.0 137.8L320.7 139.0L323.4 140.2L326.1 141.5L328.8 142.8L331.4 144.2L334.1 145.6L336.8 147.0L339.5 148.5L342.2 150.0L344.9 151.6L347.6 153.2L350.2 154.9L352.9 156.6L355.6 158.3L358.3 160.1L361.0 161.9L363.7 163.7L366.4 165.6L369.1 167.6L371.8 169.5L374.4 171.6L377.1 173.6L379.8 175.7L382.5 177.9L385.2 180.0L387.9 182.3L390.6 184.5L393.2 186.8L395.9 189.2L398.6 191.6L401.3 194.0L404.0 196.4L406.7 198.9L409.4 201.5L412.1 204.0L414.8 206.6L417.4 209.3L420.1 212.0L422.8 214.7L425.5 217.5L428.2 220.3L430.9 223.1L433.6 226.0L436.2 228.9L438.9 231.8L441.6 234.8L444.3 237.8" stroke="#dc2626" stroke-width="2.2"/>
<path d="M60.0 110.3L62.7 110.3L65.4 110.3L68.1 110.3L70.7 110.3L73.4 110.3L76.1 110.3L78.8 110.3L81.5 110.3L84.2 110.3L86.9 110.3L89.6 110.3L92.2 110.3L94.9 110.3L97.6 110.3L100.3 110.3L103.0 110.3L105.7 110.3L108.4 110.3L111.1 110.3L113.8 110.3L116.4 110.3L119.1 110.3L121.8 110.3L124.5 110.3L127.2 110.3L129.9 110.3L132.6 110.3L135.2 110.2L137.9 110.2L140.6 110.2L143.3 110.2L146.0 110.2L148.7 110.2L151.4 110.2L154.1 110.2L156.8 110.2L159.4 110.2L162.1 110.2L164.8 110.2L167.5 110.2L170.2 110.2L172.9 110.2L175.6 110.2L178.2 110.2L180.9 110.2L183.6 110.2L186.3 110.2L189.0 110.2L191.7 110.1L194.4 110.1L197.1 110.1L199.8 110.1L202.4 110.1L205.1 110.1L207.8 110.1L210.5 110.1L213.2 110.1L215.9 110.1L218.6 110.0L221.2 110.0L223.9 110.0L226.6 110.0L229.3 110.0L232.0 110.0L234.7 110.0L237.4 109.9L240.1 109.9L242.8 109.9L245.4 109.9L248.1 109.9L250.8 109.9L253.5 109.8L256.2 109.8L258.9 109.8L261.6 109.8L264.2 109.8L266.9 109.7L269.6 109.7L272.3 109.7L275.0 109.7L277.7 109.7L280.4 109.6L283.1 109.6L285.8 109.6L288.4 109.6L291.1 109.6L293.8 109.6L296.5 109.6L299.2 109.6L301.9 109.6L304.6 109.6L307.2 109.6L309.9 109.7L312.6 109.7L315.3 109.7L318.0 109.8L320.7 109.9L323.4 110.0L326.1 110.1L328.8 110.3L331.4 110.5L334.1 110.7L336.8 110.9L339.5 111.2L342.2 111.5L344.9 111.9L347.6 112.3L350.2 112.8L352.9 113.4L355.6 114.0L358.3 114.7L361.0 115.5L363.7 116.4L366.4 117.4L369.1 118.5L371.8 119.7L374.4 121.0L377.1 122.5L379.8 124.1L382.5 125.8L385.2 127.7L387.9 129.7L390.6 131.9L393.2 134.2L395.9 136.6L398.6 139.2L401.3 141.9L404.0 144.8L406.7 147.8L409.4 150.9L412.1 154.2L414.8 157.5L417.4 161.0L420.1 164.5L422.8 168.1L425.5 171.9L428.2 175.7L430.9 179.5L433.6 183.4L436.2 187.4L438.9 191.4L441.6 195.5L444.3 199.6L447.0 203.7L449.7 207.8L452.4 212.0L455.1 216.2L457.8 220.4L460.4 224.6L463.1 228.9L465.8 233.1L468.5 237.4" stroke="#2563eb" stroke-width="2.2"/>
<path d="M60.0 110.1L62.7 110.1L65.4 110.1L68.1 110.1L70.7 110.1L73.4 110.1L76.1 110.1L78.8 110.1L81.5 110.1L84.2 110.1L86.9 110.1L89.6 110.1L92.2 110.0L94.9 110.0L97.6 110.0L100.3 110.0L103.0 110.0L105.7 110.0L108.4 110.0L111.1 110.0L113.8 110.0L116.4 110.0L119.1 110.0L121.8 110.0L124.5 110.0L127.2 109.9L129.9 109.9L132.6 109.9L135.2 109.9L137.9 109.9L140.6 109.9L143.3 109.9L146.0 109.8L148.7 109.8L151.4 109.8L154.1 109.8L156.8 109.8L159.4 109.7L162.1 109.7L164.8 109.7L167.5 109.7L170.2 109.6L172.9 109.6L175.6 109.6L178.2 109.5L180.9 109.5L183.6 109.5L186.3 109.4L189.0 109.4L191.7 109.3L194.4 109.3L197.1 109.2L199.8 109.2L202.4 109.1L205.1 109.1L207.8 109.0L210.5 108.9L213.2 108.8L215.9 108.8L218.6 108.7L221.2 108.6L223.9 108.5L226.6 108.4L229.3 108.3L232.0 108.2L234.7 108.1L237.4 108.0L240.1 107.8L242.8 107.7L245.4 107.5L248.1 107.4L250.8 107.2L253.5 107.1L256.2 106.9L258.9 106.7L261.6 106.5L264.2 106.2L266.9 106.0L269.6 105.8L272.3 105.5L275.0 105.2L277.7 104.9L280.4 104.6L283.1 104.3L285.8 104.0L288.4 103.6L291.1 103.2L293.8 102.8L296.5 102.4L299.2 101.9L301.9 101.4L304.6 100.9L307.2 100.3L309.9 99.8L312.6 99.1L315.3 98.5L318.0 97.8L320.7 97.1L323.4 96.3L326.1 95.5L328.8 94.7L331.4 93.8L334.1 92.9L336.8 91.9L339.5 90.9L342.2 89.8L344.9 88.8L347.6 87.6L350.2 86.5L352.9 85.3L355.6 84.1L358.3 82.9L361.0 81.7L363.7 80.6L366.4 79.6L369.1 78.6L371.8 77.8L374.4 77.2L377.1 76.9L379.8 76.8L382.5 77.1L385.2 77.8L387.9 79.0L390.6 80.7L393.2 82.9L395.9 85.7L398.6 88.9L401.3 92.6L404.0 96.7L406.7 101.2L409.4 105.9L412.1 111.0L414.8 116.2L417.4 121.5L420.1 127.0L422.8 132.5L425.5 138.1L428.2 143.6L430.9 149.2L433.6 154.8L436.2 160.3L438.9 165.8L441.6 171.3L444.3 176.7L447.0 182.1L449.7 187.4L452.4 192.7L455.1 197.9L457.8 203.1L460.4 208.2L463.1 213.3L465.8 218.4L468.5 223.4L471.2 228.3L473.9 233.3L476.6 238.1" stroke="#16a34a" stroke-width="2.2"/>
<text x="325" y="169" text-anchor="end" fill="#dc2626" stroke="none">4 Ω</text>
<text x="351" y="103" text-anchor="start" fill="#2563eb" stroke="none">8 Ω</text>
<text x="335" y="78" text-anchor="end" fill="#16a34a" stroke="none">16 Ω</text>
<text x="60" y="24" text-anchor="start" fill="currentColor" stroke="none" font-weight="bold">Level at the loudspeaker</text>
</svg>
{{< /circuit >}}

| Load | Level at 20 kHz |
|------|-----------------|
| 4 Ω | −4.3 dB |
| 8 Ω | −0.1 dB |
| 16 Ω | +2.1 dB |
| None | +3.3 dB, with a peak of 26 dB near 40 kHz |

**The amplifier must not be driven hard at high frequencies with no load.** The peak can overheat the damping resistor and overload the MOSFETs.

## What Feedback Can and Cannot Fix

The loop listens at the switching node, before the filter. It can only correct what it hears.

### Dead Time: Fixed

{{< circuit caption="Simulated, with 40 ns of dead time and a perfect inductor." >}}
<svg viewBox="0 0 530 288" width="530" role="img" aria-label="Simulated distortion against power, with and without feedback" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M70 40H490" opacity="0.25"/><text x="62" y="44" text-anchor="end" fill="currentColor" stroke="none">10%</text>
<path d="M70 84H490" opacity="0.25"/><text x="62" y="88" text-anchor="end" fill="currentColor" stroke="none">1%</text>
<path d="M70 128H490" opacity="0.25"/><text x="62" y="132" text-anchor="end" fill="currentColor" stroke="none">0.1%</text>
<path d="M70 172H490" opacity="0.25"/><text x="62" y="176" text-anchor="end" fill="currentColor" stroke="none">0.01%</text>
<path d="M70 216H490" opacity="0.25"/><text x="62" y="220" text-anchor="end" fill="currentColor" stroke="none">0.001%</text>
<path d="M70 260H490" opacity="0.25"/><text x="62" y="264" text-anchor="end" fill="currentColor" stroke="none">0.0001%</text>
<path d="M136 40V260" opacity="0.12"/><text x="136" y="278" text-anchor="middle" fill="currentColor" stroke="none">1 W</text>
<path d="M301 40V260" opacity="0.12"/><text x="301" y="278" text-anchor="middle" fill="currentColor" stroke="none">10 W</text>
<path d="M465 40V260" opacity="0.12"/><text x="465" y="278" text-anchor="middle" fill="currentColor" stroke="none">100 W</text>
<path d="M86.3 101.8L135.9 94.4L164.9 91.5L185.5 90.0L214.5 77.2L251.0 67.4L300.6 64.9L350.2 66.4L399.8 69.6L428.8 71.9L449.3 73.7L465.3 75.2L475.3 76.2L481.3 76.7" stroke="#dc2626" stroke-width="2.2"/>
<path d="M86.3 193.3L135.9 248.3L164.9 246.7L185.5 226.1L214.5 202.1L251.0 215.7L300.6 206.3L350.2 214.2L399.8 207.4L428.8 194.2L449.3 186.2L465.3 170.9L475.3 155.0L481.3 138.9" stroke="#2563eb" stroke-width="2.2"/>
<text x="314" y="53" text-anchor="start" fill="#dc2626" stroke="none">No feedback</text>
<text x="214" y="182" text-anchor="start" fill="#2563eb" stroke="none">Loop closed</text>
<text x="70" y="24" text-anchor="start" fill="currentColor" stroke="none" font-weight="bold">Distortion at 1 kHz</text>
</svg>
{{< /circuit >}}

| 1 kHz | 1 W | 10 W | 100 W |
|-------|-----|------|-------|
| No feedback | 0.6% | 2.7% | 1.6% |
| Loop closed | 0.0002% | 0.0014% | 0.011% |

An error at the switching node is reduced by about 90 dB at 1 kHz in this ideal loop, and by 41 dB at 20 kHz. Rail ripple shrinks in the same way.

### High Frequencies: Partly

| 6.6 kHz | 1 W | 10 W | 40 W | 100 W |
|---------|-----|------|------|-------|
| Loop closed | 0.004% | 0.017% | 0.030% | **0.30%** |

A self-oscillating amplifier slows down as its output nears a rail. At 100 W, the frequency falls from 390 kHz to **about 110 kHz** at each peak. Just when the loop has the most to correct, it looks least often. (6.6 kHz is used because its 3rd harmonic is still just below 20 kHz.)

### The Inductor: Not at All

An inductor's core loses a little inductance as the current rises. That happens after the feedback point, so nothing corrects it:

| Inductance lost at 5 A | 100 W, 1 kHz | 100 W, 6.6 kHz |
|------------------------|--------------|----------------|
| None | 0.011% | 0.30% |
| 5% | 0.047% | 0.45% |
| 10% | 0.093% | 0.72% |
| 20% | **0.19%** | **1.4%** |

*Simulated.* Many power inductors are sold by the current at which they lose 20 or 30%. For this amplifier, that much loss at 5 A would outweigh every other source of distortion. **The inductor is an audio part.** It should lose no more than a few percent at 5 A, and must not saturate at the current limit.

The same is true of output impedance. The loop makes the switching node stiff, but the inductor comes after it: 0.3 Ω at 1 kHz and 3.2 Ω at 10 kHz (*calculated*). The Class AB design manages 0.013 Ω at 1 kHz.

## A Check Against a Real Amplifier

Infineon published measurements of a board with the same controller, the IRAUDAMP5. It uses ±35 V rails, a 4 Ω load, and smaller MOSFETs:

| 1 kHz | This model, no noise, 8 Ω | IRAUDAMP5 before its filter | After its filter |
|-------|------------|-----------------------------|------------------|
| 1 W | 0.0002% | 0.009% | 0.01% |
| 10 W | 0.0014% | 0.003% | 0.004% |
| 100 W | 0.011% | 0.008% | 0.010% |

*Simulated*, then *published*. The board's figures include noise.

The high-power figures are close, though the two amplifiers are not the same. At 1 W they differ by about fifty times, and the reason is **noise**. The board's noise is 170 µV. One watt into 4 Ω is 2 V, and 170 µV is 0.0085% of that, nearly the whole published figure.

So this design should be expected to have about **200 µV of noise**, as the controller's datasheet states, and a reading of about 0.01% at 1 W. The model's tiny figures at low power describe distortion only, and no meter would show them.

The board also got slightly worse after its filter, as the last section predicts.

## Heat

{{< circuit caption="Simulated: heat in one channel of each reference design, with a sine wave." >}}
<svg viewBox="0 0 530 268" width="530" role="img" aria-label="Simulated heat in one channel of the three reference designs" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M70 240H470" opacity="0.22"/><text x="62" y="244" text-anchor="end" fill="currentColor" stroke="none">0 W</text>
<path d="M70 180H470" opacity="0.22"/><text x="62" y="184" text-anchor="end" fill="currentColor" stroke="none">20 W</text>
<path d="M70 120H470" opacity="0.22"/><text x="62" y="124" text-anchor="end" fill="currentColor" stroke="none">40 W</text>
<path d="M70 60H470" opacity="0.22"/><text x="62" y="64" text-anchor="end" fill="currentColor" stroke="none">60 W</text>
<text x="70" y="258" text-anchor="middle" fill="currentColor" stroke="none">0 W out</text>
<text x="270" y="258" text-anchor="middle" fill="currentColor" stroke="none">50 W out</text>
<text x="470" y="258" text-anchor="middle" fill="currentColor" stroke="none">100 W out</text>
<path d="M70.0 159.0L120.0 93.0L270.0 54.0L470.0 81.0" stroke="#dc2626" stroke-width="2.2"/>
<path d="M70.0 232.3L74.0 231.6L82.0 230.5L94.0 229.3L120.0 227.2L170.0 224.3L270.0 220.8L370.0 218.9L470.0 218.1" stroke="#2563eb" stroke-width="2.2"/>
<path d="M70.0 117.0L110.0 117.0" stroke="#16a34a" stroke-width="3.5"/>
<text x="310" y="45" text-anchor="start" fill="#dc2626" stroke="none">Class AB</text>
<text x="310" y="207" text-anchor="start" fill="#2563eb" stroke="none">Class D</text>
<text x="118" y="141" text-anchor="start" fill="#16a34a" stroke="none">Class A, 10 W</text>
<text x="70" y="24" text-anchor="start" fill="currentColor" stroke="none" font-weight="bold">Heat in one channel</text>
</svg>
{{< /circuit >}}

| Output | Switching | Conduction | Inductor copper | Controller and gates | Total | Efficiency |
|--------|-----------|------------|-----------------|----------------------|-------|------------|
| Idle | 0.1 W | — | — | 2.5 W | **2.6 W** | — |
| 12.5 W | 1.9 W | 0.2 W | 0.1 W | 2.2 W | **4.3 W** | 74% |
| 50 W | 3.4 W | 0.6 W | 0.2 W | 2.2 W | **6.4 W** | 89% |
| 100 W | 3.5 W | 1.2 W | 0.4 W | 2.2 W | **7.3 W** | 93% |

The Class AB design makes 53 W of heat at 100 W, and 27 W doing nothing. Its heatsink is 0.5 °C/W. Here **5 °C/W** is enough, a small finned extrusion instead of a large one.

Core loss in the inductor is not included, because it depends on the core. It may add a watt at idle. For comparison, Infineon's two-channel board idles at 7 W and reaches 96% at 120 W (*published*).

## The Supply Has to Take Power Back

A half bridge returns energy from the loudspeaker to the *opposite* rail. At low frequencies the rail rises. At 20 Hz and 51 W, near the worst case (*simulated*):

| Reservoir on each rail | Rail rises from 48 V to |
|------------------------|------------------------|
| 1,000 µF | **63 V** |
| 2,200 µF | 55 V |
| 4,700 µF | 51 V |
| 10,000 µF | **49.5 V** |

The Class AB supply already has 10,000 µF. It was sized to hold the rails *up*, and here it also holds them *down*. An overvoltage trip is still needed, for a day when a capacitor has aged.

Two channels on one supply can also help each other. If one channel's input is inverted, and its loudspeaker wires swapped to match, one pumps while the other draws.

## Overcurrent Sensing

The controller uses each MOSFET's on-resistance as the sensing resistor. That costs nothing, and it is not precise:

| | On-resistance | Trips at |
|---|--------------|----------|
| Cold | 60 mΩ | 22 A |
| Hot | About 110 mΩ (*assumed*) | 12 A |

With 7.5 kΩ and 2.7 kΩ on the OCSET pin, the threshold is 1.35 V. The upper MOSFET is set to match, with 5.6 kΩ and 10 kΩ.

The lowest trip point must be above normal peaks, which are 5.6 A into 8 Ω with ripple. The highest must be below the inductor's saturation current. **An inductor that saturates at 10 A would defeat this protection**, since the current then rises faster than the controller can act.

This protects the MOSFETs from the load. It does not protect the loudspeaker from a failed MOSFET, which connects a rail directly to the voice coil. The [relay and DC detector]({{< relref "protection-circuits" >}}) are still required, as in every other design here.

## Final Performance

| Test | Class D, 100 W | Class AB, 100 W |
|------|----------------|-----------------|
| Power at the start of clipping | About 125 W, at 0.06% on ±48 V | 124 W on ±47 V |
| Distortion, 100 W, 1 kHz | 0.011% | **0.002%** |
| Distortion, 100 W, high frequency | 0.30% at 6.6 kHz | **0.008%** at 20 kHz |
| Noise | About 200 µV (*published*, for the controller) | **27 µV** |
| Output impedance, 1 kHz | 0.3 Ω | **0.013 Ω** |
| Response at 20 kHz into 4 Ω | −4.3 dB | **Nearly flat** |
| Heat at idle | **2.6 W** | 27 W |
| Heat at 100 W | **7.3 W** | 53 W |

*Simulated*, except as marked.

Class AB wins every audio test except power, which is a tie. Class D wins on heat, by about ten times at idle. Both have to be judged against the need: a listener playing music at a watt or two may hear neither difference, but will certainly notice the size of the heatsink.

These results belong to **this** Class D amplifier, with its feedback taken before the filter. Designs that take it after the filter can correct the inductor and flatten the response. They are harder to stabilize, and [Class D Subsystems]({{< relref "class-d-subsystems" >}}) introduces them.

## First Power

**This circuit will not start at very low voltage.** The controller's input side draws about 8 mA, through 3.3 kΩ from each rail. It needs roughly ±31 V to wake, and up to ±41 V with an unlucky part (*calculated*). Raising the voltage slowly from zero shows nothing at all, and then everything at once.

For the first tests, 2.2 kΩ is fitted in those two places, and the amplifier runs from a bench supply at ±30 V with a current limit.

1. **The controller alone, no MOSFETs.** HO and LO should alternate, with a gap between them.
2. **MOSFETs fitted, ±30 V, 8 Ω dummy load, no signal.** The supply current should be a few tens of milliamps. Much more suggests shoot-through.
3. **The switching node**, with the probe's short ground spring, not its long clip lead. The clip lead adds ringing that is not there.
4. **The overshoot**, as the signal and then the voltage are raised.
5. **The 3.3 kΩ resistors go back** before the full rails are applied.

> **Hazard:** The upper gate drive sits on the switching node. An oscilloscope's ground clip must never be connected there. It is a short circuit through the instrument to mains earth.

| At idle, full rails | *Simulated* or *calculated* |
|---------------------|-----------|
| Switching frequency | About 390 kHz |
| Node, average | Within about 20 mV of ground |
| 400 kHz residue at the output | 0.4 V RMS |
| Heat | 2.6 W, and core loss |

That residue is far above the noise and distortion being measured. An audio interface or analyzer may give wrong readings unless a steep low-pass filter comes first. [Performance Characterization]({{< relref "performance-characterization" >}}) describes the filter.

## What Would Change the Design?

- **4 Ω loudspeakers** — a filter of about 22 µH and 0.68 µF, and a higher current limit.
- **Lower distortion at high frequencies** — higher rails, so that the frequency does not fall so far at 100 W; or feedback from after the filter.
- **No pumping** — a full bridge, with four MOSFETs and neither loudspeaker terminal grounded.
- **Less to go wrong** — an integrated amplifier such as the TPA3255, with the MOSFETs, drivers, and loop in one package.

**Supply of parts deserves a check before anything is ordered.** In December 2026, Infineon listed the IRS2092S as active and preferred, but several distributors showed no stock and long delays. No drop-in replacement was found.

## Failure Modes

> **Hazard:** These checks are made with the power on. A MOSFET's metal tab is connected to its drain, so one tab sits at the positive rail and the other is the switching node.

| Symptom | Likely cause, and why | What to measure |
|---------|-----------------------|-----------------|
| Hot at idle | Shoot-through: gate diode missing or reversed, or dead time too short | Supply current; both gates together |
| Hot only when loud | Diode recovery and ringing, or an inductor that saturates | The switching node; inductor current |
| Does not start | Input-side supply too low | The 7 V on each side of the controller |
| Starts, stops, and starts again | Overcurrent trip, and automatic reset | The CSD pin |
| Trips only when warm | On-resistance rises with heat, so the limit falls | Case temperature at the trip |
| Trips on loud, deep bass | Rails pumped up to the overvoltage limit | Both rails at 20 Hz |
| Distortion rises with level, even at 1 kHz | The inductor loses inductance | Distortion before and after the filter |
| Whistle between two channels | Two free-running frequencies, a few kHz apart | Both frequencies; their supply wiring |

A symptom suggests where to measure. It is not a diagnosis.

*Continues in [The Engineering Trade-offs]({{< relref "the-engineering-trade-offs" >}}) and [Bring-Up and Troubleshooting]({{< relref "bring-up-and-troubleshooting" >}}).*

## Sources

- Infineon, [IRS2092 datasheet](https://www.infineon.com/assets/row/public/documents/24/49/infineon-irs2092spbf-datasheet-en.pdf), and Jun Honda, Xiao-chang Cheng, and Wenduo Liu, [*IRS2092(S) Functional Description*](https://www.infineon.com/dgdl/an-1138.pdf), application note AN-1138: loop parts, dead time, and current sensing
- Infineon, [*IRAUDAMP5* reference design manual](https://www.infineon.com/assets/row/public/documents/24/44/infineon-class-d-audio-reference-design-iraudamp5-2x120w-featuring-irs2092s-and-irf6645-usermanual-en.pdf): measured results
- Infineon datasheets: [IRFB5620](https://www.infineon.com/dgdl/irfb5620pbf.pdf), [IRFB5615](https://www.infineon.com/dgdl/irfb5615pbf.pdf), and the [IRFB4019 product page](https://www.infineon.com/part/IRFB4019). Status from Infineon's product pages, December 2026
- [ngspice](https://ngspice.sourceforge.io/), version 47. The MOSFET model is this book's own, fitted to the datasheet figures

---
title: "Measuring Amplifier Performance"
weight: 70
---
{{< katex >}}{{< /katex >}}

# Measuring Amplifier Performance

"It sounds fine" is a useful observation, but it cannot be compared with last month, with the other channel, or with a service manual. A measurement can, provided it says how it was made.

"0.01% distortion" is not yet a result. At what power? Into what load? At which frequency, and over what bandwidth? **A number without its conditions is only half a measurement.**

This chapter covers what each common test means, how it is made, and how it can mislead. Unless marked *published*, values are calculated and the graphs are synthesized illustrations. Nothing here has been measured on the three amplifiers yet. The script is in `tools/measurement/`.

## Before Any Measurement

These tests assume an amplifier that already works. A repaired one goes through [Bring-Up and Troubleshooting]({{< relref "bring-up-and-troubleshooting" >}}) first. The equipment is described in [The Amplifier Workbench]({{< relref "the-amplifier-workbench" >}}).

{{< graphviz >}}
digraph {
  rankdir=LR
  node [shape=box, style=rounded, fontname="Helvetica", fontsize=12]
  edge [fontname="Helvetica", fontsize=11]
  gen [label="Signal source"]
  amp [label="Amplifier"]
  load [label="Dummy load"]
  att [label="Attenuator"]
  ana [label="Audio interface\nand computer"]
  scope [label="Oscilloscope\nand meter"]
  gen -> amp -> load
  load -> att -> ana
  load -> scope
}
{{< /graphviz >}}

> **Hazard:** Use a dummy load, never a loudspeaker, for power, clipping, and square-wave tests. A dummy load gets hot enough to burn, so place it on a surface that will not. Before connecting any grounded instrument, confirm that the output's return terminal really is ground. In a bridged amplifier it is not.

**Test the test setup.** Connect the source directly to the interface, with no amplifier, and measure that first. This loopback result is the floor. An amplifier with 0.008% distortion cannot be checked with equipment that has 0.01% of its own.

**Keep the oscilloscope connected.** A distortion reading cannot say whether the amplifier is clipping, oscillating, or humming. The waveform usually can.

## Power

Power is not measured directly. Voltage is measured across a known resistance:

$$P = \frac{V_{RMS}^2}{R}$$

For the running example, 28.28 V RMS across 8 Ω is 100 W.

The method is to apply 1 kHz, raise the level until the waveform just begins to flatten, reduce it slightly, and read the voltage. "Just begins" is a matter of opinion, so results are usually tied to a distortion figure, such as the power at 1% THD.

Small errors matter because voltage is squared, and resistance counts directly:

- A load that is really 7.8 Ω turns "100 W" into 102.6 W.
- Many multimeters read AC accurately only near mains frequency. Check the meter's rated bandwidth before trusting it at 1 kHz, and especially at 20 kHz.

**What changes the answer:**

| Condition | Why it matters |
|-----------|----------------|
| One channel or both | A shared supply sags further with both running |
| Continuous or brief | Reservoir capacitors can support a short burst above the continuous rating |
| Mains voltage | Unregulated rails follow it |
| Load | Lower resistance draws more current and more sag |
| Frequency range | Full power at 1 kHz does not promise full power at 20 kHz |

The Onkyo shows the second and fourth clearly. It is rated at 80 W into 8 Ω continuously, but 170 W into 4 Ω and 224 W into 2 Ω as *dynamic* power (*published*). Those are different tests, not a contradiction.

**Large differences in watts can be small in decibels.** From 80 W to 100 W is 0.97 dB. From 80 W to 200 W is 4 dB.

> **Hazard:** Continuous full-power testing puts more stress on an amplifier than music does. Keep the first tests short, watch the heatsink temperature and mains current, and let it cool between them. Never leave it unattended.

## Distortion

### THD and THD+N

Apply a pure tone and see what comes out in addition.

- **THD** adds up the harmonics only.
- **THD+N** removes the test tone and measures *everything* that remains: harmonics, hum, and noise.

They often differ, and at low power noise usually dominates THD+N. If the Onkyo had 0.008% THD at every level and the 113 µV of noise implied by its rating:

| Output power | THD | THD+N |
|--------------|-----|-------|
| 80 W | 0.008% | 0.008% |
| 1 W | 0.008% | 0.009% |
| 10 mW | 0.008% | 0.041% |

So a THD+N curve that rises toward low power is often showing noise, not distortion.

**Bandwidth is part of the result.** A 10 kHz tone has harmonics at 20, 30, and 40 kHz. Measured only up to 20 kHz, nearly all of them vanish from the result, and the amplifier looks better than it is.

### Reading a Spectrum

An **FFT** splits the output into its separate frequencies. It is the most informative of the common tests, because it shows *what kind* of error is present.

{{< circuit caption="Synthesized spectrum of a 1 kHz test. Harmonics total 0.009% and noise adds to give 0.020% THD+N." >}}
<svg viewBox="0 0 620 305" width="620" role="img" aria-label="Synthesized spectrum: a 1 kilohertz tone, harmonics, and hum lines standing above a noise floor that is lower than the total noise" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M60 40V278M181 40V278M354 40V278M528 40V278M580 40V278M60 40H580M60 74H580M60 108H580M60 142H580M60 176H580M60 210H580M60 244H580M60 278H580" stroke-width="0.6" opacity="0.3"/>
<path d="M60 167.5H580" stroke="#dc2626" stroke-dasharray="5 4"/>
<path d="M62 234.7L67 234.2L72 239.9L77 243.9L81 242.7L85 238.6L89 232.3L92 235.1L96 243.0L99 241.5L102 237.7L106 235.6L108 229.9L111 227.2L114 231.4L117 238.4L119 237.9L122 232.7L124 229.4L126 230.7L129 233.3L131 234.6L133 234.6L135 233.2L137 232.5L139 218.7L141 201.6L143 196.2L145 202.2L146 222.0L148 237.4L150 238.1L151 236.1L153 229.7L155 228.2L156 232.6L158 234.2L159 232.1L161 236.1L162 240.9L164 236.1L165 231.2L166 230.9L168 233.8L169 232.5L170 232.4L171 235.0L173 237.1L174 236.5L175 233.5L176 231.7L177 229.8L179 234.4L180 236.9L181 236.9L182 238.8L183 235.4L184 231.4L185 232.4L186 236.6L187 239.6L188 238.6L189 232.4L190 236.9L191 241.0L192 232.8L193 210.2L194 194.1L195 189.5L196 196.0L197 214.2L198 232.9L199 234.2L200 236.7L201 237.2L202 234.5L203 231.8L204 230.1L205 231.5L206 234.1L207 233.0L208 231.9L209 231.5L210 233.1L211 237.3L212 236.4L213 234.8L214 234.9L215 239.2L216 237.4L217 239.7L218 233.4L219 233.3L220 230.7L221 230.4L222 229.4L223 232.9L224 225.8L225 209.5L226 216.1L227 229.3L228 228.9L229 233.8L230 231.6L231 234.7L232 230.6L233 232.1L234 230.3L235 231.1L236 232.7L237 231.0L238 236.0L239 228.5L240 229.0L241 233.2L242 235.3L243 234.4L244 235.8L245 232.2L246 233.3L247 230.0L248 231.2L249 233.6L250 232.6L251 234.1L252 234.5L253 233.6L254 231.2L255 230.1L256 227.8L257 228.2L258 235.4L259 228.6L260 233.7L261 233.7L262 233.8L263 238.0L264 237.9L265 232.6L266 233.1L267 233.3L268 230.8L269 234.4L270 236.4L271 234.6L272 232.8L273 234.3L274 233.7L275 232.8L276 233.7L277 233.2L278 229.9L279 233.6L280 230.2L281 235.9L282 232.2L283 231.3L284 231.5L285 233.7L286 236.5L287 233.6L288 236.2L289 231.0L290 231.8L291 232.3L292 234.4L293 233.5L294 234.4L295 228.4L296 231.1L297 227.3L298 231.1L299 229.0L300 231.5L301 235.4L302 230.6L303 227.7L304 224.7L305 232.3L306 228.8L307 230.3L308 233.8L309 230.3L310 228.2L311 234.1L312 236.0L313 233.9L314 232.0L315 233.5L316 231.7L317 227.6L318 232.2L319 227.7L320 229.5L321 229.9L322 234.5L323 231.8L324 235.7L325 228.1L326 230.0L327 226.6L328 232.3L329 234.5L330 231.1L331 230.1L332 230.7L333 234.2L334 229.8L335 230.5L336 232.5L337 228.1L338 232.5L339 231.8L340 230.5L341 236.8L342 230.2L343 227.9L344 231.6L345 227.1L346 230.5L347 229.3L348 229.3L349 229.5L350 231.1L351 228.6L352 231.3L353 208.4L354 42.5L355 40.6L356 205.1L357 231.6L358 230.8L359 226.4L360 227.2L361 227.5L362 231.1L363 228.9L364 227.0L365 228.7L366 230.7L367 232.2L368 231.5L369 233.7L370 230.9L371 227.2L372 228.3L373 229.9L374 231.8L375 229.3L376 230.8L377 231.4L378 231.9L379 231.2L380 231.4L381 229.8L382 230.7L383 232.0L384 233.2L385 232.0L386 229.5L387 230.5L388 231.1L389 227.0L390 227.3L391 229.6L392 227.3L393 228.9L394 228.1L395 233.4L396 233.9L397 228.1L398 230.1L399 225.0L400 231.0L401 228.8L402 231.7L403 229.3L404 231.2L405 229.1L406 229.6L407 193.5L408 232.6L409 227.3L410 226.7L411 232.4L412 225.6L413 230.0L414 231.1L415 228.5L416 227.4L417 230.9L418 230.3L419 228.1L420 228.6L421 228.3L422 230.2L423 227.2L424 227.9L425 229.7L426 225.8L427 230.7L428 231.3L429 228.1L430 227.6L431 227.6L432 228.0L433 231.6L434 229.4L435 227.2L436 230.3L437 179.7L438 226.9L439 225.3L440 228.7L441 228.4L442 227.0L443 231.4L444 226.2L445 228.6L446 229.5L447 228.0L448 229.4L449 230.2L450 229.1L451 227.5L452 230.6L453 229.4L454 226.8L455 229.9L456 230.2L457 225.0L458 228.7L459 228.5L460 232.4L461 227.9L462 227.6L463 228.2L464 229.9L465 225.3L466 229.2L467 227.8L468 226.5L469 227.7L470 229.1L471 229.2L472 227.9L473 228.7L474 229.2L475 228.0L476 196.9L477 229.1L478 226.6L479 227.9L480 228.6L481 226.8L482 227.4L483 229.4L484 227.3L485 228.9L486 229.6L487 228.3L488 228.3L489 226.9L490 227.2L491 225.1L492 226.2L493 226.3L494 223.2L495 227.9L496 228.1L497 228.0L498 228.2L499 227.3L500 223.2L501 208.8L502 227.2L503 228.4L504 229.0L505 229.3L506 228.7L507 227.3L508 225.3L509 228.4L510 228.3L511 228.5L512 225.6L513 228.3L514 224.7L515 226.8L516 228.0L517 228.7L518 226.9L519 228.8L520 224.8L521 228.8L522 228.4L523 228.4L524 228.6L525 225.4L526 226.8L527 228.3L528 224.1L529 226.5L530 226.8L531 226.6L532 226.5L533 228.2L534 228.1L535 227.6L536 227.1L537 228.0L538 226.3L539 228.0L540 226.2L541 225.8L542 225.8L543 228.0L544 229.1L545 226.1L546 227.9L547 225.7L548 226.7L549 228.1L550 226.8L551 227.9L552 228.5L553 224.4L554 225.1L555 228.7L556 227.5L557 224.8L558 226.4L559 226.8L560 227.1L561 225.8L562 225.4L563 229.5L564 226.6L565 227.0L566 227.1L567 227.6L568 225.2L569 225.4L570 227.6L571 225.4L572 228.2L573 227.5L574 226.0L575 227.3L576 227.2L577 226.4L578 226.8L579 225.5L580 229.5" stroke="#2563eb" stroke-width="1.4"/>
<text x="52" y="44" text-anchor="end" fill="currentColor" stroke="none">0 dB</text>
<text x="52" y="78" text-anchor="end" fill="currentColor" stroke="none">−20 dB</text>
<text x="52" y="112" text-anchor="end" fill="currentColor" stroke="none">−40 dB</text>
<text x="52" y="146" text-anchor="end" fill="currentColor" stroke="none">−60 dB</text>
<text x="52" y="180" text-anchor="end" fill="currentColor" stroke="none">−80 dB</text>
<text x="52" y="214" text-anchor="end" fill="currentColor" stroke="none">−100 dB</text>
<text x="52" y="248" text-anchor="end" fill="currentColor" stroke="none">−120 dB</text>
<text x="52" y="282" text-anchor="end" fill="currentColor" stroke="none">−140 dB</text>
<text x="60" y="296" text-anchor="middle" fill="currentColor" stroke="none">20 Hz</text>
<text x="181" y="296" text-anchor="middle" fill="currentColor" stroke="none">100 Hz</text>
<text x="354" y="296" text-anchor="middle" fill="currentColor" stroke="none">1 kHz</text>
<text x="528" y="296" text-anchor="middle" fill="currentColor" stroke="none">10 kHz</text>
<text x="346" y="56" text-anchor="end" fill="currentColor" stroke="none">Test tone</text>
<text x="198" y="157" text-anchor="middle" fill="currentColor" stroke="none">Mains hum</text>
<text x="453" y="157" text-anchor="middle" fill="currentColor" stroke="none">Harmonics</text>
<text x="66" y="162" text-anchor="start" fill="#dc2626" stroke="none">Total noise</text>
</svg>
{{< /circuit >}}

| Feature | Likely meaning |
|---------|----------------|
| Line at the mains frequency, 50 or 60 Hz | Magnetic pickup from the transformer, or a ground loop |
| Lines at twice the mains frequency and its multiples | Supply ripple, or charging current in the ground wiring |
| Strong 2nd harmonic | A lopsided curve |
| Strong 3rd harmonic | A symmetrical curve, or approaching clipping |
| Many odd harmonics that fade slowly | Crossover distortion, or clipping |

**The common trap is the noise floor.** In the figure, the total noise is 75 dB below the tone, but the floor is drawn at around −110 dB. Both are right. The analysis divides the noise among thousands of narrow bins, so each holds only a little. Using a longer analysis lowers the floor again, with no change to the amplifier. Total noise has to be added up over the bandwidth, not read from the graph.

### Intermodulation

Music contains many tones at once. A curved amplifier makes them interact, creating sums and differences that are not harmonics of either.

Two common tests:

- **60 Hz and 7 kHz**, with the low tone four times larger. It shows whether a large bass signal disturbs the treble.
- **19 kHz and 20 kHz**, at equal levels. The difference falls at 1 kHz, and other products at 18 and 21 kHz.

The second is especially useful with an ordinary audio interface. It exercises the amplifier at the top of the band, where loop gain is lowest, yet important products still land where the interface can see them.

## Frequency Response

Keep the input constant, step through the frequencies, and record the output in decibels relative to 1 kHz. It is normally done at low power, about 1 W.

A result needs its limits stated. "20 Hz to 20 kHz" says little without "±0.5 dB". The Onkyo's *published* response is 2 Hz to 50 kHz, +0/−1 dB, which is complete.

Tone, loudness, and filter controls must be off or bypassed. The audio interface has a response of its own, which the loopback test reveals.

### Square Waves

A square wave tests many frequencies at once, and its shape shows problems at a glance.

{{< circuit caption="Idealized square-wave shapes. Real outputs often combine them." >}}
<svg viewBox="0 0 610 172" width="610" role="img" aria-label="Four square-wave shapes: ideal, sloping tops from bass loss, rounded corners from treble loss, and ringing" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M20 80H140" stroke-width="0.7" opacity="0.4"/>
<path d="M20.0 42.0L20.7 42.0L21.3 42.0L22.0 42.0L22.7 42.0L23.3 42.0L24.0 42.0L24.7 42.0L25.3 42.0L26.0 42.0L26.7 42.0L27.3 42.0L28.0 42.0L28.7 42.0L29.3 42.0L30.0 42.0L30.7 42.0L31.3 42.0L32.0 42.0L32.7 42.0L33.3 42.0L34.0 42.0L34.7 42.0L35.3 42.0L36.0 42.0L36.7 42.0L37.3 42.0L38.0 42.0L38.7 42.0L39.3 42.0L40.0 42.0L40.7 42.0L41.3 42.0L42.0 42.0L42.7 42.0L43.3 42.0L44.0 42.0L44.7 42.0L45.3 42.0L46.0 42.0L46.7 42.0L47.3 42.0L48.0 42.0L48.7 42.0L49.3 42.0L50.0 42.0L50.7 42.0L51.3 42.0L52.0 42.0L52.7 42.0L53.3 42.0L54.0 42.0L54.7 42.0L55.3 42.0L56.0 42.0L56.7 42.0L57.3 42.0L58.0 42.0L58.7 42.0L59.3 42.0L60.0 42.0L60.0 118.0L60.7 118.0L61.3 118.0L62.0 118.0L62.7 118.0L63.3 118.0L64.0 118.0L64.7 118.0L65.3 118.0L66.0 118.0L66.7 118.0L67.3 118.0L68.0 118.0L68.7 118.0L69.3 118.0L70.0 118.0L70.7 118.0L71.3 118.0L72.0 118.0L72.7 118.0L73.3 118.0L74.0 118.0L74.7 118.0L75.3 118.0L76.0 118.0L76.7 118.0L77.3 118.0L78.0 118.0L78.7 118.0L79.3 118.0L80.0 118.0L80.7 118.0L81.3 118.0L82.0 118.0L82.7 118.0L83.3 118.0L84.0 118.0L84.7 118.0L85.3 118.0L86.0 118.0L86.7 118.0L87.3 118.0L88.0 118.0L88.7 118.0L89.3 118.0L90.0 118.0L90.7 118.0L91.3 118.0L92.0 118.0L92.7 118.0L93.3 118.0L94.0 118.0L94.7 118.0L95.3 118.0L96.0 118.0L96.7 118.0L97.3 118.0L98.0 118.0L98.7 118.0L99.3 118.0L100.0 118.0L100.0 42.0L100.7 42.0L101.3 42.0L102.0 42.0L102.7 42.0L103.3 42.0L104.0 42.0L104.7 42.0L105.3 42.0L106.0 42.0L106.7 42.0L107.3 42.0L108.0 42.0L108.7 42.0L109.3 42.0L110.0 42.0L110.7 42.0L111.3 42.0L112.0 42.0L112.7 42.0L113.3 42.0L114.0 42.0L114.7 42.0L115.3 42.0L116.0 42.0L116.7 42.0L117.3 42.0L118.0 42.0L118.7 42.0L119.3 42.0L120.0 42.0L120.7 42.0L121.3 42.0L122.0 42.0L122.7 42.0L123.3 42.0L124.0 42.0L124.7 42.0L125.3 42.0L126.0 42.0L126.7 42.0L127.3 42.0L128.0 42.0L128.7 42.0L129.3 42.0L130.0 42.0L130.7 42.0L131.3 42.0L132.0 42.0L132.7 42.0L133.3 42.0L134.0 42.0L134.7 42.0L135.3 42.0L136.0 42.0L136.7 42.0L137.3 42.0L138.0 42.0L138.7 42.0L139.3 42.0L140.0 42.0" stroke="#2563eb" stroke-width="2"/>
<text x="80" y="160" text-anchor="middle" fill="currentColor" stroke="none">Ideal</text>
<path d="M170 80H290" stroke-width="0.7" opacity="0.4"/>
<path d="M170.0 28.7L170.7 29.7L171.3 30.7L172.0 31.7L172.7 32.6L173.3 33.6L174.0 34.5L174.7 35.4L175.3 36.3L176.0 37.2L176.7 38.0L177.3 38.8L178.0 39.6L178.7 40.4L179.3 41.2L180.0 42.0L180.7 42.7L181.3 43.5L182.0 44.2L182.7 44.9L183.3 45.6L184.0 46.3L184.7 47.0L185.3 47.6L186.0 48.3L186.7 48.9L187.3 49.5L188.0 50.1L188.7 50.7L189.3 51.3L190.0 51.8L190.7 52.4L191.3 52.9L192.0 53.5L192.7 54.0L193.3 54.5L194.0 55.0L194.7 55.5L195.3 56.0L196.0 56.5L196.7 56.9L197.3 57.4L198.0 57.9L198.7 58.3L199.3 58.7L200.0 59.1L200.7 59.6L201.3 60.0L202.0 60.4L202.7 60.7L203.3 61.1L204.0 61.5L204.7 61.9L205.3 62.2L206.0 62.6L206.7 62.9L207.3 63.3L208.0 63.6L208.7 63.9L209.3 64.2L210.0 64.5L210.0 131.3L210.7 130.3L211.3 129.3L212.0 128.3L212.7 127.4L213.3 126.4L214.0 125.5L214.7 124.6L215.3 123.7L216.0 122.8L216.7 122.0L217.3 121.2L218.0 120.4L218.7 119.6L219.3 118.8L220.0 118.0L220.7 117.3L221.3 116.5L222.0 115.8L222.7 115.1L223.3 114.4L224.0 113.7L224.7 113.0L225.3 112.4L226.0 111.7L226.7 111.1L227.3 110.5L228.0 109.9L228.7 109.3L229.3 108.7L230.0 108.2L230.7 107.6L231.3 107.1L232.0 106.5L232.7 106.0L233.3 105.5L234.0 105.0L234.7 104.5L235.3 104.0L236.0 103.5L236.7 103.1L237.3 102.6L238.0 102.1L238.7 101.7L239.3 101.3L240.0 100.9L240.7 100.4L241.3 100.0L242.0 99.6L242.7 99.3L243.3 98.9L244.0 98.5L244.7 98.1L245.3 97.8L246.0 97.4L246.7 97.1L247.3 96.7L248.0 96.4L248.7 96.1L249.3 95.8L250.0 95.5L250.0 28.7L250.7 29.7L251.3 30.7L252.0 31.7L252.7 32.6L253.3 33.6L254.0 34.5L254.7 35.4L255.3 36.3L256.0 37.2L256.7 38.0L257.3 38.8L258.0 39.6L258.7 40.4L259.3 41.2L260.0 42.0L260.7 42.7L261.3 43.5L262.0 44.2L262.7 44.9L263.3 45.6L264.0 46.3L264.7 47.0L265.3 47.6L266.0 48.3L266.7 48.9L267.3 49.5L268.0 50.1L268.7 50.7L269.3 51.3L270.0 51.8L270.7 52.4L271.3 52.9L272.0 53.5L272.7 54.0L273.3 54.5L274.0 55.0L274.7 55.5L275.3 56.0L276.0 56.5L276.7 56.9L277.3 57.4L278.0 57.9L278.7 58.3L279.3 58.7L280.0 59.1L280.7 59.6L281.3 60.0L282.0 60.4L282.7 60.7L283.3 61.1L284.0 61.5L284.7 61.9L285.3 62.2L286.0 62.6L286.7 62.9L287.3 63.3L288.0 63.6L288.7 63.9L289.3 64.2L290.0 64.5" stroke="#2563eb" stroke-width="2"/>
<text x="230" y="160" text-anchor="middle" fill="currentColor" stroke="none">Bass loss</text>
<path d="M320 80H440" stroke-width="0.7" opacity="0.4"/>
<path d="M320.0 118.0L320.7 107.4L321.3 98.3L322.0 90.5L322.7 83.7L323.3 77.9L324.0 72.9L324.7 68.6L325.3 64.9L326.0 61.7L326.7 59.0L327.3 56.6L328.0 54.6L328.7 52.8L329.3 51.3L330.0 50.0L330.7 48.9L331.3 47.9L332.0 47.1L332.7 46.4L333.3 45.8L334.0 45.3L334.7 44.8L335.3 44.4L336.0 44.1L336.7 43.8L337.3 43.5L338.0 43.3L338.7 43.1L339.3 43.0L340.0 42.8L340.7 42.7L341.3 42.6L342.0 42.5L342.7 42.5L343.3 42.4L344.0 42.3L344.7 42.3L345.3 42.3L346.0 42.2L346.7 42.2L347.3 42.2L348.0 42.1L348.7 42.1L349.3 42.1L350.0 42.1L350.7 42.1L351.3 42.1L352.0 42.1L352.7 42.0L353.3 42.0L354.0 42.0L354.7 42.0L355.3 42.0L356.0 42.0L356.7 42.0L357.3 42.0L358.0 42.0L358.7 42.0L359.3 42.0L360.0 42.0L360.0 42.0L360.7 52.6L361.3 61.7L362.0 69.5L362.7 76.3L363.3 82.1L364.0 87.1L364.7 91.4L365.3 95.1L366.0 98.3L366.7 101.0L367.3 103.4L368.0 105.4L368.7 107.2L369.3 108.7L370.0 110.0L370.7 111.1L371.3 112.1L372.0 112.9L372.7 113.6L373.3 114.2L374.0 114.7L374.7 115.2L375.3 115.6L376.0 115.9L376.7 116.2L377.3 116.5L378.0 116.7L378.7 116.9L379.3 117.0L380.0 117.2L380.7 117.3L381.3 117.4L382.0 117.5L382.7 117.5L383.3 117.6L384.0 117.7L384.7 117.7L385.3 117.7L386.0 117.8L386.7 117.8L387.3 117.8L388.0 117.9L388.7 117.9L389.3 117.9L390.0 117.9L390.7 117.9L391.3 117.9L392.0 117.9L392.7 118.0L393.3 118.0L394.0 118.0L394.7 118.0L395.3 118.0L396.0 118.0L396.7 118.0L397.3 118.0L398.0 118.0L398.7 118.0L399.3 118.0L400.0 118.0L400.0 118.0L400.7 107.4L401.3 98.3L402.0 90.5L402.7 83.7L403.3 77.9L404.0 72.9L404.7 68.6L405.3 64.9L406.0 61.7L406.7 59.0L407.3 56.6L408.0 54.6L408.7 52.8L409.3 51.3L410.0 50.0L410.7 48.9L411.3 47.9L412.0 47.1L412.7 46.4L413.3 45.8L414.0 45.3L414.7 44.8L415.3 44.4L416.0 44.1L416.7 43.8L417.3 43.5L418.0 43.3L418.7 43.1L419.3 43.0L420.0 42.8L420.7 42.7L421.3 42.6L422.0 42.5L422.7 42.5L423.3 42.4L424.0 42.3L424.7 42.3L425.3 42.3L426.0 42.2L426.7 42.2L427.3 42.2L428.0 42.1L428.7 42.1L429.3 42.1L430.0 42.1L430.7 42.1L431.3 42.1L432.0 42.1L432.7 42.0L433.3 42.0L434.0 42.0L434.7 42.0L435.3 42.0L436.0 42.0L436.7 42.0L437.3 42.0L438.0 42.0L438.7 42.0L439.3 42.0L440.0 42.0" stroke="#2563eb" stroke-width="2"/>
<text x="380" y="160" text-anchor="middle" fill="currentColor" stroke="none">Treble loss</text>
<path d="M470 80H590" stroke-width="0.7" opacity="0.4"/>
<path d="M470.0 91.4L470.7 67.9L471.3 32.5L472.0 12.9L472.7 18.5L473.3 39.0L474.0 56.2L474.7 59.1L475.3 49.4L476.0 37.1L476.7 31.3L477.3 34.5L478.0 42.0L478.7 47.6L479.3 47.8L480.0 44.0L480.7 39.7L481.3 38.2L482.0 39.7L482.7 42.4L483.3 44.1L484.0 43.9L484.7 42.5L485.3 41.0L486.0 40.7L486.7 41.3L487.3 42.3L488.0 42.8L488.7 42.6L489.3 42.1L490.0 41.6L490.7 41.5L491.3 41.8L492.0 42.1L492.7 42.3L493.3 42.2L494.0 42.0L494.7 41.8L495.3 41.8L496.0 41.9L496.7 42.1L497.3 42.1L498.0 42.1L498.7 42.0L499.3 41.9L500.0 41.9L500.7 42.0L501.3 42.0L502.0 42.0L502.7 42.0L503.3 42.0L504.0 42.0L504.7 42.0L505.3 42.0L506.0 42.0L506.7 42.0L507.3 42.0L508.0 42.0L508.7 42.0L509.3 42.0L510.0 42.0L510.0 68.6L510.7 92.1L511.3 127.5L512.0 147.1L512.7 141.5L513.3 121.0L514.0 103.8L514.7 100.9L515.3 110.6L516.0 122.9L516.7 128.7L517.3 125.5L518.0 118.0L518.7 112.4L519.3 112.2L520.0 116.0L520.7 120.3L521.3 121.8L522.0 120.3L522.7 117.6L523.3 115.9L524.0 116.1L524.7 117.5L525.3 119.0L526.0 119.3L526.7 118.7L527.3 117.7L528.0 117.2L528.7 117.4L529.3 117.9L530.0 118.4L530.7 118.5L531.3 118.2L532.0 117.9L532.7 117.7L533.3 117.8L534.0 118.0L534.7 118.2L535.3 118.2L536.0 118.1L536.7 117.9L537.3 117.9L538.0 117.9L538.7 118.0L539.3 118.1L540.0 118.1L540.7 118.0L541.3 118.0L542.0 118.0L542.7 118.0L543.3 118.0L544.0 118.0L544.7 118.0L545.3 118.0L546.0 118.0L546.7 118.0L547.3 118.0L548.0 118.0L548.7 118.0L549.3 118.0L550.0 118.0L550.0 91.4L550.7 67.9L551.3 32.5L552.0 12.9L552.7 18.5L553.3 39.0L554.0 56.2L554.7 59.1L555.3 49.4L556.0 37.1L556.7 31.3L557.3 34.5L558.0 42.0L558.7 47.6L559.3 47.8L560.0 44.0L560.7 39.7L561.3 38.2L562.0 39.7L562.7 42.4L563.3 44.1L564.0 43.9L564.7 42.5L565.3 41.0L566.0 40.7L566.7 41.3L567.3 42.3L568.0 42.8L568.7 42.6L569.3 42.1L570.0 41.6L570.7 41.5L571.3 41.8L572.0 42.1L572.7 42.3L573.3 42.2L574.0 42.0L574.7 41.8L575.3 41.8L576.0 41.9L576.7 42.1L577.3 42.1L578.0 42.1L578.7 42.0L579.3 41.9L580.0 41.9L580.7 42.0L581.3 42.0L582.0 42.0L582.7 42.0L583.3 42.0L584.0 42.0L584.7 42.0L585.3 42.0L586.0 42.0L586.7 42.0L587.3 42.0L588.0 42.0L588.7 42.0L589.3 42.0L590.0 42.0" stroke="#2563eb" stroke-width="2"/>
<text x="530" y="160" text-anchor="middle" fill="currentColor" stroke="none">Ringing</text>
</svg>
{{< /circuit >}}

- **Sloping tops** mean bass is being lost. Some slope is normal: the 0.80 Hz corner calculated for the Onkyo's servo would tilt a 20 Hz square wave by about 12%.
- **Rounded corners** mean treble is being lost, which every amplifier does eventually.
- **Ringing** points to a small phase margin. Some ringing into a capacitive load can come from the output coil and the load, outside the feedback loop.

> **Hazard:** Keep square-wave and ultrasonic tests at low level. The resistor and capacitor across the output take rising current as frequency rises. In the Onkyo, a full-power sine wave at 100 kHz would put about 4 W into two resistors marked 1 W each (*calculated* from the schematic).

## Slew Rate

Slew rate is the fastest the output can move, in volts per microsecond. A sine wave needs the most at its zero crossing:

$$SR = 2 \pi f V_{peak}$$

| Amplifier, at rated power | Needed for 20 kHz |
|---------------------------|-------------------|
| Marantz 2275, 75 W | 4.4 V/µs |
| Onkyo A-8170, 80 W | 4.5 V/µs |
| Running example, 100 W | 5.0 V/µs |
| Carver M-500t, 200 W | 7.1 V/µs |

These are *minimums*, calculated from the rated power. They are not the amplifiers' actual slew rates. A practical design leaves a generous margin, because distortion rises before the limit is reached.

The signature is a straight slope where a curve should be. A small signal that rises in a smooth curve is limited by bandwidth. A large one that rises in a straight line, no faster when the input grows, is limited by slew rate.

## Noise

Short the input, connect the load, and measure the output voltage over a stated bandwidth. Then compare it with rated output.

For 100 dB below the running example's 28.28 V, the target is 283 µV, too small for most handheld meters. An audio interface can do it, but the attenuator used for power tests also reduces the noise. This test may need less attenuation, or none.

> **Hazard:** With the attenuator removed, an ordinary output level can destroy the interface. Check for DC first, keep the input shorted, and connect the interface only after the amplifier has settled. Disconnect it before switching off or restoring the signal.

Weighting, bandwidth, reference level, and input termination all change the number. They are explained in [Noise and Dynamic Range]({{< relref "noise-and-dynamic-range" >}}).

## Output Impedance and Damping Factor

Measure the output voltage at low level with no load, then with 8 Ω connected:

$$Z_{out} = R_{load} \times \left( \frac{V_{open}}{V_{loaded}} - 1 \right)$$

If 1.020 V falls to 1.000 V, the output impedance is 0.16 Ω and the damping factor is 50, the Onkyo's *published* figure.

It looks easy, but the answer depends on a 20 mV difference between two larger numbers. If that difference is wrong by only 5 mV, the calculated damping factor becomes anything from 40 to 67. **Subtracting two nearly equal readings magnifies their errors.**

The meter must also be connected at the amplifier's terminals. At the far end of a cable, the test measures the cable as well.

## Comparing With the Published Ratings

The three amplifiers' *published* figures show why conditions matter:

| | Marantz 2275 | Onkyo A-8170 | Carver M-500t |
|---|---|---|---|
| Power into 8 Ω, both channels | 75 W | 80 W | More than 200 W |
| THD at rated power, 20 Hz–20 kHz | 0.25% | 0.008% | 0.05% |
| Signal-to-noise | 82 dB, Aux input | 107 dB, CD Direct | More than 100 dB |
| Damping factor | 60 | 50 | More than 30 |

- **The THD figures are limits, not typical results.** A healthy Marantz may measure far better than 0.25%. A better number does not prove that the maker was wrong.
- **The noise figures cannot be ranked.** The Marantz's includes a preamp, and its reference and weighting are not stated.
- **The gap in power is smaller than it looks.** The Carver's 200 W is only 4 dB above the Onkyo's 80 W.

For repair, the most useful comparison is often not the manual at all. It is **the other channel**, under identical conditions. A stereo amplifier usually carries its own reference.

## How Measurements Go Wrong

| Symptom | Likely cause, and why | What to check |
|---------|-----------------------|---------------|
| Distortion the same at every level and with every amplifier | The test equipment's own floor is being measured | Loopback result |
| Hum appears only when the computer is connected | A ground loop through the interface's USB and mains earth | Run a laptop on its battery; never remove a protective earth |
| Distortion jumps suddenly as level rises | The interface is clipping, not the amplifier | Attenuator setting, and the oscilloscope |
| 3rd harmonic that worsens as the load heats | Load resistance or a poor connection changing with temperature | Load connections, and the load's resistance hot |
| Readings drift for the first half hour | Bias and temperature are still settling | Warm up for a fixed time, then repeat |
| One channel differs | A real fault, or the test setup | Swap the channels' test leads and see whether the difference follows |

## Writing It Down

A result can be repeated only if the conditions are recorded with it:

- Amplifier, serial number, channel, and any parts replaced
- Date, mains voltage, warm-up time, and which channels were driven
- Load, with its measured resistance
- Test frequency, output voltage, and bandwidth or weighting
- Equipment and settings, with the loopback result
- A saved graph or oscilloscope picture

> 0.012% THD+N, 1 kHz, 10 W into 8.05 Ω, both channels driven, 20 Hz–20 kHz bandwidth, 30 minutes' warm-up, loopback 0.003%

That line is an invented example, but another person could test it. "0.012% distortion" could not be.

## What Numbers Leave Out

Good results in every test do not prove that an amplifier will be reliable, stable into every loudspeaker, or pleasant to own. Poor results do not always mean an audible fault. Measurements narrow the question: they show whether an amplifier does what its design intended, and whether it has changed.

That completes the yardstick. The next part opens the amplifier and examines each stage, asking which of these numbers it controls.

*Continues in [Input Stage]({{< relref "input-stage" >}}) for the first stage, and [Performance Characterization]({{< relref "performance-characterization" >}}) for a complete test plan.*

## Sources

- *Marantz Service Manual, Model 2275*, published ratings
- *Onkyo Service Manual, Integrated Stereo Amplifier Model A-8170*, page 2 and 120 V schematic
- *Carver M-500t Power Amplifier Service Manual*, page 2

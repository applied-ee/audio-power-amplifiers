---
title: "Understanding Distortion"
weight: 40
---
{{< katex >}}{{< /katex >}}

# Understanding Distortion

The [ideal amplifier]({{< relref "the-ideal-amplifier" >}}) is a straight line: the output is the input times a constant. Every real amplifier bends that line somewhere. When it does, the output contains frequencies that were never in the input.

That is what separates distortion from other errors. A treble roll-off changes the *amount* of a frequency already present, and an equalizer could undo it. Distortion creates something *new*, and no tone control can remove it.

Unless marked *published*, the values on this page are calculated from idealized curves. None are measurements. The script is in `tools/distortion/`.

## How a Curve Makes New Frequencies

Take a sine wave with peak value V and a gain that has a slight bend, described by a small squared term:

$$y = x + a x^2$$

Squaring a sine wave does something specific:

$$(V \sin \omega t)^2 = \frac{V^2}{2} - \frac{V^2}{2} \cos 2 \omega t$$

One frequency went in. A steady offset came out, along with a tone at **twice** the frequency. A cubed term does the same at **three times** the frequency:

$$(V \sin \omega t)^3 = \frac{3V^3}{4} \sin \omega t - \frac{V^3}{4} \sin 3 \omega t$$

These new tones are **harmonics**. A 1 kHz input can produce 2 kHz, 3 kHz, 4 kHz, and so on. Any smooth bend can be described as a mixture of such terms, and a sharp corner needs a great many of them. So the shape of the curve decides which harmonics appear:

- **Curves that treat the two halves differently** produce even harmonics: 2nd, 4th, 6th.
- **Curves that treat both halves the same** produce only odd harmonics: 3rd, 5th, 7th.
- **Gentle bends** produce mostly low harmonics.
- **Sharp corners** spread energy into high ones.

## Four Signatures

{{< circuit caption="Four curves applied to the same sine wave, exaggerated to be visible. Left: input (dashed) and output. Right: the harmonics each one creates." >}}
<svg viewBox="0 0 620 550" width="620" role="img" aria-label="Four distorted sine waves beside their harmonics: one-sided curve, symmetrical curve, clipping, and crossover" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M20 80H260M330 125H600" stroke-width="0.8" opacity="0.4"/>
<path d="M20 80.0L22 77.8L24 75.6L26 73.4L28 71.3L30 69.1L32 67.0L34 64.9L36 62.9L38 60.9L40 59.0L42 57.1L44 55.3L46 53.6L48 51.9L50 50.3L52 48.8L54 47.4L56 46.0L58 44.8L60 43.6L62 42.6L64 41.6L66 40.8L68 40.1L70 39.4L72 38.9L74 38.5L76 38.2L78 38.1L80 38.0L82 38.1L84 38.2L86 38.5L88 38.9L90 39.4L92 40.1L94 40.8L96 41.6L98 42.6L100 43.6L102 44.8L104 46.0L106 47.4L108 48.8L110 50.3L112 51.9L114 53.6L116 55.3L118 57.1L120 59.0L122 60.9L124 62.9L126 64.9L128 67.0L130 69.1L132 71.3L134 73.4L136 75.6L138 77.8L140 80.0L142 82.2L144 84.4L146 86.6L148 88.7L150 90.9L152 93.0L154 95.1L156 97.1L158 99.1L160 101.0L162 102.9L164 104.7L166 106.4L168 108.1L170 109.7L172 111.2L174 112.6L176 114.0L178 115.2L180 116.4L182 117.4L184 118.4L186 119.2L188 119.9L190 120.6L192 121.1L194 121.5L196 121.8L198 121.9L200 122.0L202 121.9L204 121.8L206 121.5L208 121.1L210 120.6L212 119.9L214 119.2L216 118.4L218 117.4L220 116.4L222 115.2L224 114.0L226 112.6L228 111.2L230 109.7L232 108.1L234 106.4L236 104.7L238 102.9L240 101.0L242 99.1L244 97.1L246 95.1L248 93.0L250 90.9L252 88.7L254 86.6L256 84.4L258 82.2L260 80.0" stroke-dasharray="4 4" stroke-width="1.2" opacity="0.6"/>
<path d="M20 80.0L22 77.8L24 75.5L26 73.2L28 70.9L30 68.6L32 66.2L34 63.9L36 61.5L38 59.2L40 56.9L42 54.6L44 52.4L46 50.2L48 48.1L50 46.1L52 44.1L54 42.3L56 40.5L58 38.9L60 37.3L62 35.9L64 34.6L66 33.5L68 32.5L70 31.6L72 30.9L74 30.3L76 29.9L78 29.7L80 29.6L82 29.7L84 29.9L86 30.3L88 30.9L90 31.6L92 32.5L94 33.5L96 34.6L98 35.9L100 37.3L102 38.9L104 40.5L106 42.3L108 44.1L110 46.1L112 48.1L114 50.2L116 52.4L118 54.6L120 56.9L122 59.2L124 61.5L126 63.9L128 66.2L130 68.6L132 70.9L134 73.2L136 75.5L138 77.8L140 80.0L142 82.2L144 84.3L146 86.4L148 88.4L150 90.3L152 92.2L154 94.0L156 95.7L158 97.3L160 98.9L162 100.4L164 101.8L166 103.1L168 104.3L170 105.5L172 106.6L174 107.6L176 108.5L178 109.3L180 110.1L182 110.8L184 111.4L186 111.9L188 112.3L190 112.7L192 113.0L194 113.3L196 113.5L198 113.6L200 113.6L202 113.6L204 113.5L206 113.3L208 113.0L210 112.7L212 112.3L214 111.9L216 111.4L218 110.8L220 110.1L222 109.3L224 108.5L226 107.6L228 106.6L230 105.5L232 104.3L234 103.1L236 101.8L238 100.4L240 98.9L242 97.3L244 95.7L246 94.0L248 92.2L250 90.3L252 88.4L254 86.4L256 84.3L258 82.2L260 80.0" stroke="#2563eb" stroke-width="2.2"/>
<text x="20" y="24" fill="currentColor" stroke="none" font-weight="bold">One-sided curve</text>
<path d="M345 125v-90.0" stroke="#64748b" stroke-width="12"/>
<text x="345" y="139" text-anchor="middle" fill="currentColor" stroke="none">1</text>
<path d="M375 125v-60.0" stroke="#dc2626" stroke-width="12"/>
<text x="375" y="139" text-anchor="middle" fill="currentColor" stroke="none">2</text>
<text x="405" y="139" text-anchor="middle" fill="currentColor" stroke="none">3</text>
<text x="435" y="139" text-anchor="middle" fill="currentColor" stroke="none">4</text>
<text x="465" y="139" text-anchor="middle" fill="currentColor" stroke="none">5</text>
<text x="495" y="139" text-anchor="middle" fill="currentColor" stroke="none">6</text>
<text x="525" y="139" text-anchor="middle" fill="currentColor" stroke="none">7</text>
<text x="555" y="139" text-anchor="middle" fill="currentColor" stroke="none">8</text>
<text x="585" y="139" text-anchor="middle" fill="currentColor" stroke="none">9</text>
<path d="M20 210H260M330 255H600" stroke-width="0.8" opacity="0.4"/>
<path d="M20 210.0L22 207.8L24 205.6L26 203.4L28 201.3L30 199.1L32 197.0L34 194.9L36 192.9L38 190.9L40 189.0L42 187.1L44 185.3L46 183.6L48 181.9L50 180.3L52 178.8L54 177.4L56 176.0L58 174.8L60 173.6L62 172.6L64 171.6L66 170.8L68 170.1L70 169.4L72 168.9L74 168.5L76 168.2L78 168.1L80 168.0L82 168.1L84 168.2L86 168.5L88 168.9L90 169.4L92 170.1L94 170.8L96 171.6L98 172.6L100 173.6L102 174.8L104 176.0L106 177.4L108 178.8L110 180.3L112 181.9L114 183.6L116 185.3L118 187.1L120 189.0L122 190.9L124 192.9L126 194.9L128 197.0L130 199.1L132 201.3L134 203.4L136 205.6L138 207.8L140 210.0L142 212.2L144 214.4L146 216.6L148 218.7L150 220.9L152 223.0L154 225.1L156 227.1L158 229.1L160 231.0L162 232.9L164 234.7L166 236.4L168 238.1L170 239.7L172 241.2L174 242.6L176 244.0L178 245.2L180 246.4L182 247.4L184 248.4L186 249.2L188 249.9L190 250.6L192 251.1L194 251.5L196 251.8L198 251.9L200 252.0L202 251.9L204 251.8L206 251.5L208 251.1L210 250.6L212 249.9L214 249.2L216 248.4L218 247.4L220 246.4L222 245.2L224 244.0L226 242.6L228 241.2L230 239.7L232 238.1L234 236.4L236 234.7L238 232.9L240 231.0L242 229.1L244 227.1L246 225.1L248 223.0L250 220.9L252 218.7L254 216.6L256 214.4L258 212.2L260 210.0" stroke-dasharray="4 4" stroke-width="1.2" opacity="0.6"/>
<path d="M20 210.0L22 207.8L24 205.6L26 203.5L28 201.3L30 199.3L32 197.3L34 195.3L36 193.5L38 191.7L40 190.1L42 188.5L44 187.0L46 185.7L48 184.4L50 183.3L52 182.2L54 181.3L56 180.5L58 179.7L60 179.1L62 178.5L64 178.0L66 177.6L68 177.3L70 177.0L72 176.8L74 176.6L76 176.5L78 176.4L80 176.4L82 176.4L84 176.5L86 176.6L88 176.8L90 177.0L92 177.3L94 177.6L96 178.0L98 178.5L100 179.1L102 179.7L104 180.5L106 181.3L108 182.2L110 183.3L112 184.4L114 185.7L116 187.0L118 188.5L120 190.1L122 191.7L124 193.5L126 195.3L128 197.3L130 199.3L132 201.3L134 203.5L136 205.6L138 207.8L140 210.0L142 212.2L144 214.4L146 216.5L148 218.7L150 220.7L152 222.7L154 224.7L156 226.5L158 228.3L160 229.9L162 231.5L164 233.0L166 234.3L168 235.6L170 236.7L172 237.8L174 238.7L176 239.5L178 240.3L180 240.9L182 241.5L184 242.0L186 242.4L188 242.7L190 243.0L192 243.2L194 243.4L196 243.5L198 243.6L200 243.6L202 243.6L204 243.5L206 243.4L208 243.2L210 243.0L212 242.7L214 242.4L216 242.0L218 241.5L220 240.9L222 240.3L224 239.5L226 238.7L228 237.8L230 236.7L232 235.6L234 234.3L236 233.0L238 231.5L240 229.9L242 228.3L244 226.5L246 224.7L248 222.7L250 220.7L252 218.7L254 216.5L256 214.4L258 212.2L260 210.0" stroke="#2563eb" stroke-width="2.2"/>
<text x="20" y="154" fill="currentColor" stroke="none" font-weight="bold">Symmetrical curve</text>
<path d="M345 255v-90.0" stroke="#64748b" stroke-width="12"/>
<text x="345" y="269" text-anchor="middle" fill="currentColor" stroke="none">1</text>
<text x="375" y="269" text-anchor="middle" fill="currentColor" stroke="none">2</text>
<path d="M405 255v-53.1" stroke="#dc2626" stroke-width="12"/>
<text x="405" y="269" text-anchor="middle" fill="currentColor" stroke="none">3</text>
<text x="435" y="269" text-anchor="middle" fill="currentColor" stroke="none">4</text>
<text x="465" y="269" text-anchor="middle" fill="currentColor" stroke="none">5</text>
<text x="495" y="269" text-anchor="middle" fill="currentColor" stroke="none">6</text>
<text x="525" y="269" text-anchor="middle" fill="currentColor" stroke="none">7</text>
<text x="555" y="269" text-anchor="middle" fill="currentColor" stroke="none">8</text>
<text x="585" y="269" text-anchor="middle" fill="currentColor" stroke="none">9</text>
<path d="M20 340H260M330 385H600" stroke-width="0.8" opacity="0.4"/>
<path d="M20 340.0L22 337.8L24 335.6L26 333.4L28 331.3L30 329.1L32 327.0L34 324.9L36 322.9L38 320.9L40 319.0L42 317.1L44 315.3L46 313.6L48 311.9L50 310.3L52 308.8L54 307.4L56 306.0L58 304.8L60 303.6L62 302.6L64 301.6L66 300.8L68 300.1L70 299.4L72 298.9L74 298.5L76 298.2L78 298.1L80 298.0L82 298.1L84 298.2L86 298.5L88 298.9L90 299.4L92 300.1L94 300.8L96 301.6L98 302.6L100 303.6L102 304.8L104 306.0L106 307.4L108 308.8L110 310.3L112 311.9L114 313.6L116 315.3L118 317.1L120 319.0L122 320.9L124 322.9L126 324.9L128 327.0L130 329.1L132 331.3L134 333.4L136 335.6L138 337.8L140 340.0L142 342.2L144 344.4L146 346.6L148 348.7L150 350.9L152 353.0L154 355.1L156 357.1L158 359.1L160 361.0L162 362.9L164 364.7L166 366.4L168 368.1L170 369.7L172 371.2L174 372.6L176 374.0L178 375.2L180 376.4L182 377.4L184 378.4L186 379.2L188 379.9L190 380.6L192 381.1L194 381.5L196 381.8L198 381.9L200 382.0L202 381.9L204 381.8L206 381.5L208 381.1L210 380.6L212 379.9L214 379.2L216 378.4L218 377.4L220 376.4L222 375.2L224 374.0L226 372.6L228 371.2L230 369.7L232 368.1L234 366.4L236 364.7L238 362.9L240 361.0L242 359.1L244 357.1L246 355.1L248 353.0L250 350.9L252 348.7L254 346.6L256 344.4L258 342.2L260 340.0" stroke-dasharray="4 4" stroke-width="1.2" opacity="0.6"/>
<path d="M20 340.0L22 337.8L24 335.6L26 333.4L28 331.3L30 329.1L32 327.0L34 324.9L36 322.9L38 320.9L40 319.0L42 317.1L44 315.3L46 313.6L48 311.9L50 310.3L52 308.8L54 308.5L56 308.5L58 308.5L60 308.5L62 308.5L64 308.5L66 308.5L68 308.5L70 308.5L72 308.5L74 308.5L76 308.5L78 308.5L80 308.5L82 308.5L84 308.5L86 308.5L88 308.5L90 308.5L92 308.5L94 308.5L96 308.5L98 308.5L100 308.5L102 308.5L104 308.5L106 308.5L108 308.8L110 310.3L112 311.9L114 313.6L116 315.3L118 317.1L120 319.0L122 320.9L124 322.9L126 324.9L128 327.0L130 329.1L132 331.3L134 333.4L136 335.6L138 337.8L140 340.0L142 342.2L144 344.4L146 346.6L148 348.7L150 350.9L152 353.0L154 355.1L156 357.1L158 359.1L160 361.0L162 362.9L164 364.7L166 366.4L168 368.1L170 369.7L172 371.2L174 371.5L176 371.5L178 371.5L180 371.5L182 371.5L184 371.5L186 371.5L188 371.5L190 371.5L192 371.5L194 371.5L196 371.5L198 371.5L200 371.5L202 371.5L204 371.5L206 371.5L208 371.5L210 371.5L212 371.5L214 371.5L216 371.5L218 371.5L220 371.5L222 371.5L224 371.5L226 371.5L228 371.2L230 369.7L232 368.1L234 366.4L236 364.7L238 362.9L240 361.0L242 359.1L244 357.1L246 355.1L248 353.0L250 350.9L252 348.7L254 346.6L256 344.4L258 342.2L260 340.0" stroke="#2563eb" stroke-width="2.2"/>
<text x="20" y="284" fill="currentColor" stroke="none" font-weight="bold">Clipping</text>
<path d="M345 385v-90.0" stroke="#64748b" stroke-width="12"/>
<text x="345" y="399" text-anchor="middle" fill="currentColor" stroke="none">1</text>
<text x="375" y="399" text-anchor="middle" fill="currentColor" stroke="none">2</text>
<path d="M405 385v-61.0" stroke="#dc2626" stroke-width="12"/>
<text x="405" y="399" text-anchor="middle" fill="currentColor" stroke="none">3</text>
<text x="435" y="399" text-anchor="middle" fill="currentColor" stroke="none">4</text>
<path d="M465 385v-45.3" stroke="#dc2626" stroke-width="12"/>
<text x="465" y="399" text-anchor="middle" fill="currentColor" stroke="none">5</text>
<text x="495" y="399" text-anchor="middle" fill="currentColor" stroke="none">6</text>
<path d="M525 385v-30.1" stroke="#dc2626" stroke-width="12"/>
<text x="525" y="399" text-anchor="middle" fill="currentColor" stroke="none">7</text>
<text x="555" y="399" text-anchor="middle" fill="currentColor" stroke="none">8</text>
<path d="M585 385v-32.0" stroke="#dc2626" stroke-width="12"/>
<text x="585" y="399" text-anchor="middle" fill="currentColor" stroke="none">9</text>
<path d="M20 470H260M330 515H600" stroke-width="0.8" opacity="0.4"/>
<path d="M20 470.0L22 467.8L24 465.6L26 463.4L28 461.3L30 459.1L32 457.0L34 454.9L36 452.9L38 450.9L40 449.0L42 447.1L44 445.3L46 443.6L48 441.9L50 440.3L52 438.8L54 437.4L56 436.0L58 434.8L60 433.6L62 432.6L64 431.6L66 430.8L68 430.1L70 429.4L72 428.9L74 428.5L76 428.2L78 428.1L80 428.0L82 428.1L84 428.2L86 428.5L88 428.9L90 429.4L92 430.1L94 430.8L96 431.6L98 432.6L100 433.6L102 434.8L104 436.0L106 437.4L108 438.8L110 440.3L112 441.9L114 443.6L116 445.3L118 447.1L120 449.0L122 450.9L124 452.9L126 454.9L128 457.0L130 459.1L132 461.3L134 463.4L136 465.6L138 467.8L140 470.0L142 472.2L144 474.4L146 476.6L148 478.7L150 480.9L152 483.0L154 485.1L156 487.1L158 489.1L160 491.0L162 492.9L164 494.7L166 496.4L168 498.1L170 499.7L172 501.2L174 502.6L176 504.0L178 505.2L180 506.4L182 507.4L184 508.4L186 509.2L188 509.9L190 510.6L192 511.1L194 511.5L196 511.8L198 511.9L200 512.0L202 511.9L204 511.8L206 511.5L208 511.1L210 510.6L212 509.9L214 509.2L216 508.4L218 507.4L220 506.4L222 505.2L224 504.0L226 502.6L228 501.2L230 499.7L232 498.1L234 496.4L236 494.7L238 492.9L240 491.0L242 489.1L244 487.1L246 485.1L248 483.0L250 480.9L252 478.7L254 476.6L256 474.4L258 472.2L260 470.0" stroke-dasharray="4 4" stroke-width="1.2" opacity="0.6"/>
<path d="M20 470.0L22 470.0L24 470.0L26 468.5L28 466.3L30 464.2L32 462.1L34 460.0L36 458.0L38 456.0L40 454.0L42 452.2L44 450.4L46 448.6L48 446.9L50 445.3L52 443.8L54 442.4L56 441.1L58 439.8L60 438.7L62 437.6L64 436.7L66 435.8L68 435.1L70 434.5L72 434.0L74 433.6L76 433.3L78 433.1L80 433.0L82 433.1L84 433.3L86 433.6L88 434.0L90 434.5L92 435.1L94 435.8L96 436.7L98 437.6L100 438.7L102 439.8L104 441.1L106 442.4L108 443.8L110 445.3L112 446.9L114 448.6L116 450.4L118 452.2L120 454.0L122 456.0L124 458.0L126 460.0L128 462.1L130 464.2L132 466.3L134 468.5L136 470.0L138 470.0L140 470.0L142 470.0L144 470.0L146 471.5L148 473.7L150 475.8L152 477.9L154 480.0L156 482.0L158 484.0L160 486.0L162 487.8L164 489.6L166 491.4L168 493.1L170 494.7L172 496.2L174 497.6L176 498.9L178 500.2L180 501.3L182 502.4L184 503.3L186 504.2L188 504.9L190 505.5L192 506.0L194 506.4L196 506.7L198 506.9L200 507.0L202 506.9L204 506.7L206 506.4L208 506.0L210 505.5L212 504.9L214 504.2L216 503.3L218 502.4L220 501.3L222 500.2L224 498.9L226 497.6L228 496.2L230 494.7L232 493.1L234 491.4L236 489.6L238 487.8L240 486.0L242 484.0L244 482.0L246 480.0L248 477.9L250 475.8L252 473.7L254 471.5L256 470.0L258 470.0L260 470.0" stroke="#2563eb" stroke-width="2.2"/>
<text x="20" y="414" fill="currentColor" stroke="none" font-weight="bold">Crossover</text>
<path d="M345 515v-90.0" stroke="#64748b" stroke-width="12"/>
<text x="345" y="529" text-anchor="middle" fill="currentColor" stroke="none">1</text>
<text x="375" y="529" text-anchor="middle" fill="currentColor" stroke="none">2</text>
<path d="M405 515v-53.1" stroke="#dc2626" stroke-width="12"/>
<text x="405" y="529" text-anchor="middle" fill="currentColor" stroke="none">3</text>
<text x="435" y="529" text-anchor="middle" fill="currentColor" stroke="none">4</text>
<path d="M465 515v-45.9" stroke="#dc2626" stroke-width="12"/>
<text x="465" y="529" text-anchor="middle" fill="currentColor" stroke="none">5</text>
<text x="495" y="529" text-anchor="middle" fill="currentColor" stroke="none">6</text>
<path d="M525 515v-40.7" stroke="#dc2626" stroke-width="12"/>
<text x="525" y="529" text-anchor="middle" fill="currentColor" stroke="none">7</text>
<text x="555" y="529" text-anchor="middle" fill="currentColor" stroke="none">8</text>
<path d="M585 515v-36.4" stroke="#dc2626" stroke-width="12"/>
<text x="585" y="529" text-anchor="middle" fill="currentColor" stroke="none">9</text>
<text x="330" y="24" fill="currentColor" stroke="none">Harmonic number (bars span 60 dB)</text>
</svg>
{{< /circuit >}}

| Shape | Typical source | Harmonics |
|-------|----------------|-----------|
| One-sided curve | A single transistor working over part of its exponential curve | Mostly 2nd |
| Symmetrical curve | A balanced pair or push-pull stage, whose even harmonics cancel | Mostly 3rd |
| Clipping | The output reaching its supply rails | Odd, spreading upward |
| Crossover | A push-pull stage handing over from one half to the other | Odd, falling away slowly |

This is why a balanced circuit is so useful. A [differential pair]({{< relref "input-stage" >}}) does not remove its transistors' curvature. It arranges two of them so that the largest part cancels. The better the match, the better the cancellation, which also means that a mismatch shows up as 2nd harmonic.

## Distortion Depends on Level

One distortion figure cannot describe an amplifier, because each mechanism behaves differently as the signal gets smaller.

| Mechanism | At a tenth of the voltage, the distortion percentage becomes |
|-----------|--------------------------------------------------------------|
| Squared curve | About 10 times smaller |
| Cubed curve | About 100 times smaller |
| Clipping | Zero, once the signal is below the rails |
| Crossover | About 10 times **larger** |

The first three get better as the volume goes down. Crossover distortion gets worse.

### Crossover Distortion

In a Class B or Class AB output stage, one transistor handles the positive half of the wave and another the negative half. A silicon transistor needs about 0.6 V between base and emitter before it conducts usefully. Without bias, there is a region around zero where neither one is working.

Bias holds both slightly on, so that one takes over as the other lets go. Too little leaves a gap. Too much causes a different error, because both conduct together over a wider region and the gain changes as each one leaves it. The best setting is a compromise, and it drifts with temperature.

The kink has a roughly fixed size in volts. Next to a 40 V peak it is tiny. Next to a 0.1 V peak, it is a large part of the signal. It also sits at zero, which every signal crosses, twice in every cycle.

*Continues in [Class AB]({{< relref "class-ab" >}}) and [Bias Networks]({{< relref "bias-networks" >}}).*

### Clipping

Clipping is the opposite case. Below the rails it does not exist, and beyond them it arrives abruptly. For an ideal amplifier that clips at exactly 45 V:

| Demanded beyond clipping | Distortion |
|--------------------------|------------|
| 0.1 dB | 0.3% |
| 0.5 dB | 2.2% |
| 1 dB | 4.6% |
| 3 dB | 13% |

A single decibel, a small nudge of the volume control, goes from none to nearly 5%. Clipping also raises the average power while adding high harmonics, both of which are hard on a tweeter.

### The Whole Curve

Putting the mechanisms together gives a shape that appears in many amplifier reviews and datasheets:

{{< circuit caption="Calculated distortion of an illustrative amplifier with a 5 mV dead zone, a slight cubic curve, and rails at 45 V. Crossover dominates on the left, and clipping on the right." >}}
<svg viewBox="0 0 620 335" width="620" role="img" aria-label="Distortion against output power: high at one milliwatt, falling to a minimum, then rising steeply when the output clips" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M70 40V280M164 40V280M259 40V280M353 40V280M447 40V280M542 40V280M70 280H570M70 232H570M70 184H570M70 136H570M70 88H570M70 40H570" stroke-width="0.6" opacity="0.3"/>
<path d="M70.0 69.4L73.1 70.2L76.3 71.0L79.4 71.8L82.5 72.6L85.6 73.4L88.8 74.2L91.9 75.0L95.0 75.9L98.1 76.7L101.2 77.5L104.4 78.3L107.5 79.1L110.6 79.9L113.8 80.7L116.9 81.5L120.0 82.3L123.1 83.1L126.2 83.9L129.4 84.7L132.5 85.5L135.6 86.3L138.8 87.2L141.9 88.0L145.0 88.8L148.1 89.6L151.2 90.4L154.4 91.2L157.5 92.0L160.6 92.8L163.8 93.6L166.9 94.4L170.0 95.2L173.1 96.0L176.2 96.8L179.4 97.6L182.5 98.4L185.6 99.2L188.8 100.0L191.9 100.8L195.0 101.6L198.1 102.4L201.2 103.2L204.4 104.0L207.5 104.8L210.6 105.6L213.8 106.4L216.9 107.2L220.0 108.0L223.1 108.8L226.2 109.6L229.4 110.4L232.5 111.2L235.6 112.0L238.7 112.8L241.9 113.6L245.0 114.4L248.1 115.2L251.2 116.0L254.4 116.8L257.5 117.6L260.6 118.4L263.8 119.2L266.9 120.0L270.0 120.8L273.1 121.6L276.3 122.4L279.4 123.2L282.5 124.0L285.6 124.8L288.8 125.6L291.9 126.4L295.0 127.2L298.1 128.0L301.2 128.8L304.4 129.6L307.5 130.4L310.6 131.2L313.8 132.0L316.9 132.8L320.0 133.6L323.1 134.4L326.2 135.2L329.4 136.0L332.5 136.8L335.6 137.6L338.8 138.4L341.9 139.2L345.0 140.0L348.1 140.8L351.2 141.6L354.4 142.4L357.5 143.2L360.6 144.0L363.8 144.8L366.9 145.6L370.0 146.4L373.1 147.2L376.2 148.0L379.4 148.8L382.5 149.6L385.6 150.4L388.8 151.2L391.9 152.0L395.0 152.8L398.1 153.6L401.2 154.4L404.4 155.2L407.5 156.0L410.6 156.8L413.8 157.7L416.9 158.5L420.0 159.3L423.1 160.1L426.2 160.9L429.4 161.8L432.5 162.6L435.6 163.4L438.8 164.3L441.9 165.1L445.0 166.0L448.1 166.9L451.2 167.7L454.4 168.6L457.5 169.5L460.6 170.4L463.8 171.3L466.9 172.3L470.0 173.2L473.1 174.2L476.2 175.2L479.4 176.2L482.5 177.2L485.6 178.3L488.8 179.4L491.9 180.5L495.0 181.6L498.1 182.8L501.2 184.0L504.4 185.3L507.5 186.6L510.6 187.9L513.8 189.2L516.9 190.4L520.0 191.6L523.1 192.6L526.2 193.3L529.4 193.8L532.5 193.8L535.6 193.3L538.8 192.4L541.9 191.2L545.0 189.5L548.1 187.7L551.2 185.7L554.4 82.5L557.5 65.7L560.6 56.5L563.8 50.3L566.9 45.6L570.0 41.9" stroke="#2563eb" stroke-width="2.4"/>
<text x="70" y="298" text-anchor="middle" fill="currentColor" stroke="none">1 mW</text>
<text x="164" y="298" text-anchor="middle" fill="currentColor" stroke="none">10 mW</text>
<text x="259" y="298" text-anchor="middle" fill="currentColor" stroke="none">0.1 W</text>
<text x="353" y="298" text-anchor="middle" fill="currentColor" stroke="none">1 W</text>
<text x="447" y="298" text-anchor="middle" fill="currentColor" stroke="none">10 W</text>
<text x="542" y="298" text-anchor="middle" fill="currentColor" stroke="none">100 W</text>
<text x="62" y="44" text-anchor="end" fill="currentColor" stroke="none">10%</text>
<text x="62" y="92" text-anchor="end" fill="currentColor" stroke="none">1%</text>
<text x="62" y="140" text-anchor="end" fill="currentColor" stroke="none">0.1%</text>
<text x="62" y="188" text-anchor="end" fill="currentColor" stroke="none">0.01%</text>
<text x="62" y="236" text-anchor="end" fill="currentColor" stroke="none">0.001%</text>
<text x="62" y="284" text-anchor="end" fill="currentColor" stroke="none">0.0001%</text>
<text x="70" y="26" text-anchor="start" fill="currentColor" stroke="none">Total harmonic distortion</text>
<text x="320" y="322" text-anchor="middle" fill="currentColor" stroke="none">Output power into 8 Ω (demanded)</text>
</svg>
{{< /circuit >}}

| Output power | Distortion |
|--------------|------------|
| 1 mW | 2.4% |
| 0.1 W | 0.24% |
| 1 W | 0.076% |
| 100 W | 0.007% |
| 130 W demanded | 0.39% |

This amplifier could honestly be advertised as "100 W at less than 0.01%". At 1 W, closer to where it would usually be used, its distortion is ten times higher.

One caution applies when reading a published graph like this. Many instruments report distortion **plus noise**. A fixed noise level also becomes a larger fraction of a small signal, and produces the same downward slope with no crossover distortion at all. The two are told apart by looking at the harmonics or the leftover waveform.

### Hear the Difference

Clipping and crossover distortion can sound alike, because both put sharp corners in the wave. The volume control tells them apart. **Turn the listening volume down first**, then press *Listen*.

{{< lab name="clipping" models="follower signal shaper limits" worklet="shaper" caption="Calculated live, and heard through whatever is connected to this device." >}}
**Included:** three places where a wave can be bent. The *input* stage comes before the volume control and has a limit of its own. The *output* stops at its rails. With the bias set to *None*, the output stage is the unbiased one from [Class AB]({{< relref "class-ab" >}}).

**Matched loudness.** The two volume sliders do different jobs. *Volume control* belongs to the modeled amplifier and decides how hard it works. *Listening volume* sets how loud this device plays, and stays the same whatever the amplifier does. The drawing shows the actual output voltage.

**Left out:**

- **Feedback.** It would shrink the crossover distortion. It cannot prevent clipping.
- **Soft corners and slow recovery.** Real clipping is often a little rounded, and some amplifiers stick to the rail for a moment.
- **Rails that move.** Real rails sag under load and carry ripple. A real output also stops a volt or more short of its rail.
- **A steady offset.** One low rail also puts DC on the output. It is removed here, because it is not sound.

**A recording is pushed harder.** Its drum peaks stand far above the rest of the music. If the levels were set by those peaks, only the peaks would clip. So the presets raise the overload or the volume, or lower the rail, by up to 15 dB, until the body of the music is affected about as much as the chord. Playback starts at the loudest part.

**A sound file stays on this device.** Nothing is uploaded.
{{< /lab >}}

Choose a fault, press *Listen*, and move *Volume control* up and down:

| Fault | 90 V peak asked for | 40 V | 4 V | Turned down, it |
|-------|---------------------|------|-----|-----------------|
| [Too much input gain](#lab=clipping&preset=input), 12 dB over | 42% | 42% | 42% | **Stays the same** |
| [Turned up too far](#lab=clipping&preset=loud), ±45 V rails | 20% | None | None | **Disappears** |
| [One low rail](#lab=clipping&preset=rail), +20 V | 36% | 15% | None | **Disappears**, but later |
| [No bias](#lab=clipping&preset=bias) | 19% | 2.3% | 22% | **Gets worse** |

The values are calculated for the held chord. At 90 V, the unbiased stage is clipping as well.

**The sound matters as much as the fault.** The chord makes clipping easy to hear, for two reasons. It never fades, so it is clipped all the time. Its three notes also mix, and create new tones that belong to none of them. Some fall below the lowest note, where nothing covers them.

Now choose *Plucked notes*, still with too much input gain. The percentage hardly changes, but the fault is much harder to hear:

- **It is brief.** Each note clips only for the first few tenths of a second, before it fades below the limit.
- **It blends in.** The harmonics of a single note are in tune with it, so the note mostly sounds brighter.
- **Part of the percentage is only loudness.** Clipping makes the loud parts quieter compared with the soft ones. That counts as an error, but it is not harsh.

Drums can hide clipping for the same reason: the peak is short, and the strike itself covers it. That is why an amplifier can clip on drum peaks and go unnoticed. No bias has no such cover, because it does its damage as the sound fades.

**The recording matters too.** In one informal trial of this lab, by one listener, the clipping faults went unnoticed on a dense rock song with a rough drum sound. They were heard on a sparse synthesizer tune. No bias was obvious on the rock song as well. For a listening test, choose something simple and clean: a solo voice, a piano, or a plain synthesizer line. Hearing nothing wrong does not prove that an amplifier is not clipping. The oscilloscope does that.

- **Too much input gain** is the one that the volume control cannot cure. The wave was already flat when it reached the control. The cure is a lower output from the source, or the correct input: a line-level source connected to a phono input does this.
- **[A low rail on one side](#lab=clipping&preset=rail&source=0)** flattens only one half of the wave. In the spectrum, even harmonics appear at 2, 4, and 6 kHz. With [equal rails](#lab=clipping&preset=loud&source=0), only the odd ones do.
- **The [100 Hz tone](#lab=clipping&preset=input&source=1)** shows why clipping is described as a buzz. Dozens of its harmonics fall where hearing is most sensitive. The [1 kHz tone](#lab=clipping&preset=input&source=0) has only a few in that range, so it sounds brighter and more hollow instead.
- **On a real amplifier**, this test needs only a volume control and a pair of ears. It suggests where to look first, and the oscilloscope confirms it.

## Two Tones at Once

Music is never a single sine wave. When two tones pass through a curve, they create harmonics of each and also **sums and differences** of the two. This is intermodulation distortion (IMD).

As an example, put equal 19 kHz and 20 kHz tones through a gentle curve with 2% squared and 2% cubed terms:

| New tone | How it arises | Level, relative to one input tone |
|----------|---------------|-----------------------------------|
| 1 kHz | 20 − 19 | −40 dB (1%) |
| 18 kHz | 2 × 19 − 20 | −48 dB |
| 21 kHz | 2 × 20 − 19 | −48 dB |
| 38, 39, 40 kHz | Harmonics and the sum | −46 to −40 dB |

The 1 kHz tone is the important one. Harmonics stay above the original note, and musical instruments produce harmonics of their own. Intermodulation products can land well *below* the original tones, at frequencies with no musical relationship to them.

This also makes the two-tone test valuable at high frequencies. The harmonics of a 19 kHz tone are at 38 kHz and above, outside the hearing range and often outside the instrument's. The 1 kHz difference tone is easy to measure.

An older method uses a large low tone and a small high one. The Carver's *published* IM figure was made this way, with 60 Hz and 7 kHz mixed four to one. Results from the two methods are not interchangeable.

## Putting a Number on It

Total harmonic distortion (THD) adds up the harmonics and compares them with the fundamental:

$$THD = \frac{\sqrt{V_2^2 + V_3^2 + V_4^2 + \cdots}}{V_1}$$

| THD | Level | On a 28.28 V output |
|-----|-------|---------------------|
| 1% | −40 dB | 283 mV |
| 0.1% | −60 dB | 28 mV |
| 0.01% | −80 dB | 2.8 mV |
| 0.001% | −100 dB | 0.28 mV |

### What THD Hides

THD keeps the total and discards the pattern. Here are two curves, each adjusted to give exactly 0.1%:

| Harmonic | Gentle cubic curve | Crossover kink |
|----------|--------------------|----------------|
| 3rd | −60 dB | −63 dB |
| 5th | None | −68 dB |
| 7th | None | −70 dB |
| 9th | None | −73 dB |
| 21st | None | −80 dB |

The number is the same but the behavior is not. For a 1 kHz tone, the first adds only 3 kHz. The second adds a long series of tones reaching past 20 kHz.

The difference matters to hearing. A strong tone tends to hide weaker ones close to it, particularly those just above it, and hides distant ones much less. High harmonics are therefore generally easier to hear than low ones at the same level. Published listening research has also found that THD correlates poorly with how objectionable distortion sounds. No single percentage marks the edge of audibility, because it depends on the harmonics, the level, and the music.

So a useful report gives more than one number: the THD at several powers and frequencies, and the spectrum behind it.

## Reading the Three Specifications

All ratings are *published*. The residue is calculated from them.

| Amplifier | Rated THD | At | Largest residue allowed |
|-----------|-----------|----|-------------------------|
| Marantz 2275 | 0.25% (−52 dB) | 75 W, 20 Hz to 20 kHz | 61 mV on 24.5 V |
| Carver M-500t | 0.05% (−66 dB) | 200 W, 20 Hz to 20 kHz | 20 mV on 40 V |
| Onkyo A-8170 | 0.008% (−82 dB) | 80 W, 20 Hz to 20 kHz | 2.0 mV on 25.3 V |
| | 0.008% | 1 W | 0.23 mV on 2.83 V |

Several things are worth noticing:

- **These are limits, not measurements** — each is a promise that the distortion will be no worse. A healthy unit may be far better than its rating, by an unknown amount.
- **The full-power figures cover hard conditions** — every audio frequency, including 20 kHz. For the Marantz and Carver, distortion at ordinary listening levels is not given, in either direction.
- **The Onkyo's second line is the revealing one** — the *same* percentage at 1 W means the residue has to be nine times smaller in volts. A fixed crossover kink that just met the 80 W figure would miss the 1 W figure by a factor of nine. That line says something specific about the output stage and its bias.
- **None of them gives the harmonics** — so the ratings cannot say what kind of distortion remains.

It would be easy to conclude that the Onkyo must sound better by a factor of thirty. The numbers do not support that. They show that its makers aimed for, and promised, a much smaller error.

*Continues in [Performance Characterization]({{< relref "performance-characterization" >}}).*

## Frequency Matters Too

Distortion commonly rises with frequency, for two reasons.

**Feedback runs out.** [Negative feedback]({{< relref "negative-feedback" >}}) reduces distortion in proportion to the gain it has to spare, and that surplus falls as frequency rises. An amplifier with excellent figures at 1 kHz may be much less impressive at 20 kHz. High harmonics suffer twice, since the correction is weakest exactly where they fall. Crossover distortion is hard to remove for this reason.

**The output can only move so fast.** A sine wave's steepest slope is:

$$SR = 2 \pi f V_{peak}$$

For 40 V at 20 kHz that is 5.0 V/µs. An amplifier limited to less turns the sine wave into something closer to a triangle. This limit depends on level and frequency together, so it can be absent at 1 kHz and severe at 20 kHz.

Measurement has its own trap here. An instrument with a 20 kHz bandwidth cannot see any harmonic of a 15 kHz tone. The result looks superb and means nothing. Bandwidth must be stated along with the figure.

## Distortion on the Repair Bench

Distortion is evidence. The shape of the error suggests where to look, and the other channel shows what normal is.

An oscilloscope shows clipping and serious crossover distortion, but not much below about 1%. An FFT on an audio interface goes far lower, using the attenuator and loopback check described in [The Amplifier Workbench]({{< relref "the-amplifier-workbench" >}}). Test into a dummy load, at more than one level.

> **Hazard:** Looking for clipping means running near full power. The dummy load gets hot, and the oscilloscope's ground clip must be on a confirmed ground.

| Symptom | Likely cause, and why | What to measure |
|---------|-----------------------|-----------------|
| Rough when quiet, better when louder | Low bias leaves a kink at zero, which is a larger share of a small signal | Idle voltage across the emitter resistors; the waveform near zero at 0.1 to 1 W |
| Both peaks flatten early | Low supply rails, or a limiter acting too soon | Both rails under load |
| One peak flattens early | One rail, or one half of the output stage, is weak | Rails, then drivers and output parts on that side |
| High 2nd harmonic in one channel | Lost symmetry, often an imbalanced input pair | Spectrum of both channels; DC voltages around the input stage |
| Distortion mostly at high frequencies | Reduced feedback or slew rate, or oscillation | The same level at 1 kHz and 10 kHz; look for fuzz on the trace |
| The same harshness at every volume setting | An input stage overloaded before the volume control | The source's output level, and whether it is on the right input |
| Everything distorts, at any level | A failed device, or an incorrect operating point | DC voltages, starting with the rails and output |
| Distortion comes and goes | A dirty relay or switch contact, or a cracked joint | AC voltage across the closed contact under load |

Bias should be set to the manual's value and not adjusted by ear or for the lowest reading on a meter. Extra bias can hide a different fault while bringing the output stage closer to thermal runaway.

## What to Carry Forward

- A curved response creates new frequencies, and its shape decides which ones.
- Crossover distortion grows as the signal shrinks. Clipping appears only at the top.
- One THD figure at full power says little about the first watt.
- Two amplifiers with the same THD can have very different errors.

A designer has three main defenses: keep each device on a small part of its curve, balance curves against each other, and use feedback to correct what is left. The [anatomy chapters]({{< relref "/docs/anatomy" >}}) apply all three.

*Continues in [Noise and Dynamic Range]({{< relref "noise-and-dynamic-range" >}}), which covers the errors that remain when there is no signal at all.*

## Sources

- *Marantz Service Manual, Model 2275*, page 33
- *Onkyo Service Manual, Integrated Stereo Amplifier Model A-8170*, page 2
- *Carver M-500t Power Amplifier Service Manual*, page 2
- Lidia Lee and Earl Geddes, "Auditory Perception of Nonlinear Distortion," Audio Engineering Society Convention Paper 5891, 2003. Only the abstract and secondary summaries were consulted, for the finding that THD correlates poorly with listener ratings.

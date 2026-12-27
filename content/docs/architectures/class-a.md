---
title: "Class A"
weight: 10
---
{{< katex >}}{{< /katex >}}

# Class A

A tap that is only ever half open can be turned up or down at once, with no slack in the handle. The cost is that water runs all the time, whether anyone needs it or not.

A Class A output stage works that way. Every output device carries current through the whole cycle, so there is no moment when one has to wake up and take over. It is the simplest route to linearity, and the most expensive in heat.

Every chapter in this part uses the same conditions: 100 W into an 8 Ω resistor, which is a 40 V, 5 A peak, from ±45 V rails. Unless marked *published*, the values are calculated from idealized devices. None are measurements. The script is in `tools/architectures/`.

## What the Letter Means

The classes were first sorted by **conduction angle**: how much of each 360° cycle an output device spends conducting.

| Class | Conduction angle of each device |
|-------|---------------------------------|
| A | 360°, the whole cycle |
| AB | Between 180° and 360° |
| B | 180°, half the cycle |

Later letters do not continue the sequence. Class D describes devices used as switches, and Classes G and H describe what is done with the supply. Their order is not a ranking.

The definition also depends on the signal and the load. A stage can be Class A for a small signal and stop being Class A for a large one. A claim of "Class A" is complete only with a power and a load beside it.

## Two Ways to Build It

{{< circuit caption="Two simplified Class A output stages. On the left, one device follows the input against a constant current. On the right, two devices share the work." >}}
<svg viewBox="0 0 620 330" width="620" role="img" aria-label="Two Class A output stages: an emitter follower with a current source beneath it, and a complementary pair with a bias voltage between the bases" fill="none" stroke="currentColor" stroke-width="1.6" font-family="Helvetica,Arial,sans-serif" font-size="13">
  <text x="140" y="20" text-anchor="middle" fill="currentColor" stroke="none">Single-ended</text>
  <path d="M116 50h44"/><text x="138" y="42" text-anchor="middle" fill="currentColor" stroke="none">+45 V</text>
  <path d="M138 50V70"/>
  <circle cx="130" cy="100" r="19"/><path d="M100 100H124M124 89V111M124 95L138 86V70M124 105L138 114V130"/><path d="M138 114l-8 -1l4 -6z" fill="currentColor"/>
  <text x="40" y="104" text-anchor="start" fill="currentColor" stroke="none">Input</text>
  <path d="M80 100H100"/>
  <path d="M138 130V203M138 160H220"/>
  <circle cx="138" cy="160" r="3" fill="currentColor" stroke="none"/>
  <path d="M220 160v20M220 220v20"/><rect x="212" y="180" width="16" height="40"/><path d="M208 240h24M213 245h14M217 250h6"/><text x="234" y="205" text-anchor="start" fill="currentColor" stroke="none">8 Ω</text>
  <circle cx="138" cy="220" r="17"/><path d="M138 210V230M133 224l5 7l5 -7"/>
  <path d="M138 237V280"/>
  <path d="M116 280h44"/><text x="138" y="298" text-anchor="middle" fill="currentColor" stroke="none">−45 V</text>
  <text x="112" y="224" text-anchor="end" fill="currentColor" stroke="none">5 A</text>
  <text x="470" y="20" text-anchor="middle" fill="currentColor" stroke="none">Push-pull</text>
  <path d="M446 50h44"/><text x="468" y="42" text-anchor="middle" fill="currentColor" stroke="none">+45 V</text>
  <path d="M468 50V70"/>
  <circle cx="460" cy="100" r="19"/><path d="M430 100H454M454 89V111M454 95L468 86V70M454 105L468 114V130"/><path d="M468 114l-8 -1l4 -6z" fill="currentColor"/>
  <path d="M468 130V190M468 160H550"/>
  <circle cx="468" cy="160" r="3" fill="currentColor" stroke="none"/>
  <path d="M550 160v20M550 220v20"/><rect x="542" y="180" width="16" height="40"/><path d="M538 240h24M543 245h14M547 250h6"/><text x="564" y="205" text-anchor="start" fill="currentColor" stroke="none">8 Ω</text>
  <circle cx="460" cy="220" r="19"/><path d="M430 220H454M454 209V231M454 215L468 206V190M454 225L468 234V250"/><path d="M455 214.5l8 -1l-4 -6z" fill="currentColor"/>
  <path d="M468 250V280"/>
  <path d="M446 280h44"/><text x="468" y="298" text-anchor="middle" fill="currentColor" stroke="none">−45 V</text>
  <path d="M430 100H406V135M406 185V220H430M340 160H384"/>
  <rect x="384" y="135" width="44" height="50"/>
  <text x="406" y="164" text-anchor="middle" fill="currentColor" stroke="none">Bias</text>
  <text x="305" y="164" text-anchor="start" fill="currentColor" stroke="none">Input</text>
  <text x="490" y="104" text-anchor="start" fill="currentColor" stroke="none">2.5 A</text>
  <text x="490" y="232" text-anchor="start" fill="currentColor" stroke="none">2.5 A</text>
</svg>
{{< /circuit >}}

### Single-Ended

The upper transistor is an emitter follower: its emitter copies the input, less about 0.6 V. A current source below pulls a constant current out of the output.

The load gets the difference between the two. To push 5 A into the load, the transistor carries 10 A. To pull 5 A out of the load, the transistor falls to nearly zero and the current source takes everything. The source can never pull more than its own setting, so the standing current must be at least the peak load current:

$$I_{standing} \geq I_{peak} = 5 \text{ A}$$

A plain resistor in place of the current source is cheaper but worse. Its current falls as the output swings negative, exactly when the most is needed.

### Push-Pull

Here both devices respond to the signal. As one increases by some amount, the other decreases by the same amount, and the load receives both changes. The standing current only has to be half the peak:

$$I_{standing} \geq \frac{I_{peak}}{2} = 2.5 \text{ A}$$

{{< circuit caption="Calculated device currents at 100 W into 8 Ω, drawn as ideal sine waves. No device turns off before the peak. The push-pull stage does the same job with half the standing current." >}}
<svg viewBox="0 0 600 440" width="600" role="img" aria-label="Class A device currents over one cycle: neither the single-ended nor the push-pull devices ever reach zero before the peak" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<text x="60" y="23" text-anchor="start" fill="currentColor" stroke="none" font-weight="bold">Single-ended</text>
<path d="M60 135H560M60 85H560M60 185H560" stroke-width="0.8" opacity="0.35"/>
<path d="M60.0 85.0L62.5 83.4L65.0 81.9L67.5 80.3L70.0 78.7L72.5 77.2L75.0 75.6L77.5 74.1L80.0 72.6L82.5 71.1L85.0 69.5L87.5 68.1L90.0 66.6L92.5 65.1L95.0 63.7L97.5 62.3L100.0 60.9L102.5 59.5L105.0 58.2L107.5 56.9L110.0 55.6L112.5 54.4L115.0 53.1L117.5 51.9L120.0 50.8L122.5 49.6L125.0 48.6L127.5 47.5L130.0 46.5L132.5 45.5L135.0 44.5L137.5 43.6L140.0 42.8L142.5 42.0L145.0 41.2L147.5 40.4L150.0 39.8L152.5 39.1L155.0 38.5L157.5 38.0L160.0 37.4L162.5 37.0L165.0 36.6L167.5 36.2L170.0 35.9L172.5 35.6L175.0 35.4L177.5 35.2L180.0 35.1L182.5 35.0L185.0 35.0L187.5 35.0L190.0 35.1L192.5 35.2L195.0 35.4L197.5 35.6L200.0 35.9L202.5 36.2L205.0 36.6L207.5 37.0L210.0 37.4L212.5 38.0L215.0 38.5L217.5 39.1L220.0 39.8L222.5 40.4L225.0 41.2L227.5 42.0L230.0 42.8L232.5 43.6L235.0 44.5L237.5 45.5L240.0 46.5L242.5 47.5L245.0 48.6L247.5 49.6L250.0 50.8L252.5 51.9L255.0 53.1L257.5 54.4L260.0 55.6L262.5 56.9L265.0 58.2L267.5 59.5L270.0 60.9L272.5 62.3L275.0 63.7L277.5 65.1L280.0 66.6L282.5 68.1L285.0 69.5L287.5 71.1L290.0 72.6L292.5 74.1L295.0 75.6L297.5 77.2L300.0 78.7L302.5 80.3L305.0 81.9L307.5 83.4L310.0 85.0L312.5 86.6L315.0 88.1L317.5 89.7L320.0 91.3L322.5 92.8L325.0 94.4L327.5 95.9L330.0 97.4L332.5 98.9L335.0 100.5L337.5 101.9L340.0 103.4L342.5 104.9L345.0 106.3L347.5 107.7L350.0 109.1L352.5 110.5L355.0 111.8L357.5 113.1L360.0 114.4L362.5 115.6L365.0 116.9L367.5 118.1L370.0 119.2L372.5 120.4L375.0 121.4L377.5 122.5L380.0 123.5L382.5 124.5L385.0 125.5L387.5 126.4L390.0 127.2L392.5 128.0L395.0 128.8L397.5 129.6L400.0 130.2L402.5 130.9L405.0 131.5L407.5 132.0L410.0 132.6L412.5 133.0L415.0 133.4L417.5 133.8L420.0 134.1L422.5 134.4L425.0 134.6L427.5 134.8L430.0 134.9L432.5 135.0L435.0 135.0L437.5 135.0L440.0 134.9L442.5 134.8L445.0 134.6L447.5 134.4L450.0 134.1L452.5 133.8L455.0 133.4L457.5 133.0L460.0 132.6L462.5 132.0L465.0 131.5L467.5 130.9L470.0 130.2L472.5 129.6L475.0 128.8L477.5 128.0L480.0 127.2L482.5 126.4L485.0 125.5L487.5 124.5L490.0 123.5L492.5 122.5L495.0 121.4L497.5 120.4L500.0 119.2L502.5 118.1L505.0 116.9L507.5 115.6L510.0 114.4L512.5 113.1L515.0 111.8L517.5 110.5L520.0 109.1L522.5 107.7L525.0 106.3L527.5 104.9L530.0 103.4L532.5 101.9L535.0 100.5L537.5 98.9L540.0 97.4L542.5 95.9L545.0 94.4L547.5 92.8L550.0 91.3L552.5 89.7L555.0 88.1L557.5 86.6L560.0 85.0" stroke="#2563eb" stroke-width="2.2"/>
<path d="M60.0 185.0L62.5 185.0L65.0 185.0L67.5 185.0L70.0 185.0L72.5 185.0L75.0 185.0L77.5 185.0L80.0 185.0L82.5 185.0L85.0 185.0L87.5 185.0L90.0 185.0L92.5 185.0L95.0 185.0L97.5 185.0L100.0 185.0L102.5 185.0L105.0 185.0L107.5 185.0L110.0 185.0L112.5 185.0L115.0 185.0L117.5 185.0L120.0 185.0L122.5 185.0L125.0 185.0L127.5 185.0L130.0 185.0L132.5 185.0L135.0 185.0L137.5 185.0L140.0 185.0L142.5 185.0L145.0 185.0L147.5 185.0L150.0 185.0L152.5 185.0L155.0 185.0L157.5 185.0L160.0 185.0L162.5 185.0L165.0 185.0L167.5 185.0L170.0 185.0L172.5 185.0L175.0 185.0L177.5 185.0L180.0 185.0L182.5 185.0L185.0 185.0L187.5 185.0L190.0 185.0L192.5 185.0L195.0 185.0L197.5 185.0L200.0 185.0L202.5 185.0L205.0 185.0L207.5 185.0L210.0 185.0L212.5 185.0L215.0 185.0L217.5 185.0L220.0 185.0L222.5 185.0L225.0 185.0L227.5 185.0L230.0 185.0L232.5 185.0L235.0 185.0L237.5 185.0L240.0 185.0L242.5 185.0L245.0 185.0L247.5 185.0L250.0 185.0L252.5 185.0L255.0 185.0L257.5 185.0L260.0 185.0L262.5 185.0L265.0 185.0L267.5 185.0L270.0 185.0L272.5 185.0L275.0 185.0L277.5 185.0L280.0 185.0L282.5 185.0L285.0 185.0L287.5 185.0L290.0 185.0L292.5 185.0L295.0 185.0L297.5 185.0L300.0 185.0L302.5 185.0L305.0 185.0L307.5 185.0L310.0 185.0L312.5 185.0L315.0 185.0L317.5 185.0L320.0 185.0L322.5 185.0L325.0 185.0L327.5 185.0L330.0 185.0L332.5 185.0L335.0 185.0L337.5 185.0L340.0 185.0L342.5 185.0L345.0 185.0L347.5 185.0L350.0 185.0L352.5 185.0L355.0 185.0L357.5 185.0L360.0 185.0L362.5 185.0L365.0 185.0L367.5 185.0L370.0 185.0L372.5 185.0L375.0 185.0L377.5 185.0L380.0 185.0L382.5 185.0L385.0 185.0L387.5 185.0L390.0 185.0L392.5 185.0L395.0 185.0L397.5 185.0L400.0 185.0L402.5 185.0L405.0 185.0L407.5 185.0L410.0 185.0L412.5 185.0L415.0 185.0L417.5 185.0L420.0 185.0L422.5 185.0L425.0 185.0L427.5 185.0L430.0 185.0L432.5 185.0L435.0 185.0L437.5 185.0L440.0 185.0L442.5 185.0L445.0 185.0L447.5 185.0L450.0 185.0L452.5 185.0L455.0 185.0L457.5 185.0L460.0 185.0L462.5 185.0L465.0 185.0L467.5 185.0L470.0 185.0L472.5 185.0L475.0 185.0L477.5 185.0L480.0 185.0L482.5 185.0L485.0 185.0L487.5 185.0L490.0 185.0L492.5 185.0L495.0 185.0L497.5 185.0L500.0 185.0L502.5 185.0L505.0 185.0L507.5 185.0L510.0 185.0L512.5 185.0L515.0 185.0L517.5 185.0L520.0 185.0L522.5 185.0L525.0 185.0L527.5 185.0L530.0 185.0L532.5 185.0L535.0 185.0L537.5 185.0L540.0 185.0L542.5 185.0L545.0 185.0L547.5 185.0L550.0 185.0L552.5 185.0L555.0 185.0L557.5 185.0L560.0 185.0" stroke="#dc2626" stroke-width="2.2"/>
<text x="52" y="89" text-anchor="end" fill="currentColor" stroke="none">5 A</text>
<text x="52" y="139" text-anchor="end" fill="currentColor" stroke="none">0</text>
<text x="52" y="189" text-anchor="end" fill="currentColor" stroke="none">5 A</text>
<text x="560" y="23" text-anchor="end" fill="#64748b" stroke="none">5 A standing current</text>
<text x="60" y="213" text-anchor="start" fill="currentColor" stroke="none" font-weight="bold">Push-pull</text>
<path d="M60 325H560M60 245H560M60 405H560" stroke-width="0.8" opacity="0.35"/>
<path d="M60.0 285.0L62.5 283.7L65.0 282.5L67.5 281.2L70.0 280.0L72.5 278.7L75.0 277.5L77.5 276.3L80.0 275.1L82.5 273.8L85.0 272.6L87.5 271.5L90.0 270.3L92.5 269.1L95.0 268.0L97.5 266.8L100.0 265.7L102.5 264.6L105.0 263.6L107.5 262.5L110.0 261.5L112.5 260.5L115.0 259.5L117.5 258.5L120.0 257.6L122.5 256.7L125.0 255.8L127.5 255.0L130.0 254.2L132.5 253.4L135.0 252.6L137.5 251.9L140.0 251.2L142.5 250.6L145.0 249.9L147.5 249.4L150.0 248.8L152.5 248.3L155.0 247.8L157.5 247.4L160.0 247.0L162.5 246.6L165.0 246.3L167.5 246.0L170.0 245.7L172.5 245.5L175.0 245.3L177.5 245.2L180.0 245.1L182.5 245.0L185.0 245.0L187.5 245.0L190.0 245.1L192.5 245.2L195.0 245.3L197.5 245.5L200.0 245.7L202.5 246.0L205.0 246.3L207.5 246.6L210.0 247.0L212.5 247.4L215.0 247.8L217.5 248.3L220.0 248.8L222.5 249.4L225.0 249.9L227.5 250.6L230.0 251.2L232.5 251.9L235.0 252.6L237.5 253.4L240.0 254.2L242.5 255.0L245.0 255.8L247.5 256.7L250.0 257.6L252.5 258.5L255.0 259.5L257.5 260.5L260.0 261.5L262.5 262.5L265.0 263.6L267.5 264.6L270.0 265.7L272.5 266.8L275.0 268.0L277.5 269.1L280.0 270.3L282.5 271.5L285.0 272.6L287.5 273.8L290.0 275.1L292.5 276.3L295.0 277.5L297.5 278.7L300.0 280.0L302.5 281.2L305.0 282.5L307.5 283.7L310.0 285.0L312.5 286.3L315.0 287.5L317.5 288.8L320.0 290.0L322.5 291.3L325.0 292.5L327.5 293.7L330.0 294.9L332.5 296.2L335.0 297.4L337.5 298.5L340.0 299.7L342.5 300.9L345.0 302.0L347.5 303.2L350.0 304.3L352.5 305.4L355.0 306.4L357.5 307.5L360.0 308.5L362.5 309.5L365.0 310.5L367.5 311.5L370.0 312.4L372.5 313.3L375.0 314.2L377.5 315.0L380.0 315.8L382.5 316.6L385.0 317.4L387.5 318.1L390.0 318.8L392.5 319.4L395.0 320.1L397.5 320.6L400.0 321.2L402.5 321.7L405.0 322.2L407.5 322.6L410.0 323.0L412.5 323.4L415.0 323.7L417.5 324.0L420.0 324.3L422.5 324.5L425.0 324.7L427.5 324.8L430.0 324.9L432.5 325.0L435.0 325.0L437.5 325.0L440.0 324.9L442.5 324.8L445.0 324.7L447.5 324.5L450.0 324.3L452.5 324.0L455.0 323.7L457.5 323.4L460.0 323.0L462.5 322.6L465.0 322.2L467.5 321.7L470.0 321.2L472.5 320.6L475.0 320.1L477.5 319.4L480.0 318.8L482.5 318.1L485.0 317.4L487.5 316.6L490.0 315.8L492.5 315.0L495.0 314.2L497.5 313.3L500.0 312.4L502.5 311.5L505.0 310.5L507.5 309.5L510.0 308.5L512.5 307.5L515.0 306.4L517.5 305.4L520.0 304.3L522.5 303.2L525.0 302.0L527.5 300.9L530.0 299.7L532.5 298.5L535.0 297.4L537.5 296.2L540.0 294.9L542.5 293.7L545.0 292.5L547.5 291.3L550.0 290.0L552.5 288.8L555.0 287.5L557.5 286.3L560.0 285.0" stroke="#2563eb" stroke-width="2.2"/>
<path d="M60.0 365.0L62.5 363.7L65.0 362.5L67.5 361.2L70.0 360.0L72.5 358.7L75.0 357.5L77.5 356.3L80.0 355.1L82.5 353.8L85.0 352.6L87.5 351.5L90.0 350.3L92.5 349.1L95.0 348.0L97.5 346.8L100.0 345.7L102.5 344.6L105.0 343.6L107.5 342.5L110.0 341.5L112.5 340.5L115.0 339.5L117.5 338.5L120.0 337.6L122.5 336.7L125.0 335.8L127.5 335.0L130.0 334.2L132.5 333.4L135.0 332.6L137.5 331.9L140.0 331.2L142.5 330.6L145.0 329.9L147.5 329.4L150.0 328.8L152.5 328.3L155.0 327.8L157.5 327.4L160.0 327.0L162.5 326.6L165.0 326.3L167.5 326.0L170.0 325.7L172.5 325.5L175.0 325.3L177.5 325.2L180.0 325.1L182.5 325.0L185.0 325.0L187.5 325.0L190.0 325.1L192.5 325.2L195.0 325.3L197.5 325.5L200.0 325.7L202.5 326.0L205.0 326.3L207.5 326.6L210.0 327.0L212.5 327.4L215.0 327.8L217.5 328.3L220.0 328.8L222.5 329.4L225.0 329.9L227.5 330.6L230.0 331.2L232.5 331.9L235.0 332.6L237.5 333.4L240.0 334.2L242.5 335.0L245.0 335.8L247.5 336.7L250.0 337.6L252.5 338.5L255.0 339.5L257.5 340.5L260.0 341.5L262.5 342.5L265.0 343.6L267.5 344.6L270.0 345.7L272.5 346.8L275.0 348.0L277.5 349.1L280.0 350.3L282.5 351.5L285.0 352.6L287.5 353.8L290.0 355.1L292.5 356.3L295.0 357.5L297.5 358.7L300.0 360.0L302.5 361.2L305.0 362.5L307.5 363.7L310.0 365.0L312.5 366.3L315.0 367.5L317.5 368.8L320.0 370.0L322.5 371.3L325.0 372.5L327.5 373.7L330.0 374.9L332.5 376.2L335.0 377.4L337.5 378.5L340.0 379.7L342.5 380.9L345.0 382.0L347.5 383.2L350.0 384.3L352.5 385.4L355.0 386.4L357.5 387.5L360.0 388.5L362.5 389.5L365.0 390.5L367.5 391.5L370.0 392.4L372.5 393.3L375.0 394.2L377.5 395.0L380.0 395.8L382.5 396.6L385.0 397.4L387.5 398.1L390.0 398.8L392.5 399.4L395.0 400.1L397.5 400.6L400.0 401.2L402.5 401.7L405.0 402.2L407.5 402.6L410.0 403.0L412.5 403.4L415.0 403.7L417.5 404.0L420.0 404.3L422.5 404.5L425.0 404.7L427.5 404.8L430.0 404.9L432.5 405.0L435.0 405.0L437.5 405.0L440.0 404.9L442.5 404.8L445.0 404.7L447.5 404.5L450.0 404.3L452.5 404.0L455.0 403.7L457.5 403.4L460.0 403.0L462.5 402.6L465.0 402.2L467.5 401.7L470.0 401.2L472.5 400.6L475.0 400.1L477.5 399.4L480.0 398.8L482.5 398.1L485.0 397.4L487.5 396.6L490.0 395.8L492.5 395.0L495.0 394.2L497.5 393.3L500.0 392.4L502.5 391.5L505.0 390.5L507.5 389.5L510.0 388.5L512.5 387.5L515.0 386.4L517.5 385.4L520.0 384.3L522.5 383.2L525.0 382.0L527.5 380.9L530.0 379.7L532.5 378.5L535.0 377.4L537.5 376.2L540.0 374.9L542.5 373.7L545.0 372.5L547.5 371.3L550.0 370.0L552.5 368.8L555.0 367.5L557.5 366.3L560.0 365.0" stroke="#dc2626" stroke-width="2.2"/>
<text x="52" y="249" text-anchor="end" fill="currentColor" stroke="none">5 A</text>
<text x="52" y="329" text-anchor="end" fill="currentColor" stroke="none">0</text>
<text x="52" y="409" text-anchor="end" fill="currentColor" stroke="none">5 A</text>
<text x="560" y="213" text-anchor="end" fill="#64748b" stroke="none">2.5 A standing current</text>
<text x="60" y="425" text-anchor="start" fill="#2563eb" stroke="none">Upper device</text>
<text x="150" y="425" text-anchor="start" fill="#dc2626" stroke="none">Lower device (drawn downward)</text>
<text x="560" y="425" text-anchor="end" fill="currentColor" stroke="none">One cycle</text>
</svg>
{{< /circuit >}}

A push-pull pair also cancels much of its own even-order curvature, as [Understanding Distortion]({{< relref "understanding-distortion" >}}) explains. A single-ended stage has nothing to cancel against, so its distortion is mostly 2nd harmonic.

## The Bill

The supply sees a constant current. Its power is the full rail-to-rail voltage times the standing current, whatever the signal is doing:

$$P_{supply} = 2 \times V_{rail} \times I_{standing}$$

| | Single-ended | Push-pull |
|---|--------------|-----------|
| Standing current | 5 A | 2.5 A |
| Power from the supply, always | 450 W | 225 W |
| Heat with no signal | 450 W | 225 W |
| Heat while delivering 100 W | 350 W | 125 W |
| Efficiency at 100 W | 22% | 44% |
| Best possible, output reaching the rails | 25% | 50% |

These are for **one channel**. In the single-ended case the heat is shared between the transistor and the current source.

The last two rows are the same circuits with and without the 5 V of headroom. The 25% limit is the one given in the *EE Notebook* section *Power Amplifier Evolution*. The other figure often quoted, 50%, applies to push-pull or to a stage with a transformer or inductor in place of the current source.

{{< circuit caption="Calculated heat in the output stage of one channel. Class A is hottest when silent, and barely changes until the output is large. Ideal Class B is shown for comparison." >}}
<svg viewBox="0 0 600 360" width="600" role="img" aria-label="Heat against output power: Single-ended Class A, Push-pull Class A, Class B" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M70 40V280M233 40V280M397 40V280M560 40V280M70 280H560M70 232H560M70 184H560M70 136H560M70 88H560M70 40H560" stroke-width="0.6" opacity="0.3"/>
<path d="M70.0 64.0L73.3 64.1L76.5 64.1L79.8 64.1L83.1 64.1L86.3 64.1L89.6 64.1L92.9 64.1L96.1 64.1L99.4 64.1L102.7 64.1L105.9 64.1L109.2 64.1L112.5 64.1L115.7 64.1L119.0 64.1L122.3 64.1L125.5 64.1L128.8 64.1L132.1 64.1L135.3 64.1L138.6 64.1L141.9 64.1L145.1 64.1L148.4 64.1L151.7 64.2L154.9 64.2L158.2 64.2L161.5 64.2L164.7 64.2L168.0 64.2L171.3 64.2L174.5 64.2L177.8 64.2L181.1 64.2L184.3 64.2L187.6 64.3L190.9 64.3L194.1 64.3L197.4 64.3L200.7 64.3L203.9 64.3L207.2 64.3L210.5 64.3L213.7 64.4L217.0 64.4L220.3 64.4L223.5 64.4L226.8 64.4L230.1 64.5L233.3 64.5L236.6 64.5L239.9 64.5L243.1 64.6L246.4 64.6L249.7 64.6L252.9 64.6L256.2 64.7L259.5 64.7L262.7 64.7L266.0 64.8L269.3 64.8L272.5 64.8L275.8 64.9L279.1 64.9L282.3 65.0L285.6 65.0L288.9 65.1L292.1 65.1L295.4 65.2L298.7 65.2L301.9 65.3L305.2 65.3L308.5 65.4L311.7 65.4L315.0 65.5L318.3 65.6L321.5 65.7L324.8 65.7L328.1 65.8L331.3 65.9L334.6 66.0L337.9 66.1L341.1 66.2L344.4 66.3L347.7 66.4L350.9 66.5L354.2 66.6L357.5 66.8L360.7 66.9L364.0 67.0L367.3 67.2L370.5 67.3L373.8 67.5L377.1 67.6L380.3 67.8L383.6 68.0L386.9 68.2L390.1 68.4L393.4 68.6L396.7 68.8L399.9 69.0L403.2 69.3L406.5 69.5L409.7 69.8L413.0 70.0L416.3 70.3L419.5 70.6L422.8 70.9L426.1 71.3L429.3 71.6L432.6 72.0L435.9 72.3L439.1 72.7L442.4 73.1L445.7 73.6L448.9 74.0L452.2 74.5L455.5 75.0L458.7 75.5L462.0 76.1L465.3 76.6L468.5 77.2L471.8 77.8L475.1 78.5L478.3 79.2L481.6 79.9L484.9 80.6L488.1 81.4L491.4 82.2L494.7 83.1L497.9 84.0L501.2 85.0L504.5 85.9L507.7 87.0L511.0 88.1L514.3 89.2L517.5 90.4L520.8 91.6L524.1 92.9L527.3 94.3L530.6 95.7L533.9 97.2L537.1 98.8L540.4 100.4L543.7 102.1L546.9 103.9L550.2 105.8L553.5 107.8L556.7 109.8L560.0 112.0" stroke="#dc2626" stroke-width="2.2"/>
<path d="M70.0 172.0L73.3 172.1L76.5 172.1L79.8 172.1L83.1 172.1L86.3 172.1L89.6 172.1L92.9 172.1L96.1 172.1L99.4 172.1L102.7 172.1L105.9 172.1L109.2 172.1L112.5 172.1L115.7 172.1L119.0 172.1L122.3 172.1L125.5 172.1L128.8 172.1L132.1 172.1L135.3 172.1L138.6 172.1L141.9 172.1L145.1 172.1L148.4 172.1L151.7 172.2L154.9 172.2L158.2 172.2L161.5 172.2L164.7 172.2L168.0 172.2L171.3 172.2L174.5 172.2L177.8 172.2L181.1 172.2L184.3 172.2L187.6 172.3L190.9 172.3L194.1 172.3L197.4 172.3L200.7 172.3L203.9 172.3L207.2 172.3L210.5 172.3L213.7 172.4L217.0 172.4L220.3 172.4L223.5 172.4L226.8 172.4L230.1 172.5L233.3 172.5L236.6 172.5L239.9 172.5L243.1 172.6L246.4 172.6L249.7 172.6L252.9 172.6L256.2 172.7L259.5 172.7L262.7 172.7L266.0 172.8L269.3 172.8L272.5 172.8L275.8 172.9L279.1 172.9L282.3 173.0L285.6 173.0L288.9 173.1L292.1 173.1L295.4 173.2L298.7 173.2L301.9 173.3L305.2 173.3L308.5 173.4L311.7 173.4L315.0 173.5L318.3 173.6L321.5 173.7L324.8 173.7L328.1 173.8L331.3 173.9L334.6 174.0L337.9 174.1L341.1 174.2L344.4 174.3L347.7 174.4L350.9 174.5L354.2 174.6L357.5 174.8L360.7 174.9L364.0 175.0L367.3 175.2L370.5 175.3L373.8 175.5L377.1 175.6L380.3 175.8L383.6 176.0L386.9 176.2L390.1 176.4L393.4 176.6L396.7 176.8L399.9 177.0L403.2 177.3L406.5 177.5L409.7 177.8L413.0 178.0L416.3 178.3L419.5 178.6L422.8 178.9L426.1 179.3L429.3 179.6L432.6 180.0L435.9 180.3L439.1 180.7L442.4 181.1L445.7 181.6L448.9 182.0L452.2 182.5L455.5 183.0L458.7 183.5L462.0 184.1L465.3 184.6L468.5 185.2L471.8 185.8L475.1 186.5L478.3 187.2L481.6 187.9L484.9 188.6L488.1 189.4L491.4 190.2L494.7 191.1L497.9 192.0L501.2 193.0L504.5 193.9L507.7 195.0L511.0 196.1L514.3 197.2L517.5 198.4L520.8 199.6L524.1 200.9L527.3 202.3L530.6 203.7L533.9 205.2L537.1 206.8L540.4 208.4L543.7 210.1L546.9 211.9L550.2 213.8L553.5 215.8L556.7 217.8L560.0 220.0" stroke="#2563eb" stroke-width="2.2"/>
<path d="M70.0 277.9L73.3 277.8L76.5 277.8L79.8 277.7L83.1 277.7L86.3 277.6L89.6 277.6L92.9 277.5L96.1 277.5L99.4 277.4L102.7 277.3L105.9 277.3L109.2 277.2L112.5 277.2L115.7 277.1L119.0 277.0L122.3 277.0L125.5 276.9L128.8 276.8L132.1 276.7L135.3 276.7L138.6 276.6L141.9 276.5L145.1 276.4L148.4 276.4L151.7 276.3L154.9 276.2L158.2 276.1L161.5 276.0L164.7 275.9L168.0 275.9L171.3 275.8L174.5 275.7L177.8 275.6L181.1 275.5L184.3 275.4L187.6 275.3L190.9 275.2L194.1 275.1L197.4 275.0L200.7 274.8L203.9 274.7L207.2 274.6L210.5 274.5L213.7 274.4L217.0 274.3L220.3 274.1L223.5 274.0L226.8 273.9L230.1 273.7L233.3 273.6L236.6 273.5L239.9 273.3L243.1 273.2L246.4 273.0L249.7 272.9L252.9 272.7L256.2 272.6L259.5 272.4L262.7 272.3L266.0 272.1L269.3 271.9L272.5 271.8L275.8 271.6L279.1 271.4L282.3 271.2L285.6 271.1L288.9 270.9L292.1 270.7L295.4 270.5L298.7 270.3L301.9 270.1L305.2 269.9L308.5 269.7L311.7 269.5L315.0 269.3L318.3 269.1L321.5 268.9L324.8 268.6L328.1 268.4L331.3 268.2L334.6 268.0L337.9 267.7L341.1 267.5L344.4 267.3L347.7 267.0L350.9 266.8L354.2 266.5L357.5 266.3L360.7 266.0L364.0 265.8L367.3 265.5L370.5 265.2L373.8 265.0L377.1 264.7L380.3 264.4L383.6 264.2L386.9 263.9L390.1 263.6L393.4 263.3L396.7 263.1L399.9 262.8L403.2 262.5L406.5 262.2L409.7 261.9L413.0 261.6L416.3 261.4L419.5 261.1L422.8 260.8L426.1 260.5L429.3 260.2L432.6 260.0L435.9 259.7L439.1 259.4L442.4 259.1L445.7 258.9L448.9 258.6L452.2 258.3L455.5 258.1L458.7 257.8L462.0 257.6L465.3 257.4L468.5 257.1L471.8 256.9L475.1 256.7L478.3 256.5L481.6 256.3L484.9 256.2L488.1 256.0L491.4 255.9L494.7 255.7L497.9 255.6L501.2 255.5L504.5 255.5L507.7 255.4L511.0 255.4L514.3 255.4L517.5 255.4L520.8 255.5L524.1 255.6L527.3 255.7L530.6 255.8L533.9 256.0L537.1 256.3L540.4 256.5L543.7 256.8L546.9 257.2L550.2 257.6L553.5 258.1L556.7 258.6L560.0 259.2" stroke="#64748b" stroke-width="2.2" stroke-dasharray="6 4"/>
<text x="62" y="284" text-anchor="end" fill="currentColor" stroke="none">0 W</text>
<text x="62" y="236" text-anchor="end" fill="currentColor" stroke="none">100 W</text>
<text x="62" y="188" text-anchor="end" fill="currentColor" stroke="none">200 W</text>
<text x="62" y="140" text-anchor="end" fill="currentColor" stroke="none">300 W</text>
<text x="62" y="92" text-anchor="end" fill="currentColor" stroke="none">400 W</text>
<text x="62" y="44" text-anchor="end" fill="currentColor" stroke="none">500 W</text>
<text x="70" y="298" text-anchor="middle" fill="currentColor" stroke="none">0.1 W</text>
<text x="233" y="298" text-anchor="middle" fill="currentColor" stroke="none">1 W</text>
<text x="397" y="298" text-anchor="middle" fill="currentColor" stroke="none">10 W</text>
<text x="560" y="298" text-anchor="middle" fill="currentColor" stroke="none">100 W</text>
<text x="70" y="26" text-anchor="start" fill="currentColor" stroke="none">Heat in the output stage</text>
<text x="315" y="320" text-anchor="middle" fill="currentColor" stroke="none">Output power into 8 Ω</text>
<text x="70" y="345" text-anchor="start" fill="#dc2626" stroke="none">Single-ended Class A</text>
<text x="254" y="345" text-anchor="start" fill="#2563eb" stroke="none">Push-pull Class A</text>
<text x="419" y="345" text-anchor="start" fill="#64748b" stroke="none">Class B</text>
</svg>
{{< /circuit >}}

The curve runs backward from what intuition suggests. **A Class A amplifier is hottest when it is playing nothing.** Power sent to the loudspeaker is power the output devices no longer have to turn into heat.

At 1 W, a reasonably loud level in many rooms, the push-pull stage draws 225 W to deliver 1 W. That is 0.4% efficiency.

### What the Heat Demands

Suppose the heatsink may run 40 °C above the room. Shedding 225 W then needs:

$$R_{th} = \frac{40}{225} = 0.18 \text{ °C/W}$$

That is a very large heatsink or a fan, for each channel. The single-ended stage needs 0.09 °C/W, a heatsink twice as effective.

This is why Class A amplifiers tend to have modest power ratings. Scaled to 10 W into 8 Ω, a 12.6 V, 1.6 A peak, a push-pull stage on assumed ±17 V rails needs 0.8 A of standing current and gives off about 27 W. That is a manageable project, and it is why this book's Class A design is a low-power one.

*Continues in [Thermal Engineering]({{< relref "thermal-engineering" >}}) and [Designing a Class A Amplifier]({{< relref "designing-a-class-a-amplifier" >}}).*

## Setting the Standing Current

Bias matters more here than in any other class, because the standing current *is* the design. Too little, and the stage leaves Class A before full power. Too much, and heat is wasted for no gain.

It must also stay put. A transistor's base-emitter voltage falls about 2 mV for each degree of warming, so a fixed bias voltage allows the current to climb as the stage heats up. There are two main defenses:

- **Set the current, not the voltage** — a circuit that senses the current across a small resistor and holds it constant does not care much about temperature. The current source in the single-ended stage does this naturally.
- **Add emitter resistors and thermal tracking** — the method used in Class AB, described in [Class AB]({{< relref "class-ab" >}}).

A slow start is normal. Large heatsinks can take half an hour or more to settle, so the standing current should be set only after a full warm-up and then checked again.

## What It Buys

- **No crossover region** — neither device ever stops, so there is no handover to get wrong. This is the main benefit.
- **Distortion that falls with level** — what curvature there is comes from a smooth curve, so it shrinks as the signal does. Quiet passages are the cleanest, the opposite of an underbiased Class B stage.
- **Steady conditions** — the supply current is constant, so the rails do not sag with the music. Temperature changes less with the signal as well.

It does not remove the need for the rest of the amplifier's design. The transistors still follow exponential curves, the supply still has ripple, and the output impedance is still not zero. A Class A amplifier without enough feedback can easily measure worse than a careful Class AB amplifier with it.

The constant supply current also has a cost. The reservoir capacitors are drained at full rate all the time. Using the estimate from [What Makes It Hard?]({{< relref "what-makes-it-hard" >}}), 2.5 A drawn from 10,000 µF for 8.3 ms causes about 2 V of ripple, even in silence.

## When the Load Asks for More

The standing current was chosen for 8 Ω. Into 4 Ω, 40 V would need 10 A, and the two circuits respond differently:

| | Into 4 Ω |
|---|----------|
| Single-ended, 5 A | The current source cannot pull more than 5 A. The negative half clips at 20 V, about 50 W |
| Push-pull, 2.5 A | One device turns off beyond 5 A, and the other carries on alone. The stage continues in Class AB |

So a push-pull stage degrades gently and a single-ended one hits a wall on one side. Real loudspeakers dip below their nominal impedance, as [Understanding the Load]({{< relref "understanding-the-load" >}}) shows, so the standing current has to be chosen for the dip or the exit from Class A accepted.

## Class A Is in Every Amplifier

None of the three case studies has a Class A output stage. All three contain Class A stages.

The input pair and the [voltage amplification stage]({{< relref "voltage-amplification-stage" >}}) of a conventional amplifier conduct all the time. At a few milliamps, the efficiency does not matter. For example, 5 mA from a 90 V supply is 0.45 W, a fair price for never crossing over in the stages that set the accuracy of everything else.

The question is therefore not whether to use Class A, but how far toward the output to carry it. The last stage is where the current becomes amps and the cost becomes serious.

## When It Goes Wrong

> **Hazard:** These checks are made on a live amplifier with its rails exposed. Heatsinks may be hot enough to burn, and in some designs the transistor cases are at rail voltage. Read [Electrical Safety]({{< relref "electrical-safety" >}}) and [Bring-Up and Troubleshooting]({{< relref "bring-up-and-troubleshooting" >}}) first.

| Symptom | Likely cause, and why | What to measure |
|---------|-----------------------|-----------------|
| Runs cooler than it used to, and distorts when loud | Standing current has fallen, so one side turns off early | Voltage across each emitter or sensing resistor after full warm-up, compared with the specification |
| Hotter than normal, and still climbing | Standing current rising with temperature; the control circuit or its thermal contact has failed | **Switch off** if the current does not level out. Then check the bias circuit and its mounting |
| Clips on one half of the wave only | In a single-ended stage, a current source set too low or failing | Output on an oscilloscope into a dummy load; current source value |
| Hum that is present even in silence | Constant heavy current makes supply ripple large; aged reservoir capacitors make it larger | Ripple on both rails, against the other channel |
| Dried-out capacitors and darkened boards near the heatsinks | Years of continuous heat | Capacitor value and equivalent series resistance, with power off and capacitors discharged |

The last row is typical of the class. A Class A amplifier is always at its hottest, so its parts age whenever it is switched on, not only when it is played.

## The Pressure It Creates

At 1 W out, 225 W goes in. Almost all of it keeps devices conducting during the half of each cycle when they are not needed.

The obvious improvement is to let each device rest for that half. That saves most of the heat and introduces the most famous defect in audio amplifiers.

*Continues in [Class B]({{< relref "class-b" >}}).*

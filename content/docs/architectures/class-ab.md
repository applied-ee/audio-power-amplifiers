---
title: "Class AB"
weight: 30
---
{{< katex >}}{{< /katex >}}

# Class AB

In a relay race, the baton passes cleanly because the next runner starts moving before it arrives. For a few strides, both are running.

Class AB applies that to an output stage. A small standing current keeps both devices slightly on, so that each is already working when its turn comes. The gap of [Class B]({{< relref "class-b" >}}) closes, and most of the efficiency survives. Nearly every conventional solid-state hi-fi amplifier works this way, including the Marantz and the Onkyo.

The idea is simple. Choosing the current, and holding it there while the transistors change temperature, is the hard part.

The conditions are the same as elsewhere in this part: 100 W into 8 Ω from ±45 V rails. Values are calculated from idealized devices unless marked *published*. None are measurements. The script is in `tools/architectures/`.

## Closing the Gap

{{< circuit caption="A simplified Class AB output stage. The bias voltage keeps both devices slightly on, and the emitter resistors help to steady the current." >}}
<svg viewBox="0 0 460 390" width="460" role="img" aria-label="Class AB output stage: a complementary pair with a bias voltage between the bases and an emitter resistor in each half" fill="none" stroke="currentColor" stroke-width="1.6" font-family="Helvetica,Arial,sans-serif" font-size="13">
  <path d="M216 50h44"/><text x="238" y="42" text-anchor="middle" fill="currentColor" stroke="none">+45 V</text>
  <path d="M238 50V70"/>
  <circle cx="230" cy="100" r="19"/><path d="M200 100H224M224 89V111M224 95L238 86V70M224 105L238 114V130"/><path d="M238 114l-8 -1l4 -6z" fill="currentColor"/>
  <rect x="230" y="130" width="16" height="40"/>
  <path d="M238 170V210M238 190H340"/>
  <circle cx="238" cy="190" r="3" fill="currentColor" stroke="none"/>
  <rect x="230" y="210" width="16" height="40"/>
  <path d="M340 190v20M340 250v20"/><rect x="332" y="210" width="16" height="40"/><path d="M328 270h24M333 275h14M337 280h6"/><text x="354" y="235" text-anchor="start" fill="currentColor" stroke="none">8 Ω</text>
  <circle cx="230" cy="280" r="19"/><path d="M200 280H224M224 269V291M224 275L238 266V250M224 285L238 294V310"/><path d="M225 274.5l8 -1l-4 -6z" fill="currentColor"/>
  <path d="M238 310V340"/>
  <path d="M216 340h44"/><text x="238" y="358" text-anchor="middle" fill="currentColor" stroke="none">−45 V</text>
  <path d="M200 100H160V150M160 230V280H200M90 190H132"/>
  <rect x="132" y="150" width="56" height="80" stroke="#2563eb"/>
  <text x="160" y="186" text-anchor="middle" fill="#2563eb" stroke="none">Bias</text>
  <text x="160" y="204" text-anchor="middle" fill="#2563eb" stroke="none">voltage</text>
  <text x="48" y="194" text-anchor="start" fill="currentColor" stroke="none">Input</text>
  <text x="254" y="154" text-anchor="start" fill="currentColor" stroke="none">0.22 Ω</text>
  <text x="254" y="234" text-anchor="start" fill="currentColor" stroke="none">0.22 Ω</text>
</svg>
{{< /circuit >}}

Two things have been added to Class B:

- **A bias voltage between the bases** — about 1.2 V, enough to bring both devices to the edge of conduction. It is usually made by a [VBE multiplier]({{< relref "bias-networks" >}}), a transistor and a few resistors that act as an adjustable voltage source.
- **An emitter resistor in each half** — typically between 0.1 Ω and 0.5 Ω. It resists changes in current, and it gives a convenient place to measure the current.

The current that flows with no signal is the **quiescent current**.

{{< circuit caption="Calculated device currents with 118 mA of quiescent current. At 100 W the stage looks like Class B. At 10 mW neither device turns off, and it is Class A." >}}
<svg viewBox="0 0 600 535" width="600" role="img" aria-label="Class AB device currents: at 100 watts each device handles one half, but at 10 milliwatts both conduct throughout" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<text x="60" y="23" text-anchor="start" fill="currentColor" stroke="none" font-weight="bold">Large signal: 100 W into 8 Ω</text>
<path d="M60 135H560M60 35H560M60 235H560" stroke-width="0.8" opacity="0.35"/>
<path d="M60.0 132.7L62.5 130.8L65.0 128.4L67.5 125.5L70.0 122.5L72.5 119.4L75.0 116.3L77.5 113.3L80.0 110.2L82.5 107.2L85.0 104.2L87.5 101.2L90.0 98.3L92.5 95.4L95.0 92.5L97.5 89.7L100.0 87.0L102.5 84.2L105.0 81.6L107.5 78.9L110.0 76.4L112.5 73.9L115.0 71.4L117.5 69.0L120.0 66.7L122.5 64.4L125.0 62.3L127.5 60.1L130.0 58.1L132.5 56.1L135.0 54.3L137.5 52.5L140.0 50.7L142.5 49.1L145.0 47.5L147.5 46.1L150.0 44.7L152.5 43.4L155.0 42.2L157.5 41.1L160.0 40.1L162.5 39.1L165.0 38.3L167.5 37.6L170.0 36.9L172.5 36.4L175.0 36.0L177.5 35.6L180.0 35.4L182.5 35.2L185.0 35.2L187.5 35.2L190.0 35.4L192.5 35.6L195.0 36.0L197.5 36.4L200.0 36.9L202.5 37.6L205.0 38.3L207.5 39.1L210.0 40.1L212.5 41.1L215.0 42.2L217.5 43.4L220.0 44.7L222.5 46.1L225.0 47.5L227.5 49.1L230.0 50.7L232.5 52.5L235.0 54.3L237.5 56.1L240.0 58.1L242.5 60.1L245.0 62.3L247.5 64.4L250.0 66.7L252.5 69.0L255.0 71.4L257.5 73.9L260.0 76.4L262.5 78.9L265.0 81.6L267.5 84.2L270.0 87.0L272.5 89.7L275.0 92.5L277.5 95.4L280.0 98.3L282.5 101.2L285.0 104.2L287.5 107.2L290.0 110.2L292.5 113.3L295.0 116.3L297.5 119.4L300.0 122.5L302.5 125.5L305.0 128.4L307.5 130.8L310.0 132.6L312.5 134.0L315.0 134.7L317.5 134.9L320.0 135.0L322.5 135.0L325.0 135.0L327.5 135.0L330.0 135.0L332.5 135.0L335.0 135.0L337.5 135.0L340.0 135.0L342.5 135.0L345.0 135.0L347.5 135.0L350.0 135.0L352.5 135.0L355.0 135.0L357.5 135.0L360.0 135.0L362.5 135.0L365.0 135.0L367.5 135.0L370.0 135.0L372.5 135.0L375.0 135.0L377.5 135.0L380.0 135.0L382.5 135.0L385.0 135.0L387.5 135.0L390.0 135.0L392.5 135.0L395.0 135.0L397.5 135.0L400.0 135.0L402.5 135.0L405.0 135.0L407.5 135.0L410.0 135.0L412.5 135.0L415.0 135.0L417.5 135.0L420.0 135.0L422.5 135.0L425.0 135.0L427.5 135.0L430.0 135.0L432.5 135.0L435.0 135.0L437.5 135.0L440.0 135.0L442.5 135.0L445.0 135.0L447.5 135.0L450.0 135.0L452.5 135.0L455.0 135.0L457.5 135.0L460.0 135.0L462.5 135.0L465.0 135.0L467.5 135.0L470.0 135.0L472.5 135.0L475.0 135.0L477.5 135.0L480.0 135.0L482.5 135.0L485.0 135.0L487.5 135.0L490.0 135.0L492.5 135.0L495.0 135.0L497.5 135.0L500.0 135.0L502.5 135.0L505.0 135.0L507.5 135.0L510.0 135.0L512.5 135.0L515.0 135.0L517.5 135.0L520.0 135.0L522.5 135.0L525.0 135.0L527.5 135.0L530.0 135.0L532.5 135.0L535.0 135.0L537.5 135.0L540.0 135.0L542.5 135.0L545.0 135.0L547.5 135.0L550.0 135.0L552.5 134.9L555.0 134.7L557.5 134.0L560.0 132.7" stroke="#2563eb" stroke-width="2.2"/>
<path d="M60.0 137.3L62.5 136.0L65.0 135.3L67.5 135.1L70.0 135.0L72.5 135.0L75.0 135.0L77.5 135.0L80.0 135.0L82.5 135.0L85.0 135.0L87.5 135.0L90.0 135.0L92.5 135.0L95.0 135.0L97.5 135.0L100.0 135.0L102.5 135.0L105.0 135.0L107.5 135.0L110.0 135.0L112.5 135.0L115.0 135.0L117.5 135.0L120.0 135.0L122.5 135.0L125.0 135.0L127.5 135.0L130.0 135.0L132.5 135.0L135.0 135.0L137.5 135.0L140.0 135.0L142.5 135.0L145.0 135.0L147.5 135.0L150.0 135.0L152.5 135.0L155.0 135.0L157.5 135.0L160.0 135.0L162.5 135.0L165.0 135.0L167.5 135.0L170.0 135.0L172.5 135.0L175.0 135.0L177.5 135.0L180.0 135.0L182.5 135.0L185.0 135.0L187.5 135.0L190.0 135.0L192.5 135.0L195.0 135.0L197.5 135.0L200.0 135.0L202.5 135.0L205.0 135.0L207.5 135.0L210.0 135.0L212.5 135.0L215.0 135.0L217.5 135.0L220.0 135.0L222.5 135.0L225.0 135.0L227.5 135.0L230.0 135.0L232.5 135.0L235.0 135.0L237.5 135.0L240.0 135.0L242.5 135.0L245.0 135.0L247.5 135.0L250.0 135.0L252.5 135.0L255.0 135.0L257.5 135.0L260.0 135.0L262.5 135.0L265.0 135.0L267.5 135.0L270.0 135.0L272.5 135.0L275.0 135.0L277.5 135.0L280.0 135.0L282.5 135.0L285.0 135.0L287.5 135.0L290.0 135.0L292.5 135.0L295.0 135.0L297.5 135.0L300.0 135.0L302.5 135.1L305.0 135.3L307.5 136.0L310.0 137.3L312.5 139.2L315.0 141.6L317.5 144.5L320.0 147.5L322.5 150.6L325.0 153.7L327.5 156.7L330.0 159.8L332.5 162.8L335.0 165.8L337.5 168.8L340.0 171.7L342.5 174.6L345.0 177.5L347.5 180.3L350.0 183.0L352.5 185.8L355.0 188.4L357.5 191.1L360.0 193.6L362.5 196.1L365.0 198.6L367.5 201.0L370.0 203.3L372.5 205.6L375.0 207.7L377.5 209.9L380.0 211.9L382.5 213.9L385.0 215.7L387.5 217.5L390.0 219.3L392.5 220.9L395.0 222.5L397.5 223.9L400.0 225.3L402.5 226.6L405.0 227.8L407.5 228.9L410.0 229.9L412.5 230.9L415.0 231.7L417.5 232.4L420.0 233.1L422.5 233.6L425.0 234.0L427.5 234.4L430.0 234.6L432.5 234.8L435.0 234.8L437.5 234.8L440.0 234.6L442.5 234.4L445.0 234.0L447.5 233.6L450.0 233.1L452.5 232.4L455.0 231.7L457.5 230.9L460.0 229.9L462.5 228.9L465.0 227.8L467.5 226.6L470.0 225.3L472.5 223.9L475.0 222.5L477.5 220.9L480.0 219.3L482.5 217.5L485.0 215.7L487.5 213.9L490.0 211.9L492.5 209.9L495.0 207.7L497.5 205.6L500.0 203.3L502.5 201.0L505.0 198.6L507.5 196.1L510.0 193.6L512.5 191.1L515.0 188.4L517.5 185.8L520.0 183.0L522.5 180.3L525.0 177.5L527.5 174.6L530.0 171.7L532.5 168.8L535.0 165.8L537.5 162.8L540.0 159.8L542.5 156.7L545.0 153.7L547.5 150.6L550.0 147.5L552.5 144.5L555.0 141.6L557.5 139.2L560.0 137.4" stroke="#dc2626" stroke-width="2.2"/>
<text x="52" y="39" text-anchor="end" fill="currentColor" stroke="none">5 A</text>
<text x="52" y="139" text-anchor="end" fill="currentColor" stroke="none">0</text>
<text x="52" y="239" text-anchor="end" fill="currentColor" stroke="none">5 A</text>
<text x="560" y="23" text-anchor="end" fill="#64748b" stroke="none">118 mA standing current</text>
<text x="60" y="283" text-anchor="start" fill="currentColor" stroke="none" font-weight="bold">Small signal: 10 mW into 8 Ω</text>
<path d="M60 395H560M60 295H560M60 495H560" stroke-width="0.8" opacity="0.35"/>
<path d="M60.0 336.2L62.5 335.9L65.0 335.5L67.5 335.1L70.0 334.7L72.5 334.3L75.0 333.9L77.5 333.6L80.0 333.2L82.5 332.8L85.0 332.4L87.5 332.1L90.0 331.7L92.5 331.3L95.0 331.0L97.5 330.6L100.0 330.2L102.5 329.9L105.0 329.5L107.5 329.2L110.0 328.9L112.5 328.6L115.0 328.2L117.5 327.9L120.0 327.6L122.5 327.3L125.0 327.0L127.5 326.8L130.0 326.5L132.5 326.2L135.0 326.0L137.5 325.8L140.0 325.5L142.5 325.3L145.0 325.1L147.5 324.9L150.0 324.7L152.5 324.6L155.0 324.4L157.5 324.2L160.0 324.1L162.5 324.0L165.0 323.9L167.5 323.8L170.0 323.7L172.5 323.6L175.0 323.6L177.5 323.5L180.0 323.5L182.5 323.5L185.0 323.5L187.5 323.5L190.0 323.5L192.5 323.5L195.0 323.6L197.5 323.6L200.0 323.7L202.5 323.8L205.0 323.9L207.5 324.0L210.0 324.1L212.5 324.2L215.0 324.4L217.5 324.6L220.0 324.7L222.5 324.9L225.0 325.1L227.5 325.3L230.0 325.5L232.5 325.8L235.0 326.0L237.5 326.2L240.0 326.5L242.5 326.8L245.0 327.0L247.5 327.3L250.0 327.6L252.5 327.9L255.0 328.2L257.5 328.6L260.0 328.9L262.5 329.2L265.0 329.5L267.5 329.9L270.0 330.2L272.5 330.6L275.0 331.0L277.5 331.3L280.0 331.7L282.5 332.1L285.0 332.4L287.5 332.8L290.0 333.2L292.5 333.6L295.0 333.9L297.5 334.3L300.0 334.7L302.5 335.1L305.0 335.5L307.5 335.9L310.0 336.2L312.5 336.6L315.0 337.0L317.5 337.4L320.0 337.8L322.5 338.1L325.0 338.5L327.5 338.9L330.0 339.2L332.5 339.6L335.0 339.9L337.5 340.3L340.0 340.6L342.5 341.0L345.0 341.3L347.5 341.6L350.0 342.0L352.5 342.3L355.0 342.6L357.5 342.9L360.0 343.2L362.5 343.5L365.0 343.7L367.5 344.0L370.0 344.3L372.5 344.5L375.0 344.8L377.5 345.0L380.0 345.2L382.5 345.5L385.0 345.7L387.5 345.9L390.0 346.1L392.5 346.2L395.0 346.4L397.5 346.6L400.0 346.7L402.5 346.9L405.0 347.0L407.5 347.1L410.0 347.2L412.5 347.3L415.0 347.4L417.5 347.5L420.0 347.6L422.5 347.6L425.0 347.7L427.5 347.7L430.0 347.8L432.5 347.8L435.0 347.8L437.5 347.8L440.0 347.8L442.5 347.7L445.0 347.7L447.5 347.6L450.0 347.6L452.5 347.5L455.0 347.4L457.5 347.3L460.0 347.2L462.5 347.1L465.0 347.0L467.5 346.9L470.0 346.7L472.5 346.6L475.0 346.4L477.5 346.2L480.0 346.1L482.5 345.9L485.0 345.7L487.5 345.5L490.0 345.2L492.5 345.0L495.0 344.8L497.5 344.5L500.0 344.3L502.5 344.0L505.0 343.7L507.5 343.5L510.0 343.2L512.5 342.9L515.0 342.6L517.5 342.3L520.0 342.0L522.5 341.6L525.0 341.3L527.5 341.0L530.0 340.6L532.5 340.3L535.0 339.9L537.5 339.6L540.0 339.2L542.5 338.9L545.0 338.5L547.5 338.1L550.0 337.8L552.5 337.4L555.0 337.0L557.5 336.6L560.0 336.2" stroke="#2563eb" stroke-width="2.2"/>
<path d="M60.0 453.8L62.5 453.4L65.0 453.0L67.5 452.6L70.0 452.2L72.5 451.9L75.0 451.5L77.5 451.1L80.0 450.8L82.5 450.4L85.0 450.1L87.5 449.7L90.0 449.4L92.5 449.0L95.0 448.7L97.5 448.4L100.0 448.0L102.5 447.7L105.0 447.4L107.5 447.1L110.0 446.8L112.5 446.5L115.0 446.3L117.5 446.0L120.0 445.7L122.5 445.5L125.0 445.2L127.5 445.0L130.0 444.8L132.5 444.5L135.0 444.3L137.5 444.1L140.0 443.9L142.5 443.8L145.0 443.6L147.5 443.4L150.0 443.3L152.5 443.1L155.0 443.0L157.5 442.9L160.0 442.8L162.5 442.7L165.0 442.6L167.5 442.5L170.0 442.4L172.5 442.4L175.0 442.3L177.5 442.3L180.0 442.2L182.5 442.2L185.0 442.2L187.5 442.2L190.0 442.2L192.5 442.3L195.0 442.3L197.5 442.4L200.0 442.4L202.5 442.5L205.0 442.6L207.5 442.7L210.0 442.8L212.5 442.9L215.0 443.0L217.5 443.1L220.0 443.3L222.5 443.4L225.0 443.6L227.5 443.8L230.0 443.9L232.5 444.1L235.0 444.3L237.5 444.5L240.0 444.8L242.5 445.0L245.0 445.2L247.5 445.5L250.0 445.7L252.5 446.0L255.0 446.3L257.5 446.5L260.0 446.8L262.5 447.1L265.0 447.4L267.5 447.7L270.0 448.0L272.5 448.4L275.0 448.7L277.5 449.0L280.0 449.4L282.5 449.7L285.0 450.1L287.5 450.4L290.0 450.8L292.5 451.1L295.0 451.5L297.5 451.9L300.0 452.2L302.5 452.6L305.0 453.0L307.5 453.4L310.0 453.8L312.5 454.1L315.0 454.5L317.5 454.9L320.0 455.3L322.5 455.7L325.0 456.1L327.5 456.4L330.0 456.8L332.5 457.2L335.0 457.6L337.5 457.9L340.0 458.3L342.5 458.7L345.0 459.0L347.5 459.4L350.0 459.8L352.5 460.1L355.0 460.5L357.5 460.8L360.0 461.1L362.5 461.4L365.0 461.8L367.5 462.1L370.0 462.4L372.5 462.7L375.0 463.0L377.5 463.2L380.0 463.5L382.5 463.8L385.0 464.0L387.5 464.2L390.0 464.5L392.5 464.7L395.0 464.9L397.5 465.1L400.0 465.3L402.5 465.4L405.0 465.6L407.5 465.8L410.0 465.9L412.5 466.0L415.0 466.1L417.5 466.2L420.0 466.3L422.5 466.4L425.0 466.4L427.5 466.5L430.0 466.5L432.5 466.5L435.0 466.5L437.5 466.5L440.0 466.5L442.5 466.5L445.0 466.4L447.5 466.4L450.0 466.3L452.5 466.2L455.0 466.1L457.5 466.0L460.0 465.9L462.5 465.8L465.0 465.6L467.5 465.4L470.0 465.3L472.5 465.1L475.0 464.9L477.5 464.7L480.0 464.5L482.5 464.2L485.0 464.0L487.5 463.8L490.0 463.5L492.5 463.2L495.0 463.0L497.5 462.7L500.0 462.4L502.5 462.1L505.0 461.8L507.5 461.4L510.0 461.1L512.5 460.8L515.0 460.5L517.5 460.1L520.0 459.8L522.5 459.4L525.0 459.0L527.5 458.7L530.0 458.3L532.5 457.9L535.0 457.6L537.5 457.2L540.0 456.8L542.5 456.4L545.0 456.1L547.5 455.7L550.0 455.3L552.5 454.9L555.0 454.5L557.5 454.1L560.0 453.8" stroke="#dc2626" stroke-width="2.2"/>
<text x="52" y="299" text-anchor="end" fill="currentColor" stroke="none">0.2 A</text>
<text x="52" y="399" text-anchor="end" fill="currentColor" stroke="none">0</text>
<text x="52" y="499" text-anchor="end" fill="currentColor" stroke="none">0.2 A</text>
<text x="60" y="520" text-anchor="start" fill="#2563eb" stroke="none">Upper device</text>
<text x="150" y="520" text-anchor="start" fill="#dc2626" stroke="none">Lower device (drawn downward)</text>
<text x="560" y="520" text-anchor="end" fill="currentColor" stroke="none">One cycle</text>
</svg>
{{< /circuit >}}

The two panels show why the class has two letters. While the load needs less than about twice the quiescent current, both devices stay on. Beyond that, one takes over. With 118 mA, the changeover comes at a peak of about 0.24 A, or 0.2 W into 8 Ω. It is gradual rather than sudden.

## How Much Current?

It seems that more current should always be better. It is not, and the reason is the output impedance.

Each device behaves like a small resistance in series with the load. That resistance is its emitter resistor plus an internal part that shrinks as current rises, about 26 mV divided by the current. Near zero output, both devices are on and their resistances are in parallel. At high output only one is on, and its internal part is negligible, leaving the emitter resistor.

Any change in that total changes the gain, and a gain that varies with the signal is distortion:

{{< circuit caption="Calculated gain of the output stage into 8 Ω with 0.22 Ω emitter resistors and no feedback. The ideal is a horizontal line." >}}
<svg viewBox="0 0 600 340" width="600" role="img" aria-label="Output stage gain against output current: a dip near zero with too little bias, nearly flat at 118 milliamps, a raised plateau with too much" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M70 40V260M150 40V260M230 40V260M310 40V260M390 40V260M470 40V260M550 40V260M70 40H550M70 84H550M70 128H550M70 172H550M70 216H550M70 260H550" stroke-width="0.6" opacity="0.3"/>
<path d="M70.3 96.3L72.0 96.3L73.6 96.3L75.3 96.3L77.0 96.4L78.6 96.4L80.3 96.4L81.9 96.5L83.6 96.5L85.3 96.5L86.9 96.6L88.6 96.6L90.2 96.7L91.9 96.7L93.5 96.7L95.2 96.8L96.9 96.8L98.5 96.8L100.2 96.9L101.8 96.9L103.5 97.0L105.1 97.0L106.8 97.1L108.4 97.1L110.1 97.1L111.7 97.2L113.4 97.2L115.0 97.3L116.7 97.3L118.3 97.4L120.0 97.4L121.6 97.5L123.2 97.5L124.9 97.6L126.5 97.6L128.2 97.7L129.8 97.7L131.5 97.8L133.1 97.8L134.7 97.9L136.4 98.0L138.0 98.0L139.7 98.1L141.3 98.1L142.9 98.2L144.6 98.3L146.2 98.3L147.8 98.4L149.5 98.5L151.1 98.5L152.7 98.6L154.4 98.7L156.0 98.7L157.6 98.8L159.2 98.9L160.9 99.0L162.5 99.1L164.1 99.1L165.7 99.2L167.3 99.3L169.0 99.4L170.6 99.5L172.2 99.6L173.8 99.7L175.4 99.8L177.1 99.8L178.7 99.9L180.3 100.1L181.9 100.2L183.5 100.3L185.1 100.4L186.7 100.5L188.3 100.6L189.9 100.7L191.5 100.8L193.1 101.0L194.7 101.1L196.3 101.2L197.9 101.4L199.5 101.5L201.1 101.6L202.7 101.8L204.3 101.9L205.8 102.1L207.4 102.2L209.0 102.4L210.6 102.6L212.2 102.7L213.7 102.9L215.3 103.1L216.9 103.3L218.5 103.5L220.0 103.7L221.6 103.9L223.1 104.1L224.7 104.4L226.3 104.6L227.8 104.8L229.4 105.1L230.9 105.3L232.4 105.6L234.0 105.9L235.5 106.2L237.0 106.5L238.6 106.8L240.1 107.1L241.6 107.5L243.1 107.8L244.6 108.2L246.2 108.6L247.7 109.0L249.7 109.5L251.6 110.1L253.6 110.8L255.6 111.5L257.6 112.2L259.5 113.0L261.4 113.8L263.4 114.7L265.3 115.7L267.2 116.8L269.0 117.9L270.9 119.1L272.8 120.5L274.6 122.0L276.4 123.6L278.2 125.3L280.0 127.3L281.3 128.9L282.6 130.6L283.8 132.5L285.1 134.5L286.3 136.8L287.2 138.3L288.0 140.0L288.8 141.8L289.6 143.7L290.4 145.8L291.1 147.9L291.9 150.3L292.6 152.7L293.4 155.4L294.1 158.2L294.5 159.8L294.8 161.3L295.2 162.9L295.5 164.6L295.9 166.3L296.2 168.1L296.6 170.0L296.9 172.0L297.3 174.0L297.6 176.1L297.9 178.3L298.2 180.6L298.6 182.9L298.9 185.4L299.2 188.0L299.5 190.7L299.8 193.4L300.1 196.4L300.4 199.4L300.7 202.5L301.0 205.8L301.2 209.3L301.5 212.9L301.8 216.6L302.1 220.6L302.3 224.6L302.6 228.9L302.8 233.4L303.1 238.0L303.3 242.9L303.6 248.0L303.8 253.3L304.0 258.9L304.3 260.0L304.5 260.0L304.7 260.0L304.9 260.0L305.1 260.0L305.3 260.0L305.5 260.0L305.7 260.0L305.9 260.0L306.1 260.0L306.3 260.0L306.4 260.0L306.6 260.0L306.8 260.0L306.9 260.0L307.1 260.0L307.2 260.0L307.4 260.0L307.5 260.0L307.7 260.0L307.8 260.0L307.9 260.0L308.1 260.0L308.2 260.0L308.3 260.0L308.4 260.0L308.5 260.0L308.6 260.0L308.8 260.0L308.9 260.0L309.0 260.0L309.1 260.0L309.2 260.0L309.3 260.0L309.4 260.0L309.5 260.0L309.5 260.0L309.6 260.0L309.7 260.0L309.8 260.0L309.9 260.0L310.0 260.0L310.1 260.0L310.2 260.0L310.3 260.0L310.4 260.0L310.5 260.0L310.5 260.0L310.6 260.0L310.7 260.0L310.8 260.0L310.9 260.0L311.0 260.0L311.1 260.0L311.2 260.0L311.4 260.0L311.5 260.0L311.6 260.0L311.7 260.0L311.8 260.0L311.9 260.0L312.1 260.0L312.2 260.0L312.3 260.0L312.5 260.0L312.6 260.0L312.8 260.0L312.9 260.0L313.1 260.0L313.2 260.0L313.4 260.0L313.6 260.0L313.7 260.0L313.9 260.0L314.1 260.0L314.3 260.0L314.5 260.0L314.7 260.0L314.9 260.0L315.1 260.0L315.3 260.0L315.5 260.0L315.7 260.0L316.2 253.3L316.4 248.0L316.7 242.9L316.9 238.0L317.2 233.4L317.4 228.9L317.7 224.6L317.9 220.6L318.2 216.6L318.5 212.9L318.8 209.3L319.0 205.8L319.3 202.5L319.6 199.4L319.9 196.4L320.2 193.4L320.5 190.7L320.8 188.0L321.1 185.4L321.4 182.9L321.8 180.6L322.1 178.3L322.4 176.1L322.7 174.0L323.1 172.0L323.4 170.0L323.8 168.1L324.1 166.3L324.5 164.6L324.8 162.9L325.2 161.3L325.5 159.8L325.9 158.2L326.6 155.4L327.4 152.7L328.1 150.3L328.9 147.9L329.6 145.8L330.4 143.7L331.2 141.8L332.0 140.0L332.8 138.3L333.7 136.8L334.5 135.3L335.7 133.2L337.0 131.2L338.3 129.5L339.6 127.8L340.9 126.3L342.7 124.4L344.5 122.7L346.3 121.2L348.2 119.8L350.0 118.5L351.9 117.3L353.8 116.2L355.7 115.2L357.6 114.3L359.5 113.4L361.5 112.6L363.4 111.8L365.4 111.1L367.4 110.5L369.3 109.8L371.3 109.3L372.8 108.8L374.3 108.4L375.9 108.1L377.4 107.7L378.9 107.3L380.4 107.0L381.9 106.7L383.5 106.4L385.0 106.1L386.5 105.8L388.1 105.5L389.6 105.3L391.2 105.0L392.7 104.7L394.3 104.5L395.8 104.3L397.4 104.1L398.9 103.8L400.5 103.6L402.1 103.4L403.6 103.2L405.2 103.0L406.8 102.9L408.4 102.7L409.9 102.5L411.5 102.3L413.1 102.2L414.7 102.0L416.3 101.9L417.9 101.7L419.4 101.6L421.0 101.4L422.6 101.3L424.2 101.2L425.8 101.0L427.4 100.9L429.0 100.8L430.6 100.7L432.2 100.6L433.8 100.4L435.4 100.3L437.0 100.2L438.7 100.1L440.3 100.0L441.9 99.9L443.5 99.8L445.1 99.7L446.7 99.6L448.3 99.5L450.0 99.4L451.6 99.4L453.2 99.3L454.8 99.2L456.4 99.1L458.1 99.0L459.7 98.9L461.3 98.9L462.9 98.8L464.6 98.7L466.2 98.6L467.8 98.6L469.5 98.5L471.1 98.4L472.7 98.4L474.3 98.3L476.0 98.2L477.6 98.2L479.3 98.1L480.9 98.1L482.5 98.0L484.2 97.9L485.8 97.9L487.4 97.8L489.1 97.8L490.7 97.7L492.4 97.7L494.0 97.6L495.7 97.6L497.3 97.5L498.9 97.5L500.6 97.4L502.2 97.4L503.9 97.3L505.5 97.3L507.2 97.2L508.8 97.2L510.5 97.1L512.1 97.1L513.8 97.0L515.4 97.0L517.1 97.0L518.7 96.9L520.4 96.9L522.0 96.8L523.7 96.8L525.4 96.8L527.0 96.7L528.7 96.7L530.3 96.6L532.0 96.6L533.6 96.6L535.3 96.5L537.0 96.5L538.6 96.5L540.3 96.4L541.9 96.4L543.6 96.4L545.3 96.3L546.9 96.3L548.6 96.3" stroke="#dc2626" stroke-width="2.2"/>
<path d="M70.2 96.3L71.9 96.3L73.6 96.3L75.2 96.3L76.9 96.4L78.5 96.4L80.2 96.4L81.9 96.5L83.5 96.5L85.2 96.5L86.8 96.6L88.5 96.6L90.1 96.7L91.8 96.7L93.5 96.7L95.1 96.8L96.8 96.8L98.4 96.8L100.1 96.9L101.7 96.9L103.4 97.0L105.0 97.0L106.7 97.1L108.3 97.1L110.0 97.1L111.6 97.2L113.3 97.2L114.9 97.3L116.6 97.3L118.2 97.4L119.9 97.4L121.5 97.5L123.2 97.5L124.8 97.6L126.4 97.6L128.1 97.7L129.7 97.7L131.4 97.8L133.0 97.8L134.7 97.9L136.3 98.0L137.9 98.0L139.6 98.1L141.2 98.1L142.8 98.2L144.5 98.3L146.1 98.3L147.7 98.4L149.4 98.5L151.0 98.5L152.6 98.6L154.3 98.7L155.9 98.7L157.5 98.8L159.1 98.9L160.8 99.0L162.4 99.0L164.0 99.1L165.6 99.2L167.3 99.3L168.9 99.4L170.5 99.5L172.1 99.6L173.7 99.7L175.3 99.7L177.0 99.8L178.6 99.9L180.2 100.0L181.8 100.1L183.4 100.3L185.0 100.4L186.6 100.5L188.2 100.6L189.8 100.7L191.4 100.8L193.0 101.0L194.6 101.1L196.2 101.2L197.8 101.3L199.4 101.5L201.0 101.6L202.6 101.8L204.2 101.9L205.8 102.1L207.3 102.2L208.9 102.4L210.5 102.6L212.1 102.7L213.7 102.9L215.2 103.1L216.8 103.3L218.4 103.5L219.9 103.7L221.5 103.9L223.1 104.1L224.6 104.3L226.2 104.6L227.7 104.8L229.3 105.0L230.8 105.3L232.4 105.6L233.9 105.8L235.4 106.1L237.0 106.4L238.5 106.7L240.0 107.0L241.5 107.3L243.1 107.7L244.6 108.0L246.1 108.4L247.6 108.7L249.1 109.1L251.1 109.6L253.1 110.2L255.1 110.7L257.0 111.3L259.0 111.8L260.9 112.4L262.9 112.9L264.8 113.4L266.8 113.9L268.7 114.3L270.6 114.6L272.5 114.8L274.4 114.8L276.4 114.7L278.3 114.2L280.2 113.5L282.1 112.5L284.1 111.1L286.1 109.5L287.6 108.1L289.1 106.6L290.6 104.9L292.2 103.2L293.8 101.5L295.4 99.9L297.0 98.3L298.7 96.8L300.3 95.5L302.0 94.3L303.7 93.4L305.4 92.6L307.1 92.1L308.8 91.8L310.6 91.8L312.3 92.0L314.0 92.4L315.7 93.1L317.4 94.0L319.1 95.1L320.8 96.3L322.4 97.8L324.1 99.3L325.7 101.0L327.3 102.7L328.8 104.4L330.4 106.0L331.9 107.6L333.4 109.0L335.4 110.8L337.4 112.2L339.3 113.3L341.2 114.1L343.2 114.6L345.1 114.8L347.0 114.8L348.9 114.7L350.8 114.4L352.8 114.0L354.7 113.6L356.6 113.1L358.6 112.5L360.5 112.0L362.5 111.4L364.5 110.8L366.4 110.3L368.4 109.8L370.4 109.2L371.9 108.9L373.4 108.5L374.9 108.1L376.4 107.8L377.9 107.4L379.5 107.1L381.0 106.8L382.5 106.5L384.1 106.2L385.6 105.9L387.1 105.6L388.7 105.4L390.2 105.1L391.8 104.9L393.3 104.6L394.9 104.4L396.4 104.2L398.0 104.0L399.5 103.8L401.1 103.5L402.7 103.3L404.2 103.2L405.8 103.0L407.4 102.8L409.0 102.6L410.5 102.4L412.1 102.3L413.7 102.1L415.3 102.0L416.9 101.8L418.5 101.7L420.1 101.5L421.7 101.4L423.2 101.3L424.8 101.1L426.4 101.0L428.0 100.9L429.6 100.7L431.2 100.6L432.8 100.5L434.5 100.4L436.1 100.3L437.7 100.2L439.3 100.1L440.9 100.0L442.5 99.9L444.1 99.8L445.7 99.7L447.3 99.6L449.0 99.5L450.6 99.4L452.2 99.3L453.8 99.2L455.4 99.2L457.1 99.1L458.7 99.0L460.3 98.9L461.9 98.8L463.6 98.8L465.2 98.7L466.8 98.6L468.5 98.5L470.1 98.5L471.7 98.4L473.3 98.3L475.0 98.3L476.6 98.2L478.3 98.2L479.9 98.1L481.5 98.0L483.2 98.0L484.8 97.9L486.4 97.9L488.1 97.8L489.7 97.7L491.4 97.7L493.0 97.6L494.7 97.6L496.3 97.5L497.9 97.5L499.6 97.4L501.2 97.4L502.9 97.3L504.5 97.3L506.2 97.2L507.8 97.2L509.5 97.2L511.1 97.1L512.8 97.1L514.4 97.0L516.1 97.0L517.7 96.9L519.4 96.9L521.0 96.9L522.7 96.8L524.3 96.8L526.0 96.7L527.7 96.7L529.3 96.7L531.0 96.6L532.6 96.6L534.3 96.6L535.9 96.5L537.6 96.5L539.3 96.5L540.9 96.4L542.6 96.4L544.2 96.4L545.9 96.3L547.6 96.3L549.2 96.3" stroke="#2563eb" stroke-width="2.2"/>
<path d="M70.3 96.3L72.0 96.3L73.7 96.3L75.3 96.3L77.0 96.4L78.6 96.4L80.3 96.4L82.0 96.5L83.6 96.5L85.3 96.6L86.9 96.6L88.6 96.6L90.3 96.7L91.9 96.7L93.6 96.7L95.2 96.8L96.9 96.8L98.5 96.8L100.2 96.9L101.8 96.9L103.5 97.0L105.1 97.0L106.8 97.1L108.4 97.1L110.1 97.1L111.7 97.2L113.4 97.2L115.0 97.3L116.7 97.3L118.3 97.4L120.0 97.4L121.6 97.5L123.3 97.5L124.9 97.6L126.6 97.6L128.2 97.7L129.8 97.7L131.5 97.8L133.1 97.8L134.8 97.9L136.4 98.0L138.0 98.0L139.7 98.1L141.3 98.1L143.0 98.2L144.6 98.2L146.2 98.3L147.9 98.4L149.5 98.4L151.1 98.5L152.7 98.6L154.4 98.6L156.0 98.7L157.6 98.8L159.3 98.8L160.9 98.9L162.5 98.9L164.1 99.0L165.8 99.1L167.4 99.1L169.0 99.2L170.6 99.2L172.3 99.2L173.9 99.2L175.5 99.3L177.1 99.3L178.7 99.2L180.4 99.2L182.0 99.1L183.6 99.0L185.2 98.9L186.9 98.7L188.5 98.5L190.1 98.2L191.8 97.9L193.4 97.4L195.1 96.9L196.7 96.3L198.4 95.5L200.1 94.7L201.7 93.6L203.5 92.5L205.2 91.2L206.9 89.7L208.7 88.1L210.5 86.4L212.3 84.5L214.2 82.6L216.1 80.5L218.0 78.4L220.0 76.3L222.0 74.2L224.1 72.2L226.2 70.2L228.3 68.3L230.5 66.4L232.7 64.7L234.3 63.6L235.8 62.6L237.3 61.6L238.9 60.6L240.5 59.7L242.1 58.9L243.7 58.1L245.3 57.3L247.0 56.6L248.7 55.9L250.3 55.3L252.0 54.7L253.7 54.1L255.4 53.6L257.2 53.1L258.9 52.7L260.6 52.2L262.4 51.8L264.2 51.4L265.9 51.1L267.7 50.7L269.5 50.4L271.3 50.1L273.1 49.8L274.9 49.6L276.7 49.4L278.5 49.1L280.4 48.9L282.2 48.7L284.0 48.6L285.9 48.4L287.7 48.3L289.5 48.1L291.4 48.0L293.3 47.9L295.1 47.8L297.0 47.7L298.8 47.7L300.7 47.6L302.5 47.6L304.4 47.5L306.3 47.5L308.1 47.5L310.0 47.5L311.9 47.5L313.7 47.5L315.6 47.5L317.5 47.6L319.3 47.6L321.2 47.7L323.0 47.7L324.9 47.8L326.7 47.9L328.6 48.0L330.5 48.1L332.3 48.3L334.1 48.4L336.0 48.6L337.8 48.7L339.6 48.9L341.5 49.1L343.3 49.4L345.1 49.6L346.9 49.8L348.7 50.1L350.5 50.4L352.3 50.7L354.1 51.1L355.8 51.4L357.6 51.8L359.4 52.2L361.1 52.7L362.8 53.1L364.6 53.6L366.3 54.1L368.0 54.7L369.7 55.3L371.3 55.9L373.0 56.6L374.7 57.3L376.3 58.1L377.9 58.9L379.5 59.7L381.1 60.6L382.7 61.6L384.2 62.6L385.7 63.6L387.3 64.7L389.5 66.4L391.7 68.3L393.8 70.2L395.9 72.2L398.0 74.2L400.0 76.3L402.0 78.4L403.9 80.5L405.8 82.6L407.7 84.5L409.5 86.4L411.3 88.1L413.1 89.7L414.8 91.2L416.5 92.5L418.3 93.6L419.9 94.7L421.6 95.5L423.3 96.3L424.9 96.9L426.6 97.4L428.2 97.9L429.9 98.2L431.5 98.5L433.1 98.7L434.8 98.9L436.4 99.0L438.0 99.1L439.6 99.2L441.3 99.2L442.9 99.3L444.5 99.3L446.1 99.2L447.7 99.2L449.4 99.2L451.0 99.2L452.6 99.1L454.2 99.1L455.9 99.0L457.5 98.9L459.1 98.9L460.7 98.8L462.4 98.8L464.0 98.7L465.6 98.6L467.3 98.6L468.9 98.5L470.5 98.4L472.1 98.4L473.8 98.3L475.4 98.2L477.0 98.2L478.7 98.1L480.3 98.1L482.0 98.0L483.6 98.0L485.2 97.9L486.9 97.8L488.5 97.8L490.2 97.7L491.8 97.7L493.4 97.6L495.1 97.6L496.7 97.5L498.4 97.5L500.0 97.4L501.7 97.4L503.3 97.3L505.0 97.3L506.6 97.2L508.3 97.2L509.9 97.1L511.6 97.1L513.2 97.1L514.9 97.0L516.5 97.0L518.2 96.9L519.8 96.9L521.5 96.8L523.1 96.8L524.8 96.8L526.4 96.7L528.1 96.7L529.7 96.7L531.4 96.6L533.1 96.6L534.7 96.6L536.4 96.5L538.0 96.5L539.7 96.4L541.4 96.4L543.0 96.4L544.7 96.3L546.3 96.3L548.0 96.3L549.7 96.3" stroke="#16a34a" stroke-width="2.2"/>
<text x="70" y="278" text-anchor="middle" fill="currentColor" stroke="none">−3</text>
<text x="150" y="278" text-anchor="middle" fill="currentColor" stroke="none">−2</text>
<text x="230" y="278" text-anchor="middle" fill="currentColor" stroke="none">−1</text>
<text x="310" y="278" text-anchor="middle" fill="currentColor" stroke="none">0</text>
<text x="390" y="278" text-anchor="middle" fill="currentColor" stroke="none">1</text>
<text x="470" y="278" text-anchor="middle" fill="currentColor" stroke="none">2</text>
<text x="550" y="278" text-anchor="middle" fill="currentColor" stroke="none">3</text>
<text x="62" y="44" text-anchor="end" fill="currentColor" stroke="none">0.985</text>
<text x="62" y="88" text-anchor="end" fill="currentColor" stroke="none">0.975</text>
<text x="62" y="132" text-anchor="end" fill="currentColor" stroke="none">0.965</text>
<text x="62" y="176" text-anchor="end" fill="currentColor" stroke="none">0.955</text>
<text x="62" y="220" text-anchor="end" fill="currentColor" stroke="none">0.945</text>
<text x="62" y="264" text-anchor="end" fill="currentColor" stroke="none">0.935</text>
<text x="70" y="26" text-anchor="start" fill="currentColor" stroke="none">Gain of the output stage</text>
<text x="310" y="300" text-anchor="middle" fill="currentColor" stroke="none">Output current, A</text>
<text x="70" y="325" text-anchor="start" fill="#dc2626" stroke="none">10 mA: too little</text>
<text x="250" y="325" text-anchor="start" fill="#2563eb" stroke="none">118 mA: best balance</text>
<text x="550" y="325" text-anchor="end" fill="#16a34a" stroke="none">500 mA: too much</text>
</svg>
{{< /circuit >}}

- **Too little** — the gain dips near zero, a leftover of the Class B gap.
- **Too much** — both devices share the load over a wide region, so the gain is *higher* there. It falls as each one lets go. This is often called **gm doubling**.
- **The balance point** — the internal resistance of each device equals its emitter resistor. Two such paths in parallel then have the same resistance as one alone at high current.

That balance has a simple rule. The voltage across each emitter resistor should be about 26 mV at room temperature:

$$I_q \approx \frac{26 \text{ mV}}{R_E} = \frac{26 \text{ mV}}{0.22 \text{ Ω}} \approx 118 \text{ mA}$$

It is known as Oliver's criterion. It is a starting point, because real transistors contain some resistance of their own and run hot, and both shift the best value.

### What the Current Does to Distortion

| Quiescent current | 10 mW | 100 mW | 1 W | 10 W | 100 W | Idle heat |
|-------------------|-------|--------|-----|------|-------|-----------|
| None | — | 30% | 9% | 3.0% | 1.0% | 0 W |
| 10 mA | 0.72% | 0.99% | 0.68% | 0.35% | 0.15% | 0.9 W |
| 25 mA | 0.08% | 0.29% | 0.35% | 0.23% | 0.11% | 2.3 W |
| 118 mA | 0.001% | 0.01% | 0.06% | 0.02% | 0.03% | 11 W |
| 500 mA | Below 0.001% | Below 0.001% | 0.005% | 0.11% | 0.11% | 45 W |

This is the output stage alone, **without feedback**. Three things stand out:

- **The first few milliamps do most of the work.** At 1 W, 10 mA cuts the distortion from 9% to 0.7%.
- **More current is not better everywhere.** At 10 W, 500 mA is about four to five times worse than 118 mA.
- **More current is better at low level.** Up to about 4 W, the 500 mA stage is in Class A.

### Try It

This is a working model of the stage, and not a recording. Every wire, waveform, and number is recalculated when a control moves.

{{< lab name="push-pull" models="follower signal" caption="Calculated live from the model behind the tables on this page. Time is slowed greatly." >}}
**Included:** the exponential law of each transistor, the emitter resistors, a perfect bias source, and a resistive load. It is the same calculation as `tools/architectures/architecture_model.py`, and an automatic test compares the two each time this book is published.

**Left out:**

- **Heat has no effect.** The transistors stay at 27 °C, so nothing drifts or runs away.
- **Base current.** The drive is perfect. A real driver has to work, and that adds distortion.
- **Feedback.** A complete amplifier would show far less distortion than this.
- **Frequency.** There is no stored charge, so the result is the same at any frequency.
- **Limits.** The rails never sag, and nothing clips or fails. Into 4 Ω at full input, real transistors would need more output pairs.

**Not to scale:** wire thickness follows the square root of current, so that small currents can be seen. The moving dots do follow the charge. "Both conducting" counts the time when each transistor carries more than a tenth of the quiescent current, and at least 1 mA. "Near the best balance" means 13 to 52 mV across each emitter resistor, a range chosen for this lab.

**Range:** 27 °C, up to 40 V peak. The laws used are ideal, and real transistors do worse at high current, as the second table below shows.
{{< /lab >}}

Each link sets up an experiment:

1. **[Remove the bias](#lab=push-pull&preset=none&level=-1).** The output waits near zero while neither transistor conducts. The harmonics stay strong far up the scale.
2. **[Add only 10 mA](#lab=push-pull&preset=under&level=-1).** The gap almost disappears from the output. The distortion panel still shows it, at each crossing.
3. **[Zoom in on a balanced handover](#lab=push-pull&preset=best&level=-0.5&zoom=1).** One current falls as the other rises, and the two overlap.
4. **[Use too much bias](#lab=push-pull&preset=over&level=-0.5).** The distortion moves away from zero, to the points where each transistor lets go. The idle heat is 45 W.
5. **[Turn the same setting down to 1 W](#lab=push-pull&preset=over&level=-1).** Both transistors now conduct all the time. This is Class A, and it is very clean.
6. **Move the bias slider slowly near 1.26 V.** Adding 0.04 V raises the current from 118 mA to about 167 mA. Ten degrees of warming would have the same effect, at 2 mV per degree in each of two junctions. This is why bias needs a trimmer, and why it has to follow the temperature.

### Hear It

The same output stage, with sound through it. **Turn the listening volume down first**, then press *Listen*. It starts quietly and with no bias.

{{< lab name="hear-it" models="follower signal shaper" worklet="shaper" caption="Calculated live, and heard through whatever is connected to this device." >}}
**Included:** the same transistor model as the lab above, with 0.22 Ω emitter resistors and an 8 Ω load. Every sample of the sound passes through it.

**The comparison is matched in loudness.** An output stage loses a little level, and a quieter sound tends to be judged as worse. The amplifier's sound is therefore raised to match the input, by at most 20 dB.

**No distortion of its own.** Sharp corners in a digital signal can create false tones. The calculation runs at eight times the normal rate to avoid this, and an automatic test checks that false tones stay more than 90 dB below a 1.8 kHz test tone.

**Left out:**

- **Feedback.** A complete amplifier divides this distortion by a large factor, so a healthy one sounds far better than this.
- **Heat, base current, frequency, and clipping**, as in the lab above.
- **The reader's own equipment.** Headphones and loudspeakers add distortion too. Small ones may add more than the balanced setting does.

**Another lab** in [Understanding Distortion]({{< relref "understanding-distortion" >}}#hear-the-difference) compares this fault with clipping.

**Magnified distortion is an exaggeration, for study.** *Distortion in this sound* always gives the true amount.

**A sound file stays on this device.** The browser reads it directly, and nothing is uploaded. Its loudest peak is set to the chosen voltage.
{{< /lab >}}

**What to expect.** With no bias, the fault is obvious. Between the other three settings, there may be **no difference to hear**, and that is a real result. For the plucked notes at a 4 V peak:

| Bias | Distortion | Compared with the notes |
|------|------------|--------------------------|
| None | 34% | 9 dB quieter |
| 10 mA | 1.8% | 35 dB quieter |
| 118 mA | 0.08% | 62 dB quieter |
| 500 mA | 0.005% | 87 dB quieter |

Added sound that weak is easily covered by the notes themselves, by the room, or by the loudspeaker's own distortion. The first 10 mA probably do nearly all of the audible work (*inferred*). The rest of the improvement shows on instruments, with difficult sounds, and as room for faults and temperature changes. *Magnify the distortion* makes it possible to compare the settings by ear.

1. **[Plucked notes with no bias](#lab=hear-it&preset=none&source=2).** The sound switches off and on. Nothing passes until the input is about 0.6 V from zero, so only the larger peaks get through. As each note fades, less and less of it does.
2. **[The same, much louder](#lab=hear-it&preset=none&source=2&level=0).** At a 40 V peak the gap matters less. Crossover distortion hides from loud tests.
3. **[10 mA, with the distortion magnified 10 times](#lab=hear-it&preset=under&source=2&boost=10).** Now press *Balanced* and *Overbiased* while it plays.
4. **[The distortion alone, 10 times larger](#lab=hear-it&preset=under&source=2&mode=2&boost=10).** This is what the 10 mA stage adds to the music. The balanced setting is 27 dB quieter.
5. **[Overbiased against balanced, at full level](#lab=hear-it&preset=over&source=2&level=0&mode=2&boost=100).** At a 40 V peak the order reverses, and 500 mA is the worse of the two.
6. **Any favorite recording.** Choose a file, start with no bias, and move the bias slider slowly up. Note the voltage at which the roughness can no longer be heard, and compare it with the balanced setting, 1.26 V.

**Do real transistors agree?** The first table above assumes ideal ones. The same test was repeated in SPICE with onsemi's MJL3281A and MJL1302A models, adjusted for temperature behavior (*simulated*):

| Quiescent current | 10 mW | 100 mW | 1 W | 10 W | 100 W |
|-------------------|-------|--------|-----|------|-------|
| 10 mA | 0.72% | 0.99% | 0.68% | 0.34% | 0.13% |
| 25 mA | 0.08% | 0.28% | 0.34% | 0.22% | 0.10% |
| 118 mA | 0.002% | 0.01% | 0.07% | 0.04% | 0.08% |
| 500 mA | Below 0.001% | 0.001% | 0.006% | 0.13% | 0.18% |

At low current the two tables are nearly the same. At 118 mA and above, real transistors do worse at high power, by about two and a half times at 100 W. The order does not change. In both, the bases are driven perfectly, so the current they draw does no harm. In a real amplifier it does, as [Output Stage]({{< relref "output-stage" >}}) shows.

So 118 mA is the best balance, not the best at every power. A designer who cares most about the first watt may choose more and accept the bump further up. Such amplifiers are sometimes sold as "Class A up to" some power.

## The Cost in Heat

{{< circuit caption="Calculated heat for the Class AB stage and ideal Class B. The curves differ only at low power." >}}
<svg viewBox="0 0 600 360" width="600" role="img" aria-label="Heat against output power: Class AB, 118 mA, Class B" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M70 40V280M233 40V280M397 40V280M560 40V280M70 280H560M70 220H560M70 160H560M70 100H560M70 40H560" stroke-width="0.6" opacity="0.3"/>
<path d="M70.0 235.7L73.3 235.6L76.5 235.5L79.8 235.3L83.1 235.2L86.3 235.1L89.6 235.0L92.9 234.9L96.1 234.7L99.4 234.6L102.7 234.4L105.9 234.3L109.2 234.1L112.5 233.9L115.7 233.7L119.0 233.6L122.3 233.4L125.5 233.1L128.8 232.9L132.1 232.7L135.3 232.4L138.6 232.2L141.9 231.9L145.1 231.6L148.4 231.3L151.7 231.0L154.9 230.7L158.2 230.4L161.5 230.0L164.7 229.6L168.0 229.3L171.3 228.8L174.5 228.4L177.8 228.0L181.1 227.5L184.3 227.0L187.6 226.5L190.9 226.0L194.1 225.4L197.4 224.9L200.7 224.3L203.9 223.6L207.2 223.0L210.5 222.3L213.7 221.6L217.0 220.9L220.3 220.1L223.5 219.4L226.8 218.6L230.1 217.7L233.3 216.9L236.6 216.0L239.9 215.1L243.1 214.1L246.4 213.1L249.7 212.1L252.9 211.1L256.2 210.0L259.5 208.9L262.7 207.8L266.0 206.6L269.3 205.4L272.5 204.2L275.8 203.0L279.1 201.7L282.3 200.4L285.6 199.0L288.9 197.7L292.1 196.3L295.4 194.8L298.7 193.4L301.9 191.9L305.2 190.3L308.5 188.8L311.7 187.2L315.0 185.6L318.3 183.9L321.5 182.2L324.8 180.5L328.1 178.8L331.3 177.0L334.6 175.2L337.9 173.4L341.1 171.5L344.4 169.6L347.7 167.7L350.9 165.7L354.2 163.8L357.5 161.8L360.7 159.7L364.0 157.7L367.3 155.6L370.5 153.5L373.8 151.4L377.1 149.2L380.3 147.1L383.6 144.9L386.9 142.7L390.1 140.4L393.4 138.2L396.7 135.9L399.9 133.7L403.2 131.4L406.5 129.1L409.7 126.8L413.0 124.5L416.3 122.2L419.5 119.9L422.8 117.6L426.1 115.3L429.3 113.0L432.6 110.7L435.9 108.5L439.1 106.3L442.4 104.0L445.7 101.9L448.9 99.7L452.2 97.6L455.5 95.5L458.7 93.5L462.0 91.5L465.3 89.6L468.5 87.8L471.8 86.0L475.1 84.3L478.3 82.7L481.6 81.2L484.9 79.8L488.1 78.5L491.4 77.3L494.7 76.3L497.9 75.4L501.2 74.7L504.5 74.1L507.7 73.8L511.0 73.6L514.3 73.6L517.5 73.9L520.8 74.4L524.1 75.1L527.3 76.1L530.6 77.4L533.9 79.1L537.1 81.0L540.4 83.4L543.7 86.1L546.9 89.2L550.2 92.7L553.5 96.7L556.7 101.2L560.0 106.1" stroke="#2563eb" stroke-width="2.2"/>
<path d="M70.0 262.3L73.3 261.9L76.5 261.5L79.8 261.0L83.1 260.6L86.3 260.2L89.6 259.7L92.9 259.3L96.1 258.8L99.4 258.3L102.7 257.8L105.9 257.3L109.2 256.8L112.5 256.3L115.7 255.8L119.0 255.2L122.3 254.6L125.5 254.1L128.8 253.5L132.1 252.9L135.3 252.3L138.6 251.7L141.9 251.0L145.1 250.4L148.4 249.7L151.7 249.0L154.9 248.4L158.2 247.6L161.5 246.9L164.7 246.2L168.0 245.4L171.3 244.7L174.5 243.9L177.8 243.1L181.1 242.3L184.3 241.4L187.6 240.6L190.9 239.7L194.1 238.8L197.4 237.9L200.7 237.0L203.9 236.1L207.2 235.1L210.5 234.1L213.7 233.1L217.0 232.1L220.3 231.1L223.5 230.0L226.8 228.9L230.1 227.8L233.3 226.7L236.6 225.6L239.9 224.4L243.1 223.2L246.4 222.0L249.7 220.7L252.9 219.5L256.2 218.2L259.5 216.9L262.7 215.6L266.0 214.2L269.3 212.8L272.5 211.4L275.8 210.0L279.1 208.5L282.3 207.0L285.6 205.5L288.9 204.0L292.1 202.4L295.4 200.9L298.7 199.2L301.9 197.6L305.2 195.9L308.5 194.2L311.7 192.5L315.0 190.8L318.3 189.0L321.5 187.2L324.8 185.3L328.1 183.5L331.3 181.6L334.6 179.7L337.9 177.8L341.1 175.8L344.4 173.8L347.7 171.8L350.9 169.7L354.2 167.7L357.5 165.6L360.7 163.5L364.0 161.3L367.3 159.2L370.5 157.0L373.8 154.8L377.1 152.5L380.3 150.3L383.6 148.0L386.9 145.7L390.1 143.5L393.4 141.1L396.7 138.8L399.9 136.5L403.2 134.1L406.5 131.8L409.7 129.4L413.0 127.1L416.3 124.7L419.5 122.3L422.8 120.0L426.1 117.6L429.3 115.3L432.6 113.0L435.9 110.7L439.1 108.4L442.4 106.1L445.7 103.9L448.9 101.7L452.2 99.5L455.5 97.4L458.7 95.3L462.0 93.3L465.3 91.4L468.5 89.5L471.8 87.7L475.1 85.9L478.3 84.3L481.6 82.7L484.9 81.3L488.1 80.0L491.4 78.8L494.7 77.7L497.9 76.8L501.2 76.1L504.5 75.5L507.7 75.1L511.0 74.9L514.3 74.9L517.5 75.1L520.8 75.5L524.1 76.3L527.3 77.3L530.6 78.6L533.9 80.2L537.1 82.1L540.4 84.4L543.7 87.1L546.9 90.2L550.2 93.7L553.5 97.6L556.7 102.1L560.0 107.0" stroke="#64748b" stroke-width="2.2" stroke-dasharray="6 4"/>
<text x="62" y="284" text-anchor="end" fill="currentColor" stroke="none">0 W</text>
<text x="62" y="224" text-anchor="end" fill="currentColor" stroke="none">15 W</text>
<text x="62" y="164" text-anchor="end" fill="currentColor" stroke="none">30 W</text>
<text x="62" y="104" text-anchor="end" fill="currentColor" stroke="none">45 W</text>
<text x="62" y="44" text-anchor="end" fill="currentColor" stroke="none">60 W</text>
<text x="70" y="298" text-anchor="middle" fill="currentColor" stroke="none">0.1 W</text>
<text x="233" y="298" text-anchor="middle" fill="currentColor" stroke="none">1 W</text>
<text x="397" y="298" text-anchor="middle" fill="currentColor" stroke="none">10 W</text>
<text x="560" y="298" text-anchor="middle" fill="currentColor" stroke="none">100 W</text>
<text x="70" y="26" text-anchor="start" fill="currentColor" stroke="none">Heat in the output stage</text>
<text x="315" y="320" text-anchor="middle" fill="currentColor" stroke="none">Output power into 8 Ω</text>
<text x="70" y="345" text-anchor="start" fill="#2563eb" stroke="none">Class AB, 118 mA</text>
<text x="229" y="345" text-anchor="start" fill="#64748b" stroke="none">Class B</text>
</svg>
{{< /circuit >}}

With 118 mA the stage gives off 11 W at idle, where ideal Class B gives off none. At 100 W both give off about 43 W, and the efficiency is 70%. The *EE Notebook* section gives 50–65% as a practical range, which allows for sagging rails, driver current, and other losses left out here.

Those 11 W per channel are the price of a good handover. They are 5% of what push-pull Class A would cost.

## Holding It Steady

A transistor's base-emitter voltage falls by about 2 mV for each degree of warming. The bias voltage is fixed, so the "missing" voltage turns into extra current. More current makes more heat, which lowers the voltage further.

How fast this happens depends on the emitter resistor. Starting at 100 mA with a fixed bias voltage:

| Junction warms by | Current with 0.22 Ω | Current with almost no resistor |
|-------------------|---------------------|---------------------------------|
| 0 °C | 100 mA | 100 mA |
| 10 °C | 146 mA | 216 mA |
| 20 °C | 200 mA | 463 mA |
| 30 °C | 260 mA | 984 mA |

The resistor turns an explosive rise into a steady one, because extra current drops extra voltage across it. It does not stop the rise.

### When Does It Run Away?

Follow one degree of extra warmth around the loop. It raises the current, the current raises the power, and the power raises the temperature. If one degree comes back as less than one degree, the stage settles. If it comes back as more, it does not. The amount that comes back is:

$$S = \frac{2 \text{ mV/°C} \times V_{rail} \times R_{th}}{R_E + r_e}$$

Here R<sub>th</sub> is the thermal resistance from one junction to the air, and r<sub>e</sub> is the internal resistance, 0.22 Ω at 118 mA. **Thermal runaway** begins when S reaches 1. For the running example, that happens at:

$$R_{th} = \frac{0.44}{0.002 \times 45} = 4.9 \text{ °C/W}$$

That is easy to exceed, for example with one loose mounting screw or dried thermal compound. Larger emitter resistors, lower rails, and better cooling all help. None is enough of a margin to rely on alone.

### Tracking

The remaining defense is to make the bias voltage fall as the output devices warm. The bias transistor is mounted on the heatsink, so its own 2 mV per degree works in the opposite direction and cancels most of the drift.

It cannot cancel all of it. The sensor measures the heatsink, not the junctions. During a loud passage, the junctions are much hotter than the heatsink, and the current runs high. When the music turns quiet the reverse happens: the junctions cool quickly, the heatsink is still warm, and the bias is held too low for a while.

The current therefore wanders around its setting while music plays. Distortion measured after an hour at idle is not quite the distortion that occurs in use.

A lab in [Bias Networks]({{< relref "bias-networks" >}}#try-it-can-it-be-saved) runs this loop live, including the ways it fails.

*Continues in [Bias Networks]({{< relref "bias-networks" >}}) and [Thermal Engineering]({{< relref "thermal-engineering" >}}).*

### MOSFETs Change the Numbers

Lateral power MOSFETs, a type made for audio, behave differently. Above roughly 100 mA their current *falls* with temperature, so they tend to steady themselves. The usual vertical switching types do the same only at much higher currents, above 10 A for the IRFP240, and need thermal tracking at normal bias levels just as bipolar devices do.

MOSFETs also have much lower gain at small currents than bipolar transistors. They generally need more standing current for the same smoothness at the handover, and more loop gain to clean up what is left.

## In the Three Amplifiers

Each maker *publishes* a test voltage rather than a current:

| | Published idle voltage | Implied quiescent current |
|---|------------------------|---------------------------|
| Marantz 2275 | 10 mV across 0.2 + 0.2 Ω | 25 mA, or 5 mV per resistor |
| Onkyo A-8170 | 7.5 mV across 0.47 Ω, with 0.75 Ω bridging the pair | About 36 mA in total |
| Carver M-500t | 6 mV ± 1 mV | Not derived here |

The 26 mV rule applies to emitter followers, so only two of the three can be judged by it. The Onkyo sits well below it. That is a common choice in commercial amplifiers. It runs cooler, leaves more room before thermal runaway, and relies on feedback to clean up a slightly low bias.

The Marantz is a different case. Its [compound output stage]({{< relref "output-stage" >}}) works best with only a few millivolts across the resistors, so its low setting is normal and not a compromise.

A low setting is reasonable in a follower when there is feedback to spare. The table above suggests a few tenths of a percent for one at 25 mA. At 1 kHz, the idealized loop in [Negative Feedback]({{< relref "negative-feedback" >}}) would divide a 1 kHz error by about 500. The high harmonics of the crossover get much less help: at 20 kHz the factor is only 25.

By conduction angle, the Marantz leaves Class A at a peak of roughly 50 mA, only 10 mW into 8 Ω. The Onkyo's 72 mA is about 20 mW.

**The published setting should be used, not the 26 mV rule.** The rest of the amplifier, including its heatsink and bias circuit, was designed around the maker's value.

## Checking the Bias

> **Hazard:** This is a live measurement next to the supply rails. A slip can short the bias network, which turns the output devices fully on and destroys them in moments. Attach insulated clips with the power off and the reservoir capacitors discharged, and do not move them while the amplifier is on.

> **Hazard:** The emitter resistors connect to the output, which is not ground. Use a battery-powered meter across the resistor. Never use the ground clip of a mains-powered oscilloscope there.

1. **Prepare** — no signal, no loudspeaker, and a supply limiter if the history is unknown, as described in [Bring-Up and Troubleshooting]({{< relref "bring-up-and-troubleshooting" >}}).
2. **Turn the trimmer to minimum if it has been replaced or disturbed** — confirm which direction that is from the service manual.
3. **Measure the millivolts across the specified resistor** — divide by its resistance to get the current.
4. **Watch it, not just read it** — it should drift and then level out over 10 to 30 minutes. A reading that keeps climbing is a reason to switch off.
5. **Adjust when warm, in small steps** — then wait and check again.

An old trimmer is itself a risk. If its wiper loses contact, many circuits respond by setting maximum bias. A safer design is arranged so that an open wiper gives minimum bias.

## When It Goes Wrong

| Symptom | Likely cause, and why | What to measure |
|---------|-----------------------|-----------------|
| Heatsink hot at idle, one channel | Bias set too high, a failing bias transistor, or oscillation | Idle voltage across the emitter resistors, then the output on an oscilloscope with no signal |
| Current climbs without leveling out | Poor thermal contact at the bias transistor or output devices | **Switch off.** Then inspect mounting, insulators, and thermal compound |
| Rough at low level, clean when loud | Bias too low, or lost | Idle voltage; THD at 100 mW against 10 W |
| Bias jumps when the trimmer is touched | Worn or dirty trimmer | Its resistance through its full travel, out of circuit and with power off |
| Output devices fail again soon after replacement | The original cause is still there, often in the bias or driver circuit | Every device in the output, driver, and bias stages before power returns; first power through a limiter |
| Emitter resistors show different voltages in parallel devices | Unmatched devices, or a resistor that has gone high | Each resistor's value, with power off |

The Marantz manual warns that direct-coupled stages fail together. A shorted output device often takes its driver and emitter resistor with it, and sometimes the bias transistor. If only the output device is replaced, the new one may meet full bias at the first power-up.

## What Remains

Class AB solved the handover well enough to become the standard. What it did not solve is the voltage. At 1 W, the output peaks at 4 V while the rails wait at 45 V, and the remaining 41 V or more turns the load's own current into heat.

There are two ways out. One is to stop using the output devices as variable resistances at all, which is [Class D]({{< relref "class-d" >}}). The other is to bring the rails closer to the signal, which is [Class G and H]({{< relref "class-g-and-h" >}}).

## Sources

- *Marantz Service Manual, Model 2275*, idle adjustment and parts list
- *Onkyo Service Manual, Integrated Stereo Amplifier Model A-8170*, 120 V schematic
- *Carver M-500t Power Amplifier Service Manual*, idle adjustment
- Renesas 2SK1058, Exicon ECX10N20, and Intersil IRFP240 datasheets, transfer curves; linked from [Semiconductor Devices]({{< relref "semiconductor-devices" >}})
- Further reading, not yet reviewed for this page: Bernard M. Oliver, "Distortion in Complementary-Pair Class-B Amplifiers," *Hewlett-Packard Journal*, 1971
- Douglas Self, *Audio Power Amplifier Design*, 6th edition, for its different use of the names, explained in [Class B]({{< relref "class-b" >}})

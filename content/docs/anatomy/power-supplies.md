---
title: "Power Supplies"
weight: 10
---
{{< katex >}}{{< /katex >}}

# Power Supplies

A water tower lets a small pump serve a whole town. The pump runs in short bursts, the tower holds the reserve, and nobody notices as long as the level stays high enough. If it drops, every tap loses pressure at once.

An amplifier's supply works the same way. The mains tops it up in short bursts, large capacitors hold the reserve, and the music draws it down. The loudspeaker's power comes from here. **The audio output is this supply, metered out by the output devices.**

Values marked *calculated* come from a simple numerical model of the running example, in `tools/power-supply/`. *Published* values come from the three service manuals. Nothing here has been measured.

> **Hazard:** This subject involves mains voltage and stored charge. Reservoir capacitors can hold a dangerous charge long after the plug is pulled. Read [Electrical Safety]({{< relref "electrical-safety" >}}) before removing a cover.

## The Engineering Problem

The mains offers the wrong voltage, in the wrong form, at the wrong moment, with a direct path to earth. The amplifier wants something quite different:

| The mains gives | The amplifier needs |
|-----------------|---------------------|
| 120 V or 230 V AC | Two steady DC rails, one positive and one negative |
| Zero volts, 120 times a second on 60 Hz | Current at any instant |
| A connection to earth and the power station | Isolation from the mains |
| A voltage that varies by several percent | Rails that never exceed the parts' ratings |

Two rails allow the output to swing both ways around zero, so the loudspeaker can connect directly between the output and ground.

The demand itself is awkward. For 100 W into 8 Ω, each rail supplies half sine waves that peak at 5 A. The average is much lower:

$$I_{avg} = \frac{I_{peak}}{\pi} = \frac{5}{\pi} = 1.59 \text{ A}$$

Both rails together deliver about 143 W at 45 V, of which 100 W reaches the load. A moment later the music may need almost nothing.

## Theory of Operation

{{< circuit caption="A simplified split supply. All four diodes point toward the positive rail. The transformer's center tap is the 0 V reference for both." >}}
<svg viewBox="0 0 640 355" width="640" role="img" aria-label="Split linear supply: mains fuse and switch, center-tapped transformer, bridge rectifier, two reservoir capacitors with bleeder resistors, and plus and minus rails about a common ground" fill="none" stroke="currentColor" stroke-width="1.6" font-family="Helvetica,Arial,sans-serif" font-size="13">
  <path d="M30 110H60M90 110H112M112 110L134 98M136 110H180M30 250H180"/><rect x="60" y="104" width="30" height="12"/>
  <circle cx="112" cy="110" r="2.5" fill="currentColor"/><circle cx="136" cy="110" r="2.5" fill="currentColor"/>
  <path d="M180 110a10 10 0 0 1 0 28a10 10 0 0 1 0 28a10 10 0 0 1 0 28a10 10 0 0 1 0 28a10 10 0 0 1 0 28"/>
  <path d="M203 105V255M209 105V255"/>
  <path d="M232 110a10 10 0 0 0 0 35a10 10 0 0 0 0 35a10 10 0 0 0 0 35a10 10 0 0 0 0 35"/>
  <path d="M232 110H320M232 250H380M232 180H590"/>
  <path d="M320 40V320M380 40V320M320 40H590M320 320H590"/>
  <g fill="currentColor"><path d="M310 84H330L320 66Z"/><path d="M370 84H390L380 66Z"/><path d="M310 294H330L320 276Z"/><path d="M370 294H390L380 276Z"/></g>
  <path d="M310 66H330M370 66H390M310 276H330M370 276H390" stroke-width="2.2"/>
  <path d="M450 40V104M450 114V180M434 104H466M434 114H466M450 180V244M450 254V320M434 244H466M434 254H466"/>
  <path d="M520 40V88M520 132V180M520 180V228M520 272V320"/><rect x="512" y="88" width="16" height="44"/><rect x="512" y="228" width="16" height="44"/>
  <g fill="currentColor" stroke="none"><circle cx="320" cy="110" r="3"/><circle cx="380" cy="250" r="3"/><circle cx="450" cy="40" r="3"/><circle cx="450" cy="180" r="3"/><circle cx="450" cy="320" r="3"/><circle cx="520" cy="40" r="3"/><circle cx="520" cy="180" r="3"/><circle cx="520" cy="320" r="3"/>
  <text x="75" y="96" text-anchor="middle">Fuse</text><text x="126" y="88" text-anchor="middle">Switch</text><text x="30" y="184">Mains</text><text x="206" y="96" text-anchor="middle">Transformer</text><text x="350" y="28" text-anchor="middle">Rectifier</text><text x="450" y="28" text-anchor="middle">Reservoirs</text><text x="534" y="28" text-anchor="middle">Bleeders</text>
  <text x="430" y="100" text-anchor="end">+</text><text x="430" y="240" text-anchor="end">+</text>
  <text x="596" y="45">+ rail</text><text x="596" y="185">0 V</text><text x="596" y="325">− rail</text><text x="244" y="172">Center tap</text></g>
</svg>
{{< /circuit >}}

Five parts, each with one job:

- **Transformer** — lowers the voltage and isolates it. Energy crosses through a magnetic field, so no wire joins the two sides.
- **Rectifier** — steers both halves of the AC cycle to the correct rail.
- **Reservoir capacitors** — carry the load while the mains is too low to help.
- **Bleeder resistors** — drain the reservoirs after switch-off. Not every amplifier has them.
- **Fuse** — opens if something fails short.

### Short, Hard Pulses

The capacitor charges only while the rectified voltage is above the voltage it already holds. That is a brief moment near each peak of the mains.

{{< circuit caption="Calculated for the running example at 100 W, treated as a steady 1.59 A from one rail. The capacitor is refilled in pulses that peak at 7 A." >}}
<svg viewBox="0 0 600 385" width="600" role="img" aria-label="Rail voltage and charging current: the capacitor charges in short pulses of several amps while the load draws a steady 1.6 amps" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M60 190H560M60 126H560M60 62H560M60 350H560M60 295H560M60 240H560" stroke-width="0.8" opacity="0.3"/>
<path d="M60.0 190.0L61.8 186.5L63.6 179.9L65.4 173.3L67.2 166.7L69.0 160.2L70.8 153.8L72.6 147.4L74.4 141.2L76.2 135.0L78.0 129.0L79.8 123.1L81.6 117.3L83.4 111.7L85.2 106.2L87.0 101.0L88.8 95.9L90.6 91.0L92.4 86.3L94.2 81.8L96.0 77.6L97.8 73.6L99.6 69.9L101.4 66.4L103.2 63.1L105.0 60.1L106.8 57.4L108.6 55.0L110.4 52.8L112.2 51.0L114.0 49.4L115.8 48.1L117.6 47.1L119.4 46.4L121.2 46.0L123.0 45.9L124.8 46.1L126.6 46.7L128.4 47.5L130.2 48.6L132.0 50.0L133.8 51.7L135.6 53.6L137.4 55.9L139.2 58.4L141.0 61.3L142.8 64.3L144.6 67.7L146.4 71.3L148.2 75.1L150.0 79.2L151.8 83.6L153.6 88.1L155.4 92.9L157.2 97.8L159.0 103.0L160.8 108.3L162.6 113.8L164.4 119.5L166.2 125.3L168.0 131.3L169.8 137.4L171.6 143.6L173.4 149.9L175.2 156.3L177.0 162.7L178.8 169.3L180.6 175.8L182.4 182.4L184.2 189.1L186.0 189.4L187.8 182.8L189.6 176.2L191.4 169.6L193.2 163.1L195.0 156.6L196.8 150.2L198.6 143.9L200.4 137.7L202.2 131.6L204.0 125.7L205.8 119.8L207.6 114.1L209.4 108.6L211.2 103.3L213.0 98.1L214.8 93.1L216.6 88.4L218.4 83.8L220.2 79.5L222.0 75.4L223.8 71.5L225.6 67.9L227.4 64.5L229.2 61.4L231.0 58.6L232.8 56.0L234.6 53.8L236.4 51.8L238.2 50.1L240.0 48.6L241.8 47.5L243.6 46.7L245.4 46.2L247.2 45.9L249.0 46.0L250.8 46.4L252.6 47.1L254.4 48.0L256.2 49.3L258.0 50.9L259.8 52.7L261.6 54.9L263.4 57.3L265.2 60.0L267.0 62.9L268.8 66.2L270.6 69.7L272.4 73.4L274.2 77.4L276.0 81.6L277.8 86.1L279.6 90.7L281.4 95.6L283.2 100.7L285.0 105.9L286.8 111.4L288.6 117.0L290.4 122.7L292.2 128.6L294.0 134.7L295.8 140.8L297.6 147.1L299.4 153.4L301.2 159.9L303.0 166.4L304.8 172.9L306.6 179.5L308.4 186.1L310.2 190.0L312.0 185.7L313.8 179.1L315.6 172.5L317.4 166.0L319.2 159.5L321.0 153.1L322.8 146.7L324.6 140.5L326.4 134.3L328.2 128.3L330.0 122.4L331.8 116.7L333.6 111.1L335.4 105.6L337.2 100.4L339.0 95.3L340.8 90.5L342.6 85.8L344.4 81.4L346.2 77.2L348.0 73.2L349.8 69.5L351.6 66.0L353.4 62.8L355.2 59.8L357.0 57.1L358.8 54.7L360.6 52.6L362.4 50.8L364.2 49.2L366.0 48.0L367.8 47.0L369.6 46.4L371.4 46.0L373.2 45.9L375.0 46.2L376.8 46.7L378.6 47.6L380.4 48.7L382.2 50.1L384.0 51.9L385.8 53.9L387.6 56.2L389.4 58.7L391.2 61.6L393.0 64.7L394.8 68.1L396.6 71.7L398.4 75.6L400.2 79.7L402.0 84.0L403.8 88.6L405.6 93.4L407.4 98.4L409.2 103.6L411.0 108.9L412.8 114.5L414.6 120.2L416.4 126.0L418.2 132.0L420.0 138.1L421.8 144.3L423.6 150.6L425.4 157.0L427.2 163.5L429.0 170.0L430.8 176.6L432.6 183.2L434.4 189.8L436.2 188.7L438.0 182.1L439.8 175.5L441.6 168.9L443.4 162.4L445.2 155.9L447.0 149.5L448.8 143.2L450.6 137.0L452.4 131.0L454.2 125.0L456.0 119.2L457.8 113.5L459.6 108.0L461.4 102.7L463.2 97.5L465.0 92.6L466.8 87.8L468.6 83.3L470.4 79.0L472.2 74.9L474.0 71.1L475.8 67.5L477.6 64.2L479.4 61.1L481.2 58.3L483.0 55.8L484.8 53.5L486.6 51.6L488.4 49.9L490.2 48.5L492.0 47.4L493.8 46.6L495.6 46.1L497.4 45.9L499.2 46.0L501.0 46.5L502.8 47.2L504.6 48.2L506.4 49.5L508.2 51.1L510.0 52.9L511.8 55.1L513.6 57.6L515.4 60.3L517.2 63.3L519.0 66.5L520.8 70.1L522.6 73.8L524.4 77.8L526.2 82.1L528.0 86.6L529.8 91.3L531.6 96.1L533.4 101.2L535.2 106.5L537.0 112.0L538.8 117.6L540.6 123.4L542.4 129.3L544.2 135.3L546.0 141.5L547.8 147.8L549.6 154.1L551.4 160.6L553.2 167.1L555.0 173.6L556.8 180.2L558.6 186.8" stroke="#64748b" stroke-width="1.4" stroke-dasharray="4 4"/>
<path d="M60.0 66.6L61.8 66.7L63.6 66.8L65.4 66.8L67.2 66.9L69.0 67.0L70.8 67.0L72.6 67.1L74.4 67.1L76.2 67.2L78.0 67.3L79.8 67.3L81.6 67.4L83.4 67.4L85.2 67.5L87.0 67.6L88.8 67.6L90.6 67.7L92.4 67.7L94.2 67.8L96.0 67.9L97.8 67.9L99.6 68.0L101.4 68.0L103.2 68.0L105.0 67.9L106.8 67.7L108.6 67.6L110.4 67.4L112.2 67.3L114.0 67.1L115.8 66.8L117.6 66.6L119.4 66.4L121.2 66.2L123.0 66.0L124.8 65.8L126.6 65.6L128.4 65.5L130.2 65.3L132.0 65.2L133.8 65.1L135.6 65.1L137.4 65.0L139.2 65.0L141.0 65.1L142.8 65.2L144.6 65.3L146.4 65.3L148.2 65.4L150.0 65.5L151.8 65.5L153.6 65.6L155.4 65.6L157.2 65.7L159.0 65.8L160.8 65.8L162.6 65.9L164.4 65.9L166.2 66.0L168.0 66.1L169.8 66.1L171.6 66.2L173.4 66.3L175.2 66.3L177.0 66.4L178.8 66.4L180.6 66.5L182.4 66.6L184.2 66.6L186.0 66.7L187.8 66.7L189.6 66.8L191.4 66.9L193.2 66.9L195.0 67.0L196.8 67.0L198.6 67.1L200.4 67.2L202.2 67.2L204.0 67.3L205.8 67.4L207.6 67.4L209.4 67.5L211.2 67.5L213.0 67.6L214.8 67.7L216.6 67.7L218.4 67.8L220.2 67.8L222.0 67.9L223.8 68.0L225.6 68.0L227.4 68.0L229.2 67.9L231.0 67.8L232.8 67.7L234.6 67.5L236.4 67.3L238.2 67.1L240.0 66.9L241.8 66.7L243.6 66.5L245.4 66.3L247.2 66.1L249.0 65.9L250.8 65.7L252.6 65.5L254.4 65.4L256.2 65.3L258.0 65.2L259.8 65.1L261.6 65.0L263.4 65.0L265.2 65.1L267.0 65.1L268.8 65.2L270.6 65.3L272.4 65.4L274.2 65.4L276.0 65.5L277.8 65.6L279.6 65.6L281.4 65.7L283.2 65.7L285.0 65.8L286.8 65.9L288.6 65.9L290.4 66.0L292.2 66.0L294.0 66.1L295.8 66.2L297.6 66.2L299.4 66.3L301.2 66.3L303.0 66.4L304.8 66.5L306.6 66.5L308.4 66.6L310.2 66.7L312.0 66.7L313.8 66.8L315.6 66.8L317.4 66.9L319.2 67.0L321.0 67.0L322.8 67.1L324.6 67.1L326.4 67.2L328.2 67.3L330.0 67.3L331.8 67.4L333.6 67.5L335.4 67.5L337.2 67.6L339.0 67.6L340.8 67.7L342.6 67.8L344.4 67.8L346.2 67.9L348.0 67.9L349.8 68.0L351.6 68.0L353.4 67.9L355.2 67.9L357.0 67.7L358.8 67.6L360.6 67.4L362.4 67.2L364.2 67.0L366.0 66.8L367.8 66.6L369.6 66.4L371.4 66.2L373.2 66.0L375.0 65.8L376.8 65.6L378.6 65.4L380.4 65.3L382.2 65.2L384.0 65.1L385.8 65.1L387.6 65.0L389.4 65.1L391.2 65.1L393.0 65.2L394.8 65.3L396.6 65.3L398.4 65.4L400.2 65.5L402.0 65.5L403.8 65.6L405.6 65.7L407.4 65.7L409.2 65.8L411.0 65.8L412.8 65.9L414.6 66.0L416.4 66.0L418.2 66.1L420.0 66.1L421.8 66.2L423.6 66.3L425.4 66.3L427.2 66.4L429.0 66.4L430.8 66.5L432.6 66.6L434.4 66.6L436.2 66.7L438.0 66.8L439.8 66.8L441.6 66.9L443.4 66.9L445.2 67.0L447.0 67.1L448.8 67.1L450.6 67.2L452.4 67.2L454.2 67.3L456.0 67.4L457.8 67.4L459.6 67.5L461.4 67.5L463.2 67.6L465.0 67.7L466.8 67.7L468.6 67.8L470.4 67.9L472.2 67.9L474.0 68.0L475.8 68.0L477.6 68.0L479.4 67.9L481.2 67.8L483.0 67.7L484.8 67.5L486.6 67.3L488.4 67.1L490.2 66.9L492.0 66.7L493.8 66.5L495.6 66.3L497.4 66.1L499.2 65.9L501.0 65.7L502.8 65.5L504.6 65.4L506.4 65.2L508.2 65.1L510.0 65.1L511.8 65.0L513.6 65.0L515.4 65.1L517.2 65.2L519.0 65.3L520.8 65.3L522.6 65.4L524.4 65.4L526.2 65.5L528.0 65.6L529.8 65.6L531.6 65.7L533.4 65.7L535.2 65.8L537.0 65.9L538.8 65.9L540.6 66.0L542.4 66.1L544.2 66.1L546.0 66.2L547.8 66.2L549.6 66.3L551.4 66.4L553.2 66.4L555.0 66.5L556.8 66.5L558.6 66.6" stroke="#2563eb" stroke-width="2.2"/>
<path d="M60.0 350.0L61.8 350.0L63.6 350.0L65.4 350.0L67.2 350.0L69.0 350.0L70.8 350.0L72.6 350.0L74.4 350.0L76.2 350.0L78.0 350.0L79.8 350.0L81.6 350.0L83.4 350.0L85.2 350.0L87.0 350.0L88.8 350.0L90.6 350.0L92.4 350.0L94.2 350.0L96.0 350.0L97.8 350.0L99.6 350.0L101.4 343.7L103.2 331.5L105.0 320.4L106.8 310.5L108.6 301.8L110.4 294.2L112.2 287.7L114.0 282.5L115.8 278.3L117.6 275.4L119.4 273.5L121.2 272.9L123.0 273.3L124.8 274.8L126.6 277.5L128.4 281.2L130.2 285.9L132.0 291.7L133.8 298.5L135.6 306.3L137.4 315.1L139.2 324.7L141.0 335.3L142.8 346.7L144.6 350.0L146.4 350.0L148.2 350.0L150.0 350.0L151.8 350.0L153.6 350.0L155.4 350.0L157.2 350.0L159.0 350.0L160.8 350.0L162.6 350.0L164.4 350.0L166.2 350.0L168.0 350.0L169.8 350.0L171.6 350.0L173.4 350.0L175.2 350.0L177.0 350.0L178.8 350.0L180.6 350.0L182.4 350.0L184.2 350.0L186.0 350.0L187.8 350.0L189.6 350.0L191.4 350.0L193.2 350.0L195.0 350.0L196.8 350.0L198.6 350.0L200.4 350.0L202.2 350.0L204.0 350.0L205.8 350.0L207.6 350.0L209.4 350.0L211.2 350.0L213.0 350.0L214.8 350.0L216.6 350.0L218.4 350.0L220.2 350.0L222.0 350.0L223.8 350.0L225.6 349.5L227.4 336.8L229.2 325.2L231.0 314.8L232.8 305.5L234.6 297.4L236.4 290.4L238.2 284.7L240.0 280.0L241.8 276.5L243.6 274.2L245.4 273.0L247.2 273.0L249.0 274.0L250.8 276.2L252.6 279.4L254.4 283.7L256.2 289.0L258.0 295.4L259.8 302.8L261.6 311.1L263.4 320.3L265.2 330.5L267.0 341.6L268.8 350.0L270.6 350.0L272.4 350.0L274.2 350.0L276.0 350.0L277.8 350.0L279.6 350.0L281.4 350.0L283.2 350.0L285.0 350.0L286.8 350.0L288.6 350.0L290.4 350.0L292.2 350.0L294.0 350.0L295.8 350.0L297.6 350.0L299.4 350.0L301.2 350.0L303.0 350.0L304.8 350.0L306.6 350.0L308.4 350.0L310.2 350.0L312.0 350.0L313.8 350.0L315.6 350.0L317.4 350.0L319.2 350.0L321.0 350.0L322.8 350.0L324.6 350.0L326.4 350.0L328.2 350.0L330.0 350.0L331.8 350.0L333.6 350.0L335.4 350.0L337.2 350.0L339.0 350.0L340.8 350.0L342.6 350.0L344.4 350.0L346.2 350.0L348.0 350.0L349.8 350.0L351.6 342.3L353.4 330.2L355.2 319.3L357.0 309.5L358.8 300.9L360.6 293.4L362.4 287.1L364.2 281.9L366.0 277.9L367.8 275.1L369.6 273.4L371.4 272.8L373.2 273.4L375.0 275.1L376.8 277.8L378.6 281.7L380.4 286.5L382.2 292.4L384.0 299.4L385.8 307.3L387.6 316.1L389.4 325.9L391.2 336.5L393.0 348.1L394.8 350.0L396.6 350.0L398.4 350.0L400.2 350.0L402.0 350.0L403.8 350.0L405.6 350.0L407.4 350.0L409.2 350.0L411.0 350.0L412.8 350.0L414.6 350.0L416.4 350.0L418.2 350.0L420.0 350.0L421.8 350.0L423.6 350.0L425.4 350.0L427.2 350.0L429.0 350.0L430.8 350.0L432.6 350.0L434.4 350.0L436.2 350.0L438.0 350.0L439.8 350.0L441.6 350.0L443.4 350.0L445.2 350.0L447.0 350.0L448.8 350.0L450.6 350.0L452.4 350.0L454.2 350.0L456.0 350.0L457.8 350.0L459.6 350.0L461.4 350.0L463.2 350.0L465.0 350.0L466.8 350.0L468.6 350.0L470.4 350.0L472.2 350.0L474.0 350.0L475.8 348.0L477.6 335.4L479.4 324.0L481.2 313.7L483.0 304.5L484.8 296.6L486.6 289.7L488.4 284.1L490.2 279.6L492.0 276.2L493.8 274.0L495.6 273.0L497.4 273.0L499.2 274.2L501.0 276.5L502.8 279.8L504.6 284.2L506.4 289.7L508.2 296.2L510.0 303.6L511.8 312.1L513.6 321.4L515.4 331.7L517.2 342.8L519.0 350.0L520.8 350.0L522.6 350.0L524.4 350.0L526.2 350.0L528.0 350.0L529.8 350.0L531.6 350.0L533.4 350.0L535.2 350.0L537.0 350.0L538.8 350.0L540.6 350.0L542.4 350.0L544.2 350.0L546.0 350.0L547.8 350.0L549.6 350.0L551.4 350.0L553.2 350.0L555.0 350.0L556.8 350.0L558.6 350.0" stroke="#dc2626" stroke-width="2.2"/>
<path d="M60 332.5H560" stroke="#16a34a" stroke-width="1.8"/>
<text x="60" y="24" text-anchor="start" fill="currentColor" stroke="none" font-weight="bold">Voltage on one rail</text>
<text x="60" y="222" text-anchor="start" fill="currentColor" stroke="none" font-weight="bold">Current</text>
<text x="52" y="194" text-anchor="end" fill="currentColor" stroke="none">0 V</text>
<text x="52" y="130" text-anchor="end" fill="currentColor" stroke="none">20 V</text>
<text x="52" y="66" text-anchor="end" fill="currentColor" stroke="none">40 V</text>
<text x="52" y="354" text-anchor="end" fill="currentColor" stroke="none">0 A</text>
<text x="52" y="299" text-anchor="end" fill="currentColor" stroke="none">5 A</text>
<text x="52" y="244" text-anchor="end" fill="currentColor" stroke="none">10 A</text>
<text x="200" y="24" text-anchor="start" fill="#2563eb" stroke="none">Rail</text>
<text x="240" y="24" text-anchor="start" fill="#64748b" stroke="none">Rectified, before the capacitor</text>
<text x="130" y="222" text-anchor="start" fill="#dc2626" stroke="none">Charging the capacitor</text>
<text x="280" y="222" text-anchor="start" fill="#16a34a" stroke="none">Drawn by the amplifier</text>
<text x="560" y="372" text-anchor="end" fill="currentColor" stroke="none">Two cycles of 60 Hz mains</text>
</svg>
{{< /circuit >}}

The diodes conduct for only about a third of the time. Everything that leaves during a whole interval has to return in that window, so the pulses are far larger than the average current. Three consequences follow:

- **The transformer runs hotter than the DC suggests** — heating depends on RMS current, and a peaky waveform has a high one.
- **The rail sags under load** — the pulses drop voltage in the winding resistance.
- **The wiring carries hum** — any ground shared with the pulses picks up a voltage from them.

### Ripple and Sag Are Different

**Ripple** is the sawtooth left on the rail as the capacitor drains and refills. It is reduced with more capacitance. **Sag** is the fall in the average voltage under load. It is mostly the transformer's resistance, and more capacitance hardly touches it.

The two are easily confused, because both appear when the amplifier works hard and both reduce headroom.

## Mathematical Model

### Unloaded Voltage

A capacitor with no load charges to the peak of the secondary voltage, less one diode drop. A winding rated at 30 V delivers its rated voltage at rated current, and more with nothing connected. With 8% regulation:

$$V_{rail} = 30 \times 1.08 \times \sqrt{2} - 0.8 = 45.0 \text{ V}$$

The mains can run high as well. Ten percent more takes this rail to about 49.6 V, which is the figure that matters for the voltage ratings of capacitors and transistors.

### Ripple

The capacitor supplies the load current for up to one interval between peaks:

$$V_{ripple} \approx \frac{I_{avg}}{2 f C} = \frac{1.59}{2 \times 60 \times 0.01} = 1.3 \text{ V}$$

This overestimates, because the capacitor is being refilled for part of the interval. The model gives 0.9 V. [What Makes It Hard?]({{< relref "what-makes-it-hard" >}}) used the full 5 A peak and found 4 V. That is the harshest case, a peak held for a whole interval.

### Transformer Current

For a bridge rectifier feeding a capacitor, the RMS current in the winding is related to the DC current by a simple factor:

$$I_{rms} \approx k \times I_{DC}$$

| Source | *k* |
|--------|-----|
| Hammond's transformer guide (*published*) | 1.6 |
| Elliott Sound Products (*published*) | 1.8 |
| This model, 160 VA transformer (*calculated*) | 1.9 |
| This model, 300 VA transformer (*calculated*) | 2.1 to 2.2 |

They differ because the factor depends on resistance. A better transformer has less of it, so its pulses are narrower and taller.

With *k* = 1.9, continuous full power needs 3 A from each 30 V winding, or about 180 VA. That is for **one** channel delivering 100 W.

### Energy

Each 10,000 µF capacitor holds 10 J at 45 V, but most of it cannot be used. The amplifier clips once the rail falls by a few volts:

$$E = \tfrac{1}{2} C (V_1^2 - V_2^2) = \tfrac{1}{2} \times 0.01 \times (45^2 - 42^2) = 1.3 \text{ J}$$

At full power, each rail delivers 0.6 J in one interval between mains peaks. The usable reserve lasts about two intervals. **A reservoir smooths the supply and covers brief peaks. It is not a battery.**

## Circuit Topologies

| Supply | How it works | Where it fits |
|--------|--------------|---------------|
| **Linear, unregulated** | The circuit above | Most conventional amplifiers, including the Marantz and Onkyo |
| **Linear, one per channel** | Two complete supplies, or two windings and two bridges | Separation between channels, at more weight and cost |
| **Linear, regulated** | A series transistor holds the rail constant | Low-power stages; rarely the main rails |
| **Phase-controlled** | A switch in the primary admits part of each mains cycle | Carver M-500t |
| **Switch-mode** | Mains is rectified first, then switched at high frequency through a small transformer | Modern lightweight and Class D amplifiers |

### Why the Main Rails Are Rarely Regulated

A series regulator must drop a few volts even at the worst moment. At all other times it drops more, at the full load current. That heat is added to the output stage's own, and the regulator's transistors must be about as large as the output devices.

The amplifier already rejects most of what a regulator would remove. The input and voltage stages are the sensitive ones, and they draw only milliamps. Cleaning their supply is cheap.

The Onkyo shows both methods (*published* values, *calculated* results):

- **A filter for the driver stages** — 30 Ω and 220 µF between each main rail and the stages before the output devices. The corner is 24 Hz, which cuts 120 Hz ripple by about 14 dB. It also slows the effect of a sagging rail.
- **A regulator for the op-amp stages** — a 22 V zener and a pass transistor on each side, marked +22.3 V and −22.5 V.

The Marantz has a regulated supply too. Its adjustment procedure sets it to 35 V.

### Switch-Mode Supplies

A transformer's core has to support a certain voltage for a certain time in each half cycle. Raising the frequency shortens the time, so the core shrinks.

Assume 1.2 T in an iron core at 60 Hz and 0.2 T in a ferrite core at 100 kHz. The product of turns and core area then falls by a factor of about 280. That is why a supply for several hundred watts can weigh less than a kilogram.

The price is complexity, radio-frequency noise to contain, and overload behavior set by a controller rather than by copper and iron. Many shut down abruptly where a linear supply would sag.

> **Hazard:** A switch-mode supply rectifies the mains directly. Its primary capacitor holds about 170 V on 120 V mains, or 325 V on 230 V mains, with no isolation from earth. It is a different class of repair from a conventional supply, and an earthed oscilloscope clip on that side is dangerous.

### The Carver: Control Before the Transformer

{{< graphviz >}}
digraph carver {
  bgcolor="transparent";
  rankdir=LR;
  node [shape=box, style="rounded,filled", fillcolor="#ffffff", color="#2563eb", fontcolor="#1e293b", fontname="Helvetica,Arial,sans-serif", fontsize=12, margin="0.18,0.08"];
  edge [color="#2563eb", arrowsize=0.7];

  mains [label="Mains"];
  triac [label="Triac", fillcolor="#fef2f2", color="#dc2626"];
  gate [label="Gate trigger", fillcolor="#fef2f2", color="#dc2626"];
  xfmr [label="Transformer"];
  rails [label="Rectifiers\n±40 V and ±74 V"];
  error [label="Compare with\n10 V reference"];
  opto [label="Optocoupler"];

  mains -> triac -> xfmr -> rails -> error -> opto;
  opto -> gate [constraint=false];
  gate -> triac [constraint=false];
}
{{< /graphviz >}}

A triac is a switch that can be turned on at any moment and turns itself off when the current next reaches zero. The Carver places one in series with the transformer's primary. Red boxes are on the mains side.

A fraction of the rail voltage is compared with a 10 V reference. The error crosses back to the mains side as light, through an optocoupler, and moves the instant at which the triac fires.

{{< circuit caption="A sketch of phase control. The transformer receives only the shaded part of each half cycle." >}}
<svg viewBox="0 0 600 245" width="600" role="img" aria-label="One mains cycle with a triac firing late for light demand and earlier for heavy demand" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M60 130H290" stroke-width="0.8" opacity="0.3"/>
<path d="M60.0 130.0L62.6 124.4L65.1 118.9L67.7 113.4L70.2 107.9L72.8 102.6L75.3 97.5L77.9 92.4L80.4 87.6L83.0 83.0L85.6 78.6L88.1 74.4L90.7 70.5L93.2 67.0L95.8 63.7L98.3 60.7L100.9 58.1L103.4 55.8L106.0 53.9L108.6 52.4L111.1 51.2L113.7 50.4L116.2 50.0L118.8 50.0L121.3 50.4L123.9 51.2L126.4 52.4L129.0 53.9L131.6 55.8L134.1 58.1L136.7 60.7L139.2 63.7L141.8 67.0L144.3 70.5L146.9 74.4L149.4 78.6L152.0 83.0L154.6 87.6L157.1 92.4L159.7 97.5L162.2 102.6L164.8 107.9L167.3 113.4L169.9 118.9L172.4 124.4L175.0 130.0L177.6 135.6L180.1 141.1L182.7 146.6L185.2 152.1L187.8 157.4L190.3 162.5L192.9 167.6L195.4 172.4L198.0 177.0L200.6 181.4L203.1 185.6L205.7 189.5L208.2 193.0L210.8 196.3L213.3 199.3L215.9 201.9L218.4 204.2L221.0 206.1L223.6 207.6L226.1 208.8L228.7 209.6L231.2 210.0L233.8 210.0L236.3 209.6L238.9 208.8L241.4 207.6L244.0 206.1L246.6 204.2L249.1 201.9L251.7 199.3L254.2 196.3L256.8 193.0L259.3 189.5L261.9 185.6L264.4 181.4L267.0 177.0L269.6 172.4L272.1 167.6L274.7 162.5L277.2 157.4L279.8 152.1L282.3 146.6L284.9 141.1L287.4 135.6L290.0 130.0" stroke="#64748b" stroke-width="1.4" stroke-dasharray="4 4"/>
<path d="M152.6 130L152.6 84.1L154.6 87.6L156.5 91.2L158.4 94.9L160.3 98.7L162.2 102.6L164.1 106.6L166.1 110.6L168.0 114.7L169.9 118.9L171.8 123.0L173.7 127.2L175.0 130.0Z" fill="#2563eb" fill-opacity="0.25" stroke="#2563eb" stroke-width="2"/>
<path d="M267.6 130L267.6 175.9L269.6 172.4L271.5 168.8L273.4 165.1L275.3 161.3L277.2 157.4L279.1 153.4L281.1 149.4L283.0 145.3L284.9 141.1L286.8 137.0L288.7 132.8L290.0 130.0Z" fill="#2563eb" fill-opacity="0.25" stroke="#2563eb" stroke-width="2"/>
<text x="60" y="24" text-anchor="start" fill="currentColor" stroke="none" font-weight="bold">Light demand</text>
<text x="60" y="42" text-anchor="start" fill="#2563eb" stroke="none">late firing, a short slice</text>
<path d="M330 130H560" stroke-width="0.8" opacity="0.3"/>
<path d="M330.0 130.0L332.6 124.4L335.1 118.9L337.7 113.4L340.2 107.9L342.8 102.6L345.3 97.5L347.9 92.4L350.4 87.6L353.0 83.0L355.6 78.6L358.1 74.4L360.7 70.5L363.2 67.0L365.8 63.7L368.3 60.7L370.9 58.1L373.4 55.8L376.0 53.9L378.6 52.4L381.1 51.2L383.7 50.4L386.2 50.0L388.8 50.0L391.3 50.4L393.9 51.2L396.4 52.4L399.0 53.9L401.6 55.8L404.1 58.1L406.7 60.7L409.2 63.7L411.8 67.0L414.3 70.5L416.9 74.4L419.4 78.6L422.0 83.0L424.6 87.6L427.1 92.4L429.7 97.5L432.2 102.6L434.8 107.9L437.3 113.4L439.9 118.9L442.4 124.4L445.0 130.0L447.6 135.6L450.1 141.1L452.7 146.6L455.2 152.1L457.8 157.4L460.3 162.5L462.9 167.6L465.4 172.4L468.0 177.0L470.6 181.4L473.1 185.6L475.7 189.5L478.2 193.0L480.8 196.3L483.3 199.3L485.9 201.9L488.4 204.2L491.0 206.1L493.6 207.6L496.1 208.8L498.7 209.6L501.2 210.0L503.8 210.0L506.3 209.6L508.9 208.8L511.4 207.6L514.0 206.1L516.6 204.2L519.1 201.9L521.7 199.3L524.2 196.3L526.8 193.0L529.3 189.5L531.9 185.6L534.4 181.4L537.0 177.0L539.6 172.4L542.1 167.6L544.7 162.5L547.2 157.4L549.8 152.1L552.3 146.6L554.9 141.1L557.4 135.6L560.0 130.0" stroke="#64748b" stroke-width="1.4" stroke-dasharray="4 4"/>
<path d="M393.9 130L393.9 51.2L395.8 52.1L397.7 53.1L399.6 54.4L401.6 55.8L403.5 57.5L405.4 59.4L407.3 61.4L409.2 63.7L411.1 66.1L413.1 68.7L415.0 71.5L416.9 74.4L418.8 77.5L420.7 80.7L422.6 84.1L424.6 87.6L426.5 91.2L428.4 94.9L430.3 98.7L432.2 102.6L434.1 106.6L436.1 110.6L438.0 114.7L439.9 118.9L441.8 123.0L443.7 127.2L445.0 130.0Z" fill="#2563eb" fill-opacity="0.25" stroke="#2563eb" stroke-width="2"/>
<path d="M508.9 130L508.9 208.8L510.8 207.9L512.7 206.9L514.6 205.6L516.6 204.2L518.5 202.5L520.4 200.6L522.3 198.6L524.2 196.3L526.1 193.9L528.1 191.3L530.0 188.5L531.9 185.6L533.8 182.5L535.7 179.3L537.6 175.9L539.6 172.4L541.5 168.8L543.4 165.1L545.3 161.3L547.2 157.4L549.1 153.4L551.1 149.4L553.0 145.3L554.9 141.1L556.8 137.0L558.7 132.8L560.0 130.0Z" fill="#2563eb" fill-opacity="0.25" stroke="#2563eb" stroke-width="2"/>
<text x="330" y="24" text-anchor="start" fill="currentColor" stroke="none" font-weight="bold">Heavy demand</text>
<text x="330" y="42" text-anchor="start" fill="#2563eb" stroke="none">earlier firing, a longer slice</text>
<text x="560" y="232" text-anchor="end" fill="currentColor" stroke="none">One mains cycle each</text>
</svg>
{{< /circuit >}}

**Why this allows a light transformer.** A transformer draws an idling current even with no load, and too few turns make that current excessive. A conventional design avoids this with many turns on a large core.

An earlier Carver patent describes the way around it: block the first part of each half cycle, when the capacitors could not charge anyway. The idling current has less time to build, so fewer turns will do. At high demand, the triac fires earlier and losses rise. The patent accepts this, because music rarely demands full power for long.

The patent also feeds the audio signal into the control. In this M-500t schematic, only a connection to the rails was found. The trimmer is set for 74 V (*published*).

One transformer feeds three rectifiers: ±40 V and ±74 V for the output stage, and a separate ±74 V for the earlier stages. [Class G and H]({{< relref "class-g-and-h" >}}) covers how the output stage moves between them.

### The Three Side by Side

*Published* values, for 120 V models:

| | Marantz 2275 | Onkyo A-8170 | Carver M-500t |
|---|---|---|---|
| Main rails, no signal | ±48 V | +52.9 V and −51.7 V | ±40 V, ±74 V |
| Reservoirs, each rail | 13,000 µF, 55 V | 12,000 µF, 63 V | 6800 µF, 50 V and 6800 µF, 80 V, plus 2200 µF, 80 V |
| Mains fuse | 5 A | 6 A | 10 A |
| Regulation of main rails | None | None | Triac in the primary |

The Onkyo has an unusual detail. Its center tap does not connect straight to ground, but through two diodes back to back. The manual does not explain them. They would keep small differences between the two rails' charging currents out of the ground wiring. They would also let the center tap rest one diode drop away from ground, which would explain why the marked rails differ by 1.2 V. Both are inferences.

## Design Trade-offs

### Capacitance

*Calculated* for a 160 VA transformer with 30 V windings and 45 V unloaded rails, assuming the output stage needs 2 V of its own. One channel driven:

| Each reservoir | Ripple at 1.59 A | Lowest rail voltage | Clean output |
|----------------|------------------|---------------------|--------------|
| 2,200 µF | 4.1 V | 36.3 V | 66–77 W |
| 4,700 µF | 1.9 V | 37.6 V | 78–81 W |
| 10,000 µF | 0.9 V | 38.1 V | 83 W |
| 22,000 µF | 0.5 V | 38.4 V | 84–85 W |

The ranges cover 20 Hz and 1 kHz. Going from 2,200 to 10,000 µF is worthwhile. Beyond that, the reward is a watt or two, plus a harder start, a larger stored charge, and more expense. What remains is sag.

### The Transformer

**No row in that table reaches 100 W.** A supply that measures ±45 V with no load is not a ±45 V supply at full power. The average falls to 38.6 V.

| Transformer | Unloaded rail | Average rail at 100 W | One channel, clean | Two channels, clean |
|-------------|---------------|-----------------------|--------------------|---------------------|
| 30 V, 160 VA | 45.0 V | 38.6 V | About 83 W | About 70 W |
| 30 V, 300 VA | 44.2 V | 40.6 V | About 90 W | About 80 W |
| 35 V, 300 VA | 51.7 V | 47.1 V | About 120 W | About 105 W |

The third one meets the goal. The rails must start near 52 V to hold 45 V when it counts. The other chapters use ±45 V as a round number for a supply that does not move. In a real design, **that number is the rail under load**, and every device must also survive the higher voltage at idle.

The table also shows why ratings say "both channels driven", and why an amplifier can give more in a short burst than it can sustain. The Onkyo's *published* 170 W into 4 Ω and 224 W into 2 Ω are dynamic ratings.

How large is large enough depends on the use. Music averages far below full power, so many amplifiers use a transformer that could not sustain continuous full output without overheating. Elliott suggests a VA rating at least equal to the amplifier's total power, and more for a stiffer supply.

### The Other Compromises

| Choice | More gives | More costs |
|--------|------------|------------|
| Capacitance | Less ripple, brief reserve | Inrush, stored energy, size |
| Transformer VA | Less sag, cooler winding | Weight, price, inrush |
| Rail voltage | Headroom | Heat in the output stage, voltage stress |
| Separate channel supplies | Less interaction | Almost twice the parts |
| Regulation | Steady voltage | Heat, or complexity |

### Inrush

At switch-on the capacitors are empty and look like a short circuit. If the mains is at its peak, the 160 VA example draws 49 A from each half of the secondary and 26 A from the mains (*calculated*). The 300 VA, 35 V version draws about 63 A from the mains. Normal current at full power is under 2 A.

That counts the capacitors only. The transformer's core can saturate at switch-on as well, mostly when the switch closes as the mains crosses zero. Large toroids are the worst.

A resistor or thermistor in the primary limits the surge. In the model, 10 Ω cuts the peak from 26 A to 10 A. A relay then bypasses it after a fraction of a second. If the relay fails to close, a plain resistor can burn.

This is why mains fuses in amplifiers are usually slow-blow types. A fast fuse of the same rating may open at every switch-on.

*Continues in [Power Sequencing]({{< relref "power-sequencing" >}}).*

### Grounding the Reservoirs

{{< circuit caption="The amplifier's ground is taken from a branch, not from the link that carries the charging pulses." >}}
<svg viewBox="0 0 600 270" width="600" role="img" aria-label="Ground wiring: charging pulses flow in the link between the two reservoir capacitors, and the amplifier ground is taken from a separate branch off that link" fill="none" stroke="currentColor" stroke-width="1.6" font-family="Helvetica,Arial,sans-serif" font-size="13">
  <path d="M60 40H200M60 230H200M200 40V72M200 230V198"/><path d="M200 82V188" stroke="#dc2626" stroke-width="4"/>
  <path d="M178 72H222M178 82H222M178 188H222M178 198H222"/>
  <path d="M60 135H200" stroke="#dc2626" stroke-width="2" stroke-dasharray="6 4"/>
  <path d="M200 135H330" stroke="#2563eb" stroke-width="2.4"/><circle cx="330" cy="135" r="5" fill="#2563eb" stroke="none"/>
  <path d="M330 135L430 75M330 135L430 115M330 135L430 155M330 135L430 195" stroke="#2563eb"/>
  <g fill="currentColor" stroke="none"><text x="60" y="32">From the rectifier, +</text><text x="60" y="250">From the rectifier, −</text><text x="60" y="126">Center tap</text><text x="322" y="126" text-anchor="end">Star point</text>
  <text x="438" y="79">Loudspeaker return</text><text x="438" y="119">Output network</text><text x="438" y="159">Signal ground</text><text x="438" y="199">Decoupling</text></g>
  <text x="212" y="108" fill="#dc2626" stroke="none">Charging</text><text x="212" y="178" fill="#dc2626" stroke="none">pulses</text>
</svg>
{{< /circuit >}}

When the rails are loaded equally, the charging pulses pass through one capacitor and straight into the other. The link between them carries it all. When the loads are unequal, as they are at any instant of a real signal, the difference returns through the center-tap wire.

A 7 A pulse through 5 mΩ of wire creates 35 mV. If the input's ground is connected at the wrong end of that wire, the 35 mV becomes part of the signal and is amplified. So the ground leaves from a separate branch, where no charging current flows.

*Continues in [Grounding and Signal Integrity]({{< relref "grounding-and-signal-integrity" >}}).*

## Simulation

The numbers above come from `tools/power-supply/supply_model.py`, which steps the rectifier, capacitor, and load through time. It is not a SPICE simulation.

{{< circuit caption="Calculated: the 160 VA supply asked for 100 W. The rail cannot stay above the wanted output, so the peaks clip. At 20 Hz it also moves with the music." >}}
<svg viewBox="0 0 600 265" width="600" role="img" aria-label="Positive rail and the output for 100 watts at 1 kilohertz and 20 hertz: the sagging rail falls to and below the 40 volt peak" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M60 230H290M60 150H290M60 70H290" stroke-width="0.8" opacity="0.3"/>
<path d="M60.0 70.3L60.2 72.8L60.5 77.8L60.7 85.2L60.9 94.9L61.2 106.7L61.4 120.5L61.6 136.0L61.8 152.9L62.1 171.1L62.3 190.2L62.5 209.9L62.8 230.0L63.0 230.0L63.2 230.0L63.5 230.0L63.7 230.0L63.9 230.0L64.1 230.0L64.4 230.0L64.6 230.0L64.8 230.0L65.1 230.0L65.3 230.0L65.5 230.0L65.8 230.0L66.0 230.0L66.2 230.0L66.4 230.0L66.7 230.0L66.9 230.0L67.1 230.0L67.4 230.0L67.6 230.0L67.8 230.0L68.1 230.0L68.3 230.0L68.5 230.0L68.7 209.9L69.0 190.2L69.2 171.1L69.4 152.9L69.7 136.0L69.9 120.5L70.1 106.7L70.4 94.9L70.6 85.2L70.8 77.8L71.0 72.8L71.3 70.3L71.5 70.3L71.7 72.8L72.0 77.8L72.2 85.2L72.4 94.9L72.7 106.7L72.9 120.5L73.1 136.0L73.3 152.9L73.6 171.1L73.8 190.2L74.0 209.9L74.3 230.0L74.5 230.0L74.7 230.0L75.0 230.0L75.2 230.0L75.4 230.0L75.6 230.0L75.9 230.0L76.1 230.0L76.3 230.0L76.6 230.0L76.8 230.0L77.0 230.0L77.3 230.0L77.5 230.0L77.7 230.0L77.9 230.0L78.2 230.0L78.4 230.0L78.6 230.0L78.9 230.0L79.1 230.0L79.3 230.0L79.6 230.0L79.8 230.0L80.0 230.0L80.3 209.9L80.5 190.2L80.7 171.1L80.9 152.9L81.2 136.0L81.4 120.5L81.6 106.7L81.9 94.9L82.1 85.2L82.3 77.8L82.6 72.8L82.8 70.3L83.0 70.3L83.2 72.8L83.5 77.8L83.7 85.2L83.9 94.9L84.2 106.7L84.4 120.5L84.6 136.0L84.9 152.9L85.1 171.1L85.3 190.2L85.5 209.9L85.8 230.0L86.0 230.0L86.2 230.0L86.5 230.0L86.7 230.0L86.9 230.0L87.2 230.0L87.4 230.0L87.6 230.0L87.8 230.0L88.1 230.0L88.3 230.0L88.5 230.0L88.8 230.0L89.0 230.0L89.2 230.0L89.5 230.0L89.7 230.0L89.9 230.0L90.1 230.0L90.4 230.0L90.6 230.0L90.8 230.0L91.1 230.0L91.3 230.0L91.5 230.0L91.8 209.9L92.0 190.2L92.2 171.1L92.4 152.9L92.7 136.0L92.9 120.5L93.1 106.7L93.4 94.9L93.6 85.2L93.8 77.8L94.1 72.8L94.3 70.3L94.5 70.3L94.7 72.8L95.0 77.8L95.2 85.2L95.4 94.9L95.7 106.7L95.9 120.5L96.1 136.0L96.4 152.9L96.6 171.1L96.8 190.2L97.0 209.9L97.3 230.0L97.5 230.0L97.7 230.0L98.0 230.0L98.2 230.0L98.4 230.0L98.7 230.0L98.9 230.0L99.1 230.0L99.3 230.0L99.6 230.0L99.8 230.0L100.0 230.0L100.3 230.0L100.5 230.0L100.7 230.0L101.0 230.0L101.2 230.0L101.4 230.0L101.7 230.0L101.9 230.0L102.1 230.0L102.3 230.0L102.6 230.0L102.8 230.0L103.0 230.0L103.3 209.9L103.5 190.2L103.7 171.1L104.0 152.9L104.2 136.0L104.4 120.5L104.6 106.7L104.9 94.9L105.1 85.2L105.3 77.8L105.6 72.8L105.8 70.3L106.0 70.3L106.3 72.8L106.5 77.8L106.7 85.2L106.9 94.9L107.2 106.7L107.4 120.5L107.6 136.0L107.9 152.9L108.1 171.1L108.3 190.2L108.6 209.9L108.8 230.0L109.0 230.0L109.2 230.0L109.5 230.0L109.7 230.0L109.9 230.0L110.2 230.0L110.4 230.0L110.6 230.0L110.9 230.0L111.1 230.0L111.3 230.0L111.5 230.0L111.8 230.0L112.0 230.0L112.2 230.0L112.5 230.0L112.7 230.0L112.9 230.0L113.2 230.0L113.4 230.0L113.6 230.0L113.8 230.0L114.1 230.0L114.3 230.0L114.5 230.0L114.8 209.9L115.0 190.2L115.2 171.1L115.5 152.9L115.7 136.0L115.9 120.5L116.1 106.7L116.4 94.9L116.6 85.2L116.8 77.8L117.1 72.8L117.3 70.3L117.5 70.3L117.8 72.8L118.0 77.8L118.2 85.2L118.4 94.9L118.7 106.7L118.9 120.5L119.1 136.0L119.4 152.9L119.6 171.1L119.8 190.2L120.1 209.9L120.3 230.0L120.5 230.0L120.8 230.0L121.0 230.0L121.2 230.0L121.4 230.0L121.7 230.0L121.9 230.0L122.1 230.0L122.4 230.0L122.6 230.0L122.8 230.0L123.1 230.0L123.3 230.0L123.5 230.0L123.7 230.0L124.0 230.0L124.2 230.0L124.4 230.0L124.7 230.0L124.9 230.0L125.1 230.0L125.4 230.0L125.6 230.0L125.8 230.0L126.0 230.0L126.3 209.9L126.5 190.2L126.7 171.1L127.0 152.9L127.2 136.0L127.4 120.5L127.7 106.7L127.9 94.9L128.1 85.2L128.3 77.8L128.6 72.8L128.8 70.3L129.0 70.3L129.3 72.8L129.5 77.8L129.7 85.2L130.0 94.9L130.2 106.7L130.4 120.5L130.6 136.0L130.9 152.9L131.1 171.1L131.3 190.2L131.6 209.9L131.8 230.0L132.0 230.0L132.3 230.0L132.5 230.0L132.7 230.0L132.9 230.0L133.2 230.0L133.4 230.0L133.6 230.0L133.9 230.0L134.1 230.0L134.3 230.0L134.6 230.0L134.8 230.0L135.0 230.0L135.2 230.0L135.5 230.0L135.7 230.0L135.9 230.0L136.2 230.0L136.4 230.0L136.6 230.0L136.9 230.0L137.1 230.0L137.3 230.0L137.5 230.0L137.8 209.9L138.0 190.2L138.2 171.1L138.5 152.9L138.7 136.0L138.9 120.5L139.2 106.7L139.4 94.9L139.6 85.2L139.8 77.8L140.1 72.8L140.3 70.3L140.5 70.3L140.8 72.8L141.0 77.8L141.2 85.2L141.5 94.9L141.7 106.7L141.9 120.5L142.2 136.0L142.4 152.9L142.6 171.1L142.8 190.2L143.1 209.9L143.3 230.0L143.5 230.0L143.8 230.0L144.0 230.0L144.2 230.0L144.5 230.0L144.7 230.0L144.9 230.0L145.1 230.0L145.4 230.0L145.6 230.0L145.8 230.0L146.1 230.0L146.3 230.0L146.5 230.0L146.8 230.0L147.0 230.0L147.2 230.0L147.4 230.0L147.7 230.0L147.9 230.0L148.1 230.0L148.4 230.0L148.6 230.0L148.8 230.0L149.1 230.0L149.3 209.9L149.5 190.2L149.7 171.1L150.0 152.9L150.2 136.0L150.4 120.5L150.7 106.7L150.9 94.9L151.1 85.2L151.4 77.8L151.6 72.8L151.8 70.3L152.0 70.3L152.3 72.8L152.5 77.8L152.7 85.2L153.0 94.9L153.2 106.7L153.4 120.5L153.7 136.0L153.9 152.9L154.1 171.1L154.3 190.2L154.6 209.9L154.8 230.0L155.0 230.0L155.3 230.0L155.5 230.0L155.7 230.0L156.0 230.0L156.2 230.0L156.4 230.0L156.6 230.0L156.9 230.0L157.1 230.0L157.3 230.0L157.6 230.0L157.8 230.0L158.0 230.0L158.3 230.0L158.5 230.0L158.7 230.0L158.9 230.0L159.2 230.0L159.4 230.0L159.6 230.0L159.9 230.0L160.1 230.0L160.3 230.0L160.6 230.0L160.8 209.9L161.0 190.2L161.3 171.1L161.5 152.9L161.7 136.0L161.9 120.5L162.2 106.7L162.4 94.9L162.6 85.2L162.9 77.8L163.1 72.8L163.3 70.3L163.6 70.3L163.8 72.8L164.0 77.8L164.2 85.2L164.5 94.9L164.7 106.7L164.9 120.5L165.2 136.0L165.4 152.9L165.6 171.1L165.9 190.2L166.1 209.9L166.3 230.0L166.5 230.0L166.8 230.0L167.0 230.0L167.2 230.0L167.5 230.0L167.7 230.0L167.9 230.0L168.2 230.0L168.4 230.0L168.6 230.0L168.8 230.0L169.1 230.0L169.3 230.0L169.5 230.0L169.8 230.0L170.0 230.0L170.2 230.0L170.5 230.0L170.7 230.0L170.9 230.0L171.1 230.0L171.4 230.0L171.6 230.0L171.8 230.0L172.1 230.0L172.3 209.9L172.5 190.2L172.8 171.1L173.0 152.9L173.2 136.0L173.4 120.5L173.7 106.7L173.9 94.9L174.1 85.2L174.4 77.8L174.6 72.8L174.8 70.3L175.1 70.3L175.3 72.8L175.5 77.8L175.7 85.2L176.0 94.9L176.2 106.7L176.4 120.5L176.7 136.0L176.9 152.9L177.1 171.1L177.4 190.2L177.6 209.9L177.8 230.0L178.0 230.0L178.3 230.0L178.5 230.0L178.7 230.0L179.0 230.0L179.2 230.0L179.4 230.0L179.7 230.0L179.9 230.0L180.1 230.0L180.4 230.0L180.6 230.0L180.8 230.0L181.0 230.0L181.3 230.0L181.5 230.0L181.7 230.0L182.0 230.0L182.2 230.0L182.4 230.0L182.7 230.0L182.9 230.0L183.1 230.0L183.3 230.0L183.6 230.0L183.8 209.9L184.0 190.2L184.3 171.1L184.5 152.9L184.7 136.0L185.0 120.5L185.2 106.7L185.4 94.9L185.6 85.2L185.9 77.8L186.1 72.8L186.3 70.3L186.6 70.3L186.8 72.8L187.0 77.8L187.3 85.2L187.5 94.9L187.7 106.7L187.9 120.5L188.2 136.0L188.4 152.9L188.6 171.1L188.9 190.2L189.1 209.9L189.3 230.0L189.6 230.0L189.8 230.0L190.0 230.0L190.2 230.0L190.5 230.0L190.7 230.0L190.9 230.0L191.2 230.0L191.4 230.0L191.6 230.0L191.9 230.0L192.1 230.0L192.3 230.0L192.5 230.0L192.8 230.0L193.0 230.0L193.2 230.0L193.5 230.0L193.7 230.0L193.9 230.0L194.2 230.0L194.4 230.0L194.6 230.0L194.8 230.0L195.1 230.0L195.3 209.9L195.5 190.2L195.8 171.1L196.0 152.9L196.2 136.0L196.5 120.5L196.7 106.7L196.9 94.9L197.1 85.2L197.4 77.8L197.6 72.8L197.8 70.3L198.1 70.3L198.3 72.8L198.5 77.8L198.8 85.2L199.0 94.9L199.2 106.7L199.4 120.5L199.7 136.0L199.9 152.9L200.1 171.1L200.4 190.2L200.6 209.9L200.8 230.0L201.1 230.0L201.3 230.0L201.5 230.0L201.8 230.0L202.0 230.0L202.2 230.0L202.4 230.0L202.7 230.0L202.9 230.0L203.1 230.0L203.4 230.0L203.6 230.0L203.8 230.0L204.1 230.0L204.3 230.0L204.5 230.0L204.7 230.0L205.0 230.0L205.2 230.0L205.4 230.0L205.7 230.0L205.9 230.0L206.1 230.0L206.4 230.0L206.6 230.0L206.8 209.9L207.0 190.2L207.3 171.1L207.5 152.9L207.7 136.0L208.0 120.5L208.2 106.7L208.4 94.9L208.7 85.2L208.9 77.8L209.1 72.8L209.3 70.3L209.6 70.3L209.8 72.8L210.0 77.8L210.3 85.2L210.5 94.9L210.7 106.7L211.0 120.5L211.2 136.0L211.4 152.9L211.6 171.1L211.9 190.2L212.1 209.9L212.3 230.0L212.6 230.0L212.8 230.0L213.0 230.0L213.3 230.0L213.5 230.0L213.7 230.0L213.9 230.0L214.2 230.0L214.4 230.0L214.6 230.0L214.9 230.0L215.1 230.0L215.3 230.0L215.6 230.0L215.8 230.0L216.0 230.0L216.2 230.0L216.5 230.0L216.7 230.0L216.9 230.0L217.2 230.0L217.4 230.0L217.6 230.0L217.9 230.0L218.1 230.0L218.3 209.9L218.5 190.2L218.8 171.1L219.0 152.9L219.2 136.0L219.5 120.5L219.7 106.7L219.9 94.9L220.2 85.2L220.4 77.8L220.6 72.8L220.9 70.3L221.1 70.3L221.3 72.8L221.5 77.8L221.8 85.2L222.0 94.9L222.2 106.7L222.5 120.5L222.7 136.0L222.9 152.9L223.2 171.1L223.4 190.2L223.6 209.9L223.8 230.0L224.1 230.0L224.3 230.0L224.5 230.0L224.8 230.0L225.0 230.0L225.2 230.0L225.5 230.0L225.7 230.0L225.9 230.0L226.1 230.0L226.4 230.0L226.6 230.0L226.8 230.0L227.1 230.0L227.3 230.0L227.5 230.0L227.8 230.0L228.0 230.0L228.2 230.0L228.4 230.0L228.7 230.0L228.9 230.0L229.1 230.0L229.4 230.0L229.6 230.0L229.8 209.9L230.1 190.2L230.3 171.1L230.5 152.9L230.7 136.0L231.0 120.5L231.2 106.7L231.4 94.9L231.7 85.2L231.9 77.8L232.1 72.8L232.4 70.3L232.6 70.3L232.8 72.8L233.0 77.8L233.3 85.2L233.5 94.9L233.7 106.7L234.0 120.5L234.2 136.0L234.4 152.9L234.7 171.1L234.9 190.2L235.1 209.9L235.3 230.0L235.6 230.0L235.8 230.0L236.0 230.0L236.3 230.0L236.5 230.0L236.7 230.0L237.0 230.0L237.2 230.0L237.4 230.0L237.6 230.0L237.9 230.0L238.1 230.0L238.3 230.0L238.6 230.0L238.8 230.0L239.0 230.0L239.3 230.0L239.5 230.0L239.7 230.0L239.9 230.0L240.2 230.0L240.4 230.0L240.6 230.0L240.9 230.0L241.1 230.0L241.3 209.9L241.6 190.2L241.8 171.1L242.0 152.9L242.3 136.0L242.5 120.5L242.7 106.7L242.9 94.9L243.2 85.2L243.4 77.8L243.6 72.8L243.9 70.3L244.1 70.3L244.3 72.8L244.6 77.8L244.8 85.2L245.0 94.9L245.2 106.7L245.5 120.5L245.7 136.0L245.9 152.9L246.2 171.1L246.4 190.2L246.6 209.9L246.9 230.0L247.1 230.0L247.3 230.0L247.5 230.0L247.8 230.0L248.0 230.0L248.2 230.0L248.5 230.0L248.7 230.0L248.9 230.0L249.2 230.0L249.4 230.0L249.6 230.0L249.8 230.0L250.1 230.0L250.3 230.0L250.5 230.0L250.8 230.0L251.0 230.0L251.2 230.0L251.5 230.0L251.7 230.0L251.9 230.0L252.1 230.0L252.4 230.0L252.6 230.0L252.8 209.9L253.1 190.2L253.3 171.1L253.5 152.9L253.8 136.0L254.0 120.5L254.2 106.7L254.4 94.9L254.7 85.2L254.9 77.8L255.1 72.8L255.4 70.3L255.6 70.3L255.8 72.8L256.1 77.8L256.3 85.2L256.5 94.9L256.7 106.7L257.0 120.5L257.2 136.0L257.4 152.9L257.7 171.1L257.9 190.2L258.1 209.9L258.4 230.0L258.6 230.0L258.8 230.0L259.0 230.0L259.3 230.0L259.5 230.0L259.7 230.0L260.0 230.0L260.2 230.0L260.4 230.0L260.7 230.0L260.9 230.0L261.1 230.0L261.4 230.0L261.6 230.0L261.8 230.0L262.0 230.0L262.3 230.0L262.5 230.0L262.7 230.0L263.0 230.0L263.2 230.0L263.4 230.0L263.7 230.0L263.9 230.0L264.1 230.0L264.3 209.9L264.6 190.2L264.8 171.1L265.0 152.9L265.3 136.0L265.5 120.5L265.7 106.7L266.0 94.9L266.2 85.2L266.4 77.8L266.6 72.8L266.9 70.3L267.1 70.3L267.3 72.8L267.6 77.8L267.8 85.2L268.0 94.9L268.3 106.7L268.5 120.5L268.7 136.0L268.9 152.9L269.2 171.1L269.4 190.2L269.6 209.9L269.9 230.0L270.1 230.0L270.3 230.0L270.6 230.0L270.8 230.0L271.0 230.0L271.2 230.0L271.5 230.0L271.7 230.0L271.9 230.0L272.2 230.0L272.4 230.0L272.6 230.0L272.9 230.0L273.1 230.0L273.3 230.0L273.5 230.0L273.8 230.0L274.0 230.0L274.2 230.0L274.5 230.0L274.7 230.0L274.9 230.0L275.2 230.0L275.4 230.0L275.6 230.0L275.8 209.9L276.1 190.2L276.3 171.1L276.5 152.9L276.8 136.0L277.0 120.5L277.2 106.7L277.5 94.9L277.7 85.2L277.9 77.8L278.1 72.8L278.4 70.3L278.6 70.3L278.8 72.8L279.1 77.8L279.3 85.2L279.5 94.9L279.8 106.7L280.0 120.5L280.2 136.0L280.5 152.9L280.7 171.1L280.9 190.2L281.1 209.9L281.4 230.0L281.6 230.0L281.8 230.0L282.1 230.0L282.3 230.0L282.5 230.0L282.8 230.0L283.0 230.0L283.2 230.0L283.4 230.0L283.7 230.0L283.9 230.0L284.1 230.0L284.4 230.0L284.6 230.0L284.8 230.0L285.1 230.0L285.3 230.0L285.5 230.0L285.7 230.0L286.0 230.0L286.2 230.0L286.4 230.0L286.7 230.0L286.9 230.0L287.1 230.0L287.4 209.9L287.6 190.2L287.8 171.1L288.0 152.9L288.3 136.0L288.5 120.5L288.7 106.7L289.0 94.9L289.2 85.2L289.4 77.8L289.7 72.8L289.9 70.3" stroke="#64748b" stroke-width="1.2"/>
<path d="M60.0 76.7L62.3 76.7L64.6 76.6L66.9 76.6L69.2 76.8L71.5 77.3L73.8 77.3L76.1 77.2L78.4 77.2L80.7 77.4L83.0 77.7L85.3 77.3L87.6 76.8L89.9 76.2L92.2 75.9L94.5 75.9L96.8 75.3L99.1 74.6L101.4 74.2L103.7 73.9L106.0 74.2L108.3 73.9L110.6 73.8L112.9 73.8L115.2 74.0L117.5 74.6L119.8 74.6L122.1 74.5L124.4 74.5L126.7 74.6L129.0 75.2L131.3 75.2L133.6 75.1L135.9 75.1L138.2 75.3L140.5 75.8L142.8 75.8L145.1 75.7L147.4 75.7L149.7 75.9L152.0 76.5L154.3 76.5L156.6 76.4L158.9 76.4L161.3 76.5L163.6 77.1L165.9 77.1L168.2 77.0L170.5 77.0L172.8 77.2L175.1 77.8L177.4 77.6L179.7 77.2L182.0 76.9L184.3 76.6L186.6 76.6L188.9 76.0L191.2 75.4L193.5 74.8L195.8 74.5L198.1 74.5L200.4 74.1L202.7 73.8L205.0 73.6L207.3 73.7L209.6 74.4L211.9 74.3L214.2 74.3L216.5 74.3L218.8 74.4L221.1 75.0L223.4 75.0L225.7 74.9L228.0 74.9L230.3 75.1L232.6 75.6L234.9 75.6L237.2 75.5L239.5 75.5L241.8 75.7L244.1 76.3L246.4 76.3L248.7 76.2L251.0 76.2L253.3 76.3L255.6 76.9L257.9 76.9L260.2 76.8L262.5 76.8L264.8 77.0L267.1 77.5L269.4 77.5L271.7 77.4L274.0 77.3L276.3 77.1L278.6 77.2L280.9 76.7L283.2 76.1L285.5 75.5L287.8 75.1" stroke="#2563eb" stroke-width="2.2"/>
<text x="60" y="24" text-anchor="start" fill="currentColor" stroke="none" font-weight="bold">1 kHz</text>
<text x="290" y="252" text-anchor="end" fill="currentColor" stroke="none">20 ms</text>
<path d="M330 230H560M330 150H560M330 70H560" stroke-width="0.8" opacity="0.3"/>
<path d="M330.0 230.0L331.1 230.0L332.3 230.0L333.4 230.0L334.6 230.0L335.8 230.0L336.9 230.0L338.1 230.0L339.2 230.0L340.4 230.0L341.5 230.0L342.6 230.0L343.8 230.0L344.9 230.0L346.1 230.0L347.2 230.0L348.4 230.0L349.6 230.0L350.7 230.0L351.9 230.0L353.0 230.0L354.1 230.0L355.3 230.0L356.4 230.0L357.6 230.0L358.8 230.0L359.9 230.0L361.1 230.0L362.2 230.0L363.4 230.0L364.5 230.0L365.6 230.0L366.8 230.0L367.9 230.0L369.1 230.0L370.2 230.0L371.4 230.0L372.6 230.0L373.7 230.0L374.9 230.0L376.0 230.0L377.1 230.0L378.3 230.0L379.4 230.0L380.6 230.0L381.8 230.0L382.9 230.0L384.1 230.0L385.2 230.0L386.4 230.0L387.5 230.0L388.6 230.0L389.8 228.4L390.9 223.4L392.1 218.3L393.2 213.3L394.4 208.4L395.6 203.4L396.7 198.4L397.9 193.5L399.0 188.7L400.1 183.8L401.3 179.0L402.4 174.3L403.6 169.6L404.8 165.0L405.9 160.4L407.1 155.9L408.2 151.5L409.4 147.2L410.5 142.9L411.6 138.7L412.8 134.7L413.9 130.7L415.1 126.8L416.2 123.0L417.4 119.3L418.6 115.7L419.7 112.3L420.9 108.9L422.0 105.7L423.1 102.6L424.3 99.6L425.4 96.8L426.6 94.1L427.8 91.5L428.9 89.0L430.1 86.7L431.2 84.6L432.4 82.5L433.5 80.7L434.6 78.9L435.8 77.3L436.9 75.9L438.1 74.6L439.2 73.5L440.4 72.5L441.6 71.7L442.7 71.1L443.9 70.6L445.0 70.2L446.1 70.0L447.3 70.0L448.4 70.1L449.6 70.4L450.8 70.9L451.9 71.5L453.1 72.2L454.2 73.1L455.4 74.2L456.5 75.4L457.6 76.8L458.8 78.3L459.9 80.0L461.1 81.8L462.2 83.8L463.4 85.9L464.6 88.2L465.7 90.6L466.9 93.1L468.0 95.8L469.1 98.6L470.3 101.5L471.4 104.6L472.6 107.7L473.8 111.1L474.9 114.5L476.1 118.0L477.2 121.7L478.4 125.4L479.5 129.3L480.6 133.2L481.8 137.3L482.9 141.4L484.1 145.6L485.2 149.9L486.4 154.3L487.6 158.8L488.7 163.3L489.9 167.9L491.0 172.6L492.1 177.3L493.3 182.1L494.4 186.9L495.6 191.8L496.8 196.7L497.9 201.6L499.1 206.6L500.2 211.5L501.4 216.5L502.5 221.6L503.6 226.6L504.8 230.0L505.9 230.0L507.1 230.0L508.2 230.0L509.4 230.0L510.6 230.0L511.7 230.0L512.9 230.0L514.0 230.0L515.1 230.0L516.3 230.0L517.5 230.0L518.6 230.0L519.8 230.0L520.9 230.0L522.0 230.0L523.2 230.0L524.4 230.0L525.5 230.0L526.6 230.0L527.8 230.0L529.0 230.0L530.1 230.0L531.2 230.0L532.4 230.0L533.5 230.0L534.7 230.0L535.9 230.0L537.0 230.0L538.1 230.0L539.3 230.0L540.5 230.0L541.6 230.0L542.8 230.0L543.9 230.0L545.0 230.0L546.2 230.0L547.4 230.0L548.5 230.0L549.6 230.0L550.8 230.0L552.0 230.0L553.1 230.0L554.2 230.0L555.4 230.0L556.5 230.0L557.7 230.0L558.9 230.0" stroke="#64748b" stroke-width="2"/>
<path d="M330.0 74.0L330.9 73.4L331.8 72.9L332.8 72.4L333.7 72.0L334.6 71.7L335.5 71.4L336.4 71.2L337.4 71.2L338.3 71.3L339.2 71.3L340.1 71.3L341.0 71.3L342.0 71.3L342.9 71.3L343.8 71.3L344.7 71.3L345.6 71.3L346.6 71.3L347.5 71.3L348.4 71.3L349.3 71.3L350.2 71.3L351.2 71.3L352.1 71.3L353.0 71.3L353.9 71.3L354.8 71.3L355.8 71.3L356.7 71.3L357.6 71.3L358.5 71.3L359.4 71.3L360.4 71.3L361.3 71.3L362.2 71.3L363.1 71.3L364.0 71.3L365.0 71.2L365.9 70.9L366.8 70.6L367.7 70.2L368.6 69.7L369.6 69.3L370.5 68.9L371.4 68.5L372.3 68.2L373.2 67.9L374.2 67.8L375.1 67.7L376.0 67.8L376.9 67.8L377.8 67.8L378.8 67.8L379.7 67.8L380.6 67.8L381.5 67.8L382.4 67.8L383.4 67.8L384.3 67.8L385.2 67.8L386.1 67.8L387.0 67.8L388.0 67.8L388.9 67.8L389.8 67.8L390.7 67.8L391.6 67.8L392.6 67.9L393.5 67.9L394.4 68.0L395.3 68.1L396.2 68.1L397.2 68.2L398.1 68.3L399.0 68.4L399.9 68.6L400.8 68.7L401.8 68.8L402.7 69.0L403.6 69.0L404.5 68.9L405.4 68.8L406.4 68.6L407.3 68.3L408.2 68.1L409.1 67.9L410.0 67.8L411.0 67.7L411.9 67.8L412.8 67.9L413.7 68.1L414.6 68.4L415.6 68.7L416.5 69.0L417.4 69.3L418.3 69.5L419.2 69.8L420.2 70.1L421.1 70.5L422.0 70.8L422.9 71.1L423.8 71.4L424.8 71.7L425.7 72.1L426.6 72.4L427.5 72.8L428.4 73.1L429.4 73.5L430.3 73.8L431.2 74.2L432.1 74.6L433.0 75.0L434.0 75.3L434.9 75.7L435.8 76.1L436.7 76.5L437.6 76.9L438.6 77.3L439.5 77.7L440.4 78.0L441.3 78.1L442.2 78.1L443.2 78.0L444.1 77.9L445.0 77.7L445.9 77.4L446.8 77.2L447.8 77.0L448.7 76.9L449.6 76.8L450.5 76.8L451.4 77.0L452.4 77.2L453.3 77.6L454.2 78.0L455.1 78.4L456.0 78.8L457.0 79.2L457.9 79.6L458.8 80.0L459.7 80.3L460.6 80.7L461.6 81.1L462.5 81.4L463.4 81.8L464.3 82.1L465.2 82.5L466.2 82.8L467.1 83.2L468.0 83.5L468.9 83.8L469.8 84.1L470.8 84.5L471.7 84.8L472.6 85.1L473.5 85.4L474.4 85.7L475.4 85.9L476.3 86.2L477.2 86.5L478.1 86.6L479.0 86.4L480.0 86.2L480.9 85.8L481.8 85.4L482.7 84.9L483.6 84.3L484.6 83.8L485.5 83.2L486.4 82.7L487.3 82.2L488.2 81.9L489.2 81.6L490.1 81.4L491.0 81.3L491.9 81.4L492.8 81.6L493.8 81.7L494.7 81.8L495.6 81.9L496.5 82.0L497.4 82.1L498.4 82.1L499.3 82.2L500.2 82.2L501.1 82.3L502.0 82.3L503.0 82.3L503.9 82.3L504.8 82.3L505.7 82.3L506.6 82.3L507.6 82.3L508.5 82.3L509.4 82.3L510.3 82.3L511.2 82.3L512.2 82.3L513.1 82.3L514.0 82.3L514.9 82.3L515.8 82.3L516.8 82.2L517.7 81.8L518.6 81.4L519.5 80.9L520.4 80.3L521.4 79.7L522.3 79.0L523.2 78.4L524.1 77.8L525.0 77.2L526.0 76.7L526.9 76.3L527.8 76.1L528.7 75.9L529.6 75.9L530.6 75.9L531.5 75.9L532.4 75.9L533.3 75.9L534.2 75.9L535.2 75.9L536.1 75.9L537.0 75.9L537.9 75.9L538.8 75.9L539.8 75.9L540.7 75.9L541.6 75.9L542.5 75.9L543.4 75.9L544.4 75.9L545.3 75.9L546.2 75.9L547.1 75.9L548.0 75.9L549.0 75.9L549.9 75.9L550.8 75.9L551.7 75.9L552.6 75.9L553.6 75.9L554.5 75.9L555.4 75.9L556.3 75.7L557.2 75.4L558.2 75.0L559.1 74.5" stroke="#2563eb" stroke-width="2.2"/>
<text x="330" y="24" text-anchor="start" fill="currentColor" stroke="none" font-weight="bold">20 Hz</text>
<text x="560" y="252" text-anchor="end" fill="currentColor" stroke="none">50 ms</text>
<text x="52" y="234" text-anchor="end" fill="currentColor" stroke="none">0</text>
<text x="52" y="154" text-anchor="end" fill="currentColor" stroke="none">20 V</text>
<text x="52" y="74" text-anchor="end" fill="currentColor" stroke="none">40 V</text>
<text x="120" y="24" text-anchor="start" fill="#2563eb" stroke="none">Positive rail</text>
<text x="200" y="24" text-anchor="start" fill="#64748b" stroke="none">Output wanted</text>
</svg>
{{< /circuit >}}

At 1 kHz the rail sees an average load and shows only mains ripple. At 20 Hz each half cycle lasts longer than the interval between mains peaks, so the rail follows the music and swings by almost 5 V.

The model leaves out:

- **Leakage inductance and mains resistance** — both would widen and lower the pulses, and add some sag.
- **A real diode curve** — a constant 0.8 V is used instead.
- **Saturation of the core** — so its inrush is not included.
- **Changing resistance** — copper gains about 0.4% for each degree.

A SPICE version has not been made yet.

### Try It: Load the Supply

The reservoir is drawn as the water tower from the start of this page. Its level is the rail voltage, and the dashed line is what the output needs.

{{< lab name="supply" models="supply" caption="Calculated live, for one split supply on 60 Hz mains. The drawing runs in slow motion: 50 ms takes 8 seconds." >}}
**Included:** winding resistance, a fixed 0.8 V for each diode, and the resistance of the reservoirs. The output stage keeps 2 V for itself and clips cleanly. The load draws what the output really delivers, so a clipped output draws less.

**Left out:** the same items as in the list above, and three more:

- **The idle current**, so the rails do not sag at all in silence.
- **The amplifier's rejection of ripple.** The lab shows ripple on the rail, not hum in the loudspeaker.
- **Heating.** "Too much for long" means more than the winding's rated current. Brief peaks above it are normal.

**Assumed:** a worn-out reservoir has a tenth of its capacitance and 0.3 Ω of internal resistance. Both channels play the same signal.
{{< /lab >}}

1. **[Ask for 100 W](#lab=supply&preset=ask).** The rail falls from 45 V to an average of 38.7 V, and the output clips at 94 W. Turn *Output wanted* down to 36 V, and it is clean again, at 81 W.
2. **[Try to fix it with capacitance](#lab=supply&preset=ask&cap=4.672).** With 47,000 µF, ripple drops from 1.1 V to 0.4 V. The sag stays at 6.3 V, and the output still clips.
3. **[Fix it with a transformer](#lab=supply&preset=big).** The higher voltage and lower resistance give a clean 100 W. The pulses are now taller and narrower: 9 A for 27% of the time. Now [play both channels](#lab=supply&preset=big&both=1). It is still clean, but the winding carries 6 A and is rated for 4.3 A.
4. **[Play a low note on small reservoirs](#lab=supply&preset=small&freq=20).** At 20 Hz, one half cycle outlasts the reservoir. The rail swings by 15 V, following the music. At 1 kHz the swing was 4 V.
5. **[Open one diode](#lab=supply&preset=diode).** The positive rail loses every second pulse, so its ripple doubles, and its frequency falls to 60 Hz. The negative rail is normal. At 25 W the output is still clean, so **the ripple gives this fault away long before the sound does.**
6. **[Wear out one reservoir](#lab=supply&preset=old).** Ripple rises from 0.6 V to almost 6 V, still at 120 Hz. That difference in frequency separates a bad capacitor from a bad diode.

**The lesson:** capacitance cures ripple. Only a better transformer cures sag.

## Experimental Validation

Nothing has been measured yet. The model makes four predictions that can be checked on a conventional amplifier, first the Marantz and then the Onkyo:

1. **Unloaded rails** — close to the published values, allowing for the actual mains voltage.
2. **Ripple frequency** — 120 Hz on 60 Hz mains, on both rails.
3. **Sag against ripple** — with one channel driven into a dummy load, the average should fall by several times the ripple.
4. **Upper limit for ripple** — with both channels at rated power, the simple formula gives 1.8 V for the Marantz and 2.0 V for the Onkyo. A healthy supply should show less.

> **Hazard:** These are live measurements on the main rails. Attach insulated clips with the power off and the reservoirs discharged, then power up and keep clear. Confirm that the oscilloscope's ground clip goes to a point at ground. The Carver is excluded: its control circuit is connected directly to the mains.

The mains voltage must be recorded with every reading, because an unregulated rail follows it. Ripple is best viewed with the oscilloscope set to AC coupling.

## Failure Modes

| Symptom | Likely cause, and why | What to measure |
|---------|-----------------------|-----------------|
| Fuse blows at once, blackened | A short: rectifier diode, reservoir, or output device | Cold: each diode, then each rail to ground. Disconnect the amplifier boards to decide which side is at fault |
| Fuse blows now and then at switch-on only | Inrush: wrong fuse type, or a failed soft-start | Fuse type against the manual; the limiter and its bypass relay |
| Nothing at all, fuse good | An open mains path. Some transformers have a hidden thermal fuse in the primary | Unplugged: cord, switch, then primary resistance |
| Hum at 120 Hz in both channels, worse when loud | An aged reservoir: less capacitance, more ripple | Ripple on both rails under equal load, then the capacitor out of circuit |
| Hum at 60 Hz, and one rail with twice the usual ripple | An open rectifier diode, so that rail charges once per cycle | Ripple frequency on each rail; each diode, cold |
| Clips early on one side | One rail sags more than the other | Both rails under load, together |
| Clips early on both sides | Low mains, a weak connection, or high resistance in the path | Mains voltage under load; voltage drop across connectors, fuse holder, and switch |
| Early stages misbehave, main rails normal | A failed low-voltage regulator or an open filter resistor | The low-voltage rails; the resistors that feed them |
| Transformer buzzes but the audio is clean | DC on the mains, loose mounting, or a heavy load | Whether other equipment affects it; heat and idle current of the amplifier |

A symptom suggests where to measure. It is not a diagnosis.

### Reservoir Capacitors

Electrolytics dry out over decades, faster when hot. Loss of capacitance shows as ripple. A rise in internal resistance shows as heat and as spikes at each charging pulse. Bulging, leakage, or a burst vent settles the question, but a clean appearance proves nothing.

- **Match the voltage or go higher** — never lower. The Carver's 80 V parts on 74 V rails leave little margin already.
- **Check the ripple current rating** — in the running example, the charging pulses alone put about 2.5 A RMS through each capacitor.
- **Do not add a great deal of capacitance** — a modest increase is harmless. Several times the original value stresses the switch, fuse, and rectifier at every start for almost no gain.
- **Observe polarity** — a reversed electrolytic can burst. First power goes through a limiter, with eye protection.
- **Read the bulletins** — Carver's M-500t-1 says to space C508 and C509 above the board, because they vent from the bottom.

### Stored Charge

> **Hazard:** A bleeder resistor is a convenience, not a safety device. It can be slow, or open.

| Reservoirs | Bleeder | From 74 V or 55 V to below 1 V (*calculated*) |
|------------|---------|------------------------------|
| Carver high rails, 6800 µF | 22 kΩ | Almost 11 minutes |
| Marantz, 13,000 µF | 2.2 kΩ | About 2 minutes |

The Carver holds about 60 J in six capacitors when fully charged, and they do not discharge together. Each is measured, every time.

### Faults in a Phase-Controlled Supply

> **Hazard:** The triac, its gate circuit, and the parts around them are connected directly to the mains. They must not be probed with an earthed oscilloscope. A lamp limiter or a variac also changes how the loop behaves, so ordinary first-power methods cannot be trusted. This is not beginner's work.

The fault to understand is loss of control. If the triac shorts, or the loop loses its feedback, the transformer receives every full half cycle. The rails can then rise past 74 V, toward and beyond the 80 V rating of the capacitors. A conventional supply cannot do this, because its transformer sets the highest possible voltage.

High rails on such an amplifier are a reason to switch off at once. Low or missing rails, with a good fuse, point toward the trigger circuit or the optocoupler. Both are cases for isolation equipment and experience.

*Continues in [Bring-Up and Troubleshooting]({{< relref "bring-up-and-troubleshooting" >}}) and [Protection Circuits]({{< relref "protection-circuits" >}}).*

## References

- Mrki (Audiokarma), [Marantz 2275 schematic, redrawn](https://akdatabase.org/AKview/albums/userpics/10007/Marantz%202275%20Schematic%20HiRes%20ALL.pdf); not an official document, checked against the manual's parts list
- *Marantz Service Manual, Model 2275*, page 6, audio adjustments, and parts list
- *Onkyo Service Manual, Integrated Stereo Amplifier Model A-8170*, pages 4 and 11, and 120 V schematic
- *Carver M-500t Power Amplifier Service Manual*, pages 2 and 3, schematic page 14, and service bulletin M-500t-1
- Hammond Manufacturing, [*Transformer Selection Guide*](https://media.tubetown.net/cms/userfiles/downloads/info/hammond-5c007.pdf)
- Rod Elliott, [*Linear Power Supply Design*](https://sound-au.com/power-supplies.htm) and [*Inrush Current*](https://sound-au.com/articles/inrush.htm), Elliott Sound Products
- Robert W. Carver, [*High Efficiency, Light Weight Audio Amplifier and Power Supply*](https://patents.google.com/patent/CA1162484A/en), Canadian patent 1,162,484
- `ee-notebook`, *Transformers*, *Inrush Current & Startup Stress*, *Dim Bulb Tester*, and *ESR Meter*
- Further reading, not yet reviewed for this page: Douglas Self, *Audio Power Amplifier Design*, on power supplies and supply rejection

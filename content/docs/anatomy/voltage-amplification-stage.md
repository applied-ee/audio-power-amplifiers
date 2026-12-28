---
title: "Voltage Amplification Stage (VAS)"
weight: 50
---
{{< katex >}}{{< /katex >}}

# Voltage Amplification Stage (VAS)

A playground seesaw with its pivot near one end turns a small push into a long sweep. The person on the short end hardly moves. The far end swings through its whole range, and something solid has to be there to keep it from hitting the ground.

The VAS does this with voltage. Its input moves by hundredths of a volt, and its output by almost the full distance between the rails. Every volt the loudspeaker will receive is created here. The stages after it add current, not voltage.

*Calculated* values come from `tools/vas/`, an idealized script. *Published* values come from datasheets, articles, and service manuals. Nothing here has been measured.

## The Engineering Problem

The [input stage]({{< relref "input-stage" >}}) delivers a small error *current*. The output stage needs a large *voltage*, with a gain of about one from there to the loudspeaker. One transistor has to bridge the gap. In the running example it must:

- **Swing 80 V** from peak to peak, between rails only 90 V apart
- **Need almost no input**, since every microamp it takes is a microamp of error
- **Charge the compensation capacitor**, which wants more current as frequency rises
- **Feed the driver stage**, whose demand is uneven
- **Do all this with little distortion**, although the voltage across it changes from 5 V to 85 V in every cycle

It works in Class A throughout. Its current never stops.

## Theory of Operation

### One Transistor, One Steady Load

The transistor's emitter sits near one rail. Its collector is the output. A current source pulls steadily toward the other rail.

At rest the two currents are equal, and the output sits still. When the transistor conducts slightly more than the source removes, the output rises until something absorbs the difference. **The output voltage is the result of a contest between two currents.** That explains both the high gain and the most useful repair test, given below.

### Where the Gain Comes From

The input current is multiplied by the transistor's current gain, β. The result flows into whatever resistance is found at the collector. The higher that resistance, the more volts for each microamp. A steady-current load has a very high resistance, which is why one is used.

### The Capacitor That Ties It Together

A small **Miller capacitor** connects the output back to the input. It has two jobs:

- **It sets the amplifier's gain at high frequency.** The error current flows through the capacitor, so the output voltage depends on the capacitor and hardly on the transistor.
- **It is a local feedback loop.** As frequency rises, the gain that the whole amplifier's loop loses is not wasted. It is used around this one transistor, making it more linear.

Self describes this gradual handover from the global loop to the local one as the reason a simple VAS performs so well.

*Continues in [Frequency Compensation]({{< relref "frequency-compensation" >}}).*

## Mathematical Model

### Gain at Low Frequency

$$A = g_{m} \times \beta \times R_C$$

Here g<sub>m</sub> is the transconductance of the *input* stage, 7.9 mS in the running example, and R<sub>C</sub> is the total resistance at the VAS collector. With a VAS current of 5 mA, a current gain of 200, and an Early voltage of 100 V:

| VAS | Resistance at the collector | Open-loop gain |
|-----|------------------------------|----------------|
| 9 kΩ resistor load | 6.2 kΩ | 80 dB |
| Current-source load | 20 kΩ | 90 dB |

The source itself offers about 1 MΩ. The 20 kΩ comes from the VAS transistor's own Early effect: 100 V divided by 5 mA.

### Gain at High Frequency

$$A = \frac{g_m}{2 \pi f C}$$

The current gain and the resistance have both disappeared. With 89 pF, the gain at 20 kHz is 710, or 25 times the wanted gain of 28.3, whichever VAS is fitted:

{{< circuit caption="Calculated open-loop gain, with nothing connected to the VAS output. Improvements to the VAS add gain at low frequency only." >}}
<svg viewBox="0 0 600 288" width="600" role="img" aria-label="Open-loop gain against frequency for three VAS types: they differ by up to 40 decibels at low frequency and are identical above about 1 kilohertz" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M60 40V240M143 40V240M227 40V240M310 40V240M393 40V240M477 40V240M560 40V240M60 240H560M60 207H560M60 173H560M60 140H560M60 107H560M60 73H560M60 40H560" stroke-width="0.8" opacity="0.25"/>
<path d="M60.0 69.9L61.7 69.9L63.3 69.9L65.0 70.0L66.7 70.0L68.3 70.0L70.0 70.0L71.7 70.0L73.3 70.0L75.0 70.0L76.7 70.0L78.3 70.0L80.0 70.0L81.7 70.1L83.3 70.1L85.0 70.1L86.7 70.1L88.3 70.1L90.0 70.2L91.7 70.2L93.3 70.2L95.0 70.3L96.7 70.3L98.3 70.3L100.0 70.4L101.7 70.4L103.3 70.5L105.0 70.5L106.7 70.6L108.3 70.7L110.0 70.7L111.7 70.8L113.3 70.9L115.0 71.0L116.7 71.1L118.3 71.2L120.0 71.3L121.7 71.5L123.3 71.6L125.0 71.7L126.7 71.9L128.3 72.1L130.0 72.2L131.7 72.4L133.3 72.6L135.0 72.9L136.7 73.1L138.3 73.3L140.0 73.6L141.7 73.9L143.3 74.2L145.0 74.5L146.7 74.8L148.3 75.1L150.0 75.5L151.7 75.8L153.3 76.2L155.0 76.6L156.7 77.0L158.3 77.4L160.0 77.9L161.7 78.3L163.3 78.8L165.0 79.3L166.7 79.8L168.3 80.3L170.0 80.8L171.7 81.3L173.3 81.9L175.0 82.4L176.7 83.0L178.3 83.5L180.0 84.1L181.7 84.7L183.3 85.2L185.0 85.8L186.7 86.4L188.3 87.0L190.0 87.6L191.7 88.2L193.3 88.9L195.0 89.5L196.7 90.1L198.3 90.7L200.0 91.4L201.7 92.0L203.3 92.6L205.0 93.3L206.7 93.9L208.3 94.6L210.0 95.2L211.7 95.9L213.3 96.5L215.0 97.2L216.7 97.8L218.3 98.5L220.0 99.1L221.7 99.8L223.3 100.4L225.0 101.1L226.7 101.7L228.3 102.4L230.0 103.1L231.7 103.7L233.3 104.4L235.0 105.0L236.7 105.7L238.3 106.4L240.0 107.0L241.7 107.7L243.3 108.4L245.0 109.0L246.7 109.7L248.3 110.3L250.0 111.0L251.7 111.7L253.3 112.3L255.0 113.0L256.7 113.7L258.3 114.3L260.0 115.0L261.7 115.7L263.3 116.3L265.0 117.0L266.7 117.7L268.3 118.3L270.0 119.0L271.7 119.7L273.3 120.3L275.0 121.0L276.7 121.7L278.3 122.3L280.0 123.0L281.7 123.7L283.3 124.3L285.0 125.0L286.7 125.7L288.3 126.3L290.0 127.0L291.7 127.7L293.3 128.3L295.0 129.0L296.7 129.7L298.3 130.3L300.0 131.0L301.7 131.7L303.3 132.3L305.0 133.0L306.7 133.7L308.3 134.3L310.0 135.0L311.7 135.7L313.3 136.3L315.0 137.0L316.7 137.7L318.3 138.3L320.0 139.0L321.7 139.7L323.3 140.3L325.0 141.0L326.7 141.7L328.3 142.3L330.0 143.0L331.7 143.7L333.3 144.3L335.0 145.0L336.7 145.7L338.3 146.3L340.0 147.0L341.7 147.7L343.3 148.3L345.0 149.0L346.7 149.7L348.3 150.3L350.0 151.0L351.7 151.7L353.3 152.3L355.0 153.0L356.7 153.7L358.3 154.3L360.0 155.0L361.7 155.7L363.3 156.3L365.0 157.0L366.7 157.7L368.3 158.3L370.0 159.0L371.7 159.7L373.3 160.3L375.0 161.0L376.7 161.7L378.3 162.3L380.0 163.0L381.7 163.7L383.3 164.3L385.0 165.0L386.7 165.7L388.3 166.3L390.0 167.0L391.7 167.7L393.3 168.3L395.0 169.0L396.7 169.7L398.3 170.3L400.0 171.0L401.7 171.7L403.3 172.3L405.0 173.0L406.7 173.7L408.3 174.3L410.0 175.0L411.7 175.7L413.3 176.3L415.0 177.0L416.7 177.7L418.3 178.3L420.0 179.0L421.7 179.7L423.3 180.3L425.0 181.0L426.7 181.7L428.3 182.3L430.0 183.0L431.7 183.7L433.3 184.3L435.0 185.0L436.7 185.7L438.3 186.3L440.0 187.0L441.7 187.7L443.3 188.3L445.0 189.0L446.7 189.7L448.3 190.3L450.0 191.0L451.7 191.7L453.3 192.3L455.0 193.0L456.7 193.7L458.3 194.3L460.0 195.0L461.7 195.7L463.3 196.3L465.0 197.0L466.7 197.7L468.3 198.3L470.0 199.0L471.7 199.7L473.3 200.3L475.0 201.0L476.7 201.7L478.3 202.3L480.0 203.0L481.7 203.7L483.3 204.3L485.0 205.0L486.7 205.7L488.3 206.3L490.0 207.0L491.7 207.7L493.3 208.3L495.0 209.0L496.7 209.7L498.3 210.3L500.0 211.0L501.7 211.7L503.3 212.3L505.0 213.0L506.7 213.7L508.3 214.3L510.0 215.0L511.7 215.7L513.3 216.3L515.0 217.0L516.7 217.7L518.3 218.3L520.0 219.0L521.7 219.7L523.3 220.3L525.0 221.0L526.7 221.7L528.3 222.3L530.0 223.0L531.7 223.7L533.3 224.3L535.0 225.0L536.7 225.7L538.3 226.3L540.0 227.0L541.7 227.7L543.3 228.3L545.0 229.0L546.7 229.7L548.3 230.3L550.0 231.0L551.7 231.7L553.3 232.3L555.0 233.0L556.7 233.7L558.3 234.3L560.0 235.0" stroke="#16a34a" stroke-width="2.2"/>
<path d="M60.0 123.6L61.7 123.6L63.3 123.6L65.0 123.6L66.7 123.6L68.3 123.6L70.0 123.6L71.7 123.6L73.3 123.6L75.0 123.6L76.7 123.6L78.3 123.6L80.0 123.6L81.7 123.6L83.3 123.6L85.0 123.6L86.7 123.6L88.3 123.6L90.0 123.6L91.7 123.6L93.3 123.6L95.0 123.6L96.7 123.6L98.3 123.6L100.0 123.6L101.7 123.6L103.3 123.6L105.0 123.6L106.7 123.6L108.3 123.6L110.0 123.6L111.7 123.6L113.3 123.6L115.0 123.6L116.7 123.6L118.3 123.6L120.0 123.6L121.7 123.6L123.3 123.6L125.0 123.6L126.7 123.6L128.3 123.6L130.0 123.6L131.7 123.6L133.3 123.6L135.0 123.6L136.7 123.6L138.3 123.6L140.0 123.6L141.7 123.6L143.3 123.6L145.0 123.6L146.7 123.6L148.3 123.6L150.0 123.6L151.7 123.6L153.3 123.6L155.0 123.6L156.7 123.6L158.3 123.6L160.0 123.6L161.7 123.6L163.3 123.6L165.0 123.6L166.7 123.6L168.3 123.6L170.0 123.6L171.7 123.6L173.3 123.6L175.0 123.6L176.7 123.6L178.3 123.6L180.0 123.6L181.7 123.6L183.3 123.6L185.0 123.6L186.7 123.6L188.3 123.6L190.0 123.6L191.7 123.6L193.3 123.6L195.0 123.6L196.7 123.6L198.3 123.6L200.0 123.6L201.7 123.7L203.3 123.7L205.0 123.7L206.7 123.7L208.3 123.7L210.0 123.7L211.7 123.7L213.3 123.7L215.0 123.7L216.7 123.8L218.3 123.8L220.0 123.8L221.7 123.8L223.3 123.8L225.0 123.9L226.7 123.9L228.3 123.9L230.0 124.0L231.7 124.0L233.3 124.1L235.0 124.1L236.7 124.1L238.3 124.2L240.0 124.3L241.7 124.3L243.3 124.4L245.0 124.5L246.7 124.6L248.3 124.6L250.0 124.7L251.7 124.8L253.3 125.0L255.0 125.1L256.7 125.2L258.3 125.3L260.0 125.5L261.7 125.7L263.3 125.8L265.0 126.0L266.7 126.2L268.3 126.4L270.0 126.6L271.7 126.9L273.3 127.1L275.0 127.4L276.7 127.7L278.3 128.0L280.0 128.3L281.7 128.6L283.3 129.0L285.0 129.3L286.7 129.7L288.3 130.1L290.0 130.5L291.7 130.9L293.3 131.3L295.0 131.8L296.7 132.2L298.3 132.7L300.0 133.2L301.7 133.7L303.3 134.2L305.0 134.7L306.7 135.3L308.3 135.8L310.0 136.3L311.7 136.9L313.3 137.5L315.0 138.0L316.7 138.6L318.3 139.2L320.0 139.8L321.7 140.4L323.3 141.0L325.0 141.6L326.7 142.2L328.3 142.8L330.0 143.5L331.7 144.1L333.3 144.7L335.0 145.4L336.7 146.0L338.3 146.6L340.0 147.3L341.7 147.9L343.3 148.6L345.0 149.2L346.7 149.8L348.3 150.5L350.0 151.1L351.7 151.8L353.3 152.5L355.0 153.1L356.7 153.8L358.3 154.4L360.0 155.1L361.7 155.7L363.3 156.4L365.0 157.1L366.7 157.7L368.3 158.4L370.0 159.0L371.7 159.7L373.3 160.4L375.0 161.0L376.7 161.7L378.3 162.4L380.0 163.0L381.7 163.7L383.3 164.3L385.0 165.0L386.7 165.7L388.3 166.3L390.0 167.0L391.7 167.7L393.3 168.3L395.0 169.0L396.7 169.7L398.3 170.3L400.0 171.0L401.7 171.7L403.3 172.3L405.0 173.0L406.7 173.7L408.3 174.3L410.0 175.0L411.7 175.7L413.3 176.3L415.0 177.0L416.7 177.7L418.3 178.3L420.0 179.0L421.7 179.7L423.3 180.3L425.0 181.0L426.7 181.7L428.3 182.3L430.0 183.0L431.7 183.7L433.3 184.3L435.0 185.0L436.7 185.7L438.3 186.3L440.0 187.0L441.7 187.7L443.3 188.3L445.0 189.0L446.7 189.7L448.3 190.3L450.0 191.0L451.7 191.7L453.3 192.3L455.0 193.0L456.7 193.7L458.3 194.3L460.0 195.0L461.7 195.7L463.3 196.3L465.0 197.0L466.7 197.7L468.3 198.3L470.0 199.0L471.7 199.7L473.3 200.3L475.0 201.0L476.7 201.7L478.3 202.3L480.0 203.0L481.7 203.7L483.3 204.3L485.0 205.0L486.7 205.7L488.3 206.3L490.0 207.0L491.7 207.7L493.3 208.3L495.0 209.0L496.7 209.7L498.3 210.3L500.0 211.0L501.7 211.7L503.3 212.3L505.0 213.0L506.7 213.7L508.3 214.3L510.0 215.0L511.7 215.7L513.3 216.3L515.0 217.0L516.7 217.7L518.3 218.3L520.0 219.0L521.7 219.7L523.3 220.3L525.0 221.0L526.7 221.7L528.3 222.3L530.0 223.0L531.7 223.7L533.3 224.3L535.0 225.0L536.7 225.7L538.3 226.3L540.0 227.0L541.7 227.7L543.3 228.3L545.0 229.0L546.7 229.7L548.3 230.3L550.0 231.0L551.7 231.7L553.3 232.3L555.0 233.0L556.7 233.7L558.3 234.3L560.0 235.0" stroke="#2563eb" stroke-width="2.2"/>
<path d="M60.0 140.2L61.7 140.2L63.3 140.2L65.0 140.2L66.7 140.2L68.3 140.2L70.0 140.2L71.7 140.2L73.3 140.2L75.0 140.2L76.7 140.2L78.3 140.2L80.0 140.2L81.7 140.2L83.3 140.2L85.0 140.2L86.7 140.2L88.3 140.2L90.0 140.2L91.7 140.2L93.3 140.2L95.0 140.2L96.7 140.2L98.3 140.2L100.0 140.2L101.7 140.2L103.3 140.2L105.0 140.2L106.7 140.2L108.3 140.2L110.0 140.2L111.7 140.2L113.3 140.2L115.0 140.2L116.7 140.2L118.3 140.2L120.0 140.2L121.7 140.2L123.3 140.2L125.0 140.2L126.7 140.2L128.3 140.2L130.0 140.2L131.7 140.2L133.3 140.2L135.0 140.2L136.7 140.2L138.3 140.2L140.0 140.2L141.7 140.2L143.3 140.2L145.0 140.2L146.7 140.2L148.3 140.2L150.0 140.2L151.7 140.2L153.3 140.2L155.0 140.2L156.7 140.2L158.3 140.2L160.0 140.2L161.7 140.2L163.3 140.2L165.0 140.2L166.7 140.2L168.3 140.2L170.0 140.2L171.7 140.2L173.3 140.2L175.0 140.2L176.7 140.2L178.3 140.2L180.0 140.2L181.7 140.2L183.3 140.2L185.0 140.2L186.7 140.2L188.3 140.2L190.0 140.2L191.7 140.2L193.3 140.2L195.0 140.2L196.7 140.2L198.3 140.2L200.0 140.2L201.7 140.2L203.3 140.2L205.0 140.2L206.7 140.2L208.3 140.2L210.0 140.2L211.7 140.2L213.3 140.2L215.0 140.2L216.7 140.2L218.3 140.2L220.0 140.2L221.7 140.2L223.3 140.2L225.0 140.2L226.7 140.3L228.3 140.3L230.0 140.3L231.7 140.3L233.3 140.3L235.0 140.3L236.7 140.3L238.3 140.3L240.0 140.3L241.7 140.3L243.3 140.3L245.0 140.3L246.7 140.3L248.3 140.3L250.0 140.3L251.7 140.4L253.3 140.4L255.0 140.4L256.7 140.4L258.3 140.4L260.0 140.4L261.7 140.5L263.3 140.5L265.0 140.5L266.7 140.5L268.3 140.6L270.0 140.6L271.7 140.6L273.3 140.7L275.0 140.7L276.7 140.8L278.3 140.8L280.0 140.9L281.7 140.9L283.3 141.0L285.0 141.0L286.7 141.1L288.3 141.2L290.0 141.3L291.7 141.4L293.3 141.5L295.0 141.6L296.7 141.7L298.3 141.9L300.0 142.0L301.7 142.1L303.3 142.3L305.0 142.5L306.7 142.7L308.3 142.9L310.0 143.1L311.7 143.3L313.3 143.5L315.0 143.8L316.7 144.1L318.3 144.3L320.0 144.6L321.7 145.0L323.3 145.3L325.0 145.6L326.7 146.0L328.3 146.4L330.0 146.7L331.7 147.2L333.3 147.6L335.0 148.0L336.7 148.4L338.3 148.9L340.0 149.4L341.7 149.9L343.3 150.4L345.0 150.9L346.7 151.4L348.3 151.9L350.0 152.5L351.7 153.0L353.3 153.6L355.0 154.1L356.7 154.7L358.3 155.3L360.0 155.9L361.7 156.5L363.3 157.1L365.0 157.7L366.7 158.3L368.3 158.9L370.0 159.5L371.7 160.1L373.3 160.8L375.0 161.4L376.7 162.0L378.3 162.7L380.0 163.3L381.7 163.9L383.3 164.6L385.0 165.2L386.7 165.9L388.3 166.5L390.0 167.2L391.7 167.8L393.3 168.5L395.0 169.1L396.7 169.8L398.3 170.4L400.0 171.1L401.7 171.7L403.3 172.4L405.0 173.1L406.7 173.7L408.3 174.4L410.0 175.0L411.7 175.7L413.3 176.4L415.0 177.0L416.7 177.7L418.3 178.4L420.0 179.0L421.7 179.7L423.3 180.3L425.0 181.0L426.7 181.7L428.3 182.3L430.0 183.0L431.7 183.7L433.3 184.3L435.0 185.0L436.7 185.7L438.3 186.3L440.0 187.0L441.7 187.7L443.3 188.3L445.0 189.0L446.7 189.7L448.3 190.3L450.0 191.0L451.7 191.7L453.3 192.3L455.0 193.0L456.7 193.7L458.3 194.3L460.0 195.0L461.7 195.7L463.3 196.3L465.0 197.0L466.7 197.7L468.3 198.3L470.0 199.0L471.7 199.7L473.3 200.3L475.0 201.0L476.7 201.7L478.3 202.3L480.0 203.0L481.7 203.7L483.3 204.3L485.0 205.0L486.7 205.7L488.3 206.3L490.0 207.0L491.7 207.7L493.3 208.3L495.0 209.0L496.7 209.7L498.3 210.3L500.0 211.0L501.7 211.7L503.3 212.3L505.0 213.0L506.7 213.7L508.3 214.3L510.0 215.0L511.7 215.7L513.3 216.3L515.0 217.0L516.7 217.7L518.3 218.3L520.0 219.0L521.7 219.7L523.3 220.3L525.0 221.0L526.7 221.7L528.3 222.3L530.0 223.0L531.7 223.7L533.3 224.3L535.0 225.0L536.7 225.7L538.3 226.3L540.0 227.0L541.7 227.7L543.3 228.3L545.0 229.0L546.7 229.7L548.3 230.3L550.0 231.0L551.7 231.7L553.3 232.3L555.0 233.0L556.7 233.7L558.3 234.3L560.0 235.0" stroke="#dc2626" stroke-width="2.2"/>
<path d="M60 225H560" stroke-width="1.6" stroke-dasharray="5 4"/>
<text x="60" y="258" text-anchor="middle" fill="currentColor" stroke="none">1 Hz</text>
<text x="143" y="258" text-anchor="middle" fill="currentColor" stroke="none">10 Hz</text>
<text x="227" y="258" text-anchor="middle" fill="currentColor" stroke="none">100 Hz</text>
<text x="310" y="258" text-anchor="middle" fill="currentColor" stroke="none">1 kHz</text>
<text x="393" y="258" text-anchor="middle" fill="currentColor" stroke="none">10 kHz</text>
<text x="477" y="258" text-anchor="middle" fill="currentColor" stroke="none">100 kHz</text>
<text x="560" y="258" text-anchor="middle" fill="currentColor" stroke="none">1 MHz</text>
<text x="52" y="244" text-anchor="end" fill="currentColor" stroke="none">20 dB</text>
<text x="52" y="211" text-anchor="end" fill="currentColor" stroke="none">40 dB</text>
<text x="52" y="177" text-anchor="end" fill="currentColor" stroke="none">60 dB</text>
<text x="52" y="144" text-anchor="end" fill="currentColor" stroke="none">80 dB</text>
<text x="52" y="111" text-anchor="end" fill="currentColor" stroke="none">100 dB</text>
<text x="52" y="77" text-anchor="end" fill="currentColor" stroke="none">120 dB</text>
<text x="52" y="44" text-anchor="end" fill="currentColor" stroke="none">140 dB</text>
<text x="60" y="24" text-anchor="start" fill="currentColor" stroke="none">Open-loop gain</text>
<text x="560" y="278" text-anchor="end" fill="currentColor" stroke="none">Frequency</text>
<text x="77" y="63" text-anchor="start" fill="#16a34a" stroke="none">Cascode</text>
<text x="77" y="115" text-anchor="start" fill="#2563eb" stroke="none">Current-source load</text>
<text x="77" y="157" text-anchor="start" fill="#dc2626" stroke="none">Resistor load</text>
<text x="77" y="218" text-anchor="start" fill="currentColor" stroke="none">Wanted gain</text>
</svg>
{{< /circuit >}}

**A better VAS does not give the global loop more to work with at 20 kHz.** It improves the VAS itself.

### How Much Current?

The VAS must supply three things at once:

| Demand | At full power into 8 Ω |
|--------|------------------------|
| The capacitor: 89 pF at 5.0 V/µs | 0.45 mA |
| The driver stage: 5 A, divided by 50 and by 100 | 1.0 mA |
| Reserve, so that neither side ever stops conducting | The rest |

Into 4 Ω the driver takes 2 mA. A standing current of 5 mA covers that, and a few milliamps to about 10 mA is common. The output gain of 50 is the *guaranteed* figure for the Onkyo's output device, and the driver gain of 100 is assumed.

The VAS current also limits slew rate in one direction, since the load can remove no more than its own current. Here that is 56 V/µs for the capacitor alone, well above the input stage's limit of 22 V/µs. In a design with a very small capacitor, the VAS may be the slower of the two.

### Where the Distortion Comes From

If the output is a clean sine, whatever *unclean* input current the VAS needs must come from the input stage, as error. There are three main sources:

- **Gain that varies with voltage** — the Early effect makes β higher when more voltage is across the transistor. The required input current is therefore bent.
- **Capacitance that varies with voltage** — the transistor's own output capacitance connects collector to base, in parallel with the Miller capacitor. It is about 4.5 pF at 5 V and 1.5 pF at 85 V, so it adds a bent current that grows with frequency.
- **An uneven load** — the output stage's current demand changes with its own gain and with the loudspeaker.

The first two are mostly 2nd harmonic. Self also names the curved relation between base voltage and collector current. The model leaves that out, because it assumes the input stage to be a perfect current source.

## Circuit Topologies

{{< circuit caption="Simplified forms. All three do the same job, and differ in how little input current they need." >}}
<svg viewBox="0 0 640 362" width="640" role="img" aria-label="Three voltage amplification stages: a PNP transistor with a current-source load, the same with an emitter follower in front, and the same with a cascode transistor below it. Each has a Miller capacitor from output to input" fill="none" stroke="currentColor" stroke-width="1.6" font-family="Helvetica,Arial,sans-serif" font-size="13">
<text x="20" y="22" font-weight="bold" fill="currentColor" stroke="none">Current-source load</text>
<path d="M20 40H190M20 330H190"/>
<path d="M138 40V60"/><circle cx="130" cy="90" r="22"/><path d="M100 90H122M122 76V104M122 84L138 70V60M122 96L138 110V120"/><path d="M122 84l10 -3l-5 -6z" fill="currentColor"/>
<path d="M100 90H20" stroke="#2563eb"/>
<path d="M138 120V256"/><circle cx="138" cy="274" r="18"/><path d="M138 263V284M133 278L138 285L143 278M138 292V330"/>
<path d="M40 90V214H76M84 214H138M76 202V226M84 202V226" stroke="#dc2626"/>
<path d="M138 236H186M178 231L188 236L178 241"/>
<g fill="currentColor" stroke="none"><circle cx="40" cy="90" r="3"/><circle cx="138" cy="214" r="3"/><circle cx="138" cy="236" r="3"/></g>
<text x="235" y="22" font-weight="bold" fill="currentColor" stroke="none">With a follower</text>
<path d="M235 40H405M235 330H405"/>
<path d="M353 40V60"/><circle cx="345" cy="90" r="22"/><path d="M315 90H337M337 76V104M337 84L353 70V60M337 96L353 110V120"/><path d="M337 84l10 -3l-5 -6z" fill="currentColor"/>
<path d="M315 90H295"/><circle cx="287" cy="120" r="22"/><path d="M257 120H279M279 106V134M279 114L295 100V90M279 126L295 140V150"/><path d="M279 114l10 -3l-5 -6z" fill="currentColor"/>
<path d="M295 150V166M287 166H303M290 170H300M293 174H297"/>
<path d="M257 120H235" stroke="#2563eb"/>
<path d="M321 90V76M315 50h12v26h-12zM321 50V40"/>
<path d="M353 120V256"/><circle cx="353" cy="274" r="18"/><path d="M353 263V284M348 278L353 285L358 278M353 292V330"/>
<path d="M245 120V214H291M299 214H353M291 202V226M299 202V226" stroke="#dc2626"/>
<path d="M353 236H401M393 231L403 236L393 241"/>
<g fill="currentColor" stroke="none"><circle cx="245" cy="120" r="3"/><circle cx="353" cy="214" r="3"/><circle cx="353" cy="236" r="3"/></g>
<text x="450" y="22" font-weight="bold" fill="currentColor" stroke="none">Cascode</text>
<path d="M450 40H620M450 330H620"/>
<path d="M568 40V60"/><circle cx="560" cy="90" r="22"/><path d="M530 90H552M552 76V104M552 84L568 70V60M552 96L568 110V120"/><path d="M552 84l10 -3l-5 -6z" fill="currentColor"/>
<circle cx="560" cy="150" r="22"/><path d="M530 150H552M552 136V164M552 144L568 130V120M552 156L568 170V180"/><path d="M552 144l10 -3l-5 -6z" fill="currentColor"/>
<path d="M530 150H516" stroke="#16a34a"/><text x="512" y="154" text-anchor="end" fill="#16a34a" stroke="none">Fixed</text>
<path d="M530 90H450" stroke="#2563eb"/>
<path d="M568 180V256"/><circle cx="568" cy="274" r="18"/><path d="M568 263V284M563 278L568 285L573 278M568 292V330"/>
<path d="M470 90V214H506M514 214H568M506 202V226M514 202V226" stroke="#dc2626"/>
<path d="M568 236H616M608 231L618 236L608 241"/>
<g fill="currentColor" stroke="none"><circle cx="470" cy="90" r="3"/><circle cx="568" cy="214" r="3"/><circle cx="568" cy="236" r="3"/></g>
<g fill="currentColor" stroke="none"><text x="20" y="350">Each input comes from the input stage. The arrows lead to the output stage.</text><text x="46" y="278">Steady load</text></g><text x="20" y="244" fill="#dc2626" stroke="none">Miller capacitor</text>
</svg>
{{< /circuit >}}

### Resistor Load

The simplest form, and a poor one. The gain is low, the transistor's current varies 17 to 1 over a cycle, and near one end of the swing the resistor cannot feed the driver stage.

### Bootstrapped Load

The load resistor is split in two, and a large capacitor connects the amplifier's *output* to the middle. When the output rises, the middle rises with it. The voltage across the inner resistor stays constant, and so does its current. It behaves like a current source at audio frequencies, for the price of one capacitor.

It also allows the drive to rise slightly above the rail. Its weaknesses are at the extremes: it does nothing at DC, and its accuracy depends on the output stage's gain, which changes with load. It is common in older and simpler amplifiers.

### Current-Source Load

The standard choice, as an [active load]({{< relref "current-sources-and-mirrors" >}}). It works at all frequencies down to DC.

### Adding a Follower

An emitter follower between the input stage and the VAS multiplies the current gain. The input stage then supplies perhaps 200 times less. The distortion currents shrink by the same factor, whatever their cause, including the load. Self calls this beta enhancement.

### Cascode

A second transistor above or below the first holds its collector at a fixed voltage. The first transistor no longer sees the swing, so its gain stops varying and its capacitance no longer connects to the output. It can be a low-voltage, high-gain type, while the cascode transistor takes the voltage and the heat.

What a cascode *cannot* do is hide an uneven load. The load current still flows through both transistors, and still has to be divided by one ordinary β.

### The Onkyo A-8170

| Part | Device | Role | Dissipation at idle |
|------|--------|------|---------------------|
| VAS transistor | 2SA1015, 50 V | Gain. Only about 2 V across it | 6 mW |
| Cascode | 2SA949, 150 V | Takes the swing | 0.16 W |
| Load | 2SC2229, 150 V | Current source, about 3.2 mA | 0.15 W |
| Capacitor | 12 pF | From the cascode's output to the VAS base | — |

Part numbers and values are *published*, and the dissipation is *calculated* from the marked voltages.

A 50 V transistor works beside rails 100 V apart because the cascode protects it. The capacitor spans both transistors, so the cascode is inside the local loop.

The cascode is only half of the design. The Onkyo has a **third** emitter-follower stage between the VAS and the output devices, which multiplies the current gain again. The VAS then has to supply only around 5 µA to the output stage at rated power (*calculated*, assuming a gain of 100 in each of the first two followers). With almost no load to spoil it, the cascode can do its work. The two refinements belong together.

The standing current of 3.2 mA is enough for the same reason. The small capacitor, which the Onkyo's high gain permits, needs less than 0.1 mA at 20 kHz.

### The Marantz 2275

The Marantz divides the voltage gain between two stages. This comes from a redrawn schematic, listed below, and agrees with the manual's description.

{{< graphviz >}}
digraph marantz {
  bgcolor="transparent";
  rankdir=LR;
  node [shape=box, style="rounded,filled", fillcolor="#ffffff", color="#2563eb", fontcolor="#1e293b", fontname="Helvetica,Arial,sans-serif", fontsize=12, margin="0.18,0.08"];
  edge [color="#2563eb", arrowsize=0.7];

  "Input pair\n±15 V" -> "First gain stage\n±15 V" -> "Push-pull VAS\n±47 V" -> "Output stage\n±47 V";
}
{{< /graphviz >}}

- **The first gain stage** is one small PNP transistor, a 2SA721, loaded by a current source. It works between ±15 V and never sees the main rails.
- **The VAS** is a pair, a PNP 2SA794 near the positive rail and an NPN 2SC1567 near the negative one. Both receive the signal. When one conducts more, the other conducts less, and **each is the other's load**.

This is a **push-pull** or complementary VAS. It can both push and pull more than its idle current, so it does not have the one-sided slew limit of a current-source load. Much of its 2nd harmonic cancels, as in any balanced pair.

The idle current is generous, at about 23 mA for each transistor (*calculated* from 2.3 V across 100 Ω). That is 1.1 W apiece. These transistors run hot by design, which makes them and their solder joints worth an early look on a 50-year-old board.

### The Carver M-500t

The voltage stages have their own supply of ±74 V, separate from the switched rails that feed the output devices. The output rails step up and down with the signal, and the voltage stages see none of it.

## Design Trade-offs

| | Resistor | Bootstrap | Current source | Source + follower | Source + cascode |
|---|---------|-----------|----------------|-------------------|------------------|
| Extra parts | — | 1 resistor, 1 capacitor | 1 transistor and a reference | 2 transistors | 2 transistors and a reference |
| Gain | Low | Medium | Medium | Very high | High, if lightly loaded |
| Tolerates an uneven load | Poorly | Poorly | Poorly | Well | Poorly |
| Voltage lost | Little | None; can gain a little | 1–2 V | A little more | About 2 V at each end |
| Works at DC | Yes | No | Yes | Yes | Yes |

### Lost Volts

Every volt the VAS cannot reach is a volt the loudspeaker does not get. In the running example, the output must reach 40 V from a 45 V rail. The output stage already needs about 1.3 V for two junctions and 1.1 V across its emitter resistor at 5 A.

That leaves about 2.6 V for the VAS and its load. A cascode with an LED and a diode as its reference uses nearly 2 V of it. This is why some amplifiers, like the Carver, give the voltage stages a higher supply. The Onkyo has the room: its rails are above 50 V, and 80 W needs 35.8 V.

### Choosing the Transistor

- **Voltage** — at least the full rail-to-rail voltage at high mains, unless a cascode protects it
- **Capacitance** — a few picofarads, since it varies with voltage
- **Early voltage and gain** — both high. The datasheet rarely gives the first, but a flat set of output curves shows it
- **Dissipation** — 5 mA at 45 V is 0.23 W, which is warm for a small package with no heatsink

Video output transistors meet these needs well, which is why many appear in amplifiers. The 2SC2229's datasheet lists both uses.

## Simulation

Distortion caused by the VAS alone, in the running example at 100 W, with a conventional two-stage output:

{{< circuit caption="Calculated. The output stage's demand follows the published gain curve of a 2SC3857, with an assumed driver gain of 100." >}}
<svg viewBox="0 0 600 288" width="600" role="img" aria-label="Calculated VAS distortion against frequency for four types, from resistor load, the highest, to a VAS with an added follower, the lowest" fill="none" stroke="currentColor" font-family="Helvetica,Arial,sans-serif" font-size="12">
<path d="M60 40V240M277 40V240M495 40V240M560 40V240M60 40H560M60 90H560M60 140H560M60 190H560M60 240H560" stroke-width="0.8" opacity="0.25"/>
<path d="M60.0 66.3L68.3 66.3L76.7 66.3L85.0 66.3L93.3 66.3L101.7 66.3L110.0 66.3L118.3 66.3L126.7 66.3L135.0 66.3L143.3 66.3L151.7 66.3L160.0 66.3L168.3 66.3L176.7 66.3L185.0 66.3L193.3 66.3L201.7 66.3L210.0 66.3L218.3 66.3L226.7 66.3L235.0 66.3L243.3 66.3L251.7 66.3L260.0 66.3L268.3 66.3L276.7 66.3L285.0 66.3L293.3 66.3L301.7 66.3L310.0 66.3L318.3 66.3L326.7 66.3L335.0 66.3L343.3 66.2L351.7 66.2L360.0 66.2L368.3 66.2L376.7 66.2L385.0 66.1L393.3 66.1L401.7 66.1L410.0 66.0L418.3 65.9L426.7 65.9L435.0 65.8L443.3 65.7L451.7 65.6L460.0 65.4L468.3 65.3L476.7 65.1L485.0 64.9L493.3 64.6L501.7 64.3L510.0 64.0L518.3 63.6L526.7 63.1L535.0 62.6L543.3 62.0L551.7 61.4L560.0 60.6" stroke="#dc2626" stroke-width="2.2"/>
<path d="M60.0 91.8L68.3 91.8L76.7 91.8L85.0 91.8L93.3 91.8L101.7 91.8L110.0 91.8L118.3 91.8L126.7 91.8L135.0 91.8L143.3 91.8L151.7 91.8L160.0 91.8L168.3 91.8L176.7 91.8L185.0 91.8L193.3 91.8L201.7 91.8L210.0 91.8L218.3 91.7L226.7 91.7L235.0 91.7L243.3 91.7L251.7 91.7L260.0 91.7L268.3 91.6L276.7 91.6L285.0 91.6L293.3 91.5L301.7 91.5L310.0 91.4L318.3 91.3L326.7 91.3L335.0 91.1L343.3 91.0L351.7 90.9L360.0 90.7L368.3 90.5L376.7 90.3L385.0 90.0L393.3 89.7L401.7 89.3L410.0 88.9L418.3 88.4L426.7 87.9L435.0 87.3L443.3 86.6L451.7 85.8L460.0 85.0L468.3 84.0L476.7 83.0L485.0 81.9L493.3 80.7L501.7 79.5L510.0 78.1L518.3 76.7L526.7 75.3L535.0 73.7L543.3 72.2L551.7 70.5L560.0 68.9" stroke="#2563eb" stroke-width="2.2"/>
<path d="M60.0 140.5L68.3 140.5L76.7 140.5L85.0 140.5L93.3 140.5L101.7 140.5L110.0 140.5L118.3 140.5L126.7 140.5L135.0 140.5L143.3 140.5L151.7 140.5L160.0 140.5L168.3 140.5L176.7 140.5L185.0 140.5L193.3 140.5L201.7 140.5L210.0 140.5L218.3 140.5L226.7 140.5L235.0 140.5L243.3 140.5L251.7 140.5L260.0 140.5L268.3 140.5L276.7 140.5L285.0 140.5L293.3 140.5L301.7 140.5L310.0 140.5L318.3 140.5L326.7 140.5L335.0 140.5L343.3 140.5L351.7 140.5L360.0 140.5L368.3 140.5L376.7 140.5L385.0 140.5L393.3 140.5L401.7 140.5L410.0 140.5L418.3 140.5L426.7 140.5L435.0 140.5L443.3 140.5L451.7 140.5L460.0 140.5L468.3 140.5L476.7 140.5L485.0 140.5L493.3 140.5L501.7 140.5L510.0 140.5L518.3 140.5L526.7 140.5L535.0 140.5L543.3 140.5L551.7 140.5L560.0 140.5" stroke="#16a34a" stroke-width="2.2"/>
<path d="M60.0 206.9L68.3 206.9L76.7 206.9L85.0 206.9L93.3 206.9L101.7 206.8L110.0 206.8L118.3 206.8L126.7 206.8L135.0 206.8L143.3 206.8L151.7 206.8L160.0 206.8L168.3 206.8L176.7 206.8L185.0 206.8L193.3 206.8L201.7 206.8L210.0 206.8L218.3 206.8L226.7 206.8L235.0 206.8L243.3 206.8L251.7 206.7L260.0 206.7L268.3 206.7L276.7 206.7L285.0 206.6L293.3 206.6L301.7 206.5L310.0 206.5L318.3 206.4L326.7 206.3L335.0 206.2L343.3 206.1L351.7 205.9L360.0 205.8L368.3 205.6L376.7 205.3L385.0 205.1L393.3 204.8L401.7 204.4L410.0 204.0L418.3 203.5L426.7 202.9L435.0 202.3L443.3 201.6L451.7 200.9L460.0 200.0L468.3 199.1L476.7 198.1L485.0 197.0L493.3 195.8L501.7 194.5L510.0 193.2L518.3 191.8L526.7 190.3L535.0 188.8L543.3 187.2L551.7 185.6L560.0 183.9" stroke="currentColor" stroke-width="2.2" stroke-dasharray="6 4"/>
<text x="60" y="258" text-anchor="middle" fill="currentColor" stroke="none">100 Hz</text>
<text x="277" y="258" text-anchor="middle" fill="currentColor" stroke="none">1 kHz</text>
<text x="495" y="258" text-anchor="middle" fill="currentColor" stroke="none">10 kHz</text>
<text x="560" y="258" text-anchor="middle" fill="currentColor" stroke="none">20 kHz</text>
<text x="52" y="44" text-anchor="end" fill="currentColor" stroke="none">0.1%</text>
<text x="52" y="94" text-anchor="end" fill="currentColor" stroke="none">0.01%</text>
<text x="52" y="144" text-anchor="end" fill="currentColor" stroke="none">0.001%</text>
<text x="52" y="194" text-anchor="end" fill="currentColor" stroke="none">0.0001%</text>
<text x="4" y="24" text-anchor="start" fill="currentColor" stroke="none">Distortion from the VAS alone</text>
<text x="560" y="278" text-anchor="end" fill="currentColor" stroke="none">Frequency</text>
<text x="73" y="60" text-anchor="start" fill="#dc2626" stroke="none">Resistor load</text>
<text x="73" y="85" text-anchor="start" fill="#2563eb" stroke="none">Current-source load</text>
<text x="73" y="134" text-anchor="start" fill="#16a34a" stroke="none">Cascode</text>
<text x="73" y="201" text-anchor="start" fill="currentColor" stroke="none">With a follower</text>
</svg>
{{< /circuit >}}

| VAS | No load, 1 kHz | Output stage with 8 Ω, 1 kHz | With 4 Ω, 1 kHz |
|-----|----------------|------------------------------|-----------------|
| Resistor | 0.027% | 0.030% | 0.036% |
| Current source | 0.0065% | 0.0093% | 0.017% |
| Cascode | Below 0.0001% | 0.001% | 0.0084% |
| Follower | Below 0.0001% | Below 0.0001% | Below 0.0001% |

- **Unloaded, the cascode and the follower are equals.** Loaded, they are not. The cascode's advantage shrinks to about half when the load is 4 Ω.
- **Most of what the load adds is 3rd harmonic**, while the VAS's own share is 2nd.
- **The lines are flat at low frequency, and rise only near the top of the band.** Self's *measurements* of a simple VAS rose steadily, at 6 dB per octave. The next section explains the difference.

Self reaches the same ranking, calling cascoding largely cosmetic unless a buffer separates the VAS from the output stage.

### Two Causes, Two Slopes

The script reduces each transistor to a few numbers. So the test was repeated in SPICE, with a real input stage, real device models, and a perfect buffer in place of the output stage. It has one advantage over a bench: a cause can be *removed* (*simulated*, 40 V peak, no load on the VAS):

| VAS | 100 Hz | 1 kHz | 5 kHz | 10 kHz | 20 kHz |
|-----|--------|-------|-------|--------|--------|
| Simple, current-source load | 0.0080% | 0.0080% | 0.0091% | 0.012% | 0.018% |
| The same, without the Early effect | 0.0001% | 0.0007% | 0.0035% | 0.0070% | 0.014% |
| The same, with almost no junction capacitance | 0.0080% | 0.0080% | 0.0079% | 0.0077% | 0.0083% |
| With a follower | Below 0.0001% | Below 0.0001% | 0.0001% | 0.0006% | 0.005% |
| With a cascode | Below 0.0001% | Below 0.0001% | 0.0001% | 0.0006% | 0.005% |

**The two causes have different slopes.** The Early effect gives the same distortion at every frequency. The junction capacitance gives distortion that doubles with each octave, which is 6 dB per octave.

What a bench shows is whichever is larger. In this transistor model, the Early effect hides the slope below about 10 kHz. With a transistor of higher Early voltage, only the slope is left, as in the second row.

Self's book makes the same division. It blames the Early effect for low-frequency VAS distortion, and names the transistor's collector-base capacitance, C<sub>bc</sub>, as a source of the high-frequency kind (*published*). Both agree with the simulation. The steady slope in Self's measurements is then probably this capacitance, with the Early effect too small to see (*inferred*).

The follower and the cascode remove both causes. What remains for them at 20 kHz is mostly 3rd harmonic, and comes from the [input stage]({{< relref "input-stage" >}}), which works hardest there.

**This is also a diagnosis.** Distortion that is flat with frequency points to a VAS with too little current gain or too much load. Distortion that climbs steadily with frequency points to capacitance, or to the input stage.

## Experimental Validation

Nothing has been measured yet. A useful low-voltage version can be built on ±12 V, with 2 mA and small transistors:

1. **DC balance** — with no feedback, try to hold the output at 0 V by adjusting the input current. It will not stay. This shows how high the gain is, and why the stage is only stable inside a loop.
2. **Load comparison** — inside a feedback loop, compare a resistor load with a current source by measuring the signal at the VAS *base*. The better stage needs less.
3. **Capacitor** — change the Miller capacitor from 47 pF to 220 pF and watch the corner of the open-loop response move.
4. **Follower and cascode** — repeat test 2 with each, first unloaded and then with 10 kΩ at the output.

## Failure Modes

> **Hazard:** The VAS output swings between the rails, and its transistors sit close to both. In the Onkyo, about 100 V lies across a space of a few centimeters. Clip probes on with the power off, measure with one hand, and disconnect the loudspeakers. A slip here can destroy the output stage in an instant. [Electrical Safety]({{< relref "electrical-safety" >}}) gives the full procedure.

### Reading the Contest

If the output is stuck, two voltages show which side of the contest has failed: the one across the VAS's emitter resistor, and the one across the load's. Each gives a current.

| Output stuck at | VAS current | Load current | Conclusion |
|-----------------|-------------|--------------|------------|
| The VAS's rail | About normal | Normal | The VAS is being told to conduct fully, or is shorted. The load limits the current, so only the base-emitter voltage separates the two |
| The VAS's rail | Near zero | Near zero | The load is open or has lost its reference, and nothing pulls the other way |
| The opposite rail | Near zero | Low | The VAS is open, or is being told to stay off. The load has nothing left to pull |
| The opposite rail | High | High | The load is shorted, and the VAS is fighting it |

"Being told to" sends the search back to the [input stage]({{< relref "input-stage" >}}). A base-emitter voltage near 0.6 V means the transistor is asked to conduct, and near zero means it is not. More than about 1 V, on a single junction, means it is open.

This works only when the VAS has an emitter resistor large enough to read. The Onkyo's is 6.8 Ω, so its healthy reading is just 22 mV.

One voltage marked on the Onkyo's schematic seems to break the rule. The VAS emitter is marked 52.3 V and its base 50.7 V, 1.6 V apart. The base may be a misprint for 51.7 V. A reading from the working channel is the better guide.

### Symptoms

| Symptom | Likely cause, and why | What to measure |
|---------|-----------------------|-----------------|
| Output stuck at a rail | One side of the contest has failed | The table above |
| One half of the wave clips early | The load's current is low, or a cascode reference has moved | Load current; the reference voltage; both channels |
| Distortion, mostly 2nd harmonic, at all frequencies | A VAS or follower transistor with low gain | Signal at the VAS base against the good channel |
| Distortion that grows into 4 Ω | The driver stage draws too much, because an output or driver device has lost gain | Base currents of the output devices |
| Oscillation, or a hot output stage with no signal | The Miller capacitor is open or cracked, or was replaced with the wrong value | Output on an oscilloscope; then the capacitor, out of circuit |
| Dull treble, slewing on loud peaks | The capacitor's value is too large, or the tail current is low | The same, and the input stage's tail current |
| Works, then drifts or crackles when warm | A small transistor running hot, or its cracked solder joints | Voltages cold and warm; inspect the joints |
| Bass clips early, in an older amplifier | The bootstrap capacitor has dried out | The capacitor's value and leakage |

A symptom suggests where to measure. It is not a diagnosis.

### After an Output-Stage Failure

A shorted output device can send rail voltage back through the driver to the VAS. In a direct-coupled amplifier, the VAS, its load, and the [bias network]({{< relref "bias-networks" >}}) are all checked before power returns, even when a shorted output transistor has already been found.

### Replacing Parts

1. **Match the voltage rating first**, then capacitance, gain, and lead order.
2. **Do not swap the VAS and the cascode.** They can look alike, and one of them may be rated for half the voltage.
3. **Use a stable type for the Miller capacitor**, such as C0G/NP0 ceramic, polystyrene, or silver mica, rated above the full rail-to-rail voltage. An ordinary high-value ceramic changes capacitance with voltage, and turns that into distortion.
4. **Keep the original value, and keep the leads short.** This part sets the amplifier's stability.
5. **Look for oscillation** at low power, before and after connecting a load.

*Continues in [Bias Networks]({{< relref "bias-networks" >}}) and [Driver Stage]({{< relref "driver-stage" >}}).*

## References

- Douglas Self, [*Distortion in Power Amplifiers*](http://www.douglas-self.com/ampins/dipa/dipa.htm), sections 5.2 and 5.4, on VAS distortion, its enhancements, and its loading
- Douglas Self, *Audio Power Amplifier Design*, 6th edition, on low-frequency VAS distortion and on high-frequency distortion from the VAS transistor's C<sub>bc</sub>; consulted for the causes only
- Toshiba, [2SA1015](https://doc.platan.ru/pdf/datasheets/toshiba/2SA1015.pdf) and [2SC2229](https://doc.platan.ru/pdf/datasheets/toshiba/2SC2229.pdf) datasheets
- Toshiba, 2SA949 datasheet, ratings as listed by distributors
- Mrki (Audiokarma), [Marantz 2275 schematic, redrawn](https://akdatabase.org/AKview/albums/userpics/10007/Marantz%202275%20Schematic%20HiRes%20ALL.pdf); not an official document, checked against the manual's parts list
- *Onkyo Service Manual, Model A-8170*, schematic; *Marantz Service Manual, Model 2275*, page 5; *Carver M-500t Service Manual*, schematic
- `ee-notebook`, *Refining Linear Amplifiers* and *Multistage Amplifiers*
- Further reading, not yet reviewed for this page: Bob Cordell, *Designing Audio Power Amplifiers*, on the VAS

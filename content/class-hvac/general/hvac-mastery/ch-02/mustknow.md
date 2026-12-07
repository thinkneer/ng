# Ch 2 · Pure substances, property tables and the p–h chart — must know

## Most-repeated board questions

No board sets this paper: stars are our estimate of how often the idea turns up in engineering exams and on the job. ★★★ almost always · ★★ often · ★ sometimes. Marks in square brackets.

1. ★★★ Quality and wet-mixture properties: find x from v or h, then h, s or v. [2–5]
2. ★★★ Sketch the p–h chart with regions, isotherm and isentrope; place a refrigeration cycle on it. [3–5]
3. ★★★ Superheat and subcooling from gauge readings (gauge → absolute → saturation temperature). [2–4]
4. ★★ Read saturated and superheated tables; interpolate on temperature or entropy. [3–5]
5. ★★ T–v diagram: dome, isobars, critical and triple points. [2–3]
6. ★ Clapeyron equation; compressibility factor; zeotropic glide. [1–3]

## Must-know lines and definitions

- **Pure substance:** one fixed chemical composition in every phase, e.g. water or R-134a.
- **Two-property rule:** two independent intensive properties fix the state of a pure substance.
- **Inside the dome:** p and T are not independent; pair one with x, v, h or s.
- **Saturation temperature:** the boiling point at a given pressure; it rises with pressure.
- **Subcooled liquid:** liquid colder than the saturation temperature at its pressure.
- **Saturated liquid:** liquid at its boiling point; quality 0; subscript f.
- **Saturated vapour:** vapour at its boiling point; quality 1; subscript g.
- **Superheated vapour:** vapour hotter than the saturation temperature at its pressure.
- **Sensible heat:** changes temperature without changing phase.
- **Latent heat:** changes phase at constant temperature; for boiling $h_{fg} = h_g - h_f$.
- **Quality (dryness fraction):** mass of vapour divided by total mass of the mixture.
- **Critical point:** top of the dome; liquid and vapour identical; $h_{fg} = 0$.
- **Triple point:** solid, liquid and vapour coexist; water 0.01 °C, 0.612 kPa.
- **Water critical point:** about 374 °C and 22.06 MPa.
- **R-134a critical point:** about 101 °C and 4.06 MPa.
- **CO₂ critical point:** about 31 °C and 7.38 MPa, so hot-day systems use gas coolers.
- **Subcooled liquid enthalpy:** take $h_f$ at the liquid's own temperature.
- **Degree of superheat:** vapour temperature minus saturation temperature at its pressure.
- **Degree of subcooling:** saturation temperature at its pressure minus liquid temperature.
- **Refrigerant reference state:** h = 200 kJ/kg, s = 1.00 kJ/kg K, saturated liquid at 0 °C.
- **Compressibility factor:** z = pv/RT; 1 for ideal gas, below 1 near the dome.
- **Zeotropic blend:** boiling temperature glides from bubble point to dew point.
- **Temperature glide:** dew point minus bubble point at the same pressure.

## Key formulas

:::formula Wet-mixture property
$y = y_f + x\,y_{fg}$ (y = v, u, h or s)

Use: any state inside the dome. Slip: using it when x > 1 (superheated).
:::

:::formula Quality from a known property
$x = \dfrac{h - h_f}{h_{fg}} = \dfrac{v - v_f}{v_{fg}}$

Use: after the expansion valve, with $h_4 = h_3$.
:::

:::formula Linear interpolation
$y = y_1 + \dfrac{x - x_1}{x_2 - x_1}(y_2 - y_1)$

Close rows only; saturation pressure curves, so expect small errors.
:::

:::formula Superheat and subcooling
$\text{SH} = t_\text{vap} - t_\text{sat}$; $\text{SC} = t_\text{sat} - t_\text{liq}$

$t_\text{sat}$ from absolute pressure. Blends: dew for SH, bubble for SC.
:::

:::formula Slightly superheated vapour
$h \approx h_g + c_{p,v}\,\text{SH}$

R-134a vapour $c_{p,v} \approx 0.85$ kJ/kg K at low pressure.
:::

:::formula Saturation pressure fit
$\ln p_\text{sat} = A - B/T$

T in kelvin. R-134a (p in kPa): A ≈ 15.51, B ≈ 2690 K.
:::

:::formula Clapeyron equation
$h_{fg} = T\,v_{fg}\left(\dfrac{dp}{dT}\right)_\text{sat}$

T in K; kPa × m³/kg gives kJ/kg.
:::

:::formula Compressibility factor
$z = \dfrac{pv}{RT}$

R-134a: $R = 0.0815$ kJ/kg K.
:::

## Answer skeletons

:::skeleton Wet-mixture numerical (3 marks)
1. Find v (= V/m) or h; check $y_f < y < y_g$ so the state is wet (½)
2. $x = (y - y_f)/y_{fg}$ (1)
3. Other properties: $y = y_f + x\,y_{fg}$ (1)
4. Box answers with units; total = mass × specific value (½)
:::

:::skeleton Superheat and subcooling from a site reading (2 marks)
1. Gauge + atmosphere → absolute pressure (½)
2. Saturation temperature from the table or PT card (½)
3. SH = line − sat (suction); SC = sat − line (liquid) (1)
:::

:::skeleton p–h chart sketch (5 marks)
1. Axes: p (log) vertical, h horizontal; dome and critical point (1)
2. Label subcooled, wet and superheated regions (1)
3. Isotherm: near-vertical, flat, falling steeply (1)
4. Isentrope steep in the vapour; constant-h vertical (1)
5. Cycle 1-2-3-4 with each process named (1)
:::

## Quick 1-mark facts (MCQ, A–R)

- Throttling on a p–h chart is a vertical line.
- Evaporation and condensation on a p–h chart are horizontal lines.
- Isotherms are horizontal inside the dome on p–h and T–v charts.
- At the critical point $h_{fg} = 0$ and $v_f = v_g$.
- Below the triple-point pressure a solid sublimes instead of melting.
- Water expands on freezing; normal refrigerants contract.
- The area under the boiling line on T–s equals $h_{fg}$.
- Gauge readings need the atmosphere added before using tables.
- Ideal compression follows a line of constant entropy.
- R-410A glides about 0.1 K; R-407C about 6 K.
- Zeotropic blends are charged as liquid from the cylinder.
- Flash gas after the valve equals the quality $x_4$.

## Mark-losing traps

:::tip Quality outside the dome
x > 1 or x < 0 means the state is superheated or subcooled, not wet.
:::

:::tip Subcooled liquid enthalpy
Use $h_f$ at the liquid temperature, not at the condensing temperature.
:::

:::tip p and T inside the dome
They are one property while boiling; never use them as the pair that fixes a wet state.
:::

:::tip Mixing reference states
Do not combine h or s values from two different tables or charts.
:::

:::tip Blend saturation temperature
Superheat from the dew point, subcooling from the bubble point.
:::

:::tip Throttling is isenthalpic
After a valve $h_4 = h_3$; the temperature falls.
:::

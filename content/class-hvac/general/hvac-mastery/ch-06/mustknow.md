# Ch 6 · Methods of refrigeration — must know

## Most-repeated board questions

No board sets this paper: stars are our estimate of how often the idea turns up in engineering exams and on the job. ★★★ almost always · ★★ often · ★ sometimes. Marks in square brackets.

1. ★★★ Classify methods of refrigeration; explain ice, evaporative and dry-ice refrigeration. [3–5]
2. ★★★ Thermoelectric refrigeration: Seebeck and Peltier effects, net cooling and COP. [3–5]
3. ★★ Vortex tube: sketch, working, advantages and limits; energy balance. [3–5]
4. ★★ Steam-jet refrigeration: sketch and working; water flashed. [3–5]
5. ★★ Throttling vs expansion through a turbine; Joule–Thomson coefficient, inversion curve. [2–3]
6. ★ Magnetic and solar refrigeration: principle and cycle. [2–3]

## Must-know lines and definitions

- **Refrigeration defined:** removing heat from a space to keep it below its surroundings.
- **Ton of refrigeration:** 3.517 kW; about 907 kg of ice melted in 24 h.
- **Non-cyclic refrigeration:** cooling substance used once (ice, dry ice, liquid nitrogen).
- **Cyclic refrigeration:** working fluid recirculated (air, vapour compression, absorption cycles).
- **Ice latent heat:** about 334 kJ/kg, absorbed at 0 °C.
- **Evaporative cooling limit:** air cannot be cooled below its wet-bulb temperature.
- **Dry ice:** solid CO₂; sublimes at −78.5 °C absorbing about 571 kJ/kg.
- **Liquid nitrogen:** boils at 77 K; about 199 kJ/kg latent heat.
- **Throttling process:** constant enthalpy; no temperature change for an ideal gas.
- **Joule–Thomson coefficient:** temperature change per unit pressure drop at constant enthalpy.
- **Inversion curve:** joins peaks of constant-enthalpy lines; throttling cools only inside it.
- **Steam-jet refrigeration:** water flashes under vacuum made by a steam ejector.
- **Seebeck effect:** junctions at different temperatures produce an emf.
- **Peltier effect:** current through junctions makes one cold and one hot.
- **Thermoelectric figure of merit:** $Z = \alpha^2/(RK)$; higher means a better cooler.
- **Vortex tube:** splits compressed air into hot and cold streams; no moving parts.
- **Cold fraction:** cold-air mass flow divided by inlet mass flow.
- **Magnetocaloric effect:** material warms when magnetised, cools when the field is removed.
- **Solar overall COP:** collector or panel efficiency times machine COP.
- **High-pressure side:** compressor outlet through condenser to expansion valve.

## Key formulas

:::formula Ice melting capacity
$\dot Q = \dot m_\text{ice}\,h_{sf}$, $h_{sf} \approx 334$ kJ/kg
:::

:::formula Evaporative cooler effectiveness
$\varepsilon = \dfrac{T_1 - T_2}{T_1 - T_{wb}}$
:::

:::formula Joule–Thomson temperature drop
$\Delta T \approx \mu_{JT}\,\Delta p$, $\mu_{JT} = (\partial T/\partial p)_h$
:::

:::formula Isentropic expansion temperature
$T_2 = T_1(p_2/p_1)^{(\gamma - 1)/\gamma}$
:::

:::formula Water flashed under vacuum
$m_v = \dfrac{Mc\,\Delta T}{h_{fg} + c\,\Delta T}$
:::

:::formula Thermoelectric net cooling
$Q_c = \alpha IT_c - \tfrac12 I^2R - K\Delta T$

$P = \alpha I\Delta T + I^2R$; best current $\alpha T_c/R$
:::

:::formula Vortex tube balance
$T_\text{in} = yT_c + (1 - y)T_h$
:::

## Answer skeletons

:::skeleton Thermoelectric cooler (5 marks)
1. Seebeck and Peltier effects defined (1)
2. Sketch: n and p legs, cold strap, hot plate, battery (1)
3. $Q_c = \alpha IT_c - \frac12 I^2R - K\Delta T$ (1)
4. $P$ and COP (1)
5. Uses and limits (1)
:::

:::skeleton Vortex tube (5 marks)
1. Labelled sketch: nozzle, diaphragm, hot tube, valve (2)
2. Working: outer swirl hot, reversed core cold (1)
3. Valve sets cold fraction (1)
4. Two advantages and one limit (1)
:::

:::skeleton Steam-jet system (5 marks)
1. Sketch: boiler steam, nozzle, ejector, flash chamber, condenser (2)
2. Water boils at low pressure; flashing chills the rest (1)
3. Ejector removes vapour, keeps vacuum (1)
4. Uses and limits (1)
:::

## Quick 1-mark facts (MCQ, A–R)

- One TR melts about 910 kg of ice a day.
- A desert cooler works poorly in humid weather.
- Dry ice leaves no liquid behind as it cools.
- Hydrogen and helium warm on throttling at room temperature.
- An expander cools an ideal gas; a throttle does not.
- Steam-jet systems use water as the refrigerant.
- Reversing the current swaps the hot and cold sides of a Peltier cooler.
- Peltier cooling peaks at current $\alpha T_c/R$.
- A vortex tube has no moving parts but a low COP.
- Adiabatic demagnetisation reaches temperatures below 1 K.
- Vapour compression dominates because boiling and condensing are nearly isothermal.

## Mark-losing traps

:::tip Throttling an ideal gas
Constant enthalpy means constant temperature for an ideal gas: no cooling.
:::

:::tip Half the Joule heat
Only $\frac12 I^2R$ reaches the cold side, but all of $I^2R$ counts in the power.
:::

:::tip Wet-bulb, not dew point
An evaporative cooler approaches the wet-bulb temperature, never the dew point.
:::

:::tip Kelvin in Peltier terms
Use $T_c$ in kelvin in $\alpha IT_c$; °C gives nonsense.
:::

# Ch 1 · Psychrometrics — must know

## Most-repeated board questions

No board sets this book. The problems this chapter teaches you to solve:

1. Find humidity ratio, RH, degree of saturation, dew point, enthalpy and specific volume from two properties.
2. Find the humidity from a dry-bulb and wet-bulb reading with the adiabatic saturation balance.
3. Correct the pressure, humidity and air mass for a site above sea level.
4. Mix two air streams and find the mixed state.
5. Find a cooling coil's load, condensate, SHR, ADP and bypass factor.
6. Judge an evaporative cooler, a reheat duty or a condensation risk from dew points.

## Must-know lines and definitions

- **Dalton's law for moist air:** total pressure = dry-air partial pressure + vapour partial pressure.
- **Basis of psychrometric balances:** per kg of dry air, the mass that never changes.
- **Saturation pressure of water:** depends on temperature alone.
- **Saturation pressure doubling rule:** roughly doubles every 11 K near room temperature.
- **Humidity ratio definition:** kg of water vapour per kg of dry air.
- **Number 0.622 in the W formula:** molar mass of water over that of air, 18.02/28.97.
- **Relative humidity definition:** vapour pressure over saturation pressure at the same dry bulb.
- **Degree of saturation definition:** humidity ratio over saturated humidity ratio at the same temperature.
- **Dew point definition:** temperature at which the air's vapour pressure equals saturation pressure.
- **Dew point under sensible cooling:** stays constant as long as no water is removed.
- **Enthalpy reference for moist air:** dry air and liquid water both zero at 0 °C.
- **Latent part of moist-air enthalpy:** the 2501 W term, kJ/kg dry air.
- **Adiabatic saturation temperature:** where air cooled only by evaporating water into itself ends saturated.
- **Wet-bulb thermometer reading:** close to adiabatic saturation temperature because air–water Lewis number ≈ 1.
- **Temperature order for unsaturated air:** dry bulb > wet bulb > dew point.
- **A psychrometric chart's pressure:** drawn for one pressure, usually 101.325 kPa.
- **Mixed state on the chart:** on the straight line between the two inlets, nearer the bigger flow.
- **Apparatus dew point (ADP):** where the coil process line meets the saturation curve.
- **Coil bypass factor:** share of air that behaves as if it missed the coil surface.
- **Sensible heat ratio (SHR):** sensible load over total load.
- **Evaporative cooling path:** along the inlet air's wet-bulb line.

## Key formulas

:::formula Humidity ratio from vapour pressure
$W = 0.622\,\dfrac{p_w}{p - p_w}$

kg/kg; $p$ is the site's barometric pressure.
:::

:::formula Moist-air enthalpy
$h = 1.005\,t + W\,(2501 + 1.82\,t)$

kJ/kg dry air, $W$ in kg/kg.
:::

:::formula Specific volume of moist air
$v = 0.287\,(t+273.15)\,\dfrac{1 + 1.608W}{p}$

m³/kg dry air, $p$ in kPa.
:::

:::formula Saturation pressure, Magnus fit
$p_{ws} \approx 0.61094\,e^{17.625t/(t+243.04)}$

kPa, 0–50 °C.
:::

:::formula Adiabatic saturation balance
$W_1 = \dfrac{1.005(t_2-t_1) + W_{s2}h_{fg2}}{h_{g1} - h_{f2}}$
:::

:::formula Cooling-coil load
$\dot Q = \dot m_a(h_1 - h_2)$

Condensate $= \dot m_a (W_1 - W_2)$.
:::

:::formula Coil bypass factor
$BF = \dfrac{t_2 - t_{ADP}}{t_1 - t_{ADP}}$
:::

## Answer skeletons

:::skeleton Any state from two properties
1. Pressure: 101.325 kPa or the site's.
2. $p_{ws}(t)$, then $p_w$ from RH, dew point or the wet-bulb balance.
3. $W = 0.622\,p_w/(p - p_w)$.
4. $h$, $v$, dew point from $W$.
5. Check: dry bulb > wet bulb > dew point.
:::

:::skeleton Cooling coil from inlet and outlet states
1. Dry-air mass flow from volume and $v$.
2. $W$ and $h$ at inlet and outlet.
3. Load $\dot m_a \Delta h$; condensate $\dot m_a \Delta W$.
4. Sensible part, SHR.
5. ADP on the saturation curve; bypass factor.
:::

## Quick 1-mark facts (MCQ, A–R)

- 24 °C, 50 % at sea level: 9.3 g/kg, dew point 12.9 °C.
- 35 °C, 50 % at sea level: 17.8 g/kg, 80.8 kJ/kg, wet bulb 26.1 °C.
- Standard pressure at 1600 m: about 83.5 kPa.
- Humid specific heat of air: about 1.02–1.03 kJ/kg K.
- Each g/kg of water removed: about 2.5 kJ/kg of latent load.
- Steam humidifying: almost vertical on the chart.

## Mark-losing traps

:::tip RH is not an amount of water
Warming air lowers RH with no water removed; carry $W$ or the dew point.
:::

:::tip Grams versus kilograms
Put $W$ in kg/kg in the enthalpy formula, never g/kg.
:::

:::tip 1.2 kg/m³ for hot air
Use $v$: hot, humid or high air is lighter, often by 10–20 %.
:::

:::tip Sea-level chart at altitude
A chart is for one pressure; at height use the equations.
:::

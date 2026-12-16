# Ch 1 · Psychrometrics — key equations

## Moist air and humidity

:::formula Dalton's law for moist air
$p = p_a + p_w$
:::

:::formula Standard pressure at height z
$p = 101.325\left(1 - \dfrac{0.0065\,z}{288.15}\right)^{5.256}$

$z$ in m, $p$ in kPa.
:::

:::formula Saturation pressure (Magnus fit)
$p_{ws} \approx 0.61094\,\exp\!\left(\dfrac{17.625\,t}{t + 243.04}\right)$

kPa, $t$ in °C, 0–50 °C within 0.3 %.
:::

:::formula Humidity ratio
$W = 0.622\,\dfrac{p_w}{p - p_w}$
:::

:::formula Relative humidity and degree of saturation
$\varphi = \dfrac{p_w}{p_{ws}(t)}$, $\;\mu = \dfrac{W}{W_s}$
:::

## Enthalpy, volume and wet bulb

:::formula Moist-air enthalpy
$h = 1.005\,t + W\,(2501 + 1.82\,t)$

kJ/kg dry air.
:::

:::formula Specific volume
$v = 0.287\,(t + 273.15)\,\dfrac{1 + 1.608\,W}{p}$

m³/kg dry air, $p$ in kPa.
:::

:::formula Adiabatic saturation balance
$W_1 = \dfrac{1.005(t_2 - t_1) + W_{s2}\,h_{fg2}}{h_{g1} - h_{f2}}$
:::

## Processes

:::formula Sensible heat
$\dot Q_s = \dot m_a\,(1.005 + 1.82\,W)\,\Delta t$
:::

:::formula Adiabatic mixing
$W_3 = \dfrac{\dot m_1 W_1 + \dot m_2 W_2}{\dot m_1 + \dot m_2}$, $\;h_3 = \dfrac{\dot m_1 h_1 + \dot m_2 h_2}{\dot m_1 + \dot m_2}$
:::

:::formula Cooling-coil load
$\dot Q = \dot m_a (h_1 - h_2) - \dot m_a (W_1 - W_2) h_f$
:::

:::formula Bypass factor and SHR
$BF = \dfrac{t_2 - t_{ADP}}{t_1 - t_{ADP}}$, $\;SHR = \dfrac{\dot Q_s}{\dot Q}$
:::

:::formula Evaporative pad
$t_2 = t_1 - \varepsilon\,(t_1 - t_{wb})$
:::

| State (101.325 kPa) | W, g/kg | h, kJ/kg | Dew point |
|---|---|---|---|
| 24 °C, 50 % | 9.30 | 47.8 | 12.9 °C |
| 35 °C, 50 % | 17.8 | 80.8 | 23.0 °C |
| 35 °C, dew point 30 °C | 27.2 | 105.0 | 30.0 °C |
| 46 °C DB, 29 °C WB | 18.4 | 93.7 | 23.6 °C |
| 13 °C, 95 % | 8.86 | 35.4 | 12.2 °C |

Our own values, computed with the relations above and checked against CoolProp.

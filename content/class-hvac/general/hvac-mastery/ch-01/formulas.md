# Ch 1 · Units, energy and the first law — formulas and key facts

## Units and conversions

:::formula Capacity units
$1\ \text{TR} = 12\,000\ \text{BTU/h} = 3.517\ \text{kW} = 211\ \text{kJ/min}$

$1\ \text{kW} = 3412\ \text{BTU/h}$; $1\ \text{BTU} = 1.055\ \text{kJ}$
:::

:::formula Flow and pressure units
$1\ \text{m}^3/\text{s} = 2119\ \text{cfm}$; $1\ \text{L/s} = 2.119\ \text{cfm}$

$1\ \text{in wg} = 249\ \text{Pa}$; $1\ \text{psi} = 6.895\ \text{kPa}$; $1\ \text{bar} = 100\ \text{kPa}$
:::

:::formula Absolute pressure and temperature
$p_\text{abs} = p_\text{gauge} + p_\text{atm}$

$T(\text{K}) = t(^\circ\text{C}) + 273.15$
:::

## First law

:::formula First law, closed system and cycle
$Q - W = \Delta U$

Cycle: $\oint \delta Q = \oint \delta W$
:::

:::formula Steady-flow energy equation
$\dot Q - \dot W = \dot m\left[\Delta h + \dfrac{\Delta V^2}{2} + g\Delta z\right]$

HVAC form: $\dot Q - \dot W = \dot m\,\Delta h$
:::

| Device | Reduced SFEE |
|---|---|
| Compressor (adiabatic) | $\dot W_\text{in} = \dot m(h_2 - h_1)$ |
| Condenser | $\dot Q_\text{out} = \dot m(h_2 - h_3)$ |
| Expansion valve | $h_4 = h_3$ |
| Evaporator / cooling coil | $\dot Q_\text{in} = \dot m(h_1 - h_4)$ |
| Whole cycle | $\dot Q_\text{cond} = \dot Q_\text{evap} + \dot W_\text{in}$ |

## Ideal gases

:::formula Ideal gas relations
$pv = RT$; $R = c_p - c_v$; $\gamma = c_p/c_v$

Air: $R = 0.287$, $c_p = 1.005$, $c_v = 0.718$ kJ/kg K, $\gamma = 1.4$
:::

:::formula Changes in u and h
$\Delta u = c_v\,\Delta T$; $\Delta h = c_p\,\Delta T$
:::

:::formula Polytropic process
$pV^n = C$; $\dfrac{T_2}{T_1} = \left(\dfrac{V_1}{V_2}\right)^{n-1}$

$W = \dfrac{p_1V_1 - p_2V_2}{n-1}$; $Q = W\,\dfrac{\gamma - n}{\gamma - 1}$
:::

| Process | Work W | Heat Q |
|---|---|---|
| p constant (n = 0) | $p\Delta V$ | $mc_p\Delta T$ |
| T constant (n = 1) | $p_1V_1\ln\frac{V_2}{V_1}$ | $Q = W$ |
| Adiabatic (n = γ) | $\frac{p_1V_1 - p_2V_2}{\gamma - 1}$ | 0 |
| V constant (n = ∞) | 0 | $mc_v\Delta T$ |

# Ch 4 · Heat transfer for HVAC engineers — formulas and key facts

## Conduction and resistance

:::formula Fourier's law, plane wall
$Q = \dfrac{kA(T_1 - T_2)}{L}$
:::

:::formula Thermal resistances
Layer: $R = \dfrac{L}{kA}$; film: $R = \dfrac{1}{hA}$

Cylinder: $R = \dfrac{\ln(r_2/r_1)}{2\pi kL}$

Series: $Q = \Delta T/\sum R$
:::

:::formula Critical radius of insulation
Cylinder $r_c = k/h_o$; sphere $r_c = 2k/h_o$
:::

| Material | k (W/m K, approx.) |
|---|---|
| Copper | 390 |
| Aluminium | 205 |
| Steel | 50 |
| Brick | 0.7 |
| Glass wool | 0.04 |
| PUF | 0.023 |
| Still air | 0.026 |

## Convection

:::formula Newton's law of cooling
$Q = hA(T_s - T_\infty)$
:::

:::formula Dimensionless numbers
$Re = \dfrac{\rho VD}{\mu}$, $Pr = \dfrac{\mu c_p}{k}$

$Nu = \dfrac{hD}{k}$, $Gr = \dfrac{g\beta\Delta T L^3}{\nu^2}$
:::

:::formula Dittus–Boelter
$Nu = 0.023\,Re^{0.8}Pr^{n}$

n = 0.4 heating, 0.3 cooling
:::

| Situation | h (W/m² K, approx.) |
|---|---|
| Air, natural | 2–25 |
| Air, forced | 25–250 |
| Water, forced | 500–10 000 |
| Boiling or condensing | 1 000–10 000 |

## Overall coefficient and radiation

:::formula Overall coefficient, thin wall
$\dfrac{1}{U} = \dfrac{1}{h_o} + R_f + \dfrac{t}{k} + \dfrac{1}{h_i}$
:::

:::formula Stefan–Boltzmann
$Q = \varepsilon\sigma A(T_s^4 - T_\text{sur}^4)$

$h_r \approx 4\varepsilon\sigma T_m^3$
:::

| Trade unit | SI |
|---|---|
| 1 BTU/h ft °F (k) | 1.731 W/m K |
| 1 BTU/h ft² °F (U) | 5.678 W/m² K |
| R-1 | 0.176 m² K/W |

## Heat exchangers

:::formula LMTD
$\Delta T_\text{lm} = \dfrac{\Delta T_1 - \Delta T_2}{\ln(\Delta T_1/\Delta T_2)}$

$Q = UA\,\Delta T_\text{lm}$
:::

:::formula Effectiveness and NTU
$\varepsilon = \dfrac{Q}{C_\text{min}(T_{h,in} - T_{c,in})}$

$NTU = UA/C_\text{min}$
:::

:::formula ε–NTU relations
Phase change: $\varepsilon = 1 - e^{-NTU}$

Counterflow: $\varepsilon = \dfrac{1 - e^{-N(1 - C_r)}}{1 - C_r e^{-N(1 - C_r)}}$
:::

## Fins and transient cooling

:::formula Fin efficiency
$m = \sqrt{2h/kt}$, $\eta_f = \dfrac{\tanh mL}{mL}$

$\eta_o = 1 - \dfrac{A_f}{A}(1 - \eta_f)$
:::

:::formula Lumped cooling
$\dfrac{T - T_\infty}{T_i - T_\infty} = e^{-t/\tau}$, $\tau = \dfrac{\rho cV}{hA}$

Valid for $Bi = hL_c/k < 0.1$
:::

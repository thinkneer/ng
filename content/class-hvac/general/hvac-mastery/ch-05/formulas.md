# Ch 5 · Fluid flow: pressure, Bernoulli and friction — formulas and key facts

## Properties and continuity

:::formula Density of air
$\rho = \dfrac{p}{RT}$, $R = 287$ J/kg K
:::

:::formula Continuity
$\dot m = \rho AV$; incompressible $Q = A_1V_1 = A_2V_2$
:::

| Fluid | ρ (kg/m³) | ν (m²/s, approx.) |
|---|---|---|
| Air, 20 °C | 1.2 | $1.5 \times 10^{-5}$ |
| Water, 20 °C | 998 | $1.0 \times 10^{-6}$ |
| Water, 7 °C | 1000 | $1.4 \times 10^{-6}$ |

## Pressure and energy

:::formula Hydrostatic pressure
$\Delta p = \rho_\ell g h$
:::

:::formula Energy equation (heads)
$\dfrac{p_1}{\rho g} + \dfrac{V_1^2}{2g} + z_1 + H_p$

$= \dfrac{p_2}{\rho g} + \dfrac{V_2^2}{2g} + z_2 + h_L$
:::

:::formula Pump and fan power
$P = \dfrac{\rho gQH}{\eta} = \dfrac{Q\,\Delta p_t}{\eta}$
:::

:::formula Three pressures
$p_t = p_s + p_v$, $p_v = \rho V^2/2 \approx 0.6V^2$ Pa
:::

| Trade unit | SI |
|---|---|
| 1 in wg | 249 Pa |
| 1 psi | 6.895 kPa |
| 1 ft of water | 2.99 kPa |
| 1 m³/s | 2119 cfm |
| 1 m/s | 197 fpm |

## Friction

:::formula Reynolds number
$Re = \dfrac{VD}{\nu}$; laminar < 2300, turbulent > 4000
:::

:::formula Darcy–Weisbach
$\Delta p_f = f\,\dfrac{L}{D}\,\dfrac{\rho V^2}{2}$
:::

:::formula Friction factor
Laminar $f = 64/Re$; smooth (Blasius) $f = 0.3164\,Re^{-0.25}$

$f = 0.25\big/\left[\log_{10}\left(\dfrac{\varepsilon/D}{3.7} + \dfrac{5.74}{Re^{0.9}}\right)\right]^2$
:::

| Surface | ε (mm, approx.) |
|---|---|
| Drawn copper | 0.0015 |
| Commercial steel | 0.045 |
| Galvanised duct | 0.09 |

## Ducts, fittings and systems

:::formula Rectangular duct diameters
$D_h = \dfrac{2ab}{a+b}$; $D_e = 1.30\,\dfrac{(ab)^{0.625}}{(a+b)^{0.25}}$
:::

:::formula Fittings
$\Delta p = K\rho V^2/2$; $L_e = KD/f$

Sudden enlargement $K = (1 - A_1/A_2)^2$; exit K = 1
:::

:::formula Static regain and system curve
$\Delta p_s = \eta_R\,\dfrac{\rho}{2}(V_1^2 - V_2^2)$

$\Delta p \propto Q^2$
:::

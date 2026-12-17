# Ch 3 · Fluid Flow — key equations

## Viscosity and friction

:::formula Newton's law of viscosity
$\tau = \mu\,\dfrac{du}{dy}$

$\nu = \mu/\rho$.
:::

:::formula Laminar pipe flow (Hagen–Poiseuille)
$\Delta p = \dfrac{32\,\mu L V}{D^2}$, $\;f = \dfrac{64}{Re}$

Below $Re$ ≈ 2300.
:::

:::formula Colebrook equation
$\dfrac{1}{\sqrt f} = -2\log_{10}\!\left(\dfrac{\varepsilon/D}{3.7} + \dfrac{2.51}{Re\sqrt f}\right)$
:::

:::formula Swamee–Jain friction factor
$f = \dfrac{0.25}{\left[\log_{10}\!\left(\dfrac{\varepsilon/D}{3.7} + \dfrac{5.74}{Re^{0.9}}\right)\right]^2}$
:::

:::formula Viscous sublayer thickness
$\delta \approx \dfrac{5\nu}{u^*}$, $\;u^* = V\sqrt{f/8}$
:::

## Local losses, valves and meters

:::formula Sudden expansion (Borda–Carnot)
$\Delta p = \dfrac{\rho(V_1 - V_2)^2}{2}$, $\;K_1 = \left(1 - \dfrac{A_1}{A_2}\right)^2$
:::

:::formula Equivalent length of a fitting
$L_e = \dfrac{K D}{f}$
:::

:::formula Valve flow coefficient
$Q = K_v\sqrt{\Delta p/1\ \text{bar}}$

$Q$ in m³/h; $K \approx 1.6\times10^9 D^4/K_v^2$, $D$ in m.
:::

:::formula Differential-pressure meter
$Q = C A_t\sqrt{\dfrac{2\Delta p}{\rho(1 - \beta^4)}}$

Venturi $C$ ≈ 0.98, orifice ≈ 0.61.
:::

## Networks, surges and suction

:::formula Resistances in a network
$\Delta p = RQ^2$

Series: $R = \sum R_i$. Parallel: $1/\sqrt R = \sum 1/\sqrt{R_i}$.
:::

:::formula Joukowsky water hammer
$\Delta p = \rho a \Delta V$

$a = \dfrac{\sqrt{K/\rho}}{\sqrt{1 + KD/(Ee)}}$; full rise if closure $< 2L/a$.
:::

:::formula NPSH available
$NPSH_a = \dfrac{p_s - p_v}{\rho g} + z_s - h_{f,s}$
:::

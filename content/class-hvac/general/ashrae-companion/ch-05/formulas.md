# Ch 5 · Two-Phase Flow — key equations

## Describing the mixture

:::formula Quality and mass flux
$x = \dfrac{\dot m_g}{\dot m}$, $\;G = \dfrac{\dot m}{A}$
:::

:::formula Void fraction
$\alpha = \dfrac{1}{1 + \dfrac{1-x}{x}\dfrac{\rho_g}{\rho_l}S}$; homogeneous $S = 1$, Zivi $S = (\rho_l/\rho_g)^{1/3}$
:::

:::formula Homogeneous density
$\dfrac{1}{\bar\rho} = \dfrac{x}{\rho_g} + \dfrac{1-x}{\rho_l}$
:::

## Boiling

:::formula Nucleation superheat
$\Delta T \approx \dfrac{2\sigma T_\text{sat}}{\rho_g h_{fg} r}$
:::

:::formula Cooper
$h = 55\,p_r^{0.12}(-\log_{10}p_r)^{-0.55}M^{-0.5}q''^{0.67}$
:::

:::formula Zuber critical heat flux
$q''_\text{max} = C\,h_{fg}\rho_g^{1/2}[\sigma g(\rho_l - \rho_g)]^{1/4}$, $C$ = 0.131 (or 0.149)
:::

:::formula Chen convective part
$h_l = 0.023Re_l^{0.8}Pr_l^{0.4}k_l/D$, $\;Re_l = G(1-x)D/\mu_l$

$X_{tt} = \left(\dfrac{1-x}{x}\right)^{0.9}\left(\dfrac{\rho_g}{\rho_l}\right)^{0.5}\left(\dfrac{\mu_l}{\mu_g}\right)^{0.1}$

$F = 2.35(1/X_{tt} + 0.213)^{0.736}$
:::

## Condensation

:::formula Nusselt, vertical plate and horizontal tube
$\bar h = 0.943\left[\dfrac{\rho_l(\rho_l-\rho_g)g h'_{fg}k_l^3}{\mu_l L\Delta T}\right]^{1/4}$; tube: 0.728 and $D$

$h'_{fg} = h_{fg} + 0.68c_{p,l}\Delta T$
:::

:::formula Tube bank (Kern)
$\bar h_N = h_1 N^{-1/6}$
:::

:::formula Air in a condenser (Dalton)
$p = p_\text{sat}(T_\text{liquid}) + p_\text{air}$
:::

## Pressure drop

:::formula Lockhart–Martinelli
$\left(\dfrac{dp}{dz}\right)_{tp} = \phi_l^2\left(\dfrac{dp}{dz}\right)_l$, $\;\phi_l^2 = 1 + \dfrac{C}{X} + \dfrac{1}{X^2}$, $C$ = 20 (turbulent–turbulent)
:::

:::formula Acceleration
$\Delta p_a = G^2\left[\dfrac{1}{\bar\rho}\right]_\text{in}^\text{out}$
:::

:::formula Clausius–Clapeyron
$\dfrac{dT_\text{sat}}{dp} = \dfrac{T_\text{sat}(v_g - v_l)}{h_{fg}}$
:::

:::formula Wallis flooding number
$j_g^* = j_g\sqrt{\dfrac{\rho_g}{gD(\rho_l - \rho_g)}}$; keep above about 1 in a riser
:::

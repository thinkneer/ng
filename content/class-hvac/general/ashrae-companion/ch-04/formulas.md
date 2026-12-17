# Ch 4 · Heat Transfer — key equations

## Conduction

:::formula Fourier's law
$q'' = -k\,\dfrac{dT}{dx}$
:::

:::formula Heat equation and diffusivity
$\dfrac{\partial T}{\partial t} = \alpha\,\dfrac{\partial^2 T}{\partial x^2}$, $\;\alpha = \dfrac{k}{\rho c}$
:::

:::formula Series layers
$R = R_{si} + \sum \dfrac{L_i}{k_i} + R_{se}$, $\;U = 1/R$
:::

:::formula Parallel paths
$\bar U = \sum f_j U_j$
:::

:::formula Cylinder, per metre
$R_\text{ins} = \dfrac{\ln(r_2/r_1)}{2\pi k}$, $\;R_o = \dfrac{1}{h\,2\pi r_2}$
:::

:::formula Surface temperature between two resistances
$T_s = T_a - (T_a - T_w)\dfrac{R_o}{R_\text{ins} + R_o}$
:::

## Convection

:::formula Nusselt number
$Nu = \dfrac{hL}{k}$
:::

:::formula Gnielinski
$Nu = \dfrac{(f/8)(Re - 1000)Pr}{1 + 12.7\sqrt{f/8}\,(Pr^{2/3} - 1)}$

$f = (0.790\ln Re - 1.64)^{-2}$
:::

:::formula Rayleigh number
$Ra = \dfrac{g\beta\,\Delta T\,L^3}{\nu\alpha}$
:::

:::formula Outdoor surface in wind (McAdams fit)
$h \approx 5.7 + 3.8V$ (W/m²K, $V$ in m/s)
:::

## Radiation

:::formula Stefan–Boltzmann
$q'' = \varepsilon\sigma(T_s^4 - T_\text{surr}^4)$, $\;\sigma = 5.67\times10^{-8}$ W/m²K⁴
:::

:::formula Linearised radiation
$h_r \approx 4\varepsilon\sigma\bar T^3$
:::

:::formula Wien's law
$\lambda_\text{max}T \approx 2898$ µm K
:::

:::formula Clear-sky emissivity (Berdahl–Martin)
$\varepsilon_\text{sky} = 0.711 + 0.56\,\dfrac{T_d}{100} + 0.73\left(\dfrac{T_d}{100}\right)^2$

$T_\text{sky} = \varepsilon_\text{sky}^{1/4}\,T_a$; $T_d$ dew point in °C, $T_a$ in K.
:::

## Heat exchangers

:::formula Effectiveness and NTU
$\varepsilon = \dfrac{\dot Q}{C_\text{min}(T_{h,in} - T_{c,in})}$, $\;NTU = \dfrac{UA}{C_\text{min}}$
:::

:::formula Counterflow effectiveness
$\varepsilon = \dfrac{1 - e^{-NTU(1 - C_r)}}{1 - C_r e^{-NTU(1 - C_r)}}$
:::

:::formula Balanced counterflow
$NTU = \dfrac{\Delta T}{\text{approach}}$, $\;A = \dfrac{\dot Q}{U\cdot\text{approach}}$
:::

:::formula Overall surface efficiency
$\eta_o = 1 - \dfrac{A_f}{A}(1 - \eta_f)$
:::

## Transients

:::formula Biot number
$Bi = \dfrac{hL}{k}$; lumped if below 0.1
:::

:::formula Daily heat wave
$\delta = \sqrt{\alpha P/\pi}$, amplitude $e^{-x/\delta}$, lag $\dfrac{x}{\delta}\dfrac{P}{2\pi}$
:::

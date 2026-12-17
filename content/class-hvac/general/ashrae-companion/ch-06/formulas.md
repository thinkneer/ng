# Ch 6 · Mass Transfer — key equations

## Diffusion

:::formula Fick's law
$N = -cD\dfrac{dx_v}{dz}$, $\;c = \dfrac{p}{R_uT}$
:::

:::formula Water vapour in air (Bolz–Tuve)
$D = 1.87\times10^{-10}\,\dfrac{T^{2.072}}{p}$ m²/s, $T$ in K, $p$ in atm
:::

:::formula Stefan's law
$N = \dfrac{cD}{L}\ln\dfrac{1 - x_L}{1 - x_0}$
:::

## Convection and the analogy

:::formula Convective mass transfer
$\dot m'' = h_m(\rho_{v,s} - \rho_{v,\infty}) \approx \rho h_m(W_s - W_\infty)$
:::

:::formula Dimensionless groups
$Sc = \dfrac{\nu}{D}$, $\;Sh = \dfrac{h_mL}{D}$, $\;Le = \dfrac{\alpha}{D} = \dfrac{Sc}{Pr}$
:::

:::formula Chilton–Colburn analogy
$\dfrac{h}{h_m} = \rho c_p\,Le^{2/3}$
:::

## Wet surfaces

:::formula Enthalpy potential (Lewis relation)
$q'' = \dfrac{h}{c_{p,m}}(h_a - h_s)$, $\;c_{p,m} \approx 1.006 + 1.86W$
:::

:::formula Evaporative pad
$\varepsilon = 1 - e^{-NTU}$, $\;NTU = \dfrac{h\,a\,d}{\rho V c_p}$
:::

:::formula Wet coil
$\dfrac{h_{a,\text{out}} - h_s}{h_{a,\text{in}} - h_s} = e^{-NTU_\text{wet}}$
:::

## Cooling towers

:::formula Merkel equation
$\dfrac{KaV}{L} = \displaystyle\int_{T_\text{out}}^{T_\text{in}}\frac{c_{p,w}\,dT}{h_s(T) - h_a}$

$h_a = h_{a,\text{in}} + \dfrac{L}{G}c_{p,w}(T - T_\text{out})$
:::

:::formula Tower water balance
$E \approx \dfrac{\dot Q_\text{rej}}{h_{fg}}$, $\;B = \dfrac{E}{C-1}$, $\;M = E\dfrac{C}{C-1}$
:::

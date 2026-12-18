# Ch 7 · Fundamentals of Control — key equations

## The process

:::formula FOPDT step response
$y(t) = y_0 + K\Delta u\left(1 - e^{-(t-\theta)/\tau}\right)$, $\;t > \theta$
:::

:::formula Two-position cycling
$N = \dfrac{Q(Q_c - Q)}{Q_c C\Delta T}$, $\;N_\text{max} = \dfrac{Q_c}{4C\Delta T}$
:::

## Controllers and tuning

:::formula Proportional band
$K_c = \dfrac{100\ \%}{PB}$
:::

:::formula Proportional offset
$e_\text{ss} = \dfrac{d}{1 + K_c|K|}$
:::

:::formula PI control law
$u = K_c\left(e + \dfrac{1}{\tau_I}\displaystyle\int e\,dt\right)$
:::

:::formula SIMC PI tuning
$K_c = \dfrac{1}{|K|}\cdot\dfrac{\tau}{\tau_c + \theta}$, $\;\tau_I = \min[\tau,\ 4(\tau_c + \theta)]$
:::

:::formula Ziegler–Nichols reaction-curve PI
$K_c = \dfrac{0.9\tau}{|K|\theta}$, $\;\tau_I = 3.33\theta$
:::

:::formula Scan time as dead time
$\theta_\text{eff} \approx \theta + T_s/2$
:::

## Valves

:::formula Valve sizing
$Q = K_v\sqrt{\dfrac{\Delta p}{100\ \text{kPa}}}$, $\;C_v \approx 1.16K_v$
:::

:::formula Equal-percentage characteristic
$f = R^{x-1}$
:::

:::formula Valve authority
$N = \dfrac{\Delta p_\text{v}}{\Delta p_\text{v} + \Delta p_\text{rest}}$
:::

:::formula Installed characteristic
$\dfrac{q}{q_{100}} = \dfrac{f}{\sqrt{N + (1-N)f^2}}$
:::

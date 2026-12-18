# Ch 7 · Fundamentals of Control — must know

## Most-repeated board questions

No board sets this book. The problems this chapter teaches you to solve:

1. Read the gain, dead time and time constant of a loop from one bump test.
2. Find how often an on/off unit cycles and what differential keeps it within its starts per hour.
3. Find the offset of a proportional loop and see why integral action is needed.
4. Tune a PI loop by SIMC or Ziegler–Nichols, and allow for windup and scan time.
5. Size a control valve by Kv, check its authority and judge the valve and coil together.
6. Lay out a cascade and trace how a bad valve lowers a building's chilled-water ΔT.

## Must-know lines and definitions

- **Controlled variable:** what the sensor measures, such as supply-air temperature.
- **Manipulated variable:** what the controller moves, such as valve position.
- **Closed loop control:** measurement fed back so disturbances are corrected.
- **Process gain K:** final output change divided by input change, with its sign.
- **Process dead time θ:** delay before the output starts to move.
- **Process time constant τ:** time from first movement to 63 % of the change.
- **Ratio θ over τ:** the larger it is, the harder the loop.
- **Two-position cycling peak:** fastest at half load, rate Qc over 4CΔT.
- **Proportional band:** error span that drives the output through 100 %.
- **Proportional offset:** disturbance divided by one plus the loop gain.
- **Integral action effect:** removes offset by acting until the error is zero.
- **Derivative action in HVAC:** rarely used; it amplifies sensor noise.
- **Direct-acting controller:** output rises as the measurement rises above setpoint.
- **SIMC default choice:** closed-loop time constant equal to the dead time.
- **Ziegler–Nichols PI gain:** 1.8 times the SIMC gain; rings on HVAC loops.
- **Integral windup:** integral grows while the output is saturated, causing overshoot.
- **Digital scan time cost:** adds about half the scan period to the dead time.
- **Valve flow coefficient Kv:** m³/h of water at a 1 bar drop.
- **Valve authority N:** open-valve drop over valve plus branch drop; aim near 0.5.
- **Equal-percentage valve use:** cancels a coil's concave curve, giving near-linear cooling.
- **Cascade control rule:** tune the inner loop first; keep it 3–5 times faster.
- **Trim and respond reset:** zone requests push a plant setpoint; no requests trim it.
- **BACnet object model:** each point is an object such as analogue input.
- **Stuck-open coil valve:** much more water for little more cooling; low ΔT.

## Key formulas

:::formula FOPDT step response
$y = y_0 + K\Delta u\left(1 - e^{-(t-\theta)/\tau}\right)$
:::

:::formula Two-position cycling peak
$N_\text{max} = \dfrac{Q_c}{4C\Delta T}$
:::

:::formula Proportional offset
$e_\text{ss} = \dfrac{d}{1 + K_c|K|}$
:::

:::formula SIMC PI gain
$K_c = \dfrac{1}{|K|}\cdot\dfrac{\tau}{\tau_c + \theta}$
:::

:::formula Valve sizing
$Q = K_v\sqrt{\Delta p/100\ \text{kPa}}$
:::

:::formula Installed characteristic
$\dfrac{q}{q_{100}} = \dfrac{f}{\sqrt{N + (1-N)f^2}}$
:::

## Answer skeletons

:::skeleton Bump test to PI settings
1. Manual, step 10–20 %, log the response.
2. $K$ from the final change, θ from the delay, τ from the 63 % point.
3. SIMC: $\tau_c = \theta$, $K_c$ and $\tau_I = \min(\tau, 8\theta)$.
4. Set direct or reverse action from the sign of $K$.
:::

:::skeleton Valve selection
1. Flow from load and ΔT.
2. $K_v$ for a valve drop about equal to the branch drop.
3. Pick a standard size; recompute its drop and $N$.
4. Equal percentage on coils; check the installed curve.
:::

## Quick 1-mark facts (MCQ, A–R)

- AHU bump test: K −0.09 K/%, θ 25 s, τ 120 s.
- 7 kW split, C 500 kJ/K, 1 K band: 12.6 starts an hour at half load.
- P loop with loop gain 1.8 and 3 K disturbance: 1.07 K offset.
- SIMC on the AHU loop: 26.7 %/K, τI 120 s, 4 % overshoot.
- Ziegler–Nichols on the same loop: 48 %/K, 53 % overshoot.
- 300 kW coil at 6 K: 43 m³/h, Kv 63, authority 0.57.
- Coil at 1.5 times design flow: 4 % more cooling, ΔT 6 → 4.2 K.

## Mark-losing traps

:::tip Dead time in τ
Subtract the dead time before reading the 63 % point.
:::

:::tip Controller action
A cooling valve on a negative-gain process needs direct action.
:::

:::tip Valve sizing units
Put Δp in bar (kPa over 100) inside the square root.
:::

:::tip Anti-windup
Every DDC PI loop that can saturate needs it.
:::

:::tip Cascade order
Tune and prove the inner loop before the outer loop.
:::

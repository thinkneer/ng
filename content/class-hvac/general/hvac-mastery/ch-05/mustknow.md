# Ch 5 · Fluid flow: pressure, Bernoulli and friction — must know

## Most-repeated board questions

No board sets this paper: stars are our estimate of how often the idea turns up in engineering exams and on the job. ★★★ almost always · ★★ often · ★ sometimes. Marks in square brackets.

1. ★★★ Energy equation for a pump or fan: head, pressure and shaft power. [3–5]
2. ★★★ Darcy–Weisbach friction loss in a duct or pipe; Re and friction factor. [3–5]
3. ★★★ Static, velocity and total pressure; velocity from a pitot reading. [2–3]
4. ★★ Equivalent diameter of a rectangular duct; derive the equal-friction form. [3–5]
5. ★★ Fitting losses: K, equivalent length, sudden enlargement, static regain. [2–3]
6. ★★ System curve $\Delta p \propto Q^2$ and fan power at a new airflow. [2–3]

## Must-know lines and definitions

- **Incompressible flow:** density constant; true for HVAC air and water flows.
- **Dynamic viscosity:** resistance of a fluid to shearing; Pa s.
- **Kinematic viscosity:** dynamic viscosity divided by density; m²/s.
- **Continuity equation:** steady flow, mass flow equal at every section; $Q = AV$.
- **Standard air density:** 1.2 kg/m³ at sea level and about 20 °C.
- **Manometer principle:** level difference h gives $\Delta p = \rho_\ell g h$.
- **One inch water gauge:** 249 Pa; one mm water gauge is 9.81 Pa.
- **Bernoulli equation:** pressure, kinetic and potential energy per kg constant without friction.
- **Head loss:** mechanical energy turned into heat by friction, in metres of fluid.
- **Static pressure:** pressure exerted on the duct wall, measured at right angles to flow.
- **Velocity pressure:** $\rho V^2/2$; pressure gained by stopping the air.
- **Total pressure:** static plus velocity pressure; falls along a duct due to losses.
- **Pitot-static tube:** nose reads total, side holes static; difference gives velocity.
- **Static regain:** rise in static pressure when the air slows in a duct.
- **Laminar pipe flow:** Re below about 2300; smooth layers, $f = 64/Re$.
- **Turbulent pipe flow:** Re above about 4000; f depends on Re and roughness.
- **Darcy friction factor:** dimensionless factor in $\Delta p = f(L/D)\rho V^2/2$.
- **Relative roughness:** wall roughness divided by diameter, $\varepsilon/D$.
- **Hydraulic diameter:** $4A/P$; for a rectangle $2ab/(a+b)$.
- **Equivalent round diameter:** round duct with the same airflow and same friction per metre.
- **Fitting loss coefficient:** multiplies velocity pressure to give a fitting's loss.
- **Equivalent length of a fitting:** straight duct with the same loss, $KD/f$.
- **System curve:** pressure needed against flow; a parabola, $\Delta p = kQ^2$.
- **Pump cavitation:** local boiling where suction pressure falls below vapour pressure.

## Key formulas

:::formula Continuity equation
$Q = A_1V_1 = A_2V_2$

Q in m³/s; 1 m³/s ≈ 2119 cfm. Slip: mm² not converted.
:::

:::formula Energy equation with pump and losses
$\dfrac{p_1}{\rho g} + \dfrac{V_1^2}{2g} + z_1 + H_p = \dfrac{p_2}{\rho g} + \dfrac{V_2^2}{2g} + z_2 + h_L$
:::

:::formula Pump or fan shaft power
$P = \dfrac{\rho g Q H}{\eta} = \dfrac{Q\,\Delta p_t}{\eta}$
:::

:::formula Velocity pressure
$p_v = \dfrac{\rho V^2}{2} \approx 0.6V^2$ Pa

$V = \sqrt{2p_v/\rho}$; trade: $V = 4005\sqrt{p_v}$ fpm, $p_v$ in in wg.
:::

:::formula Darcy–Weisbach equation
$\Delta p_f = f\,\dfrac{L}{D}\,\dfrac{\rho V^2}{2}$

Darcy f; laminar $f = 64/Re$.
:::

:::formula Equivalent diameter of a rectangular duct
$D_e = 1.30\,\dfrac{(ab)^{0.625}}{(a+b)^{0.25}}$

Same airflow and friction; $D_h = 2ab/(a+b)$ for Re.
:::

:::formula Sudden enlargement loss
$\Delta p = \left(1 - \dfrac{A_1}{A_2}\right)^2\dfrac{\rho V_1^2}{2}$
:::

:::formula System curve scaling
$\dfrac{\Delta p_2}{\Delta p_1} = \left(\dfrac{Q_2}{Q_1}\right)^2$
:::

## Answer skeletons

:::skeleton Pump head and power (4 marks)
1. Write the energy equation between suction and delivery (1)
2. Static, velocity, elevation and loss terms in metres (1)
3. $H_p$ boxed in m (1)
4. $P = \rho gQH_p/\eta$ in kW (1)
:::

:::skeleton Duct friction loss (3 marks)
1. $V = Q/A$ and $D_h$ or D; $Re = VD/\nu$ (1)
2. f from Re and $\varepsilon/D$ (or given) (1)
3. $\Delta p = f(L/D)\rho V^2/2$ boxed in Pa and Pa/m (1)
:::

:::skeleton Equal-friction equivalent diameter (5 marks)
1. Darcy with $D_h = 4A/P$ and $V = Q/A$ (1)
2. Same Q, f, $\Delta p/L$ → $A^3/P$ equal (1)
3. Round: $\pi^2D^5/64$ (1)
4. Rectangle: $(ab)^3/2(a+b)$ (1)
5. Equate: $D = 1.265[(ab)^3/(a+b)]^{1/5}$ (1)
:::

## Quick 1-mark facts (MCQ, A–R)

- Velocity in a duct rises as its area falls, at constant airflow.
- Pitot nose hole faces upstream and reads total pressure.
- Velocity pressure of standard air at 10 m/s is 60 Pa.
- Total pressure always falls in the direction of flow without a fan.
- Static pressure can rise in the direction of flow (static regain).
- Doubling the velocity quadruples the friction loss in turbulent flow.
- Halving the duct diameter at the same airflow multiplies friction about 32 times.
- Laminar friction factor is independent of wall roughness.
- Darcy friction factor is four times the Fanning factor.
- Free discharge into a room loses one velocity pressure.
- Turning vanes cut a square elbow's loss to about a fifth.
- 20 % more airflow needs 44 % more pressure from the fan.

## Mark-losing traps

:::tip Darcy or Fanning
$f_D = 4f_F$. Check the chart's factor before using it.
:::

:::tip Area ratio in an enlargement
$A_1/A_2 = (D_1/D_2)^2$; never put the diameter ratio straight in.
:::

:::tip Averaging pitot readings
Average the square roots of velocity pressure, not the pressures.
:::

:::tip Hydraulic or equivalent diameter
$D_h$ for Re and Darcy; $D_e$ for a round-duct friction chart.
:::

:::tip Head of which fluid
A head is in metres of the flowing fluid; convert manometer water heads for air.
:::

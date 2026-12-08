# Ch 4 · Heat transfer for HVAC engineers — must know

## Most-repeated board questions

No board sets this paper: stars are our estimate of how often the idea turns up in engineering exams and on the job. ★★★ almost always · ★★ often · ★ sometimes. Marks in square brackets.

1. ★★★ Composite wall or insulated pipe: resistances in series, heat flow, interface temperature. [3–5]
2. ★★★ LMTD of a condenser or evaporator; area from $Q = UA\Delta T_\text{lm}$; derive the LMTD. [3–5]
3. ★★★ Overall U with fouling; which resistance controls. [2–3]
4. ★★ Critical radius of insulation: derive $r_c = k/h$ and explain. [3–5]
5. ★★ Dittus–Boelter: Re, Nu and h for water in a tube. [3]
6. ★★ ε–NTU for a coil with phase change; fin efficiency; radiation exchange. [2–4]

## Must-know lines and definitions

- **Fourier's law:** conduction heat flow is proportional to area and temperature gradient.
- **Thermal conductivity:** heat flow per metre thickness per kelvin per m²; W/m K.
- **Thermal resistance of a layer:** $L/kA$ in K/W; a surface film is $1/hA$.
- **Resistances in series:** add them; the same heat crosses every layer.
- **Largest resistance:** takes the largest share of the temperature drop.
- **Cylindrical wall resistance:** $\ln(r_2/r_1)/2\pi kL$.
- **Critical radius of insulation:** outer radius giving maximum heat flow; $k/h$ for a cylinder.
- **Heat transfer coefficient:** convective heat flow per m² per kelvin; W/m² K.
- **Natural convection:** fluid moved by buoyancy; governed by Grashof and Prandtl numbers.
- **Forced convection:** fluid moved by a fan or pump; Reynolds and Prandtl numbers.
- **Reynolds number:** inertia over viscous forces, $\rho VD/\mu$; turbulent in tubes above about 10 000.
- **Prandtl number:** momentum over heat diffusivity, $\mu c_p/k$; fluid property only.
- **Nusselt number:** convection over conduction across the layer, $hD/k$.
- **Grashof number:** buoyancy over viscous forces; replaces Re in natural convection.
- **Bulk temperature:** mixing-cup mean of fluid in a tube; used for tube-flow properties.
- **Film temperature:** mean of surface and free-stream temperatures; used for external flow.
- **Overall heat transfer coefficient:** $Q = UA\Delta T$ between two fluids; $1/U$ = sum of resistances.
- **Fouling factor:** extra resistance of deposits on a heat transfer surface; m² K/W.
- **Surface emissivity:** ratio of a surface's emission to a black body's at the same temperature.
- **Log mean temperature difference:** $(\Delta T_1 - \Delta T_2)/\ln(\Delta T_1/\Delta T_2)$ from the two end differences.
- **Heat exchanger effectiveness:** actual heat transfer divided by the maximum possible, $C_\text{min}\Delta T_\text{max}$.
- **Number of transfer units:** $UA/C_\text{min}$; the exchanger's thermal size.
- **Fin efficiency:** actual fin heat flow over that with the whole fin at root temperature.
- **Biot number:** $hL_c/k$; below 0.1 the body cools as one lump.

## Key formulas

:::formula Fourier's law, plane wall
$Q = \dfrac{kA(T_1 - T_2)}{L}$

k in W/m K, L in m. Slip: thickness in mm.
:::

:::formula Composite wall heat flow
$Q = \dfrac{T_o - T_i}{\frac{1}{h_oA} + \sum\frac{L}{kA} + \frac{1}{h_iA}}$
:::

:::formula Radial conduction through a cylinder
$Q = \dfrac{2\pi kL(T_1 - T_2)}{\ln(r_2/r_1)}$

Use radii, natural log.
:::

:::formula Critical radius of insulation
$r_c = \dfrac{k}{h_o}$ (cylinder); $\dfrac{2k}{h_o}$ (sphere)
:::

:::formula Dittus–Boelter correlation
$Nu = 0.023\,Re^{0.8}Pr^{n}$

$n = 0.4$ heating, $0.3$ cooling; $Re > 10\,000$.
:::

:::formula Overall coefficient, thin wall
$\dfrac{1}{U} = \dfrac{1}{h_o} + R_f + \dfrac{t}{k} + \dfrac{1}{h_i}$
:::

:::formula Radiation from a small grey surface
$Q = \varepsilon\sigma A(T_s^4 - T_\text{sur}^4)$

$\sigma = 5.67\times10^{-8}$ W/m² K⁴; T in K.
:::

:::formula Log mean temperature difference
$\Delta T_\text{lm} = \dfrac{\Delta T_1 - \Delta T_2}{\ln(\Delta T_1/\Delta T_2)}$

End differences, hot minus cold.
:::

:::formula Effectiveness with phase change
$\varepsilon = 1 - e^{-NTU}$, $NTU = \dfrac{UA}{C_\text{min}}$

Any flow arrangement when $C_r = 0$.
:::

:::formula Fin efficiency, thin straight fin
$\eta_f = \dfrac{\tanh(mL)}{mL}$, $m = \sqrt{\dfrac{2h}{kt}}$
:::

## Answer skeletons

:::skeleton Composite wall or pipe (3 marks)
1. Draw the resistance chain and write each R (1)
2. Add them; $Q = \Delta T/\sum R$ with units (1)
3. Interface temperature: $T_x = T_o - Q\sum R_\text{up to x}$ (1)
:::

:::skeleton Exchanger area by LMTD (3 marks)
1. End differences $\Delta T_1$, $\Delta T_2$ (hot minus cold at each end) (1)
2. $\Delta T_\text{lm}$ by the log formula (1)
3. $A = Q/(U\Delta T_\text{lm})$, boxed with m² (1)
:::

:::skeleton LMTD derivation (5 marks)
1. $dQ = U\,dA\,\Delta T$; $dQ = -C_h dT_h = C_c dT_c$ (1)
2. $d(\Delta T) = -dQ(1/C_h + 1/C_c)$ (1)
3. Integrate: $\ln(\Delta T_2/\Delta T_1) = -UA(1/C_h + 1/C_c)$ (1)
4. Overall balance: $1/C_h + 1/C_c = (\Delta T_1 - \Delta T_2)/Q$ (1)
5. Result $Q = UA\Delta T_\text{lm}$ (1)
:::

## Quick 1-mark facts (MCQ, A–R)

- Conduction heat flow is inversely proportional to wall thickness.
- Copper conducts about 17 000 times better than PUF insulation.
- Frost conducts poorly; a frosted coil loses capacity.
- Insulating below the critical radius increases heat flow.
- Refrigerant tubes are already larger than the critical radius.
- Air-side h is the smallest in a coil, so fins go on the air side.
- In tube flow, h rises with velocity to the power 0.8.
- Laminar fully developed tube flow: Nu = 3.66 at constant wall temperature.
- Black-body emission rises as the fourth power of absolute temperature.
- Arithmetic mean temperature difference is always larger than the LMTD.
- Counterflow gives the larger LMTD for the same end temperatures.
- With phase change on one side, flow arrangement does not affect ε.
- Lumped analysis is valid when Biot number is below 0.1.

## Mark-losing traps

:::tip Millimetres in Fourier's law
Convert thickness to metres; 100 mm is 0.1 m, not 100.
:::

:::tip Diameter in the log
$\ln(r_2/r_1) = \ln(d_2/d_1)$, but $A_o = 2\pi r_oL$ needs the radius, not the diameter.
:::

:::tip Wrong ΔTs in the LMTD
Use hot minus cold at each end, not one fluid's temperature change.
:::

:::tip Celsius in radiation
$T^4$ must be in kelvin; °C gives nonsense.
:::

:::tip Fins on the wrong side
Fins pay only on the low-h side; on the water side they barely change U.
:::

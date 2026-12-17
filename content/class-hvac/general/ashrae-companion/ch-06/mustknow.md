# Ch 6 · Mass Transfer — must know

## Most-repeated board questions

No board sets this book. The problems this chapter teaches you to solve:

1. Find an evaporation rate through still air (Fick, Stefan) and judge whether a field rate means air movement.
2. Turn a heat-transfer coefficient into a mass-transfer coefficient and find evaporation from a pool or wet surface.
3. Find the total heat flux at a wet surface from the enthalpy potential.
4. Size an evaporative pad from its NTU, or find what it delivers.
5. Find a cooling tower's Merkel number and see how the wet bulb and approach change it.
6. Find a tower's evaporation, blowdown and makeup, and a wet coil's depth for a target humidity ratio.

## Must-know lines and definitions

- **Fick's law of diffusion:** molar flux equals cD times the mole-fraction gradient.
- **Diffusivity of vapour in air:** about 2.5 × 10⁻⁵ m²/s at 25 °C.
- **Stefan flow correction:** stagnant air adds a bulk flow; a few per cent at room temperature.
- **Still drain trap evaporation:** about 0.1 mm a day at 24 °C; fast drying means moving air.
- **Mass transfer coefficient h_m:** flux over vapour-density difference, in m/s.
- **Schmidt number Sc:** kinematic viscosity over mass diffusivity; 0.62 for vapour in air.
- **Sherwood number Sh:** the mass-transfer twin of the Nusselt number.
- **Lewis number of vapour in air:** about 0.88, so Le to the 2/3 is about 0.92.
- **Chilton–Colburn analogy:** h over h_m equals ρ cp Le to the 2/3.
- **Lewis relation consequence:** the wet bulb nearly equals the adiabatic saturation temperature.
- **Enthalpy potential:** at a wet surface total flux is h over cp times the enthalpy difference.
- **Wet fin multiplier:** total over sensible flux; about 3 for humid coastal air.
- **Evaporative pad limit:** effectiveness is one minus e to the minus NTU; never below wet bulb.
- **Cooling tower range:** hot water in minus cold water out.
- **Cooling tower approach:** cold water out minus entering wet bulb.
- **Merkel number KaV/L:** the transfer units a tower's fill must supply.
- **Tower pinch end:** the enthalpy gap is smallest at the cold-water end.
- **Tower evaporation rule:** about 1 % of the flow per 6 K of range.
- **Tower water per megawatt:** about 1.5 m³/h evaporated per 1000 kW rejected.
- **Cycles of concentration:** salts in the basin over salts in the makeup.
- **Wet coil bypass factor:** e to the minus NTU, applied to enthalpy.
- **Fresh-air coil depth:** set by the leaving humidity ratio, not the duty.

## Key formulas

:::formula Stefan's law
$N = \dfrac{cD}{L}\ln\dfrac{1 - x_L}{1 - x_0}$
:::

:::formula Chilton–Colburn analogy
$h_m = \dfrac{h}{\rho c_p\,Le^{2/3}}$
:::

:::formula Enthalpy potential
$q'' = \dfrac{h}{c_{p,m}}(h_a - h_s)$
:::

:::formula Pad effectiveness
$\varepsilon = 1 - e^{-NTU}$
:::

:::formula Merkel number
$\dfrac{KaV}{L} = \displaystyle\int\frac{c_{p,w}\,dT}{h_s - h_a}$
:::

:::formula Tower makeup
$M = \dfrac{\dot Q_\text{rej}}{h_{fg}}\cdot\dfrac{C}{C-1}$
:::

## Answer skeletons

:::skeleton Tower Merkel number
1. Air line: $h_a = h_{a,\text{in}} + (L/G)c_{p,w}(T - T_\text{out})$.
2. Saturated $h_s$ at 0.1, 0.4, 0.6, 0.9 of the range.
3. Gaps $h_s - h_a$; Chebyshev sum times $c_{p,w}\Delta T/4$.
4. Check the cold-end gap: it is the pinch.
:::

:::skeleton Evaporation from a wet surface
1. $h_m = h/(\rho c_p Le^{2/3})$.
2. Surface vapour density: saturated at the water temperature.
3. $\dot m = h_m\Delta\rho_v A$; latent load $= \dot m h_{fg}$.
:::

## Quick 1-mark facts (MCQ, A–R)

- Pool 250 m², 28 °C water, hall 30 °C 55 %: about 44 kg/h, 30 kW.
- Wet fin in 26 °C, 55 % air at 12 °C: total 1.5 times sensible.
- Pad 200 mm, 440 m²/m³, 2 m/s: effectiveness about 0.79.
- Tower 37 → 32 °C at 29 °C wet bulb, L/G 1: NTU 1.01.
- Same tower duty at 30 °C wet bulb: NTU 1.36.
- 10 000 RT district plant: about 62 m³/h evaporated at full load.

## Mark-losing traps

:::tip Relative humidity is not a concentration
Use mole fraction, partial pressure or vapour density.
:::

:::tip Surface vapour density
Take it saturated at the water temperature, not the air's.
:::

:::tip Wet coil bypass factor
On a wet coil apply it to enthalpy, not to dry bulb.
:::

:::tip Blowdown formula
$B = E/(C-1)$, not $E/C$.
:::

:::tip Rejected heat
A tower rejects the cooling load plus the compressor work.
:::

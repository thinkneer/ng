# Ch 4 · Heat Transfer — must know

## Most-repeated board questions

No board sets this book. The problems this chapter teaches you to solve:

1. Find the U-value of a layered wall and the effect of a thermal bridge by parallel paths.
2. Size pipe insulation so the outer surface stays above the dew point, with convection and radiation outside.
3. Find a film coefficient from a correlation (Gnielinski, flat plate, natural convection).
4. Balance a sunlit roof: absorbed sun against sky radiation, convection and conduction.
5. Find the area of a counterflow exchanger from its approach, and the effectiveness from NTU.
6. Judge a transient: Biot number, lumped time constant, damping and lag of a daily wave.

## Must-know lines and definitions

- **Fourier's law of conduction:** heat flux proportional to the temperature gradient, constant k.
- **Thermal diffusivity alpha:** k over ρc; how fast a temperature change spreads.
- **Resistances in series:** add them; U is one over the total.
- **Parallel heat paths:** add the U-values weighted by area, not the R-values.
- **Thermal bridge effect:** a small uninsulated area can raise wall heat gain by tens of percent.
- **Insulated pipe resistance:** ln(r2/r1) over 2πk per metre of pipe.
- **Pipe surface condensation rule:** keep the outer surface above the air's dew point, with a margin.
- **Bright cladding on cold pipes:** low emissivity halves the outer film, so the surface runs colder.
- **Linearised radiation coefficient:** about 4εσT³, near 5.8 W/m²K for ε 0.9 at 300 K.
- **Nusselt number meaning:** hL/k; the length compared with the boundary-layer thickness.
- **Gnielinski correlation range:** turbulent tubes from Re about 3000; uses the friction factor.
- **Dittus–Boelter near transition:** overpredicts h, by about 38 % at Re 3000.
- **Rayleigh number role:** sets natural-convection regime, as Reynolds does for forced flow.
- **Natural convection in air:** only about 2–5 W/m²K.
- **Wien's displacement law:** peak wavelength times temperature ≈ 2898 µm K.
- **Solar absorptivity versus emissivity:** colour sets absorbed sunlight; almost all paints emit at about 0.9.
- **View factor reciprocity:** A1F12 = A2F21.
- **Sky temperature:** effective black-body temperature of the sky, below air, set by humidity.
- **Balanced counterflow exchanger:** approach constant along its length; NTU = ΔT over approach.
- **Cost of a closer approach:** halving the approach doubles the exchanger area.
- **Overall surface efficiency:** 1 − (fin area fraction)(1 − fin efficiency).
- **Biot number test:** below 0.1 the body has one temperature.
- **Daily penetration depth:** √(αP/π), about 140 mm in dense concrete.

## Key formulas

:::formula Parallel-path U-value
$\bar U = \sum f_j U_j$
:::

:::formula Insulated pipe resistance
$R_\text{ins} = \dfrac{\ln(r_2/r_1)}{2\pi k}$
:::

:::formula Gnielinski correlation
$Nu = \dfrac{(f/8)(Re - 1000)Pr}{1 + 12.7\sqrt{f/8}\,(Pr^{2/3} - 1)}$
:::

:::formula Linearised radiation coefficient
$h_r \approx 4\varepsilon\sigma\bar T^3$
:::

:::formula Balanced counterflow area
$A = \dfrac{\dot Q}{U\cdot\text{approach}}$
:::

:::formula Daily penetration depth
$\delta = \sqrt{\dfrac{\alpha P}{\pi}}$
:::

## Answer skeletons

:::skeleton Insulation against condensation
1. Air dew point from dry bulb and RH (Ch 1); target $T_s$ = dew point + 1 K or more.
2. $R_\text{ins} = \ln(r_2/r_1)/2\pi k$.
3. Outside: $h_c$ (natural convection) + $h_r$ ($4\varepsilon\sigma T^3$); $R_o = 1/(h\,2\pi r_2)$.
4. $T_s = T_a - (T_a - T_w)R_o/(R_\text{ins} + R_o)$; raise thickness until it clears.
5. Check heat gain per metre and the cladding emissivity.
:::

:::skeleton Sunlit roof balance
1. Absorbed: $\alpha G$.
2. Losses: $\varepsilon\sigma(T_s^4 - T_\text{sky}^4)$, $h(T_s - T_a)$, $U(T_s - T_i)$.
3. Iterate $T_s$ until the balance closes.
4. Heat into the room $U(T_s - T_i)$; compare roof finishes.
:::

## Quick 1-mark facts (MCQ, A–R)

- Wall of 0.52 W/m²K with 10 % uninsulated columns: about 0.75 W/m²K.
- DN100 at 6 °C in 35 °C air, dew point 29 °C: 19 mm black jacket stays dry.
- Same pipe with bright cladding: about 38 mm needed.
- Chilled water, 12.7 mm tube, 1.5 m/s: h about 5400 W/m²K.
- Dark roof at noon, 46 °C air: about 78 °C; white roof about 55 °C.
- 5 MW balanced plate exchanger, 1 K approach, U 6000: about 830 m².
- Dense concrete daily penetration depth: about 140 mm.
- Dense concrete at 200 mm: 23 % of the swing, 5.5 h late.

## Mark-losing traps

:::tip Kelvin in radiation
Every $T^4$ term takes kelvin, never °C.
:::

:::tip Averaging R-values
Parallel paths add U-values by area; averaging R hides the bridge.
:::

:::tip Forgetting radiation outside
Still air gives only 2–5 W/m²K; radiation adds about 6 more on a matt surface.
:::

:::tip Colour in the infrared
White and black paint emit alike; only solar absorptivity differs.
:::

:::tip Approach and area
Area goes as one over the approach, not as a small correction.
:::

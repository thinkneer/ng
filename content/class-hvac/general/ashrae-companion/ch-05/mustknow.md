# Ch 5 · Two-Phase Flow — must know

## Most-repeated board questions

No board sets this book. The problems this chapter teaches you to solve:

1. Find the void fraction from quality, homogeneous and with slip, and the refrigerant held in a tube.
2. Find a nucleate boiling coefficient (Cooper), the wall superheat and the margin to the critical heat flux (Zuber).
3. Find the convective boiling coefficient in a tube (Chen) and judge where dryout and superheat take area.
4. Find a condensing coefficient on a tube or a tube bank (Nusselt, Kern) and spot air in a condenser from its pressure.
5. Find two-phase friction (Lockhart–Martinelli) and turn any pressure drop into a saturation-temperature penalty.
6. Check that a suction riser carries oil at the lowest load.

## Must-know lines and definitions

- **Vapour quality x:** the share of the mass flow that is vapour.
- **Void fraction alpha:** the share of the tube's cross-section that vapour fills.
- **Slip ratio S:** vapour speed over liquid speed; Zivi gives the cube root of the density ratio.
- **Mass flux G:** mass flow per unit flow area, kg/m²s.
- **Quality versus void fraction:** at x = 0.25, R-134a is 86–96 % vapour by volume.
- **Horizontal tube flow patterns:** bubbly, slug, annular, then mist after dryout.
- **Nucleation superheat:** a pit of radius r needs about 2σT/(ρg hfg r) of wall superheat.
- **Nucleate boiling growth:** h rises as heat flux to the power 0.67.
- **Critical heat flux:** vapour leaving blocks liquid arriving; R-134a at 5 °C about 360 kW/m².
- **Chen superposition:** flow boiling h is suppressed nucleate plus enhanced convective.
- **Martinelli parameter Xtt:** liquid-alone over vapour-alone friction; small means vapour-dominated.
- **Dryout in a DX tube:** the film vanishes and h falls to the vapour value.
- **Superheat zone cost:** 3 % of the duty but a sixth or more of the tube.
- **Nusselt film condensation:** the condensate film is the resistance; h goes as ΔT to the −1/4.
- **Tube bank inundation (Kern):** mean h over N rows is N to the −1/6 of the top row.
- **Air in a condenser:** gauge pressure above the saturation pressure of the liquid temperature.
- **Two-phase multiplier:** liquid-alone friction times φ², which can exceed 100.
- **Saturation slope R-134a at 5 °C:** about 12 kPa per kelvin.
- **Saturation slope R-410A at 5 °C:** about 29 kPa per kelvin.
- **Cost of suction temperature:** about 3.7 % capacity per kelvin.
- **Oil return in risers:** the vapour must keep the Wallis number above about 1.
- **R-410A at 60 °C condensing:** reduced pressure 0.78; refrigerating effect 22 % below 45 °C.

## Key formulas

:::formula Homogeneous void fraction
$\alpha = \dfrac{1}{1 + \dfrac{1-x}{x}\dfrac{\rho_g}{\rho_l}}$
:::

:::formula Cooper nucleate boiling
$h = 55\,p_r^{0.12}(-\log_{10}p_r)^{-0.55}M^{-0.5}q''^{0.67}$
:::

:::formula Zuber critical heat flux
$q''_\text{max} = 0.131\,h_{fg}\rho_g^{1/2}[\sigma g(\rho_l - \rho_g)]^{1/4}$
:::

:::formula Nusselt condensation on a horizontal tube
$\bar h = 0.728\left[\dfrac{\rho_l(\rho_l-\rho_g)g\,h'_{fg}k_l^3}{\mu_l D\,\Delta T}\right]^{1/4}$
:::

:::formula Lockhart–Martinelli multiplier
$\phi_l^2 = 1 + \dfrac{20}{X} + \dfrac{1}{X^2}$
:::

:::formula Clausius–Clapeyron slope
$\dfrac{dT_\text{sat}}{dp} = \dfrac{T_\text{sat}(v_g - v_l)}{h_{fg}}$
:::

## Answer skeletons

:::skeleton Pressure drop to capacity
1. Two-phase gradient: liquid alone, vapour alone, $X$, $\phi_l^2$.
2. Add acceleration $G^2\Delta(1/\bar\rho)$ and any gravity head.
3. Penalty $\Delta T = (dT_\text{sat}/dp)\,\Delta p$.
4. Capacity lost ≈ 3.7 % per kelvin at the suction.
:::

:::skeleton Air in the condenser
1. Liquid temperature leaving the condenser → its saturation pressure.
2. Gauge pressure (absolute) minus that = air partial pressure.
3. Saturation temperature of the gauge pressure = the lift the compressor really sees.
:::

## Quick 1-mark facts (MCQ, A–R)

- R-134a density ratio at 5 °C: about 75.
- R-134a after expansion 40 → 5 °C: quality 0.255.
- Flooded evaporator, R-134a, 20 kW/m²: h about 3000 W/m²K, wall superheat 6.7 K.
- Zuber CHF of water at 1 atm: about 1.1 MW/m².
- R-134a condensing at 40 °C on a 19 mm tube, ΔT 5 K: about 2000 W/m²K.
- Ten-row tube column by Kern: 68 % of the top row.
- R-134a, G 300, 8 mm, x 0.5: about 6 kPa/m, half a kelvin per metre.
- R-134a oil return, 28 mm riser: about 3.7 m/s, about 5 kW minimum load.

## Mark-losing traps

:::tip Quality is not void fraction
Use $x$ for energy and $\alpha$ for volume, charge and gravity head.
:::

:::tip Kelvin in Clausius–Clapeyron
$T_\text{sat}$ in the slope is absolute temperature.
:::

:::tip Homogeneous friction at low flux
At refrigeration mass fluxes it can be half the measured gradient.
:::

:::tip Air or dirt?
Dirt raises the liquid temperature with the pressure; air raises the pressure alone.
:::

:::tip Riser too big
A generous suction riser saves pressure but strands oil at part load.
:::

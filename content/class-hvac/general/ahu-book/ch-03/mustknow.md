# Ch 3 · Panel insulation — must know

## Most-repeated board questions

No board sets this book. The problems this chapter teaches you to solve:

1. Work out a panel's U-value from its core and thickness, and compare PUF with mineral wool.
2. Find the thermal bridging factor a casing needs so it does not sweat, and pick the TB class.
3. Estimate the cooling load a leaky casing lets in, from its L class.
4. Choose the core for a project from fire rules, sound, humidity and weight.
5. Check an AHU panel submittal: core, density, fire certificate, EN 1886 classes.

## Must-know lines and definitions

- **Double-skin panel:** steel outer skin, insulation core, steel inner skin; no insulation in the air stream.
- **Sandwich panel stiffness:** grows with the square of skin spacing, linearly with skin thickness.
- **Standard AHU panel core:** injected PUF at about 40 kg/m³, 25 or 50 mm.
- **Mineral wool in AHU panels:** usually an option or a specification demand.
- **PUF conductivity:** about 0.017–0.022 W/m·K.
- **Mineral wool conductivity:** about 0.034–0.040 W/m·K, roughly double PUF.
- **U of a 50 mm PUF panel:** about 0.4 W/m²K away from the frame.
- **U of a 50 mm mineral-wool panel:** about 0.64 W/m²K away from the frame.
- **EN 1886 T classes:** whole-casing U; T1 ≤ 0.5, T2 ≤ 1.0, T3 ≤ 1.4 W/m²K.
- **Thermal bridging factor kb:** coldest outer-surface difference as a fraction of the air-to-air difference.
- **EN 1886 TB classes:** TB1 kb 0.75–1.0, TB2 0.60–0.75, TB3 0.45–0.60.
- **Where casings sweat:** frames, corners, doors and screws, not the middle of panels.
- **Cure for frame sweating:** a thermal-break frame and a better TB class, not thicker foam.
- **Worst sweating case:** a humid, mildly warm plant room, not the hottest roof.
- **EN 1886 leakage limits at −400 Pa:** L1 0.15, L2 0.44, L3 1.32 L/s per m².
- **Mineral wool fire class:** A1, non-combustible (EN 13501-1).
- **PUF fire behaviour:** combustible; fire-retardant grades, e.g. B2 to DIN 4102.
- **PIR (polyisocyanurate):** foam with better fire behaviour than PUF; premium and hygienic casings.
- **PUF and moisture:** closed cells; it does not soak up water.
- **Mineral wool and moisture:** open fibres; wet wool loses much of its insulation.
- **Who decides the core in the UAE:** the specification, the consultant and the fire authority, project by project.
- **Rooftop coil-section frame, humid night:** needs a certified kb near 0.82; TB2 cannot promise it.
- **Compliance line for a fire 'or' clause:** state the core offered and price the alternative.

## Key formulas

:::formula Panel U-value
$U = \dfrac{1}{R_{si} + t/\lambda + R_{so}}$

$R_{si}$ ≈ 0.04, $R_{so}$ ≈ 0.13 m²K/W; $t$ in metres. Clear of the frame only.
:::

:::formula Outer surface temperature
$T_{so} = T_a - U R_{so}(T_a - T_i)$

Middle of the panel; always far above the dew point for 25 mm or more.
:::

:::formula Coldest outer spot
$T_{s,\min} = T_a - (1 - k_b)(T_a - T_i)$

Dry if $T_{s,\min} > T_{dp}$.
:::

:::formula Required thermal bridging factor
$k_b > 1 - \dfrac{T_a - T_{dp}}{T_a - T_i}$

Add about 0.05 margin; compare with the TB class.
:::

:::formula Leakage load
$\dot Q = \rho\, q A\,(h_o - h_i)/1000$

$q$ in L/s·m², $A$ in m², $h$ in kJ/kg, ρ ≈ 1.1 kg/m³; answer in kW.
:::

## Answer skeletons

:::skeleton Will this casing sweat?
1. Worst outside air: dry-bulb and dew point at the unit.
2. Coldest air inside: off-coil temperature.
3. Required $k_b$ with a 0.05 margin.
4. Compare with the certified TB class.
5. If short: thermal-break frame or drier space, not more foam.
:::

:::skeleton Choosing the panel core
1. Specification and fire authority requirement.
2. Location: kitchen, car park, escape route, smoke duty.
3. Sound next to occupied rooms.
4. Humidity and seal quality.
5. Certificate for the core actually offered, with EN 1886 classes.
:::

## Quick 1-mark facts (MCQ, A–R)

- Core weight of 50 mm PUF at 40 kg/m³: about 2 kg/m².
- Core weight of 50 mm mineral wool at 90 kg/m³: about 4.5 kg/m².
- A 0.5 mm steel skin weighs about 3.9 kg/m².
- 50 mm panel stiffness: about four times a 25 mm panel with the same skins.
- DIN 4102 B2: normally flammable.
- BS 476 Class 0: combines Parts 6 and 7 surface-spread and propagation results.

## Mark-losing traps

:::tip Thicker foam for a sweating frame
Sweating is set by kb at the frame; specify the TB class and a thermal break.
:::

:::tip Clear-panel U for the casing
The whole casing (T class) is often twice the clear-panel U.
:::

:::tip Facing certificate for the core
Ask which component a fire certificate covers: skin, core, panel or casing.
:::

:::tip Classes from another casing
EN 1886 classes hold only for the frame, panel depth and core that were tested.
:::

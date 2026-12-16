# Ch 9 · Cooling and heating coils — must know

## Most-repeated board questions

No board sets this book. The problems this chapter teaches you to solve:

1. Find a coil's load from mass flow and enthalpy drop, at the right design hour.
2. Check face velocity against the carryover limit for the fin and coating.
3. Check the water stays turbulent at minimum flow.
4. Turn "coastal protection" into a coating specification.
5. Trace a coil fault from symptom to cause.

## Must-know lines and definitions

- **Coil load:** air mass flow times enthalpy drop across the coil.
- **Gulf FAHU sizing hour:** often the humid night, not the hot afternoon.
- **Apparatus dew point (ADP):** effective wet surface temperature of the coil.
- **Bypass factor:** share of the air that behaves as if it missed the coil.
- **Effect of more rows:** lower bypass factor, less gain per extra row.
- **Coil tubes:** seamless copper, 3/8, 1/2 or 5/8 in, staggered.
- **Coil fins:** thin aluminium or copper plates pressed onto the tubes.
- **Hydrophilic fin coating:** makes condensate drain as a film; not anti-corrosion.
- **Face velocity:** airflow divided by the finned face area.
- **Moisture carryover:** drops stripped off a wet coil into the air stream.
- **Coating and carryover:** coated coils carry over at lower velocities.
- **Coil eliminator:** zig-zag blades that catch drops after a wet coil.
- **Turbulent tube flow:** Reynolds number above about 4000.
- **Laminar risk at part load:** low valve opening, capacity falls sharply.
- **Coil circuits:** number of parallel water paths; set tube velocity.
- **Counter-flow connection:** chilled water enters at the air-leaving side.
- **Coastal coil failure point:** aluminium fin against copper tube.
- **After-assembly coating:** also covers fin edges, collars and bends.

## Key formulas

:::formula Coil load
$\dot Q = \dot m_a (h_{on} - h_{off})$

kW from kg/s and kJ/kg; mass flow, not volume.
:::

:::formula Face velocity
$v_f = \dot V / A_{face}$

Finned face area, not the casing size.
:::

:::formula Reynolds number in a tube
$\text{Re} = v D / \nu$

Turbulent above about 4000.
:::

## Answer skeletons

:::skeleton Checking a coil selection
1. Design hour and entering state (real flows, after recovery).
2. Off-coil state and load.
3. Rows, fins per inch, face velocity vs carryover limit.
4. Water flow, ΔT, tube velocity at minimum flow.
5. Coating, casing, vents, drains, working pressure.
:::

:::skeleton Coil fault diagnosis
1. Symptom and when it happens.
2. Air side: flow, face velocity, dust.
3. Water side: flow, ΔT, air in the header.
4. Condition: fins, collars, coating.
5. Fix and recheck.
:::

## Quick 1-mark facts (MCQ, A–R)

- 6.3 kg/s × 33.8 kJ/kg ≈ 213 kW.
- 5.5 m³/s on 3.0 m² is about 1.8 m/s.
- 1.2 m/s in a 15 mm bore gives Re ≈ 13 000.
- 0.15 m/s in a 15 mm bore gives Re ≈ 1 600: laminar.
- E-coat is about 25 µm thick.

## Mark-losing traps

:::tip Wrong design hour
A FAHU coil sized at the hot afternoon can be short on a humid night.
:::

:::tip Balanced-flow entering state
Use the air leaving the wheel at real flows (Ch 8).
:::

:::tip Casing area for face area
Face velocity uses the finned area only.
:::

:::tip Coating without basis
Ask for thickness, salt-spray hours, test method and the capacity penalty.
:::

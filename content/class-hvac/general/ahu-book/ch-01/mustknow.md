# Ch 1 · The AHU family — must know

## Most-repeated board questions

No board sets this book. The problems this chapter teaches you to solve:

1. Pick the right member of the AHU family for a job.
2. Work out a FAHU coil load from enthalpy, on the hot day and the humid night.
3. Put the sections of a unit in order and defend each position.
4. Size a unit's cross-section from face velocity, including the wheel.
5. Read a GA drawing and a schedule for what is wrong or missing.

## Must-know lines and definitions

- **Five jobs of an AHU:** let air in, clean it, recover energy, cool and dry it, move it.
- **Mixing AHU:** blends return and fresh air; the coil sees a mild mix.
- **FAHU or DOAS:** 100 % outdoor air, cooled and dried for the room units.
- **Heat recovery unit (HRU):** fresh air through heat recovery, little or no cooling.
- **Packaged or rooftop unit:** coil, compressor and condenser in one casing.
- **Hygienic AHU:** smooth stainless interior, tight casing, cleanable sections.
- **FAHU coil load:** mass flow times enthalpy drop; 40–65 % latent in the Gulf.
- **Worst coil hour on a coast:** often a humid night, not the hottest afternoon.
- **Project FAHU design-day coil load:** about 390 kW at 5.5 m³/s without recovery.
- **Effect of a 75 % enthalpy wheel:** about 170 kW at equal flows; about 215 kW at the project's real flows.
- **FAHU section order:** louvre, dampers, filters, wheel, coil, fan, silencer, fire damper.
- **Why filters come first:** dust on a wet coil or in a wheel is hard to remove.
- **Draw-through unit:** coil before the fan; coil under suction; fan heat after the coil.
- **Blow-through unit:** fan before the coil; coil under pressure; coil removes fan heat.
- **Typical coil face velocity limit:** about 2.5 m/s before droplets carry over.
- **Wheel face area:** carries both streams, so about twice the airflow over velocity.
- **Handing of a unit:** side of connections and doors; check the drawing's own definition.
- **Service space:** about the unit's width clear for coil and wheel withdrawal.
- **External static pressure:** pressure the fan gives the ducts, outside the unit.

## Key formulas

:::formula Coil load from enthalpy
$\dot Q = \rho \dot V (h_{in} - h_{off})$

ρ ≈ 1.15 kg/m³ for hot air; $h$ in kJ/kg; kW. Slip: using sensible heat only.
:::

:::formula Moist-air enthalpy
$h \approx 1.006\,T + w(2501 + 1.86\,T)$

$T$ in °C, $w$ in kg/kg dry air.
:::

:::formula Face velocity
$v = \dot V / A$

Check each section at the same airflow; a wheel carries two streams.
:::

## Answer skeletons

:::skeleton FAHU coil load
1. Mass flow from airflow and density.
2. Outdoor enthalpy for each design case (hot day, humid night).
3. Off-coil enthalpy.
4. Load = mass flow × drop, for each case; the larger one sizes the coil.
5. Repeat after the wheel if there is one.
:::

:::skeleton Reading a schedule at tender
1. Airflow and ESP: is ESP external only?
2. Ambient cases: is the humid case there?
3. Off-coil condition and recovery efficiency: at which airflows?
4. Size limits against the wheel and coil face.
5. Query what is missing; state your basis in the compliance line.
:::

## Quick 1-mark facts (MCQ, A–R)

- DOAS is the American name for a FAHU-led system.
- 1 TR is about 3.517 kW.
- 5.5 m³/s of hot air is about 6.3 kg/s.
- Standard container door: about 2.3 m wide (typical).
- The fire damper sits at the outlet, where the duct meets the fire wall.

## Mark-losing traps

:::tip Temperature instead of enthalpy
A FAHU load from $\dot m c_p \Delta T$ misses the moisture: about 40 % of the load on a hot day, more on a humid night.
:::

:::tip Selecting only at the hot day
On a coast the humid night can carry the higher enthalpy; check both.
:::

:::tip Handing by habit
Handing is defined differently by different makers: read the drawing's note and check against the plant layout.
:::

:::tip ESP that includes the unit
Ask whether the scheduled ESP is external only before the fan is selected.
:::

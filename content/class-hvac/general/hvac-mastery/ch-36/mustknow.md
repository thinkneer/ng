# Ch 36 · Designing for the Gulf — must know

## Most-repeated board questions

No board sets this book: stars are our estimate of how often the idea comes up in design reviews and on site. ★★★ almost always · ★★ often · ★ sometimes.

1. ★★★ Which design day sizes the FAHU coil, and why the humid day beats the hot day on the coast.
2. ★★★ Fresh-air coil load and condensate from enthalpy and humidity ratio.
3. ★★★ Outdoor air for a zone by the ASHRAE 62.1 ventilation rate procedure.
4. ★★ kW/TR, COP and EER conversions; chiller vs plant kW/TR.
5. ★★ Which authority or rule owns a question (Al Sa'fat, Estidama, RSB, UAE.S 5010).
6. ★★ Why supertall towers need pressure-break heat exchangers.

## Must-know lines and definitions

- **Gulf cooling season:** cooling runs nearly all year, so part-load efficiency dominates.
- **Coastal summer dew point:** can exceed 30 °C on the Gulf coast.
- **Dubai record temperature:** 49.0 °C; August averages a high of about 40 °C.
- **Hot design day:** sizes envelope loads and air-cooled condensers.
- **Humid design day:** sizes FAHU coils, dehumidification and condensate drains.
- **Fresh-air handling unit:** treats 100 % outdoor air; FCUs handle the room load.
- **Condensate on a humid day:** about 70 L/h per 1000 L/s of fresh air.
- **Ventilation rate procedure:** people times Rp plus area times Ra, over Ez.
- **Office ventilation rates:** 2.5 L/s per person plus 0.3 L/s per m².
- **Ceiling supply of cool air:** zone air-distribution effectiveness Ez = 1.0.
- **Al Sa'fat minimum:** every new Dubai building must reach the Silver Sa'fa.
- **Al Sa'fat start:** replaced Dubai's Green Building Regulations from 19 October 2020.
- **Estidama minimum:** 1 Pearl for all new Abu Dhabi development; 2 for government.
- **Dubai district cooling regulator:** RSB, under Executive Council Resolution No. 6 of 2021.
- **UAE.S 5010 labelling:** Part 1 small air conditioners, Part 5 large ones.
- **Chiller versus plant kW/TR:** plant adds pumps and towers; never compare across them.
- **Burj Khalifa plant DCP-1:** 42 000 TR, 20 centrifugal chillers, ice-slurry storage.
- **Burj Khalifa pressure breaks:** heat exchangers at three elevations, each with its own pumps.
- **Empower connected capacity:** about 1.7 million RT at the end of 2025.
- **Tabreed connected capacity:** 1.57 million RT, 99 plants at the end of 2025.
- **Expo 2020 cooling plant:** designed for 60 000 TR in two phases.
- **Qatar stadium cooling:** spot cooling to 18–24 °C in seven of eight stadiums.

## Key formulas

:::formula Fresh-air coil load
$\dot Q = \dot m_a (h_\text{out} - h_\text{coil})$

$\dot m_a = \dot V / v$, with $v \approx 0.91$ m³/kg for hot humid air. kW with h in kJ/kg.
:::

:::formula Condensate from a coil
$\dot m_w = \dot m_a (W_\text{out} - W_\text{coil})$

W in kg/kg dry air. Multiply kg/s by 3600 for L/h.
:::

:::formula Ventilation rate procedure
$V_{bz} = R_p P_z + R_a A_z$, $V_{oz} = V_{bz}/E_z$

Office $R_p = 2.5$ L/s per person, $R_a = 0.3$ L/s per m².
:::

:::formula kW/TR to COP and EER
$\text{COP} = 3.517/(\text{kW/TR})$, $\text{EER} = 12/(\text{kW/TR})$
:::

:::formula Static head on a riser
$p = \rho g H$ ≈ 0.098 bar per metre of water
:::

## Answer skeletons

:::skeleton Sizing a FAHU coil on the right day
1. State both design points with dry-bulb, humidity ratio and enthalpy.
2. Find the mass flow from volume flow and specific volume.
3. Load = mass flow × enthalpy drop to the coil-leaving point, for each day.
4. Pick the larger (usually the humid day on the coast); add condensate.
5. Check: coil-leaving humidity ratio below the room's, so the air can absorb room latent gains.
:::

:::skeleton Outdoor air for one zone
1. Occupancy from the schedule; floor area from the drawings.
2. $V_{bz} = R_p P_z + R_a A_z$.
3. Divide by $E_z$ for the supply arrangement.
4. State the standard edition the authority adopts.
:::

## Quick 1-mark facts (MCQ, A–R)

- One ton of refrigeration: 3.517 kW or 12 000 Btu/h.
- 0.60 kW/TR equals a COP of about 5.9.
- 100 m of water column: about 9.8 bar.
- Standard chiller water box: about 10.3 bar (150 psig).
- Stadium 974: demountable, naturally ventilated, not cooled.
- First stadium cooling demonstration: Khalifa International Stadium, 2017.
- Empower began in 2003 with one plant.
- Palm Jebel Ali concession: 250 000 RT of district cooling.

## Mark-losing traps

:::tip One design point for everything
The hot day undersizes a coastal FAHU; check the humid day too.
:::

:::tip Standard air for hot humid air
1.2 kg/m³ overstates fresh-air mass by about 10 %; use the specific volume.
:::

:::tip Newest standard edition
Quote the edition the authority adopts, not the newest one published.
:::

:::tip Chiller kW/TR as plant kW/TR
A 0.55 kW/TR chiller does not make a 0.55 kW/TR plant.
:::

# Ch 1 · The AHU family: types and how to read a unit

An [[air handling unit|air-handling-unit]] is a steel box. Air goes in at one end and comes out at the other: cleaner, cooler, drier, and pushed hard enough to get through the ducts. Every later chapter opens one section of the box. This chapter shows the whole box first, and introduces the hospital project the book follows.

:::tip Three big ideas
1. **An AHU is five jobs in one box,** in airflow order: let air in, clean it, recover energy, cool and dry it, move it.
2. **A Gulf FAHU is mainly a machine for drying air.** On the coast its worst hour is often a humid night, not the hottest afternoon.
3. **Read a schedule for what is missing.** The humid design case, whether pressure is external only, and which side the connections are on.
:::

:::tip You need from earlier
- Mass flow from volume flow (Ch 0, *Air as a gas*)
- Enthalpy, dew point and the psychrometric chart (Ch 0, *Moist air*)
- Coil load and condensate (Ch 0, *What a coil does to air*)
- Fan pressure and the system curve (Ch 0, *What a fan does*)
:::

## The puzzle: clammy wards on humid nights

First summer at the coastal hospital. By day the wards are fine. But after humid nights, nurses say the rooms feel clammy by morning. Bed sheets feel damp.

The FAHUs run all night. Their chilled-water valves are wide open. The supply air leaves at about 14 °C, not the 12 °C designed.

```ng-explain
id: ch01-guess
prompt: Before reading on, write your guess on paper. Why would a FAHU that copes on a 46 °C afternoon fail on a cooler 34 °C night?
lines: 3
```

Keep your guess. The project file at the end gives the answer.

**In one breath:** a unit that copes with the hottest hour can still fail at a cooler one; this chapter shows why.

## Five jobs in one box

Whatever its size, an AHU does some or all of five jobs. Each job is a section you can point at:

- **Let air in, or shut it out:** the intake louvre and the dampers (Ch 5, Ch 6).
- **Clean it:** filters take out dust, sand and fine particles (Ch 7).
- **Recover energy:** a wheel, plate or coil swaps heat between exhaust and fresh air. A wheel swaps moisture too (Ch 8).
- **Cool, dry and heat it:** coils change temperature and moisture; a drain pan takes the water away (Ch 9, Ch 10).
- **Move it:** the fan gives the pressure (Ch 11). Silencers and fire dampers follow (Ch 12, Ch 13).

The drawing shows the unit this book follows: a two-deck FAHU with an [[enthalpy wheel]]. Fresh air runs left to right along the lower deck. Exhaust runs right to left on top and gives up its coolness to the wheel on the way out.

<figure class="fig" id="ch01-fahu">
<svg viewBox="0 0 360 200" role="img" aria-label="Side view of a two-deck FAHU: louvre, dampers, filters, wheel, coil, fan, silencer and fire damper along the supply deck, with the exhaust deck above" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<rect x="14" y="30" width="306" height="56"/>
<rect x="14" y="90" width="306" height="60"/>
<path d="M18,96 L40,108 M18,110 L40,122 M18,124 L40,136 M18,138 L40,146"/>
<path d="M44,90 V150 M80,90 V150 M120,90 V150 M160,90 V150 M200,90 V150 M255,90 V150 M300,90 V150"/>
<path d="M54,100 V140 M62,100 V140 M70,100 V140" stroke-width="2"/>
<path d="M86,96 L94,104 L86,112 L94,120 L86,128 L94,136 L86,144 M104,96 L112,104 L104,112 L112,120 L104,128 L112,136 L104,144"/>
<rect x="128" y="34" width="24" height="112" class="u"/>
<path d="M140,34 V146" stroke-dasharray="3 3"/>
<path d="M168,96 V142 M174,96 V142 M180,96 V142 M186,96 V142 M192,96 V142"/>
<path d="M164,146 H198" stroke="#E0B400" stroke-width="3"/>
<circle cx="228" cy="120" r="20"/>
<path d="M228,100 V140 M208,120 H248" stroke-width="1"/>
<rect x="264" y="96" width="8" height="48"/>
<rect x="284" y="96" width="8" height="48"/>
<rect x="320" y="104" width="26" height="32"/>
<path d="M320,104 L346,136 M346,104 L320,136"/>
<circle cx="80" cy="58" r="14"/>
<path d="M300,58 H200 M208,52 L200,58 L208,64" class="u"/>
<path d="M110,58 H30 M38,52 L30,58 L38,64" class="u"/>
<g fill="currentColor" stroke="none">
<text x="170" y="20">Exhaust deck</text>
<text x="226" y="78">return air</text>
<text x="20" y="80">exhaust</text>
<text x="25" y="168">1</text><text x="58" y="168">2</text><text x="96" y="168">3</text><text x="136" y="168">4</text><text x="176" y="168">5</text><text x="224" y="168">6</text><text x="274" y="168">7</text><text x="330" y="168">8</text>
<text x="4" y="190">Outdoor air in</text>
<text x="280" y="190">Supply out</text>
</g>
</svg>
<figcaption>The project FAHU from the side: 1 sand-trap louvre, 2 dampers, 3 filters, 4 enthalpy wheel (both decks), 5 chilled-water coil over its drain pan (yellow), 6 plug fan, 7 silencer, 8 fire damper in the outlet duct.</figcaption>
</figure>

```ng-figure
id: ch01-fahu-parts
title: Label the FAHU sections
svg: ref: notes#ch01-fahu
caption: Tap each pin, then cover the captions and name the sections in airflow order.
part: 29, 128 | Sand-trap louvre | Keeps out rain, birds and most of the sand (Ch 5).
part: 62, 128 | Dampers | Shut the unit off and set the fresh-air flow (Ch 6).
part: 100, 128 | Filters | Pre-filter then a finer filter; they protect the wheel and the coil (Ch 7).
part: 140, 128 | Enthalpy wheel | Swaps heat and moisture between exhaust and fresh air (Ch 8).
part: 180, 124 | Cooling coil and drain pan | Cools and dries the air; the pan carries the condensate away (Ch 9, Ch 10).
part: 228, 128 | Plug fan | Gives the pressure for the unit and the ducts (Ch 11).
part: 277, 128 | Silencer | Takes fan noise out before the duct (Ch 12).
part: 333, 124 | Fire damper | Closes the duct in a fire (Ch 13).
```

```ng-draw
id: ch01-draw-fahu
title: Draw the FAHU in airflow order
svg: ref: notes#ch01-fahu
time: 5
```

```ng-mnemonic
id: ch01-airflow-order
title: The sections in airflow order
trick: **L**azy **D**ogs **F**etch **W**et **C**ats; **F**ur **S**mells **F**unny
meaning: **L**ouvre, **D**ampers, **F**ilters, **W**heel, **C**oil, **F**an, **S**ilencer, **F**ire damper.
prompt: Name the eight FAHU sections in airflow order.
```

```ng-explain
id: ch01-explain-jobs
prompt: In three lines, name the five jobs of an AHU and the section that does each one.
lines: 3
```

**In one breath:** an AHU lets air in, cleans it, recovers energy, cools and dries it, and moves it; in a FAHU the sections run louvre, dampers, filters, wheel, coil, fan, silencer, fire damper.

## The family: which unit does which job

The same box of panels becomes very different units. What changes is where the air comes from, and what the unit must do to it.

```ng-compare
id: ch01-family
title: The AHU family
cols: Air in | Typical job
row: Mixing AHU | return + some fresh | cools a zone; return dilutes the fresh-air load
row: FAHU / DOAS | 100 % outdoor | treats all the fresh air; FCUs do the room load
row: HRU | outdoor + exhaust | fresh air through heat recovery, little cooling
row: DX AHU | either | own refrigerant coil and condensing unit
row: Packaged / rooftop | either | coil, compressor and condenser in one casing
row: Hygienic | either | hospitals, labs: smooth stainless inside, tight casing
row: Pool / kitchen | outdoor | humid or greasy air: special coils and skins
```

Two members matter most in the Gulf.

- The **mixing AHU** serves malls, halls and offices. It mixes some fresh air with return air, so its coil sees a mild blend.
- The **FAHU** brings in only outdoor air. It cools and dries it, then hands it to fan coils or chilled beams that handle each room. American practice calls it a DOAS (dedicated outdoor air system). It is common in hotels, hospitals and towers, and it is the unit this book follows.

```ng-fill
id: ch01-fill-family
title: Pick the unit
cols: Job | Unit
row: 100 % outdoor air for a hotel's corridors and FCUs | [[FAHU]]
row: An operating theatre's air with a tight, cleanable casing | [[Hygienic AHU]]
row: A mall's food court with ducted return | [[Mixing AHU]]
row: A villa block with no chilled water | [[DX or packaged unit]]
```

**In one breath:** mixing AHUs blend return and fresh air; FAHUs take only outdoor air and dry it for the room units; HRUs recover energy; DX and packaged units carry their own refrigeration; hygienic, pool and kitchen units change the materials, not the idea.

## Why the Gulf FAHU is the hard one

A FAHU must bring outdoor air down to about 12 °C, nearly saturated. Then the room units never have to dry the air. Ch 0 gave the load:

:::formula Coil load from enthalpy
$\dot Q = \dot m\,(h_{in} - h_{off})$, with $\dot m = \rho\,\dot V$

$h$ in kJ/kg, $\dot m$ in kg/s: answer in kW. Use enthalpy, not temperature.
:::

The project FAHU moves 5.5 m³/s, about 6.3 kg/s. Without heat recovery:

- **Hot day** (46 °C, dew point 24 °C, 95 kJ/kg): $6.3 \times (95 - 33) \approx$ **390 kW**. About 40 % of it is water removal.
- **Humid night** (34 °C, dew point 30 °C, 104 kJ/kg): about **450 kW**. About two-thirds of it is water removal.

The night feels cooler. But its air carries more water, so it holds more energy. A coil chosen only for the hot afternoon runs short on those nights.

A heat recovery wheel helps a lot. Suppose it recovers 75 % of the difference to the room exhaust (about 48 kJ/kg). The hot-day air then reaches the coil at about 60 kJ/kg. The coil load falls to about **170 kW** if exhaust and supply flows are equal. The project exhausts only 80 % of its supply through the wheel, so the real figure is about **215 kW** (Ch 8). That is why Gulf energy rules push heat recovery on FAHUs (Ch 8).

```ng-numerical
id: ch01-num-coil
title: FAHU coil load from enthalpy
question: A FAHU handles {{V}} m³/s of outdoor air at {{ho}} kJ/kg and leaves the coil at 33 kJ/kg. Take ρ = 1.15 kg/m³. Find the coil load in kW.
var: V | 2.0 | 8.0 | 0.5
var: ho | 85 | 105 | 1
let: m = 1.15*V
answer: m*(ho - 33)
unit: kW
dp: 0
tol: 2
step: $\dot m = 1.15 \times {{V}} = {{m:2}}$ kg/s
step: $\dot Q = {{m:2}} \times ({{ho}} - 33) =$ **{{m*(ho - 33):0}} kW**
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

All values are our own computations with the Ch 0 relations: $h = 1.006t + w(2501 + 1.86t)$, $w$ from the dew point at 101.325 kPa (Magnus form). Latent share on the hot day: $6.3 \times (0.0188 - 0.0083) \times 2501 \approx 165$ kW of 390 kW. On the humid night: $6.3 \times (0.0271 - 0.0083) \times 2501 \approx 296$ kW of 447 kW. Room exhaust at 24 °C, 50 % RH is about 48 kJ/kg. 6.3 kg/s uses about 1.15 kg/m³, the density of warm intake air.

</details>

**In one breath:** a FAHU's coil load is $\dot m\,\Delta h$, much of it water: about 390 kW on the hot day, about 450 kW on a humid coastal night, and under half with a good wheel.

## The order of the sections, and why

The order is not habit. Each position protects the next section, or the people downstream.

- **Louvre and dampers first:** keep out weather; shut the unit off.
- **Filters before the wheel and the coil:** dust on a wet coil or in a wheel is hard to clean, and costs pressure for years.
- **Wheel before the coil:** it pre-cools and pre-dries the air, so the coil can be smaller.
- **Coil before or after the fan:**
  - [[Draw-through|draw-through]]: the fan pulls air through the coil. The coil section is under suction. The fan's heat is added after the coil.
  - [[Blow-through|blow-through]]: the fan pushes air through the coil. The coil removes the fan heat. But the coil section is under pressure, and the air leaving it is nearly saturated.
- **Silencer after the fan:** the noise starts at the fan.
- **Fire damper at the outlet:** where the duct crosses into the building's fire zones.

Real units vary. Some have a pre-cool coil before the wheel, a second filter after the coil (hygienic units), or a reheat coil. Each chapter says where its part sits.

```ng-mnemonic
id: ch01-draw-blow
title: Draw-through or blow-through?
trick: **D**raw-through: the fan **D**rinks the air **after** the coil
meaning: Draw-through: coil, then fan; coil section under suction; fan heat added after the coil.
meaning: Blow-through: fan, then coil; coil section under pressure; fan heat taken out by the coil.
prompt: In a draw-through unit, is the coil before or after the fan?
```

```ng-explain
id: ch01-explain-order
prompt: In four lines, explain why the filters come before the wheel and the coil, and what changes for the drain trap when a unit is draw-through rather than blow-through.
lines: 4
```

**In one breath:** filters protect the wheel and coil, the wheel shrinks the coil, the silencer follows the noise and the fire damper sits at the duct; draw-through puts the coil under suction, blow-through puts it under pressure.

## Sizing the box: face velocity

How big is the box? It is set by how fast air may cross its most demanding section. The [[face velocity]] is airflow divided by face area:

:::formula Face velocity
$v = \dot V / A$
:::

Two rough limits guide the size:

- a cooling coil: about **2.5 m/s**, before water droplets are carried off (Ch 9);
- an enthalpy wheel: about **2.5–3.5 m/s** at its face.

A coil at 2.5 m/s needs 2.2 m² for 5.5 m³/s. But a wheel carries **both** air streams, each through half its face. At 3 m/s it needs about $2 \times 5.5/3 \approx 3.7$ m²: a wheel about 2.2 m across. So in a FAHU with a wheel, the **wheel usually sets the box**. The coil then runs at an easy 1.5–2 m/s.

```ng-numerical
id: ch01-num-face
title: Coil face area and velocity
question: A unit carries {{V}} m³/s through a coil {{w}} m wide and {{hgt}} m high. Find the face velocity.
var: V | 2.0 | 8.0 | 0.5
var: w | 1.4 | 2.4 | 0.1
var: hgt | 1.0 | 2.0 | 0.1
answer: V/(w*hgt)
unit: m/s
dp: 2
tol: 2
step: $A = {{w}} \times {{hgt}} = {{w*hgt:2}}$ m²
step: $v = {{V}} / {{w*hgt:2}} =$ **{{V/(w*hgt):2}} m/s**
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

The 2.5 m/s coil figure and the 2.5–3.5 m/s wheel figure are rules of thumb from makers' selection practice, not standards; Ch 9 gives sourced carryover limits (a coil maker's carryover charts; a hospital design guide that caps coils at 2.0 m/s). The selection printout (Ch 15) states the values actually used. A wheel's real open face is smaller than its circle because of the hub and frame.

</details>

**In one breath:** face velocity is airflow over face area; keep coils near or below about 2.5 m/s; a wheel carries two streams, so in a FAHU with a wheel the wheel usually sets the box.

## Reading a unit: the GA drawing and the section list

Before a tender is priced, the maker's [[general arrangement drawing|general-arrangement-drawing]] (GA) and section list show whether the unit fits. Read them in this order:

1. **Airflow and pressure.** The design airflow, and the [[external static pressure]] (ESP) the fan must give the ducts. Then the internal losses the maker added.
2. **Sections in order,** each with its length. Check them against the specification.
3. **[[Handing|handing]]:** which side the coil connections, doors and drain are on. Most makers define it looking in the direction of airflow. Not all do: read the drawing's own note.
4. **Size and service space.** Coils and wheels slide out sideways. Leave about the unit's width clear on that side.
5. **Split points and weights.** Each shipping section's weight, length and lifting points go to the crane plan. A container door is about 2.34 m wide and 2.29 m high (2.60 m in a high-cube). Bigger sections ship on a flat-rack.
6. **Connections:** chilled water, drain, power, and the duct openings.

```ng-explain
id: ch01-explain-ga
prompt: On paper, list six things you check on a FAHU's GA drawing before you accept that it fits a rooftop, and say why handing is the one most often wrong.
lines: 5
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

Container door openings: Hapag-Lloyd's published 40' high-cube data give 2 340 mm wide × 2 597 mm high; iContainers, citing Hapag-Lloyd, gives 2 340 × 2 292 mm for standard 20' and 40' boxes. Actual boxes vary by maker; check with the forwarder.

</details>

**In one breath:** read a GA for airflow and ESP, the sections in order, the handing (by the drawing's own definition), the service space, the split points and weights, and the connections.

## Site walk

Stand beside any AHU or FAHU, with its drawing if you can get it. Photos stay on your phone.

1. **Find the intake** and follow the air through the unit. Name each section as you pass its doors.
2. **Find the coil connections.** Stand facing the airflow: are they on your left or right? That is the handing.
3. **Find the drain** under the coil section. Is the unit draw-through (fan after the coil) or blow-through?
4. **Find the service side.** Is there room to slide out the coil?
5. **Find the name plate.** Note the airflow and the ESP.

```ng-explain
id: ch01-explain-walk
prompt: After your walk, write on paper the unit's sections in airflow order, and its handing as you saw it.
lines: 3
```

**In one breath:** at a real unit, walk the airflow, name each section, find the handing, the drain, the service space and the name plate.

## Project file: the coastal hospital FAHUs

This project is **imagined, not a real job**. Every chapter follows it from tender to the first summer. A 300-bed hospital on a Gulf coast, about 800 m from the sea. Four rooftop FAHUs, FAHU-01 to FAHU-04, each moving 5.5 m³/s of 100 % outdoor air, laid out as in the drawing above. Casing about 12 × 2.2 × 2.2 m. Design: about 46 °C by day; humid nights about 34 °C with a dew point near 30 °C. Off-coil air about 12 °C.

```ng-steps
id: ch01-project-stages
title: The seven stages every chapter follows
step: **Tender:** read the specification and the schedule, raise queries, price, and write the compliance statement.
step: **Submittal:** data sheets, drawings, certificates and samples go to the consultant for approval.
step: **Factory:** production drawings, manufacture and the witness test.
step: **Delivery and storage:** inspect on arrival; protect until it is lifted.
step: **Installation:** lifting, joining sections, connections and penetrations.
step: **Start-up and commissioning:** first run, tests and air balancing.
step: **First summer:** the defects that show up in the first humid season.
```

**1 · Tender.** The equipment schedule (our wording of a typical one) gives *airflow 5.5 m³/s, ESP 400 Pa, ambient 46 °C DB / 29.5 °C WB, off-coil 12.5 °C DB / 12 °C WB, heat recovery wheel ≥ 70 %, max height 2.4 m*. Check it before you price:

- 46 °C with a 29.5 °C wet bulb means a dew point near 24 °C: the hot-day case. **The humid-night case is missing.** On this coast it is the bigger load. Query: *should the coil also be checked at a humid design condition?*
- Is the 400 Pa ESP **external only**? Some schedules include the unit's own losses. A 300 Pa misunderstanding changes the fan.

**2 · Submittal.** The consultant returns the selection: the wheel's efficiency is stated at balanced airflows, but the exhaust here is only 80 % of the supply. Re-select the wheel at the real airflows (Ch 8).

**3 · Factory.** The production GA shows the coil connections on the left. The plant layout needs them on the right. A handing mistake, caught by checking the GA against the roof plan by the airflow arrow. In the factory it costs a drawing; on the roof it costs weeks.

**4 · Delivery and storage.** Each FAHU ships in four sections. The wheel section is 2.2 m high and too wide for a container door, so it goes on a flat-rack.

**5 · Installation.** Sections are lifted onto the roof curb and joined. The service side needs about 2.2 m clear for coil and wheel withdrawal. A duct riser was planned there and must move.

**6 · Start-up.** The supply airflow is 12 % short. The ducts were built with more fittings than designed, so the real ESP is higher. The EC fans' speed is raised within their margin (Ch 11).

**7 · First summer: the puzzle, solved.** The tender query about the humid case was never answered. So the coil and the chilled-water flow were selected for the hot afternoon only, at about 390 kW before the wheel. On a humid night the outdoor air holds about 104 kJ/kg, and the load before the wheel is about 450 kW. The coil runs out of capacity. The supply leaves at 14 °C and wet, and the wards get the water the coil could not remove. The fix is a coil and water flow checked at both design cases, and a dew-point control (Ch 9, Ch 14).

```ng-explain
id: ch01-explain-project
prompt: On paper, write the tender query you would raise about this project's ambient design condition, and the compliance line that states which case your selection covers.
lines: 4
```

**In one breath:** read the schedule for what is missing (the humid case, whether ESP is external), check handing against the roof plan, plan the splits and the service space; the clammy wards came from a coil sized for the hot day only.

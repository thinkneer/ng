# Ch 1 · The AHU family: types and how to read a unit

An [[air handling unit|air-handling-unit]] is a steel box that takes air in at one end and sends it out at the other, cleaner, cooler, drier and pushed hard enough to get through the ducts. Every chapter after this one opens the box at one section and takes that section apart. This chapter gives you the whole box first: what jobs it does, which members of the family do which jobs, why the Gulf's [[fresh-air handling unit|fresh-air-handling-unit]] is the hardest of them, in what order the sections sit and why, and how to read the drawing a maker sends you. It also introduces the project that every chapter follows from tender to the first summer.

:::tip You need from earlier
- Enthalpy of moist air and the psychrometric chart (HVAC Mastery Ch 18)
- Cooling and dehumidifying on the chart (HVAC Mastery Ch 19)
- Fan pressure and the system curve (HVAC Mastery Ch 28)
- AHU and FAHU anatomy in outline (HVAC Mastery Ch 40)
:::

## Five jobs in one box

Whatever its size, an AHU does some or all of five jobs, and each job is a section you can point at:

- **Bring air in and shut it out:** the intake louvre and the dampers decide how much outdoor and return air enters (Ch 5, Ch 6).
- **Clean it:** filters take out dust, sand and fine particles (Ch 7).
- **Recover energy:** a wheel, plate or coil swaps heat (and with a wheel, moisture) between the exhaust and the fresh air (Ch 8).
- **Cool, dry and heat it:** coils change temperature and moisture, and a drain pan takes the water away (Ch 9, Ch 10).
- **Move it:** the fan gives the pressure that drives air through the unit and the ducts (Ch 11), with silencers and fire dampers after it (Ch 12, Ch 13).

The drawing below is the unit this book follows: a two-deck FAHU with an [[enthalpy wheel]]. Fresh air runs left to right along the lower deck; the exhaust runs right to left on top and gives up its coolness to the wheel on the way out.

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

**In one breath:** an AHU lets air in, cleans it, recovers energy, cools and dries it, and moves it; each job is a section, and in a FAHU they run louvre, dampers, filters, wheel, coil, fan, silencer and fire damper.

## The family: which unit does which job

The same box of panels is built into very different units. What changes is where the air comes from and what the unit must do to it.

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

Two members matter most in the Gulf. The **mixing AHU** serves malls, halls and offices with ducted supply and return; it mixes a share of fresh air with return air, so its coil sees a mild, blended mix. The **FAHU** (called a DOAS, dedicated outdoor air system, in American practice) brings in only outdoor air and hands it, cooled and dried, to fan coils or chilled beams that handle the room. It is the norm in hotels, hospitals and towers, and it is the unit this book follows.

```ng-fill
id: ch01-fill-family
title: Pick the unit
cols: Job | Unit
row: 100 % outdoor air for a hotel's corridors and FCUs | [[FAHU]]
row: An operating theatre's air with a tight, cleanable casing | [[Hygienic AHU]]
row: A mall's food court with ducted return | [[Mixing AHU]]
row: A villa block with no chilled water | [[DX or packaged unit]]
```

**In one breath:** mixing AHUs blend return and fresh air and see a mild coil load; FAHUs take only outdoor air and dry it for the FCUs; HRUs recover energy; DX and packaged units carry their own refrigeration; hygienic, pool and kitchen units change the materials, not the idea.

## Why the Gulf FAHU is the hard one

A FAHU's coil must take the outdoor air all the way down to a dry off-coil state, around 12 °C, so that the room units never have to dry the air. The load is the mass flow times the enthalpy drop:

:::formula Coil load from enthalpy
$\dot Q = \dot m\,(h_{in} - h_{off})$, with $\dot m = \rho\,\dot V$

$\rho \approx 1.15$ kg/m³ for hot air; $h$ in kJ/kg; answer in kW. Use enthalpy, not temperature: a large part of a FAHU's load is moisture.
:::

Take the project FAHU: 5.5 m³/s, so $\dot m \approx 6.3$ kg/s. On the design day (46 °C, dew point 24 °C) the outdoor air holds about 95 kJ/kg; off-coil air at 12 °C, nearly saturated, holds about 33 kJ/kg. Without heat recovery:

$$\dot Q \approx 6.3 \times (95 - 33) \approx 390 \text{ kW}$$

about 110 TR for one unit. About 40 % of it is latent (water taken out of the air): $6.3 \times (0.0188 - 0.0084) \times 2501 \approx 165$ kW. Now take a humid summer night near the sea: 34 °C, dew point 30 °C. The air feels cooler, but it holds about 104 kJ/kg, so the coil load **rises** to about 450 kW, and about two-thirds of it is now latent. The worst coil hour for a coastal FAHU is often a humid night, not the hottest afternoon. A coil selected only at 46 °C / 24 °C dew point lets the off-coil air run wet on those nights (Ch 9).

<aside class="side-note"><b>Side note:</b> the enthalpy values here come from $h \approx 1.006\,T + w(2501 + 1.86\,T)$ with $w$ from the dew point at sea-level pressure (HVAC Mastery Ch 18).</aside>

A wheel that recovers about 75 % of the enthalpy difference to the exhaust (24 °C room air, about 48 kJ/kg) brings the design-day air to about 60 kJ/kg before the coil, and cuts the coil load to roughly 170 kW. That is why Gulf energy codes push heat recovery on FAHUs, and why Ch 8 is one of the longest in this book.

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

**In one breath:** a FAHU's coil load is $\dot m\,\Delta h$, and much of it is moisture (about 40 % on the hot day, two-thirds on a humid night): about 390 kW for 5.5 m³/s on a 46 °C day, more on a humid coastal night, and less than half with a good enthalpy wheel.

## The order of the sections, and why

The order is not habit; each position protects the next section or the people downstream.

- **Louvre and dampers first:** keep out weather and shut the unit off.
- **Filters before the wheel and the coil:** dust on a wet coil or in a wheel's channels is hard to clean and costs pressure for years.
- **Wheel before the coil:** pre-cool and pre-dry the air so the coil is smaller.
- **Coil before the fan (draw-through)** or **after it (blow-through):** in a [[draw-through]] unit the fan pulls air through the coil, the coil section is under suction, and the fan's heat is added after the coil (it warms the supply air a little). In a [[blow-through]] unit the fan pushes air through the coil, the fan heat is removed by the coil, but the coil section is under positive pressure and the air after it is nearly saturated.
- **Silencer after the fan:** the noise starts at the fan.
- **Fire damper at the outlet:** where the unit meets the duct that crosses a fire wall.

Real units vary: a pre-cool coil before the wheel, a second filter after the coil in hygienic units, a reheat coil after the cooling coil for tight humidity control. Each chapter says where its part sits.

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

**In one breath:** filters protect the wheel and the coil, the wheel shrinks the coil, the silencer follows the noise and the fire damper sits at the duct; draw-through puts the coil under suction and adds fan heat after it, blow-through pressurises the coil and removes the fan heat.

## Sizing the box: face velocity

The cross-section of a unit is set by how fast air may cross its most demanding section. The [[face velocity]] is the airflow divided by the face area:

:::formula Face velocity
$v = \dot V / A$

Typical limits: about 2.5 m/s at a cooling coil before droplets are carried off (Ch 9); about 2.5–3.5 m/s at an enthalpy wheel's face. Check every section at the same airflow.
:::

For 5.5 m³/s a coil at 2.5 m/s needs a face of 2.2 m². But a wheel carries **both** air streams, each through half its face, so at about 3 m/s it needs about $2 \times 5.5 / 3 \approx 3.7$ m² of wheel, a diameter of about 2.2 m. In a FAHU with a wheel, the wheel usually sets the height and width of the whole unit; the coil then runs at a comfortable 1.5 m/s or so. These limits are *typical* selection rules from makers' software, not fixed standards; the selection printout (Ch 15) states the values used.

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

**In one breath:** face velocity is airflow over face area; keep the coil near or below about 2.5 m/s, remember the wheel carries two streams, and in a FAHU with a wheel the wheel usually sets the box.

## Reading a unit: the GA drawing and the section list

Before any tender is priced, the maker's [[general arrangement drawing|general-arrangement-drawing]] (GA) and its section list tell you whether the unit fits the job. Read them in this order:

1. **Airflow and pressure:** design airflow, the [[external static pressure]] (ESP) the fan must give the ducts, and the internal losses the maker added (filters at mid-life or final pressure drop, wheel, coil wet, silencer).
2. **Sections in order**, with each length; check them against the specification's list.
3. **[[Handing|handing]]:** which side the coil connections, doors and drain sit on. Most makers define it looking in the direction of airflow, but not all do: check the drawing's own note.
4. **Overall size and service space:** a coil or a wheel slides out sideways, so leave about the unit's width clear on the service side.
5. **Split points and weights:** the unit ships in sections; each section's weight, length and lifting points go to the crane plan. A section wider or taller than about 2.3 m will not go through the door of a standard shipping container, and a high-cube container gives only about 2.6 m of door height (*typical* figures).
6. **Connections:** chilled-water sizes, drain size and position, electrical supply, and the duct openings with their sizes.

```ng-explain
id: ch01-explain-ga
prompt: On paper, list six things you check on a FAHU's GA drawing before you accept that it fits a rooftop, and say why handing is the one most often wrong.
lines: 5
```

**In one breath:** read a GA for airflow and ESP, the sections in order, the handing (by the drawing's own definition), the service space, the split points and weights for shipping and lifting, and the connections.

## Project file: the coastal hospital FAHUs

This is the project every chapter follows from tender to the first summer. **It is imagined, not a real job:** a 300-bed hospital on a Gulf coast, about 800 m from the sea. Four rooftop FAHUs, FAHU-01 to FAHU-04, each 5.5 m³/s of 100 % outdoor air, laid out as in the drawing above. Casing about 12 × 2.2 × 2.2 m. Summer design about 46 °C by day; humid nights about 34 °C with a dew point near 30 °C. Off-coil air about 12 °C.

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

**1 · Tender: reading the schedule.** The equipment schedule (our own wording of a typical one) gives *airflow 5.5 m³/s, ESP 400 Pa, ambient 46 °C DB / 29.5 °C WB, off-coil 12.5 °C DB / 12 °C WB, heat recovery wheel ≥ 70 %, max height 2.4 m*. Check it before you price. 46 °C with a 29.5 °C wet bulb is a dew point near 24 °C: the hot-day case. The humid-night case is missing, and on this coast it is the bigger coil load (about 450 kW against 390 kW unrecovered). Raise a tender query: *should the coil also be checked at a humid design condition?* State in the compliance line which case you selected at. Next, the ESP: confirm it is **external** only, because some schedules include the unit's own losses and some do not, and a 300 Pa misunderstanding changes the fan and the motor.

**2 · Submittal.** The consultant returns the selection *Revise and resubmit*: the wheel's efficiency is stated at a balanced airflow, but the exhaust is only 80 % of the supply on this job. Resubmit the wheel selection at the real airflows (Ch 8), and the coil at both ambient cases.

**3 · Factory.** The production GA shows the coil connections on the left; the plant layout needs them on the right. It is a handing mistake, caught only because someone checked the GA against the roof plan by the airflow arrow. Fixed in the factory, it costs a drawing; found on the roof, it costs weeks.

**4 · Delivery and storage.** Each FAHU ships in four sections; the wheel section is 2.2 m high and goes on a flat-rack rather than inside a container. Check each section against the packing list and its weight against the crane plan.

**5 · Installation.** Sections are lifted onto the roof curb and joined: frames bolted, gaskets between sections, the wheel section's two halves sealed. The service side must keep about 2.2 m clear for coil and wheel withdrawal: on this roof a duct riser was planned there and must move.

**6 · Start-up.** At commissioning the supply airflow is 12 % short. The duct system was built with more fittings than designed and the real ESP is higher. The fan speed is raised on the VFD, within the motor's margin (Ch 11).

**7 · First summer.** On humid nights the supply air leaves at 14 °C and wet, and the rooms feel clammy by morning. It is the tender's missing humid case: the coil and the chilled-water flow were sized for the hot afternoon only.

```ng-explain
id: ch01-explain-project
prompt: On paper, write the tender query you would raise about this project's ambient design condition, and the compliance line that states which case your selection covers.
lines: 4
```

**In one breath:** read the schedule for what is missing (the humid case on a coast, whether ESP is external), check handing against the roof plan by the airflow arrow, plan sections, crane and service space, and expect the first-summer complaint to be wet air on humid nights if the coil was sized only for the hot day.

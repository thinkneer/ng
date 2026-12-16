# Ch 5 · Air intake: louvres, sand traps and weather hoods

The air path starts outside the unit. Before a FAHU can clean or cool anything, its intake must let in 5.5 m³/s of air. It must keep out rain, birds, insects and as much sand as it can. And it must not draw in someone else's exhaust. In the Gulf one of these jobs matters most: taking the coarse sand out before it reaches the filters.

:::tip Three big ideas
1. **Slow air drops its sand.** A sand-trap louvre's efficiency falls steeply as face velocity rises. Speed, not the louvre's name, decides.
2. **Every rating holds only at a stated speed.** A louvre class or a sand efficiency means nothing without its velocity, its standard and its test sand.
3. **Clean air is a matter of place.** No louvre can clean air that is already dirty: keep intakes away from exhausts and flues.
:::

:::tip You need from earlier
- Airflow = velocity × area, and face velocity (Ch 0, *Air as a gas*; Ch 1, *Sizing the box: face velocity*)
- Fan pressure, and why every pascal costs power for life (Ch 0, *What a fan does*)
- The FAHU's sections and the project unit (Ch 1, *Project file*)
:::

## The puzzle: airflow lost in a month

First summer at the coastal hospital. In early June, all four FAHUs lose about 15 % of their airflow within a month. The pre-filters and bag filters were changed on schedule, and their pressure gauges read normal. The louvres look clean from the roof.

```ng-explain
id: ch05-guess
prompt: Before reading on, write your guess on paper. Where could a FAHU lose 15 % of its airflow if the filters read normal and the louvres look clean from outside?
lines: 3
```

Keep your guess. The project file at the end gives the answer.

**In one breath:** the intake is the first resistance the fan meets; anything added to it, seen or unseen, costs airflow.

## What an intake has to do

An outdoor-air intake has five jobs, and they pull against each other:

- **Keep out rain** and wind-driven water, which would wet the filters and grow mould.
- **Take out coarse sand** and dust before the filters.
- **Keep out birds, insects and litter** with mesh.
- **Add little pressure drop,** because the fan pays for every pascal for the life of the unit.
- **Take in clean air:** away from exhausts, cooling towers, kitchen flues, traffic and other units.

The first three want slow air, many blades and fine mesh. The fourth wants a big, open intake. The fifth is about where the intake sits, not what it is made of.

On a FAHU the intake is a **weather hood** on the inlet end, a **sand-trap louvre** panel or plenum on the unit, or a louvre in a wall feeding the unit through a duct.

```ng-explain
id: ch05-explain-jobs
prompt: In three lines, explain why slowing the air down helps with rain and sand but costs space, and why the intake's position matters as much as its blades.
lines: 3
```

**In one breath:** an intake keeps out water, sand, birds and insects, adds little pressure drop and takes in clean air; the first jobs want slow air and many blades, the pressure drop wants a big open face, and clean air is a question of where the intake sits.

## Weather louvres: water penetration and pressure drop

A **weather louvre** is a row of shaped horizontal blades. They turn the air and throw rain out. Its performance is tested to **EN 13030**: driven rain and wind are thrown at the louvre while air is drawn through at a range of face velocities. Two grades come out:

```ng-fill
id: ch05-fill-en13030
title: EN 13030 classes
cols: Class | Means
row: A | [[≥ 99 % of driven rain kept out]]
row: B | [[95–98.9 %]]
row: C | [[80–94.9 %]]
row: D | [[below 80 %]]
row: Ce class 1 | [[coefficient of entry 0.4 and above: excellent airflow]]
row: Ce class 4 | [[0.199 and below: poor airflow]]
```

**A class is only true at a stated face velocity.** "Class A2 up to 1 m/s" means A for water and 2 for airflow, at face velocities up to 1 m/s. At 2 m/s the same louvre may be class C.

The [[coefficient of entry|coefficient-of-entry]] $C_e$ links face velocity to pressure drop. Read it like this: the louvre behaves as if the air had to be sped up to $v/C_e$.

:::formula Louvre pressure drop
$\Delta p \approx \tfrac12 \rho \left(\dfrac{v}{C_e}\right)^2$

$v$ = face velocity (m/s), ρ ≈ 1.15 kg/m³. A low $C_e$ (a fussy, many-bladed louvre) costs pressure quickly: Δp grows with $v^2$.
:::

A louvre with $C_e$ = 0.15 costs about 26 Pa at 1 m/s. At 2 m/s it costs about 100 Pa: double the speed, four times the drop.

The [[free area]] of a louvre is the open area between the blades, a fraction of its face. A velocity "through the free area" is always higher than the face velocity. Check which one a selection uses.

```ng-numerical
id: ch05-num-dp
title: Louvre pressure drop
question: A louvre with $C_e$ = {{ce}} runs at a face velocity of {{v}} m/s. Find its pressure drop (ρ = 1.15 kg/m³).
var: ce | 0.12 | 0.40 | 0.01
var: v | 0.5 | 2.5 | 0.1
answer: 0.5*1.15*(v/ce)^2
unit: Pa
dp: 0
tol: 2
step: $v/C_e = {{v}}/{{ce}} = {{v/ce:2}}$ m/s
step: $\Delta p = 0.575 \times {{v/ce:2}}^2 =$ **{{0.575*(v/ce)^2:0}} Pa**
```

```ng-mnemonic
id: ch05-a1-rule
title: Reading a louvre class
trick: **Letter for water, number for air**, and both only **at a speed**
meaning: The letter (A best to D) is rain kept out; the number (1 best to 4) is airflow (coefficient of entry).
meaning: Both hold only up to the face velocity stated, e.g. A2 up to 1 m/s.
prompt: In "Class A2 up to 1 m/s", what do the A and the 2 mean?
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

EN 13030 test: rain at 75 L/h per m², driven by a 13 m/s wind, while air is drawn through at 0 to 3.5 m/s face velocity ([Designing Buildings, louvre specifications](https://www.designingbuildings.co.uk/wiki/Louvre_specifications)). Classes A–D and Ce 1–4: [H-V-C on EN 13030](https://www.h-v-c.com/weather-louvre-test-en-130130). Our sums: $0.575 \times (1/0.15)^2 \approx 26$ Pa; $0.575 \times (2/0.15)^2 \approx 102$ Pa.

</details>

**In one breath:** EN 13030 grades a louvre A–D for rain and 1–4 for airflow, always at a stated face velocity; the pressure drop is about $\tfrac12\rho(v/C_e)^2$, so it quadruples when the velocity doubles, and free-area velocity is not face velocity.

## Sand-trap louvres: how they catch sand

A [[sand trap louvre]] uses **vertical** channels instead of horizontal blades. Air weaves between two or more rows of U-shaped channels. Heavy sand grains cannot turn with the air. They hit the channels and slide down to drain holes at the foot.

<figure class="fig" id="ch05-sandtrap">
<svg viewBox="0 0 360 200" role="img" aria-label="Plan section of a two-row sand-trap louvre: air weaves between U-shaped vertical channels and sand is caught in the back-row channels" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M10,62 V88 H50 V62 M70,62 V88 H110 V62 M130,62 V88 H170 V62 M190,62 V88 H230 V62 M250,62 V88 H290 V62 M310,62 V88 H350 V62" class="u" stroke-width="2"/>
<path d="M40,100 V126 H80 V100 M100,100 V126 H140 V100 M160,100 V126 H200 V100 M220,100 V126 H260 V100 M280,100 V126 H320 V100" class="u" stroke-width="2"/>
<path d="M180,40 V94 H150 V178" class="flow" stroke="#E0B400" stroke-width="2"/>
<path d="M145,170 L150,178 L155,170" stroke="#E0B400" stroke-width="2"/>
<path d="M186,44 V112" stroke-dasharray="2 4"/>
<g fill="currentColor" stroke="none">
<circle cx="174" cy="118" r="2"/><circle cx="182" cy="120" r="2"/><circle cx="190" cy="117" r="2"/><circle cx="114" cy="119" r="2"/><circle cx="122" cy="117" r="2"/>
</g>
<path d="M10,146 H350" stroke-dasharray="1 3"/>
<g fill="currentColor" stroke="none">
<text x="14" y="26">Outside: air with sand</text>
<text x="14" y="194">Inside: to the unit</text>
</g>
</svg>
<figcaption>A two-row sand-trap louvre seen from above. Air (yellow) weaves around the channels; sand grains, too heavy to turn, fly straight on into the back-row channels and fall down them to drain holes at the foot. Mesh (dotted) sits on the inside face.</figcaption>
</figure>

```ng-figure
id: ch05-sandtrap-parts
title: Label the sand-trap louvre
svg: ref: notes#ch05-sandtrap
caption: Tap each pin; then cover the captions and explain the path of the air and of a sand grain.
part: 150, 76 | Front-row channel | Vertical U-channel; turns the air and catches some sand.
part: 180, 118 | Back-row channel with sand | Sand that cannot turn lands here and slides down to the drain holes.
part: 150, 164 | Air path | The air turns twice; the tighter the turns, the more sand is caught and the higher the pressure drop.
part: 300, 146 | Bird or insect mesh | On the inside face; insect mesh clogs fast with sand.
```

```ng-draw
id: ch05-draw-sandtrap
title: Draw the sand-trap louvre from above
svg: ref: notes#ch05-sandtrap
time: 4
```

**Why speed decides everything.** A grain follows the air if it can change direction quickly. That depends on its weight against the drag on it. One measure is its **[[settling velocity]]** in still air. For small grains, Stokes' law gives:

:::formula Stokes settling velocity
$v_t = \dfrac{\rho_p\, g\, d^2}{18\,\mu}$

$\rho_p$ ≈ 2650 kg/m³ (quartz sand), μ ≈ 1.85 × 10⁻⁵ Pa·s (air near 30 °C), $d$ in metres. Valid while the grain's Reynolds number stays below about 1, roughly $d$ < 60 µm.
:::

A 50 µm grain settles at about 0.2 m/s. A 10 µm particle settles at under 0.01 m/s. So a 10 µm particle follows the air through any louvre: only filters stop it (Ch 7). Sand on the move in a storm is mostly coarser, about 100 µm and up. Those grains are heavy enough to be flung out, **if the air is slow enough** for the channels to work.

One maker's data, tested to EN 13181, show how strongly speed matters:

- 0.5 m/s face velocity: **97.6 %** of the test sand caught;
- 1.3 m/s: **65.1 %**;
- 2.0 m/s: **34.2 %**.

The same louvre is an excellent sand trap or a poor one, depending only on how hard it is driven.

Two test standards are used: **EN 13181** (European) and **AMCA 500-L** (American). An efficiency figure means nothing without the standard, the test sand and the velocity. "95 %" at 0.5 m/s on coarse sand is not "95 %" at 1 m/s on fine sand.

```ng-numerical
id: ch05-num-settle
title: How fast does a grain settle?
question: Find the Stokes settling velocity of a quartz grain of {{d}} µm in air (ρp = 2650 kg/m³, μ = 1.85 × 10⁻⁵ Pa·s).
var: d | 5 | 60 | 5
answer: 2650*9.81*(d*1e-6)^2/(18*1.85e-5)
unit: m/s
dp: 4
tol: 2
step: $d^2 = ({{d}} \times 10^{-6})^2$ m²
step: $v_t = \dfrac{2650 \times 9.81 \times d^2}{18 \times 1.85 \times 10^{-5}} =$ **{{2650*9.81*(d*1e-6)^2/(18*1.85e-5):4}} m/s**
```

```ng-mnemonic
id: ch05-slow-sand
title: Sand traps and speed
trick: **Slow air, sand falls; fast air, sand flies**
meaning: Halve the face velocity and the louvre catches far more sand (one maker: 65 % at 1.3 m/s, 98 % at 0.5 m/s).
prompt: What happens to a sand-trap louvre's efficiency when the face velocity rises?
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

Efficiency against face velocity: [Colt sand-trap louvre data sheet](https://www.coltinfo.sg/files/pdf/Singapore/Sandtrap.pdf) (EN 13181). AMCA's certified sand-rejection ratings (Publication 511) use test sand of 74–699 µm at free-area velocities of 1 to 7 m/s ([AMCA, how to specify certified sand louvers](https://www.amca.org/assets/resources/public/pdf/How%20to%20Specify%20AMCA-Certified%20Sand%20Louvers.pdf)). Stokes: $2650 \times 9.81 \times (50 \times 10^{-6})^2 / (18 \times 1.85 \times 10^{-5}) \approx 0.20$ m/s; its Reynolds number is about 0.6, inside Stokes' range. "Mostly 100 µm and up" for sand that bounces along near the ground is the usual geomorphology picture; the fine dust in a storm varies a great deal, and only filters catch it.

</details>

**In one breath:** a sand-trap louvre flings heavy grains into vertical channels while the air turns; its efficiency falls steeply with face velocity (97.6 % at 0.5 m/s to 34 % at 2 m/s in one maker's data), fine dust passes any louvre, and an efficiency figure needs its standard, test sand and velocity.

## Sizing the intake: area against efficiency

Face velocity is airflow over face area. So the efficiency you want sets the area you need. For the project FAHU's 5.5 m³/s:

- at 1.3 m/s: about 4.2 m² of louvre, and only about 65 % of the sand caught;
- at 1.0 m/s: 5.5 m²;
- at 0.5 m/s: 11 m², and about 98 % caught.

The unit's inlet end is about 2.2 × 2.2 m: under 5 m². So a sand trap good enough for the Gulf rarely fits on the end of the unit. It needs a **louvre plenum**: a box on the inlet end with louvres on two or three sides and a closed top. Or a wall louvre feeding a duct.

The pay-off is in the filters. At 97.6 % the louvre passes 2.4 % of the sand it meets. At 65.1 % it passes 34.9 %: about **fourteen times** as much.

```ng-numerical
id: ch05-num-area
title: Louvre area for a face velocity
question: A FAHU takes {{V}} m³/s through a sand-trap louvre at a face velocity of {{v}} m/s. Find the louvre face area.
var: V | 2.0 | 8.0 | 0.5
var: v | 0.4 | 1.5 | 0.1
answer: V/v
unit: m²
dp: 1
tol: 2
step: $A = \dot V / v = {{V}} / {{v}}$
step: $A =$ **{{V/v:1}} m²**
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

Our arithmetic: $5.5/1.3 \approx 4.2$ m², $5.5/0.5 = 11$ m²; $34.9/2.4 \approx 14.5$. The efficiencies are the one maker's curve above; another louvre will differ.

</details>

**In one breath:** the efficiency you want sets the face velocity, and the velocity sets the area: a Gulf sand trap for 5.5 m³/s needs 5–11 m², usually a plenum, and the slower louvre sends many times less sand to the filters.

## Mesh, hoods, drains and materials

- **Bird mesh** (coarse, about 12 mm) on the inside face costs little pressure.
- **Insect mesh** (fine) clogs with sand and lint within weeks in the Gulf. If it is needed, put it where it can be reached and cleaned, and count it in the pressure drop.
- **Weather hoods** (rain cowls) turn the air through 90° or 180°. They keep out some rain, but catch little sand. A hood is not a sand trap.
- **Drains:** a sand trap must get rid of what it catches. Drain holes at the foot must stay open. Sealant or a flashing across them turns the louvre into a sand store.
- **Materials:** aluminium is standard, with painted or anodised finishes as options. On a coastal roof, choose the finish as for the skins (Ch 4), with stainless fixings.

```ng-explain
id: ch05-explain-mesh
prompt: In three lines, explain why an insect mesh added by maintenance staff can cut a FAHU's airflow within a month of a dusty season, and what you would do instead.
lines: 3
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

One maker lists alloy 1060A aluminium, mill finish as standard, with anodised, polyester powder or two-pack epoxy finishes, and stainless or painted galvanised steel as alternatives ([Colt sand-trap louvre data sheet](https://www.coltinfo.sg/files/pdf/Singapore/Sandtrap.pdf)). How fast insect mesh clogs depends on the mesh and the season; "weeks" is field experience, not a test result.

</details>

**In one breath:** bird mesh is cheap, insect mesh clogs; a weather hood keeps out rain but not sand; a sand trap must drain what it catches; and the louvre's finish and fixings follow the site's corrosion class.

## Where the intake sits

The best louvre cannot clean air that is already dirty. Keep the intake away from anything that discharges: the unit's own exhaust and its neighbours', toilet and kitchen extracts, cooling towers, generator flues, loading bays and roads.

ASHRAE 62.1 and local codes set minimum separation distances. Check the edition the project follows.

In the Gulf, think about the wind too. The [[shamal]] is the strong north-westerly that brings dust storms. An intake facing the prevailing dusty wind takes more sand. An exhaust upwind of an intake gets breathed back in.

```ng-explain
id: ch05-explain-position
prompt: On paper, sketch a rooftop with four FAHUs, each with an intake and an exhaust, and arrange them so that no unit breathes another's exhaust in a north-westerly wind. Mark the distances you would check.
lines: 4
```

**In one breath:** place intakes away from exhausts, towers, flues and roads, by at least the code's distances, with the prevailing dusty wind and neighbouring units in mind.

## Site walk

Stand beside a rooftop FAHU or a building's fresh-air louvre. Photos stay on your phone.

1. **Find the intake.** Horizontal blades (weather louvre) or vertical channels (sand trap)? A hood?
2. **Measure the louvre face** roughly with your arms. Divide the unit's airflow (from its name plate) by that area: what is the face velocity?
3. **Look at the foot** of the louvre. Are the drain holes open, or sealed or full of sand?
4. **Look behind the louvre** if you can. Is there mesh? Coarse or fine? Clean or caked?
5. **Turn round.** What is the nearest exhaust, flue or tower? Which way does the wind blow it?

```ng-explain
id: ch05-explain-walk
prompt: After your walk, write on paper the intake's face velocity, its likely sand efficiency, and the one thing you would change.
lines: 3
```

**In one breath:** at a real intake, name its type, estimate its face velocity, check the drains and the mesh, and look for the nearest exhaust.

## Project file: the coastal hospital FAHUs

The imagined project of Ch 1: four rooftop FAHUs, 5.5 m³/s each, 800 m from the sea, inlet end about 2.2 × 2.2 m.

**1 · Tender: reading the specification.** The intake clause (our wording of a typical one) asks for *two-stage sand-trap louvres, separation efficiency not less than 95 %, face velocity not more than 1.0 m/s, polyester-powder-coated aluminium, bird mesh*. Three traps:

- 95 % **to which standard, with which sand, at which velocity?** Ask, and state the test basis in the compliance line.
- 1.0 m/s for 5.5 m³/s is 5.5 m² of louvre. The end of the unit is under 5 m². So the offer needs an inlet **plenum** with louvres on three sides. It adds length, weight and roof space: price it, draw it, say so.
- Polyester powder on a coastal roof: ask for a coastal-grade system and stainless fixings (Ch 4).

**2 · Submittal.** The louvre maker's data show 86 % at 1.0 m/s (EN 13181). The consultant returns it. The options: a larger plenum at about 0.6 m/s, or a two-stage louvre that reaches 95 % at 1.0 m/s with more pressure drop. Either way, the louvre's drop goes into the fan selection as an internal loss, not into the ESP.

**3 · Factory.** The plenum is built by the louvre maker and bolted to the FAHU on site. The interface (flange, gasket, drain side) is agreed on a joint drawing, or the two parts will not meet.

**4 · Delivery and storage.** Louvre modules arrive with scratched coating at the corners. Touch up with the coating maker's kit before they go up.

**5 · Installation.** The installer runs a sealant bead along the foot of the louvres, closing the sand drains. And the plenum on FAHU-03 faces the exhaust of FAHU-02, four metres away. Clear the drains; turn the exhaust upward, and check every intake against every exhaust.

**6 · Start-up.** One of the three louvre faces on each plenum is blocked by a steel beam. The other two run at about 0.9 m/s instead of 0.6 m/s, and on the maker's curve the efficiency drops to roughly 80 %. The beam is moved.

**7 · First summer: the puzzle, solved.** After a complaint about moths, facilities staff added fine insect mesh behind the louvres, inside the plenums, in May. Nobody told the design team. Within a month the mesh was caked with fine sand and lint. The filter gauges could not see it: the mesh sits upstream of them. Each fan now met more resistance, so its operating point slid back along its curve, and the airflow fell about 15 %.

The fix: remove the mesh, or fit it in a cleanable frame, add it to the filter-change round, and count its clean and dirty drop in the fan selection. A pressure tapping across the plenum would have shown it in a day.

```ng-explain
id: ch05-explain-project
prompt: On paper, write the tender query and the compliance line for this project's intake clause (95 %, ≤ 1.0 m/s, PPC aluminium), including the plenum you are offering.
lines: 5
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

The 15 % and 86 % figures are imagined for this project; the "roughly 80 %" at 0.9 m/s is read from the shape of the one maker's curve cited above, not from a test. Why airflow falls with added resistance: the fan and system curves of Ch 0, *What a fan does*.

</details>

**In one breath:** pin down the efficiency's standard and velocity at tender, do the area sum and offer a plenum, put the louvre's drop into the fan selection, keep drains open and intakes away from exhausts, and treat any mesh added later as a filter that needs a gauge and a cleaning round.

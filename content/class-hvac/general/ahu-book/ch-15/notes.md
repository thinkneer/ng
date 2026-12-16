# Ch 15 · Selection and the data sheet

Chapters 2–14 walked the air through the casing, part by part. A real AHU is bought as a **selection**: a printout from the maker's software that states the airflow, every section's pressure drop, the coil and wheel performance, the fan's duty point, the power, the sound and the size. The consultant compares it with the specification; the contractor compares it with other offers; and the maker is held to it at the factory test and on site. This chapter reads a selection line by line, checks the fan duty from first principles, sets out what the certificates (Eurovent, AHRI) do and do not prove, shows how to write an honest [[technical compliance statement|technical-compliance-statement]], and lists the UAE approvals an AHU offer usually needs.

:::tip You need from earlier
- Section pressure drops: filters initial and final (Ch 7), wheel (Ch 8), wet coil (Ch 9), silencer (Ch 12)
- Fan efficiency, [[specific fan power|specific-fan-power]] and the one-fan-out point (Ch 11 of this book)
- Casing classes D, L, T or U, TB from EN 1886 (Ch 2 of this book)
- Density of air from the gas law, $\rho = p/(RT)$
:::

## What a selection printout contains

<aside class="side-note"><b>Side note:</b> no two makers' printouts look alike, and none is reproduced here. The layout below is our own; the lines in it are the ones almost every AHU selection carries.</aside>

A selection is a list of sections in airflow order, then a summary. Read it in the same order the air travels.

1. **Header: airflow and air state.** The design airflow, and the **condition it is stated at**: standard air (about 1.2 kg/m³), or the actual intake or fan condition. A printout that says only "5.5 m³/s" has not told you the mass of air.
2. **Box: casing.** Unit size (internal width × height), length, the **velocity through the casing**, panel thickness, insulation, skin, and the EN 1886 classes (with the edition) the maker claims for the casing.
3. **Each section:** its pressure drop, and for filters the **initial, design (mid-life) and final** drops. The wheel: effectiveness at a stated condition, both air-stream drops, the leakage (EATR) and the purge setting. The coil: entering and leaving air (dry-bulb and wet-bulb or humidity), load, rows, fins per inch, face velocity, **wet** air drop, water flow, water drop and leaving water temperature.
4. **Fan:** airflow, total pressure (internal + external), speed, absorbed and electrical power, efficiency, motor size and type, and for an array the number of fans and the one-fan-out point.
5. **Sound:** sound power level by octave band at the **inlet, outlet and casing radiated**, each named; an A-weighted total alone hides the low-frequency bands that carry along ducts.
6. **Summary:** total power, specific fan power, weight per section, the shipping splits, and the rating standard or certificate the figures come under.

<figure class="fig" id="ch15-sheet">
<svg viewBox="0 0 340 230" role="img" aria-label="Our own sketch of a selection printout's blocks in airflow order" fill="none" stroke="currentColor" stroke-width="1.4" font-size="11">
<rect x="10" y="10" width="320" height="30" rx="4"/>
<text x="20" y="30" fill="currentColor" stroke="none">Airflow 5.5 m³/s at ? kg/m³</text>
<rect x="10" y="50" width="100" height="70" rx="4"/>
<text x="18" y="68" fill="currentColor" stroke="none">Casing</text>
<text x="18" y="84" fill="currentColor" stroke="none">size, m/s</text>
<text x="18" y="100" fill="currentColor" stroke="none">EN 1886</text>
<rect x="120" y="50" width="100" height="70" rx="4"/>
<text x="128" y="68" fill="currentColor" stroke="none">Sections</text>
<text x="128" y="84" fill="currentColor" stroke="none">filters, wheel</text>
<text x="128" y="100" fill="currentColor" stroke="none">coil, silencer</text>
<rect x="230" y="50" width="100" height="70" rx="4" class="u"/>
<text x="238" y="68" fill="currentColor" stroke="none">Fan</text>
<text x="238" y="84" fill="currentColor" stroke="none">Pa, rpm, kW</text>
<text x="238" y="100" fill="currentColor" stroke="none">N+1 point</text>
<rect x="10" y="130" width="155" height="60" rx="4"/>
<text x="18" y="150" fill="currentColor" stroke="none">Sound Lw</text>
<text x="18" y="166" fill="currentColor" stroke="none">63 Hz … 8 kHz</text>
<rect x="175" y="130" width="155" height="60" rx="4"/>
<text x="183" y="150" fill="currentColor" stroke="none">Summary</text>
<text x="183" y="166" fill="currentColor" stroke="none">SFP, weight</text>
<path d="M10,205 H330" stroke="#E0B400" stroke-width="2"/>
<text x="20" y="222" fill="currentColor" stroke="none">certificate and rating standard</text>
</svg>
<figcaption>The blocks of an AHU selection in the order to read them (our own sketch).</figcaption>
</figure>

```ng-figure
id: ch15-sheet-parts
title: Reading a selection, block by block
svg: ref: notes#ch15-sheet
caption: Tap each block: what to check first.
part: 300, 26 | Air state | Ask at what density the airflow is stated.
part: 95, 112 | Casing | Velocity and EN 1886 classes with the edition.
part: 205, 112 | Sections | Filter drops at initial, design and final.
part: 315, 112 | Fan | Duty at final filters; one-fan-out point.
part: 140, 180 | Sound | Inlet, outlet and casing, by octave band.
part: 315, 180 | Summary | SFP and the certificate it rests on.
```

```ng-mnemonic
id: ch15-big-cold-fan
title: The reading order of a selection
trick: **A Big Cold Fan Sings**
meaning: **A**ir state → **B**ox (casing) → **C**oil and the other sections → **F**an → **S**ound, then the summary.
prompt: In what order do you read an AHU selection?
```

```ng-fill
id: ch15-fill-printout
title: Which line answers which question?
cols: Question | Line of the printout
row: How much air really moves? | [[airflow and its density basis]]
row: Will dust overload the fan? | [[filter final pressure drop]]
row: Will the coil carry water off? | [[coil face velocity]]
row: Will the room be quiet? | [[sound power by octave band, outlet]]
```

**In one breath:** read a selection in airflow order: air state and density, casing size and classes, each section's drop (filters at three states), the coil's wet performance, the fan duty and one-fan-out point, sound by band at named positions, then the summary and the certificate behind it.

## Checking the fan duty yourself

The fan line is where offers differ most and where mistakes cost most, so check it by hand.

**1 · Which pressure?** The fan must deliver the **total** of the [[external static pressure|external-static-pressure]] (the ducts, the outside louvre if not in the unit, terminal devices) and every internal section. The internal part changes with the filters. A selection at **clean** filters looks efficient on paper but cannot reach the airflow when the filters are dirty. Ask for the duty at the **final** filter drop, and the power at the **design** (mid-life) drop for energy. An example build-up for a FAHU like the project's, with filters half loaded:

| Item | Pa |
|---|---|
| Louvre and dampers | 65 |
| Pre-filter + bag filter | 275 |
| Wheel (supply side) | 150 |
| Wet coil | 200 |
| Fan inlet and outlet losses | 30 |
| Silencer | 80 |
| External ducts | 200 |
| **Total** | **1000** |

Filters at their final drop add about 100 Pa more: the fan is selected for **1100 Pa**.

**2 · At what density?** A fan moves volume; the building needs mass. With $\rho = p/(RT)$, air at 12 °C after the coil is about 1.24 kg/m³ and at 46 °C outdoors about 1.11 kg/m³. If the FAHU must deliver 6.3 kg/s, the fan (after the coil, draw-through) moves about **5.1 m³/s**, while the intake handles about **5.7 m³/s**. A selection at 5.5 m³/s "standard air" may be slightly generous at the fan and short at the intake louvre's velocity. The fix is not a fight; it is one line in the tender query: *state the airflow's density basis at the intake and at the fan.*

:::formula Air density from the gas law
$\rho = p / (R T)$

$R$ = 287 J/(kg·K), $T$ in kelvin; 101 325 Pa at 12 °C gives about 1.24 kg/m³.
:::

```ng-numerical
id: ch15-num-density
title: Volume at the fan for a given mass flow
question: A FAHU must deliver {{m}} kg/s of air. The fan sits after the coil, where the air is at {{T}} °C and 101 325 Pa. What volume flow does the fan move?
var: m | 4.0 | 8.0 | 0.1
var: T | 8 | 16 | 1
let: rho = 101325/(287*(T+273.15))
answer: m/rho
unit: m³/s
dp: 2
tol: 2
step: $\rho = 101\,325 / (287 \times ({{T}}+273.15)) = {{rho:3}}$ kg/m³
step: $q = m/\rho = {{m}} / {{rho:3}} =$ **{{m/rho:2}} m³/s**
```

**3 · Is the power believable?** Electrical power is the air power divided by the whole chain's efficiency (impeller, motor, drive):

:::formula Fan electrical power
$P = q \, \Delta p_t / \eta_{sys}$

$q$ in m³/s, $\Delta p_t$ in Pa gives watts; $\eta_{sys}$ from impeller to the supply terminals.
:::

For 5.5 m³/s at 1000 Pa and 0.60 overall, $P \approx 9.2$ kW. If a competing offer shows 6 kW for the same duty, its overall efficiency would be 0.92, which no fan, motor and drive chain reaches: one of its numbers is at a different state (clean filters, lower external pressure, standard air). The [[specific fan power|specific-fan-power]] ($P/q$, here about 1.7 kW per m³/s) is the quick comparison line.

:::tip Compare offers at the same duty
Before comparing two offers' power, put both at the same airflow, density, filter state and external pressure. Different states, not better fans, explain most "savings".
:::

**4 · One fan out.** For an array, the printout must show the remaining fans' point at the same airflow and the final filter drop (Ch 11): speed, power, and that the point is still inside each fan's curve.

**In one breath:** select the fan at the final filter drop and quote energy at the design drop; state the density basis, because mass is what cools the building; the power must follow from $q\,\Delta p/\eta$ with a believable efficiency; compare offers only at the same state; and an array needs its one-fan-out point on paper.

## The coil, wheel and sound lines

**The coil line** is where most "compliant" selections quietly miss the job. Check, against the spec and Ch 9–10:

- **Leaving air** stated as dry-bulb **and** moisture (wet-bulb, humidity ratio or dew point). A FAHU that meets 12 °C dry-bulb but leaves the air at 95 % RH has met the number and missed the purpose.
- **Face velocity** under the carryover limit for the fin type (the project: 1.8 m/s on hydrophilic fins), with an eliminator if above it.
- **Water side:** flow at the specified temperatures (the project: 5.5/13.5 °C, about 7.0 L/s), water pressure drop under the spec's limit, and tube velocity at part load (Ch 9).
- **Rows and fins:** an 8-row coil at 12 fins per inch may meet the duty but be hard to clean; the spec's maximums apply.

**The wheel line** must state effectiveness **at the design condition** (hot and humid outdoor, cool return), not at a European rating point, plus both air-stream drops, EATR and the purge (Ch 8).

**The sound line** must name the position and show the eight octave bands (Ch 11–12). Two warnings: "sound pressure at 1 m" is not sound power and depends on the room; and a figure "with silencer" must say which silencer.

```ng-compare
id: ch15-compare-states
title: Lines that hide a different state
cols: What it may hide | What to ask for
row: Fan power | clean filters, low ESP | power at design drop, duty at final drop
row: Coil duty | dry-bulb only | leaving dew point or humidity
row: Wheel effectiveness | a mild rating point | effectiveness at the design day
row: Sound | pressure at 1 m, A-weighted | power by octave band, named position
```

```ng-explain
id: ch15-explain-coil-line
prompt: A coil selection shows 12.0 °C leaving dry-bulb and nothing else for the air side. In three lines, say what is missing and why it matters for a FAHU.
lines: 3
```

```ng-mnemonic
id: ch15-same-state
title: Before you compare two offers
trick: **Same air, same dirt, same duct**
meaning: same airflow and density, same filter state, same external pressure; only then compare power and size.
prompt: What three things must match before comparing two AHU offers?
```

**In one breath:** a coil selection must state leaving moisture, face velocity, water flow and pressure drop; a wheel must be rated at the design day; sound must be power by octave band at named positions; and every number should be read for the state it was calculated at.

## What certificates prove

A selection is the maker's software talking. A **certificate** says an independent body has checked that the software's numbers match tests. Know what each one covers and what it does not.

**[[Eurovent Certified Performance|eurovent-certification]], AHU programme.** Covers the maker's selection software and casing performance under Eurovent's rating standard. Since 1 January 2016, certified AHUs also carry an **energy efficiency class** under Rating Standard RS 6/C/005-2016, with a new A+ class above A. The class rests on the air speed across the unit's cross-section, the heat recovery's thermal efficiency and pressure drop, and fan efficiency. Eurovent says a unit at the old A limit now rates C, and A+ needs at least 38 % more efficiency than the old A.

| Class | Max m/s | Min HR % |
|---|---|---|
| A+ | 1.4 | 83 |
| A | 1.6 | 78 |
| B | 1.8 | 73 |
| C | 2.0 | 68 |
| D | 2.2 | 63 |

*Air speed and heat-recovery efficiency criteria per class as published in the REHVA Journal; the classes also set heat-recovery pressure drops and fan efficiencies, and RS 6/C/005 says how the criteria combine. Read the certificate, not this table.*

The energy class is built on European conditions and on heat recovery: it says nothing about a Gulf FAHU's biggest energy user, the coil and the chilled water behind it. Use it to compare casings, velocities and fans; judge the coil yourself.

**AHRI (United States).** Two separate AHU programmes: **AHRI 430 / 431 (2020)** certifies central station AHU *supply fans* (fan speed and electrical power) for units above 250 Pa external static pressure; **AHRI 1350 / 1351 (2014)** certifies the *casing*: deflection, air leakage, thermal transmittance with and without leakage, and thermal bridging classes. AHRI casing classes are not EN 1886 classes; a spec written in EN 1886 terms is answered in EN 1886 terms, or the difference is declared.

```ng-fill
id: ch15-fill-certs
title: Which certificate covers what?
cols: Certificate | What it checks
row: Eurovent AHU programme | [[selection software, casing performance and the energy class]]
row: AHRI 430/431 | [[supply fan speed and electrical power]]
row: AHRI 1350/1351 | [[casing deflection, leakage, transmittance and bridging]]
```

:::tip A logo is not a certificate
A catalogue that carries a certification logo covers the ranges listed in the body's online directory, at the time listed. Check the model range in the directory; a custom unit outside it is not certified, however similar.
:::

**In one breath:** certificates check that the maker's numbers match tests; Eurovent covers software, casing and an energy class from 2016 (A+ to E, on velocity, heat recovery and fan efficiency), AHRI 430/431 covers fans and 1350/1351 casings; neither judges a Gulf coil, and only the directory says which models are covered.

## The technical compliance statement

The [[technical compliance statement|technical-compliance-statement]] (TCS) is the offer's line-by-line answer to the specification. It decides more contracts than the price, because a consultant can only approve what is written. Each clause gets one of three answers:

- **Comply:** the offer meets the clause as written, with the evidence (page of the selection, certificate, test report).
- **Deviate:** the offer differs; say how, and why it still serves the purpose (or that it does not, and the price effect).
- **Alternative:** a different solution offered beside the compliant one, priced separately.

Three habits separate a good TCS from a dangerous one:

1. **"Noted" is not an answer.** It reads as comply and gets enforced as comply.
2. **Turn vague clauses into checkable ones** in the TCS itself: "BACnet compatible" → "BTL-listed B-AAC on BACnet/IP" (Ch 14); "suitable for coastal environment" → "pre-painted GI with the EN 10169 corrosion (RC) and UV (Ruv) classes stated, above the plain RC3 system" (Ch 4).
3. **Declare the state of every number**: duty at final filter drop, coil leaving condition, wheel at design day, sound power by band.

```ng-mnemonic
id: ch15-cda
title: Three answers in a compliance statement
trick: **C-D-A, never N**
meaning: **C**omply (with evidence), **D**eviate (say how and why), **A**lternative (priced apart); **N**oted is not an answer.
prompt: What are the three honest answers to a specification clause?
```

```ng-explain
id: ch15-explain-tcs
prompt: On paper, write the TCS line for the clause "AHU energy class A to Eurovent" when your unit is Eurovent-certified class B at the project's velocity. Comply, deviate or alternative? Say what you would offer.
lines: 4
```

**In one breath:** every clause gets comply with evidence, deviate with reasons, or a priced alternative; never "noted"; vague clauses become checkable lines; and every number says the state it was calculated at.

## Approvals in the UAE

The certificates above are voluntary market labels. Projects in the UAE also need local approvals; which ones apply is decided by the authority for each project, so check the current list on the project. Three come up for AHUs:

- **Insulation and panels (Dubai).** Dubai Municipality requires a conformity certificate from the Dubai Central Laboratory for thermal insulation materials. A UAE panel maker's 2016 announcement of such a certificate for its pre-insulated panels lists the tests behind it: thermal conductivity (ASTM C 518) and fire reaction (EN 13501-1, EN ISO 11925-2). For an AHU, ask whether the **panel's insulation** holds a current certificate and attach it (Ch 3).
- **Fire safety items.** Fire and smoke dampers and their actuators are listed or approved through Civil Defence under the UAE Fire and Life Safety Code (Ch 13).
- **Green building rules.** Al Sa'fat in Dubai and Estidama in Abu Dhabi ask for fan power, heat recovery and condensate items (Ch 8, 10); the consultant's compliance sheet lists which clauses apply.

**[[The submittal|submittal]]** then gathers it all: selection printouts, GA drawings, the TCS, certificates, local approvals, material data (panel, skin, coil coating), wiring diagrams and the sequence (Ch 14), and the factory test plan (Ch 16).

```ng-explain
id: ch15-explain-approvals
prompt: In three lines, explain why a Eurovent certificate does not replace a Dubai Central Laboratory conformity certificate for the panel insulation.
lines: 3
```

**In one breath:** voluntary certificates prove performance; local approvals let the product be installed: in Dubai a Central Laboratory conformity certificate for insulation, Civil Defence approval for fire items, and the green rules' clauses; the authority sets the list for each project.

## Project file: the coastal hospital FAHUs

The imagined project of Ch 1: four rooftop FAHUs, 5.5 m³/s each, internal casing about 2.1 × 2.1 m, filters, enthalpy wheel at 75 %, two stacked coils, EC array 4 fans N+1.

**1 · Tender: reading the specification.** The clause (our wording of a typical one) asks for *Eurovent-certified AHUs of energy class A, maximum face velocity 2.5 m/s, fan power not exceeding 1.5 kW per m³/s, selection at 5.5 m³/s*. The traps:

- **Class A** needs heat recovery efficiency of at least 78 %; the wheel is 75 %. The casing velocity, $5.5/(2.1 \times 2.1) \approx$ **1.25 m/s**, is inside A+. So the class depends on the wheel, not the box: ask whether class A is required or a target.
- **1.5 kW per m³/s** at what state? At 1000 Pa and 60 % the unit needs about 1.7. Ask: at clean, design or final filters, and with what external pressure?
- **5.5 m³/s** at what density? Ask the basis at the intake and at the fan.

**2 · Submittal.** The first selection is at clean filters and standard air, showing 1.45 kW per m³/s "compliant". The consultant returns it: re-run at the design filter drop with the stated external pressure. The re-run shows 1.67. The TCS now says **deviate**, with the reason (100 % outdoor air, sand-trap louvre, two filter stages) and an alternative: a larger casing at a lower velocity and a 78 % wheel, priced.

**3 · Factory.** The witness test checks airflow, power and pressure against the **re-run** selection, not the first (Ch 16).

**4 · Delivery and storage.** The certificates and local approvals arrive in the submittal, but the shipping documents name a different panel insulation batch. The approval is checked to cover that batch's product.

**5 · Installation.** The external ducts are built with two more elbows than designed; the ESP grows by about 60 Pa. The fan has the margin because the duty was set at final filters, but the energy assumption changes.

**6 · Start-up.** Measured power at design airflow, after the TAB (Ch 16), is within 5 % of the re-run selection. The consultant accepts it.

**7 · First summer.** The client asks why the FAHUs use more power than "the brochure". The answer is in the TCS: the brochure was at clean filters and standard air.

```ng-explain
id: ch15-explain-project
prompt: On paper, write the tender query for this project's clause: class A, 1.5 kW per m³/s, 5.5 m³/s. Three numbered questions, one line each.
lines: 4
```

**In one breath:** the project's class depends on the wheel, not the casing; SFP and airflow need a stated state and density; a selection re-run at the design filter drop and declared as a deviation is what the factory test, the TAB and the client's questions are later measured against.

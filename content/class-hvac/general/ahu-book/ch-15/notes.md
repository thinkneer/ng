# Ch 15 · Selection and the data sheet

An AHU is bought as a **selection**: a printout from the maker's software. It states the airflow, each section's pressure drop, the coil, the fan, the power and the sound. This chapter teaches you to read one, check it by hand, and answer the specification honestly.

:::tip Three big ideas
1. **Every number has a state.** Airflow is at some density; fan power is at some filter state. Read the state before the number.
2. **Compare offers only at the same state:** same air, same dirt, same duct. Most "savings" are a different state, not a better fan.
3. **A certificate is not an approval.** A certificate checks the maker's numbers; a local approval lets you install the unit. You need both.
:::

:::tip You need from earlier
- Air density and the gas law (Ch 0, *Air as a gas*)
- Fan pressure and fan power (Ch 0, *What a fan does*)
- Dew point and why a FAHU must dry the air (Ch 0, *Moist air*)
- Filter drop from clean to final (Ch 7) and the one-fan-out point (Ch 11)
:::

## The puzzle: more power than the brochure

It is the first summer at the coastal hospital. The four FAHUs run well. The rooms are dry. But the facility manager is unhappy. The fans use about 15 % more power than the brochure promised.

Nothing is broken. The filters are not overdue. The fans run at their set speed.

```ng-explain
id: ch15-guess
prompt: Before reading on, write your guess on paper. Why would a healthy unit use more fan power than its brochure? Give two possible reasons.
lines: 3
```

Keep your guess. The project file at the end of this chapter gives the answer.

**In one breath:** a unit can work perfectly and still miss its paper numbers; the question is what state those paper numbers were calculated at.

## What a selection printout contains

No two makers' printouts look alike. But almost all carry the same blocks. Read them in the order the air travels.

1. **Air state.** The airflow, and the density it is stated at. "5.5 m³/s" alone does not tell you the mass of air.
2. **Box.** The casing's inside size, the air speed through it, the panel build, and the casing classes claimed (Ch 2).
3. **Sections.** Each section's pressure drop. Filters show three: clean, design (mid-life) and final.
4. **Fan.** Airflow, total pressure, speed, power, and for an array the one-fan-out point.
5. **Sound.** Sound power in eight octave bands, at the inlet, the outlet and through the casing.
6. **Summary.** Total power, [[specific fan power|specific-fan-power]], weights, shipping splits, and the certificate behind the numbers.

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
part: 95, 112 | Casing | Air speed and casing classes, with the edition.
part: 205, 112 | Sections | Filter drops at clean, design and final.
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
row: Will the coil throw off water? | [[coil face velocity]]
row: Will the room be quiet? | [[sound power by octave band, outlet]]
```

**In one breath:** read a selection in airflow order: air state, box, sections, fan, sound, summary; at each block, ask what state the number was calculated at.

## Checking the fan line by hand

The fan line is where offers differ most. Check it yourself in four steps.

**Step 1: which pressure?** The fan must push against everything: the ducts outside the unit (the [[external static pressure|external-static-pressure]]) plus every section inside. Filters get worse as they load. So:

- select the fan at the **final** filter drop, or it cannot reach its airflow late in the filters' life;
- quote energy at the **design** drop, the average over the filters' life.

An example build-up for a FAHU like the project's, filters half loaded:

| Item | Pa |
|---|---|
| Louvre and dampers | 40 |
| Pre-filter + bag filter | 180 |
| Wheel (supply side) | 130 |
| Wet coil | 160 |
| Fan inlet and outlet | 20 |
| Silencer | 70 |
| External (schedule ESP) | 400 |
| **Total** | **1000** |

At final filters add about 100 Pa. The fan is selected for **1100 Pa**.

**Step 2: at what density?** A fan moves volume. The building needs mass, because mass carries the heat and moisture. Density comes from the gas law:

:::formula Air density from the gas law
$\rho = p / (R T)$

$R$ = 287 J/(kg·K), $T$ in kelvin; 101 325 Pa at 12 °C gives about 1.24 kg/m³.
:::

Air after the coil, at 12 °C, is about 1.24 kg/m³. Outdoor air at 46 °C is about 1.11 kg/m³. So 6.3 kg/s is about **5.1 m³/s** at the fan but about **5.7 m³/s** at the intake. One line in the tender query fixes this: *state the airflow's density basis.*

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

**Step 3: is the power believable?** Electrical power is air power divided by the efficiency of the whole chain: impeller, motor and drive.

:::formula Fan electrical power
$P = q \, \Delta p_t / \eta_{sys}$

$q$ in m³/s and $\Delta p_t$ in Pa give watts.
:::

At 5.5 m³/s, 1000 Pa and 0.60, the power is about **9.2 kW**. Suppose a rival offer shows 6 kW for the "same" duty. That needs 0.92 efficiency. No fan chain reaches that. The rival's numbers are at another state.

**Step 4: one fan out.** For a fan array, the printout must show the other fans' point at full airflow and final filters (Ch 11).

```ng-mnemonic
id: ch15-same-state
title: Before you compare two offers
trick: **Same air, same dirt, same duct**
meaning: same airflow and density, same filter state, same external pressure; only then compare power and size.
prompt: What three things must match before comparing two AHU offers?
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

The pressure build-up is an illustration in our own numbers, consistent with the project values used since Ch 7 (about 1000 Pa at design, 1100 Pa at final filters, 0.60 overall). Densities are computed with $\rho = p/(RT)$, $R$ = 287 J/(kg·K), at 101 325 Pa. "About 0.65 at best" for a whole fan chain is a rule of thumb (good impeller × motor × drive); check a real selection.

</details>

**In one breath:** select the fan at final filters and quote energy at design; state the density basis, because mass does the cooling; power must follow from $q\,\Delta p/\eta$ with a believable efficiency; and an array needs its one-fan-out point.

## The coil, wheel and sound lines

These lines can look compliant and still miss the job.

**Coil.** Check four things:

- **Leaving air:** dry-bulb *and* moisture (dew point or humidity). A FAHU's job is dry air. 12 °C at 95 % RH has met a number and missed the purpose.
- **Face velocity:** under the limit for the fin type, so the coil does not throw water (Ch 9).
- **Water side:** flow, temperatures and pressure drop that fit the plant.
- **Rows and fins:** within the spec, so the coil can be cleaned.

**Wheel.** Effectiveness at the **design day**, not at a mild rating point. Also both air-stream drops, leakage and purge (Ch 8).

**Sound.** Sound **power**, by octave band, at a named position. "Sound pressure at 1 m" depends on the room. A figure "with silencer" must say which silencer.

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

**In one breath:** the coil line must show leaving moisture, face velocity and the water side; the wheel must be rated at the design day; sound must be power by band at a named position.

## What certificates prove

A selection is the maker's software talking. A **certificate** means an independent body checked that software against tests. Know what each one covers.

**[[Eurovent Certified Performance|eurovent-certification]].** Its AHU programme checks the maker's selection software and casing performance. Since 2016 it also gives an **energy class**, A+ to E. The class looks at three things: air speed through the unit, heat recovery, and fan efficiency.

| Class | Max m/s | Min HR % |
|---|---|---|
| A+ | 1.4 | 83 |
| A | 1.6 | 78 |
| B | 1.8 | 73 |
| C | 2.0 | 68 |
| D | 2.2 | 63 |

The class was built for Europe. It says nothing about a Gulf FAHU's biggest energy user: the coil and the chilled water behind it. Use it to compare casings and fans. Judge the coil yourself.

**AHRI (United States).** Two separate programmes. **AHRI 430/431** certifies AHU supply fans. **AHRI 1350/1351** certifies casings. AHRI casing classes are not EN 1886 classes.

```ng-fill
id: ch15-fill-certs
title: Which certificate covers what?
cols: Certificate | What it checks
row: Eurovent AHU programme | [[selection software, casing performance and the energy class]]
row: AHRI 430/431 | [[supply fan speed and electrical power]]
row: AHRI 1350/1351 | [[casing deflection, leakage, transmittance and bridging]]
```

:::tip A logo is not a certificate
A certificate covers the model ranges in the body's online directory. A custom unit outside that range is not certified, however similar it looks.
:::

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

- Eurovent Certification, *New energy efficiency classification for air handling units*: classes under Rating Standard RS 6/C/005-2016, applying from 1 January 2016; a new A+ class; a unit at the old A limit now rates C; A+ needs at least 38 % more efficiency than the old A. Criteria: fan efficiency, heat-recovery thermal efficiency and pressure drop, air speed across the cross-section.
- REHVA Journal, *The new Eurovent energy efficiency label for central ventilation units*: Table 1 gives the speed and heat-recovery values above, plus heat-recovery pressure drops (A+ 250 … D 170 Pa per airway) and reference fan efficiencies. How the criteria combine is set in RS 6/C/005: read the certificate, not this table.
- Eurovent Certification, *Programme focus: air handling units*: model box tests, a yearly check of the selection software, and one real unit per range compared with the software in an independent laboratory, retested every three years.
- AHRI programme pages: *Central Station Air-Handling Unit Supply Fans* (AHRI 430/431-2020: fan speed and electrical power; units above 250 Pa external static pressure) and *Central Station Air-Handling Unit Casings* (AHRI 1350/1351-2014: deflection, leakage, thermal transmittance with and without leakage, thermal bridging).

</details>

**In one breath:** certificates check that a maker's numbers match tests; Eurovent covers software, casing and an energy class, AHRI covers fans and casings separately; neither judges a Gulf coil, and only the directory says which models are covered.

## The technical compliance statement

The [[technical compliance statement|technical-compliance-statement]] (TCS) answers the specification clause by clause. A consultant can only approve what is written. So the TCS often decides the job. Each clause gets one of three answers:

- **Comply:** meets the clause, with evidence (page, certificate, test).
- **Deviate:** differs; say how, and why it still serves the purpose.
- **Alternative:** a different solution, priced separately.

Three habits make a good TCS:

1. **Never write "noted".** It reads as comply, and it is enforced as comply.
2. **Make vague clauses checkable.** "BACnet compatible" becomes "BTL-listed B-AAC on BACnet/IP" (Ch 14).
3. **State the state of every number.** Duty at final filters. Coil leaving dew point. Wheel at the design day.

```ng-mnemonic
id: ch15-cda
title: Three answers in a compliance statement
trick: **C-D-A, never N**
meaning: **C**omply (with evidence), **D**eviate (say how and why), **A**lternative (priced apart); **N**oted is not an answer.
prompt: What are the three honest answers to a specification clause?
```

```ng-explain
id: ch15-explain-tcs
prompt: On paper, write the TCS line for the clause "AHU energy class A to Eurovent" when your unit is Eurovent class B. Comply, deviate or alternative? Say what you would offer.
lines: 4
```

**In one breath:** every clause gets comply with evidence, deviate with reasons, or a priced alternative; never "noted"; vague clauses become checkable lines; every number states its state.

## Approvals in the UAE

Certificates are voluntary market labels. Projects in the UAE also need local approvals. The authority decides the list for each project, so check it every time. Three come up for AHUs:

- **Insulation (Dubai):** a conformity certificate from the Dubai Central Laboratory. Ask whether the panel's insulation holds a current one (Ch 3).
- **Fire items:** fire and smoke dampers approved through Civil Defence (Ch 13).
- **Green building rules:** Al Sa'fat in Dubai, Estidama in Abu Dhabi. They ask about fan power, heat recovery and condensate (Ch 8, 10).

[[The submittal|submittal]] then gathers everything: selections, drawings, the TCS, certificates, local approvals, material data, wiring, the written sequence (Ch 14), and the factory test plan (Ch 16).

```ng-explain
id: ch15-explain-approvals
prompt: In three lines, explain why a Eurovent certificate does not replace a Dubai Central Laboratory certificate for the panel insulation.
lines: 3
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

A UAE panel maker's press release of 22 March 2016 (Zawya) reports a Dubai Central Laboratory *Certificate of Product Conformity* for its pre-insulated panels, calls it a new Dubai Municipality requirement, and lists the tests: thermal conductivity to ASTM C 518, fire reaction to EN 13501-1 and EN ISO 11925-2. Which certificates an AHU's insulation needs on a project is the authority's decision; we did not find a published rule naming AHU casings.

</details>

**In one breath:** certificates prove performance; local approvals let the product be installed; in Dubai that means a Central Laboratory certificate for insulation, Civil Defence for fire items, and the green rules.

## Site walk

Take this chapter to a real AHU or FAHU and its paperwork. Photos stay on your phone.

1. **Find the name plate.** Note the airflow and the fan power on it. Is a density or a pressure stated?
2. **Find the filter pressure gauges.** Read them. Compare with the clean and final drops on the selection.
3. **Find the leaving-air test point after the coil.** Could you check the dew point there?
4. **Find the fan section.** Count the fans. Is there a backdraft damper on each?
5. **Find the submittal or O&M file.** Look for the selection printout. Does each number say its state?

```ng-explain
id: ch15-explain-walk
prompt: After your walk, write on paper the one number on the unit or its file that did not say what state it was at, and the question you would ask about it.
lines: 3
```

**In one breath:** at a real unit, match the name plate, the gauges and the file to the selection, and find one number that does not say its state.

## Project file: the coastal hospital FAHUs

The imagined project of Ch 1: four rooftop FAHUs, 5.5 m³/s each, inside casing about 2.1 × 2.1 m, wheel at 75 %, two stacked coils, four EC fans (N+1).

**1 · Tender.** The clause (our wording of a typical one) asks for *Eurovent class A, face velocity at most 2.5 m/s, fan power at most 1.5 kW per m³/s, airflow 5.5 m³/s*. The traps:

- **Class A** needs at least 78 % heat recovery. The wheel gives 75 %. The casing speed, $5.5/(2.1 \times 2.1) \approx$ **1.25 m/s**, is inside A+. So the wheel decides the class, not the box.
- **1.5 kW per m³/s** at what state? At 1000 Pa and 60 % the unit needs about 1.7.
- **5.5 m³/s** at what density?

**2 · Submittal.** The first selection uses clean filters and standard air. It shows 1.45 kW per m³/s, "compliant". The consultant returns it. The re-run at design filters shows 1.67. The TCS now says **deviate**, with reasons, plus a priced alternative: a larger casing and a 78 % wheel.

**3 · Factory.** The witness test checks power against the **re-run**, not the first selection (Ch 16).

**4 · Delivery and storage.** The panel insulation batch on the shipping papers differs from the submittal. The approval is checked to cover it.

**5 · Installation.** The ducts get two extra elbows. External pressure rises about 60 Pa. The fan copes, because it was selected at final filters.

**6 · Start-up.** Measured power after balancing (Ch 16) is within 5 % of the re-run.

**7 · First summer: the puzzle, solved.** The brochure figure was at clean filters and standard air, with the designed ducts. The real unit runs with filters at their design state and two extra elbows. Its power matches the re-run selection, which the TCS declared. Nothing is wrong with the fans.

```ng-explain
id: ch15-explain-project
prompt: On paper, write the tender query for this project's clause: class A, 1.5 kW per m³/s, 5.5 m³/s. Three numbered questions, one line each.
lines: 4
```

**In one breath:** the wheel, not the box, sets this project's class; fan power and airflow need a stated state and density; the declared re-run is what the factory test, the balancing and the client's question are measured against.

# Ch 7 · Filters for dust and sand

The louvre has taken out the coarse sand (Ch 5). The damper has let the air in (Ch 6). Now the filters take out what is left: fine sand, dust, smoke, and the small particles that harm lungs and foul coils. In a Gulf FAHU, the filters often decide the running cost and the complaints.

:::tip Three big ideas
1. **A filter is not a sieve.** Fibres catch particles by touch, and the hardest size to catch is about 0.1–0.3 µm.
2. **Ratings changed: think ISO 16890.** F7 and F9 are old EN 779 classes with no exact match; ask for ePM1, ePM2.5 or ePM10 with a percentage.
3. **Life = dust it can hold ÷ dust it receives.** Dirtier air means shorter life, so let the gauge, not the calendar, decide.
:::

:::tip You need from earlier
- Fan power from airflow and pressure (Ch 0, *What a fan does*)
- Filter bypass and the F classes of EN 1886 (Ch 2, *Leakage and filter bypass*)
- What a louvre can and cannot catch (Ch 5, *Sand-trap louvres*)
:::

## The puzzle: five months promised, two delivered

First summer at the coastal hospital. The filter supplier's sales sheet promised about five months between main-filter changes. In practice the pre-filters are changed every three weeks during the shamal weeks, and the main filters at about two months. The filters are the ones offered, fitted correctly, with no bypass.

```ng-explain
id: ch07-guess
prompt: Before reading on, write your guess on paper. If nothing is wrong with the filters, how can the real life be less than half the promised one?
lines: 3
```

Keep your guess. The project file at the end gives the answer.

**In one breath:** a filter's life is not a property of the filter alone; this chapter shows what else it depends on.

## What the filters are there for

A FAHU's filters do three jobs at once:

- **Protect the equipment.** The wheel's fine channels (Ch 8) and the wet coil (Ch 9) foul with dust. Once fouled, they lose capacity and gain pressure drop.
- **Protect the people.** Fine particles (PM2.5 and PM1) reach deep into the lungs. A FAHU is the building's first filter against outdoor pollution.
- **Keep the system clean.** Dust in ducts and on diffusers becomes a hygiene problem.

So a FAHU usually has **two stages:**

- a **pre-filter** (ISO Coarse or ePM10) that takes the bulk of the dust mass cheaply;
- a **main filter** (ePM2.5 or ePM1) that takes the fine particles.

Hospitals add **[[HEPA|hepa-filter]]** filters (EN 1822 classes such as H13 and H14) at operating-theatre or isolation-room terminals, not usually in the FAHU.

```ng-explain
id: ch07-explain-jobs
prompt: In three lines, say why a FAHU has a cheap pre-filter in front of an expensive main filter, rather than one very good filter.
lines: 3
```

**In one breath:** filters protect the wheel and coil, the people and the ducts; a cheap pre-filter takes the bulk of the dust, an ePM1 or ePM2.5 main filter takes the fine particles, and HEPA belongs at hospital terminals.

## How a fibre catches a particle

A filter's gaps are far bigger than most particles it stops. Particles are caught when they **touch a fibre,** in three main ways:

<figure class="fig" id="ch07-mechanisms">
<svg viewBox="0 0 360 200" role="img" aria-label="Three filtration mechanisms around a fibre: impaction of a large particle, interception of a mid-sized particle following a streamline, and diffusion of a tiny particle" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<circle cx="200" cy="100" r="26" class="uf" fill-opacity="0.25"/>
<path d="M20,60 C120,60 150,40 200,30 S300,60 340,60" stroke-dasharray="4 3"/>
<path d="M20,100 C120,100 150,72 200,70 S300,100 340,100" stroke-dasharray="4 3"/>
<path d="M20,140 C120,140 150,160 200,168 S300,140 340,140" stroke-dasharray="4 3"/>
<path d="M30,100 L172,100" class="u" stroke-width="2"/>
<circle cx="172" cy="100" r="6" fill="currentColor"/>
<circle cx="196" cy="71" r="3.5" fill="currentColor"/>
<path d="M30,150 L60,146 L80,156 L104,144 L126,158 L150,146 L170,160 L184,124" stroke="#E0B400" stroke-width="1.5"/>
<circle cx="184" cy="124" r="2" fill="currentColor"/>
<g fill="currentColor" stroke="none">
<text x="186" y="104">fibre</text>
<text x="230" y="190">air flows left to right</text>
</g>
</svg>
<figcaption>Air streamlines (dashed) bend round a fibre. A large particle cannot turn and hits it (impaction); a mid-sized one following a streamline grazes it (interception); a tiny one wanders across streamlines (yellow) until it touches it (diffusion).</figcaption>
</figure>

```ng-figure
id: ch07-mechanisms-parts
title: Label the three mechanisms
svg: ref: notes#ch07-mechanisms
caption: Tap each pin; then say which mechanism wins for 5 µm, 0.5 µm and 0.05 µm particles.
part: 150, 100 | Impaction | Large or fast particles (several µm and up) cannot follow the bend and hit the fibre.
part: 214, 60 | Interception | A particle on a streamline passing within one radius of the fibre touches it.
part: 120, 158 | Diffusion | Tiny particles (well under 0.1 µm) jiggle by Brownian motion until they touch a fibre.
part: 228, 126 | Fibre | Glass or synthetic; finer fibres catch more and cost more pressure.
```

- **Impaction** grows with particle size and air speed.
- **Diffusion** grows as particles get smaller and air slower.
- **Interception** sits between.

Between them is a gap. Particles around **0.1–0.3 µm** are too small to impact and too big to diffuse well. That is the **[[most penetrating particle size]].** It is why HEPA filters are tested near it.

Synthetic media often carry an electrostatic charge. It helps in this range when new, and fades in use. So ISO 16890 rates filters after removing the charge: the rating is what you can count on.

```ng-mnemonic
id: ch07-big-hit-small-wander
title: Which mechanism?
trick: **Big ones hit, middle ones graze, small ones wander**
meaning: Impaction for large particles, interception for mid-sized, diffusion for tiny; the gap between is the most penetrating size, about 0.1–0.3 µm.
prompt: Which particle sizes get through a fibre filter most easily?
```

```ng-explain
id: ch07-explain-mpps
prompt: In three lines, explain why a filter can catch most 5 µm and most 0.03 µm particles but fewer 0.2 µm ones.
lines: 3
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

ISO 16890 removes the charge with isopropanol vapour before the discharged test ([REHVA Journal on ISO 16890](https://rehva.eu/rehva-journal/chapter/en-iso-168902016-new-global-standard-links-filtration-performance-to-outdoor-air-pollution)). The three mechanisms and the most penetrating size are standard aerosol physics.

</details>

**In one breath:** fibres catch particles by impaction (big), interception (middle) and diffusion (tiny); around 0.1–0.3 µm none works well; electrostatic help fades, so ISO 16890 rates filters discharged.

## ISO 16890 and the old EN 779 classes

**[[ISO 16890|iso-16890]]** grades a filter by how much of three particle fractions it removes:

- **ePM1:** particles of 0.3–1 µm;
- **ePM2.5:** 0.3–2.5 µm;
- **ePM10:** 0.3–10 µm.

A filter joins a group only if it removes at least 50 % of that fraction. A filter below 50 % on ePM10 is **ISO Coarse,** and only its arrestance (by mass) is given. The result reads as group plus percentage, in 5 % steps: *ePM1 70 %*.

The older **EN 779** (G1–G4, M5–M6, F7–F9) tested at one size and has been withdrawn. But Gulf specifications still say *F7* or *F9.* There is no exact conversion: an old F7 could be ePM2.5 50–65 % or ePM1 50–65 %. So when a clause says F7, ask which ISO group and percentage the consultant means.

```ng-fill
id: ch07-fill-iso
title: ISO 16890 groups
cols: Group | Fraction | To qualify
row: ePM1 | [[0.3–1 µm]] | [[≥ 50 % (minimum efficiency)]]
row: ePM2.5 | [[0.3–2.5 µm]] | ≥ 50 % (minimum efficiency)
row: ePM10 | [[0.3–10 µm]] | [[≥ 50 % (average efficiency)]]
row: ISO Coarse | arrestance only | [[ePM10 below 50 %]]
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

Groups and the 50 % rule (for ePM1 and ePM2.5 the minimum of charged and discharged efficiency must reach 50 %): [REHVA Journal](https://rehva.eu/rehva-journal/chapter/en-iso-168902016-new-global-standard-links-filtration-performance-to-outdoor-air-pollution); [MANN+HUMMEL ISO 16890 guide](https://airfiltration.mann-hummel.com/content/dam/website/mann-hummel/air-filtration/documents/further-documents-for-website/filter-classification/complete-iso16890-guide.pdf). EN 779 tested at 0.4 µm. The F7 example: [MANN+HUMMEL on Eurovent 4/21](https://airfiltration.mann-hummel.com/en-uk/insights/filter-classification/eurovent-4-21.html).

</details>

**In one breath:** ISO 16890 rates filters as ePM1, ePM2.5 or ePM10 with a percentage (at least 50 % to qualify), or ISO Coarse by arrestance; EN 779's F7 and F9 have no exact match, so ask for the ISO group and percentage.

## Filter types, frames and seals

```ng-compare
id: ch07-types
title: AHU filter types
cols: Typical class | Where
row: Panel (flat or pleated) | ISO Coarse to ePM10 | pre-filter; cheap, small dust capacity
row: Bag (pocket) | ePM10 to ePM1 | main filter; deep pockets hold a lot of dust
row: Rigid box or V-bank | ePM2.5 to ePM1 | main filter; compact, no pockets to collapse
row: HEPA (EN 1822) | H13, H14 | hospital terminals, cleanrooms
```

**The filter is only as good as the way it is held.** Filters sit in a **holding frame** with gaskets and clamps. They slide in from the side on rails, or fit from the front in a frame bank. Air takes the easy way round a poorly sealed filter: Ch 2 showed a 90 % filter with 6 % bypass passing half as much dust again.

Check the gaskets, the clamps, and the ends of side-loading rails. Bags must not touch each other or the coil.

Each filter section needs a **differential pressure gauge,** and for the BMS a pressure switch or transmitter. The pressure drop tells you the filter is loading. It is the signal to change it.

```ng-explain
id: ch07-explain-frame
prompt: In three lines, explain why a side-loading filter bank with a 10 mm gap at the end of its rails can turn an ePM1 70 % filter into something much worse.
lines: 3
```

**In one breath:** panels pre-filter, bags and rigid V-banks do the fine work, HEPA sits at hospital terminals; the frame and gaskets decide whether the rating reaches the air, and every bank needs a gauge and a switch for the BMS.

## Pressure drop, dust and energy

A clean filter has an **initial** pressure drop. As it loads with dust, the drop rises to the **final** drop chosen for changing it.

Through clean media the air flows slowly between fibres. So the drop grows roughly **in step with velocity,** not with its square. A bank with more face area runs slower, with less drop, and holds more dust before it reaches its final value.

The fan pays for the drop the whole time:

:::formula Filter energy
$E = \dfrac{\dot V \, \overline{\Delta p}\, t}{\eta_{fan}}$

$\overline{\Delta p}$ = average pressure drop over the filter's life, roughly (initial + final)/2 if it rises steadily. This is the idea behind the Eurovent 4/21 energy classes.
:::

For 5.5 m³/s and a fan efficiency of 0.6, every 100 Pa of average drop costs about 0.9 kW. That is about **8 000 kWh a year** of continuous running. Raising the final drop from 250 to 400 Pa to change filters less often usually costs more in energy than it saves in filters.

**Dust and life.** A filter's life is its [[dust-holding capacity]] divided by the dust it receives:

$$\text{life} = \frac{\text{dust capacity}}{\text{concentration} \times \text{airflow}}$$

Say the main bank holds 3.6 kg before its final drop, and the air reaching it carries 150 µg/m³. At 5.5 m³/s it collects about 71 g a day: about **50 days.** A pre-filter that takes 60 % of that dust stretches it to about **125 days.** And pre-filters are cheap.

```ng-numerical
id: ch07-num-energy
title: What a filter's pressure drop costs
question: A FAHU moves {{V}} m³/s through filters with an average pressure drop of {{dp}} Pa. With a fan efficiency of 0.6, find the energy for 8 760 h.
var: V | 2.0 | 8.0 | 0.5
var: dp | 100 | 400 | 25
answer: V*dp/0.6*8760/1000
unit: kWh
dp: 0
tol: 2
step: $P = {{V}} \times {{dp}} / 0.6 = {{V*dp/0.6:0}}$ W
step: $E = {{V*dp/0.6:0}} \times 8760 / 1000 =$ **{{V*dp/0.6*8760/1000:0}} kWh**
```

```ng-numerical
id: ch07-num-life
title: How long a filter lasts
question: A filter bank holds {{m}} g of dust before its final pressure drop. Air at {{V}} m³/s reaches it carrying {{c}} µg/m³. How many days does it last?
var: m | 1000 | 6000 | 200
var: V | 2.0 | 8.0 | 0.5
var: c | 50 | 400 | 25
answer: m/(c*1e-6*V*86400)
unit: days
dp: 0
tol: 2
step: Dust a day $= {{c}} \times 10^{-6} \times {{V}} \times 86\,400 = {{c*1e-6*V*86400:1}}$ g
step: Life $= {{m}} / {{c*1e-6*V*86400:1}} =$ **{{m/(c*1e-6*V*86400):0}} days**
```

```ng-mnemonic
id: ch07-gauge-not-calendar
title: When to change a filter
trick: **The gauge, not the calendar**
meaning: Change at the design final pressure drop read on the gauge; in a dust storm that may be weeks, in a clean month much longer.
prompt: What should decide when a FAHU filter is changed?
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

Our sums: $5.5 \times 100 / 0.6 \approx 917$ W, × 8 760 h ≈ 8 030 kWh; $150 \times 10^{-6} \times 5.5 \times 86\,400 \approx 71$ g a day; $3600/71 \approx 50$; with 60 % caught first, $3600/28.5 \approx 126$ days. The 3.6 kg capacity and 150 µg/m³ are example values, not one product. The energy formula is the idea behind the Eurovent 4/21 energy classes. The linear drop is Darcy's law for slow flow through a porous medium.

</details>

**In one breath:** pressure drop rises from initial to final as dust loads; it grows about in step with velocity, so more filter area means less drop and longer life; 100 Pa of average drop at 5.5 m³/s costs about 8 000 kWh a year, and a cheap pre-filter can more than double the main filter's life.

## Site walk

Stand beside an AHU's filter section. Photos stay on your phone.

1. **Read the filter label** through the door or viewport. ISO 16890 group and percentage, or an old F class?
2. **Read the pressure gauge** on each stage. Note the design final drop if it is marked.
3. **Look at the clean side** of the main filters. Any dust streaks at the edges?
4. **Check the holding frame:** gaskets, clamps, gaps at the ends of the rails.
5. **Find the filter log** or ask the technician: how often are filters changed, and why then?

```ng-explain
id: ch07-explain-walk
prompt: After your walk, write on paper each filter stage's class and pressure drop, and whether the change interval is set by the gauge or by the calendar.
lines: 3
```

**In one breath:** at a real filter section, read the labels and gauges, look at the clean side and the frame, and find out what decides each change.

## Project file: the coastal hospital FAHUs

The imagined project of Ch 1: four rooftop FAHUs, 5.5 m³/s each, sand-trap plenums in front (Ch 5).

**1 · Tender: reading the specification.** The filter clause (our wording of a typical one) asks for *pre-filters G4, final filters F9 bag type, differential pressure gauges*. Four traps:

- **G4 and F9 are EN 779 classes,** withdrawn. Ask for the ISO 16890 groups meant. Offer, for example, ISO Coarse 65 % and ePM1 80 %, and state that basis.
- Behind a coarse pre-filter, the main filter does most of the dust work. Offer an **ePM10 pre-filter** as an alternative, with the life sum that justifies it.
- No final pressure drop is given. State initial and final drops for each stage. The fan must still give its airflow at the final drop.
- Holding frames: ask for front-loading frames with gaskets and clamps.

**2 · Submittal.** The bag filter offered is ePM1 55 %, called "F9 equivalent". The consultant wanted a high-efficiency hospital filter. Resubmit with an ePM1 80 % rigid filter, and its higher pressure drop. The ePM10 pre-filter alternative is not taken up.

**3 · Factory.** Check the holding frames: gaskets fitted, a clamp on every filter, and the frame's bypass class on the certificate.

**4 · Delivery and storage.** Filters ship separately, boxed, and stay boxed and dry until the unit is ready.

**5 · Installation.** Construction-stage filters protect the coil while the building is dusty. A **clean set is fitted at handover.** One gauge tube is connected backwards and reads zero; it is swapped.

**6 · Start-up.** Commissioning records each stage's initial drop. FAHU-02's main filter reads 40 Pa less than the others: a bag torn in transit. Replaced.

**7 · First summer: the puzzle, solved.** The sales sheet's five months assumed fairly clean air, about 50 µg/m³ reaching the main filter, with no pre-filter credit. Check: $3.6\text{ kg} \div (50 \times 10^{-6} \times 5.5 \times 86\,400) \approx 150$ days.

During the shamal weeks, the fine dust that passes the louvres was several times that. Take about 300 µg/m³ at the pre-filter, which catches 60 %:

- the main filter receives about 120 µg/m³: $3.6 \div 0.057 \approx$ **63 days;**
- a pre-filter holding about 1.5 kg collects about 86 g a day: about **17 days.**

Nothing was wrong with the filters. The promise was made for other air. The lessons: ask what dust concentration any life claim assumes; size filter area and the pre-filter for local dust; and let the gauge decide.

```ng-explain
id: ch07-explain-project
prompt: On paper, write the compliance line for this project's filter clause (G4 pre-filter, F9 bag, gauges), converting it to ISO 16890 groups and stating the initial and final pressure drops.
lines: 5
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

The concentrations (50 and 300 µg/m³) and the 1.5 kg pre-filter capacity are imagined for this project, to show the arithmetic. Real dust levels in Gulf cities vary widely by season and storm; for a real project use local air-quality monitoring data. Our sums: $50 \times 10^{-6} \times 475\,200 \approx 23.8$ g a day; $3600/23.8 \approx 151$; $120 \times 10^{-6} \times 475\,200 \approx 57$ g; $180 \times 10^{-6} \times 475\,200 \approx 86$ g; $1500/86 \approx 17$.

</details>

**In one breath:** convert EN 779 classes to ISO 16890 at tender, give the final drops and frames, prove the efficiency at submittal, fit a clean set at handover, and judge any filter life by the dust it will really meet.

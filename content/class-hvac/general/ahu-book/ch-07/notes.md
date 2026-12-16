# Ch 7 · Filters for dust and sand

After the louvre has taken out the coarse sand (Ch 5) and the damper has let the air in (Ch 6), the filters take out what is left: fine sand, dust, smoke and the small particles that harm lungs and foul coils. In a Gulf FAHU the filters are the section that most often decides the running cost and the complaints: too coarse and the coil and the rooms get dirty; too fine without a good pre-filter and they block in weeks; badly sealed and a fine filter does the work of a coarse one.

:::tip You need from earlier
- Pressure drop and fan power, $P = \dot V \Delta p / \eta$ (HVAC Mastery Ch 28)
- Flow through porous media and Darcy's idea that slow flow gives a drop proportional to velocity (HVAC Mastery Ch 5)
- Filter bypass and the F classes of EN 1886 (Ch 2 of this book)
- What a louvre can and cannot catch (Ch 5 of this book)
:::

## What the filters are there for

A FAHU's filters do three jobs at once:

- **Protect the equipment:** the wheel's fine channels (Ch 8) and the wet coil (Ch 9) foul quickly with dust, and once fouled they lose capacity and gain pressure drop for good.
- **Protect the people:** fine particles (PM2.5 and PM1) reach deep into the lungs; a FAHU is the building's first and biggest filter against outdoor pollution.
- **Keep the system clean:** dust in ducts and on diffusers becomes a hygiene and cleaning problem.

So a FAHU usually has **two stages**: a **pre-filter** (coarse or ePM10 class) that takes the bulk of the dust mass cheaply, and a **main filter** (an ePM1 or ePM2.5 class) that takes the fine particles. Hospitals add **[[HEPA|hepa-filter]]** filters at the operating theatre or isolation room terminals (EN 1822 classes, such as H13 and H14), not usually in the FAHU itself.

```ng-explain
id: ch07-explain-jobs
prompt: In three lines, say why a FAHU has a cheap pre-filter in front of an expensive main filter, rather than one very good filter.
lines: 3
```

**In one breath:** filters protect the wheel and coil, the people and the ducts; a cheap pre-filter takes the bulk of the dust mass, an ePM1 or ePM2.5 main filter takes the fine particles, and HEPA belongs at hospital terminals.

## How a fibre catches a particle

A filter is not a sieve: its gaps are far bigger than most of the particles it stops. Particles are caught when they touch a fibre, in three main ways:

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

Impaction grows with particle size and air speed; diffusion grows as particles get smaller and air slower; interception sits between. Between them is a gap: particles around **0.1–0.3 µm** are too small to impact and too big to diffuse well. That is the **[[most penetrating particle size]]**, and it is why HEPA filters are tested near it. Synthetic media often carry an electrostatic charge that helps in this range when new and fades in use; ISO 16890 tests filters after removing the charge with isopropanol vapour, so the rating is the efficiency you can count on ([REHVA Journal on ISO 16890](https://rehva.eu/rehva-journal/chapter/en-iso-168902016-new-global-standard-links-filtration-performance-to-outdoor-air-pollution)).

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

**In one breath:** fibres catch particles by impaction (big), interception (middle) and diffusion (tiny); around 0.1–0.3 µm none works well, the most penetrating size; electrostatic help fades, so ISO 16890 rates filters discharged.

## ISO 16890 and the old EN 779 classes

**[[ISO 16890|iso-16890]]** grades a filter by how much of three particle fractions it removes, weighted by real outdoor-air size distributions: **ePM1** (0.3–1 µm), **ePM2.5** (0.3–2.5 µm) and **ePM10** (0.3–10 µm). A filter is placed in a group only if it removes at least 50 % of that fraction (for ePM1 and ePM2.5, the **minimum** of the charged and discharged efficiency must exceed 50 %); a filter below 50 % on ePM10 is **ISO Coarse**, and only its arrestance (by mass) is given ([REHVA Journal](https://rehva.eu/rehva-journal/chapter/en-iso-168902016-new-global-standard-links-filtration-performance-to-outdoor-air-pollution); [MANN+HUMMEL ISO 16890 guide](https://airfiltration.mann-hummel.com/content/dam/website/mann-hummel/air-filtration/documents/further-documents-for-website/filter-classification/complete-iso16890-guide.pdf)). The result is written as group plus percentage in 5 % steps: *ePM1 70 %*.

The older **EN 779** (G1–G4, M5–M6, F7–F9) tested at one size, 0.4 µm, and has been withdrawn, but Gulf specifications still say *F7* or *F9*. There is no exact conversion: one maker notes that an old F7 could be *ePM2.5 50–65 %* or *ePM1 50–65 %* ([MANN+HUMMEL on Eurovent 4/21](https://airfiltration.mann-hummel.com/en-uk/insights/filter-classification/eurovent-4-21.html)). So when a clause says F7, ask for the ISO 16890 group and percentage the consultant means.

```ng-fill
id: ch07-fill-iso
title: ISO 16890 groups
cols: Group | Fraction | To qualify
row: ePM1 | [[0.3–1 µm]] | [[≥ 50 % (minimum efficiency)]]
row: ePM2.5 | [[0.3–2.5 µm]] | ≥ 50 % (minimum efficiency)
row: ePM10 | [[0.3–10 µm]] | [[≥ 50 % (average efficiency)]]
row: ISO Coarse | arrestance only | [[ePM10 below 50 %]]
```

**In one breath:** ISO 16890 rates filters as ePM1, ePM2.5 or ePM10 with a percentage (at least 50 % to qualify, discharged), or ISO Coarse by arrestance; EN 779's F7/F9 tested one size and has no exact match, so convert a clause by asking for the ISO group and percentage.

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

The filter is only as good as the way it is held. Filters sit in a **holding frame** with gaskets and clamps, slid in from the side on rails, or fitted from the front in a frame bank. Air takes the easy way round a poorly sealed filter, and Ch 2 showed what that does: a 90 % filter with 6 % bypass passes half as much dust again. Check the gasket, the clamps, and that the rails leave no gap at the ends of a side-loading bank. Bags must not touch each other or the coil downstream, or they lose area and flap.

Each filter section needs a **differential pressure gauge** (an inclined manometer or a dial gauge) and, for the BMS, a **differential pressure switch or transmitter**: the pressure drop is how you know the filter is loading, and it is the signal to change it.

```ng-explain
id: ch07-explain-frame
prompt: In three lines, explain why a side-loading filter bank with a 10 mm gap at the end of its rails can turn an ePM1 70 % filter into something much worse.
lines: 3
```

**In one breath:** panels pre-filter, bags and rigid V-banks do the fine work, HEPA sits at hospital terminals; the holding frame and gaskets decide whether the filter's rating reaches the air, and every bank needs a pressure gauge and a switch for the BMS.

## Pressure drop, dust and energy

A clean filter has an **initial** pressure drop; as it loads with dust the drop rises until it reaches the **final** pressure drop chosen for changing it. Through clean media the flow between fibres is slow and viscous, so the pressure drop grows roughly **in proportion to velocity** (Darcy), not with its square: a filter bank with more face area runs at a lower velocity and a lower drop, and it holds more dust before reaching its final value.

The fan pays for the pressure drop the whole time. Over a period $t$ the energy is

:::formula Filter energy
$E = \dfrac{\dot V \, \overline{\Delta p}\, t}{\eta_{fan}}$

$\overline{\Delta p}$ = average pressure drop over the filter's life, roughly (initial + final)/2 if it rises steadily. This is the idea behind the Eurovent 4/21 energy classes.
:::

For 5.5 m³/s and a fan efficiency of 0.6, every 100 Pa of average filter drop costs about 0.9 kW, about **8 000 kWh a year** in continuous running. Choosing a final pressure drop of 400 Pa instead of 250 Pa to stretch the change interval often costs more in energy than it saves in filters.

**Dust and life.** A filter's life is its [[dust-holding capacity]] divided by the dust it receives. Suppose the main filter bank (nine bags) holds 3.6 kg of dust before it reaches its final drop, and the air reaching it carries 150 µg/m³. At 5.5 m³/s it collects about 71 g a day: about **50 days**. A pre-filter that takes 60 % of that dust mass stretches the main filter to about **125 days**, and pre-filters are cheap. In the dust-storm season both numbers shrink; the pressure gauge, not the calendar, should decide.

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

**In one breath:** pressure drop rises from initial to final as dust loads; through clean media it grows about linearly with velocity, so more filter area means less drop and longer life; every 100 Pa of average drop at 5.5 m³/s costs about 8 000 kWh a year, and a cheap pre-filter can more than double the main filter's life.

## Project file: the coastal hospital FAHUs

The imagined project of Ch 1: four rooftop FAHUs, 5.5 m³/s each, sand-trap plenums in front (Ch 5).

**1 · Tender: reading the specification.** The filter clause (our wording of a typical one) asks for *pre-filters G4, final filters F9 bag type, differential pressure gauges*. The traps:

- **G4 and F9 are EN 779 classes**, withdrawn. Ask for the ISO 16890 groups intended; offer, for example, *ISO Coarse 65 % pre-filter* and *ePM1 80 % bag filter*, and state that these are the offer's basis.
- F9 behind a G4 in a Gulf FAHU: the bag filter does most of the dust work. Offer an **ePM10 pre-filter** stage instead of a coarse one, or as an alternative, with the life calculation that justifies it.
- No final pressure drop is given. State the design initial and final drops for each stage, and put the average in the fan selection; the fan must still give its airflow at the final drop.
- The holding frames: the clause is silent; ask for front-loading frames with gaskets and clamps for the main filter, because side rails leak.

**2 · Submittal.** The consultant returns it: the bag filter is ePM1 55 %, which the maker called "F9 equivalent". The clause meant a high-efficiency hospital filter. Resubmit with an ePM1 80 % rigid filter and its higher pressure drop.

**3 · Factory.** At the witness test, check the holding frames: gaskets fitted, clamps on every filter, and the filter bypass class (F9 under EN 1886, about 0.5 %) on the certificate for this frame type.

**4 · Delivery and storage.** Filters ship separately, boxed, and must stay boxed and dry until the unit is ready. Fitting them for the building's construction stage fills them with site dust before handover.

**5 · Installation.** Construction-stage filters are fitted to protect the coil while the building is still dusty, then **replaced with a clean set at handover**. The pressure-gauge tubes are fitted but one is connected backwards and reads zero.

**6 · Start-up.** Commissioning records initial pressure drops for each stage. FAHU-02's main filter reads 40 Pa less than the others: a bag has torn in transit and the air is taking the easy way. Replace it.

**7 · First summer.** After the shamal weeks, pre-filters are changed every three weeks and main filters at about two months. The facilities team asks for longer intervals; the answers are in Ch 5 (slow the louvre) and here (an ePM10 pre-filter stage and more filter area), not in a higher final pressure drop.

```ng-explain
id: ch07-explain-project
prompt: On paper, write the compliance line for this project's filter clause (G4 pre-filter, F9 bag, gauges), converting it to ISO 16890 groups and stating the initial and final pressure drops.
lines: 5
```

**In one breath:** convert EN 779 classes to ISO 16890 groups at tender and state the basis, give the final pressure drops and frames, prove the efficiency at submittal, keep filters boxed until handover and fit a clean set then, and judge change intervals by pressure drop, louvre speed and pre-filter class.

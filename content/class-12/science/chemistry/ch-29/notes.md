# Practical · Record, viva and exam day

Everything you learnt at the bench now has to show in a few hours. The marks: volumetric analysis 8, salt analysis 8, content-based experiment 6, project 4, record and [[viva]] 4. The practical window is **1 January to 13 February 2027**, and your school fixes the date.

:::tip You need from earlier
- **The two [[titrations|titration]]:** Ch 11 to Ch 13.
- **[[Salt analysis|salt-analysis]], start to finish:** Ch 14 to Ch 20.
- **Content-based experiments:** Ch 21 to Ch 27.
- **Your [[investigatory project|investigatory-project]]:** Ch 28.
:::

## The record

A record is not a copy of the manual. It is proof that you did the work, on that day, with those numbers. Follow your school's format. This layout fits most of them.

```ng-figure
id: rx-page
title: One experiment, two pages
svg:
<svg viewBox="0 0 350 250" role="img" aria-label="An open record book: diagram and table on the plain left page, the write-up on the ruled right page" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M175,16V236"/><path d="M175,16C130,6 60,8 14,16V236C60,228 130,226 175,236C220,226 290,228 336,236V16C290,8 220,6 175,16"/><text x="92" y="34" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">plain page</text><text x="256" y="34" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">ruled page</text><path d="M70,46V92M80,46V92M70,92L74,100V106M80,92L76,100V106"/><path d="M70,58H80" stroke-width="1"/><path d="M68,112V120L58,138H92L82,120V112"/><path d="M63,130H87" stroke="#E0B400" stroke-width="2"/><rect x="30" y="154" width="130" height="58"/><path d="M30,168H160M30,183H160M30,198H160M73,154V212M116,154V212" stroke-width="1"/><text x="52" y="165" text-anchor="middle" font-size="10" fill="currentColor" stroke="none">start</text><text x="95" y="165" text-anchor="middle" font-size="10" fill="currentColor" stroke="none">end</text><text x="138" y="165" text-anchor="middle" font-size="10" fill="currentColor" stroke="none">used</text><text x="192" y="54" text-anchor="start" font-size="12" fill="currentColor" stroke="none">Aim</text><path d="M230,52H304" stroke-width="1" stroke-opacity="0.45"/><text x="192" y="76" text-anchor="start" font-size="12" fill="currentColor" stroke="none">Theory</text><path d="M246,72H322" stroke-width="1" stroke-opacity="0.45"/><path d="M246,81H304" stroke-width="1" stroke-opacity="0.45"/><text x="192" y="104" text-anchor="start" font-size="12" fill="currentColor" stroke="none">Steps</text><path d="M236,100H322" stroke-width="1" stroke-opacity="0.45"/><path d="M236,109H322" stroke-width="1" stroke-opacity="0.45"/><path d="M236,118H304" stroke-width="1" stroke-opacity="0.45"/><text x="192" y="140" text-anchor="start" font-size="12" fill="currentColor" stroke="none">Working</text><path d="M250,136H322" stroke-width="1" stroke-opacity="0.45"/><path d="M250,145H322" stroke-width="1" stroke-opacity="0.45"/><path d="M250,154H304" stroke-width="1" stroke-opacity="0.45"/><rect x="192" y="168" width="130" height="22" stroke="#E0B400" stroke-width="2.4"/><text x="257" y="183" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">Result + unit</text><text x="192" y="212" text-anchor="start" font-size="12" fill="currentColor" stroke="none">Errors</text><path d="M238,208H322" stroke-width="1" stroke-opacity="0.45"/><path d="M238,217H304" stroke-width="1" stroke-opacity="0.45"/></svg>
caption: Left: what you saw and drew. Right: what you say about it.
part: 112, 78 | Diagram | Pencil, labelled, on the plain side.
part: 144, 140 | Observation table | Units in the headings; no overwriting.
part: 334, 146 | Calculation | One full working, not only the answer.
part: 334, 180 | Result | A sentence with a number and a unit.
```

```ng-draw
id: draw-record-page
title: Rule your own model spread
svg: ref: notes#rx-page
time: 5
```

```ng-fill
id: rx-record-check
title: Would this lose a mark?
cols: In the record | Write instead
row: "10 ml" as a burette reading | [[10.0 mL: one decimal place]]
row: One column headed "volume" | [[initial, final and volume used]]
row: "A white precipitate, so chloride" | [[observation in one column, inference in the next]]
row: "Pb²⁺ confirmed" after one clue | [["may be present" until the confirming test]]
row: A reading changed with whitener | [[one neat line through it, the new one beside it]]
row: "Result: 0.0204" | [[molarity of KMnO₄ = 0.0204 mol L⁻¹]]
```

Keep what you **saw** apart from what you **concluded**: a white [[precipitate]] is an observation, "chloride" is an [[inference]].

Finish each page in the week you do the experiment. In January you will not remember which salt gave the green flame.

**In one breath:** Diagram and table on the plain side, words and working on the ruled side, a unit in every result, and a signature every week.

## Errors: say them well

"Human error" says nothing. An examiner wants the **cause** and its **size**: the [[end point|end-point]] was passed by one drop, or the [[meniscus]] was read from above ([[parallax]]).

```ng-fill
id: rx-error-words
title: Vague words, exam words
cols: Do not write | Write
row: "Human error" | [[overshot the end point by a drop, 0.05 mL]]
row: "The solution was wrong" | [[crystals had lost water, so the solution was too strong]]
row: "Weighing mistake" | [[balance reads to 0.01 g, and I weighed twice]]
row: "The salt did not work" | [[too little acid, so the group II sulphide came late]]
row: "Heat was lost" | [[the beaker is not insulated, so ΔT is too small]]
```

A mass by difference needs **two** weighings, so the uncertainty counts twice. That is why a tiny sample is a poor sample.

:::formula Error in a mass by difference
$$\%=\frac{2\times\text{least count}}{\text{mass taken}}\times100$$

[[Least count|least-count]] and mass in the same unit. Take more substance and the [[percentage error|percentage-error]] falls.
:::

```ng-numerical
id: rx-weighing-error
title: How good is this weighing?
question: You weigh {{m:2}} g of crystals by difference on a balance that reads to 0.01 g. Find the largest percentage error in the mass.
var: m | 0.40 | 2.00 | 0.10
answer: 2/m
unit: %
dp: 1
tol: 4
step: Two weighings: $2\times0.01=0.02$ g
step: $\dfrac{0.02}{ {{m:2}} }\times100=$ **{{2/m:1}} %**
```

[[Random errors|random-error]] scatter both ways, so repeat and take [[concordant readings|concordant-readings]]. A [[systematic error|systematic-error]] pushes every reading the same way, so repeating will not reveal it. Look for the cause.

```ng-compare
id: rx-two-errors
title: Two kinds of error
cols: Random | Sys­tematic
row: Example | judging the pink | burette tip not filled
row: Sign | titres scatter | titres agree, all wrong
row: Cure | repeat | find it, remove it
```

:::tip Agreement is not truth
Three titres of 9.8 mL prove that you are careful. They do not prove that the oxalic acid was weighed correctly.
:::

**In one breath:** Name the cause, give its size, and say which way it pushed the answer.

## Viva bank

Cover the right side, answer aloud in **one sentence**, then tap. Five words come up almost every time, so be able to define them: [[primary standard|primary-standard]], [[standard solution|standard-solution]], [[self-indicator]], [[group reagent|group-reagent]] and [[original solution|original-solution]]. There is more in the Quick lines of Ch 11 to Ch 28.

```ng-fill
id: rx-viva-titration
title: At the burette
cols: The examiner asks | One-sentence answer
row: Which is the primary standard here? | [[oxalic acid or Mohr's salt: pure, stable, weighed directly]]
row: Why not weigh KMnO₄ directly? | [[it is never quite pure; it slowly gives MnO₂]]
row: Why no indicator? | [[permanganate's own pink shows the end]]
row: Why heat with oxalic acid but not with Mohr's salt? | [[the first is slow when cold; heat lets air oxidise Fe²⁺]]
row: Why dilute H₂SO₄? | [[it gives H⁺ and is not itself oxidised or oxidising]]
row: Molarity or molality: which changes with temperature? | [[molarity, because volume changes]]
row: Why does the pink fade after a while? | [[air and dust slowly reduce the last trace]]
```

```ng-fill
id: rx-viva-salt
title: At the salt
cols: The examiner asks | One-sentence answer
row: Why conc. HCl for the flame test? | [[it makes chlorides, which turn to vapour easily]]
row: Why is NH₄⁺ tested first, on the solid? | [[ammonium salts are added later as reagents]]
row: Why add NH₄Cl before NH₄OH? | [[to keep OH⁻ low, so only group III comes down]]
row: What decides the order of the groups? | [[solubility products: the least soluble fall first]]
row: Why boil off H₂S before group III? | [[so that sulphides do not come down too early]]
row: Why add a drop of conc. HNO₃ then? | [[to change Fe²⁺ back to Fe³⁺]]
row: Why not test chloride with HCl in the tube? | [[you would find the chloride you added]]
```

```ng-fill
id: rx-viva-content
title: At the third experiment
cols: The examiner asks | One-sentence answer
row: What is a sol? | [[solid particles, 1–1000 nm, spread in a liquid]]
row: What does the vanished cross measure? | [[the time to form one fixed amount of sulphur]]
row: What is Rf (chromatography)? | [[distance moved by the spot ÷ distance moved by the solvent]]
row: Why is ΔH of neutralisation the same for strong acids and bases? | [[the reaction is always H⁺ + OH⁻ → H₂O]]
row: Does the Zn–Cu cell voltage rise if Cu²⁺ is diluted? | [[no, it falls: Q grows]]
row: Why recrystallise? | [[impurities stay behind in the cold solvent]]
row: Aldehyde or ketone: which test? | [[Tollens' or Fehling's: only the aldehyde reacts]]
```

:::tip When you do not know
Say what you do know, then stop. "I am not sure, but I would test it with a known sample beside it" is a chemist's answer. A confident guess is not.
:::

```ng-explain
id: rx-what-if
prompt: The examiner asks, "What would happen to your titre if you had rinsed the conical flask with oxalic acid?" Answer in two lines, with the reason.
lines: 2
answer: The titre would be too high. Drops of oxalic acid left in the flask add to the 10 mL from the pipette, so more permanganate is needed.
```

**In one breath:** One sentence, one reason, and a number or an equation where you can.

## Check the answer before you trust it

You can estimate a titre **before** you open the tap. If the slip says that the oxalic acid is 0.05 M and the permanganate is about 0.02 M, then 10 mL of acid needs about 10 mL.

:::formula Expected titre with oxalic acid
$$V_2=\frac{2M_1V_1}{5M_2}$$

1 = oxalic acid, 2 = permanganate. For Mohr's salt it is $V_2=\dfrac{M_1V_1}{5M_2}$.
:::

```ng-numerical
id: rx-expected-titre
title: Predict the titre
question: 10.0 mL of {{M1}} M oxalic acid is titrated with permanganate of about {{M2}} M. What titre do you expect?
var: M1 | 0.03 | 0.06 | 0.005
var: M2 | 0.01 | 0.02 | 0.005
answer: 2*M1*10/(5*M2)
unit: mL
dp: 1
tol: 2
step: $2M_1V_1=5M_2V_2$
step: $V_2=\dfrac{2\times{{M1}}\times10}{5\times{{M2}} }=$ **{{2*M1*10/(5*M2):1}} mL**
```

```ng-fill
id: rx-sense-check
title: Does this make sense?
cols: You got | First thing to check
row: Titre 2 mL when you expect 10 | [[the flask: was the pipette filled to the mark?]]
row: Brown liquid instead of pink | [[acid: too little, or the flask went cold]]
row: White salt, but copper found | [[the salt again: Cu²⁺ salts are usually blue]]
row: No cation in any group | [[NH₄⁺, which is in no group]]
row: Two cations found | [[incomplete precipitation of the first]]
```

**In one breath:** Estimate first, measure second, and let colour and common sense check the result.

## The day itself

Schools usually give about three hours; go by your own notice. The trick is that Chemistry has **waiting** in it: water heats, solids settle, filters drip. Good students write while something else happens.

<figure class="fig" id="rx-day">
<svg viewBox="0 0 344 236" role="img" aria-label="Three hours as bars: reading, titration, salt analysis, experiment and checking, with the water bath hot throughout" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M62.0,30V210" stroke-width="1" stroke-opacity="0.25"/><text x="62.0" y="22" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">0</text><path d="M104.0,30V210" stroke-width="1" stroke-opacity="0.25"/><text x="104.0" y="22" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">30</text><path d="M146.0,30V210" stroke-width="1" stroke-opacity="0.25"/><text x="146.0" y="22" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">60</text><path d="M188.0,30V210" stroke-width="1" stroke-opacity="0.25"/><text x="188.0" y="22" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">90</text><path d="M230.0,30V210" stroke-width="1" stroke-opacity="0.25"/><text x="230.0" y="22" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">120</text><path d="M272.0,30V210" stroke-width="1" stroke-opacity="0.25"/><text x="272.0" y="22" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">150</text><path d="M314.0,30V210" stroke-width="1" stroke-opacity="0.25"/><text x="314.0" y="22" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">180</text><rect x="62.0" y="38" width="14.0" height="24" class="uf" fill-opacity="0.55"/><rect x="76.0" y="72" width="70.0" height="24" class="uf" fill-opacity="0.55"/><rect x="146.0" y="106" width="84.0" height="24" class="uf" fill-opacity="0.55"/><rect x="230.0" y="140" width="49.0" height="24" class="uf" fill-opacity="0.55"/><rect x="279.0" y="174" width="35.0" height="24" class="uf" fill-opacity="0.55"/><text x="111.0" y="88" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">titration</text><text x="188.0" y="122" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">salt analysis</text><text x="227.2" y="156" text-anchor="end" font-size="12.5" fill="currentColor" stroke="none">experiment</text><text x="276.2" y="190" text-anchor="end" font-size="12.5" fill="currentColor" stroke="none">check and sign</text><text x="78.8" y="54" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">slip, tables, plan</text><path d="M69.0,208H279.0" stroke="#E0B400" stroke-width="5"/><text x="174.0" y="226" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">water bath kept hot</text><text x="8" y="22" text-anchor="start" font-size="12" fill="currentColor" stroke="none">min</text></svg>
<figcaption>One way to spend 180 minutes. This plan is ours, not a rule: change it to suit your slip. The viva fits in when you are called.</figcaption>
</figure>

```ng-draw
id: draw-day-plan
title: Rule your own plan
svg: ref: notes#rx-day
time: 4
```

```ng-steps
id: rx-day-steps
title: In this order
step: Read the **whole slip**. Put the **water bath on** now.
step: Write aims, equations and **empty tables** while the water heats.
step: **Titration first**, while your hands are fresh: one rough run, then two or three that agree.
step: **Salt:** look, heat, flame and the ammonia test. Then the anion, then the groups.
step: **Third experiment:** start whatever must stand (a filter, a chromatogram) before you write.
step: Record each observation **as you see it**, in ink, on the answer sheet.
step: Results with units, a last look at the slip, clean the bench, collect the signature.
```

```ng-mnemonic
id: rx-paani
title: What starts first?
trick: *Paani pehle, phir pipette*
meaning: Water bath on **first**, then the pipette. It heats while you write and measure.
prompt: What do you switch on before you touch the pipette on practical day?
```

```ng-fill
id: rx-while
title: Use the waiting
cols: While this happens | You do this
row: The water bath heats | [[write aims, equations and empty tables]]
row: The oxalic acid flask warms | [[fill and read the burette]]
row: A precipitate settles | [[write the observation; do the flame test]]
row: A filter drips | [[work out the molarity]]
row: The chromatogram climbs | [[draw the diagram]]
```

```ng-mnemonic
id: rx-carry
title: What to carry
trick: **A** **G**ood **R**ecord **P**leases
meaning: **A**pron or lab coat, **G**oggles, **R**ecord (signed), **P**roject file, with the admit card on top.
prompt: What four things go in the bag for the Chemistry practical?
```

:::tip Two titres that do not agree
Do not change a number. Do one more run, slowly near the end, and use the two that agree within 0.1 mL. Changed readings are easy to see and hard to explain.
:::

:::tip Safety is watched too
Goggles on, hair tied back, sandals at home. Smell gases by fanning a little towards you. Acid goes into water, never water into acid. If anything splashes, wash with plenty of water and tell the teacher at once.
:::

```ng-explain
id: rx-stuck
prompt: With 40 minutes left, your salt still has no cation. In three lines, write what you do.
lines: 3
answer: I start the third experiment so that its marks are safe. While it runs I repeat the ammonia test on the solid salt and the flame test on a clean wire, because these take two minutes and catch the cations I could have missed. Then I report the anion, every group I have shown to be absent, and only what I have proved.
```

**In one breath:** Slip, water bath, tables, titration, salt, experiment, signature; write while things heat, settle and drip.

# Ch 10 · Drain pans, traps and condensate

The project coil pulls about 185 litres of water out of the air every hour on a humid night (Ch 9). That water must leave the unit completely, every hour, while the fan tries to suck air up the drain. When it does not, the pan overflows, water reaches the fan, insulation soaks, and a warm, wet pan grows slime in a hospital's air path. The pan and its trap are cheap parts with expensive failures.

:::tip Three big ideas
1. **A trap is a manometer.** In a draw-through unit its water column must out-pull the fan's suction, measured with dirty filters.
2. **A pan must empty itself.** Slope, a flush outlet and length past the coil; any water that stands, grows.
3. **A dry trap is no trap.** It starts dry and can dry out again; prime it and check it.
:::

:::tip You need from earlier
- Humidity ratio and condensate (Ch 0, *Moist air*; Ch 0, *What a coil does to air*)
- Pressure as a column of water: 1 mm of water ≈ 9.81 Pa (Ch 0, *What a fan does*)
- Draw-through and blow-through (Ch 1, *The order of the sections, and why*)
- The base frame and the water column (Ch 2, *The base frame and what stands on it*)
:::

## The puzzle: the flood after a quiet week

The hospital's first year. After a week of mild, dry weather in spring, the first humid night comes. Next morning, FAHU-02's coil section is flooded. Water has run along the floor of the fan section. The trap is the right size, the pan is sloped, and the drain pipe is clear. The other three units are dry.

```ng-explain
id: ch10-guess
prompt: Before reading on, write your guess on paper. How can a correctly sized trap and a clear drain let a pan flood, and why after a dry week?
lines: 3
```

Keep your guess. The project file at the end gives the answer.

**In one breath:** a trap works only while it holds water; this chapter shows how much it must hold and why.

## How much water arrives

The water a coil removes is a mass balance on the vapour: what comes in with the air, minus what leaves with it.

:::formula Condensate rate
$\dot m_c = \dot m_a\,(w_{on} - w_{off})$

$w$ in kg water per kg dry air. 1 kg of condensate ≈ 1 litre.
:::

For the project FAHU, after the wheel:

- on the design afternoon, about **109 L/h;**
- on a humid night, about **185 L/h.**

Four units on a humid night make about 740 L/h: several cubic metres a night. A Gulf FAHU on outdoor air makes water nearly all year, and most on humid nights, when nobody is on the roof to see an overflow.

```ng-numerical
id: ch10-num-cond
title: Condensate from a coil
question: A coil handles {{m}} kg/s of air. The humidity ratio falls from {{w1}} g/kg to {{w2}} g/kg. Find the condensate in litres per hour.
var: m | 3.0 | 8.0 | 0.1
var: w1 | 12 | 18 | 0.2
var: w2 | 7.8 | 9.0 | 0.2
answer: m*(w1 - w2)/1000*3600
unit: L/h
dp: 0
tol: 2
step: $\Delta w = ({{w1}} - {{w2}})/1000 = {{(w1 - w2)/1000:4}}$ kg/kg
step: $\dot m_c = {{m}} \times {{(w1 - w2)/1000:4}} \times 3600 =$ **{{m*(w1 - w2)/1000*3600:0}} L/h**
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

Our sums with the project states: $6.3 \times (0.0131 - 0.0083) \times 3600 \approx 109$ L/h; $6.3 \times (0.0164 - 0.0083) \times 3600 \approx 184$ L/h. The humidity ratios after the wheel come from the Ch 1 and Ch 8 states.

</details>

**In one breath:** condensate is air mass flow times the drop in humidity ratio; a Gulf FAHU makes the most at night (about 185 L/h for the project unit), so the drain must work unattended.

## The pan, part by part

<figure class="fig" id="ch10-trap">
<svg viewBox="0 0 360 220" role="img" aria-label="Side section of a drain pan under a coil, with a P-trap: dimensions H and J, water seal, air break and insulation under the pan" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<rect x="55" y="10" width="70" height="52" class="u"/>
<path d="M35,50 V70 H155 V50" class="u" stroke-width="2"/>
<path d="M35,77 H155" stroke-dasharray="4 3"/>
<path d="M155,66 H185 V175 Q185,190 200,190 H210 Q225,190 225,175 V140 H310"/>
<path d="M185,160 V175 Q185,190 200,190 H210 Q225,190 225,175 V160" stroke="#E0B400" stroke-width="3"/>
<path d="M308,152 H332 L324,172 H316 Z"/>
<path d="M250,66 V140 M245,66 H255 M245,140 H255" stroke-width="1"/>
<path d="M250,140 V177 M245,177 H255" stroke-width="1"/>
<g fill="currentColor" stroke="none">
<text x="78" y="40">coil</text>
<text x="40" y="96">insulation</text>
<text x="258" y="108">H</text>
<text x="258" y="165">J</text>
<text x="150" y="215">water seal</text>
<text x="285" y="210">air break</text>
<text x="190" y="25">fan suction: −P</text>
</g>
</svg>
<figcaption>Drain pan under a coil in a draw-through unit, with a P-trap. H: drop from the pan outlet to the trap's outlet; J: depth of the seal below the outlet. The water seal (yellow) stops air being sucked up the drain; an air break separates the drain from the building's waste pipe.</figcaption>
</figure>

```ng-figure
id: ch10-trap-parts
title: Label the pan and trap
svg: ref: notes#ch10-trap
caption: Tap each pin; then say which dimension the fan's negative pressure sets.
part: 55, 70 | Drain pan | Stainless steel, sloped to the outlet in two or three directions, extending past the coil downstream.
part: 130, 77 | Insulation under the pan | Stops the cold pan sweating on its underside into the casing.
part: 185, 120 | Inlet leg | Water rises in it when the fan pulls; the outlet leg must sit H below the pan outlet.
part: 205, 190 | Water seal | The water held in the U; it blocks air while letting condensate through.
part: 280, 140 | Trap outlet | Its overflow level is H below the pan outlet.
part: 320, 160 | Air break | An open gap into a funnel or tundish before the waste pipe; no back-flow, no sewer air.
```

```ng-draw
id: ch10-draw-trap
title: Draw the pan and a negative-pressure trap
svg: ref: notes#ch10-trap
time: 4
```

- **Material:** stainless steel (304; 316 on a coast) is the standard in good units. Coated steel and composite pans sit at the cheap end. Standing water finds any cut edge in coated steel (Ch 4).
- **Slope:** the pan must empty itself. A common rule is at least 10 mm per metre, in two or three directions, so no corner holds water.
- **Length downstream:** drops leave the coil's back face and fall downstream. The pan must reach past the coil.
- **Outlet:** at the lowest point, flush with the pan bottom, so no lip holds a puddle.
- **Insulation under the pan:** the pan is near the coil's temperature. Without insulation its underside sweats.
- **Intermediate pans:** with stacked coils, each upper coil gets its own pan and a downpipe, so its water does not run through the lower coil.

```ng-compare
id: ch10-pan-materials
title: Drain pan materials
cols: Strength | Watch for
row: SS304 | does not rust in condensate; cleanable | chlorides at the coast: choose SS316
row: SS316 | best against chlorides | cost
row: Coated or galvanised steel | cheap | cut edges and scratches rust under standing water
row: Composite or plastic | no corrosion | fire rating, UV on roofs, stiffness
```

```ng-mnemonic
id: ch10-pan-rule
title: What a good pan does
trick: **Slope it, stretch it, sink it, wrap it**
meaning: Slope in two or three directions; stretch it past the coil downstream; sink the outlet flush at the lowest point; wrap the underside in insulation.
prompt: What four things make a drain pan drain and stay dry underneath?
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

One owner's design guide asks for a slope of at least 1/8 in per foot (about 10 mm/m), citing ASHRAE 62, and for the pan to extend at least about 12 in (300 mm) past the coil, citing ASHRAE for half the coil height ([NIH, 2015](https://www.orf.od.nih.gov/PoliciesAndGuidelines/Documents/News%20to%20Use%20PDF%20Files/2015%20NTU/Cooling%20Coil%20and%20Drain%20Pan%20Requirements%20for%20Air%20Handling%20Units%20August%202015%20News%20to%20Use_508.pdf)). One US code example asks for a drain of at least 3/4 in ([CSE, condensate design](https://www.csemag.com/?p=20454)).

</details>

**In one breath:** a good pan is stainless, sloped at least 10 mm/m in two or three directions to a flush outlet, reaches past the coil, is insulated underneath, and stacked coils each get their own pan.

## The trap: sized from the fan pressure

In most FAHUs the coil sits **before** the fan (**[[draw-through]]**). So the coil section is below atmospheric pressure. Without a trap, the fan sucks air up the drain pipe. That air stops the water leaving; the pan fills; the air bubbles through and throws water into the fan.

A **[[P-trap|p-trap]]** holds a column of water that balances the suction. It is a manometer:

- With a suction $P$ in the pan section, the water in the trap's inlet leg is pulled up by $P/(\rho g)$.
- For the pan to drain, that raised level must stay below the pan outlet. So the trap's outlet must sit at least $P/(\rho g)$ **below** the pan outlet. That drop is **H.**
- When the fan starts, the water pulled up the inlet leg comes from the outlet leg. So the seal needs a depth **J** of about half of H.

:::formula Negative-pressure trap
$H = \dfrac{P}{\rho g} + 25 \text{ mm}$

$J = H/2$

$P$ = the most negative pan-section pressure (dirty filters), in Pa. 25 mm is a safety margin.
:::

**Which pressure?** The pan section sees every pressure drop from the outdoor air to the coil's leaving face. For the project FAHU with dirty final filters, using the Ch 15 build-up: louvre and dampers 40 + filters 280 + wheel 130 + wet coil 160 ≈ **610 Pa.** That is about 62 mm of water.

So H ≈ 87 mm and J ≈ 44 mm. Add a 25 mm pipe and 13 mm of insulation, and the trap needs about **170 mm** below the pan outlet. More than many base frames give (Ch 2): the unit must stand on a plinth or a taller base, decided at submittal, not on the roof.

```ng-numerical
id: ch10-num-trap
title: Trap height from the pan pressure
question: A draw-through coil section runs at −{{P}} Pa with dirty filters. Find H and J for its P-trap.
var: P | 250 | 900 | 10
answer: P/9.81 + 25
unit: mm (H)
dp: 0
tol: 2
step: $P/(\rho g) = {{P}}/9.81 = {{P/9.81:0}}$ mm
step: $H = {{P/9.81:0}} + 25 =$ **{{P/9.81 + 25:0}} mm**; $J = H/2 \approx$ **{{(P/9.81 + 25)/2:0}} mm**
```

**Blow-through** units put the coil after the fan. The pan section is **above** atmospheric pressure, and the air tries to blow out of the drain. Now the seal must be deeper than the pressure, so the trap does not blow empty. Never use a draw-through trap drawing for a blow-through section, or the reverse.

:::tip A dry trap is no trap
A trap starts dry at commissioning, and can dry out in a cool, dry spell. Dry, it lets the fan pull air up the drain, and the pan floods until condensate refills it. Prime every trap at start-up and check them after dry weeks.
:::

```ng-explain
id: ch10-explain-trap
prompt: In three lines, explain why a draw-through drain pan with no trap fills with water while the fan runs, and empties when the fan stops.
lines: 3
```

```ng-mnemonic
id: ch10-half-seal
title: How deep is the seal?
trick: **Drop the suction, seal half the drop**
meaning: The outlet sits the suction (plus 25 mm) below the pan outlet: that is H. The seal below the outlet is half of H: that is J.
prompt: How are H and J of a draw-through trap related?
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

The classic rule, H = 1 in per inch of suction plus 1 in and J = H/2, is set out in an engineer's paper that also measured about 2 in (50 mm) of trap evaporation a month in a mild climate, more in arid ones ([Des Champs, Air-Trap white paper](https://cdn.shopify.com/s/files/1/0015/2194/2643/files/HVAC_Air-Trap_Whitepaper_0223.pdf)); the author sells an alternative trap, so read it as a clear statement of the classic rule, not neutral advice. Our sums: dirty filters = 180 + 100 Pa (Ch 15); $610/9.81 \approx 62$; $62 + 25 = 87$; $87/2 \approx 44$; $87 + 44 + 25 + 13 \approx 170$ mm.

</details>

**In one breath:** a trap is a manometer: in draw-through the outlet sits H = P/ρg + 25 mm below the pan outlet with a seal J = H/2, P taken with dirty filters, which can need more height than the base frame gives; blow-through needs a seal deeper than the pressure; prime every trap.

## Where the water goes

Condensate is clean compared with waste water, but it can carry copper, biofilm and dust. Where it goes is a regulation, not just a pipe route.

- **[[Air break]]:** Dubai's green building rules ask for a gap of at least **25 mm** between the condensate pipe and the waste pipe it discharges into, with a trap where it joins the waste system. The break stops sewer air and back-flow reaching the AHU.
- **Reuse:** the same rules ask new buildings with a cooling load of **350 kW or more** to [[recover and reuse|condensate-recovery]] AHU condensate for uses that do not touch people, such as irrigation and toilet flushing. A 300-bed hospital is far above 350 kW.
- **Pipework:** a continuous fall to the drain; no long flat runs that hold water and grow slime; cleanouts at bends; and **insulation,** because the pipe is cold and will sweat across a roof.

```ng-fill
id: ch10-fill-rules
title: Condensate rules read in Al Sa'fat (version read)
cols: Rule | Value
row: Air break between condensate and waste pipe | [[at least 25 mm]]
row: Condensate reuse required for new buildings from | [[350 kW cooling load]]
row: Example reuse | [[irrigation or toilet flushing]]
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

Al Sa'fat 601.02 (air break, 25 mm), 601.03 (reuse at 350 kW and above) and 502.10 (the cold condensate may be used for heat recovery), as read in the version 2.0 copy on the UAE government portal ([Dubai Green Building System](https://u.ae/-/media/Documents-2023/Safat-English-(1).pdf)). A 2023 edition is published by Dubai Municipality: check the current edition and the project's authority before relying on these numbers.

</details>

**In one breath:** condensate leaves through an air break of at least 25 mm into a trapped waste connection, and in Dubai new buildings of 350 kW or more must reuse it for non-contact uses (check the current edition); slope and insulate the pipe.

## Hygiene and site faults

A pan that holds water is dark, damp and full of dust from the air: a place for biofilm to grow in the supply air path. So slope, a flush outlet, coil-section doors (Ch 2) and cleaning matter as much as the trap. Some designs add UV lamps aimed at the coil and pan (Ch 12).

| Symptom | Likely cause → fix |
|---|---|
| Pan full while the fan runs | no trap, or too shallow → size H with dirty filters |
| Water sprays from the trap at start | seal J too small → deepen it |
| Pan floods after a dry week | dry trap → prime; self-priming trap |
| Water under the unit, pan not full | pan sweats underneath → insulate |
| Slime and smell | flat pan or lip at outlet → re-slope; clean |
| Water across the lower coil | no intermediate pan → add one |

**In one breath:** a pan that holds water grows a biofilm in the air path; most site faults are a missing, shallow or dry trap, an unsloped pan, an uninsulated underside, or a stacked coil without its own pan.

## Site walk

Stand beside an AHU's coil section, with the fan running. Photos stay on your phone.

1. **Find the drain stub** and follow the pipe. Is there a trap? Is the unit draw-through or blow-through?
2. **Measure the trap** roughly: how far is its outlet below the pan outlet?
3. **Listen at the trap.** Any gurgling or whistling of air?
4. **Look at the pipe run:** does it fall all the way? Is it insulated? Does it end in an open tundish (an air break)?
5. **Look into the pan** (with permission). Does any water stand? Any slime?

```ng-explain
id: ch10-explain-walk
prompt: After your walk, write on paper the trap's drop H as you measured it, the suction it can hold back, and whether the pipe has an air break.
lines: 3
```

**In one breath:** at a real pan, find and measure the trap, listen for air, follow the pipe to its air break, and look for standing water.

## Project file: the coastal hospital FAHUs

The imagined project of Ch 1: four rooftop FAHUs, each with two stacked coils (Ch 9), about 185 L/h of condensate per unit on a humid night.

**1 · Tender: reading the specification.** The clause (our wording of a typical one) asks for *a stainless steel drain pan with a trap, piped to the nearest drain*. Four traps:

- **Which stainless?** 800 m from the sea: ask for 316, or confirm 304 in writing.
- **No trap height given.** With dirty filters the pan sees about 610 Pa, so about 170 mm is needed below the pan outlet. State the base or plinth this needs.
- **"Nearest drain" is not allowed** where reuse applies. The hospital is far above 350 kW: condensate goes to the irrigation tank through an air break.
- **Stacked coils:** offer the intermediate pan.

**2 · Submittal.** The GA shows a 150 mm base frame and a 90 mm trap. Returned: the trap does not fit. The units go on 200 mm concrete plinths, and the trap detail is redrawn from the dirty-filter pressure.

**3 · Factory.** Pour a litre at the pan's far corner and watch it reach the outlet with nothing left. Check the outlet is flush, the underside insulated, and the intermediate pan's downpipe discharges into the main pan.

**4 · Delivery and storage.** One drain stub sticks out past the base frame and is bent by a sling. Specify stubs inside the base line.

**5 · Installation.** The contractor runs the condensate pipes flat and bare across the roof. They hold water and sweat. They are re-run with a fall, insulated, and brought to the reuse tank through a tundish.

**6 · Start-up.** At first start the traps are dry: the fans pull air up the drains and the pans fill. The traps are primed, and the start-up checklist gets a line for it.

**7 · First summer: the puzzle, solved.** FAHU-02's trap sits on the sunny side of its plinth. Through the mild, dry week the coil made almost no water, so nothing refilled the trap. Sun and dry air evaporated its seal. On the first humid night the fan pulled air straight up the empty trap. The air held the water in the pan, the pan filled, and the overflow ran into the fan section, just as at start-up.

The other units' traps are shaded, so they kept enough water. The fix: prime all traps after any dry week, add a monthly trap check in the cooler months, and consider self-priming or valve-type traps. A dry trap looks exactly like a good one.

```ng-explain
id: ch10-explain-project
prompt: On paper, write the compliance line for this project's drain pan clause: material, slope, trap dimensions with the pressure you used, base or plinth height, and where the condensate goes.
lines: 5
```

<details class="side-note evidence"><summary><b>Evidence</b> (tap to open)</summary>

The sunny-side trap is imagined for this project. That traps lose water by evaporation, faster in hot, dry air, is from the white paper above (about 2 in a month in a mild climate, more in arid ones); a seal J of about 44 mm can be lost in a few weeks in such air.

</details>

**In one breath:** turn "stainless pan with a trap" into 316 or confirmed 304, a slope, a trap sized from the dirty-filter pressure and the plinth it needs, an intermediate pan and a route to reuse through an air break; then test the slope, prime the traps and check them after dry spells.

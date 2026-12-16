# Ch 10 · Drain pans, traps and condensate

Ch 9 found that the project coil pulls about 185 litres of water out of the air every hour on a humid night. That water has to leave the unit completely, every hour, while the fan tries to suck air up the drain (or blow it out). When it does not, the pan overflows into the casing, water is carried into the fan, insulation soaks, and a warm, wet, dark pan grows a biofilm right in the air path of a hospital. The drain pan and its trap are cheap parts with expensive failures. This chapter covers how much water comes, the pan part by part, the trap and its dimensions from the fan pressure, where the water goes under Dubai's rules, and the faults.

:::tip You need from earlier
- Condensate from a coil, $\dot m_w = \dot m_a\,(w_{on} - w_{off})$ (Ch 9 of this book)
- Draw-through and blow-through layouts (Ch 1 of this book)
- Pressure as a column of water: 1 mm of water ≈ 9.81 Pa (HVAC Mastery Ch 3)
- Pressure drops of filters, wheel and coil (Ch 7–9 of this book)
:::

## How much water arrives

The water a coil removes is a mass balance on the vapour: what comes in with the air minus what leaves with it.

:::formula Condensate rate
$\dot m_c = \dot m_a\,(w_{on} - w_{off})$

$w$ in kg water per kg dry air. 1 kg of condensate ≈ 1 litre.
:::

For the project FAHU after the wheel: on the design afternoon $6.3 \times (0.0131 - 0.0083) \times 3600 \approx 109$ L/h; on a humid night $6.3 \times (0.0164 - 0.0083) \times 3600 \approx 185$ L/h. Four units on a humid night: about 740 L/h, several cubic metres a night. A FAHU on 100 % outdoor air in the Gulf makes water nearly all year, and the most on humid summer nights, when nobody is on the roof to see an overflow.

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

**In one breath:** condensate is air mass flow times the drop in humidity ratio; a Gulf FAHU on outdoor air makes the most at night (about 185 L/h for the project unit), so the drain must work unattended.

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

- **Material:** stainless steel (SS304; SS316 on a coast) is the market's standard for wet sections in good units, with coated or galvanised steel and composite pans at the cheaper end. Standing water and chlorides find any cut edge in coated steel, so stainless is worth it under a chilled-water coil (Ch 4).
- **Slope:** the pan must empty itself. A common requirement is at least 10 mm per metre (1/8 in per foot) towards the outlet, in two or three directions so no corner holds water; one owner's guide cites ASHRAE 62 for this ([NIH, 2015](https://www.orf.od.nih.gov/PoliciesAndGuidelines/Documents/News%20to%20Use%20PDF%20Files/2015%20NTU/Cooling%20Coil%20and%20Drain%20Pan%20Requirements%20for%20Air%20Handling%20Units%20August%202015%20News%20to%20Use_508.pdf)).
- **Length downstream:** drops leave the coil's back face and fall downstream. The same guide asks the pan to extend at least about 300 mm past the coil, and cites ASHRAE for half the coil's height.
- **Outlet:** at the lowest point, flush with the pan bottom, so no lip holds a puddle; brought through the casing with a connection big enough for the flow (one US code example asks for at least 3/4 in, [CSE, condensate design](https://www.csemag.com/?p=20454)).
- **Insulation under the pan:** the pan is at about the coil's temperature; without insulation its underside sweats into the base.
- **Intermediate pans:** when coils are stacked (Ch 9 project: two coils), each upper coil gets its own pan with a downpipe to the main pan, so water from the top coil does not run down through the lower one and get blown off.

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

**In one breath:** a good pan is stainless, sloped at least 10 mm/m in two or three directions to a flush outlet at the lowest point, extends past the coil downstream, is insulated underneath, and stacked coils each get their own pan.

## The trap: sized from the fan pressure

In most FAHUs the coil sits **before** the fan (**[[draw-through]]**), so the coil section is below atmospheric pressure. Without a trap, the fan sucks air up the drain pipe. That air stops the water leaving, the pan fills, and the incoming air bubbles through the water and throws it into the fan. A **[[P-trap|p-trap]]** holds a column of water that balances that suction.

The physics is a manometer. With a negative pressure $P$ in the pan section, the water in the trap's inlet leg is pulled up by $P/(\rho g)$ above the outlet level. For the pan to drain, that raised level must stay below the pan outlet: the trap's outlet must sit at least $P/(\rho g)$ **below** the pan outlet (H). When the fan starts, the water pulled up the inlet leg comes from the outlet leg, which falls by about half that height, so the seal needs a depth J of about half of H to stay sealed.

:::formula Negative-pressure trap
$H = \dfrac{P}{\rho g} + 25 \text{ mm}$

$J = H/2$

$P$ = the most negative pan-section pressure (dirty filters), in Pa. 25 mm is a safety margin.
:::

This is the classic rule; one engineer's paper sets it out as H = 1 in per inch of negative static plus 1 in, and J = H/2, with the total height L = H + J + pipe + insulation ([Des Champs, Air-Trap white paper](https://cdn.shopify.com/s/files/1/0015/2194/2643/files/HVAC_Air-Trap_Whitepaper_0223.pdf); the author sells an alternative trap, so read it as a clear statement of the classic rule, not as neutral advice).

**Which pressure?** The pan section sees every pressure drop between the outdoor air and the coil's leaving face. For the project FAHU with dirty final filters: louvre 30 + dampers 20 + filters 250 + wheel 150 + coil 120 ≈ **570 Pa**, about 58 mm of water. So H ≈ 83 mm, J ≈ 42 mm, and with a 25 mm pipe and 13 mm of insulation the trap needs about **160 mm** below the pan outlet. That is more than many base frames give (Ch 2): the unit must stand on a plinth or a taller base, decided at submittal, not on the roof.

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

**Blow-through** units put the coil after the fan, so the pan section is **above** atmospheric pressure. Now the air tries to blow out of the drain and pushes the water down the inlet leg: the seal must be deeper than the pressure, measured in water, so conditioned air does not escape and the trap does not blow empty. The outlet need not be lower than the pan by the pressure, as it must in draw-through. Never use a negative-pressure trap drawing for a blow-through section, or the reverse.

:::tip A dry trap is no trap
A trap starts dry at commissioning and can dry out in a cool, dry spell. Dry, it lets the fan pull air up the drain until condensate fills it again, and in the meantime the pan floods. Prime every trap at start-up, and check them after dry months; one paper measured about 2 inches (50 mm) of evaporation a month in a mild climate and more in arid ones.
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

**In one breath:** a trap is a manometer: in draw-through the outlet sits H = P/ρg + 25 mm below the pan outlet with a seal J = H/2 (P with dirty filters), which can need more height than the base frame gives; blow-through needs a seal deeper than the pressure instead; prime every trap.

## Where the water goes

Condensate is clean compared with waste water, but it can carry copper, biofilm and dust from the coil. Where it goes is a regulation, not just a pipe route.

- **[[Air break]]:** Dubai's green building rules, as read in the version on the UAE government portal, ask for condensate pans and pipes that drain properly without standing water, and for a gap of at least **25 mm** between the condensate pipe and the waste pipe it discharges into, with a trap of the right size where it joins the waste system (Al Sa'fat, 601.02, [Dubai Green Building System, version 2.0 copy on u.ae](https://u.ae/-/media/Documents-2023/Safat-English-(1).pdf)). The break stops sewer air and back-flow reaching the AHU.
- **Reuse:** the same document asks new buildings with a cooling load of **350 kW or more** to [[recover and reuse|condensate-recovery]] condensate from AHUs and similar equipment, for uses that do not touch people, such as irrigation and toilet flushing (601.03). It also allows the cold water to be used for heat recovery (502.10). A 300-bed hospital is far above 350 kW. Check the current edition of Al Sa'fat (a 2023 edition is published by Dubai Municipality) and the project's authority before relying on these numbers.
- **Pipework:** slope continuously to the drain (one US code example asks for at least 1 %), no long flat runs that hold water and grow slime, cleanouts at bends, and **insulation** on the pipe: condensate leaves at about the coil's temperature and the pipe will sweat across a roof.

```ng-fill
id: ch10-fill-rules
title: Condensate rules read in Al Sa'fat (version read)
cols: Rule | Value
row: Air break between condensate and waste pipe | [[at least 25 mm]]
row: Condensate reuse required for new buildings from | [[350 kW cooling load]]
row: Example reuse | [[irrigation or toilet flushing]]
```

**In one breath:** condensate leaves through an air break of at least 25 mm into a trapped waste connection, and in Dubai new buildings of 350 kW or more must reuse it for non-contact uses (check the current Al Sa'fat edition); slope and insulate the pipe.

## Hygiene and site faults

A pan that holds water is warm on the side away from the coil, dark, and full of dust from the air: a place for biofilm to grow in the supply air path. That is why slope, a flush outlet, access doors to the coil section (Ch 2) and cleaning matter as much as the trap. Some designs add UV lamps aimed at the coil and pan (Ch 12).

| Symptom | Likely cause → fix |
|---|---|
| Pan full while the fan runs; empties at stop | no trap, or trap too shallow for the suction → size H from dirty-filter pressure |
| Water sprays from the trap at fan start | seal J too small → deepen the seal |
| Air whistling from the drain; pan floods after a dry week | dry trap → prime; consider a self-priming or valve-type trap |
| Water under the unit, pan not overflowing | pan sweating underneath → insulate the underside |
| Slime and smell in the coil section | flat pan or lip at the outlet → re-slope; outlet flush; clean |
| Water across the lower coil | no intermediate pan for the upper coil → add one with a downpipe |

**In one breath:** a pan that holds water grows a biofilm in the air path, so it must empty fully and be cleanable; most site faults are a missing, shallow or dry trap, an unsloped pan, an uninsulated underside, or a stacked coil without its own pan.

## Project file: the coastal hospital FAHUs

The imagined project of Ch 1: four rooftop FAHUs, each with two stacked chilled-water coils (Ch 9), condensate about 185 L/h per unit on a humid night.

**1 · Tender: reading the specification.** The clause (our wording of a typical one) asks for *a stainless steel drain pan with a trap, piped to the nearest drain*. The traps:

- **Which stainless?** 800 m from the sea, ask for SS316 or confirm SS304 is accepted, and say which.
- **No trap height given:** the trap depends on the pan pressure with dirty filters (about 570 Pa here), so about 160 mm below the pan outlet is needed. State the base height or plinth this needs.
- **"Nearest drain" is not allowed** where reuse applies: the hospital is far above 350 kW, so the condensate goes to the irrigation tank through an air break. Raise a tender query to the MEP consultant.
- **Stacked coils:** offer the intermediate pan.

**2 · Submittal.** The GA shows a 150 mm base frame and a drawing of a trap 90 mm deep. The consultant returns it: the trap does not fit under the base on a flat roof. The unit goes on a 200 mm concrete plinth, and the trap detail is redrawn with H and J from the dirty-filter pressure.

**3 · Factory.** Check the pan slope with a level and water: pour a litre at the far corner and watch it reach the outlet with nothing left. Check that the outlet is flush and that the underside is insulated, and that the intermediate pan's downpipe discharges into the main pan, not onto the lower coil.

**4 · Delivery and storage.** The drain stubs stick out past the base frame; one is bent by a sling during lifting. Specify stubs inside the base line, or a guard.

**5 · Installation.** The contractor runs the condensate pipes flat across the roof to save height, uninsulated. They hold water and sweat. They are re-run with a fall, insulated, and brought to the reuse tank through a tundish with an air break.

**6 · Start-up.** At first start the traps are dry: the fan pulls air up the drains and the pans fill. The traps are primed and the start-up checklist gets a line for it.

**7 · First summer.** After a dry, mild spell, one trap dries out and the pan overflows on the first humid night. The maintenance plan adds a monthly trap check in the cooler months; the owner considers self-priming traps.

```ng-explain
id: ch10-explain-project
prompt: On paper, write the compliance line for this project's drain pan clause: material, slope, trap dimensions with the pressure you used, base or plinth height, and where the condensate goes.
lines: 5
```

**In one breath:** turn "stainless pan with a trap" into SS316 or confirmed SS304, a slope, a trap sized from the dirty-filter pressure and the plinth it needs, an intermediate pan, and a route to reuse through an air break; then test the slope, prime the traps and check them after dry spells.

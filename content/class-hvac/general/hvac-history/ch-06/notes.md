# Ch 6 · What may come next

The first five chapters were history: things that happened, with dates we can check. This chapter is different. It is about **where HVAC may go**, and nobody knows that for certain. So we keep two kinds of statement apart. Facts and measurements are given with their source and year. Everything about the future is marked **Outlook**: a reasoned guess by engineers and energy agencies, which may turn out wrong. Read it the way an engineer reads a [[prediction]]: useful for planning, never a promise.

:::tip You need from earlier
- COP, heat pumps and the vapour-compression cycle (Chapters 2–4 of this book)
- GWP and the Kigali Amendment (Chapter 5 of this book)
- Radiation, black bodies and the night sky (Class 11 Physics, Thermal Properties of Matter; Chapter 1 of this book)
- Exponential growth (Class 11 Maths, Sequences and Series)
:::

## The coming cooling boom

Here are the numbers the debate starts from. In 2018 the International Energy Agency (IEA) estimated that there were about **1.6 billion** air conditioners in buildings worldwide, and that air conditioners and electric fans used about **a fifth of the electricity in buildings, roughly 10 % of all the world's electricity**. Most of the world's hottest, most crowded places, including much of India, had very few ACs yet.

:::tip Outlook, not fact
The IEA projected that, without stronger efficiency rules, the number of ACs could reach about **5.6 billion by 2050**, and that in India the share of air conditioning in peak electricity demand could rise from about 10 % to about 45 %. These are projections from 2018, not measurements.
:::

```ng-graph
id: h06-ac-stock
title: How fast is the AC stock growing?
x: Year | 2016 | 2050
y: ACs in use (billions) | 0 | 8
curve: Stock | S0*pow(F, (x-2016)/34)
slider: S0 | Stock in 2016 (billions) | 1.2 | 2.0 | 0.1 | 1.6
slider: F | Growth factor by 2050 | 1.5 | 5 | 0.1 | 3.5
preset: IEA baseline (2018) | S0=1.6, F=3.5
note: The IEA baseline multiplies the stock by about 3.5 in 34 years: roughly 3.8 % a year. Change the factor to see how much a slower or faster rise changes the 2050 number.
```

Why does it matter so much? Because heat is also a health danger. In 2010 the scientists Steven Sherwood and Matthew Huber worked out that a sustained [[wet-bulb temperature]] of about 35 °C is the limit beyond which a resting, healthy person can no longer lose enough body heat by sweating; later studies suggest the real limit for most people is lower. Cities such as Ahmedabad, a city with a strong [[urban heat island]], which in 2013 launched South Asia's first heat action plan with early warnings, cool shelters and hospital readiness, show that cooling is now part of public health.

```ng-explain
id: h06-explain-boom
prompt: In three lines, explain why the growth of air conditioning is both a public-health success and an energy problem.
lines: 3
```

**In one breath:** in 2018 the IEA counted about 1.6 billion ACs using about 10 % of the world's electricity; its outlook (not a fact) is about 5.6 billion by 2050. Deadly humid heat makes cooling a health need, so the challenge is to cool more people with much less energy and refrigerant.

## Better versions of today's machines

Most engineers expect the [[vapour-compression cycle]] to stay with us for decades, but cleaner and far more efficient.

:::tip Outlook, not fact
Likely directions, based on today's rules and markets: **low-GWP and [[natural refrigerants|natural-refrigerant]]** (R-32, R-290 propane, R-744 $\ce{CO2}$, ammonia, HFOs) as the Kigali steps bite; **[[heat pumps|heat-pump]]** replacing gas and oil boilers for space and water heating in cold countries; and room ACs reaching much higher seasonal efficiency than today's typical models.
:::

<aside class="discovery"><span class="discovery__kicker">Discovery · Delhi region and Ahmedabad, 2020 to 2021</span><b class="discovery__title">A prize for an AC with one-fifth the climate impact</b><p>The Global Cooling Prize challenged companies to build a home air conditioner with five times less climate impact (electricity plus refrigerant [[GWP|global-warming-potential]]) than a standard Indian split AC. Finalists' prototypes were tested side by side in real flats near New Delhi in the hot, humid summer of 2020, and in a laboratory at CEPT University in Ahmedabad. In April 2021 two teams were named joint winners: Daikin with Nikken Sekkei, and Gree with Tsinghua University.</p><p class="discovery__why"><b>Why it matters here:</b> It showed that existing parts, combined cleverly (low-GWP refrigerant, inverter, better coils, smart use of outdoor conditions), can cut climate impact far below today's ACs.</p></aside>

```ng-numerical
id: h06-cop-savings
title: How much does a better COP save?
question: A home needs {{Q}} kWh of cooling heat removed over a summer. How much electricity does an AC with seasonal COP {{c1}} use, and how much does one with COP {{c2}} save?
var: Q | 3000 | 9000 | 1000
var: c1 | 2.8 | 3.6 | 0.2
var: c2 | 5.0 | 7.0 | 0.5
let: e1 = Q/c1
let: e2 = Q/c2
answer: e1 - e2
unit: kWh
dp: 0
tol: 2
step: Old AC: $E_1 = \dfrac{Q}{\text{COP}_1} = \dfrac{ {{Q}} }{ {{c1}} } = {{e1:0}}$ kWh
step: New AC: $E_2 = \dfrac{ {{Q}} }{ {{c2}} } = {{e2:0}}$ kWh
step: Saving: **{{e1-e2:0}} kWh** a summer, about {{(e1-e2)/e1*100:0}} % less electricity
```

**In one breath:** the vapour-compression cycle will probably stay, with low-GWP and natural refrigerants, heat pumps replacing boilers and much higher efficiency (outlook); the Global Cooling Prize (winners 2021) showed a five-times lower climate impact is possible with clever design.

## Cooling without refrigerant gases

Some researchers are trying to leave refrigerant gases behind altogether. These ideas are at very different stages, so each is labelled honestly.

**Radiative sky cooling (works today, small scale).** The yakhchal pools of Chapter 1 froze by sending heat to the clear night sky. In 2014 a Stanford team led by Shanhui Fan reported in *Nature* a layered film that reflects sunlight and sends its own heat out through the atmosphere's "window" at infrared wavelengths, almost like a [[black body]] at those wavelengths. Under direct sun stronger than 850 W/m² it stayed about 4.9 °C below the air temperature. [[Radiative cooling]] paints and films are now sold for roofs.

```ng-figure
id: h06-radiative-film
title: How a radiative cooling film stays cool in sunshine
svg:
<svg viewBox="0 0 340 210" role="img" aria-label="Film on a roof reflecting sunlight and emitting infrared through the atmospheric window to space" fill="none" stroke="currentColor" stroke-width="2">
<path d="M20,170 H320"/>
<rect x="80" y="155" width="180" height="15" class="uf" opacity="0.4"/>
<path d="M40,20 L130,150" stroke="#E0B400"/>
<path d="M130,150 L220,20" stroke="#E0B400" stroke-dasharray="6 4"/>
<path class="flow u" d="M200,150 V40 M220,150 V40 M240,150 V40"/>
<path d="M10,70 H330" stroke-dasharray="2 6" stroke-width="1"/>
<text x="24" y="16" font-size="11" fill="currentColor" stroke="none">sunlight in</text>
<text x="150" y="16" font-size="11" fill="currentColor" stroke="none">reflected</text>
<text x="246" y="100" font-size="11" fill="currentColor" stroke="none">infrared out</text>
<text x="246" y="113" font-size="11" fill="currentColor" stroke="none">to cold space</text>
<text x="270" y="64" font-size="11" fill="currentColor" stroke="none">atmosphere</text>
<text x="96" y="192" font-size="11" fill="currentColor" stroke="none">film on roof</text>
</svg>
caption: The film reflects almost all sunlight and radiates its own heat as infrared that passes through the atmosphere to space.
part: 170, 162 | Cooling film | Reflects sunlight; emits strongly at 8–13 µm infrared.
part: 70, 64 | Incoming sunlight | Almost all of it is reflected.
part: 220, 95 | Infrared to space | Escapes through the atmosphere's transparent "window".
```

```ng-draw
id: h06-draw-radiative-film
title: Draw the radiative cooling film
svg: ref: notes#h06-radiative-film
time: 3
```

**[[Caloric cooling]] (research).** Some solids warm up when a magnetic field (the [[magnetocaloric effect]]), an electric field or a squeeze is applied and cool when it is released: the magnetocaloric, electrocaloric and elastocaloric effects. Cycling them can pump heat with no gas at all.

:::tip Outlook, not fact
Caloric coolers work in laboratories and small prototypes. Whether they can match the cost and efficiency of a compressor in a room AC is still an open question.
:::

**Thermoelectric (Peltier) cooling (works today, small).** A current through a junction of two semiconductors pumps heat (the [[Peltier effect]]). It cools camera sensors, car seats and small boxes, but its [[coefficient of performance]] is low, so it is unlikely to cool rooms.

**Storing cold (works today).** Make ice or chilled water at night, when power is cheap and the air is cool, and use it by day. GIFT City's [[district cooling]] tank (Chapter 5) does this; so did the yakhchal.

```ng-fill
id: h06-new-ways
title: Ways to cool without refrigerant gases
cols: Method | Stage | Limit
row: Radiative | [[films, paints]] | open sky
row: Caloric | [[prototypes]] | cost
row: Peltier | small coolers | [[low COP]]
```

**In one breath:** radiative sky cooling (4.9 °C below air in full sun, Stanford, 2014) is on sale as films and paints; caloric cooling is still research (outlook); thermoelectric cooling works but only for small loads; storing cold at night, an old idea, is used today.

## Smarter and fairer cooling

The cheapest kilowatt-hour is the one never used. Many engineers expect the next big gains to come from design and control rather than from new machines.

**Passive design first.** Shade, insulation, reflective roofs (high [[albedo]]), cross-ventilation, [[thermal mass]] and ceiling fans cut the cooling load before any machine is switched on. These are the tricks of Chapter 1, now backed by simulation and building codes such as India's Energy Conservation Building Code.

**Smarter control.** Data centres, which turn almost all their electricity into heat, have led the way. In 2016 DeepMind reported that a machine-learning system cut the energy used for cooling at Google data centres by up to 40 %.

:::tip Outlook, not fact
Many experts expect buildings to manage their own cooling more and more: predicting tomorrow's weather and occupancy, pre-cooling when solar power is plentiful, and working with the grid at peak hours. Liquid cooling is spreading in data centres as chips get hotter.
:::

**Fair cooling.** Cooling keeps vaccines and medicines safe, cuts food waste in cold chains and protects people in heat waves. India's Cooling Action Plan and city heat action plans treat access to [[sustainable]] cooling as a matter of health, not luxury.

```ng-fill
id: h06-fact-or-outlook
title: Fact or outlook?
cols: Statement | Fact or outlook?
row: CFCs were linked to ozone loss in 1974. | [[fact]]
row: There will be 5.6 billion ACs by 2050. | [[outlook]]
row: A film stayed 4.9 °C below air in sun (2014). | [[fact]]
row: Caloric coolers will replace compressors. | [[outlook]]
row: New Indian ACs come set to 24 °C (2020). | [[fact]]
```

```ng-mnemonic
id: h06-past-is-future
title: The future borrows from the past
trick: **"Old sky, old ice, old shade"**
meaning: Radiative cooling is the yakhchal's **night sky**; thermal storage is stored **ice**; passive design is the courtyard's **shade**. Many "new" ideas are Chapter 1 with better materials.
prompt: Name three future cooling ideas that echo the old tricks of Chapter 1.
```

```ng-mnemonic
id: h06-fact-check
title: How to read a forecast
trick: **WWW**: **W**ho said it, **W**hen, **W**hat if
meaning: For any prediction ask **who** made it (IEA, a company, a lab), **when** (the year of the forecast) and **what if** (which assumptions it depends on).
prompt: What three questions should you ask of any prediction about cooling?
```

**In one breath:** passive design, smarter control (DeepMind reported up to 40 % less data-centre cooling energy in 2016) and fair access to cooling may matter as much as new machines; every forecast here is outlook, so ask who made it, when and under what assumptions.

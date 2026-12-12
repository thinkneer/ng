# Ch 4 · Air conditioning and heating come indoors

Chapter 3 ended with machines that could make ice and freeze meat. This chapter is about something harder: controlling the **air people live and work in**, its temperature *and* its moisture, all day and all year. Air conditioning was born in a printing works in 1902, not for comfort but to stop paper from stretching. Within thirty years it cooled cinemas, trains and parliaments; within fifty it sat in the windows of ordinary homes. Heating went through its own revolution in the same century, from the open fire to radiators, furnaces with zones, room thermostats and the heat pump.

:::tip You need from earlier
- Humidity, dew point and why air holds more water when warm (Class 11 Physics, Thermal Properties of Matter; Class 9 Science, Matter in Our Surroundings)
- Latent heat of condensation (Class 11 Physics, Thermal Properties of Matter)
- Heat engines run backwards; Carnot's limit (Chapter 2 of this book; Class 11 Physics, Thermodynamics)
- The vapour-compression cycle (Chapter 3 of this book)
:::

## Carrier and the printing plant, 1902

In 1902 the Sackett-Wilhelms printing company in Brooklyn, New York, had a summer problem. Colour pictures were printed one colour at a time, so each sheet went through the press several times. On humid days the paper soaked up moisture and stretched a little between runs, and the colours no longer lined up. The company asked Buffalo Forge, a maker of fans and heaters, for help, and the job went to a 25-year-old engineer, **Willis Carrier**.

Carrier saw that the real enemy was moisture, not heat. On 17 July 1902 he finished drawings for a system that blew the plant's air over coils chilled by cold well water and a refrigerating machine. The cold coils cooled the air below its [[dew point]], so water vapour condensed out on them, and the air entering the press room was both cooler and drier: the [[latent heat]] of the condensing vapour went into the coils. It was the first system designed to control [[humidity]] on purpose.

Carrier then found an even better way to set the moisture exactly. If air is passed through a dense spray of water at a chosen temperature, it leaves **saturated** at that temperature. So by controlling the spray water's temperature, which is the air's [[saturation temperature]] at exit, you control the air's dew point, and therefore exactly how much water vapour it carries. He patented this "Apparatus for Treating Air" in January 1906 (US patent 808,897).

```ng-steps
id: h04-dew-point-control
title: Carrier's dew-point control, step by step
svg:
<svg viewBox="0 0 340 190" fill="none" stroke="currentColor" stroke-width="2">
<rect x="90" y="50" width="120" height="90" rx="6"/>
<rect x="240" y="70" width="50" height="50" rx="4"/>
<path d="M20,95 H90 M210,95 H240 M290,95 H330"/>
<path d="M110,140 V160 H190 V140" class="u"/>
<g data-step="1"><path class="flow" d="M20,95 H88" stroke="#E0B400"/><text x="14" y="84" font-size="11" fill="currentColor" stroke="none">humid air</text></g>
<g data-step="2"><path d="M110,60 v15 M130,60 v20 M150,60 v15 M170,60 v20 M190,60 v15" class="u" stroke-dasharray="2 4"/><text x="98" y="42" font-size="11" fill="currentColor" stroke="none">cold spray</text></g>
<g data-step="3"><text x="104" y="180" font-size="11" fill="currentColor" stroke="none">water condenses out</text></g>
<g data-step="4"><text x="232" y="62" font-size="11" fill="currentColor" stroke="none">reheat</text><path class="flow" d="M292,95 H330"/><text x="244" y="140" font-size="11" fill="currentColor" stroke="none">dry, steady air</text></g>
</svg>
step: **Warm, humid outside air** is drawn into the apparatus by a fan.
step: **It passes through a dense spray** of water held at a chosen cold temperature.
step: **The air leaves saturated at the spray temperature**: extra vapour has condensed out, so its dew point now equals the spray temperature.
step: **A heater warms it to the wanted room temperature** without changing its moisture: the room gets exactly the humidity the engineer chose.
```

In 1911 Carrier presented a paper to the American Society of Mechanical Engineers called *Rational Psychrometric Formulae*. It tied together temperature, humidity, dew point and [[wet-bulb temperature]] in equations and a chart that engineers could use to design systems. [[Psychrometrics]] became a branch of engineering, and the psychrometric chart you use in HVAC Mastery comes from this line of work.

<aside class="side-note"><b>Side note:</b> Carrier did not coin the name. In 1906 Stuart Cramer, a textile engineer in North Carolina, used "air conditioning" for adding moisture to the air of cotton mills, where dry air made yarn snap. Carrier liked the phrase and adopted it.</aside>

```ng-numerical
id: h04-water-removed
title: How much water does a printing-plant coil remove?
question: A coil cools {{m}} kg of air per minute and lowers its moisture content from {{w1}} g to {{w2}} g of water per kg of dry air. How many litres of water condense out in an 8-hour shift?
var: m | 200 | 800 | 100
var: w1 | 18 | 22 | 1
var: w2 | 9 | 12 | 1
let: perMin = m*(w1-w2)/1000
answer: perMin*480
unit: L
dp: 0
tol: 2
step: Water removed each minute: $\dot m\,(W_1 - W_2) = {{m}}\times({{w1}} - {{w2}})/1000 = {{perMin:2}}$ kg
step: In 8 h (480 min): ${{perMin:2}}\times480$ kg
step: About **{{perMin*480:0}} L** of water: humidity is a lot of water
```

**In one breath:** in 1902 Willis Carrier designed a system for a Brooklyn printing plant that cooled air below its dew point to remove moisture; his 1906 spray "Apparatus for Treating Air" set the dew point exactly, and his 1911 paper made psychrometrics an engineering tool. Stuart Cramer coined "air conditioning" in 1906.

## Cool air for crowds, then for homes

Early systems used big, slow reciprocating machines with ammonia, which was too dangerous to put near crowds. In 1922 Carrier's company introduced the **centrifugal chiller**: a fast spinning [[compressor]], like a fan for refrigerant vapour, using a much safer fluid. It was compact and quiet enough for public buildings.

The showcase was the cinema, a [[breakthrough]] in public life. Before air conditioning, theatres in hot cities closed or emptied in summer. In 1925 the Rivoli Theatre on Times Square in New York opened with Carrier cooling, and audiences came as much for the cold air as for the film. Through the late 1920s and 1930s cinemas, department stores, offices and government buildings followed, and summer became the season for big films.

India saw an early and very simple version. In 1934 the **Frontier Mail**, running between Bombay and Peshawar, got air-conditioned coaches. Blocks of ice were packed in boxes under the floor, an echo of the [[ice house|ice-house]] era, and fans blew air over them into the coach; the ice was replaced at stations along the way.

Air conditioning reached homes more slowly, because the machines were large and dear:

- 1929: Frigidaire sold a "room cooler", a cabinet in the room joined to a condensing unit outside, heavy and expensive.
- 1932: the first **window units**, the whole machine in one box in a window, went on sale.
- After 1945: smaller, cheaper window units sold fast. About 43 000 were sold in the US in 1947 and about 360 000 in 1952.
- 1950s–60s: **central air conditioning** became standard in new American houses, and many grew in the hot southern states.

```ng-compare
id: h04-window-vs-central
title: Window unit vs central system
cols: Window (room) unit | Central system
row: Where the parts are | everything in one box in the window | outdoor condensing unit, indoor coil, ducts to every room
row: Cools | one room | the whole building
row: Arrived | 1930s; boomed after 1947 | big buildings from the 1920s; homes in the 1950s–60s
row: Today's cousin | window AC | ducted and VRF systems (Chapter 5)
```

**In one breath:** the centrifugal chiller (1922) made air conditioning safe for crowds; the Rivoli Theatre (1925) showed its pull; the Frontier Mail cooled coaches with ice (1934); window units (1932, booming after 1947) and central systems (1950s–60s) brought it home.

## Heating grows up: stoves, radiators, furnaces and thermostats

Heating improved step by step, each step separating the fire further from the room (Chapter 1).

- **About 1742:** Benjamin Franklin's iron stove stood out from the wall, so it radiated heat from all sides and wasted less up the chimney.
- **1830s:** Angier March Perkins (son of Jacob Perkins of Chapter 3) patented a sealed, high-pressure **hot-water heating** system: water heated in a coil in a furnace and circulated through pipes round a building.
- **1850s:** in St Petersburg, Franz San Galli made a cast-iron **radiator**, a stack of hollow sections through which hot water or steam flowed. Radiators under windows became the classic heating of the next century.
- **1919:** Alice H. Parker, a New Jersey inventor, patented (US 1,325,905) a gas-fired furnace that drew in cold air, heated it and sent it through ducts, with separately controlled burners for different parts of the house. It was never built, but her **zone** idea is in every modern system. (No verified portrait of her survives; photographs online usually show someone else.)
- **1930s onwards:** gas and oil **forced-air furnaces** with electric fans spread, sending warm air through ducts.

```ng-figure
id: h04-hot-water-loop
title: A hot-water heating loop
svg:
<svg viewBox="0 0 340 210" role="img" aria-label="Boiler heats water that flows to radiators in two rooms and returns cooler" fill="none" stroke="currentColor" stroke-width="2">
<rect x="20" y="140" width="70" height="55" rx="6"/>
<path d="M35,190 q8,-14 0,-24 M55,190 q8,-14 0,-24 M75,190 q8,-14 0,-24" stroke="#E0B400"/>
<rect x="160" y="40" width="60" height="40" rx="3"/>
<rect x="160" y="130" width="60" height="40" rx="3"/>
<path d="M170,40 v40 M180,40 v40 M190,40 v40 M200,40 v40 M210,40 v40 M170,130 v40 M180,130 v40 M190,130 v40 M200,130 v40 M210,130 v40" stroke-width="1"/>
<path class="flow" d="M90,150 H130 V60 H160 M130,150 H160" stroke="#E0B400"/>
<path class="flow u" d="M220,60 H260 V200 H55 V195 M220,150 H260"/>
<text x="20" y="132" font-size="11" fill="currentColor" stroke="none">boiler</text>
<text x="228" y="32" font-size="11" fill="currentColor" stroke="none">radiator, upstairs</text>
<text x="268" y="120" font-size="11" fill="currentColor" stroke="none">cooler</text>
<text x="268" y="133" font-size="11" fill="currentColor" stroke="none">return</text>
<text x="96" y="110" font-size="11" fill="currentColor" stroke="none">hot flow</text>
</svg>
caption: Water heated in the boiler flows to radiators in each room, gives up heat and returns cooler to be heated again.
part: 55, 168 | Boiler | The only fire: heats the water.
part: 190, 60 | Radiator | Gives heat to the room by convection and radiation.
part: 130, 80 | Hot flow pipe | Carries hot water up to the rooms.
part: 260, 170 | Return pipe | Brings cooler water back to the boiler.
```

```ng-draw
id: h04-draw-hot-water-loop
title: Draw a hot-water heating loop
svg: ref: notes#h04-hot-water-loop
time: 3
```

Heat needs control, or a house swings between too hot and too cold. In 1883 Warren S. Johnson, a teacher in Wisconsin tired of caretakers walking in to adjust the dampers, patented an electric room [[thermostat]] that rang for attention or worked the dampers itself; his company became Johnson Controls. In 1885 Albert Butz invented a "damper flapper" that opened and closed a coal furnace's air damper automatically; his firm grew into Honeywell.

**In one breath:** Franklin's stove (about 1742), A. M. Perkins's hot-water pipes (1830s), San Galli's radiator (1850s), Alice Parker's zoned gas furnace (patent 1919) and forced-air furnaces (1930s) moved heat further from the fire; Johnson's (1883) and Butz's (1885) controls made it automatic.

## The heat pump: a refrigerator that heats

A refrigerator moves heat out of a cold box and dumps it, plus the compressor's work, into the warm kitchen: [[conservation of energy]] at work. Turn the idea round and you can heat a house by taking heat **out of the cold outdoors**. This is the [[heat pump]].

<aside class="discovery"><span class="discovery__kicker">Discovery · Glasgow, 1852</span><b class="discovery__title">Kelvin's "heat multiplier"</b><p>William Thomson, later Lord Kelvin, worked out that a machine running Carnot's engine backwards could deliver more heat to a building than the energy used to drive it (a [[coefficient of performance]] above 1), because most of the heat is drawn from the outside air. He proposed it to warm buildings. A few years later, in Austria, Peter von Rittinger used the same principle to recycle the steam from boiling salt brine, saving fuel at a salt works.</p><p class="discovery__why"><b>Why it matters here:</b> A heat pump gives out more heat than the electricity it uses: its COP is above 1. That is why heat pumps are now replacing gas boilers (Chapter 6).</p></aside>

:::formula Heat delivered by a heat pump
$Q_H = \text{COP}_H \times W$

$Q_H = Q_L + W$, so $\text{COP}_H > 1$ always.
:::

Heat pumps took a long time to catch on, because fuel was cheap. A home in Tucson, Arizona, used one for heating and cooling in 1930, and American companies began selling them from about 1950. Today almost every split air conditioner in India is built the same way, around a [[vapour-compression cycle]]; a "hot and cold" split AC is a heat pump with a valve that swaps the jobs of the indoor and outdoor coils.

```ng-numerical
id: h04-heat-pump-cop
title: Heat from a heat pump
question: A heat pump with a heating COP of {{cop}} draws {{W}} kW of electricity. How much heat does it deliver to the house, and how much of it comes from the outside air?
var: cop | 2.5 | 4.5 | 0.5
var: W | 1 | 3 | 0.5
let: QH = cop*W
answer: QH
unit: kW
dp: 2
tol: 1
step: Heat delivered: $Q_H = \text{COP}_H\times W = {{cop}}\times{{W}} =$ **{{QH:2}} kW**
step: Heat taken from outside: $Q_L = Q_H - W = {{QH:2}} - {{W}} = {{QH-W:2}}$ kW
step: An electric heater using {{W}} kW gives only {{W}} kW of heat
```

```ng-mnemonic
id: h04-carrier-dates
title: Carrier's three dates
trick: **2 – 6 – 11**: "Brooklyn, patent, paper"
meaning: **1902** Brooklyn printing plant; **1906** patent for the Apparatus for Treating Air; **1911** Rational Psychrometric Formulae.
prompt: Give Carrier's three key dates and what happened in each.
```

```ng-mnemonic
id: h04-heat-pump-sum
title: Why a heat pump beats a heater
trick: **"Out plus in = home"**: heat from **out**side plus the work put **in** reaches the **home**
meaning: $Q_H = Q_L + W$: the house gets the outdoor heat plus the electricity, so COP is always above 1.
prompt: Why is the heating COP of a heat pump always greater than 1?
```

```ng-explain
id: h04-explain-heat-pump
prompt: In three lines, explain to a friend how a machine can heat a house by taking heat from cold outdoor air.
lines: 3
```

**In one breath:** a heat pump is a refrigerator used to heat: Kelvin proposed it in 1852 and Rittinger used the idea at an Austrian salt works; it delivers outdoor heat plus its own work, so its COP is above 1. Heat pumps spread from about 1950, and a hot-and-cold split AC is one.

# Ch 1 · Keeping cool and warm before machines

Long before anyone built a compressor, people in hot deserts were storing ice through the summer, pulling breezes through their houses and cooling drinking water with nothing but clay and air. People in cold places were heating floors with smoke from a single fire. None of them knew the word "thermodynamics", yet every trick they used is a law you will meet in an HVAC textbook: evaporation absorbs heat, heavy walls slow heat down, warm air rises, and moving air carries heat away. This chapter walks through those tricks, so that when the machines arrive in Chapter 3 you can see they are doing the same jobs, only harder and faster.

:::tip You need from earlier
- Latent heat of fusion and of vaporisation, $Q = mL$ (Class 11 Physics, Thermal Properties of Matter)
- Conduction, convection and radiation (Class 11 Physics, Thermal Properties of Matter)
- Why evaporation cools a liquid (Class 9 Science, Matter in Our Surroundings)
- Warm air is less dense and rises (Class 11 Physics, Mechanical Properties of Fluids)
:::

## Three tricks every old builder knew

Look at any traditional house in a hot country and you will find three ideas at work, often all at once.

The first is **[[evaporative cooling]]**. When water evaporates, each kilogram takes about 2400 kJ of heat with it, its [[latent heat]], and that heat comes from whatever the water is touching. An unglazed clay pot, the Indian *matka* or *surahi*, is full of tiny pores. Water seeps through, spreads over the outside and evaporates, so the water inside stays several degrees below the air temperature. Ancient Egyptians hung wet mats across doorways for the same reason, and Indian homes used **khus** screens: mats woven from the fragrant roots of vetiver grass, kept wet, so that hot wind became cool, scented air on its way in.

The second is **[[thermal mass]]**. Thick walls of stone, mud brick or rammed earth take hours to warm up. The fierce afternoon heat soaks slowly into the wall and reaches the inside only late at night, when the outside is already cool. Small windows, deep shade, courtyards and white lime-washed walls (which reflect sunlight, a high [[albedo]]) do the rest.

The third is **moving air**. Air moving over skin carries away heat and sweat vapour, which is why a breeze feels cool even when it is warm. In India the **[[punkah]]**, a large cloth fan hung from the ceiling and pulled back and forth by a rope, cooled rooms for centuries before the electric fan.

<aside class="discovery"><span class="discovery__kicker">Discovery · Chang'an, China, about 180 CE</span><b class="discovery__title">A fan the size of a room</b><p>Chinese writers of the Han dynasty describe a craftsman named Ding Huan who built a rotary fan: a set of seven large wheels, turned by one person, that kept a whole hall cool. It is one of the earliest recorded machines built only to move air for comfort.</p><p class="discovery__why"><b>Why it matters here:</b> Moving air is the oldest form of comfort cooling, and a fan is still the heart of every air conditioner.</p></aside>

```ng-figure
id: h01-matka
title: Why a clay pot keeps water cool
svg:
<svg viewBox="0 0 320 220" role="img" aria-label="Clay pot with water seeping through and evaporating from the outside" fill="none" stroke="currentColor" stroke-width="2">
<path d="M130,40 h60 M135,40 C135,60 95,70 95,120 C95,170 125,190 160,190 C195,190 225,170 225,120 C225,70 185,60 185,40"/>
<path class="u" d="M110,100 C125,95 195,95 210,100" stroke-dasharray="4 4"/>
<path d="M100,135 q-12,-8 -22,-20 M96,160 q-16,-6 -30,-12 M220,135 q12,-8 22,-20 M224,160 q16,-6 30,-12" stroke="#E0B400"/>
<text x="6" y="70" font-size="12" fill="currentColor" stroke="none">vapour leaves,</text>
<text x="6" y="84" font-size="12" fill="currentColor" stroke="none">taking heat</text>
<text x="128" y="150" font-size="12" fill="currentColor" stroke="none">cool water</text>
<text x="236" y="80" font-size="12" fill="currentColor" stroke="none">wet outer</text>
<text x="236" y="94" font-size="12" fill="currentColor" stroke="none">surface</text>
<text x="112" y="212" font-size="12" fill="currentColor" stroke="none">porous clay wall</text>
</svg>
caption: Water seeps through the porous wall and evaporates outside; the heat it needs comes from the water inside.
part: 160, 120 | Water inside | Loses heat to the wall and stays a few degrees below air temperature.
part: 222, 125 | Wet outer surface | Water that seeped through the pores spreads out and evaporates.
part: 160, 188 | Porous clay wall | Unglazed clay lets water creep through slowly.
```

```ng-numerical
id: h01-matka-cooling
title: How much does a matka cool its water?
question: A clay pot holds {{m}} kg of water. Over a few hours {{e}} g of water evaporates from its outer surface, and all the heat for it comes from the water inside. Taking the latent heat of vaporisation as 2400 kJ/kg and $c = 4.18$ kJ/kg K, by how many degrees does the water cool (ignore heat coming in from the air)?
var: m | 5 | 15 | 1
var: e | 40 | 120 | 10
let: Q = e/1000*2400
answer: Q/(m*4.18)
unit: K
dp: 1
tol: 3
step: Heat taken by evaporation: $Q = m_e L = {{e}}\times10^{-3}\times2400 = {{Q:1}}$ kJ
step: Temperature drop: $\Delta T = \dfrac{Q}{mc} = \dfrac{ {{Q:1}} }{ {{m}}\times4.18 }$
step: $\Delta T =$ **{{Q/(m*4.18):1}} K**. In real life warm air keeps leaking in, so the pot settles a few degrees below the room.
```

**In one breath:** old builders cooled with evaporation (wet clay, khus screens), thermal mass (thick, pale, shaded walls) and moving air (punkahs, fans). Each trick is a law of heat transfer used without equations.

## Storing winter for summer: ice pits and the yakhchal

If you cannot make cold, you can save it. In winter, people across Persia, China, Europe and India cut or froze ice and stored it in deep, insulated pits and [[ice houses|ice-house]] until summer.

The most famous store is the Persian **[[yakhchal]]** ("ice pit"). It is often dated to around 400 BCE, though most of the ones still standing are a few centuries old. On winter nights, water from an underground channel, a **[[qanat]]**, was let into long, shallow pools shaded by a tall wall on the south side. The desert sky is clear and dry, so the water lost heat by [[radiation to the night sky|radiative-cooling]] and froze, even when the air was a little above freezing. Workers broke the ice and stacked it in a deep pit under a tall, cone-shaped dome.

The dome did three jobs. Its walls, up to about two metres thick at the base, were built of a mortar that resisted heat flow. Its height let warm air rise and escape through a hole at the top while the coldest air sank to the ice. And straw and chaff packed between the blocks slowed melting. Meltwater drained to the bottom, where it could even refreeze. Ice made in January was eaten in sherbets and used to chill water in July.

```ng-figure
id: h01-yakhchal
title: Cross-section of a yakhchal
svg:
<svg viewBox="0 0 340 230" role="img" aria-label="Yakhchal: tall cone dome over an underground ice pit, with a shade wall and freezing pool" fill="none" stroke="currentColor" stroke-width="2">
<path d="M10,150 H330"/>
<path d="M60,150 C70,90 110,30 125,22 H135 C150,30 190,90 200,150"/>
<path d="M76,150 C86,96 118,42 128,34 H132 C142,42 174,96 184,150"/>
<path d="M85,150 V205 H175 V150"/>
<rect class="uf" x="95" y="168" width="70" height="30" opacity="0.35"/>
<path d="M126,22 V8 M134,22 V8" stroke-width="1.5"/>
<path d="M130,60 V30" stroke="#E0B400" stroke-dasharray="4 3"/>
<path d="M250,150 V70"/>
<path class="u" d="M225,150 H320" stroke-width="5"/>
<text x="146" y="16" font-size="11" fill="currentColor" stroke="none">vent: warm air out</text>
<text x="196" y="66" font-size="11" fill="currentColor" stroke="none">shade wall</text>
<text x="262" y="140" font-size="11" fill="currentColor" stroke="none">freezing pool</text>
<text x="98" y="222" font-size="11" fill="currentColor" stroke="none">ice pit below ground</text>
<text x="8" y="100" font-size="11" fill="currentColor" stroke="none">thick dome</text>
<text x="8" y="113" font-size="11" fill="currentColor" stroke="none">wall</text>
</svg>
caption: Ice frozen in the shaded pool on winter nights is stored in the deep pit under a thick, tall dome.
part: 130, 183 | Ice pit | Deep and below ground, where the coldest air collects.
part: 68, 130 | Thick dome wall | Heat-resisting mortar, up to about 2 m thick at the base.
part: 130, 45 | Vent at the top | Warm air rises and escapes; cold air stays low.
part: 250, 100 | Shade wall | Blocks the sun so the pool loses heat to the night sky.
part: 232, 150 | Freezing pool | Shallow water radiates heat to the clear sky and freezes.
```

```ng-draw
id: h01-draw-yakhchal
title: Draw the yakhchal
svg: ref: notes#h01-yakhchal
time: 4
```

India had its own ice trade. The *Ain-i-Akbari*, the record of Emperor Akbar's court written by Abul Fazl in the 1590s, describes ice and snow brought to Lahore from the hills to the north, carried by boat and by relays of runners and horses. The same book describes a neater trick for days without ice.

<aside class="discovery"><span class="discovery__kicker">Discovery · Lahore, about 1586</span><b class="discovery__title">Akbar's court chills water with saltpetre</b><p>The <em>Ain-i-Akbari</em> describes how water for the court was cooled: a sealed metal flask of water was turned round and round in a basin of water mixed with saltpetre (potassium nitrate). Saltpetre dissolving in water absorbs heat, so the bath turned cold and the flask with it. The book also records ice carried to the court from the northern hills.</p><p class="discovery__why"><b>Why it matters here:</b> Dissolving a salt can absorb heat. It was one of the first ways to make cold on demand, without waiting for winter.</p></aside>

```ng-numerical
id: h01-ice-for-a-room
title: How much stored ice does it take?
question: A room gains heat at {{P}} W through the afternoon. How many kilograms of ice (at 0 °C, melting to water at 0 °C) would absorb that heat for {{t}} hours? Take $L_f = 334$ kJ/kg.
var: P | 500 | 2000 | 250
var: t | 2 | 6 | 1
let: Q = P*t*3600/1000
answer: Q/334
unit: kg
dp: 0
tol: 2
step: Heat to remove: $Q = Pt = {{P}}\times{{t}}\times3600$ J $= {{Q:0}}$ kJ
step: Ice that melts: $m = \dfrac{Q}{L_f} = \dfrac{ {{Q:0}} }{334}$
step: $m \approx$ **{{Q/334:0}} kg**: a big block every afternoon, which is why ice was a luxury
```

**In one breath:** the yakhchal froze water in shaded pools on clear winter nights and kept the ice all summer in a deep pit under a thick, tall dome; Mughal India carried ice from the hills and chilled water with saltpetre, which absorbs heat as it dissolves.

## Catching the wind: windcatchers and courtyards

A **[[windcatcher]]** (*badgir* in Persian, *malqaf* in Arabic) is a tall tower on a roof with openings near the top. The wind is stronger and cleaner high up, so the tower catches it and sends it down into the house. When there is no wind, the tower still works: the sun heats the tower, the air in it warms and rises out of the top, and air is drawn up out of the rooms below. That is the **[[stack effect]]**, the same buoyancy that makes smoke rise in a chimney. The city of Yazd in Iran is famous for its skyline of windcatchers, and roof scoops of the same kind appear in paintings of Egyptian houses from more than 3000 years ago.

The cleverest houses joined a windcatcher to a qanat. Air was drawn across the cool water of the underground channel and up into the house, cooled both by the earth and by [[evaporation]] on the way.

```ng-steps
id: h01-windcatcher-qanat
title: How a windcatcher and qanat cool a house
svg:
<svg viewBox="0 0 340 220" fill="none" stroke="currentColor" stroke-width="2">
<path d="M10,150 H330"/>
<path d="M60,150 V80 H200 V150"/>
<path d="M170,80 V20 H200 V80"/>
<path d="M175,22 V40 M195,22 V40" stroke-width="1"/>
<path class="u" d="M20,195 H320" stroke-width="5"/>
<path d="M40,150 V195" stroke-dasharray="3 3"/>
<g data-step="1"><path class="flow u" d="M240,30 H205"/><text x="232" y="24" font-size="11" fill="currentColor" stroke="none">wind</text></g>
<g data-step="2"><path class="flow u" d="M185,45 V140 H100"/><text x="96" y="132" font-size="11" fill="currentColor" stroke="none">air into rooms</text></g>
<g data-step="3"><path class="flow" stroke="#E0B400" d="M40,190 V150 Q40,140 60,140 H80"/><text x="48" y="210" font-size="11" fill="currentColor" stroke="none">cool air over qanat water</text></g>
<g data-step="4"><path class="flow" stroke="#E0B400" d="M180,140 V30 H180"/><text x="205" y="70" font-size="11" fill="currentColor" stroke="none">warm air rises out</text></g>
</svg>
step: **Wind is caught high up**, where it is stronger and carries less dust, by openings at the top of the tower.
step: **The tower sends it down** into the rooms, where moving air cools the people inside.
step: **With a qanat below**, air is pulled across cool underground water and is cooled by the earth and by evaporation.
step: **On still days the stack effect takes over**: sun-warmed air rises out of the tower and draws air up through the house.
```

Indian builders reached the same goals with different shapes. The havelis of Rajasthan and the palaces of Fatehpur Sikri use shaded courtyards that fill with cool air at night, stone **jali** screens that break the glare while letting the breeze through, and water channels and fountains for evaporation. Stepwells such as Rani ki Vav in Gujarat stay many degrees cooler at the bottom than at ground level, because the earth a few metres down hardly feels the daily swing of temperature.

```ng-compare
id: h01-compare-old-cooling
title: Two ways to cool a desert house
cols: Windcatcher (badgir) | Courtyard with jali and water
row: Main idea | catch wind high up and push it down; stack effect when still | trap cool night air; shade and evaporation by day
row: Law at work | buoyancy and pressure difference | thermal mass, radiation to the night sky, evaporation
row: Best place | windy, dry deserts (Yazd) | hot, dry plains (Rajasthan, Gujarat)
row: Modern cousin | natural ventilation, solar chimney | night purging, shading, evaporative coolers
```

```ng-explain
id: h01-explain-stack
prompt: In three lines, explain how a windcatcher keeps working on a day with no wind.
lines: 3
```

**In one breath:** a windcatcher catches strong wind high up and sends it into the house, and on still days the stack effect pulls warm air out of the top; joined to a qanat, it also cools the air over underground water. Courtyards, jalis and stepwells use shade, night air and the cool earth.

## Keeping warm: hypocausts, ondol floors and chimneys

Heating has an older and simpler history than cooling, because fire is easy and ice is not. The problem was smoke: an open fire in the middle of a room heats the room and chokes the people in it. Three solutions show the path to modern central heating.

The Romans built the **[[hypocaust]]** ("heat from below"). The floor of a bath or a villa stood on short stacks of tiles, the *pilae*, leaving a hollow space underneath. A furnace outside the room sent hot gases through that space and up through hollow tiles in the walls to the roof. The floor and walls became large warm surfaces, and the smoke never entered the room. Pliny the Elder credits a businessman, Sergius Orata, with making such heated baths popular in the first century BCE.

```ng-figure
id: h01-hypocaust
title: A Roman hypocaust
svg:
<svg viewBox="0 0 340 210" role="img" aria-label="Hypocaust: raised floor on pillars of tiles with hot gases flowing beneath from a furnace and up hollow wall flues" fill="none" stroke="currentColor" stroke-width="2">
<path d="M40,190 H300"/>
<path d="M60,130 H300" stroke-width="4"/>
<path d="M80,190 V130 M115,190 V130 M150,190 V130 M185,190 V130 M220,190 V130 M255,190 V130" stroke-width="6"/>
<path d="M300,190 V40 M285,130 V40"/>
<path d="M10,150 H60 V190 H10" />
<path class="flow" stroke="#E0B400" d="M25,175 H290 V50"/>
<text x="6" y="142" font-size="11" fill="currentColor" stroke="none">furnace</text>
<text x="120" y="120" font-size="11" fill="currentColor" stroke="none">warm floor</text>
<text x="94" y="205" font-size="11" fill="currentColor" stroke="none">pilae (tile stacks)</text>
<text x="200" y="34" font-size="11" fill="currentColor" stroke="none">hollow wall flue</text>
</svg>
caption: Hot gas from the furnace flows under the raised floor and up hollow flues in the wall, so floor and walls warm the room.
part: 30, 168 | Furnace | Burns wood outside the room, so no smoke inside.
part: 168, 160 | Pilae | Stacks of tiles that hold up the floor and leave a hot-gas space.
part: 230, 130 | Raised floor | A large warm surface that heats by radiation and convection.
part: 293, 85 | Wall flue | Hollow tiles carry the gas up and out, warming the wall.
```

Korea developed the **[[ondol]]** ("warm stone"), used for well over a thousand years: the kitchen fire's smoke runs through channels under a stone floor before leaving through a chimney, so the same fire cooks the food and warms the floor people sit and sleep on. In medieval Europe, the **chimney** spread from about the twelfth century, carrying smoke straight up and letting houses have upper floors with their own fireplaces.

Notice the pattern. Each solution separates the **[[combustion]]** from the room and moves heat through a carrier: hot gas under a floor, then (much later) steam or hot water in pipes, and finally warm air in ducts. That separation is the core idea of every central heating system in Chapter 4.

```ng-mnemonic
id: h01-four-old-tricks
title: The four old ways to control heat
trick: **WISE** builders: **W**ater, **I**ce, **S**hade, **E**xhaust
meaning: **W**ater evaporating cools (matka, khus); **I**ce stored from winter (yakhchal); **S**hade and thick walls slow heat; **E**xhaust warm air upwards (windcatcher, chimney).
prompt: Name the four old ways to control heat without machines.
```

```ng-mnemonic
id: h01-hypocaust-name
title: What does hypocaust mean?
trick: **Hypo** = under (like hypodermic, under the skin), **caust** = burn (like caustic)
meaning: A hypocaust is "burning underneath": heat from a furnace flowing under the floor.
prompt: What does the word hypocaust mean?
```

```ng-fill
id: h01-fill-heating
title: Old heating systems
cols: System | Where | How the heat travels
row: Hypocaust | Roman Empire | [[hot gas under a raised floor and up wall flues]]
row: Ondol | Korea | [[kitchen smoke through channels under a stone floor]]
row: Chimney fireplace | medieval Europe | [[radiation from the fire; smoke carried up the chimney]]
```

**In one breath:** the hypocaust and the ondol sent hot smoke under the floor so the fire heated the room without filling it with smoke; the chimney carried smoke away. Separating the fire from the room and moving heat with a carrier is the idea behind all central heating.

# Ch 2 · Motion in a Straight Line

A bus leaves the stop. **Where is it? How fast is that changing? And how fast is *that* changing?** The first answer is position, the second velocity, the third acceleration. One question, asked three times. Describing motion without asking for its cause is called **[[kinematics]]**.

:::tip You need from earlier
- **Slope of a line** (Class 9 Maths): rise ÷ run.
- **Areas** (Class 9): triangle ½ × base × height, rectangle base × height.
- **Speed, velocity, acceleration** (Class 9 Science): first meanings and units.
- **Units** (Chapter 1): 36 km h⁻¹ = 10 m s⁻¹.
:::

*Read alongside [NCERT Physics Part I, Chapter 2](https://ncert.nic.in/textbook/pdf/keph102.pdf). Gold in the drawings always marks a change: a slope, a strip of area, a step.*

## Six puzzles

<figure class="fig" id="six">
<svg viewBox="0 0 340 230" role="img" aria-label="Six puzzles: a speedometer, a ball at the top of its flight, a trip there and back, a minus sign, a falling banknote and two braking cars" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="6" y="6" width="104" height="106" rx="8" class="uf" fill="currentColor" fill-opacity="0.05" stroke="currentColor" stroke-width="1.2"/><circle cx="19" cy="19" r="9" fill="currentColor" stroke="none"/><text x="19" y="23" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">1</text><rect x="118" y="6" width="104" height="106" rx="8" class="uf" fill="currentColor" fill-opacity="0.05" stroke="currentColor" stroke-width="1.2"/><circle cx="131" cy="19" r="9" fill="currentColor" stroke="none"/><text x="131" y="23" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">2</text><rect x="230" y="6" width="104" height="106" rx="8" class="uf" fill="currentColor" fill-opacity="0.05" stroke="currentColor" stroke-width="1.2"/><circle cx="243" cy="19" r="9" fill="currentColor" stroke="none"/><text x="243" y="23" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">3</text><rect x="6" y="118" width="104" height="106" rx="8" class="uf" fill="currentColor" fill-opacity="0.05" stroke="currentColor" stroke-width="1.2"/><circle cx="19" cy="131" r="9" fill="currentColor" stroke="none"/><text x="19" y="135" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">4</text><rect x="118" y="118" width="104" height="106" rx="8" class="uf" fill="currentColor" fill-opacity="0.05" stroke="currentColor" stroke-width="1.2"/><circle cx="131" cy="131" r="9" fill="currentColor" stroke="none"/><text x="131" y="135" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">5</text><rect x="230" y="118" width="104" height="106" rx="8" class="uf" fill="currentColor" fill-opacity="0.05" stroke="currentColor" stroke-width="1.2"/><circle cx="243" cy="131" r="9" fill="currentColor" stroke="none"/><text x="243" y="135" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">6</text><path d="M28,78A32,32 0 0 1 88,78" stroke-width="2"/><path d="M28.7,67.5L34.6,68.8" stroke-width="1"/><path d="M34.5,55.4L39.2,59.1" stroke-width="1"/><path d="M44.9,47L47.6,52.4" stroke-width="1"/><path d="M58,44L58,50" stroke-width="1"/><path d="M71.1,47L68.4,52.4" stroke-width="1"/><path d="M81.5,55.4L76.8,59.1" stroke-width="1"/><path d="M87.3,67.5L81.4,68.8" stroke-width="1"/><path d="M58,76L76,54" stroke-width="2" stroke="#E0B400"/><path d="M74.6,59.8L76,54L70.6,56.5" stroke-width="2" stroke="#E0B400"/><circle cx="58" cy="76" r="3" fill="currentColor" stroke="none"/><text x="58" y="102" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">60 now?</text><path d="M150,100L190,100" stroke-width="1.2"/><path d="M170,98V40" stroke-width="1" stroke-dasharray="3 3"/><circle cx="170" cy="34" r="7" class="uf" fill="currentColor" fill-opacity="0.4" stroke="currentColor" stroke-width="1.2"/><text x="192" y="60" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">v = 0</text><text x="192" y="78" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">a = ?</text><path d="M244,56L318,56" stroke-width="1.8"/><path d="M312.6,58.6L318,56L312.6,53.4" stroke-width="1.8"/><path d="M318,78L244,78" stroke-width="1.8"/><path d="M249.4,75.4L244,78L249.4,80.6" stroke-width="1.8"/><text x="281" y="50" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">30 km/h</text><text x="281" y="95" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">60 km/h</text><text x="286" y="24" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">average?</text><text x="58" y="158" font-size="15" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">a = −2</text><text x="58" y="176" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">m s⁻²</text><text x="58" y="206" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">slowing?</text><rect x="152" y="132" width="20" height="48" rx="2" class="uf" fill="currentColor" fill-opacity="0.2" stroke="currentColor" stroke-width="1.2"/><text x="162" y="160" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">₹10</text><path d="M126,186Q142,176 151,184" stroke-width="2"/><path d="M198,186Q182,176 173,184" stroke-width="2"/><path d="M162,184L162,200" stroke-width="1.6" stroke="#E0B400"/><path d="M159.4,194.6L162,200L164.6,194.6" stroke-width="1.6" stroke="#E0B400"/><text x="170" y="217" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">catch it?</text><path d="M240,166L240,158L248,157L253,149L267,149L273,157L281,159L281,166Z" class="uf" fill="currentColor" fill-opacity="0.35" stroke="currentColor" stroke-width="1.2"/><circle cx="250" cy="166" r="4" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="1.2"/><circle cx="271" cy="166" r="4" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="1.2"/><path d="M240,202L240,194L248,193L253,185L267,185L273,193L281,195L281,202Z" class="uf" fill="currentColor" fill-opacity="0.35" stroke="currentColor" stroke-width="1.2"/><circle cx="250" cy="202" r="4" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="1.2"/><circle cx="271" cy="202" r="4" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="1.2"/><text x="311" y="164" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">70</text><text x="311" y="200" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">100</text><path d="M290,150L290,210" stroke-width="1" stroke-dasharray="3 3"/>
</svg>
<figcaption>Six puzzles. Every one of them mixes up a quantity with the change of that quantity.</figcaption>
</figure>

1. A speedometer says 60 km/h **now**. In an instant no time passes and no distance is covered. So what is it telling you?
2. A ball thrown straight up stops at the top. Is its acceleration zero there?
3. You go to town at 30 km/h and return at 60 km/h. What is your average speed? Not 45.
4. A body has the acceleration −2 m s⁻². Is it slowing down?
5. A ₹10 note hangs with its middle between your open finger and thumb. A friend lets go. Why do you nearly always miss it?
6. Two equal cars brake side by side, one from 70 km/h, one from 100 km/h. The slower one just stops in time. How fast is the other one going at that spot?

```ng-explain
id: six-guess
prompt: On paper, write 1 to 6 with a guess for each. Leave a line free under every guess.
lines: 3
answer: Keep the page. The section “The six puzzles, answered” returns to all of them.
```

**In one breath:** Keep position, its change and the change of that change apart.

## A body as a point

A train 200 m long travels 300 km. Its length is tiny beside the journey, so we shrink it to a dot: a **[[point object|point-object]]**: a body whose size is much smaller than the distance it moves in a reasonable time.

The same train crossing a 100 m bridge is *not* a point. The choice depends on the question, not on the body.

```ng-fill
id: point-or-not
title: Point object or not?
cols: Motion | A point?
row: A bus from Delhi to Agra | [[yes: 10 m beside 200 km]]
row: A cricket ball spinning off the pitch | [[no: its spin decides the turn]]
row: A cyclist on a long circular road | [[yes]]
row: A cup rolling off a table | [[no: its size is near the height of the fall]]
```

**In one breath:** Treat a body as a point when its size is small beside its journey.

## Where is it?

<figure class="fig" id="road">
<svg viewBox="0 0 340 128" role="img" aria-label="A straight road with the origin at a school gate, a shop at plus 300 metres and a park at minus 200 metres" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M14,76L330,76" stroke-width="1.6"/><path d="M324.6,78.6L330,76L324.6,73.4" stroke-width="1.6"/><path d="M30,72L30,80" stroke-width="1.1"/><text x="30" y="95" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">−300</text><path d="M70,72L70,80" stroke-width="1.1"/><text x="70" y="95" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">−200</text><path d="M110,72L110,80" stroke-width="1.1"/><text x="110" y="95" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">−100</text><path d="M150,72L150,80" stroke-width="1.1"/><text x="150" y="95" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">0</text><path d="M190,72L190,80" stroke-width="1.1"/><text x="190" y="95" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">100</text><path d="M230,72L230,80" stroke-width="1.1"/><text x="230" y="95" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">200</text><path d="M270,72L270,80" stroke-width="1.1"/><text x="270" y="95" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">300</text><text x="326" y="95" font-size="11" text-anchor="end" fill="currentColor" stroke="none">x (m)</text><circle cx="150" cy="76" r="3.4" fill="currentColor" stroke="none"/><text x="150" y="40" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">gate O</text><path d="M150,46L150,70" stroke-width="1" stroke-dasharray="3 3"/><circle cx="270" cy="76" r="3.4" fill="currentColor" stroke="none"/><text x="270" y="40" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">shop</text><path d="M270,46L270,70" stroke-width="1" stroke-dasharray="3 3"/><circle cx="70" cy="76" r="3.4" fill="currentColor" stroke="none"/><text x="70" y="40" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">park</text><path d="M70,46L70,70" stroke-width="1" stroke-dasharray="3 3"/><text x="170" y="120" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">positive this way →</text>
</svg>
<figcaption>One line, one origin, one positive side. The park is at x = −200 m.</figcaption>
</figure>

For motion along a line, **[[rectilinear motion|rectilinear-motion]]**, one number gives the place, if two things are fixed first: an **[[origin]]** O and a **positive direction**. Then the shop is at $x=+300$ m and the park at $x=-200$ m.

Both are your free choice; another choice changes the numbers, not the motion. A body **at rest** keeps its x; a body **in motion** changes it with time, as judged from your [[frame of reference|frame-of-reference]].

:::tip Say it first
Write “origin at …, upward positive” as the first line of every problem. Most sign mistakes are made before the first equation.
:::

```ng-explain
id: shift-origin
prompt: The shop becomes the origin and left becomes positive. Where are the gate and the park now?
lines: 2
answer: Gate +300 m, park +500 m. The distances between places stay the same.
```

**In one breath:** Position is a signed number, once an origin and a positive side are chosen.

## How far, and how far away

<figure class="fig" id="path">
<svg viewBox="0 0 340 150" role="img" aria-label="A walk from the gate to the shop and back past the gate to the park: path 800 metres, displacement minus 200 metres" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,112L320,112" stroke-width="1.4"/><circle cx="40" cy="112" r="3.4" fill="currentColor" stroke="none"/><text x="40" y="130" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">park</text><text x="40" y="144" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">−200 m</text><circle cx="140" cy="112" r="3.4" fill="currentColor" stroke="none"/><text x="140" y="130" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">gate</text><text x="140" y="144" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">0</text><circle cx="290" cy="112" r="3.4" fill="currentColor" stroke="none"/><text x="290" y="130" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">shop</text><text x="290" y="144" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">300 m</text><path d="M140,34L288,34" class="u" stroke-width="1.8"/><path d="M282.6,36.6L288,34L282.6,31.4" class="u" stroke-width="1.8"/><text x="214" y="28" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">300 m</text><path d="M290,34Q302,46 290,58" class="u" stroke-width="1.8"/><path d="M290,58L42,58" class="u" stroke-width="1.8"/><path d="M47.4,55.4L42,58L47.4,60.6" class="u" stroke-width="1.8"/><text x="180" y="53" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">500 m</text><path d="M140,90L42,90" stroke-width="3" stroke="#E0B400"/><path d="M49.2,86.5L42,90L49.2,93.5" stroke-width="3" stroke="#E0B400"/><text x="148" y="94" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">displacement −200 m</text>
</svg>
<figcaption>Path length 800 m, displacement −200 m.</figcaption>
</figure>

You walk from the gate to the shop, then back past the gate to the park.

- **[[Path length|path-length]]:** all the ground covered, 300 + 500 = 800 m. It never decreases.
- **[[Displacement|displacement]]:** the change of position.

$$\Delta x=x_2-x_1$$

Here Δx = −200 − 0 = −200 m.

The size of the displacement is never more than the path length. They are equal only if the body **never turns back**.

```ng-numerical
id: path-disp
title: There and part of the way back
question: Zoya walks {{a}} m in the positive direction, then {{b}} m back. What is her displacement?
var: a | 100 | 400 | 20
var: b | 120 | 500 | 20
answer: a-b
unit: m
dp: 0
tol: 0.5
step: Path length: ${{a}}+{{b}}={{a+b}}$ m
step: Displacement: ${{a}}-{{b}}=$ **{{a-b}} m**, sign included
```

**In one breath:** Path length adds every step; displacement compares only the end with the start.

## Reading a position–time graph

```ng-figure
id: day
title: Asha’s forty minutes
svg:
<svg viewBox="0 0 340 206" role="img" aria-label="Position–time graph with four straight parts: out, resting, faster out, and back" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M44,166L320,166" stroke-width="1.2"/><path d="M315.5,168.2L320,166L315.5,163.8" stroke-width="1.2"/><path d="M44,166L44,24" stroke-width="1.2"/><path d="M46.2,28.5L44,24L41.8,28.5" stroke-width="1.2"/><text x="323" y="170" font-size="12" text-anchor="start" font-style="italic" fill="currentColor" stroke="none">t</text><text x="44" y="19" font-size="12" text-anchor="middle" font-style="italic" fill="currentColor" stroke="none">x</text><path d="M44,166L110,116.8L176,116.8L209,43L308,166" class="u" stroke-width="2.4"/><path d="M110,166L110,116.8" stroke-width="0.8" stroke-dasharray="2 4"/><path d="M176,166L176,116.8" stroke-width="0.8" stroke-dasharray="2 4"/><path d="M209,166L209,43" stroke-width="0.8" stroke-dasharray="2 4"/><text x="110" y="181" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">10</text><text x="176" y="181" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">20</text><text x="209" y="181" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">25</text><text x="308" y="181" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">40</text><path d="M40,116.8L44,116.8" stroke-width="1"/><text x="37" y="120.8" font-size="11" text-anchor="end" fill="currentColor" stroke="none">600</text><path d="M40,43L44,43" stroke-width="1"/><text x="37" y="47" font-size="11" text-anchor="end" fill="currentColor" stroke="none">1500</text><text x="37" y="170" font-size="11" text-anchor="end" fill="currentColor" stroke="none">0</text><text x="58" y="20" font-size="11" text-anchor="start" fill="currentColor" stroke="none">(m)</text>
</svg>
caption: Time in minutes, position in metres from her home.
part: 77, 141 | Walking out | 600 m in 10 min: 1 m s⁻¹.
part: 143, 117 | Flat | Position stays the same: she is at rest.
part: 192, 80 | Steeper | 900 m in 5 min: 3 m s⁻¹, by auto.
part: 258, 104 | Falling | Position decreases: she comes back, velocity −1.67 m s⁻¹.
```

The graph is **not a picture of the road**, which is straight all the time.

| Line | Meaning |
|---|---|
| flat | at rest |
| straight and rising | steady, forwards |
| straight and falling | steady, backwards |
| steeper | faster |
| two lines cross | same place, same time |

```ng-explain
id: read-day
prompt: Find Asha’s path length and her displacement for the whole 40 minutes.
lines: 2
answer: Path length 1500 + 1500 = 3000 m. Displacement 0: she is home again.
```

```ng-video
id: video-pt
title: Position-time graphs | Grade 11 | Physics | NCERT | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=E6U3F-F75Mk
channel: Khan Academy India - English
note: Then draw your own way to school as a position–time graph, with one stop on the way.
```

**In one breath:** Height is the place, steepness is the velocity, and a flat line is rest.

## A robot and a hole

A toy robot goes 4 m forward, 2 m back, again and again, 1 m every second. A hole is 10 m from the start. When does it fall in?

Quick guess: 2 m in every 6 s, so 30 s. Draw it.

<figure class="fig" id="robot">
<svg viewBox="0 0 340 196" role="img" aria-label="Position–time graph of a toy robot that goes four metres forward and two metres back again and again, reaching ten metres at 22 seconds" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M36,160L320,160" stroke-width="1.2"/><path d="M315.5,162.2L320,160L315.5,157.8" stroke-width="1.2"/><path d="M36,160L36,22" stroke-width="1.2"/><path d="M38.2,26.5L36,22L33.8,26.5" stroke-width="1.2"/><text x="323" y="164" font-size="12" text-anchor="start" font-style="italic" fill="currentColor" stroke="none">t</text><text x="36" y="17" font-size="12" text-anchor="middle" font-style="italic" fill="currentColor" stroke="none">x</text><path d="M36,136L306,136" stroke-width="0.5" stroke-dasharray="1 4"/><text x="30" y="140" font-size="11" text-anchor="end" fill="currentColor" stroke="none">2</text><path d="M36,112L306,112" stroke-width="0.5" stroke-dasharray="1 4"/><text x="30" y="116" font-size="11" text-anchor="end" fill="currentColor" stroke="none">4</text><path d="M36,88L306,88" stroke-width="0.5" stroke-dasharray="1 4"/><text x="30" y="92" font-size="11" text-anchor="end" fill="currentColor" stroke="none">6</text><path d="M36,64L306,64" stroke-width="0.5" stroke-dasharray="1 4"/><text x="30" y="68" font-size="11" text-anchor="end" fill="currentColor" stroke="none">8</text><path d="M36,40L306,40" stroke-width="0.5" stroke-dasharray="1 4"/><text x="30" y="44" font-size="11" text-anchor="end" fill="currentColor" stroke="none">10</text><path d="M36,160L82.4,112L105.6,136L152,88L175.2,112L221.6,64L244.8,88L291.2,40" class="u" stroke-width="2.2"/><path d="M105.6,160L105.6,164" stroke-width="1"/><text x="105.6" y="177" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">6</text><path d="M175.2,160L175.2,164" stroke-width="1"/><text x="175.2" y="177" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">12</text><path d="M244.8,160L244.8,164" stroke-width="1"/><text x="244.8" y="177" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">18</text><path d="M291.2,160L291.2,164" stroke-width="1"/><text x="291.2" y="177" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">22</text><text x="312" y="177" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">s</text><path d="M291.2,160L291.2,40" stroke-width="1" stroke-dasharray="3 3"/><circle cx="291.2" cy="40" r="3.6" fill="currentColor" stroke="none"/><text x="268" y="24" font-size="12" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">hole</text><text x="48" y="20" font-size="11" text-anchor="start" fill="currentColor" stroke="none">(m)</text>
</svg>
<figcaption>The graph reaches 10 m before the average says so.</figcaption>
</figure>

After three rounds, at 18 s, it stands at 6 m. The next 4 m forward end in the hole: **22 s**.

```ng-explain
id: robot-check
prompt: A snail climbs 3 m up a 9 m wall by day and slips 2 m every night. On which day does it reach the top?
lines: 2
answer: After 6 days and nights it is at 6 m. On day 7 it climbs the last 3 m. Not on day 9.
```

**In one breath:** When motion goes forward and back, draw it; the average misses the last step.

## Average velocity is a slope

<figure class="fig" id="chord">
<svg viewBox="0 0 340 196" role="img" aria-label="On a position–time curve the slope of the chord between two points is the average velocity" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M40,164L310,164" stroke-width="1.2"/><path d="M305.5,166.2L310,164L305.5,161.8" stroke-width="1.2"/><path d="M40,164L40,24" stroke-width="1.2"/><path d="M42.2,28.5L40,24L37.8,28.5" stroke-width="1.2"/><text x="313" y="168" font-size="12" text-anchor="start" font-style="italic" fill="currentColor" stroke="none">t</text><text x="40" y="19" font-size="12" text-anchor="middle" font-style="italic" fill="currentColor" stroke="none">x</text><path d="M40,144.8L47.9,144.6L55.8,144.3L63.8,143.7L71.7,142.8L79.6,141.8L87.5,140.4L95.4,138.9L103.4,137.1L111.3,135L119.2,132.8L127.1,130.3L135,127.5L143,124.5L150.9,121.3L158.8,117.8L166.7,114.1L174.6,110.1L182.6,105.9L190.5,101.5L198.4,96.8L206.3,91.9L214.2,86.7L222.2,81.3L230.1,75.7L238,69.8L245.9,63.7L253.8,57.4L261.8,50.8L269.7,43.9L277.6,36.9" class="u" stroke-width="2.2"/><path d="M106,136.4L251.2,59.5" stroke-width="2.2" stroke="#E0B400"/><path d="M106,136.4L251.2,136.4" stroke-width="1.3" stroke-dasharray="4 3"/><path d="M251.2,136.4L251.2,59.5" stroke-width="1.3" stroke-dasharray="4 3"/><circle cx="106" cy="136.4" r="3.6" fill="currentColor" stroke="none"/><circle cx="251.2" cy="59.5" r="3.6" fill="currentColor" stroke="none"/><text x="102" y="127.4" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">P₁</text><text x="237.2" y="53.5" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">P₂</text><text x="192.6" y="151.4" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">Δt</text><text x="259.2" y="98" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">Δx</text>
</svg>
<figcaption>Average velocity from P₁ to P₂ = slope of the straight line joining them.</figcaption>
</figure>

:::formula Average velocity
$$\bar v=\frac{x_2-x_1}{t_2-t_1}=\frac{\Delta x}{\Delta t}$$

Unit m s⁻¹. It carries the sign of the displacement.
:::

On a graph this is rise ÷ run, the **[[slope]]** of the **[[chord]]**. **[[Average velocity|average-velocity]]** ignores what happened in between.

A child who grows from 110 cm to 122 cm in two years has an average growth rate of 6 cm a year. On a clinic’s height chart, that is the slope of a chord.

```ng-numerical
id: avg-vel
title: Slope of a chord
question: A cyclist is at x = {{p}} m when t = {{a}} s, and at x = {{q}} m when t = {{a+10}} s. What is the average velocity?
var: p | 10 | 90 | 10
var: q | 20 | 160 | 10
var: a | 2 | 8 | 1
answer: (q-p)/10
unit: m s⁻¹
dp: 1
tol: 1
step: $\Delta x={{q}}-{{p}}={{q-p}}$ m
step: $\Delta t=10$ s
step: $\bar v=$ **{{(q-p)/10:1}} m s⁻¹**
```

**In one breath:** Average velocity is displacement over time, the slope of the chord.

## Average speed

**[[Average speed|average-speed]]** = total path length ÷ total time. It has no sign.

Path length is never less than the displacement, so average speed is **never less** than the size of the average velocity. They are equal only without turning back. Asha: 3000 m in 40 min gives an average speed of 1.25 m s⁻¹, but an average velocity of zero.

```ng-compare
id: speed-velocity
title: Two averages
cols: Average speed | Average velocity
row: Uses | path length | displace­ment
row: Sign | never | plus or minus
row: Back at the start | not zero | zero
```

**In one breath:** Speed counts the ground covered, velocity counts the place reached.

## Two speeds, equal distances

<figure class="fig" id="mean">
<svg viewBox="0 0 340 120" role="img" aria-label="Going 60 kilometres takes two hours at 30 and one hour at 60" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="20" y="30" width="200" height="26" rx="0" class="uf" fill="currentColor" fill-opacity="0.2" stroke="currentColor" stroke-width="1.2"/><rect x="220" y="30" width="100" height="26" rx="0" fill="#E0B400" fill-opacity="0.35" stroke="currentColor" stroke-width="1.2"/><text x="120" y="48" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">30 km/h for 2 h</text><text x="270" y="48" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">60 for 1 h</text><text x="170" y="20" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">time spent at each speed</text><text x="170" y="80" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">120 km ÷ 3 h = 40 km/h</text><text x="170" y="102" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">not 45</text>
</svg>
<figcaption>The slow half of the way takes twice the time, so it counts twice.</figcaption>
</figure>

Out at 30 km/h, back at 60 km/h, 60 km each way. The slow half lasts longer.

:::formula Average speed over two equal distances
$$v_{av}=\frac{2v_1v_2}{v_1+v_2}$$

For two equal **times**, it is the simple mean ½(v₁ + v₂).
:::

```ng-numerical
id: two-speeds
title: Out and back
question: A van goes to a village at {{a}} km/h and returns along the same road at {{b}} km/h. What is its average speed?
var: a | 20 | 40 | 5
var: b | 45 | 80 | 5
answer: 2*a*b/(a+b)
unit: km/h
dp: 1
tol: 1
step: $v_{av}=\dfrac{2v_1v_2}{v_1+v_2}$
step: $=\dfrac{ 2\times{{a}}\times{{b}} }{ {{a+b}} }=$ **{{2*a*b/(a+b):1}} km/h**
step: The simple mean would be {{(a+b)/2:1}} km/h, too high.
```

**In one breath:** Average speed is total path over total time, never the mean of the speeds by habit.

## What does a speedometer show?

An average needs two instants. How can there be a speed at **one**? Shrink the interval and watch. A car moves as $x=2t^2$ (metres, seconds). Take intervals that begin at t = 3 s (s, m, m s⁻¹):

| $\Delta t$ | $\Delta x$ | $\Delta x/\Delta t$ |
|---|---|---|
| 1 | 14 | 14 |
| 0.1 | 1.22 | 12.2 |
| 0.01 | 0.1202 | 12.02 |
| 0.001 | 0.012002 | 12.002 |

The distance shrinks to nothing, and so does the time. Their **ratio** does not. It settles on 12.

The reason is in the algebra. With an interval h,

$$\begin{aligned}\frac{\Delta x}{\Delta t}&=\frac{2(3+h)^2-2(3)^2}{h}\\&=12+2h\end{aligned}$$

As h goes to 0, this goes to 12.

```ng-explain
id: shrink-check
prompt: For x = 5t², find Δx/Δt for an interval h starting at t = 2 s. What does it settle on?
lines: 3
answer: [5(2 + h)² − 20] ÷ h = 20 + 5h, which goes to 20 m s⁻¹.
```

```ng-video
id: video-paradox
title: The paradox of the derivative | Chapter 2, Essence of calculus
youtube: https://www.youtube.com/watch?v=9vKqVkMQHKk
channel: 3Blue1Brown
note: Stop when the car's graph has been explained. Then write in two lines what “speed at an instant” really means.
```

**In one breath:** Speed at an instant is the value the average settles on as the interval shrinks.

## The tangent

```ng-steps
id: zoom
title: From chord to tangent
svg:
<svg viewBox="0 0 340 196" role="img" aria-label="Chords from P get shorter and turn into the tangent at P" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<g data-step="1"><path d="M36,168L312,168" stroke-width="1.2"/><path d="M307.5,170.2L312,168L307.5,165.8" stroke-width="1.2"/><path d="M36,168L36,22" stroke-width="1.2"/><path d="M38.2,26.5L36,22L33.8,26.5" stroke-width="1.2"/><text x="315" y="172" font-size="12" text-anchor="start" font-style="italic" fill="currentColor" stroke="none">t</text><text x="36" y="17" font-size="12" text-anchor="middle" font-style="italic" fill="currentColor" stroke="none">x</text><path d="M36,166L43.8,165.9L51.6,165.4L59.4,164.7L67.2,163.6L75,162.3L82.8,160.7L90.6,158.7L98.4,156.5L106.2,154L114,151.2L121.8,148.1L129.6,144.6L137.4,140.9L145.2,136.9L153,132.6L160.8,128L168.6,123.1L176.4,117.9L184.2,112.4L192,106.6L199.8,100.5L207.6,94.1L215.4,87.5L223.2,80.5L231,73.2L238.8,65.6L246.6,57.8L254.4,49.6L262.2,41.1L270,32.4" class="u" stroke-width="2.2"/><circle cx="140" cy="139.6" r="4" fill="currentColor" stroke="none"/><text x="132" y="131.6" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">P</text></g><g data-step="1"><path d="M140,139.6L254.4,49.6" stroke-width="1.6" stroke="#E0B400"/><circle cx="254.4" cy="49.6" r="3.2" fill="currentColor" stroke="none"/><text x="248.4" y="43.6" font-size="12" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">Q₁</text></g><g data-step="2"><path d="M140,139.6L212.8,89.7" stroke-width="1.6" stroke="#E0B400"/><circle cx="212.8" cy="89.7" r="3.2" fill="currentColor" stroke="none"/><text x="206.8" y="83.7" font-size="12" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">Q₂</text></g><g data-step="3"><path d="M140,139.6L176.4,117.9" stroke-width="1.6" stroke="#E0B400"/><circle cx="176.4" cy="117.9" r="3.2" fill="currentColor" stroke="none"/><text x="184.4" y="130.9" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">Q₃</text></g><g data-step="4"><path d="M85.4,167.3L275.2,71" stroke-width="3" stroke="#E0B400"/><text x="244" y="112.8" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">tangent</text></g>
</svg>
step: The chord PQ₁ gives an average velocity over a long interval.
step: Bring Q nearer. The chord turns a little.
step: Nearer still. It turns less and less.
step: **The tangent at P:** its slope is the velocity at that instant.
```

:::formula Instantaneous velocity
$$v=\lim_{\Delta t\to0}\frac{\Delta x}{\Delta t}=\frac{dx}{dt}$$

Slope of the **[[tangent]]** to the x–t graph.
:::

This is the **[[instantaneous velocity|instantaneous-velocity]]**, or simply *the* velocity. The sign $\lim$ is read “[[limit]] as Δt goes to zero”.

```ng-graph
id: tangent-graph
title: Shrink the interval yourself
x: t (s) | 0 | 6
y: x (m) | 0 | 80
curve: position | 2*x^2
curve: chord | 2*p^2 + (4*p+2*h)*(x-p)
slider: p | start (s) | 0.5 | 4 | 0.1 | 2
slider: h | interval Δt (s) | 0.01 | 2 | 0.01 | 2
preset: wide | h=2
preset: narrow | h=0.5
preset: tangent | h=0.01
note: Make Δt small. The line stops moving, and its slope is the velocity at the start.
```

```ng-video
id: video-tangent
title: Slope of the tangent gives us instantaneous velocity | Motion in 1-D | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=-CVe2ArC2VI
channel: Khan Academy India - English
note: Draw a curve, mark three points and draw the tangents with a ruler. Which point is the fastest?
```

```ng-explain
id: tangent-check
prompt: On the curve above, is the velocity at P larger or smaller than the average velocity from P to Q₁? Why?
lines: 2
answer: Smaller. The tangent at P is less steep than the chord PQ₁, because the curve bends upwards.
```

**In one breath:** Velocity at an instant is dx/dt, the slope of the tangent.

## Three rules of differentiation

Differentiation gives the same answer at once. Three rules are enough here.

:::formula Rules for finding a rate
$$\frac{d}{dt}(t^n)=n\,t^{n-1}$$

A constant number multiplies through. The [[derivative]] of a constant alone is 0. Terms are done one by one.
:::

:::skeleton Position to velocity
**Given:** $x=5+2t^2$ (m, s)

**Rule:** $v=\dfrac{dx}{dt}=0+2\times2t$

$v=4t$

**At t = 0:** 0. **At t = 3 s:** 12 m s⁻¹

**Average from 1 s to 3 s:** $\dfrac{23-7}{3-1}$

$$\boxed{8\ \text{m s}^{-1}}$$
:::

The 5 vanished: where you start does not change how fast you go.

```ng-numerical
id: differentiate
title: Find a velocity
question: A body moves as x = {{a}}t² + {{b}}t + 6 (m, s). What is its velocity at t = {{t}} s?
var: a | 1 | 5 | 1
var: b | 1 | 9 | 1
var: t | 1 | 5 | 1
answer: 2*a*t+b
unit: m s⁻¹
dp: 0
tol: 0.5
step: $v=\dfrac{dx}{dt}={{2*a}}\,t+{{b}}$
step: $={{2*a}}\times{{t}}+{{b}}=$ **{{2*a*t+b}} m s⁻¹**
```

**In one breath:** Bring the power down, lower it by one, and drop the constants.

## Speed at an instant

Over a trip the two averages can differ. At one instant they **cannot**: in a time too short to turn round, path length and displacement have the same size. So

$$\text{speed}=|v|$$

Velocities of +24 and −24 m s⁻¹ are different; the speed is 24 m s⁻¹ in both. That is what a speedometer shows: the size, never the direction.

```ng-explain
id: speed-check
prompt: Can a body have zero speed and non-zero velocity at the same instant? Give a reason.
lines: 2
answer: No. Speed is the size of the velocity. If the size is zero, the velocity is zero.
```

**In one breath:** At an instant, speed is simply the size of the velocity.

## The change of the change

Velocity may change too. Should we count its gain for every metre, or for every second? Galileo studied falling bodies. For every metre the gain gets smaller and smaller; for every **second** it stays the same. So we use time:

:::formula Average acceleration
$$\bar a=\frac{v_2-v_1}{t_2-t_1}=\frac{\Delta v}{\Delta t}$$

Unit m s⁻². Slope of a chord on the **v–t** graph.
:::

**[[Acceleration]]** of 3 m s⁻² means: every second the velocity gains 3 m s⁻¹. Blood leaving the heart goes from rest to about 1 m s⁻¹ in about 0.1 s. That is 10 m s⁻², as much as a falling stone.

```ng-numerical
id: avg-acc
title: Metres per second, every second
question: A scooter goes from {{u}} km/h to {{v}} km/h in {{t}} s. What is its average acceleration in m s⁻²?
var: u | 0 | 18 | 9
var: v | 36 | 72 | 9
var: t | 4 | 10 | 1
answer: (v-u)/3.6/t
unit: m s⁻²
dp: 2
tol: 2
step: $\Delta v={{v-u}}\div3.6={{(v-u)/3.6:2}}$ m s⁻¹
step: $\bar a={{(v-u)/3.6:2}}\div{{t}}=$ **{{(v-u)/3.6/t:2}} m s⁻²**
```

**In one breath:** Acceleration is the velocity gained in every second.

## Acceleration at an instant

The same shrinking works again:

:::formula Instantaneous acceleration
$$a=\frac{dv}{dt}=\frac{d^2x}{dt^2}$$

Slope of the tangent to the v–t graph.
:::

:::skeleton Two steps down
**Given:** $x=2t^3-9t^2+12t+1$ (m, s)

**Once:** $v=6t^2-18t+12$

$v=6(t-1)(t-2)$

**Twice:** $a=12t-18$

**At rest:** $v=0$ at t = 1 s and 2 s

**There:** $a=-6$ and $+6$ m s⁻²

$$\boxed{\text{at rest, yet accelerating}}$$
:::

A change of direction is an acceleration as well, even at steady speed. On a line, the only new direction is backwards.

```ng-explain
id: a-zero
prompt: For the same motion, when is the acceleration zero, and what is the velocity then?
lines: 2
answer: 12t − 18 = 0 at t = 1.5 s. Then v = 6(0.5)(−0.5) = −1.5 m s⁻¹.
```

**In one breath:** Differentiate x once for the velocity, twice for the acceleration.

## Is minus slowing down?

<figure class="fig" id="signs">
<svg viewBox="0 0 340 190" role="img" aria-label="Four cases of velocity and acceleration arrows on a car: same direction speeds up, opposite slows down" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="8" y="8" width="158" height="82" rx="8" class="uf" fill="currentColor" fill-opacity="0.05" stroke="currentColor" stroke-width="1.2"/><path d="M67,60L67,52L75,51L80,43L94,43L100,51L108,53L108,60Z" class="uf" fill="currentColor" fill-opacity="0.35" stroke="currentColor" stroke-width="1.2"/><circle cx="77" cy="60" r="4" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="1.2"/><circle cx="98" cy="60" r="4" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="1.2"/><path d="M73,30L131,30" class="u" stroke-width="2.2"/><path d="M125.6,32.6L131,30L125.6,27.4" class="u" stroke-width="2.2"/><text x="63" y="34" font-size="13" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">v</text><path d="M121,52L151,52" stroke-width="2.4" stroke="#E0B400"/><path d="M145.6,54.6L151,52L145.6,49.4" stroke-width="2.4" stroke="#E0B400"/><text x="136" y="68" font-size="13" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">a</text><text x="87" y="83" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">speeding up</text><rect x="174" y="8" width="158" height="82" rx="8" class="uf" fill="currentColor" fill-opacity="0.05" stroke="currentColor" stroke-width="1.2"/><path d="M233,60L233,52L241,51L246,43L260,43L266,51L274,53L274,60Z" class="uf" fill="currentColor" fill-opacity="0.35" stroke="currentColor" stroke-width="1.2"/><circle cx="243" cy="60" r="4" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="1.2"/><circle cx="264" cy="60" r="4" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="1.2"/><path d="M239,30L297,30" class="u" stroke-width="2.2"/><path d="M291.6,32.6L297,30L291.6,27.4" class="u" stroke-width="2.2"/><text x="229" y="34" font-size="13" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">v</text><path d="M219,52L189,52" stroke-width="2.4" stroke="#E0B400"/><path d="M194.4,49.4L189,52L194.4,54.6" stroke-width="2.4" stroke="#E0B400"/><text x="204" y="68" font-size="13" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">a</text><text x="253" y="83" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">slowing down</text><rect x="8" y="98" width="158" height="82" rx="8" class="uf" fill="currentColor" fill-opacity="0.05" stroke="currentColor" stroke-width="1.2"/><path d="M108,150L108,142L100,141L95,133L81,133L75,141L67,143L67,150Z" class="uf" fill="currentColor" fill-opacity="0.35" stroke="currentColor" stroke-width="1.2"/><circle cx="77" cy="150" r="4" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="1.2"/><circle cx="98" cy="150" r="4" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="1.2"/><path d="M101,120L43,120" class="u" stroke-width="2.2"/><path d="M48.4,117.4L43,120L48.4,122.6" class="u" stroke-width="2.2"/><text x="111" y="124" font-size="13" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">v</text><path d="M53,142L23,142" stroke-width="2.4" stroke="#E0B400"/><path d="M28.4,139.4L23,142L28.4,144.6" stroke-width="2.4" stroke="#E0B400"/><text x="38" y="158" font-size="13" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">a</text><text x="87" y="173" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">speeding up</text><rect x="174" y="98" width="158" height="82" rx="8" class="uf" fill="currentColor" fill-opacity="0.05" stroke="currentColor" stroke-width="1.2"/><path d="M274,150L274,142L266,141L261,133L247,133L241,141L233,143L233,150Z" class="uf" fill="currentColor" fill-opacity="0.35" stroke="currentColor" stroke-width="1.2"/><circle cx="243" cy="150" r="4" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="1.2"/><circle cx="264" cy="150" r="4" class="uf" fill="currentColor" fill-opacity="0.7" stroke="currentColor" stroke-width="1.2"/><path d="M267,120L209,120" class="u" stroke-width="2.2"/><path d="M214.4,117.4L209,120L214.4,122.6" class="u" stroke-width="2.2"/><text x="277" y="124" font-size="13" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">v</text><path d="M287,142L317,142" stroke-width="2.4" stroke="#E0B400"/><path d="M311.6,144.6L317,142L311.6,139.4" stroke-width="2.4" stroke="#E0B400"/><text x="302" y="158" font-size="13" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">a</text><text x="253" y="173" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">slowing down</text>
</svg>
<figcaption>Same direction: faster. Opposite directions: slower. The sign of a alone decides nothing.</figcaption>
</figure>

The sign of the acceleration only says which way it **points**, on the axis you chose. To see whether a body slows, compare it with the velocity.

:::tip The one test
v and a with the **same** sign: speeding up. **Opposite** signs: slowing down ([[retardation]]). A falling ball with upward positive has v < 0 and a < 0, so it speeds up.
:::

```ng-fill
id: sign-fill
title: Speeding up or slowing down?
cols: v and a | What happens
row: v = +5, a = −2 | [[slowing down]]
row: v = −5, a = −2 | [[speeding up, backwards]]
row: v = −5, a = +2 | [[slowing down]]
row: v = 0, a = −2 | [[starting to move backwards]]
```

```ng-mnemonic
id: same-signs
title: Faster or slower?
trick: **S**ame **S**igns **S**peed up
meaning: **S**ame **S**igns of v and a: **S**peed grows. Different signs: speed falls.
prompt: v is negative and a is negative. Is the body speeding up or slowing down?
```

**In one breath:** Same signs speed up, different signs slow down.

## At the very top

<figure class="fig" id="top">
<svg viewBox="0 0 340 214" role="img" aria-label="A ball going up slows, stops for an instant and falls faster; the acceleration arrow is the same everywhere" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,204L320,204" stroke-width="1.4"/><circle cx="110" cy="178" r="7" class="uf" fill="currentColor" fill-opacity="0.4" stroke="currentColor" stroke-width="1.2"/><path d="M110,169L110,135" class="u" stroke-width="2"/><path d="M112.6,140.4L110,135L107.4,140.4" class="u" stroke-width="2"/><circle cx="110" cy="112" r="7" class="uf" fill="currentColor" fill-opacity="0.4" stroke="currentColor" stroke-width="1.2"/><path d="M110,103L110,81" class="u" stroke-width="2"/><path d="M112.6,86.4L110,81L107.4,86.4" class="u" stroke-width="2"/><circle cx="110" cy="66" r="7" class="uf" fill="currentColor" fill-opacity="0.4" stroke="currentColor" stroke-width="1.2"/><path d="M110,57L110,47" class="u" stroke-width="2"/><path d="M112.6,52.4L110,47L107.4,52.4" class="u" stroke-width="2"/><circle cx="220" cy="66" r="7" class="uf" fill="currentColor" fill-opacity="0.4" stroke="currentColor" stroke-width="1.2"/><path d="M220,75L220,85" class="u" stroke-width="2"/><path d="M217.4,79.6L220,85L222.6,79.6" class="u" stroke-width="2"/><circle cx="220" cy="112" r="7" class="uf" fill="currentColor" fill-opacity="0.4" stroke="currentColor" stroke-width="1.2"/><path d="M220,121L220,143" class="u" stroke-width="2"/><path d="M217.4,137.6L220,143L222.6,137.6" class="u" stroke-width="2"/><circle cx="220" cy="178" r="7" class="uf" fill="currentColor" fill-opacity="0.4" stroke="currentColor" stroke-width="1.2"/><path d="M220,187L220,200" class="u" stroke-width="2"/><path d="M217.4,194.6L220,200L222.6,194.6" class="u" stroke-width="2"/><circle cx="165" cy="28" r="8" class="uf" fill="currentColor" fill-opacity="0.6" stroke="currentColor" stroke-width="1.2"/><path d="M110,54Q112,30 154,28" stroke-width="1" stroke-dasharray="3 3"/><path d="M176,28Q218,30 220,54" stroke-width="1" stroke-dasharray="3 3"/><text x="165" y="54" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">v = 0</text><path d="M60,120L60,154" stroke-width="2.4" stroke="#E0B400"/><path d="M57.4,148.6L60,154L62.6,148.6" stroke-width="2.4" stroke="#E0B400"/><text x="50" y="142" font-size="13" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">g</text><path d="M165,70L165,104" stroke-width="2.4" stroke="#E0B400"/><path d="M162.4,98.6L165,104L167.6,98.6" stroke-width="2.4" stroke="#E0B400"/><text x="177" y="92" font-size="13" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">g</text><path d="M272,120L272,154" stroke-width="2.4" stroke="#E0B400"/><path d="M269.4,148.6L272,154L274.6,148.6" stroke-width="2.4" stroke="#E0B400"/><text x="284" y="142" font-size="13" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">g</text><text x="110" y="20" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">going up</text><text x="232" y="20" font-size="12" text-anchor="start" fill="currentColor" stroke="none">coming down</text>
</svg>
<figcaption>Velocity shrinks, vanishes and grows the other way. The gold arrow never changes.</figcaption>
</figure>

At the top, v = 0 for one instant. If a were zero too, the velocity would *stay* zero and the ball would hang there for ever. It does not. Gravity acts all the way: **a = g, downwards**, going up, at the top and coming down.

```ng-explain
id: top-signs
prompt: Take the top as origin and downward as positive. Give the signs of x, v and a while the ball rises and while it falls.
lines: 3
answer: x is positive both times (below the top). Rising: v −, a +. Falling: v +, a +.
```

**In one breath:** At the highest point the velocity is zero, the acceleration is still g.

## The bend of the curve

<figure class="fig" id="bends">
<svg viewBox="0 0 340 132" role="img" aria-label="Three position–time curves: bending up, straight, bending down" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,92L104,92" stroke-width="1.2"/><path d="M99.5,94.2L104,92L99.5,89.8" stroke-width="1.2"/><path d="M20,92L20,24" stroke-width="1.2"/><path d="M22.2,28.5L20,24L17.8,28.5" stroke-width="1.2"/><text x="107" y="96" font-size="12" text-anchor="start" font-style="italic" fill="currentColor" stroke="none">t</text><text x="20" y="19" font-size="12" text-anchor="middle" font-style="italic" fill="currentColor" stroke="none">x</text><path d="M20,85.8L22.4,85.7L24.8,85.6L27.2,85.2L29.6,84.8L32,84.2L34.4,83.6L36.8,82.8L39.2,81.8L41.6,80.8L44,79.6L46.4,78.3L48.8,76.9L51.2,75.3L53.6,73.6L56,71.8L58.4,69.9L60.8,67.9L63.2,65.7L65.6,63.4L68,61L70.4,58.5L72.8,55.8L75.2,53L77.6,50.1L80,47.1L82.4,43.9L84.8,40.6L87.2,37.2L89.6,33.7L92,30" class="u" stroke-width="2.4"/><text x="62" y="110" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">a positive</text><text x="62" y="126" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">bends up</text><path d="M130,92L214,92" stroke-width="1.2"/><path d="M209.5,94.2L214,92L209.5,89.8" stroke-width="1.2"/><path d="M130,92L130,24" stroke-width="1.2"/><path d="M132.2,28.5L130,24L127.8,28.5" stroke-width="1.2"/><text x="217" y="96" font-size="12" text-anchor="start" font-style="italic" fill="currentColor" stroke="none">t</text><text x="130" y="19" font-size="12" text-anchor="middle" font-style="italic" fill="currentColor" stroke="none">x</text><path d="M130,85.8L132.4,83.9L134.8,82.1L137.2,80.2L139.6,78.4L142,76.5L144.4,74.6L146.8,72.8L149.2,70.9L151.6,69.1L154,67.2L156.4,65.3L158.8,63.5L161.2,61.6L163.6,59.8L166,57.9L168.4,56L170.8,54.2L173.2,52.3L175.6,50.5L178,48.6L180.4,46.7L182.8,44.9L185.2,43L187.6,41.2L190,39.3L192.4,37.4L194.8,35.6L197.2,33.7L199.6,31.9L202,30" class="u" stroke-width="2.4"/><text x="172" y="110" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">a zero</text><text x="172" y="126" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">straight</text><path d="M240,92L324,92" stroke-width="1.2"/><path d="M319.5,94.2L324,92L319.5,89.8" stroke-width="1.2"/><path d="M240,92L240,24" stroke-width="1.2"/><path d="M242.2,28.5L240,24L237.8,28.5" stroke-width="1.2"/><text x="327" y="96" font-size="12" text-anchor="start" font-style="italic" fill="currentColor" stroke="none">t</text><text x="240" y="19" font-size="12" text-anchor="middle" font-style="italic" fill="currentColor" stroke="none">x</text><path d="M240,85.8L242.4,82.1L244.8,78.6L247.2,75.2L249.6,71.9L252,68.8L254.4,65.7L256.8,62.8L259.2,60L261.6,57.3L264,54.8L266.4,52.4L268.8,50.1L271.2,47.9L273.6,45.9L276,43.9L278.4,42.2L280.8,40.5L283.2,38.9L285.6,37.5L288,36.2L290.4,35L292.8,34L295.2,33L297.6,32.2L300,31.6L302.4,31L304.8,30.6L307.2,30.2L309.6,30.1L312,30" class="u" stroke-width="2.4"/><text x="282" y="110" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">a negative</text><text x="282" y="126" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">bends down</text>
</svg>
<figcaption>Bending up, straight, bending down.</figcaption>
</figure>

On an x–t graph the steepness is v. If the steepness **grows**, a is positive and the curve bends upwards. If it shrinks, a is negative and the curve bends down. For constant acceleration the curve is part of a **[[parabola]]**.

```ng-graph
id: xt-play
title: Make the curve bend
x: t (s) | 0 | 6
y: x (m) | -20 | 40
curve: position | v0*x + 0.5*a*x^2
slider: v0 | start velocity (m s⁻¹) | -10 | 12 | 1 | 2
slider: a | acceleration (m s⁻²) | -5 | 3 | 0.5 | 1
preset: getting faster | v0=2, a=1
preset: stops and returns | v0=12, a=-4
preset: steady | v0=5, a=0
note: With 12 and −4 the curve is flat at t = 3 s: v = 0 there, and the body turns back.
```

```ng-explain
id: bend-check
prompt: An x–t curve falls and bends upwards. What are the signs of v and a? Is the body getting faster or slower?
lines: 2
answer: v is negative (falling), a positive (bends up). Opposite signs: getting slower.
```

**In one breath:** On an x–t graph steepness is velocity, and the bend is acceleration.

## Four velocity–time graphs

<figure class="fig" id="vtfour">
<svg viewBox="0 0 340 250" role="img" aria-label="Four velocity–time graphs: forwards gaining, forwards losing, backwards gaining and turning round" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M26,62L152,62" stroke-width="1.2"/><path d="M147.5,64.2L152,62L147.5,59.8" stroke-width="1.2"/><path d="M26,104L26,18" stroke-width="1.2"/><path d="M28.2,22.5L26,18L23.8,22.5" stroke-width="1.2"/><text x="155" y="66" font-size="12" text-anchor="start" font-style="italic" fill="currentColor" stroke="none">t</text><text x="17" y="26" font-size="12" text-anchor="middle" font-style="italic" fill="currentColor" stroke="none">v</text><path d="M26,52L136,24" class="u" stroke-width="2.4"/><text x="92" y="120" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">(a) forwards, faster</text><path d="M196,62L322,62" stroke-width="1.2"/><path d="M317.5,64.2L322,62L317.5,59.8" stroke-width="1.2"/><path d="M196,104L196,18" stroke-width="1.2"/><path d="M198.2,22.5L196,18L193.8,22.5" stroke-width="1.2"/><text x="325" y="66" font-size="12" text-anchor="start" font-style="italic" fill="currentColor" stroke="none">t</text><text x="187" y="26" font-size="12" text-anchor="middle" font-style="italic" fill="currentColor" stroke="none">v</text><path d="M196,24L306,52" class="u" stroke-width="2.4"/><text x="262" y="120" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">(b) forwards, slower</text><path d="M26,186L152,186" stroke-width="1.2"/><path d="M147.5,188.2L152,186L147.5,183.8" stroke-width="1.2"/><path d="M26,228L26,142" stroke-width="1.2"/><path d="M28.2,146.5L26,142L23.8,146.5" stroke-width="1.2"/><text x="155" y="190" font-size="12" text-anchor="start" font-style="italic" fill="currentColor" stroke="none">t</text><text x="17" y="150" font-size="12" text-anchor="middle" font-style="italic" fill="currentColor" stroke="none">v</text><path d="M26,196L136,224" class="u" stroke-width="2.4"/><text x="92" y="244" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">(c) backwards, faster</text><path d="M196,186L322,186" stroke-width="1.2"/><path d="M317.5,188.2L322,186L317.5,183.8" stroke-width="1.2"/><path d="M196,228L196,142" stroke-width="1.2"/><path d="M198.2,146.5L196,142L193.8,146.5" stroke-width="1.2"/><text x="325" y="190" font-size="12" text-anchor="start" font-style="italic" fill="currentColor" stroke="none">t</text><text x="187" y="150" font-size="12" text-anchor="middle" font-style="italic" fill="currentColor" stroke="none">v</text><path d="M196,154L306,218" class="u" stroke-width="2.4"/><text x="262" y="244" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">(d) stops, turns back</text><circle cx="251" cy="186" r="3.4" fill="currentColor" stroke="none"/><text x="258" y="179" font-size="11" text-anchor="start" fill="currentColor" stroke="none">turns</text>
</svg>
<figcaption>Height is velocity, slope is acceleration. In (d) the body turns back where the line meets the axis.</figcaption>
</figure>

For constant acceleration the v–t graph is a straight line. Read two things apart: **above or below the axis** gives the direction of motion; **rising or falling** gives the sign of a.

In (d), before the crossing v > 0 and a < 0: slower. After it both are negative: faster, backwards. It is a ball thrown up.

```ng-fill
id: vt-fill
title: Signs in the four graphs
cols: Graph | Signs of v and a
row: (a) | [[v +, a +]]
row: (b) | [[v +, a −]]
row: (c) | [[v −, a −]]
row: (d), before and after | [[v + then −, a − throughout]]
```

**In one breath:** Above or below tells the direction; the slope tells the acceleration.

## Graphs that cannot happen

<figure class="fig" id="cannot">
<svg viewBox="0 0 340 250" role="img" aria-label="Four impossible graphs: two places at one time, two velocities at one time, a negative speed and a path length that shrinks" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M30,74L150,74" stroke-width="1.2"/><path d="M145.5,76.2L150,74L145.5,71.8" stroke-width="1.2"/><text x="153" y="78" font-size="12" text-anchor="start" font-style="italic" fill="currentColor" stroke="none">t</text><text x="32" y="18" font-size="12" text-anchor="start" font-style="italic" fill="currentColor" stroke="none">  x</text><path d="M30,74L30,24" stroke-width="1.2"/><path d="M32.2,28.5L30,24L27.8,28.5" stroke-width="1.2"/><path d="M40,68C90,68 130,48 90,44S60,30 134,28" class="u" stroke-width="2.2"/><path d="M92,74L92,24" stroke-width="2" stroke="#E0B400"/><text x="90" y="96" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">three places at once</text><path d="M200,74L320,74" stroke-width="1.2"/><path d="M315.5,76.2L320,74L315.5,71.8" stroke-width="1.2"/><text x="323" y="78" font-size="12" text-anchor="start" font-style="italic" fill="currentColor" stroke="none">t</text><text x="202" y="18" font-size="12" text-anchor="start" font-style="italic" fill="currentColor" stroke="none">  v</text><path d="M200,94L200,24" stroke-width="1.2"/><path d="M202.2,28.5L200,24L197.8,28.5" stroke-width="1.2"/><circle cx="258" cy="58" r="22" class="uf" fill="currentColor" fill-opacity="0" stroke="currentColor" stroke-width="2.2"/><path d="M258,88L258,28" stroke-width="2" stroke="#E0B400"/><text x="260" y="108" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">two velocities at once</text><path d="M30,198L150,198" stroke-width="1.2"/><path d="M145.5,200.2L150,198L145.5,195.8" stroke-width="1.2"/><text x="153" y="202" font-size="12" text-anchor="start" font-style="italic" fill="currentColor" stroke="none">t</text><text x="32" y="142" font-size="12" text-anchor="start" font-style="italic" fill="currentColor" stroke="none">  speed</text><path d="M30,218L30,148" stroke-width="1.2"/><path d="M32.2,152.5L30,148L27.8,152.5" stroke-width="1.2"/><path d="M30,172C60,168 66,212 88,212S114,172 138,170" class="u" stroke-width="2.2"/><path d="M72,205Q88,219 102,202" stroke-width="3" stroke="#E0B400"/><text x="90" y="238" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">speed below zero</text><path d="M200,198L320,198" stroke-width="1.2"/><path d="M315.5,200.2L320,198L315.5,195.8" stroke-width="1.2"/><text x="323" y="202" font-size="12" text-anchor="start" font-style="italic" fill="currentColor" stroke="none">t</text><text x="202" y="142" font-size="12" text-anchor="start" font-style="italic" fill="currentColor" stroke="none">  path length</text><path d="M200,198L200,148" stroke-width="1.2"/><path d="M202.2,152.5L200,148L197.8,152.5" stroke-width="1.2"/><path d="M200,198L256,158L306,188" class="u" stroke-width="2.2"/><path d="M256,158L306,188" stroke-width="3" stroke="#E0B400"/><text x="260" y="238" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">path that shrinks</text>
</svg>
<figcaption>The gold parts are what nature does not allow.</figcaption>
</figure>

Slide a vertical ruler over the graph. One instant, one place: a graph of x or v that meets the ruler **twice** is impossible. Speed is never negative. Path length never shrinks.

Sharp corners in book graphs are a simplification: in a real motion v and a need some short time to change.

```ng-explain
id: closed-loop
prompt: Can the x–t graph of a runner on a straight track be a closed loop? One reason.
lines: 2
answer: No. In a loop, one instant would belong to two positions.
```

**In one breath:** One instant, one place, one velocity; speed not below zero; path never shrinking.

## Area is displacement

<figure class="fig" id="strips">
<svg viewBox="0 0 340 176" role="img" aria-label="The area under a velocity–time curve cut into thin strips, each strip a small displacement" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M36,146L312,146" stroke-width="1.2"/><path d="M307.5,148.2L312,146L307.5,143.8" stroke-width="1.2"/><path d="M36,146L36,26" stroke-width="1.2"/><path d="M38.2,30.5L36,26L33.8,30.5" stroke-width="1.2"/><text x="315" y="150" font-size="12" text-anchor="start" font-style="italic" fill="currentColor" stroke="none">t</text><text x="36" y="21" font-size="12" text-anchor="middle" font-style="italic" fill="currentColor" stroke="none">v</text><path d="M44,146L44,103.4L64,103.4L64,146Z" class="uf" fill="currentColor" fill-opacity="0.12" stroke="currentColor" stroke-width="0.8"/><path d="M64,146L64,86.6L84,86.6L84,146Z" class="uf" fill="currentColor" fill-opacity="0.12" stroke="currentColor" stroke-width="0.8"/><path d="M84,146L84,71.1L104,71.1L104,146Z" class="uf" fill="currentColor" fill-opacity="0.12" stroke="currentColor" stroke-width="0.8"/><path d="M104,146L104,57.7L124,57.7L124,146Z" class="uf" fill="currentColor" fill-opacity="0.12" stroke="currentColor" stroke-width="0.8"/><path d="M124,146L124,47.1L144,47.1L144,146Z" class="uf" fill="currentColor" fill-opacity="0.12" stroke="currentColor" stroke-width="0.8"/><path d="M144,146L144,39.7L164,39.7L164,146Z" fill="#E0B400" fill-opacity="0.45" stroke="currentColor" stroke-width="0.8"/><path d="M164,146L164,35.9L184,35.9L184,146Z" class="uf" fill="currentColor" fill-opacity="0.12" stroke="currentColor" stroke-width="0.8"/><path d="M184,146L184,35.7L204,35.7L204,146Z" class="uf" fill="currentColor" fill-opacity="0.12" stroke="currentColor" stroke-width="0.8"/><path d="M204,146L204,38.9L224,38.9L224,146Z" class="uf" fill="currentColor" fill-opacity="0.12" stroke="currentColor" stroke-width="0.8"/><path d="M224,146L224,45.2L244,45.2L244,146Z" class="uf" fill="currentColor" fill-opacity="0.12" stroke="currentColor" stroke-width="0.8"/><path d="M244,146L244,54L264,54L264,146Z" class="uf" fill="currentColor" fill-opacity="0.12" stroke="currentColor" stroke-width="0.8"/><path d="M264,146L264,64.5L284,64.5L284,146Z" class="uf" fill="currentColor" fill-opacity="0.12" stroke="currentColor" stroke-width="0.8"/><path d="M44,112L52,105.1L60,98.2L68,91.5L76,84.9L84,78.6L92,72.5L100,66.8L108,61.4L116,56.5L124,52L132,48L140,44.5L148,41.6L156,39.2L164,37.3L172,36.1L180,35.4L188,35.4L196,35.8L204,36.9L212,38.4L220,40.5L228,43L236,45.9L244,49.3L252,53L260,57L268,61.2L276,65.6L284,70.2" class="u" stroke-width="2.2"/><text x="154" y="162" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">Δt</text><text x="154" y="102" font-size="13" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">v</text><text x="262" y="30" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">strip = v Δt</text>
</svg>
<figcaption>Each thin strip is v × Δt, a small displacement. All of them together are the area.</figcaption>
</figure>

At a steady 10 m s⁻¹ for 6 s you cover 60 m, and that is a rectangle 10 high and 6 wide. If v changes, cut the time into strips so thin that v hardly changes in each. Every strip is a small rectangle, v Δt.

:::formula Area under a velocity–time graph
Area between t₁ and t₂ = displacement in that time

$$x_2-x_1=\int_{t_1}^{t_2}v\,dt$$
:::

The sign ∫ is a long S for *sum* (an **[[integral]]**). The units agree: m s⁻¹ × s = m.

```ng-video
id: video-area
title: Why distance is area under velocity-time line | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=d-_eqgj5-K8
channel: Khan Academy
note: Then draw a line from 4 to 10 m s⁻¹ over 3 s and find the area as a rectangle and a triangle: 12 + 9 = 21 m.
```

```ng-numerical
id: area-num
title: Area of a trapezium
question: A lift speeds up evenly from {{u}} m s⁻¹ to {{v}} m s⁻¹ in {{t}} s. How far does it go in that time?
var: u | 0 | 3 | 1
var: v | 4 | 9 | 1
var: t | 2 | 6 | 1
answer: (u+v)/2*t
unit: m
dp: 1
tol: 1
step: Rectangle: ${{u}}\times{{t}}={{u*t}}$ m
step: Triangle: $\tfrac12\times{{t}}\times{{v-u}}={{0.5*t*(v-u):1}}$ m
step: Together **{{(u+v)/2*t:1}} m**
```

**In one breath:** Under a velocity–time graph, area is displacement.

## Area below the axis

```ng-figure
id: both
title: Forwards, then further back
svg:
<svg viewBox="0 0 340 192" role="img" aria-label="Velocity falls from 6 to minus 6 metres per second: a triangle above the axis and an equal one below" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M44,90L316,90" stroke-width="1.2"/><path d="M311.5,92.2L316,90L311.5,87.8" stroke-width="1.2"/><path d="M44,166L44,14" stroke-width="1.2"/><path d="M46.2,18.5L44,14L41.8,18.5" stroke-width="1.2"/><text x="320" y="94" font-size="12" text-anchor="start" font-style="italic" fill="currentColor" stroke="none">t</text><text x="42" y="11" font-size="12" text-anchor="middle" font-style="italic" fill="currentColor" stroke="none">v</text><path d="M44,90L44,30L134,90Z" class="uf" fill="currentColor" fill-opacity="0.18" stroke="currentColor" stroke-width="1.2"/><path d="M134,90L269,90L269,180Z" fill="#E0B400" fill-opacity="0.35" stroke="currentColor" stroke-width="1.2"/><path d="M44,30L269,180" class="u" stroke-width="2.4"/><text x="37" y="34" font-size="11.5" text-anchor="end" fill="currentColor" stroke="none">8</text><path d="M40,30L44,30" stroke-width="1"/><text x="104" y="108" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">2 s</text><text x="269" y="83" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">5 s</text><text x="110" y="54" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">+8 m</text><text x="222" y="120" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−18 m</text><text x="276" y="178" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">−12</text>
</svg>
caption: v falls from 8 to −12 m s⁻¹ in 5 s.
part: 62, 72 | Above the axis | ½ × 2 × 8 = +8 m, forwards.
part: 252, 142 | Below the axis | ½ × 3 × 12 = 18 m, backwards.
part: 134, 90 | The turn | v = 0 at 2 s: here the body turns back.
```

Areas below the axis count as **negative** displacement.

- Displacement: +8 − 18 = **−10 m**
- Path length: 8 + 18 = **26 m**

:::tip Distance after a turn
$x=v_0t+\tfrac12at^2$ gives **displacement**. If v changes sign on the way, find the turning time first, then add the sizes of the two parts.
:::

```ng-explain
id: turn-check
prompt: v = 6 − 2t (m s⁻¹). Find the displacement and the path length from 0 to 5 s.
lines: 3
answer: Turn at 3 s. +9 m, then −4 m. Displacement 5 m, path length 13 m.
```

**In one breath:** Add the areas with their signs for displacement, without signs for path length.

## Up and down the stairs

<figure class="fig" id="stairs">
<svg viewBox="0 0 340 208" role="img" aria-label="A staircase: position, velocity, acceleration. Slope takes you down a step, area takes you up" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M14,30L114,30L114,200L14,200Z" class="uf" fill="currentColor" fill-opacity="0.08" stroke="currentColor" stroke-width="1.2"/><text x="64" y="56" font-size="20" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">x</text><text x="64" y="72" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">position</text><path d="M122,84L222,84L222,200L122,200Z" class="uf" fill="currentColor" fill-opacity="0.15000000000000002" stroke="currentColor" stroke-width="1.2"/><text x="172" y="110" font-size="20" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">v</text><text x="172" y="126" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">velocity</text><path d="M230,138L330,138L330,200L230,200Z" class="uf" fill="currentColor" fill-opacity="0.22000000000000003" stroke="currentColor" stroke-width="1.2"/><text x="280" y="164" font-size="20" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">a</text><text x="280" y="180" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">acceleration</text><path d="M100,24Q134,20 140,60" stroke-width="2.4" stroke="#E0B400"/><path d="M140,58L140,66" stroke-width="2.4" stroke="#E0B400"/><path d="M137.4,60.6L140,66L142.6,60.6" stroke-width="2.4" stroke="#E0B400"/><text x="146" y="34" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">slope</text><path d="M208,78Q242,74 248,114" stroke-width="2.4" stroke="#E0B400"/><path d="M248,112L248,120" stroke-width="2.4" stroke="#E0B400"/><path d="M245.4,114.6L248,120L250.6,114.6" stroke-width="2.4" stroke="#E0B400"/><text x="254" y="88" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">slope</text><path d="M252,168L202,168" stroke-width="2" stroke-dasharray="5 3"/><path d="M207.4,165.4L202,168L207.4,170.6" stroke-width="2"/><text x="176" y="172" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">area</text><path d="M144,186L92,186" stroke-width="2" stroke-dasharray="5 3"/><path d="M97.4,183.4L92,186L97.4,188.6" stroke-width="2"/><text x="66" y="190" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">area</text>
</svg>
<figcaption>Slope leads down one step, area leads up one step.</figcaption>
</figure>

This is the whole chapter in one drawing. From x to v to a: take the **slope**. From a to v to x: take the **area**. So the area under an **a–t** graph must be the *change of velocity*.

Going up needs one more fact, the starting value. The area tells how much was added, not what was there before.

```ng-mnemonic
id: stairs-trick
title: Slope or area?
trick: **S**lide **D**own by **S**lope, **A**scend by **A**rea
meaning: Down the stairs x → v → a: slope. Up the stairs a → v → x: area.
prompt: You have an a–t graph and want the change of velocity. Slope or area?
```

```ng-numerical
id: at-area
title: One step up
question: A car has a velocity of {{u}} m s⁻¹. Its acceleration is {{a}} m s⁻² for {{t}} s. What is the velocity at the end?
var: u | 2 | 10 | 1
var: a | 0.5 | 3 | 0.5
var: t | 2 | 8 | 1
answer: u+a*t
unit: m s⁻¹
dp: 1
tol: 1
step: Area under a–t: ${{a}}\times{{t}}={{a*t:1}}$ m s⁻¹
step: Add the start: ${{u}}+{{a*t:1}}=$ **{{u+a*t:1}} m s⁻¹**
```

**In one breath:** Slope goes x to v to a; area comes back up.

## Three equations from one graph

Let a be **constant**. The velocity starts at $v_0$, and after time t it is v.

```ng-figure
id: vtline
title: One line, two equations
svg:
<svg viewBox="0 0 340 206" role="img" aria-label="Velocity–time line from v0 to v: a rectangle under a triangle" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M56,170L56,114L256,114L256,170Z" class="uf" fill="currentColor" fill-opacity="0.13" stroke="currentColor" stroke-width="1.2"/><path d="M56,114L256,114L256,34Z" fill="#E0B400" fill-opacity="0.35" stroke="currentColor" stroke-width="1.2"/><path d="M56,170L318,170" stroke-width="1.2"/><path d="M313.5,172.2L318,170L313.5,167.8" stroke-width="1.2"/><path d="M56,170L56,14" stroke-width="1.2"/><path d="M58.2,18.5L56,14L53.8,18.5" stroke-width="1.2"/><text x="321" y="174" font-size="12" text-anchor="start" font-style="italic" fill="currentColor" stroke="none">t</text><text x="56" y="9" font-size="12" text-anchor="middle" font-style="italic" fill="currentColor" stroke="none">v</text><path d="M56,114L256,34" class="u" stroke-width="2.6"/><text x="47" y="118" font-size="13" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">v₀</text><text x="47" y="38" font-size="13" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">v</text><path d="M56,34L256,34" stroke-width="0.8" stroke-dasharray="3 4"/><text x="256" y="187" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">t</text><text x="48" y="184" font-size="12" text-anchor="end" fill="currentColor" stroke="none">0</text><text x="156" y="148" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">v₀ t</text><text x="192" y="105" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">½ a t²</text><text x="264" y="78" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">at</text><text x="42" y="200" font-size="1" text-anchor="middle" fill="currentColor" stroke="none"></text><text x="64" y="129" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">A</text><text x="266" y="28" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">B</text><text x="266" y="118" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">C</text><text x="266" y="164" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">D</text>
</svg>
caption: Slope of AB = a. Area under AB = displacement x.
part: 95, 144 | Rectangle | What $v_0$ alone would cover: $v_0t$.
part: 236, 84 | Triangle | Base t, height at: area $\tfrac12at^2$.
part: 120, 88 | The line AB | Its slope is the acceleration.
```

**Slope** gives the first. **Area** gives the second. Removing t gives the third.

:::formula Equations of uniformly accelerated motion
$$v=v_0+at$$

$$x=v_0t+\tfrac12at^2$$

$$v^2=v_0^2+2ax$$

Only for constant a. Here x is the displacement; with a start at $x_0$, write $x-x_0$.
:::

```ng-derive
id: derive-graph
title: The three equations from a v–t graph
prompt: Draw the velocity–time graph for constant acceleration. From it derive $v=v_0+at$, $x=v_0t+\tfrac12at^2$ and $v^2=v_0^2+2ax$.
time: 9
check: Graph drawn, axes and points labelled | 1
check: Slope $a=\dfrac{v-v_0}{t}$, so $v=v_0+at$ | 1
check: Area = rectangle + triangle $=v_0t+\tfrac12(v-v_0)t$ | 1
check: $v-v_0=at$ put in: $x=v_0t+\tfrac12at^2$ | 1
check: $x=\dfrac{v+v_0}{2}\times\dfrac{v-v_0}{a}$, so $v^2=v_0^2+2ax$ | 1
```

**In one breath:** Slope gives v = v₀ + at, area gives x, and removing t gives v².

## The middle velocity

The area is also a **[[trapezium]]**: mean height × width.

:::formula Mean velocity, constant acceleration only
$$x=\frac{v_0+v}{2}\,t$$
:::

So for constant a, the average velocity is the plain mean of first and last. It is also the velocity at the **middle of the time**, since the line is straight. In the middle of the *distance* the body is already faster:

$$v_{mid}=\sqrt{\frac{v_0^2+v^2}{2}}$$

```ng-numerical
id: mean-vel
title: Without knowing a
question: A train slows evenly from {{v}} m s⁻¹ to rest in {{t}} s. How far does it go?
var: v | 10 | 30 | 2
var: t | 10 | 40 | 5
answer: v/2*t
unit: m
dp: 0
tol: 1
step: Mean velocity: $\dfrac{ {{v}}+0 }{2}={{v/2}}$ m s⁻¹
step: $x={{v/2}}\times{{t}}=$ **{{v/2*t}} m**
```

**In one breath:** With constant acceleration, x is the mean of the two velocities times the time.

## The same three by calculus

[[Integration|integration]] adds up the thin strips without a drawing.

```ng-derive
id: derive-calculus
title: Equations of motion by calculus
prompt: Starting from $a=\dfrac{dv}{dt}$ with a constant, derive the three equations of motion.
time: 8
check: $dv=a\,dt$, integrated from $v_0$ to v and 0 to t: $v-v_0=at$ | 1
check: $dx=v\,dt=(v_0+at)\,dt$ | 1
check: Integrated: $x-x_0=v_0t+\tfrac12at^2$ | 1
check: $a=\dfrac{dv}{dt}=\dfrac{dv}{dx}\dfrac{dx}{dt}=v\dfrac{dv}{dx}$ | 1
check: $v\,dv=a\,dx$ integrated: $v^2-v_0^2=2a(x-x_0)$ | 1
```

Its gain: $a=\dfrac{dv}{dt}$ and $a=v\dfrac{dv}{dx}$ are **always** true, even when a changes. The three equations are not.

```ng-explain
id: calculus-check
prompt: The velocity of a body at position x is given by v² = 9x (SI units). Use v² = v₀² + 2ax to find its acceleration.
lines: 2
answer: Compare: v₀ = 0 and 2a = 9, so a = 4.5 m s⁻², constant.
```

**In one breath:** Integrate a for v, integrate v for x; use a = v dv/dx when time is not wanted.

## Which equation?

Five quantities: $v_0$, v, a, t, x. Every equation leaves out one. Ask what is **neither given nor wanted**.

```ng-fill
id: which-eq
title: What is missing?
cols: Not in the problem | Use
row: x | [[v = v₀ + at]]
row: v | [[x = v₀t + ½at²]]
row: t | [[v² = v₀² + 2ax]]
row: a | [[x = ½(v₀ + v)t]]
```

:::skeleton A head and a helmet
**Given:** a head falls from 1.6 m on hard ground; $g=9.8$ m s⁻². It stops in 5 mm without a helmet, in 25 mm with one.

**Falling:** $v^2=2\times9.8\times1.6$

$v^2=31.4$, so $v=5.6$ m s⁻¹

**Stopping:** $0=v^2+2ax$, $|a|=\dfrac{v^2}{2x}$

Without: $\dfrac{31.4}{0.010}=3140$ m s⁻²

With: $\dfrac{31.4}{0.050}=630$ m s⁻²

$$\boxed{320\,g\ \text{and}\ 64\,g}$$
:::

Five times the stopping distance, one fifth of the acceleration. Foam, airbags and bent knees all work by this one line.

```ng-numerical
id: no-time
title: No time given
question: An aircraft starts from rest and leaves the ground at {{v}} m s⁻¹ after {{x}} m of runway. What was its constant acceleration?
var: v | 50 | 80 | 5
var: x | 800 | 2000 | 100
answer: v*v/(2*x)
unit: m s⁻²
dp: 2
tol: 2
step: t is missing: $v^2=v_0^2+2ax$
step: $a=\dfrac{ {{v}}^2 }{ 2\times{{x}} }=$ **{{v*v/(2*x):2}} m s⁻²**
```

**In one breath:** Find the quantity nobody mentions, and take the equation without it.

## Falling freely

<figure class="fig" id="fallgraphs">
<svg viewBox="0 0 340 150" role="img" aria-label="Free fall, upward positive: acceleration constant and negative, velocity a falling line, position a curve bending down" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M24,34L112,34" stroke-width="1.2"/><path d="M107.5,36.2L112,34L107.5,31.8" stroke-width="1.2"/><path d="M24,120L24,16" stroke-width="1.2"/><path d="M26.2,20.5L24,16L21.8,20.5" stroke-width="1.2"/><text x="108" y="26" font-size="12" text-anchor="middle" font-style="italic" fill="currentColor" stroke="none">t</text><text x="14" y="26" font-size="13" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">a</text><path d="M24,68.2L26.5,68.2L28.9,68.2L31.4,68.2L33.9,68.2L36.3,68.2L38.8,68.2L41.3,68.2L43.7,68.2L46.2,68.2L48.7,68.2L51.1,68.2L53.6,68.2L56.1,68.2L58.5,68.2L61,68.2L63.5,68.2L65.9,68.2L68.4,68.2L70.9,68.2L73.3,68.2L75.8,68.2L78.3,68.2L80.7,68.2L83.2,68.2L85.7,68.2L88.1,68.2L90.6,68.2L93.1,68.2L95.5,68.2L98,68.2" class="u" stroke-width="2.4"/><text x="66" y="140" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">constant</text><path d="M134,34L222,34" stroke-width="1.2"/><path d="M217.5,36.2L222,34L217.5,31.8" stroke-width="1.2"/><path d="M134,120L134,16" stroke-width="1.2"/><path d="M136.2,20.5L134,16L131.8,20.5" stroke-width="1.2"/><text x="218" y="26" font-size="12" text-anchor="middle" font-style="italic" fill="currentColor" stroke="none">t</text><text x="124" y="26" font-size="13" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">v</text><path d="M134,34L136.5,36.5L138.9,39.1L141.4,41.6L143.9,44.1L146.3,46.7L148.8,49.2L151.3,51.7L153.7,54.3L156.2,56.8L158.7,59.3L161.1,61.9L163.6,64.4L166.1,66.9L168.5,69.5L171,72L173.5,74.5L175.9,77.1L178.4,79.6L180.9,82.1L183.3,84.7L185.8,87.2L188.3,89.7L190.7,92.3L193.2,94.8L195.7,97.3L198.1,99.9L200.6,102.4L203.1,104.9L205.5,107.5L208,110" class="u" stroke-width="2.4"/><text x="176" y="140" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">straight line</text><path d="M244,34L332,34" stroke-width="1.2"/><path d="M327.5,36.2L332,34L327.5,31.8" stroke-width="1.2"/><path d="M244,120L244,16" stroke-width="1.2"/><path d="M246.2,20.5L244,16L241.8,20.5" stroke-width="1.2"/><text x="328" y="26" font-size="12" text-anchor="middle" font-style="italic" fill="currentColor" stroke="none">t</text><text x="234" y="26" font-size="13" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">y</text><path d="M244,34L246.5,34.1L248.9,34.3L251.4,34.8L253.9,35.4L256.3,36.1L258.8,37L261.3,38.1L263.7,39.4L266.2,40.8L268.7,42.4L271.1,44.2L273.6,46.2L276.1,48.3L278.5,50.6L281,53L283.5,55.6L285.9,58.4L288.4,61.4L290.9,64.5L293.3,67.8L295.8,71.2L298.3,74.9L300.7,78.7L303.2,82.6L305.7,86.8L308.1,91.1L310.6,95.6L313.1,100.2L315.5,105L318,110" class="u" stroke-width="2.4"/><text x="286" y="140" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">parabola</text><text x="66" y="86" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−g</text>
</svg>
<figcaption>Upward positive, released from rest at y = 0.</figcaption>
</figure>

Near the ground, without air, every body falls with the same constant acceleration g = 9.8 m s⁻². This is **[[free fall|free-fall]]**. With upward positive, a = −g:

$$\begin{aligned}v&=-gt\\y&=-\tfrac12gt^2\\v^2&=-2gy\end{aligned}$$

A feather falls slowly only because of [[air resistance|air-resistance]].

```ng-video
id: video-moon
title: Apollo 15 Proves Galileo Correct
youtube: https://www.youtube.com/watch?v=ZVfhztmK9zI
channel: NASA Video
note: A hammer and a feather on the airless Moon, g = 1.6 m s⁻². Work out the time for a fall of 1.6 m: about 1.4 s.
```

```ng-numerical
id: well
title: How deep is the well?
question: A stone dropped into a dry well hits the bottom after {{t}} s. How deep is it? (g = 9.8 m s⁻²)
var: t | 1.5 | 3.5 | 0.1
answer: 4.9*t*t
unit: m
dp: 1
tol: 2
step: From rest: depth $=\tfrac12gt^2$
step: $=4.9\times{{t}}^2=$ **{{4.9*t*t:1}} m**
```

**In one breath:** Free fall is uniform acceleration g, the same for a hammer and a feather.

## Galileo’s odd numbers

<figure class="fig" id="odd">
<svg viewBox="0 0 340 244" role="img" aria-label="A falling ball photographed at equal times: gaps of 1, 3, 5 and 7 units" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M120,8L120,218" stroke-width="1" stroke-dasharray="2 4"/><circle cx="120" cy="12" r="6.5" class="uf" fill="currentColor" fill-opacity="0.45" stroke="currentColor" stroke-width="1.2"/><text x="104" y="16" font-size="12" text-anchor="end" fill="currentColor" stroke="none">0</text><path d="M132,12L196,12" stroke-width="0.8" stroke-dasharray="2 3"/><text x="300" y="16" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">0</text><circle cx="120" cy="24.6" r="6.5" class="uf" fill="currentColor" fill-opacity="0.45" stroke="currentColor" stroke-width="1.2"/><text x="104" y="28.6" font-size="12" text-anchor="end" fill="currentColor" stroke="none">1τ</text><path d="M132,24.6L196,24.6" stroke-width="0.8" stroke-dasharray="2 3"/><text x="300" y="28.6" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">1</text><path d="M160,13L160,23.6" stroke-width="2.6" stroke="#E0B400"/><path d="M157.4,18.2L160,23.6L162.6,18.2" stroke-width="2.6" stroke="#E0B400"/><text x="174" y="22.3" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">1</text><circle cx="120" cy="62.4" r="6.5" class="uf" fill="currentColor" fill-opacity="0.45" stroke="currentColor" stroke-width="1.2"/><text x="104" y="66.4" font-size="12" text-anchor="end" fill="currentColor" stroke="none">2τ</text><path d="M132,62.4L196,62.4" stroke-width="0.8" stroke-dasharray="2 3"/><text x="300" y="66.4" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">4</text><path d="M160,25.6L160,61.4" stroke-width="2.6" stroke="#E0B400"/><path d="M157.4,56L160,61.4L162.6,56" stroke-width="2.6" stroke="#E0B400"/><text x="174" y="47.5" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">3</text><circle cx="120" cy="125.4" r="6.5" class="uf" fill="currentColor" fill-opacity="0.45" stroke="currentColor" stroke-width="1.2"/><text x="104" y="129.4" font-size="12" text-anchor="end" fill="currentColor" stroke="none">3τ</text><path d="M132,125.4L196,125.4" stroke-width="0.8" stroke-dasharray="2 3"/><text x="300" y="129.4" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">9</text><path d="M160,63.4L160,124.4" stroke-width="2.6" stroke="#E0B400"/><path d="M157.4,119L160,124.4L162.6,119" stroke-width="2.6" stroke="#E0B400"/><text x="174" y="97.9" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">5</text><circle cx="120" cy="213.6" r="6.5" class="uf" fill="currentColor" fill-opacity="0.45" stroke="currentColor" stroke-width="1.2"/><text x="104" y="217.6" font-size="12" text-anchor="end" fill="currentColor" stroke="none">4τ</text><path d="M132,213.6L196,213.6" stroke-width="0.8" stroke-dasharray="2 3"/><text x="300" y="217.6" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">16</text><path d="M160,126.4L160,212.6" stroke-width="2.6" stroke="#E0B400"/><path d="M157.4,207.2L160,212.6L162.6,207.2" stroke-width="2.6" stroke="#E0B400"/><text x="174" y="173.5" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">7</text><text x="100" y="238" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">time</text><text x="300" y="238" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">total</text><text x="182" y="238" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">in this step</text>
</svg>
<figcaption>Equal times, unequal gaps: 1, 3, 5, 7.</figcaption>
</figure>

Total fall grows as the squares: 1, 4, 9, 16. The fall **within** each equal interval is the difference of neighbouring squares:

$$n^2-(n-1)^2=2n-1$$

That is 1, 3, 5, 7: the odd numbers.

:::formula Distance in the nth second
$$x_n=v_0+\tfrac{a}{2}(2n-1)$$
:::

```ng-derive
id: derive-odd
title: Prove the law of odd numbers
prompt: A body falls from rest. Show that the distances covered in successive equal intervals τ are as 1 : 3 : 5 : 7.
time: 5
check: After n intervals the total fall is $\tfrac12g(n\tau)^2$ | 1
check: In the nth interval: $\tfrac12g\tau^2[n^2-(n-1)^2]$ | 1
check: $=\tfrac12g\tau^2(2n-1)$, so for n = 1, 2, 3, 4 the ratio is 1 : 3 : 5 : 7 | 1
```

```ng-explain
id: odd-check
prompt: A stone falls 5 m in the first second. How far does it fall in the fourth second, and in all four?
lines: 2
answer: In the fourth: 7 × 5 = 35 m. In all: 16 × 5 = 80 m.
```

**In one breath:** From rest, equal times give 1 : 3 : 5 : 7, and the totals give squares.

## Thrown up from a roof

<figure class="fig" id="tower">
<svg viewBox="0 0 340 226" role="img" aria-label="A ball thrown up from a roof 40 metres high rises 5 metres and then falls to the ground" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M14,208L320,208" stroke-width="1.6"/><rect x="40" y="52" width="60" height="156" rx="0" class="uf" fill="currentColor" fill-opacity="0.12" stroke="currentColor" stroke-width="1.2"/><rect x="48" y="64" width="9" height="11" rx="0" class="uf" fill="currentColor" fill-opacity="0.25" stroke="currentColor" stroke-width="0.7"/><rect x="65" y="64" width="9" height="11" rx="0" class="uf" fill="currentColor" fill-opacity="0.25" stroke="currentColor" stroke-width="0.7"/><rect x="82" y="64" width="9" height="11" rx="0" class="uf" fill="currentColor" fill-opacity="0.25" stroke="currentColor" stroke-width="0.7"/><rect x="48" y="87" width="9" height="11" rx="0" class="uf" fill="currentColor" fill-opacity="0.25" stroke="currentColor" stroke-width="0.7"/><rect x="65" y="87" width="9" height="11" rx="0" class="uf" fill="currentColor" fill-opacity="0.25" stroke="currentColor" stroke-width="0.7"/><rect x="82" y="87" width="9" height="11" rx="0" class="uf" fill="currentColor" fill-opacity="0.25" stroke="currentColor" stroke-width="0.7"/><rect x="48" y="110" width="9" height="11" rx="0" class="uf" fill="currentColor" fill-opacity="0.25" stroke="currentColor" stroke-width="0.7"/><rect x="65" y="110" width="9" height="11" rx="0" class="uf" fill="currentColor" fill-opacity="0.25" stroke="currentColor" stroke-width="0.7"/><rect x="82" y="110" width="9" height="11" rx="0" class="uf" fill="currentColor" fill-opacity="0.25" stroke="currentColor" stroke-width="0.7"/><rect x="48" y="133" width="9" height="11" rx="0" class="uf" fill="currentColor" fill-opacity="0.25" stroke="currentColor" stroke-width="0.7"/><rect x="65" y="133" width="9" height="11" rx="0" class="uf" fill="currentColor" fill-opacity="0.25" stroke="currentColor" stroke-width="0.7"/><rect x="82" y="133" width="9" height="11" rx="0" class="uf" fill="currentColor" fill-opacity="0.25" stroke="currentColor" stroke-width="0.7"/><rect x="48" y="156" width="9" height="11" rx="0" class="uf" fill="currentColor" fill-opacity="0.25" stroke="currentColor" stroke-width="0.7"/><rect x="65" y="156" width="9" height="11" rx="0" class="uf" fill="currentColor" fill-opacity="0.25" stroke="currentColor" stroke-width="0.7"/><rect x="82" y="156" width="9" height="11" rx="0" class="uf" fill="currentColor" fill-opacity="0.25" stroke="currentColor" stroke-width="0.7"/><rect x="48" y="179" width="9" height="11" rx="0" class="uf" fill="currentColor" fill-opacity="0.25" stroke="currentColor" stroke-width="0.7"/><rect x="65" y="179" width="9" height="11" rx="0" class="uf" fill="currentColor" fill-opacity="0.25" stroke="currentColor" stroke-width="0.7"/><rect x="82" y="179" width="9" height="11" rx="0" class="uf" fill="currentColor" fill-opacity="0.25" stroke="currentColor" stroke-width="0.7"/><path d="M118,52.0V32.5" stroke-width="1.4" stroke-dasharray="4 3"/><path d="M134,32.5L134,200" stroke-width="1.4" stroke-dasharray="4 3"/><path d="M131.4,194.6L134,200L136.6,194.6" stroke-width="1.4"/><circle cx="118" cy="52" r="6" class="uf" fill="currentColor" fill-opacity="0.45" stroke="currentColor" stroke-width="1.2"/><circle cx="126" cy="32.5" r="6" class="uf" fill="currentColor" fill-opacity="0.1" stroke="currentColor" stroke-width="1.2"/><path d="M118,52L118,52.1" stroke-width="0.1"/><path d="M115.4,46.7L118,52.1L120.6,46.7" stroke-width="0.1"/><path d="M290,208L290,20" stroke-width="1.2"/><path d="M292.6,25.4L290,20L287.4,25.4" stroke-width="1.2"/><text x="280" y="18" font-size="13" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">y</text><path d="M286,208L290,208" stroke-width="0.8" stroke-dasharray="2 4"/><text x="298" y="222" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">0 m</text><path d="M150,52L290,52" stroke-width="0.8" stroke-dasharray="2 4"/><text x="298" y="60" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">40 m</text><path d="M150,32.5L290,32.5" stroke-width="0.8" stroke-dasharray="2 4"/><text x="298" y="32.5" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">45 m</text><text x="150" y="70" font-size="12" text-anchor="start" fill="currentColor" stroke="none">thrown up at 10 m/s</text><path d="M168,96L168,130" stroke-width="2.4" stroke="#E0B400"/><path d="M165.4,124.6L168,130L170.6,124.6" stroke-width="2.4" stroke="#E0B400"/><text x="180" y="118" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">a = −10 m s⁻²</text><text x="160" y="202" font-size="12" text-anchor="start" fill="currentColor" stroke="none">hits at t = ?</text>
</svg>
<figcaption>One equation covers the way up and the way down.</figcaption>
</figure>

:::skeleton When does it land?
**Given:** thrown up at 10 m s⁻¹ from 40 m; g = 10 m s⁻²

**Axis:** origin on the ground, upward positive, so $y_0=40$, $v_0=+10$, $a=-10$

**On the ground** $y=0$:

$0=40+10t-5t^2$

$t^2-2t-8=0$, so $t=4$ or $-2$

$$\boxed{t=4\ \text{s}}$$
:::

The long way agrees: 1 s up to 45 m, then 3 s down.

:::tip Do not change signs half way
Upward positive means a = −g for the **whole** flight. Never switch to +g for the way down.
:::

```ng-numerical
id: roof
title: How high, how long
question: A ball is thrown straight up at {{v}} m s⁻¹ and caught at the same height. How long is it in the air? (g = 9.8 m s⁻²)
var: v | 9.8 | 29.4 | 2.45
answer: 2*v/9.8
unit: s
dp: 2
tol: 2
step: Back at the start: $0=v_0t-\tfrac12gt^2$
step: $t=\dfrac{2v_0}{g}=\dfrac{ 2\times{{v}} }{9.8}=$ **{{2*v/9.8:2}} s**
step: Greatest height: $\dfrac{v_0^2}{2g}={{v*v/19.6:1}}$ m
```

**In one breath:** Fix one axis, put in signs once, and let one equation do the whole flight.

## Stopping a car

<figure class="fig" id="stop">
<svg viewBox="0 0 340 150" role="img" aria-label="Stopping distance at 10, 20 and 30 metres per second: reaction part grows evenly, braking part grows with the square" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="50" y="20" width="19.6" height="20" rx="0" class="uf" fill="currentColor" fill-opacity="0.18" stroke="currentColor" stroke-width="1.2"/><rect x="69.6" y="20" width="20.4" height="20" rx="0" fill="#E0B400" fill-opacity="0.8" stroke="currentColor" stroke-width="1.2"/><text x="44" y="35" font-size="13" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">10</text><text x="94" y="35" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">16 m</text><rect x="50" y="60" width="39.2" height="20" rx="0" class="uf" fill="currentColor" fill-opacity="0.18" stroke="currentColor" stroke-width="1.2"/><rect x="89.2" y="60" width="81.7" height="20" rx="0" fill="#E0B400" fill-opacity="0.8" stroke="currentColor" stroke-width="1.2"/><text x="44" y="75" font-size="13" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">20</text><text x="174.9" y="75" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">49 m</text><rect x="50" y="100" width="58.8" height="20" rx="0" class="uf" fill="currentColor" fill-opacity="0.18" stroke="currentColor" stroke-width="1.2"/><rect x="108.8" y="100" width="183.8" height="20" rx="0" fill="#E0B400" fill-opacity="0.8" stroke="currentColor" stroke-width="1.2"/><text x="44" y="115" font-size="13" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">30</text><text x="296.6" y="115" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">99 m</text><text x="24" y="12" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">m s⁻¹</text><rect x="60" y="130" width="12" height="9" rx="0" class="uf" fill="currentColor" fill-opacity="0.18" stroke="currentColor" stroke-width="0.8"/><text x="76" y="138" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">reaction, 0.8 s</text><rect x="186" y="130" width="12" height="9" rx="0" fill="#E0B400" fill-opacity="0.8" stroke="currentColor" stroke-width="0.8"/><text x="202" y="138" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">braking, 6 m s⁻²</text>
</svg>
<figcaption>Twice the speed: twice the reaction part, four times the braking part.</figcaption>
</figure>

With the brakes on, $0=v_0^2-2bd$, where b is the size of the retardation:

:::formula Braking distance
$$d=\frac{v_0^2}{2b}$$
:::

It grows with the **square** of the speed. Before that, the car runs on for $v_0t_r$ while the driver reacts. The sum is the **[[stopping distance|stopping-distance]]**.

```ng-numerical
id: brake
title: Brakes on
question: A car at {{k}} km/h brakes at 6 m s⁻². What is its braking distance?
var: k | 36 | 108 | 9
let: v = k/3.6
answer: v*v/12
unit: m
dp: 1
tol: 2
step: $v_0={{k}}\div3.6={{v:1}}$ m s⁻¹
step: $d=\dfrac{ {{v:1}}^2 }{12}=$ **{{v*v/12:1}} m**
```

```ng-graph
id: brake-graph
title: Two cars, the same brakes
x: distance (m) | 0 | 90
y: speed (km/h) | 0 | 130
curve: slower car | 3.6*sqrt(max(0,(u/3.6)^2-2*b*x))
curve: faster car | 3.6*sqrt(max(0,(w/3.6)^2-2*b*x))
slider: u | slower car (km/h) | 30 | 90 | 5 | 70
slider: w | faster car (km/h) | 40 | 120 | 5 | 100
slider: b | braking (m s⁻²) | 2 | 9 | 0.5 | 6
preset: dry road | b=6
preset: wet road | b=3
note: Speed is lost mostly at the end. Where the 70 km/h car stops, the other still does 71 km/h.
```

**In one breath:** Braking distance goes as the square of the speed.

## Catch the ruler

<figure class="fig" id="ruler">
<svg viewBox="0 0 340 184" role="img" aria-label="A ruler hangs between finger and thumb, falls a distance d and is caught" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="81" y="16" width="18" height="100" rx="2" class="uf" fill="currentColor" fill-opacity="0.12" stroke="currentColor" stroke-width="1.2"/><path d="M81,22L91,22" stroke-width="0.8"/><path d="M81,32L87,32" stroke-width="0.8"/><path d="M81,42L87,42" stroke-width="0.8"/><path d="M81,52L87,52" stroke-width="0.8"/><path d="M81,62L87,62" stroke-width="0.8"/><path d="M81,72L91,72" stroke-width="0.8"/><path d="M81,82L87,82" stroke-width="0.8"/><path d="M81,92L87,92" stroke-width="0.8"/><path d="M81,102L87,102" stroke-width="0.8"/><path d="M81,112L87,112" stroke-width="0.8"/><path d="M44,126Q68,112 79,117" stroke-width="3.4"/><path d="M136,126Q112,112 101,117" stroke-width="3.4"/><text x="90" y="150" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">let go</text><rect x="227" y="62" width="18" height="100" rx="2" class="uf" fill="currentColor" fill-opacity="0.12" stroke="currentColor" stroke-width="1.2"/><path d="M227,68L237,68" stroke-width="0.8"/><path d="M227,78L233,78" stroke-width="0.8"/><path d="M227,88L233,88" stroke-width="0.8"/><path d="M227,98L233,98" stroke-width="0.8"/><path d="M227,108L233,108" stroke-width="0.8"/><path d="M227,118L237,118" stroke-width="0.8"/><path d="M227,128L233,128" stroke-width="0.8"/><path d="M227,138L233,138" stroke-width="0.8"/><path d="M227,148L233,148" stroke-width="0.8"/><path d="M227,158L233,158" stroke-width="0.8"/><path d="M190,126Q214,112 225,117" stroke-width="3.4"/><path d="M282,126Q258,112 247,117" stroke-width="3.4"/><text x="236" y="178" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">caught</text><path d="M100,116L212,116" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M212,162L227,162" stroke-width="0.8"/><path d="M206,118L206,160" stroke-width="2.6" stroke="#E0B400"/><path d="M203.4,154.6L206,160L208.6,154.6" stroke-width="2.6" stroke="#E0B400"/><text x="194" y="146" font-size="14" text-anchor="end" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">d</text><path d="M202,162L227,162" stroke-width="0.8"/>
</svg>
<figcaption>The distance d tells the time the hand needed.</figcaption>
</figure>

Between seeing and moving lies the **[[reaction time|reaction-time]]**: eye, nerve, brain, nerve, muscle. A ruler measures it. Your friend lets go without warning; it falls freely until you close your fingers.

$$t_r=\sqrt{\frac{2d}{g}}$$

A catch at 19.6 cm means $t_r=0.20$ s, a usual value. Tiredness, alcohol and a phone make it longer.

Now the banknote. It is 12.3 cm long, so from its middle only 6.2 cm can pass your fingers. That takes **0.11 s**. Your hand needs 0.2 s.

```ng-numerical
id: ruler-num
title: Your reaction time
question: You catch the falling ruler after {{d}} cm. What was your reaction time? (g = 9.8 m s⁻²)
var: d | 10 | 30 | 1
answer: sqrt(2*d/100/9.8)
unit: s
dp: 3
tol: 2
step: $d=\tfrac12gt_r^2$, with $d={{d/100}}$ m
step: $t_r=$ **{{sqrt(2*d/100/9.8):3}} s**
```

**In one breath:** The falling distance is a clock: t = √(2d/g).

## A ball that bounces

<figure class="fig" id="bounce">
<svg viewBox="0 0 340 186" role="img" aria-label="Speed–time graph of a bouncing ball: straight lines rising to 20, falling from 16, rising to 16, falling from 12.8" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M40,152L320,152" stroke-width="1.2"/><path d="M315.5,154.2L320,152L315.5,149.8" stroke-width="1.2"/><path d="M40,152L40,16" stroke-width="1.2"/><path d="M42.2,20.5L40,16L37.8,20.5" stroke-width="1.2"/><text x="323" y="156" font-size="12" text-anchor="start" font-style="italic" fill="currentColor" stroke="none">t</text><text x="40" y="11" font-size="12" text-anchor="middle" font-style="italic" fill="currentColor" stroke="none">speed</text><path d="M40,152L102,32" class="u" stroke-width="2.4"/><path d="M102,56L151.6,152" class="u" stroke-width="2.4"/><path d="M151.6,152L201.2,56" class="u" stroke-width="2.4"/><path d="M201.2,75.2L240.9,152" class="u" stroke-width="2.4"/><path d="M240.9,152L280.6,75.2" class="u" stroke-width="2.4"/><path d="M102,32L102,56" stroke-width="2.6" stroke="#E0B400"/><path d="M201.2,56L201.2,75.2" stroke-width="2.6" stroke="#E0B400"/><path d="M37,32L40,32" stroke-width="1"/><text x="34" y="36" font-size="11" text-anchor="end" fill="currentColor" stroke="none">20</text><path d="M37,56L40,56" stroke-width="1"/><text x="34" y="60" font-size="11" text-anchor="end" fill="currentColor" stroke="none">16</text><path d="M37,75.2L40,75.2" stroke-width="1"/><text x="34" y="79.2" font-size="11" text-anchor="end" fill="currentColor" stroke="none">12.8</text><path d="M102,152L102,156" stroke-width="1"/><text x="102" y="169" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">2</text><path d="M151.6,152L151.6,156" stroke-width="1"/><text x="151.6" y="169" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">3.6</text><path d="M201.2,152L201.2,156" stroke-width="1"/><text x="201.2" y="169" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">5.2</text><path d="M240.9,152L240.9,156" stroke-width="1"/><text x="240.9" y="169" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">6.5</text><path d="M280.6,152L280.6,156" stroke-width="1"/><text x="280.6" y="169" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">7.8</text><text x="316" y="169" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">s</text>
</svg>
<figcaption>Dropped from 20 m, g = 10 m s⁻². At each bounce it keeps 4/5 of its speed.</figcaption>
</figure>

The graph shows **speed**, so it never goes below zero. Falling: a straight line up. Rising: a straight line down with the same slope, since a is g both times. At the floor the speed drops from 20 to 16 almost at once.

```ng-explain
id: bounce-check
prompt: How high does the ball rise after the first bounce? What fraction of 20 m is that?
lines: 2
answer: h = 16² ÷ 20 = 12.8 m. That is (4/5)² = 0.64 of 20 m: height follows the square of the speed.
```

**In one breath:** Every slope is g; only the floor makes the sudden steps.

## When a is not constant

The three equations are now **useless**. Go up the stairs instead.

:::skeleton Growing acceleration
**Given:** $a=6t$, start from rest at x = 0

**Velocity:** $v=\int_0^t6t\,dt=3t^2$

**Position:** $x=\int_0^t3t^2\,dt=t^3$

**At 2 s:** $v=12$ m s⁻¹, $x=8$ m

$$\boxed{\text{not }x=\tfrac12at^2=24\ \text{m}}$$
:::

:::tip Check before you use them
Before writing $v=v_0+at$, ask: is the acceleration constant? If a depends on t, x or v, integrate.
:::

```ng-explain
id: vary-check
prompt: v = 4t − t² (m s⁻¹), starting at x = 0. When does the body stop, and where is it then?
lines: 3
answer: v = 0 at t = 4 s. x = 2t² − t³/3 = 32 − 21.3 = 10.7 m.
```

**In one breath:** Constant a: three equations. Changing a: slope and area, by calculus.

## As seen from a moving seat

<figure class="fig" id="rel">
<svg viewBox="0 0 340 170" role="img" aria-label="Two trains seen from the ground and from train B" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<text x="10" y="16" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">Seen from the ground</text><path d="M10,56L330,56" stroke-width="1"/><rect x="20" y="36" width="70" height="18" rx="4" class="uf" fill="currentColor" fill-opacity="0.3" stroke="currentColor" stroke-width="1.2"/><text x="55" y="49" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A</text><path d="M94,45L154,45" class="u" stroke-width="2.2"/><path d="M148.6,47.6L154,45L148.6,42.4" class="u" stroke-width="2.2"/><text x="124" y="38" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">25</text><rect x="190" y="36" width="90" height="18" rx="4" class="uf" fill="currentColor" fill-opacity="0.12" stroke="currentColor" stroke-width="1.2"/><text x="235" y="49" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">B</text><path d="M284,45L320,45" class="u" stroke-width="2.2"/><path d="M314.6,47.6L320,45L314.6,42.4" class="u" stroke-width="2.2"/><text x="302" y="38" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">15</text><text x="10" y="98" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">Seen from B</text><path d="M10,140L330,140" stroke-width="1"/><rect x="20" y="120" width="70" height="18" rx="4" class="uf" fill="currentColor" fill-opacity="0.3" stroke="currentColor" stroke-width="1.2"/><text x="55" y="133" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A</text><path d="M94,129L120,129" stroke-width="2.8" stroke="#E0B400"/><path d="M114.6,131.6L120,129L114.6,126.4" stroke-width="2.8" stroke="#E0B400"/><text x="110" y="120" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">10</text><rect x="190" y="120" width="90" height="18" rx="4" class="uf" fill="currentColor" fill-opacity="0.12" stroke="currentColor" stroke-width="1.2"/><text x="235" y="133" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">B</text><text x="302" y="133" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">0</text><text x="170" y="162" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">25 − 15 = 10 m s⁻¹</text>
</svg>
<figcaption>From B, the ground slides back and A creeps closer at 10 m s⁻¹.</figcaption>
</figure>

:::formula Relative velocity along a line
$$v_{AB}=v_A-v_B$$

Velocity of A as seen from B, with signs.
:::

Same direction: subtract the speeds. Opposite directions: the minus of the second makes them **add**. That is why an oncoming train flashes past. If both have the same acceleration, as two falling stones have, their **[[relative velocity|relative-velocity]]** stays constant.

<aside class="side-note"><b>Side note:</b> The 2026–27 book names a section on relative velocity in the chapter’s contents list, but the section is not printed. One exercise still needs it, and Chapter 3 builds on it.</aside>

```ng-numerical
id: overtake
title: One train passes another
question: Train A, {{p}} m long, runs at {{a}} m s⁻¹. Train B, {{q}} m long, runs ahead on the next track at {{b}} m s⁻¹ in the same direction. How long does A need to pass B completely?
var: p | 100 | 200 | 20
var: q | 100 | 200 | 20
var: a | 22 | 34 | 2
var: b | 10 | 20 | 2
answer: (p+q)/(a-b)
unit: s
dp: 1
tol: 2
step: Relative velocity: ${{a}}-{{b}}={{a-b}}$ m s⁻¹
step: Both lengths must pass: ${{p}}+{{q}}={{p+q}}$ m
step: $t=$ **{{(p+q)/(a-b):1}} s**
```

**In one breath:** Sit on B: subtract the velocity of B, with its sign, from everything.

## The six puzzles, answered

1. **60 now.** The value that the average speed settles on when the interval shrinks: the slope of the tangent.
2. **At the top.** v = 0, but a = g, or the ball would stay there.
3. **30 and 60.** 40 km/h. The slow half takes twice the time.
4. **Minus two.** Only if v is positive. With v negative it speeds up.
5. **The banknote.** Half of it passes in 0.11 s, and a hand needs about 0.2 s.
6. **70 and 100.** Same brakes, same distance, so both lose the same amount of v². The faster car still has √(100² − 70²) = **71 km/h**.

```ng-explain
id: six-again
prompt: Correct your page of guesses, one line each. Beside each write x, v or a: which quantity was it about?
lines: 4
answer: 1 v · 2 v and a · 3 v · 4 v and a · 5 x · 6 v
```

**In one breath:** Ask which quantity is meant: x, v or a.

## Drawings to have ready

Do each of these on paper without looking.

```ng-draw
id: draw-vtline
title: Draw the v–t graph for the three equations
svg: ref: notes#vtline
time: 4
```

```ng-draw
id: draw-fall
title: Draw the three graphs of free fall
svg: ref: notes#fallgraphs
time: 4
```

```ng-draw
id: draw-vtfour
title: Draw the four velocity–time graphs
svg: ref: notes#vtfour
time: 5
```

```ng-draw
id: draw-chord
title: Draw average velocity as a slope
svg: ref: notes#chord
time: 3
```

```ng-explain
id: last-check
prompt: Without looking: write the four equations for constant acceleration, and beside each the quantity it leaves out.
lines: 4
answer: v = v₀ + at (x) · x = v₀t + ½at² (v) · v² = v₀² + 2ax (t) · x = ½(v₀ + v)t (a)
```

**In one breath:** One line, one parabola, one falling line: the whole chapter in three strokes.

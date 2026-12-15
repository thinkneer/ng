# Ch 6 · Measuring Space: Perimeter and Area

Watch the start of a 4 × 100 m relay: the runners in the outer lanes stand well ahead of those inside, yet everyone finishes at the same line. Is that fair, and how do the organisers know how far ahead to put each runner? The answer needs the length round a circle, and that leads to one of the most famous numbers in mathematics, π. This chapter measures the **edge** of a shape (its perimeter) and the **space inside** it (its area): squares and rectangles first, then triangles, quadrilaterals and circles. One question runs through it: **how much of a shape do you need to know to measure it?** Sometimes two lengths are enough, sometimes three sides, sometimes only the radius.

:::tip You need from earlier
- **Perimeter and area of rectangles and squares** (Class 6–7): $2(a+b)$ and $ab$; units cm and cm².
- **Area of a parallelogram and a triangle** (Class 7–8): base × height, and half of that for a triangle.
- **Baudhāyana–Pythagoras theorem** (Class 7–8): in a right triangle, hypotenuse² = sum of the squares of the other two sides.
- **Circles** (Chapter 5): centre, radius, chord, arc, angle at the centre; **irrational numbers and π** (Chapter 3).
:::

**Where this goes next:** Class 10 Chapter 11, *Areas Related to Circles* (sectors, segments, combined shapes), and in this book Chapter 14, *Surface Area and Volume*.

## Why do runners start at different places?

On a running track the straight parts are the same for every lane, but the curved ends are not. A runner in an outer lane goes round a **bigger** half-circle, so if everyone started on one line, the outside runners would run further. The head start given to each outer lane is called the **[[stagger]]**.

<figure class="fig" id="track">
<svg viewBox="0 0 320 176" role="img" aria-label="A running track with four lanes; the starting marks on the bend are staggered, the finish line is common" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M110,50 H210 A34,34 0 0 1 210,118 H110 A34,34 0 0 1 110,50 Z" class="u" stroke-width="2"/><path d="M110,40 H210 A44,44 0 0 1 210,128 H110 A44,44 0 0 1 110,40 Z" stroke-width="1"/><path d="M110,30 H210 A54,54 0 0 1 210,138 H110 A54,54 0 0 1 110,30 Z" stroke-width="1"/><path d="M110,20 H210 A64,64 0 0 1 210,148 H110 A64,64 0 0 1 110,20 Z" stroke-width="1"/><path d="M110,10 H210 A74,74 0 0 1 210,158 H110 A74,74 0 0 1 110,10 Z" class="u" stroke-width="2"/><path d="M210,118 V158" stroke="#E0B400" stroke-width="3"/><path d="M80.6,67 L71.9,62" stroke="#E0B400" stroke-width="2.5"/><path d="M66.4,77.9 L56.5,76.5" stroke="#E0B400" stroke-width="2.5"/><path d="M57.6,97.1 L47.9,99.5" stroke="#E0B400" stroke-width="2.5"/><path d="M58.2,121.6 L50.1,127.5" stroke="#E0B400" stroke-width="2.5"/><g fill="currentColor" stroke="none" font-size="11" text-anchor="middle"><text x="160" y="82">finish line</text><text x="160" y="96">is the same for all</text><text x="232" y="152" text-anchor="start">finish</text><text x="8" y="150" text-anchor="start">staggered</text><text x="8" y="164" text-anchor="start">starts</text><text x="160" y="26">one lap of the inside lane = 400 m</text></g></svg>
<figcaption>A running track: the starting marks on the bend move forward lane by lane, while the finish line is the same for all.</figcaption>
</figure>

To work out the stagger we need to know how long a curved path is. That is the real question of the first half of this chapter: **how long is the edge of a circle?**

```ng-explain
id: why-stagger
prompt: In two lines, explain why a race that goes round a bend needs staggered starts but a 100 m race on a straight does not.
lines: 2
answer: On a bend the outer lanes follow bigger curves, so from one start line they would run further. On a straight every lane is the same length, so one start line is fair.
```

**In one breath:** Outer lanes go round bigger curves, so runners there start ahead (the stagger). To find the stagger we must measure the length of a curved edge.

## Perimeter: the walk round the edge

The **[[perimeter]]** of a shape is the total length of its border. Picture an ant walking once round the edge, never turning back, until it reaches its starting point: the distance it walks is the perimeter.

- A square of side $a$: perimeter $4a$.
- An equilateral triangle of side $a$: perimeter $3a$.
- A rectangle $a$ by $b$: perimeter $2(a+b)$. Put $b=a$ and you get the square's $4a$: the square is a **[[special case]]** of the rectangle.

Now double the side of a square: the perimeter doubles too. Halve it: the perimeter halves. So **perimeter ÷ side is fixed** for every square (4) and for every equilateral triangle (3). The size changes; the shape, and so the ratio, does not.

Does the same hold for circles? Is **circumference ÷ diameter** the same for a coin and for a running track? That is the next section.

```ng-fill
id: perimeter-ratios
title: Perimeter ÷ side for shapes of every size
cols: Shape | Side | Perimeter ÷ side
row: Square | 2 cm or 9 cm | [[4]]
row: Equilateral triangle | 5 cm or 12 cm | [[3]]
row: Regular hexagon | any | [[6]]
```

**In one breath:** Perimeter is the length round the border. For one shape at any size, perimeter ÷ side stays fixed (4 for a square, 3 for an equilateral triangle).

## The C/D ratio: one number for every circle

The perimeter of a circle is its **[[circumference]]** $C$. People noticed long ago that $C$ ÷ diameter $D$ is the **same for every circle**, big or small. That fixed ratio is written **[[π|pi]]** (the Greek letter, said "pie").

You can measure it at home. Wind a thin thread tightly 20 times round a round bottle or a cotton reel, unwind it and measure its length $L$. Measure the diameter $D$ across the reel. Then $\dfrac{L}{20D}$ should come out a little above 3: about 3.1 if you were careful. Winding 20 turns makes the small error of measuring one turn twenty times smaller.

:::formula Circumference of a circle
$$\frac CD=\pi\qquad C=\pi D=2\pi r$$
:::

Use $\pi\approx\tfrac{22}{7}$ or $3.14$ unless a question says otherwise.

```ng-numerical
id: thread-pi
title: Estimate π with a thread
question: A thread wound {{n}} times round a reel of diameter {{D}} cm is {{L}} cm long. What value of π does this give?
var: n | 10 | 30 | 5
var: D | 2 | 4 | 0.5
let: L = round(n*D*3.15*10)/10
answer: L/(n*D)
dp: 2
tol: 1
step: One turn is $\dfrac{L}{n}=\dfrac{ {{L}} }{ {{n}} }$ cm.
step: $\pi\approx\dfrac{L}{nD}=\dfrac{ {{L}} }{ {{n}}\times{{D}} }=$ **{{L/(n*D):2}}**
```

**In one breath:** Every circle has the same circumference ÷ diameter, called π (about 3.14 or $\tfrac{22}{7}$). So $C=\pi D=2\pi r$.

## Trapping π between two hexagons

How can anyone find π without a thread? Draw a circle of radius $r$ and fit a regular hexagon **inside** it. Its six sides are each equal to $r$ (six equilateral triangles meet at the centre), so its perimeter is $6r$. The circle bulges outside every side, so $C>6r$, that is $2\pi r>6r$ and **π > 3**.

<aside class="discovery"><span class="discovery__kicker">Discovery · Syracuse, c. 250 BCE</span><b class="discovery__title">Archimedes squeezes π</b><p>Archimedes fitted regular polygons inside and outside a circle and doubled the number of sides again and again, up to 96. The circle's length is always caught between the two perimeters, so he could prove that π lies between 3 10/71 and 3 1/7, which is 3.1408 to 3.1429.</p><p class="discovery__why"><b>Why it matters here:</b> it is exactly the hexagon argument of this section, pushed sixteen times further.</p></aside>

Now draw a hexagon **outside** the circle, its sides just touching it. The circle is inside it, so $C$ is less than this hexagon's perimeter, which works out (with the Baudhāyana–Pythagoras theorem) to $4\sqrt3\,r\approx6.93r$. So $\pi<2\sqrt3\approx3.46$.

```ng-figure
id: hex-trap
title: π between two hexagons
svg:
<svg viewBox="0 0 320 210" role="img" aria-label="A circle of radius r between an inscribed regular hexagon and a circumscribed regular hexagon" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M200.8,105 L160.4,35 L79.6,35 L39.2,105 L79.6,175 L160.4,175 Z" stroke-dasharray="5 3"/><circle cx="120" cy="105" r="70" class="u" stroke-width="2"/><path d="M190,105 L155,44.4 L85,44.4 L50,105 L85,165.6 L155,165.6 Z" stroke-width="2"/><path d="M120,105 L190,105" stroke="#E0B400" stroke-width="2.5"/><circle cx="120" cy="105" r="2.5" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="110" y="121">O</text><text x="150" y="98">r</text><text x="212" y="40" text-anchor="start">inner: 6r</text><text x="212" y="58" text-anchor="start">circle: 2πr</text><text x="212" y="76" text-anchor="start">outer: 4√3 r</text></g></svg>
caption: The circle's length 2πr lies between the inner hexagon's 6r and the outer hexagon's 4√3 r, so 3 < π < 3.46.
part: 67.5, 135.3 | Inner hexagon | Six sides, each equal to the radius: perimeter 6r.
part: 79.6, 35 | Outer hexagon | Its sides touch the circle: perimeter 4√3 r ≈ 6.93r.
part: 52.4, 86.9 | Circle | Its length 2πr is caught between the two perimeters.
part: 175, 105 | Radius r | Equal to each side of the inner hexagon.
```

More sides squeeze tighter. Later mathematicians pushed further: **Zu Chongzhi** in China (c. 480 CE) found $\tfrac{355}{113}$, correct to six decimal places; **Āryabhaṭa** (499 CE) gave $\tfrac{62832}{20000}=3.1416$ and called it *āsanna*, "approaching"; **Brahmagupta** (628 CE) used $\sqrt{10}$ because it is easy to calculate with. Then **Mādhava** (c. 1400) found an exact endless sum for π (you met it in Chapter 3).

<aside class="side-note"><b>Side note:</b> the letter π was first used for this ratio by William Jones in 1706, from the Greek word for perimeter; Euler made it popular.</aside>

```ng-fill
id: pi-values
title: Old values of π (π = 3.14159…)
cols: Who | Value | As a decimal
row: Inner hexagon | $3$ | [[too small]]
row: Archimedes, upper bound | $3\tfrac17=\tfrac{22}{7}$ | [[3.1429]]
row: Zu Chongzhi | $\tfrac{355}{113}$ | [[3.1415929]]
row: Brahmagupta | $\sqrt{10}$ | [[3.1623]]
```

**In one breath:** A hexagon inside the circle shows π > 3; a hexagon outside shows π < 2√3. Archimedes pushed this to 96 sides; Zu Chongzhi's $\tfrac{355}{113}$ and Mādhava's endless sum came later.

## π is irrational: close is not equal

The digits of π, 3.14159265…, go on for ever with no repeating block. Fractions always end or repeat ($\tfrac17=0.\overline{142857}$), so π **cannot** be a fraction: it is an **[[irrational number]]**. Lambert proved this in 1761; Āryabhaṭa's word *āsanna* already hinted at it.

So there is **no best fraction** for π: for any fraction close to π there is another one closer. That is why we write

$$\pi\approx\tfrac{22}{7}\quad\text{and}\quad\pi\ne\tfrac{22}{7}$$

just as $\sqrt2\approx1.414$ but $\sqrt2\ne1.414$. An answer worked with $\tfrac{22}{7}$ and one worked with 3.14 differ slightly: both are **[[approximations|approximation]]**, so say which you used.

```ng-mnemonic
id: pi-words
title: The digits of π
trick: **"May I have a large container of coffee?"**
meaning: Count the letters of each word: 3, 1, 4, 1, 5, 9, 2, 6, so π ≈ 3.1415926.
prompt: Which sentence gives the first eight digits of π, and how?
```

```ng-fill
id: pi-close-not-equal
title: Approximately equal, or equal?
cols: Statement | True or false?
row: $\pi=\tfrac{22}{7}$ | [[false: π is irrational]]
row: $\pi\approx3.14$ | [[true]]
row: $\tfrac{355}{113}$ is closer to π than $\tfrac{22}{7}$ | [[true]]
```

<aside class="side-note admin-link"><b>Watch on YouTube:</b> <a href="https://www.youtube.com/watch?v=Lk_QF_hcM8A">Pi is IRRATIONAL: animation of a gorgeous proof</a> · Mathologer. A full proof, well beyond Class 9: watch it for the idea that close fractions like 22/7 are never exact. Then write 22/7 and 355/113 as decimals and compare them with 3.14159. <i>Opens YouTube in a new tab.</i></aside>

**In one breath:** π has endless digits that never repeat, so it is irrational and no fraction equals it. $\tfrac{22}{7}$ and 3.14 are approximations: write ≈, not =.

## Circumference and the length of an arc

A circle of radius $r$ has circumference $2\pi r$. Cut it along a diameter: by symmetry (fold it, or turn it half round) the two **[[semicircles|semicircle]]** are equal, so each has length $\pi r$. Four equal quarter circles, each a **[[quadrant]]**, have length $\tfrac{2\pi r}{4}=\tfrac{\pi r}{2}$ each.

Look at what we did: a semicircle is the part of the circle with $180^\circ$ at the centre, so its length is $2\pi r\times\tfrac{180}{360}$; a quarter circle has $90^\circ$, so $2\pi r\times\tfrac{90}{360}$. Any **[[arc]]** that [[subtends|subtend]] $\theta^\circ$ at the centre is that fraction of the whole turn.

:::formula Length of an arc
$$l=2\pi r\times\frac{\theta}{360^\circ}$$
:::

```ng-figure
id: arc-length
title: Length of an arc
svg:
<svg viewBox="0 0 270 200" role="img" aria-label="Arc AB of a circle with centre O and radius r subtends angle theta at the centre" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="110" cy="110" r="80" class="u" stroke-width="1.5"/><path d="M188.8,123.9 A80,80 0 0 0 137.4,34.8" stroke="#E0B400" stroke-width="4"/><path d="M188.8,123.9 L110,110 L137.4,34.8" stroke-width="2"/><path d="M129.7,113.5 A20,20 0 0 0 116.8,91.2" stroke-width="1"/><circle cx="110" cy="110" r="2.5" fill="currentColor" stroke="none"/><circle cx="188.8" cy="123.9" r="2.5" fill="currentColor" stroke="none"/><circle cx="137.4" cy="34.8" r="2.5" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="201.6" y="130.1">A</text><text x="141.8" y="26.6">B</text><text x="96" y="128">O</text><text x="137.7" y="98">θ</text><text x="152" y="134">r</text><text x="255" y="40" text-anchor="end">arc AB</text><text x="255" y="56" text-anchor="end">= θ/360 of 2πr</text></g></svg>
caption: Arc AB subtends θ at the centre O, so it is θ/360 of the whole circumference.
part: 179.3, 70 | Arc AB | Length 2πr × θ/360.
part: 110, 110 | Centre O | The angle θ is measured here.
part: 123.7, 72.4 | Radius OB | The same r as OA.
```

```ng-mnemonic
id: fraction-of-turn
title: Arc and sector in one idea
trick: **Fraction of the turn**
meaning: Any part of a circle cut off by an angle θ at the centre is $\tfrac{\theta}{360}$ of the whole: of $2\pi r$ for its arc, of $\pi r^2$ for its sector.
prompt: How do you get the length of an arc or the area of a sector from the whole circle?
```

:::tip Perimeter of a sector
The **perimeter of a sector** is the arc **plus two radii**: $l+2r$. Forgetting the two straight sides is the most common slip.
:::

```ng-numerical
id: arc-fresh
title: Length of an arc
question: An arc of a circle of radius {{r}} cm subtends {{t}}° at the centre. Find its length (use π = 3.14).
var: r | 3 | 15 | 0.5
var: t | 30 | 150 | 15
answer: 2*3.14*r*t/360
unit: cm
dp: 2
tol: 1
step: $l=2\pi r\times\dfrac{\theta}{360}=2\times3.14\times{{r}}\times\dfrac{ {{t}} }{360}$
step: $l=$ **{{2*3.14*r*t/360:2}} cm**
```

**In one breath:** Circumference is $2\pi r$; a semicircle is $\pi r$, a quarter circle $\tfrac{\pi r}{2}$. An arc with $\theta$ at the centre is $\tfrac{\theta}{360}$ of $2\pi r$, and a sector's perimeter adds two radii.

## The stagger on a 400 m track

A standard track has two straights of 84.39 m and two semicircular bends; the inside edge of the bends has radius 36.5 m and each lane is 1.22 m wide. A runner in lane 1 is taken to run 0.3 m from the inner edge, so the two bends together make one circle of radius 36.8 m:

$$2\times84.39+2\pi(36.8)$$
$$\approx168.78+231.22=400\text{ m}$$

A runner one lane further out runs bends of radius $36.8+1.22$. The straights are the same, so the extra distance is only on the bends:

$$2\pi(r+1.22)-2\pi r=2\pi\times1.22\approx7.67\text{ m}$$

Notice that **$r$ has cancelled**. Each bend adds $\pi w$ per lane, where $w$ is the lane width, **whatever the radius of the bend**. So a small school track with tight bends needs the **same** stagger per bend; and a 400 m race on a 200 m track goes round twice as many bends, so it needs **twice** the stagger.

```ng-graph
id: stagger-graph
title: Stagger needed in each lane
x: lane number | 1 | 8
y: stagger (m) | 0 | 120
curve: stagger | n*pi*w*(x-1)
slider: w | lane width w (m) | 0.9 | 1.3 | 0.01 | 1.22
slider: n | bends in the race | 1 | 4 | 1 | 2
preset: 400 m race | w=1.22, n=2
preset: 200 m race | w=1.22, n=1
note: A straight line: every lane further out adds the same $n\pi w$. The radius of the bend does not appear at all.
```

```ng-mnemonic
id: stagger-rule
title: The stagger rule
trick: **Pi times the width, per bend, per lane.**
meaning: Each lane outward adds $\pi w$ for every semicircular bend in the race, whatever the bend's radius.
prompt: What decides the stagger between two neighbouring lanes?
```

```ng-numerical
id: lane-lap
title: One lap in an outer lane
question: On the track above (straights 84.39 m, runner's line in lane 1 at radius 36.8 m, lanes 1.22 m wide), how far is one lap in lane {{k}}, if no one staggers?
var: k | 2 | 8 | 1
let: R = 36.8 + 1.22*(k-1)
answer: 168.78 + 2*pi*R
unit: m
dp: 2
tol: 0.5
step: Radius of lane {{k}}: $36.8+1.22\times({{k}}-1)={{R:2}}$ m
step: Lap $=168.78+2\pi\times{{R:2}}=$ **{{168.78+2*pi*R:2}} m**
```

**In one breath:** On a 400 m track the straights are equal for all lanes, so the extra length is only on the bends: $\pi w$ per bend per lane. The bend's radius cancels out.

## Puzzles and paradoxes about perimeter

**Two circles through each other's centres.** Circles of radius $r$ with centres A and B, each passing through the other centre, cross at C and D. What is the length of the outer boundary of the joined shape?

<figure class="fig" id="two-circles">
<svg viewBox="0 0 320 200" role="img" aria-label="Two equal circles with centres A and B, each passing through the other centre; they cross at C and D" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M160,48 A60,60 0 1 0 160,152" stroke="#E0B400" stroke-width="3"/><path d="M160,48 A60,60 0 1 1 160,152" stroke="#E0B400" stroke-width="3"/><path d="M160,48 A60,60 0 0 1 160,152 M160,48 A60,60 0 0 0 160,152" stroke-dasharray="3 3" stroke-width="1"/><path d="M130,100 L190,100 L160,48 Z M130,100 L160,152 L190,100" stroke-width="1.2" class="u"/><circle cx="130" cy="100" r="2.5" fill="currentColor" stroke="none"/><circle cx="190" cy="100" r="2.5" fill="currentColor" stroke="none"/><circle cx="160" cy="48" r="2.5" fill="currentColor" stroke="none"/><circle cx="160" cy="152" r="2.5" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="120" y="104">A</text><text x="201" y="104">B</text><text x="160" y="40">C</text><text x="160" y="170">D</text><text x="160" y="95">r</text></g></svg>
<figcaption>Each circle passes through the other's centre. The highlighted outer boundary is what we measure.</figcaption>
</figure>

AB = AC = BC = $r$, so triangle ABC is equilateral and $\angle CAB=60^\circ$; likewise $\angle DAB=60^\circ$, so $\angle CAD=120^\circ$. The hidden arc of each circle is $\tfrac{120}{360}=\tfrac13$ of it, so the visible part is $\tfrac23$. Total: $2\times\tfrac23\times2\pi r=\tfrac{8\pi r}{3}$.

**One big semicircle or three small ones?** From P to Q you can walk along one semicircle $a$, or along three smaller semicircles $b$, $c$, $d$ whose diameters fill PQ. Which path is longer?

<figure class="fig" id="semicircle-paths">
<svg viewBox="0 0 320 196" role="img" aria-label="Two paths from P to Q: one big semicircle a, or three smaller semicircles b, c and d along the same line" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M40,130 A120,120 0 0 1 280,130" stroke="#E0B400" stroke-width="2.5"/><path d="M40,130 A50,50 0 0 0 140,130 A40,40 0 0 1 220,130 A30,30 0 0 0 280,130" class="u" stroke-width="2.5"/><path d="M40,130 H280" stroke-dasharray="4 3" stroke-width="1"/><circle cx="40" cy="130" r="2.5" fill="currentColor" stroke="none"/><circle cx="280" cy="130" r="2.5" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" font-size="13" text-anchor="middle"><text x="30" y="134">P</text><text x="291" y="134">Q</text><text x="160" y="22">a</text><text x="90" y="192">b</text><text x="180" y="100">c</text><text x="250" y="174">d</text></g></svg>
<figcaption>Path a is one semicircle on PQ; path b + c + d is three semicircles on parts of PQ.</figcaption>
</figure>

A semicircle of radius $\rho$ has length $\pi\rho$. The small diameters add up to PQ, so their radii add up to the big radius: $b'+c'+d'=a'$. Then $\pi b'+\pi c'+\pi d'=\pi a'$: **the paths are equal**, however you split PQ. The same idea answers wheel and petal problems: the length of curved edges depends only on the radii and the angles.

```ng-numerical
id: tyre-turns
title: How many turns does a wheel make?
question: A wheel of diameter {{d}} cm rolls {{km}} km without slipping. How many complete turns does it make?
var: d | 50 | 70 | 2
var: km | 1 | 5 | 1
answer: km*100000/(pi*d)
dp: 0
tol: 0.5
step: One turn $=\pi d=\pi\times{{d}}={{pi*d:1}}$ cm
step: Turns $=\dfrac{ {{km}}\times100000}{ {{pi*d:1}} }\approx$ **{{km*100000/(pi*d):0}}**
```

**In one breath:** Joined arcs are measured as fractions of their circles (two circles through each other's centres: $\tfrac{8\pi r}{3}$). Semicircles on pieces of a line add up to the semicircle on the whole line.

## Area of a rectangle and a parallelogram

**[[Area|area]]** measures the space inside a flat shape. The unit is a square of side 1: a 1 cm square has area 1 cm². A rectangle $a$ by $b$ holds $a$ rows of $b$ unit squares, so its area is $ab$; a square of side $a$ has $a^2$.

A **[[parallelogram]]** can be turned into a rectangle without changing its area. Drop a perpendicular from A to the base, cut off the triangle, and slide it to the other end.

```ng-steps
id: para-to-rect
title: Cut and slide a parallelogram into a rectangle
svg:
<svg viewBox="0 0 280 176" role="img" aria-label="A parallelogram ABCD: the triangle ABE cut off and moved to DCF makes a rectangle AEFD" fill="none" stroke="currentColor" stroke-width="1.5"><g data-step="1"><path d="M40,150 L180,150 L230,60 L90,60 Z" stroke-width="2"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="32" y="164">B</text><text x="184" y="166">C</text><text x="90" y="50">A</text><text x="232" y="50">D</text><text x="140" y="168">base b</text></g></g><g data-step="2"><path d="M40,150 L90,60 L90,150 Z" fill="#E0B400" fill-opacity="0.35" stroke="none"/><path d="M90,60 V150" stroke-dasharray="5 4"/><path d="M90,142 H98 V150" stroke-width="1"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="90" y="168">E</text><text x="100" y="108" text-anchor="start">h</text></g></g><g data-step="3"><path d="M180,150 L230,60 L230,150 Z" fill="#E0B400" fill-opacity="0.35" stroke="#E0B400" stroke-dasharray="4 3"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="240" y="164">F</text><text x="160" y="40">rectangle AEFD: b × h</text></g></g></svg>
step: **Start** with parallelogram ABCD, base BC = $b$.
step: **Drop the perpendicular** AE from A to BC: its length is the height $h$. Cut off triangle ABE.
step: **Slide** the triangle along to DCF. AEFD is a rectangle $b$ by $h$, with the same area as ABCD.
```

:::formula Area of a parallelogram
$$\text{area}=\text{base}\times\text{height}=bh$$
:::

If the parallelogram is so slanted that the perpendicular from A misses the base, slice it into thinner pieces and slide each one; the area is still $bh$.

**Do the sides fix the area?** For a rectangle, yes. For a parallelogram, no: hinge a frame of four 3 cm sticks and squash it. The sides stay 3 cm, but the height falls, so the area falls.

<figure class="fig" id="hinged-rhombus">
<svg viewBox="0 0 320 130" role="img" aria-label="Three rhombuses with sides 3 units and angles 90, 60 and 30 degrees have areas 9, 7.79 and 4.5" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M10,105 L70,105 L70,45 L10,45 Z" stroke-width="2" class="u"/><g fill="currentColor" stroke="none" font-size="11" text-anchor="middle"><text x="40" y="125">90° · area 9</text></g><path d="M105,105 L165,105 L195,53 L135,53 Z" stroke-width="2"/><g fill="currentColor" stroke="none" font-size="11" text-anchor="middle"><text x="150" y="125">60° · area 7.79</text></g><path d="M200,105 L260,105 L312,75 L252,75 Z" stroke-width="2"/><g fill="currentColor" stroke="none" font-size="11" text-anchor="middle"><text x="256" y="125">30° · area 4.5</text></g></svg>
<figcaption>One frame of four equal sides, squashed: the height falls and so does the area (in square units).</figcaption>
</figure>

```ng-explain
id: hinge-area
prompt: In two lines, explain why knowing the four sides of a rhombus is not enough to find its area.
lines: 2
answer: A rhombus with fixed sides can be squashed. Its base stays the same but its height changes, so base × height, the area, changes.
```

**In one breath:** A rectangle's area is $ab$. A parallelogram cut and slid becomes a rectangle of the same base and height, so its area is $bh$. Sides alone do not fix a parallelogram's area: squashing it lowers the height.

## Area of a triangle, and the median that halves it

Take a triangle and a copy of it turned half round. The two fit together into a parallelogram with the same base $b$ and height $h$, so one triangle has half its area.

<figure class="fig" id="two-triangles">
<svg viewBox="0 0 250 170" role="img" aria-label="Triangle ABC and a copy turned half round fit together into a parallelogram ABCB prime" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M80,50 L40,140 L170,140 Z" stroke-width="2"/><path d="M80,50 L170,140 L210,50 Z" class="u" stroke-width="2" stroke-dasharray="5 3"/><path d="M80,50 L170,140" stroke-width="2"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="78" y="40">A</text><text x="32" y="154">B</text><text x="176" y="156">C</text><text x="214" y="40">B′</text><text x="100" y="118">△ABC</text><text x="160" y="74">copy</text></g></svg>
<figcaption>Triangle ABC and its copy, turned half round, make parallelogram ABCB′.</figcaption>
</figure>

:::formula Area of a triangle
$$\text{area}=\tfrac12\times\text{base}\times\text{height}$$
:::

Any side can be the base, as long as the height is measured **perpendicular** to that side, from the opposite corner. In an obtuse triangle the height can fall **outside**, on the base extended.

A **[[median of a triangle|median-of-a-triangle]]** joins a corner to the midpoint of the opposite side. A neat result follows at once:

:::formula Median theorem
A median divides a triangle into two triangles of equal area.
:::

```ng-figure
id: median-halves
title: A median halves the area
svg:
<svg viewBox="0 0 270 186" role="img" aria-label="Triangle ABC with median AD to the midpoint D of BC; triangles ABD and ACD have the same base length and the same height" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M110,30 L40,160 L140,160 Z" fill="#E0B400" fill-opacity="0.25" stroke="none"/><path d="M110,30 L40,160 L240,160 Z" stroke-width="2"/><path d="M110,30 L140,160" class="u" stroke-width="2.5"/><path d="M110,30 V160" stroke-dasharray="4 3" stroke-width="1"/><path d="M110,152 H118 V160" stroke-width="1"/><path d="M88,165 l4,-10 M92,165 l4,-10 M188,165 l4,-10 M192,165 l4,-10" stroke-width="1"/><circle cx="140" cy="160" r="2.5" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="110" y="20">A</text><text x="30" y="172">B</text><text x="250" y="172">C</text><text x="140" y="178">D</text><text x="103" y="84">h</text></g></svg>
caption: BD = DC and both triangles have the same height h from A, so area ABD = area ACD.
part: 96.7, 116.7 | Triangle ABD | Base BD, height h: area ½ × BD × h.
part: 163.3, 116.7 | Triangle ACD | Base DC = BD, the same height h: the same area.
part: 125, 95 | Median AD | Joins A to the midpoint D of BC.
```

Surprising: the two halves usually have **different shapes**, yet equal areas.

```ng-draw
id: draw-median
title: Draw a triangle and one median
svg: ref: notes#median-halves
time: 3
```

**The rectangle with the most room.** Among all rectangles with perimeter 40 cm, which has the largest area? If one side is $x$, the other is $20-x$ and the area is $x(20-x)$. Slide the graph: the top is always at the **square**.

```ng-graph
id: max-rectangle
title: Rectangles with a fixed perimeter
x: one side x (cm) | 0 | 30
y: area (cm²) | 0 | 230
curve: area | max(0, x*(P/2 - x))
slider: P | perimeter P (cm) | 20 | 60 | 2 | 40
preset: P = 40 cm | P=40
note: The area is largest when $x=\tfrac P4$, the square; very thin rectangles have almost no area. There is no smallest one.
```

```ng-numerical
id: triangle-area
title: Area of a triangle
question: A triangle has base {{b}} cm and height {{h}} cm. Find its area.
var: b | 4 | 20 | 1
var: h | 3 | 15 | 0.5
answer: b*h/2
unit: cm²
dp: 2
tol: 1
step: Area $=\tfrac12\times{{b}}\times{{h}}=$ **{{b*h/2:2}} cm²**
```

**In one breath:** Two copies of a triangle make a parallelogram, so a triangle's area is $\tfrac12bh$, with the height perpendicular to the chosen base. A median splits a triangle into two equal areas; among rectangles of one perimeter the square has the most area.

## Heron's formula: area from three sides

What if you know the three sides of a triangle but not its height, like a triangular field measured with a tape? Heron of Alexandria gave a formula that uses only the sides. First find the **[[semi-perimeter]]** $s$, half the perimeter.

:::formula Heron's formula
For sides $a$, $b$, $c$:
$$s=\tfrac12(a+b+c)$$
$$\text{area}=\sqrt{s(s-a)(s-b)(s-c)}$$
:::

Test **[[Heron's formula|herons-formula]]** where we already know the answer. Sides 3, 4, 5: $s=6$, area $=\sqrt{6\times3\times2\times1}=6$; and since $3^2+4^2=5^2$ it is a right triangle with legs 3 and 4, area $\tfrac12\times3\times4=6$. ✓ For an equilateral triangle of side $a$: $s=\tfrac{3a}{2}$, and the formula gives $\tfrac{\sqrt3}{4}a^2$, the same as half base × height with height $\tfrac{\sqrt3}{2}a$.

:::skeleton Heron's formula (3 marks)
**Given:** sides 13 m, 14 m, 15 m.<br>**To find:** area.

$s=\tfrac12(13+14+15)=21$ m

$s-a=8,\ s-b=7,\ s-c=6$

Area $=\sqrt{21\times8\times7\times6}=\sqrt{7056}$

$\boxed{84\text{ m}^2}$
:::

:::tip Check s first
Every bracket $s-a$, $s-b$, $s-c$ must be **positive**. A zero or negative one means the sides cannot make a triangle, or $s$ is wrong.
:::

```ng-mnemonic
id: heron-s-minus
title: Heron in four words
trick: **S, then S minus each.**
meaning: Find the semi-perimeter $s$, then multiply $s$ by $s-a$, $s-b$, $s-c$ and take the square root.
prompt: What are the steps of Heron's formula?
```

Two more area formulas use the circles of a triangle: the **[[circumcircle]]** through its corners (radius $R$) and the **[[incircle]]** touching its sides (radius $r$). Area $=\tfrac{abc}{4R}$ and area $=\tfrac{r(a+b+c)}{2}=rs$.

<figure class="fig" id="in-circum">
<svg viewBox="0 0 280 248" role="img" aria-label="A triangle with sides a, b, c, its circumcircle of radius R through the corners and its incircle of radius r touching the sides" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="140" cy="150.2" r="89.4" class="u" stroke-dasharray="5 3"/><circle cx="131.2" cy="135" r="43" stroke="#E0B400" stroke-width="2"/><path d="M125,62 L55,178 L225,178 Z" stroke-width="2"/><circle cx="140" cy="150.2" r="2.5" fill="currentColor" stroke="none"/><circle cx="131.2" cy="135" r="2" fill="currentColor" stroke="none"/><path d="M140,150.2 L225,178" stroke-width="1" class="u"/><path d="M131.2,135 V178" stroke-width="1" stroke="#E0B400"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="125" y="54">A</text><text x="45" y="184">B</text><text x="235" y="184">C</text><text x="140" y="192">a</text><text x="186" y="118">b</text><text x="80" y="116">c</text><text x="180" y="154.2">R</text><text x="121.2" y="161">r</text></g></svg>
<figcaption>The circumcircle (radius R) passes through A, B, C; the incircle (radius r) touches all three sides.</figcaption>
</figure>

```ng-numerical
id: heron-fresh
title: Heron's formula with fresh sides
question: Find the area of a triangle with sides {{a}} cm, {{b}} cm and {{c}} cm.
var: a | 6 | 9 | 1
var: b | 7 | 10 | 1
var: c | 8 | 11 | 1
let: s = (a+b+c)/2
answer: sqrt(s*(s-a)*(s-b)*(s-c))
unit: cm²
dp: 2
tol: 1
step: $s=\tfrac12({{a}}+{{b}}+{{c}})={{s}}$ cm
step: Area $=\sqrt{ {{s}}\times{{s-a}}\times{{s-b}}\times{{s-c}} }=$ **{{sqrt(s*(s-a)*(s-b)*(s-c)):2}} cm²**
```

**In one breath:** With $s$ half the perimeter, a triangle's area is $\sqrt{s(s-a)(s-b)(s-c)}$: no height needed. It agrees with $\tfrac12bh$ on 3-4-5 and equilateral triangles.

## Brahmagupta's formula for a cyclic quadrilateral

Three sides fix a triangle, so they fix its area. Four sides do **not** fix a quadrilateral: the hinged frame of the last section showed that. We need one more fact. Brahmagupta (628 CE) found that if the four corners lie on one circle (a **[[cyclic quadrilateral]]**), the sides are enough.

```ng-figure
id: cyclic-sides
title: A cyclic quadrilateral and its sides
svg:
<svg viewBox="0 0 270 210" role="img" aria-label="A cyclic quadrilateral ABCD with sides a, b, c and d, its corners on one circle" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="130" cy="105" r="80" class="u" stroke-dasharray="1 0"/><path d="M68.7,53.6 L60.7,145 L170,174.3 L191.3,53.6 Z" stroke-width="2"/><circle cx="68.7" cy="53.6" r="2.5" fill="currentColor" stroke="none"/><circle cx="60.7" cy="145" r="2.5" fill="currentColor" stroke="none"/><circle cx="170" cy="174.3" r="2.5" fill="currentColor" stroke="none"/><circle cx="191.3" cy="53.6" r="2.5" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="58.8" y="49.2">A</text><text x="49.5" y="155.5">B</text><text x="176.5" y="189.5">C</text><text x="201.2" y="49.2">D</text><text x="33.4" y="100.5">a</text><text x="104.9" y="202.7">b</text><text x="225.5" y="125.8">c</text><text x="130" y="12">d</text></g></svg>
caption: A, B, C, D lie on one circle; the sides are a, b, c, d.
part: 64.7, 99.3 | Side a = AB | One of the four sides.
part: 115.4, 159.6 | Side b = BC | Brahmagupta's formula needs only these four lengths.
part: 180.6, 113.9 | Side c = CD | Its corners must all lie on the circle.
part: 130, 53.6 | Side d = DA | Put d = 0 and you get a triangle.
```

:::formula Brahmagupta's formula
For a cyclic quadrilateral with sides $a,b,c,d$:
$$s=\tfrac12(a+b+c+d)$$
$$\text{area}=\sqrt{(s-a)(s-b)(s-c)(s-d)}$$
:::

**Check on a rectangle** $a$ by $b$ (every rectangle is cyclic): $s=a+b$, and the formula gives $\sqrt{b\cdot a\cdot b\cdot a}=ab$. ✓

**Heron is a special case.** Let the fourth side shrink to $d=0$: D slides onto A, the quadrilateral becomes triangle ABC (and every triangle is cyclic). Then $s-d=s$ and **[[Brahmagupta's formula|brahmaguptas-formula]]** becomes $\sqrt{s(s-a)(s-b)(s-c)}$, Heron's formula. Brahmagupta's formula is a **[[generalisation]]** of Heron's, just as $(a+b+c)^2$ generalises $(a+b)^2$ (put $c=0$).

```ng-derive
id: derive-heron-from-brahmagupta
title: Get Heron's formula from Brahmagupta's
prompt: Starting from Brahmagupta's formula for a cyclic quadrilateral with sides a, b, c, d, show that it gives Heron's formula when d = 0, and say why the formula may be used for a triangle.
time: 5
check: Every triangle is cyclic (one circle through three points), so a triangle is a cyclic quadrilateral with d = 0 | 1
check: $s=\tfrac12(a+b+c+0)$ is the triangle's semi-perimeter | 1
check: $s-d=s$, so the area is $\sqrt{s(s-a)(s-b)(s-c)}$, Heron's formula | 1
```

```ng-numerical
id: brahmagupta-fresh
title: Brahmagupta's formula
question: A cyclic quadrilateral has sides {{a}}, {{b}}, {{c}} and {{d}} m. Find its area.
var: a | 5 | 8 | 1
var: b | 6 | 9 | 1
var: c | 5 | 8 | 1
var: d | 6 | 9 | 1
let: s = (a+b+c+d)/2
answer: sqrt((s-a)*(s-b)*(s-c)*(s-d))
unit: m²
dp: 2
tol: 1
step: $s=\tfrac12({{a}}+{{b}}+{{c}}+{{d}})={{s}}$ m
step: Area $=\sqrt{ {{s-a}}\times{{s-b}}\times{{s-c}}\times{{s-d}} }=$ **{{sqrt((s-a)*(s-b)*(s-c)*(s-d)):2}} m²**
```

**In one breath:** Four sides do not fix a quadrilateral's area, but if it is cyclic, area $=\sqrt{(s-a)(s-b)(s-c)(s-d)}$. Putting $d=0$ gives Heron's formula: Brahmagupta generalises Heron.

## Squaring a rectangle: Baudhāyana's construction

To **square** a shape meant to construct, with rope or compasses, a square of the **same area**. The Baudhāyana Śulbasūtra (about 800 BCE), a manual for building fire altars of exact sizes, shows how to square a rectangle.

```ng-steps
id: square-a-rectangle
title: Square a rectangle (rectangle 8 by 2, area 16)
svg:
<svg viewBox="0 0 280 196" role="img" aria-label="Baudhayana squaring a rectangle ABCD: the square HPQS has the same area" fill="none" stroke="currentColor" stroke-width="1.5"><g data-step="1"><path d="M40,170 L216,170 L216,126 L40,126 Z" stroke-width="2"/><g fill="currentColor" stroke="none" font-size="11" text-anchor="middle"><text x="32" y="182">A</text><text x="224" y="182">D</text><text x="31" y="130">B</text><text x="225" y="130">C</text><text x="196" y="186">AD = a</text><text x="232" y="154" text-anchor="start">AB = b</text></g></g><g data-step="2"><circle cx="84" cy="170" r="2.5" fill="currentColor" stroke="none"/><circle cx="150" cy="170" r="2.5" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" font-size="11" text-anchor="middle"><text x="84" y="184">E</text><text x="150" y="184">F</text></g></g><g data-step="3"><path d="M40,170 L150,170 L150,60 L40,60 Z" stroke-dasharray="5 4"/><g fill="currentColor" stroke="none" font-size="11" text-anchor="middle"><text x="159" y="58">G</text><text x="31" y="64">H</text></g></g><g data-step="4"><path d="M40,170 A110,110 0 0 0 150,60" class="u"/><circle cx="128" cy="126" r="2.5" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" font-size="11" text-anchor="middle"><text x="137" y="120">K</text></g></g><g data-step="5"><path d="M128,126 L128,60" stroke-dasharray="3 3"/><path d="M40,60 L128,126" stroke-width="1"/><g fill="currentColor" stroke="none" font-size="11" text-anchor="middle"><text x="128" y="54">P</text></g></g><g data-step="6"><path d="M40,60 L128,60 L128,148 L40,148 Z" fill="#E0B400" fill-opacity="0.3" stroke="#E0B400" stroke-width="2.5"/><g fill="currentColor" stroke="none" font-size="11" text-anchor="middle"><text x="137" y="160">Q</text><text x="31" y="152">S</text></g></g></svg>
step: **Start** with rectangle ABCD, AD = $a$, AB = $b$, $a>b$.
step: **Mark E** on AD with AE = AB = $b$, and **F**, the midpoint of ED. Then AF $=\tfrac{a+b}{2}$.
step: **Draw the square** AFGH on AF, with H on AB extended.
step: **Arc** with centre H through A and G; it cuts BC at K. HK $=\tfrac{a+b}{2}$.
step: **Through K** draw a line parallel to AH, meeting GH at P.
step: **Square HPQS** on HP has area $ab$, the area of the rectangle.
```

**Why it works.** BH $=$ AH $-$ AB $=\tfrac{a+b}{2}-b=\tfrac{a-b}{2}$. In right triangle HBK (angle B is 90°), BK $=$ HP, so

$$HP^2=HK^2-BH^2$$
$$=\left(\tfrac{a+b}{2}\right)^2-\left(\tfrac{a-b}{2}\right)^2=ab$$

The construction is the identity $\left(\tfrac{a+b}{2}\right)^2-\left(\tfrac{a-b}{2}\right)^2=ab$ from Chapter 4, drawn with a rope.

```ng-derive
id: derive-squaring
title: Prove Baudhāyana's square has the area of the rectangle
prompt: In the construction above, prove that $HP^2=ab$.
time: 6
check: AF $=\tfrac{a+b}{2}$ and HK $=$ HA $=\tfrac{a+b}{2}$ (radius of the arc) | 1
check: BH $=\tfrac{a+b}{2}-b=\tfrac{a-b}{2}$ | 1
check: Baudhāyana–Pythagoras in right triangle HBK: $BK^2=HK^2-BH^2$, and HP = BK | 1
check: $\left(\tfrac{a+b}{2}\right)^2-\left(\tfrac{a-b}{2}\right)^2=ab$ | 1
```

```ng-numerical
id: squaring-side
title: Side of the equal square
question: A rectangle is {{a}} m by {{b}} m. Find $\tfrac{a+b}{2}$, $\tfrac{a-b}{2}$ and the side of the square with the same area.
var: a | 6 | 12 | 1
var: b | 1 | 5 | 1
answer: sqrt(a*b)
unit: m
dp: 2
tol: 1
step: $\tfrac{a+b}{2}={{(a+b)/2}}$, $\tfrac{a-b}{2}={{(a-b)/2}}$
step: Side $=\sqrt{ {{(a+b)/2}}^2-{{(a-b)/2}}^2 }=\sqrt{ {{a*b}} }=$ **{{sqrt(a*b):2}} m**
```

**In one breath:** Baudhāyana squared a rectangle with a midpoint, a square and one arc; the side of the new square is $\sqrt{ab}$ because $\left(\tfrac{a+b}{2}\right)^2-\left(\tfrac{a-b}{2}\right)^2=ab$.

## Area of a circle

For a square, perimeter² ÷ area $=\tfrac{16a^2}{a^2}=16$ at every size; for an equilateral triangle it is about 20.8. Each shape has its own fixed ratio. So for circles $C^2\div A$ must also be a fixed number. Ancient measurers estimated it: the Babylonians used $A\approx\tfrac{C^2}{12}$.

<aside class="discovery"><span class="discovery__kicker">Discovery · Egypt, c. 1650 BCE</span><b class="discovery__title">A round field as a square</b><p>A problem copied by the scribe Ahmes in the Rhind papyrus finds the area of a round field of diameter 9 by taking away one-ninth of the diameter and squaring what is left: a square of side 8. That rule, (8d/9)², treats π as about 3.16.</p><p class="discovery__why"><b>Why it matters here:</b> it is only 0.6 % too big, and the same rule appears later in the Śulbasūtras.</p></aside>

Archimedes found the exact answer: a circle has the area of a right triangle with legs $r$ and $C$, that is $\tfrac12Cr=\tfrac12(2\pi r)r=\pi r^2$. The easiest way to see it is to cut the circle into thin slices and lay them head to tail (an argument found in the Kerala commentaries, credited to Nīlakaṇṭha, c. 1500).

```ng-steps
id: circle-slices
title: Slices of a circle make a parallelogram
svg:
<svg viewBox="0 0 320 244" role="img" aria-label="A circle cut into 12 equal slices; the slices laid head to tail make a shape close to a parallelogram" fill="none" stroke="currentColor" stroke-width="1.5"><g data-step="1"><path d="M160,62 L210,62 A50,50 0 0 0 203.3,37 Z" fill="#E0B400" fill-opacity="0.35" stroke-width="1"/><path d="M160,62 L203.3,37 A50,50 0 0 0 185,18.7 Z" stroke-width="1"/><path d="M160,62 L185,18.7 A50,50 0 0 0 160,12 Z" fill="#E0B400" fill-opacity="0.35" stroke-width="1"/><path d="M160,62 L160,12 A50,50 0 0 0 135,18.7 Z" stroke-width="1"/><path d="M160,62 L135,18.7 A50,50 0 0 0 116.7,37 Z" fill="#E0B400" fill-opacity="0.35" stroke-width="1"/><path d="M160,62 L116.7,37 A50,50 0 0 0 110,62 Z" stroke-width="1"/><path d="M160,62 L110,62 A50,50 0 0 0 116.7,87 Z" fill="#E0B400" fill-opacity="0.35" stroke-width="1"/><path d="M160,62 L116.7,87 A50,50 0 0 0 135,105.3 Z" stroke-width="1"/><path d="M160,62 L135,105.3 A50,50 0 0 0 160,112 Z" fill="#E0B400" fill-opacity="0.35" stroke-width="1"/><path d="M160,62 L160,112 A50,50 0 0 0 185,105.3 Z" stroke-width="1"/><path d="M160,62 L185,105.3 A50,50 0 0 0 203.3,87 Z" fill="#E0B400" fill-opacity="0.35" stroke-width="1"/><path d="M160,62 L203.3,87 A50,50 0 0 0 210,62 Z" stroke-width="1"/><circle cx="160" cy="62" r="50" class="u" stroke-width="2"/></g><g data-step="2"><path d="M82.9,135 L70,183.3 A50,50 0 0 0 95.9,183.3 Z" fill="#E0B400" fill-opacity="0.35" stroke-width="1"/><path d="M95.9,185 L82.9,136.7 A50,50 0 0 1 108.8,136.7 Z" stroke-width="1"/><path d="M108.8,135 L95.9,183.3 A50,50 0 0 0 121.8,183.3 Z" fill="#E0B400" fill-opacity="0.35" stroke-width="1"/><path d="M121.8,185 L108.8,136.7 A50,50 0 0 1 134.7,136.7 Z" stroke-width="1"/><path d="M134.7,135 L121.8,183.3 A50,50 0 0 0 147.6,183.3 Z" fill="#E0B400" fill-opacity="0.35" stroke-width="1"/><path d="M147.6,185 L134.7,136.7 A50,50 0 0 1 160.6,136.7 Z" stroke-width="1"/><path d="M160.6,135 L147.6,183.3 A50,50 0 0 0 173.5,183.3 Z" fill="#E0B400" fill-opacity="0.35" stroke-width="1"/><path d="M173.5,185 L160.6,136.7 A50,50 0 0 1 186.5,136.7 Z" stroke-width="1"/><path d="M186.5,135 L173.5,183.3 A50,50 0 0 0 199.4,183.3 Z" fill="#E0B400" fill-opacity="0.35" stroke-width="1"/><path d="M199.4,185 L186.5,136.7 A50,50 0 0 1 212.4,136.7 Z" stroke-width="1"/><path d="M212.4,135 L199.4,183.3 A50,50 0 0 0 225.3,183.3 Z" fill="#E0B400" fill-opacity="0.35" stroke-width="1"/><path d="M225.3,185 L212.4,136.7 A50,50 0 0 1 238.2,136.7 Z" stroke-width="1"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="64" y="165" text-anchor="end">r</text><text x="154.1" y="203">base ≈ half of 2πr = πr</text></g></g><g data-step="3"><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="160" y="232">area ≈ base × height = πr × r = πr²</text></g></g></svg>
step: **Cut** the circle into 12 equal slices; half are shaded.
step: **Lay them head to tail**, shaded ones pointing up. The top and bottom edges are each half the circumference, $\pi r$; the slanting sides are radii, $r$.
step: **Thinner slices** make the edges straighter: the shape becomes a parallelogram of base $\pi r$ and height $r$, so the area is $\pi r^2$.
```

:::formula Area of a circle
$$A=\pi r^2=\tfrac12\times C\times r$$
:::

:::tip Radius, not diameter
If a question gives the **diameter** or the **circumference**, find $r$ first ($r=\tfrac d2$, $r=\tfrac{C}{2\pi}$). Squaring the diameter makes the area four times too big.
:::

```ng-numerical
id: circle-area-from-c
title: Area from the circumference
question: A circular garden has a boundary {{C}} m long. Find its area (use π = 22/7).
var: C | 22 | 132 | 22
let: r = C*7/44
answer: 22/7*r*r
unit: m²
dp: 1
tol: 1
step: $r=\dfrac{C}{2\pi}=\dfrac{ {{C}}\times7}{44}={{r}}$ m
step: $A=\pi r^2=\tfrac{22}{7}\times{{r}}^2=$ **{{22/7*r*r:1}} m²**
```

<aside class="side-note admin-link"><b>Watch on YouTube:</b> <a href="https://www.youtube.com/watch?v=WUvTyaaNkzM">The essence of calculus (first minutes: area of a circle from rings)</a> · 3Blue1Brown. The opening shows a circle cut into thin rings that unroll into a triangle. Watch the first part, then redraw the rings-to-triangle picture on paper and read πr² off it. <i>Opens YouTube in a new tab.</i></aside>

**In one breath:** For every shape, perimeter² ÷ area is fixed; for a circle it is $4\pi$. Slices laid head to tail make a parallelogram of base $\pi r$ and height $r$, so $A=\pi r^2$.

## Sectors and segments

A **[[sector]]** is the slice between two radii and the arc joining them; a **[[segment of a circle|segment-of-a-circle]]** is the part between a chord and its arc. By the same symmetry as for arcs, a semicircular disc is half the circle's area and a quadrant a quarter, and a sector with angle $\theta$ is $\tfrac{\theta}{360}$ of it.

:::formula Area of a sector
$$\text{area}=\pi r^2\times\frac{\theta}{360^\circ}$$
:::

```ng-figure
id: sector-segment
title: Sector and segment
svg:
<svg viewBox="0 0 310 200" role="img" aria-label="A circle with sector OAB and, shaded darker, the segment between chord AB and the arc" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M110,110 L185.2,82.6 L96.1,31.2 Z" fill="currentColor" fill-opacity="0.08" stroke="none"/><path d="M185.2,82.6 A80,80 0 0 0 96.1,31.2 Z" fill="#E0B400" fill-opacity="0.4" stroke="none"/><circle cx="110" cy="110" r="80" class="u"/><path d="M185.2,82.6 L110,110 L96.1,31.2" stroke-width="2"/><path d="M185.2,82.6 L96.1,31.2" stroke-width="1.5" stroke-dasharray="4 3"/><circle cx="110" cy="110" r="2.5" fill="currentColor" stroke="none"/><circle cx="185.2" cy="82.6" r="2.5" fill="currentColor" stroke="none"/><circle cx="96.1" cy="31.2" r="2.5" fill="currentColor" stroke="none"/><path d="M126.9,103.8 A18,18 0 0 0 106.9,92.3" stroke-width="1"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="200.5" y="82.5">A</text><text x="94" y="17.4">B</text><text x="104" y="128">O</text><text x="124" y="89.8">θ</text><text x="212" y="150" text-anchor="start">sector OAB =</text><text x="212" y="166" text-anchor="start">triangle OAB</text><text x="212" y="182" text-anchor="start">+ segment</text></g></svg>
caption: Sector OAB = triangle OAB + segment. So segment = sector − triangle.
part: 145.7, 77.9 | Sector OAB | Two radii and the arc: θ/360 of πr².
part: 129.2, 38.5 | Segment | Between chord AB and the arc: sector minus triangle OAB.
```

```ng-draw
id: draw-sector-segment
title: Draw a sector and shade its segment
svg: ref: notes#sector-segment
time: 3
```

:::skeleton Minor segment (3 marks)
**Given:** $r=12$ cm, $\theta=60^\circ$ (use π = 3.14, √3 = 1.73).<br>**To find:** area of the minor segment.

Sector $=3.14\times144\times\tfrac{60}{360}=75.36$ cm²

Triangle OAB is equilateral (OA = OB, 60°): $\tfrac{\sqrt3}{4}\times144=62.28$ cm²

Segment $=75.36-62.28$

$\boxed{13.08\text{ cm}^2}$
:::

:::tip Segment is not sector
A **segment** needs the triangle taken away. The **major** sector or segment is the whole circle minus the minor one.
:::

```ng-numerical
id: sector-fresh
title: Area of a sector
question: Find the area of a sector of radius {{r}} cm with angle {{t}}° (use π = 3.14).
var: r | 3 | 15 | 1
var: t | 30 | 150 | 15
answer: 3.14*r*r*t/360
unit: cm²
dp: 2
tol: 1
step: Area $=3.14\times{{r}}^2\times\dfrac{ {{t}} }{360}$
step: $=$ **{{3.14*r*r*t/360:2}} cm²**
```

**In one breath:** A sector with angle $\theta$ has area $\tfrac{\theta}{360}\pi r^2$. A segment is the sector minus the triangle on the chord; the major part is the whole circle minus the minor part.

## Going further (enrichment, not assessed)

The book's starred problems are puzzles to enjoy, not exam content. A few ideas worth trying on paper:

- **Polygons in a circle.** A regular hexagon inside a circle of radius $r$ covers $\tfrac{3\sqrt3}{2\pi}\approx83\%$ of it, a square $\tfrac{2}{\pi}\approx64\%$, an equilateral triangle $\tfrac{3\sqrt3}{4\pi}\approx41\%$. Why is the hexagon's share exactly twice the triangle's?
- **The ring between two [[concentric]] circles.** If a chord of the big circle of length $l$ just touches the small one, the ring has area $\tfrac{\pi l^2}{4}$, whatever the two radii are.
- **Semicircles on a right triangle.** The semicircle on the hypotenuse equals the two on the legs together, because each area is $\tfrac{\pi}{8}\times\text{side}^2$ and the Baudhāyana–Pythagoras theorem adds the squares.
- **Cutting and rearranging.** Any two polygons of equal area can be cut into pieces that rearrange from one into the other (a theorem from the 1830s); try a triangle into a rectangle.

```ng-explain
id: ring-area
prompt: In three lines, show why the ring between two concentric circles has area πl²/4 when a chord of length l of the big circle just touches the small circle.
lines: 3
answer: The radius to the touching point meets the chord at right angles and halves it. So R² − r² = (l/2)². The ring's area is πR² − πr² = π(l/2)² = πl²/4.
```

**In one breath:** Starred problems are for enjoyment: polygons inside circles, rings, semicircles on a right triangle and cutting shapes apart all come back to $\pi r^2$, half base × height and the Baudhāyana–Pythagoras theorem.

# Ch 14 · Math of Space: Surface Area and Volume

Every solid object asks two different questions. **How much skin does it have?** That is its surface area: the paper to wrap it, the paint to cover it, the tin to make it. **How much space is inside it?** That is its volume: the water it holds, the clay it took, the air it traps. This chapter answers both questions for cuboids, cylinders, cones, pyramids and spheres, and keeps asking one thing: **wrap it or fill it, and how do the two change as the shape changes?**

:::tip You need from earlier
- **Area of a rectangle, triangle and circle** (Class 7–8, Chapter 6): $lw$, $\tfrac12bh$, $\pi r^2$.
- **Circumference and sectors** (Chapter 6): $C=2\pi r$; a sector of angle $\theta$ has area $\tfrac{\theta}{360}\pi r^2$.
- **The Baudhāyana–Pythagoras theorem** (Class 7–8, Chapter 9): in a right triangle, hypotenuse² = sum of the squares of the legs.
- **Cubes and cube roots** (Class 8): $4^3=64$ and $\sqrt[3]{64}=4$; percentages (Chapter 10).
:::

**Where this goes next:** Class 10 Chapter 12, *Surface Areas and Volumes* (solids joined together, melted and recast); in Class 12 calculus proves the $\tfrac13$ of the cone and the $\tfrac43$ of the sphere that we will only check here.

## Wrap it or fill it?

A gift box 30 cm long, 20 cm wide and 10 cm tall needs about 2 200 cm² of paper to wrap, and it holds 6 000 cm³. Two numbers, two units, two jobs. The [[surface area|surface-area]] is counted in **square** units (cm², m²); [[volume|volume]] is counted in **cubic** units (cm³, m³).

<aside class="discovery"><span class="discovery__kicker">Discovery · Syracuse, 75 BCE</span><b class="discovery__title">The tomb with a sphere and a cylinder</b><p>Archimedes (died 212 BCE) asked that his tomb be marked with a sphere inside a cylinder, the result he was proudest of. More than a hundred years later the Roman writer Cicero, then an official in Sicily, searched for it, found it overgrown with thorns, and knew it by that carving.</p><p class="discovery__why"><b>Why it matters here:</b> the sphere has exactly two-thirds of the cylinder's volume and of its whole surface; you will check both in this chapter.</p></aside>

Your body cares about this difference too. A newborn baby has far more skin for each kilogram of body than an adult, so it loses heat faster; that is why babies are wrapped up even when grown-ups feel warm. Small things have a lot of skin for their size, a fact that will keep returning.

```ng-fill
id: wrap-or-fill
title: Surface area or volume?
cols: The job | Which one?
row: Tin sheet to make a can | [[surface area]]
row: Water a tank can store | [[volume]]
row: Paint for the walls of a room | [[surface area]]
row: Sand needed to fill a pit | [[volume]]
```

**In one breath:** Surface area measures the skin of a solid in square units; volume measures the space inside in cubic units. Every problem in this chapter is asking for one or the other, so decide which before you start.

## Cuboids: six rectangles in three pairs

A [[cuboid|cuboid]] is a box: six rectangular faces, described by its length $l$, width $w$ and height $h$. Cut along some edges and flatten it, and you get its **[[net|net]]**: six rectangles that fold back into the box.

```ng-figure
id: cuboid-net
title: The net of a cuboid
svg:
<svg viewBox="0 0 300 190" role="img" aria-label="Net of a cuboid: a cross of six rectangles, top and bottom l by w, front and back l by h, two sides w by h" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="20" y="66" width="40" height="50"/><rect x="60" y="66" width="100" height="50"/><rect x="160" y="66" width="40" height="50"/><rect x="200" y="66" width="100" height="50"/><rect x="60" y="26" width="100" height="40"/><rect x="60" y="116" width="100" height="40"/><rect x="60" y="66" width="100" height="50" class="uf" fill-opacity="0.18" stroke="none"/><g fill="currentColor" stroke="none"><text x="40" y="87" font-size="10" text-anchor="middle">side</text><text x="110" y="87" font-size="10" text-anchor="middle">front</text><text x="180" y="87" font-size="10" text-anchor="middle">side</text><text x="250" y="87" font-size="10" text-anchor="middle">back</text><text x="110" y="42" font-size="10" text-anchor="middle">top</text><text x="110" y="132" font-size="10" text-anchor="middle">bottom</text><text x="110" y="20" font-size="12" text-anchor="middle" font-style="italic">l</text><text x="52" y="50" font-size="12" text-anchor="middle" font-style="italic">w</text><text x="12" y="95" font-size="12" text-anchor="middle" font-style="italic">h</text></g></svg>
caption: Opposite faces are equal, so the six faces come in three pairs: $lw$, $lh$, $wh$.
part: 142, 50 | Top (and bottom) | Two faces of area $lw$.
part: 78, 107 | Front (and back) | Two faces of area $lh$.
part: 180, 112 | Side (two of them) | Two faces of area $wh$.
```

Adding the pairs gives the **[[total surface area|total-surface-area]]**:

:::formula Total surface area of a cuboid
$\text{TSA}=2(lw+wh+hl)$
:::

For the gift box: $2(30\times20+20\times10+10\times30)=2(600+200+300)=2200$ cm².

A [[cube|cube]] has all edges equal to $a$, so its six faces are equal squares: $\text{TSA}=6a^2$.

:::tip An open tank has five faces
A tank or a box **without a lid** loses one $lw$ face: area $=lw+2(lh+wh)$. Read the question for "open" before you double everything.
:::

```ng-draw
id: draw-cuboid-net
title: Draw the net of a cuboid and label every face
svg: ref: notes#cuboid-net
time: 4
```

```ng-numerical
id: cuboid-tsa
title: Paper to wrap a box
question: A box is {{l}} cm long, {{w}} cm wide and {{h}} cm high. How much paper covers it exactly?
var: l | 6 | 15 | 1
var: w | 3 | 8 | 1
var: h | 2 | 6 | 1
answer: 2*(l*w + w*h + h*l)
unit: cm²
dp: 0
tol: 1
step: $\text{TSA}=2(lw+wh+hl)$
step: $=2({{l*w}}+{{w*h}}+{{h*l}})=$ **{{2*(l*w+w*h+h*l):0}} cm²**
```

**In one breath:** A cuboid's six faces come in three equal pairs, so its total surface area is $2(lw+wh+hl)$; a cube's is $6a^2$. An open box has one face fewer.

## Volume: counting unit cubes

A **unit cube** is 1 cm (or 1 m) on every edge; its volume is one **[[cubic unit|cubic-unit]]**. The volume of a cuboid is the number of unit cubes that fit inside it. A 4 × 3 × 2 box holds 4 × 3 = 12 cubes in its bottom layer, and there are 2 layers: 24 cubes.

Another way to see it: a cuboid is a pile of thin rectangular sheets, like a pack of cards. Each sheet has the area of the base, $lw$, and the pile is $h$ tall.

:::formula Volume of a cuboid and a cube
$V=lwh=\text{area of base}\times\text{height}$<br>
Cube: $V=a^3$, $\text{TSA}=6a^2$
:::

The **cube numbers** 1, 8, 27, 64, 125, … are the volumes of cubes of side 1, 2, 3, 4, 5, …; going back is the **[[cube root|cube-root]]**: $\sqrt[3]{125}=5$.

**Same volume, different skin.** These three boxes each hold 64 cm³:

```ng-fill
id: same-volume-boxes
title: Three boxes of 64 cm³
cols: Box (cm) | Total surface area (cm²)
row: 4 × 4 × 4 | [[96]]
row: 8 × 4 × 2 | [[112]]
row: 16 × 4 × 1 | [[168]]
```

The cube wraps its 64 cm³ in the least paper; the flat slab exposes the most. That is why packaging tends towards cubes, and why a radiator or a fish's gills are flat and thin: they *want* a lot of surface.

```ng-mnemonic
id: every-pair-twice
title: Total surface area of a cuboid
trick: **Every pair, twice**
meaning: Multiply each pair of edges ($lw$, $wh$, $hl$), add the three products, then double.
prompt: How do you get the total surface area of a cuboid from l, w and h?
```

**In one breath:** Volume counts unit cubes: $V=lwh$, or base area × height; a cube has $V=a^3$. Boxes with the same volume can have very different surface areas, and the cube has the least.

## Packing boxes and cutting cubes

**How many small boxes fit?** Count along each edge, then multiply. A cubical crate of side 2 m holds cubes of side 25 cm: $200\div25=8$ along each edge, so $8\times8\times8=512$ cubes.

:::tip Count along the edges, not by volume alone
A shelf 100 × 45 × 30 cm takes 20-cm cubes only $5\times2\times1=10$ at a time, though the volumes give $135000\div8000=16.9$. Dividing volumes works only when every edge divides exactly.
:::

**Joining hides faces.** Two 4-cm cubes glued end to end make an 8 × 4 × 4 cuboid: $2(32+16+32)=160$ cm², not $2\times96=192$; the two glued faces (32 cm²) are now inside.

**Cutting shows new faces.** Cut a 3-cm cube into 1-cm cubes: the volume stays 27 cm³, but the surface jumps from 54 cm² to $27\times6=162$ cm², three times as much. This is why you chew food (more surface for digestion to work on), why crushed ice melts faster than a block, and why your lungs divide air into hundreds of millions of tiny sacs with a total surface of tens of square metres.

**Three faces at a corner.** If the faces meeting at one corner have areas 12, 20 and 15 cm², then $(lw)(wh)(hl)=(lwh)^2=3600$, so $V=\sqrt{3600}=60$ cm³.

```ng-fill
id: cut-cube
title: A 6-cm cube cut into 2-cm cubes
cols: Quantity | Value
row: Number of small cubes | [[27]]
row: Total surface of the small cubes | [[648 cm²]]
row: Surface of the big cube | [[216 cm²]]
```

**In one breath:** To pack, count how many fit along each edge and multiply. Joining solids hides faces; cutting a solid keeps its volume but multiplies its surface.

## Litres, cubic metres and the school pool

Liquids are measured in [[litres|litre]], and the bridge is

:::formula Litres and cubic units
$1\ \text{L}=1000\ \text{cm}^3$, $\ 1\ \text{m}^3=1000\ \text{L}$<br>
$1\ \text{ft}^3\approx28.3\ \text{L}$
:::

An adult's blood is about 5 L, that is 5 000 cm³: a cube about 17 cm on a side.

**Which pool should the school build?** Plan A is 25 m × 10 m and 2 m deep; plan B is 50 m × 8 m and 1.2 m deep.

:::skeleton Compare two pools
**Water:** A: $25\times10\times2=500$ m³ $=500\,000$ L; B: $50\times8\times1.2=480$ m³.<br>
**Tiles (open top):** A: $250+2(25\times2+10\times2)=390$ m²; B: $400+2(50\times1.2+8\times1.2)=539.2$ m².<br>
**Decide:** almost the same water, but B needs about 150 m² more tiles and more land; it is shallower, which suits younger swimmers.
$$\boxed{\text{It depends on what you value}}$$
:::

A real choice weighs volume (water, cost of filling), surface (tiles, land) and depth (safety). Mathematics tells you the numbers; you still choose.

```ng-numerical
id: tank-litres
title: How many litres does the tank hold?
question: A tank is {{l}} m long, {{w}} m wide and {{h}} m deep. How many litres does it hold when full?
var: l | 1.5 | 3 | 0.5
var: w | 1 | 2 | 0.5
var: h | 1 | 2 | 0.5
answer: l*w*h*1000
unit: L
dp: 0
tol: 1
step: $V={{l}}\times{{w}}\times{{h}}={{l*w*h}}$ m³
step: $\times1000$: **{{l*w*h*1000:0}} L**
```

**In one breath:** One litre is 1 000 cm³ and one cubic metre is 1 000 L. Real design questions balance volume, surface and shape, so compute both before choosing.

## The right circular cylinder

A [[cylinder|cylinder]] has two equal circular ends joined by a curved surface. In a **right** circular cylinder the axis is [[perpendicular|perpendicular]] to the base (a pipe, a can); a cylinder leaning sideways, like a stack of coins pushed over, is **[[oblique|oblique]]**. We study right cylinders only.

A **[[cross-section|cross-section]]** is the shape of a very thin slice. Slice a cylinder parallel to its base and you get a circle; slice along its axis and you get a rectangle. A CT or MRI scan shows the body as a stack of such slices.

Cut the [[curved surface|curved-surface-area]] along a straight line and unroll it: it becomes a rectangle, as long as the rim ($2\pi r$) and as tall as the cylinder ($h$).

```ng-figure
id: cylinder-unrolled
title: Unrolling a cylinder
svg:
<svg viewBox="0 0 330 175" role="img" aria-label="A cylinder cut along a straight line and unrolled into a rectangle of width 2πr and height h" fill="none" stroke="currentColor" stroke-width="1.5"><ellipse cx="62" cy="44" rx="40" ry="11"/><path d="M22,44 V150 M102,44 V150"/><path d="M22,150 A40,11 0 0 0 102,150"/><path d="M22,150 A40,11 0 0 1 102,150" stroke-dasharray="3 3" stroke-width="1"/><path d="M62,44 H102" stroke-width="1"/><circle cx="62" cy="44" r="2" fill="currentColor" stroke="none"/><path d="M22,44 V150" class="u" stroke-width="2.5"/><path d="M118,97 H140 M134,92 L140,97 L134,102" stroke-width="1.2"/><rect x="150" y="44" width="150" height="106" class="uf" fill-opacity="0.15"/><path d="M150,44 V150" class="u" stroke-width="2.5"/><g fill="currentColor" stroke="none"><text x="82" y="39" font-size="12" text-anchor="middle" font-style="italic">r</text><text x="13" y="100" font-size="12" text-anchor="middle" font-style="italic">h</text><text x="225" y="166" font-size="10" text-anchor="middle">2πr (once round the rim)</text><text x="312" y="100" font-size="12" text-anchor="middle" font-style="italic">h</text><text x="225" y="90" font-size="10" text-anchor="middle">curved surface</text><text x="225" y="103" font-size="10" text-anchor="middle">opened out</text><text x="129" y="86" font-size="9" text-anchor="middle">cut</text></g></svg>
caption: The curved surface opens into a rectangle $2\pi r$ wide and $h$ tall.
part: 80, 125 | Curved surface | The part that unrolls; the ends are separate circles.
part: 40, 45 | Circular top | Area $\pi r^2$; a closed can has two.
part: 272, 132 | The same surface as a rectangle | Width $2\pi r$, height $h$, so area $2\pi rh$.
```

:::formula Cylinder of radius r and height h
Curved surface: $\text{CSA}=2\pi rh$<br>
Closed both ends: $\text{TSA}=2\pi r(h+r)$<br>
Open at one end: $2\pi rh+\pi r^2$<br>
Volume: $V=\pi r^2h$
:::

The volume is base area × height again: a cylinder is a stack of thin round rotis.

:::skeleton A pencil stand, open at the top, r = 4 cm, h = 10.5 cm (π = 22/7)
**Sheet:** $2\pi rh+\pi r^2=264+50.3=314.3$ cm²<br>
**Holds:** $\pi r^2h=\tfrac{22}{7}\times16\times10.5=528$ cm³
$$\boxed{314.3\ \text{cm}^2,\ 528\ \text{cm}^3}$$
:::

```ng-draw
id: draw-cylinder-unrolled
title: Draw a cylinder and its unrolled curved surface
svg: ref: notes#cylinder-unrolled
time: 3
```

```ng-numerical
id: cylinder-volume
title: Water in a cylindrical drum
question: A drum has radius {{r}} cm and height {{h}} cm. Find its volume in cm³ (use π = 3.14).
var: r | 10 | 30 | 2
var: h | 40 | 90 | 10
answer: 3.14*r^2*h
unit: cm³
dp: 0
tol: 1
step: $V=\pi r^2h=3.14\times{{r}}^2\times{{h}}$
step: $=$ **{{3.14*r^2*h:0}} cm³**, that is {{3.14*r^2*h/1000:1}} L
```

**In one breath:** A right cylinder unrolls into a rectangle $2\pi r$ by $h$, so its curved surface is $2\pi rh$; add $\pi r^2$ for each closed end. Its volume is base × height, $\pi r^2h$.

## Changing a cylinder

Most cylinder questions change $r$ or $h$ and ask what happens. Work with ratios, not full values:

- $r$ doubled, $h$ halved: CSA $2\pi(2r)(\tfrac h2)=2\pi rh$, **unchanged**; volume $\pi(2r)^2\tfrac h2=2\pi r^2h$, **doubled**. The radius is squared in the volume, so it matters more.
- Radii 3 : 4, heights 2 : 1: volumes $9\times2:16\times1=9:8$; curved surfaces $3\times2:4\times1=3:2$.
- **The largest cylinder cut from a cube** of edge $a$ has $r=\tfrac a2$, $h=a$: $V=\pi\tfrac{a^2}{4}a=\tfrac{\pi}{4}a^3$, about 79% of the cube.
- **Melting and recasting keeps the volume.** A cuboid of metal $22\times10\times7=1540$ cm³ makes rods of $r=1$ cm, $h=7$ cm, each $\tfrac{22}{7}\times1\times7=22$ cm³: $1540\div22=70$ rods.

**Which can uses the least metal?** Fix the volume and change the shape: a tall thin can and a flat wide one both waste metal. Slide the volume and find the lowest point of the total curve.

```ng-graph
id: best-can
title: Same volume, different cans: total metal against radius
x: radius r (cm) | 1 | 10
y: area (cm²) | 0 | 800
curve: Total area | min(800, 2*pi*x^2 + 2*V/x)
curve: Two ends | min(800, 2*pi*x^2)
curve: Curved side | min(800, 2*V/x)
slider: V | Volume (cm³) | 100 | 1000 | 10 | 330
preset: Soft-drink can | V=330
preset: One litre | V=1000
note: The ends grow and the side shrinks as the can gets wider. The total is least when the height equals the diameter (for 330 cm³: r ≈ 3.7 cm, h ≈ 7.5 cm, about 264 cm²).
```

```ng-fill
id: cylinder-ratios
title: Cylinder A has r = 2, h = 9; cylinder B has r = 3, h = 4
cols: Ratio A : B | Value
row: Curved surfaces | [[18 : 12 = 3 : 2]]
row: Volumes | [[36 : 36 = 1 : 1]]
```

**In one breath:** Compare cylinders by ratios: the radius counts twice in volume ($r^2$) but once in curved surface. Melting keeps volume, and for a fixed volume the can with height equal to diameter uses the least metal.

## Cones: a triangle spun round

Spin a right triangle about one of its legs and it sweeps out a right circular [[cone|cone]]: the leg you spin about becomes the height $h$, the other leg the radius $r$, and the [[hypotenuse|hypotenuse]] the **[[slant height|slant-height]]** $l$. By the Baudhāyana–Pythagoras theorem,

$$l^2=r^2+h^2$$

Cut the cone along a slant edge and unroll it: you get a [[sector|sector]] of a circle of radius $l$, whose arc is the rim of the base, $2\pi r$.

```ng-figure
id: cone-net
title: A cone and its unrolled surface
svg:
<svg viewBox="0 0 340 190" role="img" aria-label="A right circular cone with height h, slant height l and radius r, and its curved surface unrolled into a sector of radius l whose arc is 2πr" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M20,150 L70,22 L120,150"/><path d="M20,150 A50,12 0 0 0 120,150"/><path d="M20,150 A50,12 0 0 1 120,150" stroke-dasharray="3 3" stroke-width="1"/><path d="M70,22 V150 H120" stroke-dasharray="4 3" stroke-width="1"/><path d="M70,142 H78 V150" stroke-width="1"/><path d="M70,22 L120,150" class="u" stroke-width="2.5"/><path d="M245,24 L325.4,54.5 A86,86 0 0 1 164.6,54.5 Z" class="uf" fill-opacity="0.15"/><path d="M325.4,54.5 A86,86 0 0 1 164.6,54.5" stroke="#E0B400" stroke-width="2.5"/><path d="M245,24 L164.6,54.5" class="u" stroke-width="2.5"/><path d="M260.0,29.7 A16,16 0 0 1 230.0,29.7" stroke-width="1"/><path d="M134,90 H156 M150,85 L156,90 L150,95" stroke-width="1.2"/><g fill="currentColor" stroke="none"><text x="76" y="92" font-size="12" text-anchor="start" font-style="italic">h</text><text x="108" y="80" font-size="12" text-anchor="start" font-style="italic">l</text><text x="96" y="146" font-size="12" text-anchor="middle" font-style="italic">r</text><text x="245" y="54" font-size="11" text-anchor="middle">θ</text><text x="195" y="39" font-size="12" text-anchor="end" font-style="italic">l</text><text x="245" y="128" font-size="10" text-anchor="middle">arc = 2πr</text><text x="144" y="80" font-size="9" text-anchor="middle">unroll</text></g></svg>
caption: The curved surface is a sector of radius $l$ with arc $2\pi r$; its angle is $\theta=\tfrac{r}{l}\times360°$.
part: 106, 114 | Slant height l | From the apex to the rim: $l=\sqrt{r^2+h^2}$.
part: 44, 160 | Base circle, radius r | Area $\pi r^2$, added for the total surface.
part: 274, 105 | Arc of the sector | As long as the base rim, $2\pi r$.
```

Now cut the sector into many thin slices. Each is almost a triangle of height $l$ and a tiny base $b$, with area $\tfrac12bl$. The bases add up to the arc, $2\pi r$, so

$$\text{CSA}=\tfrac12(2\pi r)\,l=\pi rl$$

:::formula Cone of radius r, height h, slant height l
$l=\sqrt{r^2+h^2}$<br>
$\text{CSA}=\pi rl$, $\ \text{TSA}=\pi r(l+r)$
:::

```ng-derive
id: derive-cone-csa
title: Prove that the curved surface of a cone is πrl
prompt: Using the unrolled sector, show in two ways that the curved surface area of a cone is $\pi rl$: by thin triangles, and by the sector-area formula.
time: 6
check: The unrolled surface is a sector of radius $l$ whose arc equals the base rim $2\pi r$ | 1
check: Thin triangles: $\tfrac12(b_1+b_2+\dots)l=\tfrac12(2\pi r)l=\pi rl$ | 1
check: Sector: arc $\tfrac{\theta}{360}2\pi l=2\pi r$ gives $\tfrac{\theta}{360}=\tfrac rl$ | 1
check: Area $\tfrac{\theta}{360}\pi l^2=\tfrac rl\pi l^2=\pi rl$ | 1
```

:::tip l is not h
The curved surface uses the **slant** height $l$; the volume uses the **vertical** height $h$. If the question gives $h$, find $l=\sqrt{r^2+h^2}$ first.
:::

```ng-draw
id: draw-cone-net
title: Draw a cone, mark r, h and l, and draw its sector
svg: ref: notes#cone-net
time: 4
```

```ng-numerical
id: cone-csa
title: Card for a party cap
question: A conical cap has base radius {{r}} cm and height {{h}} cm. How much card makes its curved surface? (π = 3.14)
var: r | 3 | 9 | 1
var: h | 4 | 16 | 1
let: L = sqrt(r^2 + h^2)
answer: 3.14*r*L
unit: cm²
dp: 1
tol: 1
step: $l=\sqrt{ {{r}}^2+{{h}}^2 }={{L:2}}$ cm
step: $\text{CSA}=\pi rl=3.14\times{{r}}\times{{L:2}}=$ **{{3.14*r*L:1}} cm²**
```

**In one breath:** A cone is a right triangle spun about a leg, with $l^2=r^2+h^2$. Unrolled, its curved surface is a sector whose arc is $2\pi r$, so its area is $\pi rl$; add $\pi r^2$ for the base.

## The volume of a cone: one third, by salt

The volume of a cone is exactly one third of the cylinder with the same base and the same height:

:::formula Volume of a cone
$V=\tfrac13\pi r^2h=\tfrac13\times\text{base area}\times\text{height}$
:::

Why one third needs calculus (Class 12), but you can **see** it today. Make a paper cone with the same radius and height as a tin, fill it with fine salt and pour it in. Three cones fill the tin exactly. Or shape modelling clay into a cylinder, then reshape the same clay: it makes exactly three cones of that radius and height.

```ng-steps
id: three-cones
title: Three cones fill one cylinder
svg:
<svg viewBox="0 0 280 196" role="img" aria-label="A cone of salt poured three times fills a cylinder of the same radius and height" fill="none" stroke="currentColor" stroke-width="1.5"><g data-step="1"><ellipse cx="210.0" cy="40" rx="40.0" ry="9"/><path d="M170,40 V160 M250,40 V160"/><path d="M170,160 A40.0,9 0 0 0 250,160"/><path d="M40,160 L80,40 L120,160"/><path d="M40,160 A40,9 0 0 0 120,160"/><path d="M40,160 A40,9 0 0 1 120,160" stroke-dasharray="3 3" stroke-width="1"/></g><g data-step="1"><rect x="170" y="120" width="80" height="40" class="uf" fill-opacity="0.25" stroke="none"/><path d="M170,120 H250" stroke-width="1" stroke-dasharray="3 2"/><path class="flow u" d="M104,98 C140,60 150,60 190,126"/></g><g data-step="2"><rect x="170" y="80" width="80" height="40" class="uf" fill-opacity="0.35" stroke="none"/><path d="M170,80 H250" stroke-width="1" stroke-dasharray="3 2"/><path class="flow u" d="M104,86 C140,50 150,60 190,86"/></g><g data-step="3"><rect x="170" y="40" width="80" height="40" class="uf" fill-opacity="0.45" stroke="none"/><path d="M170,40 H250" stroke-width="1" stroke-dasharray="3 2"/><path class="flow u" d="M104,74 C140,40 150,60 190,46"/></g><g fill="currentColor" stroke="none"><text x="80" y="186" font-size="10" text-anchor="middle">cone (same r, same h)</text><text x="210" y="186" font-size="10" text-anchor="middle">cylinder</text><g data-step="1"><text x="262" y="124" font-size="12" text-anchor="start">⅓</text></g><g data-step="2"><text x="262" y="84" font-size="12" text-anchor="start">⅔</text></g><g data-step="3"><text x="262" y="48" font-size="11" text-anchor="start">full</text></g></g></svg>
step: **First cone of salt:** the cylinder is one third full.
step: **Second cone:** two thirds full.
step: **Third cone:** full to the brim, so $V_\text{cone}=\tfrac13V_\text{cylinder}=\tfrac13\pi r^2h$.
```

Archimedes, who first proved this, also found the sphere's formulas (next sections).

:::skeleton A 9-12-15 right triangle spun about the 12-cm side
**Given:** $r=9$ cm, $h=12$ cm (the leg we spin about is the height).<br>
**Volume:** $\tfrac13\pi\times81\times12=324\pi\approx1017.9$ cm³<br>
**Spun about the 9-cm side instead:** $r=12$, $h=9$: $\tfrac13\pi\times144\times9=432\pi$, a different cone.
$$\boxed{324\pi\approx1018\ \text{cm}^3}$$
:::

```ng-mnemonic
id: cone-third
title: Cone and cylinder
trick: **Three cones fill a can**
meaning: Same base, same height: cone $=\tfrac13$ cylinder, so $V=\tfrac13\pi r^2h$.
prompt: How is the volume of a cone related to the cylinder on the same base and height?
```

```ng-numerical
id: cone-volume
title: Volume of a cone
question: A cone has base radius {{r}} cm and height {{h}} cm. Find its volume (π = 3.14).
var: r | 2 | 10 | 1
var: h | 6 | 21 | 3
answer: 3.14*r^2*h/3
unit: cm³
dp: 1
tol: 1
step: $V=\tfrac13\pi r^2h=\tfrac13\times3.14\times{{r}}^2\times{{h}}$
step: $=$ **{{3.14*r^2*h/3:1}} cm³**
```

**In one breath:** A cone holds one third of the cylinder with the same base and height, $\tfrac13\pi r^2h$, as three cones of salt show. Which side is the height decides which cone you get.

## Pyramids

A [[pyramid|pyramid]] has a flat base (a triangle, a square, any closed shape) and every point of the base joined to one point outside its plane, the **[[apex|apex]]**. Egypt's great pyramids have square bases; mountains carved by glaciers from three or four sides, like the Shivling peak in Uttarakhand and the Matterhorn in the Alps, are natural pyramids.

<aside class="discovery"><span class="discovery__kicker">Discovery · Egypt, c. 1850 BCE</span><b class="discovery__title">A pyramid with its top cut off</b><p>The Moscow Mathematical Papyrus, a scribe's roll of worked problems, finds the volume of a square pyramid with its top sliced off: base 4, top 2, height 6. The steps give 56, which is exactly right by the rule we still use.</p><p class="discovery__why"><b>Why it matters here:</b> people building in stone needed the one-third rule for pyramids almost four thousand years ago.</p></aside>

The volume rule is the cone's rule, for any base:

:::formula Volume of a pyramid
$V=\tfrac13\times\text{base area}\times\text{height}$
:::

A cone is simply a pyramid with a round base. There is no special surface formula: **add the areas of the faces**.

```ng-figure
id: square-pyramid
title: A square pyramid
svg:
<svg viewBox="0 0 250 186" role="img" aria-label="A square pyramid with its apex, its height h from the apex to the centre of the base, and the slant height s of a face" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M36,160 L176,160 L222,122"/><path d="M222,122 L82,122 L36,160" stroke-dasharray="3 3" stroke-width="1"/><path d="M129,24 L36,160 M129,24 L176,160 M129,24 L222,122"/><path d="M129,24 L82,122" stroke-dasharray="3 3" stroke-width="1"/><path d="M129,24 L129.0,141.0" class="u" stroke-dasharray="5 3" stroke-width="2"/><path d="M129,24 L106.0,160" stroke="#E0B400" stroke-width="2"/><circle cx="129.0" cy="141.0" r="2" fill="currentColor" stroke="none"/><circle cx="129" cy="24" r="2.5" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none"><text x="139" y="20" font-size="10" text-anchor="start">apex</text><text x="137" y="108" font-size="12" text-anchor="start" font-style="italic">h</text><text x="108" y="92" font-size="12" text-anchor="end" font-style="italic">s</text><text x="106" y="176" font-size="10" text-anchor="middle">base edge a</text></g></svg>
caption: The height $h$ goes from the apex straight down to the centre of the base; the slant height $s$ runs down the middle of a face.
part: 129, 77 | Height h | Used in the volume $\tfrac13\times$ base $\times h$.
part: 112, 126 | Slant height s of a face | The height of each triangular face, for the surface.
part: 196, 141 | Square base, side a | Area $a^2$; it is the base in the volume rule.
```

:::skeleton Square pyramid, base 10 m, height 12 m
**Slant height of a face:** half the base is 5, so $s=\sqrt{12^2+5^2}=13$ m.<br>
**Four triangles:** $4\times\tfrac12\times10\times13=260$ m²; with the base, $260+100=360$ m².<br>
**Volume:** $\tfrac13\times100\times12=400$ m³
$$\boxed{360\ \text{m}^2,\ 400\ \text{m}^3}$$
:::

The Great Pyramid of Giza (base about 230 m, first built about 146.6 m high) holds roughly $\tfrac13\times230.3^2\times146.6\approx2.6$ million m³ of stone.

```ng-fill
id: pyramid-check
title: Square pyramid, base 6 cm, height 4 cm
cols: Quantity | Value
row: Slant height of a face | [[5 cm]]
row: Area of the four faces | [[60 cm²]]
row: Volume | [[48 cm³]]
```

**In one breath:** Any pyramid, whatever its base, has volume $\tfrac13$ × base area × height; a cone is a pyramid with a circular base. Its surface is just the sum of its faces, using the slant height of each triangle.

## Spheres: Archimedes' favourite

A circle is every point of a plane at distance $r$ from a centre; a [[sphere|sphere]] is every point **in space** at distance $r$ from a centre, the same [[locus|locus]] idea in three dimensions. Spin a circle about a [[diameter|diameter]] and it sweeps out a sphere.

Archimedes fitted the sphere into the cylinder that just holds it: radius $r$, height $2r$. He proved that the sphere's surface equals that cylinder's **curved** surface: $2\pi r\times2r=4\pi r^2$.

```ng-figure
id: sphere-in-cylinder
title: The sphere and its hat box
svg:
<svg viewBox="0 0 230 200" role="img" aria-label="A sphere of radius r fitting exactly inside a cylinder of radius r and height 2r" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="110" cy="105" r="60" class="uf" fill-opacity="0.12"/><circle cx="110" cy="105" r="60" class="u" stroke-width="2"/><ellipse cx="110" cy="105" rx="60" ry="13" stroke-dasharray="3 3" stroke-width="1"/><ellipse cx="110" cy="45" rx="60" ry="11"/><path d="M50,45 V165 M170,45 V165"/><path d="M50,165 A60,11 0 0 0 170,165"/><path d="M50,165 A60,11 0 0 1 170,165" stroke-dasharray="3 3" stroke-width="1"/><path d="M110,105 L153,62" stroke-width="1"/><circle cx="110" cy="105" r="2" fill="currentColor" stroke="none"/><path d="M184,45 V165 M180,45 H188 M180,165 H188" stroke-width="1"/><g fill="currentColor" stroke="none"><text x="130" y="75" font-size="12" text-anchor="middle" font-style="italic">r</text><text x="192" y="109" font-size="12" text-anchor="start" font-style="italic">2r</text><text x="110" y="195" font-size="10" text-anchor="middle">height 2r, radius r</text></g></svg>
caption: A sphere of radius $r$ in a cylinder of radius $r$ and height $2r$.
part: 146, 153 | Sphere: area 4πr² | Equal to the cylinder's curved surface.
part: 50, 150 | Cylinder side: area 2πr × 2r | Curved surface $2\pi r\times2r=4\pi r^2$.
part: 80, 35 | Lid: a circle, πr² | Two lids make the cylinder's total $6\pi r^2$.
```

:::formula Sphere of radius r
Surface area $=4\pi r^2$<br>
Volume $=\tfrac43\pi r^3$
:::

**Check it with string.** Wind a string tightly round a ball until it is covered, unwind it, and use it to fill circles of the ball's radius drawn on paper: it fills four of them. Four circles of area $\pi r^2$: $4\pi r^2$.

**Why the volume is $\tfrac43\pi r^3$.** Cover the sphere with tiny patches and join each to the centre: the sphere is now a crowd of thin cones (really pyramids), all of height $r$. Their volumes add to $\tfrac13\times(\text{all the bases})\times r=\tfrac13\times4\pi r^2\times r=\tfrac43\pi r^3$.

<aside class="discovery"><span class="discovery__kicker">Discovery · China, c. 500 CE</span><b class="discovery__title">Zu Geng weighs the sphere by slices</b><p>The old Chinese rule for a ball's volume was wrong, as Liu Hui had pointed out. Zu Geng, son of the astronomer Zu Chongzhi, fixed it with a principle: two solids whose slices at every height have equal areas have equal volumes. Europe met the same idea with Cavalieri in 1635.</p><p class="discovery__why"><b>Why it matters here:</b> thinking in thin slices is how we found the volumes of cuboids, cylinders and the sphere in this chapter.</p></aside>

```ng-derive
id: derive-sphere-two-thirds
title: Show that a sphere is two-thirds of its cylinder
prompt: A sphere of radius $r$ fits exactly in a cylinder. Show that its volume is $\tfrac23$ of the cylinder's volume, and its surface is $\tfrac23$ of the cylinder's total surface.
time: 5
check: The cylinder has radius $r$ and height $2r$ | 1
check: Volumes: $\tfrac43\pi r^3\div(\pi r^2\cdot2r)=\tfrac43\div2=\tfrac23$ | 1
check: Cylinder TSA: $2\pi r(2r)+2\pi r^2=6\pi r^2$ | 1
check: Surfaces: $4\pi r^2\div6\pi r^2=\tfrac23$ | 1
```

```ng-mnemonic
id: one-two-three
title: Cone, sphere, cylinder
trick: **1 : 2 : 3**
meaning: Cone, sphere and cylinder of radius $r$ and height $2r$ have volumes $\tfrac23\pi r^3$, $\tfrac43\pi r^3$, $2\pi r^3$.
prompt: What is the ratio of the volumes of a cone, sphere and cylinder with radius r and height 2r?
```

<aside class="side-note"><b>Side note:</b> Archimedes' result makes a famous map. Push every point of the globe straight out sideways onto a cylinder touching the equator, then unroll it: each country keeps its true area (Lambert drew such a map in 1772), though shapes near the poles are squashed flat.</aside>

Making maps like this is called a **[[map projection|map-projection]]**.

```ng-draw
id: draw-sphere-in-cylinder
title: Draw a sphere in its cylinder and mark r and 2r
svg: ref: notes#sphere-in-cylinder
time: 3
```

```ng-numerical
id: sphere-area
title: Leather for a ball
question: A ball has radius {{r}} cm. How much leather covers it? (π = 3.14)
var: r | 3 | 12 | 0.5
answer: 4*3.14*r^2
unit: cm²
dp: 1
tol: 1
step: $A=4\pi r^2=4\times3.14\times{{r}}^2$
step: $=$ **{{4*3.14*r^2:1}} cm²**
```

<aside class="side-note admin-link"><b>Watch on YouTube:</b> <a href="https://www.youtube.com/watch?v=GNcFjFmqEc8">But why is a sphere's surface area four times its shadow?</a> · 3Blue1Brown. Why the surface of a sphere is 4πr², four times its circular shadow. Pause at the first picture and sketch it on paper before he explains. <i>Opens YouTube in a new tab.</i></aside>

**In one breath:** A sphere's surface equals the curved surface of the cylinder that holds it, $4\pi r^2$, and its volume, $\tfrac43\pi r^3$, is two-thirds of that cylinder. Cone : sphere : cylinder = 1 : 2 : 3.

## Hemispheres and domes

Cut a sphere through its centre and you get two **[[hemispheres|hemisphere]]**: each has a curved surface (half the sphere's) and a flat circular base. Bowls, domes, igloos and planetarium roofs are hemispheres; so are the Earth's northern and southern halves.

<figure class="fig">
<svg viewBox="0 0 220 148" role="img" aria-label="A hemisphere of radius r: a curved dome on a flat circular base" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M30,100 A80,80 0 0 1 190,100" class="u" stroke-width="2"/><ellipse cx="110" cy="100" rx="80" ry="16"/><path d="M110,100 H190" stroke-width="1"/><circle cx="110" cy="100" r="2" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none"><text x="150" y="94" font-size="12" text-anchor="middle" font-style="italic">r</text><text x="110" y="60" font-size="10" text-anchor="middle">curved: 2πr²</text><text x="110" y="136" font-size="10" text-anchor="middle">flat base: πr²</text></g></svg>
<figcaption>Hemisphere: the curved surface is half a sphere; the flat base is a circle.</figcaption>
</figure>

:::formula Hemisphere of radius r
Curved surface $=2\pi r^2$<br>
Total surface $=2\pi r^2+\pi r^2=3\pi r^2$<br>
Volume $=\tfrac23\pi r^3$
:::

:::tip Which surface?
A bowl (no lid) or a dome uses only the **curved** $2\pi r^2$; a solid hemisphere such as a paperweight shows both, $3\pi r^2$.
:::

:::skeleton A dome with base rim 44 m; paint costs ₹12 per m² (π = 22/7)
**Radius:** $2\pi r=44$, so $r=7$ m.<br>
**Curved surface:** $2\pi r^2=2\times\tfrac{22}{7}\times49=308$ m².<br>
**Cost:** $308\times12=₹3696$
$$\boxed{₹3696}$$
:::

A bowl of radius 7 cm holds $\tfrac23\times\tfrac{22}{7}\times343\approx718.7$ cm³, about 0.72 L.

```ng-numerical
id: bowl-capacity
title: How much soup fits in the bowl?
question: A hemispherical bowl has inner radius {{r}} cm. How many litres does it hold? (π = 3.14)
var: r | 7 | 21 | 3.5
answer: 2*3.14*r^3/3/1000
unit: L
dp: 2
tol: 2
step: $V=\tfrac23\pi r^3=\tfrac23\times3.14\times{{r}}^3={{2*3.14*r^3/3:1}}$ cm³
step: $\div1000$: **{{2*3.14*r^3/3/1000:2}} L**
```

**In one breath:** A hemisphere has curved surface $2\pi r^2$, total surface $3\pi r^2$ and volume $\tfrac23\pi r^3$. Use the curved part only for bowls and domes.

## Grow it k times

Make every length of a solid $k$ times as long. Every area is multiplied by $k^2$ and every volume by $k^3$, whatever the shape, because area has two lengths in it and volume three.

- Radius up 10%: $k=1.1$, volume $\times1.331$, **up 33.1%** (not 10%, not 30%).
- Radius up 30%: volume $\times2.197$, up almost 120%.
- Mars has about 0.53 of Earth's diameter: its surface is about $0.53^2\approx0.28$ of Earth's and its volume about $0.53^3\approx0.15$.
- Two balls of the same metal weigh 250 g and 2 000 g: volumes 1 : 8, so radii $1:\sqrt[3]{8}=1:2$.

```ng-graph
id: k-k2-k3
title: Lengths, areas and volumes as a solid grows
x: scale factor k | 0 | 3
y: times the original | 0 | 10
curve: length | x
curve: area | x^2
curve: volume | x^3
note: At k = 2 the area is 4 times and the volume 8 times. Below k = 1 everything shrinks, and volume shrinks fastest: small things have a lot of surface for their volume.
```

This is the surface-and-volume fact again: a mouse has far more skin per gram than an elephant, so it must eat often to stay warm.

```ng-mnemonic
id: line-square-cube
title: Scaling a solid by k
trick: **Line, square, cube**
meaning: Lengths × $k$, areas × $k^2$, volumes × $k^3$.
prompt: If every length of a solid is multiplied by k, what happens to its area and volume?
```

```ng-numerical
id: radius-percent
title: Radius up, volume up by how much?
question: The radius of a sphere is increased by {{p}}%. By what percentage does its volume increase?
var: p | 5 | 40 | 5
answer: ((1 + p/100)^3 - 1)*100
unit: %
dp: 1
tol: 1
step: $k=1+\tfrac{ {{p}} }{100}={{1+p/100}}$; volume $\times k^3={{(1+p/100)^3:4}}$
step: Increase $=$ **{{((1+p/100)^3-1)*100:1}}%**
```

**In one breath:** Scale every length by $k$ and areas grow by $k^2$, volumes by $k^3$. Percentage changes in radius are therefore magnified in volume.

## Guesstimates: guess, model, check

A **[[guesstimate|guesstimate]]** is a sensible estimate when exact data are missing. Different people get different answers; the reasoning is what is marked.

```ng-steps
id: guesstimate-method
title: Five moves for any guesstimate
step: **Guess first**: hundreds, thousands or millions?
step: **Model**: which shapes stand for the objects (a pot is a cylinder, a ball a sphere)?
step: **Assume**: write down every number you chose and why (size, how full, gaps).
step: **Calculate** with round numbers; keep powers of ten in view.
step: **Look back**: how close was the guess, and which assumption matters most?
```

**Glasses of lassi from a pot.** Pot: cylinder of radius 15 cm with lassi 30 cm deep: $\pi\times225\times30\approx21\,200$ cm³. Glass: radius 3.5 cm, height 10 cm, filled 80%: about 308 cm³. So roughly 69 glasses. Fill the glasses fuller and the answer falls.

**Balls in a box.** How many table-tennis balls (radius 2 cm) fit in a box 1 m on each side? Dividing volumes, $1\,000\,000\div33.5\approx29\,800$, is only an **[[upper bound|upper-bound]]**: balls leave gaps.

<figure class="fig">
<svg viewBox="0 0 230 124" role="img" aria-label="Balls in a square box: 16 in a grid, 18 when each row sits in the gaps of the row below" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="10" y="10" width="88" height="88" stroke-width="1"/><circle cx="21.0" cy="21.0" r="11"/><circle cx="21.0" cy="43.0" r="11"/><circle cx="21.0" cy="65.0" r="11"/><circle cx="21.0" cy="87.0" r="11"/><circle cx="43.0" cy="21.0" r="11"/><circle cx="43.0" cy="43.0" r="11"/><circle cx="43.0" cy="65.0" r="11"/><circle cx="43.0" cy="87.0" r="11"/><circle cx="65.0" cy="21.0" r="11"/><circle cx="65.0" cy="43.0" r="11"/><circle cx="65.0" cy="65.0" r="11"/><circle cx="65.0" cy="87.0" r="11"/><circle cx="87.0" cy="21.0" r="11"/><circle cx="87.0" cy="43.0" r="11"/><circle cx="87.0" cy="65.0" r="11"/><circle cx="87.0" cy="87.0" r="11"/><rect x="126" y="10" width="92" height="88" stroke-width="1"/><circle cx="137.0" cy="21.0" r="11" class="u"/><circle cx="159.0" cy="21.0" r="11" class="u"/><circle cx="181.0" cy="21.0" r="11" class="u"/><circle cx="203.0" cy="21.0" r="11" class="u"/><circle cx="148.0" cy="40.0" r="11" class="u"/><circle cx="170.0" cy="40.0" r="11" class="u"/><circle cx="192.0" cy="40.0" r="11" class="u"/><circle cx="137.0" cy="59.1" r="11" class="u"/><circle cx="159.0" cy="59.1" r="11" class="u"/><circle cx="181.0" cy="59.1" r="11" class="u"/><circle cx="203.0" cy="59.1" r="11" class="u"/><circle cx="148.0" cy="78.2" r="11" class="u"/><circle cx="170.0" cy="78.2" r="11" class="u"/><circle cx="192.0" cy="78.2" r="11" class="u"/><circle cx="137.0" cy="97.2" r="11" class="u"/><circle cx="159.0" cy="97.2" r="11" class="u"/><circle cx="181.0" cy="97.2" r="11" class="u"/><circle cx="203.0" cy="97.2" r="11" class="u"/><g fill="currentColor" stroke="none"><text x="54" y="116" font-size="10" text-anchor="middle">in a grid: 16</text><text x="172" y="116" font-size="10" text-anchor="middle">staggered: 18</text></g></svg>
<figcaption>The same box holds more balls when each row sits in the gaps of the row below.</figcaption>
</figure>

Stacked in a grid, each ball sits in its own 4-cm cube: $25\times25\times25=15\,625$ balls, filling $\tfrac{\pi}{6}\approx52\%$ of the box. Staggered rows do better.

<aside class="side-note"><b>Side note:</b> In 1611 Kepler guessed that the greengrocer's way of stacking oranges, about 74% full, is the best possible. It took until 1998 for Thomas Hales to prove it (published 2005), and a computer-checked proof was finished in 2014.</aside>

```ng-numerical
id: balls-grid
title: Balls stacked in a grid
question: A cubical box has inner side {{L}} cm. How many balls of diameter 4 cm fit when stacked in a grid?
var: L | 40 | 120 | 8
answer: (L/4)^3
dp: 0
tol: 1
step: Along each edge: ${{L}}\div4={{L/4}}$ balls
step: ${{L/4}}^3=$ **{{(L/4)^3:0}} balls**
```

**In one breath:** Guess, model with shapes, state assumptions, calculate roughly, then look back. Dividing volumes gives only an upper bound when the pieces leave gaps.

## Solids around us: the crow, the milk and the pen

**The thirsty crow.** A glass of radius 5 cm has water 14 cm deep; the crow can drink at 18 cm. It drops in marbles of radius 1 cm. The water must rise 4 cm, which takes $\pi\times25\times4=100\pi$ cm³; each marble pushes up $\tfrac43\pi$ cm³. So $100\pi\div\tfrac43\pi=75$ marbles.

**Milk for a school.** 1 200 glasses, each a cylinder of diameter 7 cm filled 10 cm high: $\pi\times3.5^2\times10\approx384.8$ cm³ each, so about 462 L.

**Ink in a refill.** A refill tube of inner radius 1.5 mm holds ink 10 cm long: $\pi\times0.15^2\times10\approx0.71$ cm³, less than a millilitre.

```ng-numerical
id: crow-marbles
title: How many marbles for the crow?
question: A glass of radius {{R}} cm must have its water raised by {{d}} cm using marbles of radius 1 cm. How many marbles? (Round up.)
var: R | 3 | 6 | 0.5
var: d | 2 | 6 | 1
answer: 3*R^2*d/4
dp: 1
tol: 1
step: Water to raise: $\pi R^2d=\pi\times{{R}}^2\times{{d}}$; one marble: $\tfrac43\pi$
step: $\dfrac{ \pi R^2d }{ \tfrac43\pi }=\tfrac34R^2d=$ **{{3*R^2*d/4:1}}**, so round up to the next whole marble
```

```ng-fill
id: formula-table
title: Every formula of the chapter
cols: Solid | Surface | Volume
row: Cuboid | [[2(lw + wh + hl)]] | [[lwh]]
row: Cylinder | [[2πrh (curved)]] | [[πr²h]]
row: Cone | [[πrl (curved)]] | [[⅓πr²h]]
row: Sphere | [[4πr²]] | [[⁴⁄₃πr³]]
row: Hemisphere | [[3πr² (total)]] | [[⅔πr³]]
```

**In one breath:** Real problems are the same formulas in disguise: water rising by the volume dropped in, many small containers from one big one, a thin tube as a cylinder. Name the shape, then choose surface or volume.

## Going further (enrichment, not assessed)

These ideas follow the book's starred questions; they deepen the chapter but are not examined.

- **Painted cube.** Paint a 5-cm cube and cut it into 1-cm cubes: 8 corner cubes have three painted faces, $12\times3=36$ have two, $6\times9=54$ have one, and $3^3=27$ have none (8 + 36 + 54 + 27 = 125).
- **Whole-number cuboids.** A total surface of 100 cm² needs $lw+wh+hl=50$; only 7 × 4 × 2 and 16 × 2 × 1 work. Checking every smallest edge up to 4 shows there are no others.
- **Half-full cone.** Water filling a conical cup to half its depth is a cone of half the size: $(\tfrac12)^3=\tfrac18$ of the cup.
- **Keeping a cylinder's volume.** If the radius rises 20%, the height must fall to $\tfrac{1}{1.44}$ of itself, a drop of about 30.6%.
- **Cube from its volume.** $S=6V^{2/3}$, and back: $V=\left(\tfrac S6\right)^{3/2}$.
- **Pyramid in a cylinder.** A square pyramid with its corners on the rim of a cylinder's base and its apex on the top has $\tfrac{2}{3\pi}\approx21\%$ of the cylinder's volume.
- **All of us in one cube.** About 8.1 billion people of roughly 65 L each make about $5\times10^8$ m³: a cube only about 800 m on a side.
- **Oceans as a skin.** About 1.38 billion km³ of water spread over a sphere of radius 6 371 km makes a layer about 2.7 km thick.
- **A rope round the Earth** made 1 m longer stands $\tfrac{1}{2\pi}\approx16$ cm off the ground, for the Earth, Jupiter or a football alike (Chapter 6's rope puzzle).

```ng-explain
id: explain-small-surface
prompt: In three lines, explain why cutting a solid into many small pieces keeps its volume but increases its surface area, with one example from your body or kitchen.
lines: 3
```

**In one breath:** The starred ideas use the same tools: counting along edges, scale factors $k^2$ and $k^3$, and rough numbers for huge quantities. Try them on paper when the main chapter is secure.

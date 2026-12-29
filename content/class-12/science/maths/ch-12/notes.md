# Ch 12 · Linear Programming

A potter has 24 kg of clay and 16 places on the kiln shelf. Plates earn more, jugs take less room. How many of each should be made today? There are dozens of possible days, and you will need to look at only four. This chapter shows why, with one picture: ***slide a line across a region: where does it touch last?***

*Read beside the book:* [NCERT Mathematics Part II, Chapter 12](https://ncert.nic.in/textbook.php?lemh2=6-7).

:::tip You need from earlier
- **Drawing the line $ax+by=c$** from its two intercepts (Classes 9 and 10).
- **Solving two linear equations** by elimination (Class 10).
- **Inequality signs:** multiplying by a negative number turns the sign round (Class 11, Linear Inequalities).
- **Parallel lines** have the same ratio of coefficients of $x$ and $y$ (Class 10).
:::

This chapter has given one full question nearly every year, and the graph itself earns about half of its marks.

## The potter's day in symbols

*NCERT 12.1, 12.2 · definitions after 12.2.1*

A plate takes 2 kg of clay, 2 shelf places and earns ₹40. A jug takes 3 kg, 1 place and earns ₹30. Make $x$ plates and $y$ jugs:

$$\begin{gathered}\text{Maximise }Z=40x+30y\\[4pt]2x+3y\le24\\[4pt]2x+y\le16\\[4pt]x\ge0,\ y\ge0\end{gathered}$$

This is a [[linear programming problem|linear-programming]] (LPP). It always has the same three parts.

- The [[**objective function**|objective-function]] $Z=ax+by$ is the thing to be made largest or smallest. $x$ and $y$ are the [[**decision variables**|decision-variable]].
- The [[**constraints**|constraint]] are the limits, written as linear [[inequalities|inequality]].
- The **non-negative restrictions** $x\ge0$, $y\ge0$ say that nobody makes $-3$ jugs.

*Linear* means that $x$ and $y$ appear only to the first power: no $x^2$, no $xy$. *Programming* is an old word for planning. The whole business of finding a best value under limits is called [[optimisation]].

```ng-fill
id: fill-name-the-parts
title: Name the part, test the point
cols: From the potter's problem | What it is
row: $Z=40x+30y$ | [[the objective function]]
row: $2x+y\le16$ | [[a constraint: the shelf]]
row: $x\ge0,\ y\ge0$ | [[non-negative restrictions]]
row: The day $(3,5)$ | [[possible: 21 kg, 11 places]]
row: The day $(7,4)$ | [[not possible: 26 kg]]
```

**In one breath:** One linear quantity to make best, some linear limits, and nothing negative. That is every LPP.

## From a sentence to an inequality

*NCERT 12.2.1 · for understanding: the 2026–27 list does not ask you to form an LPP from a long word problem*

Case questions still describe a real situation, so learn to read the small words.

```ng-fill
id: fill-words
title: Which sign?
cols: Words | Sign
row: at most, not more than, a maximum of | [[≤]]
row: at least, not less than, a minimum of | [[≥]]
row: jugs not more than twice the plates | [[$y\le2x$]]
row: plates at least 3 more than jugs | [[$x\ge y+3$]]
```

Then check the units. In $2x+3y\le24$ every term is a mass in kilograms. If the clay were given as 24 000 g, the 2 and the 3 would have to change to grams as well.

:::tip Which way round?
"Jugs not more than twice the plates" is $y\le2x$, not $x\le2y$. Test it with a pair: 3 plates and 6 jugs must just be allowed.
:::

**In one breath:** *At most* is ≤, *at least* is ≥. Every term of one constraint carries the same unit.

## One line, two sides

*Class 11 Linear Inequalities, used in NCERT 12.2.2*

Take the clay alone. The *line* $2x+3y=24$ has [[intercepts|intercept]] $(12,0)$ and $(0,8)$. Draw it. It cuts the plane into two [[half-planes|half-plane]].

<figure class="fig" id="ch12-half-plane">
<svg viewBox="0 0 320 196" role="img" aria-label="The line 2x plus 3y equals 24 with the origin side shaded, one point on each side and one on the line" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M34,170L277.7,170L34,50Z" class="uf" fill-opacity="0.2" stroke="none"/><path d="M28,170H306M34,176V12" stroke-width="1.2"/><path d="M313,170l-9,4v-8z M34,5l-4,9h8z" fill="currentColor" stroke="none"/><text x="310" y="186" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">x</text><text x="21" y="14" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">y</text><path d="M115.2,170v4" stroke-width="1"/><text x="115.2" y="186" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">4</text><path d="M196.5,170v4" stroke-width="1"/><text x="196.5" y="186" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">8</text><path d="M277.7,170v4" stroke-width="1"/><text x="277.7" y="186" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">12</text><path d="M34,110h-4" stroke-width="1"/><text x="27" y="114" text-anchor="end" font-size="11" fill="currentColor" stroke="none">4</text><path d="M34,50h-4" stroke-width="1"/><text x="27" y="54" text-anchor="end" font-size="11" fill="currentColor" stroke="none">8</text><path d="M34,50L277.7,170" class="u" stroke-width="2.2"/><path d="M135.5,71L152.8,104.8" stroke-width="1" stroke-dasharray="3 3"/><text x="174.1" y="111.5" text-anchor="start" font-size="12" fill="currentColor" stroke="none">2x + 3y = 24</text><circle cx="94.9" cy="140" r="3.4" fill="currentColor" stroke="none"/><text x="102.9" y="144" text-anchor="start" font-size="12" fill="currentColor" stroke="none">(3, 2): 12</text><circle cx="216.8" cy="65" r="3.4" fill="currentColor" stroke="none"/><text x="224.8" y="69" text-anchor="start" font-size="12" fill="currentColor" stroke="none">(9, 7): 39</text><circle cx="155.8" cy="110" r="5" fill="#E0B400" stroke="none"/><text x="107.1" y="66.5" text-anchor="start" font-size="12" fill="currentColor" stroke="none">(6, 4): 24</text></svg>
<figcaption>Below the line the clay used is less than 24 kg, above it more, on it exactly 24.</figcaption>
</figure>

Which side is allowed? Ask the easiest point there is, the [[origin]]: $0+0\le24$ is true, so shade the origin's side. If the test fails, shade the other side. When the line itself passes through the origin, ask $(1,0).$

```ng-mnemonic
id: origin-test
title: Which side to shade?
trick: **Ask the origin**: put $(0,0)$ in the inequality
meaning: True → shade the side that contains the origin. False → shade the other side.
meaning: If the line passes through the origin, ask another point such as $(1,0)$.
prompt: How do you decide which side of the line 2x + 3y = 24 to shade for 2x + 3y ≤ 24?
```

:::tip ≤ does not mean "below"
For $x-2y\le4$ the allowed side is *above* the line, because $y$ has a negative coefficient. Never shade by the sign alone. Ask a point.
:::

```ng-fill
id: fill-origin-test
title: Ask the origin
cols: Constraint | Put in (0, 0) | Shade
row: $3x+2y\le18$ | [[0 ≤ 18, true]] | [[origin's side]]
row: $x+y\ge4$ | [[0 ≥ 4, false]] | [[the far side]]
row: $x-2y\ge-6$ | [[0 ≥ −6, true]] | [[origin's side]]
row: $y\le3x$ | [[on the line: try (1, 0)]] | [[side of (1, 0)]]
```

**In one breath:** Draw the line through its intercepts. One test point decides the side.

## Where every limit holds

*NCERT 12.2.2 · feasible region and solutions*

Shade every constraint, and keep only the part common to all of them. This is the [[**feasible region**|feasible-region]]. Each of its points, on the boundary or inside, is a [[**feasible solution**|feasible-solution]]. A point outside is *infeasible*.

```ng-figure
id: ch12-bounded-region
title: Every day the potter can choose
svg: <svg viewBox="0 0 330 250" role="img" aria-label="Feasible region O A B C under the clay line 2x plus 3y equals 24 and the shelf line 2x plus y equals 16" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M34,224L202.6,224L160.5,176L34,128Z" class="uf" fill-opacity="0.2" stroke="none"/><path d="M28,224H316M34,230V12" stroke-width="1.2"/><path d="M323,224l-9,4v-8z M34,5l-4,9h8z" fill="currentColor" stroke="none"/><text x="320" y="240" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">x</text><text x="21" y="14" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">y</text><path d="M118.3,224v4" stroke-width="1"/><text x="118.3" y="240" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">4</text><path d="M202.6,224v4" stroke-width="1"/><text x="202.6" y="240" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">8</text><path d="M286.9,224v4" stroke-width="1"/><text x="286.9" y="240" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">12</text><path d="M34,176h-4" stroke-width="1"/><text x="27" y="180" text-anchor="end" font-size="11" fill="currentColor" stroke="none">4</text><path d="M34,128h-4" stroke-width="1"/><text x="27" y="132" text-anchor="end" font-size="11" fill="currentColor" stroke="none">8</text><path d="M34,80h-4" stroke-width="1"/><text x="27" y="84" text-anchor="end" font-size="11" fill="currentColor" stroke="none">12</text><path d="M34,32h-4" stroke-width="1"/><text x="27" y="36" text-anchor="end" font-size="11" fill="currentColor" stroke="none">16</text><path d="M34,128L286.9,224" class="u" stroke-width="2.2"/><path d="M34,32L202.6,224" class="u" stroke-width="2.2"/><text x="227.9" y="188" text-anchor="start" font-size="12" fill="currentColor" stroke="none">2x + 3y = 24</text><text x="101.4" y="87.2" text-anchor="start" font-size="12" fill="currentColor" stroke="none">2x + y = 16</text><circle cx="34" cy="224" r="3.4" fill="currentColor" stroke="none"/><text x="20" y="240" text-anchor="start" font-size="12" fill="currentColor" stroke="none">O</text><circle cx="202.6" cy="224" r="3.4" fill="currentColor" stroke="none"/><text x="204.6" y="215" text-anchor="start" font-size="12" fill="currentColor" stroke="none">A(8, 0)</text><circle cx="160.5" cy="176" r="5" fill="#E0B400" stroke="none"/><text x="170.5" y="172" text-anchor="start" font-size="12" fill="currentColor" stroke="none">B(6, 4)</text><circle cx="34" cy="128" r="3.4" fill="currentColor" stroke="none"/><text x="44" y="122" text-anchor="start" font-size="12" fill="currentColor" stroke="none">C(0, 8)</text><circle cx="244.8" cy="80" r="3.4" fill="none" stroke-width="1.6"/></svg>
caption: One point is one plan for the day. Shaded: the plans that can be carried out.
part: 97, 193 | Feasible region | All limits hold here. The boundary counts too.
part: 106, 155 | Clay runs out | On this edge 2x + 3y = 24: all 24 kg are used.
part: 182, 200 | Shelf is full | On this edge 2x + y = 16: no place is left.
part: 245, 80 | Infeasible | 10 plates and 12 jugs need 56 kg of clay. There are only 24 kg.
```

$x\ge0$ and $y\ge0$ keep the region in the first [[quadrant]]. It is [[**bounded**|bounded-region]]: a circle can be drawn round it.

```ng-steps
id: steps-feasible-region
title: Drawing the feasible region
step: For each constraint write the boundary line and its two intercepts.
step: Choose a scale that fits the largest intercept you need. Draw and *label* the axes and the lines.
step: Ask a test point for each line and mark the allowed side with small arrows.
step: Shade only the part common to all constraints in the first quadrant.
step: Letter the corners. Find each crossing by solving its two equations.
```

```ng-draw
id: draw-bounded-region
title: Draw the potter's region
svg: ref: notes#ch12-bounded-region
time: 5
```

```ng-video
id: video-region-khan
title: Shading two inequalities on one graph
youtube: https://www.youtube.com/watch?v=CA4S7S-3Lg4
channel: Khan Academy
note: Then draw x + y ≤ 6 and 2x + y ≥ 4 in the first quadrant and shade only the common part.
```

```ng-compare
id: feasible-vs-optimal
title: Feasible vs optimal
cols: Feasible solution | Optimal solution
row: Meaning | any point where all the constraints hold | a feasible point with the best $Z$
row: How many | usually infinitely many | none, one or infinitely many
row: Where | anywhere in the region | at a corner, or along an edge
```

**In one breath:** The feasible region is the overlap of all the allowed sides. One point is one possible plan.

## No dents, no holes

*NCERT Remark (i) after Example 5*

Suppose two days $P$ and $Q$ are possible. Is a mixture of them, say the half-way plan, possible too? Always. Along a segment the clay used changes steadily from one end to the other. If it is at most 24 kg at both ends, it is at most 24 kg at every point between. The same is true of the shelf, and of any linear limit.

<figure class="fig" id="ch12-convex">
<svg viewBox="0 0 320 150" role="img" aria-label="Left: a region with no dent, the segment P Q stays inside. Right: a dented region, the segment P Q leaves it" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M22,112L30,38L88,16L138,60L120,116Z" class="uf" fill-opacity="0.2" stroke="none"/><path d="M22,112L30,38L88,16L138,60L120,116Z" class="u" stroke-width="2.2"/><path d="M40,96L116,58" stroke="#E0B400" stroke-width="3.2"/><circle cx="40" cy="96" r="3.4" fill="currentColor" stroke="none"/><circle cx="116" cy="58" r="3.4" fill="currentColor" stroke="none"/><text x="48" y="110" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">P</text><text x="110" y="48" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">Q</text><path d="M186,116L190,24L300,20L296,114L268,114L244,56L216,116Z" class="uf" fill-opacity="0.2" stroke="none"/><path d="M186,116L190,24L300,20L296,114L268,114L244,56L216,116Z" class="u" stroke-width="2.2"/><path d="M204,98L225,98M262,98L282,98" stroke="#E0B400" stroke-width="3.2"/><path d="M225,98H262" stroke-width="2" stroke-dasharray="4 4"/><circle cx="204" cy="98" r="3.4" fill="currentColor" stroke="none"/><circle cx="282" cy="98" r="3.4" fill="currentColor" stroke="none"/><text x="204" y="88" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">P</text><text x="284" y="88" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">Q</text><text x="80" y="140" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">an LPP region</text><text x="243" y="140" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">never an LPP region</text></svg>
<figcaption>Two good plans, and every mixture of them. On the right a mixture falls outside.</figcaption>
</figure>

A region that contains the whole [[segment|line-segment]] between any two of its points is called [[convex]]. Every feasible region is convex. This one-mark fact is also the reason corners are enough: there is no hidden bay where a better plan could sit.

```ng-explain
id: explain-convex
prompt: In two lines, explain why a crescent moon can never be the feasible region of an LPP.
lines: 2
answer: Join the two horns of the crescent. The middle of that segment lies outside the shape, so the shape is not convex; a feasible region always is. (Its curved boundary cannot come from linear constraints either.)
```

**In one breath:** A feasible region is always convex: join any two of its points and you never leave it.

## Slide the line until it leaves

*NCERT 12.2.2 · Theorems 1 and 2*

All days that earn ₹240 lie on one line, $40x+30y=240$. All days that earn ₹360 lie on another, *parallel* to the first. More profit pushes the line outwards and never turns it.

<figure class="fig" id="ch12-slide">
<svg viewBox="0 0 330 240" role="img" aria-label="Four parallel lines Z equals 120, 240, 360 and 440 across the potter region; the 360 line touches it only at corner B" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M34,214L202.6,214L160.5,168.4L34,122.7Z" class="uf" fill-opacity="0.2" stroke="none"/><path d="M28,214H316M34,220V12" stroke-width="1.2"/><path d="M323,214l-9,4v-8z M34,5l-4,9h8z" fill="currentColor" stroke="none"/><text x="320" y="230" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">x</text><text x="21" y="14" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">y</text><path d="M118.3,214v4" stroke-width="1"/><text x="118.3" y="230" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">4</text><path d="M202.6,214v4" stroke-width="1"/><text x="202.6" y="230" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">8</text><path d="M286.9,214v4" stroke-width="1"/><text x="286.9" y="230" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">12</text><path d="M34,122.7h-4" stroke-width="1"/><text x="27" y="126.7" text-anchor="end" font-size="11" fill="currentColor" stroke="none">8</text><path d="M34,31.4h-4" stroke-width="1"/><text x="27" y="35.4" text-anchor="end" font-size="11" fill="currentColor" stroke="none">16</text><path d="M34,168.4L97.2,214" stroke-width="1.4" stroke-dasharray="4 4"/><path d="M34,122.7L160.5,214" stroke-width="1.4" stroke-dasharray="4 4"/><path d="M34,77.1L223.7,214" stroke="#E0B400" stroke-width="3.2"/><path d="M34,46.6L265.8,214" stroke="#E0B400" stroke-width="2.6" stroke-dasharray="6 4"/><path d="M215.3,122.7L166.8,162.6" stroke-width="1" stroke-dasharray="3 3"/><text x="65.6" y="185.5" text-anchor="start" font-size="12" fill="currentColor" stroke="none">120</text><text x="122.5" y="183.2" text-anchor="start" font-size="12" fill="currentColor" stroke="none">240</text><text x="88.8" y="63.4" text-anchor="start" font-size="12" fill="currentColor" stroke="none">440: gone past</text><text x="206.8" y="118.1" text-anchor="start" font-size="12" fill="currentColor" stroke="none">360: only B</text><circle cx="160.5" cy="168.4" r="5" fill="#E0B400" stroke="none"/><text x="148.5" y="182.4" text-anchor="start" font-size="12" fill="currentColor" stroke="none">B</text></svg>
<figcaption>Lines of equal profit are parallel. The line for ₹360 meets the region at B only. The line for ₹440 misses it.</figcaption>
</figure>

The last place it touches must be a corner. If the line is parallel to an edge, it is that whole edge. The book states this without proof.

:::formula Corner-point theorems
**Theorem 1.** If $Z=ax+by$ has an optimal value, that value occurs at a [[corner point|corner-point]] ([[vertex]]) of the feasible region.

**Theorem 2.** If the region is bounded, $Z$ has *both* a maximum and a minimum, each at a corner point.
:::

```ng-graph
id: graph-slide-the-line
title: Slide the line yourself
x: x plates | 0 | 13
y: y jugs | 0 | 17
curve: 2x + 3y = 24 | (24-2*x)/3
curve: 2x + y = 16 | 16-2*x
curve: 40x + 30y = k | (k-40*x)/30
slider: k | profit $k$ in ₹ | 0 | 480 | 20 | 120
preset: too small | k=120
preset: just touching | k=360
preset: gone past | k=440
note: The region is below both fixed lines. At 360 the sliding line touches it only at $(6,4)$. Beyond 360 it misses.
```

```ng-video
id: video-art-of-lp
title: From this picture to the simplex method
youtube: https://www.youtube.com/watch?v=E72DWgKP_1Y
channel: Tom S
audience: admin
note: Goes well beyond Class 12 (simplex, duality). Stop when the tableau appears and explain the sliding line in your own words.
```

```ng-fill
id: fill-slide
title: Read the sliding line
cols: Question | Answer
row: A day that earns ₹240 with no plates | [[(0, 8)]]
row: Are the lines for 240 and 360 parallel? | [[yes, always]]
row: Last corner touched by 40x + 30y | [[B(6, 4)]]
row: First corner touched | [[O(0, 0)]]
```

**In one breath:** Lines of equal Z are parallel. Push one across the region; it leaves at a corner, or along an edge.

## The corner-point method

*NCERT 12.2.2 · Example 1 · Exercise 12.1 Q 1, 3, 5*

So the potter needs only four sums: graph, corners, table, conclusion.

:::skeleton Worked example: the potter (3 marks)
*Maximise $Z=40x+30y$ subject to $2x+3y\le24$, $2x+y\le16$, $x,y\ge0$.*

**Lines:** $2x+3y=24$ through $(12,0)$ and $(0,8)$

$2x+y=16$ through $(8,0)$ and $(0,16)$

Graph drawn, feasible region $OABC$ shaded; it is *bounded* [1½]

**Corner B:** subtract the equations: $2y=8$, so $y=4$ and $x=6$ [½]

| Corner | $Z=40x+30y$ |
|---|---|
| $O(0,0)$ | 0 |
| $A(8,0)$ | 320 |
| $B(6,4)$ | **360** |
| $C(0,8)$ | 240 |

Table [½]

**Conclusion** [½]

$$\boxed{Z_{\max}=360\text{ at }(6,4)}$$

6 plates and 4 jugs, profit ₹360.
:::

The most plates, $(8,0)$, is not best, and neither is the most jugs. The best day uses up *both* clay and shelf.

```ng-mnemonic
id: graph-corners-table-conclusion
title: The four parts of every LPP answer
trick: **G C T C**: Graph, Corners, Table, Conclusion
meaning: **G**raph with the region shaded, **C**orner points (solved, not read off), **T**able of $Z$, **C**onclusion with the value *and* the point.
meaning: Unbounded region: the half-plane check comes before the conclusion.
prompt: Name the four parts of a graphical LPP answer.
```

:::tip Solve for the corner
A [[point of intersection|point-of-intersection]] is *calculated* from the [[two equations|system-of-linear-equations]], then compared with the graph. A corner read off as "about (6, 4)" can be wrong.
:::

```ng-numerical
id: num-corner-maximum
title: New prices, same clay
question: The potter's limits stay $2x+3y\le24$, $2x+y\le16$, $x,y\ge0$. A plate now earns ₹{{p}} and a jug ₹{{q}}. Find the greatest profit.
var: p | 20 | 90 | 10
var: q | 20 | 90 | 10
answer: max(8*p, 6*p+4*q, 8*q)
unit: ₹
dp: 0
tol: 0.01
step: Corners: $(0,0)$, $(8,0)$, $(6,4)$, $(0,8)$.
step: $Z={{p}}x+{{q}}y$ gives ${{0}}$, ${{8*p:0}}$, ${{6*p+4*q:0}}$, ${{8*q:0}}$.
step: Bounded region, so the largest corner value is the maximum: **₹{{max(8*p, 6*p+4*q, 8*q):0}}**
```

```ng-video
id: video-lpp-maximum
title: A maximum on a bounded region, start to finish
youtube: https://www.youtube.com/watch?v=DQfR5DTTS3o
channel: Mathispower4u
note: Pause once the constraints are on the screen, draw the region and the table on paper yourself, then play on and compare.
```

**In one breath:** Graph, corners, table, conclusion. In a bounded region the largest value in the table is the maximum and the smallest is the minimum.

## The smallest value

*NCERT Example 2 · Exercise 12.1 Q 2*

For a minimum, slide the line the other way. When one constraint is of the ≥ type the origin may not belong to the region, so do not write $Z=0$ out of habit.

<figure class="fig" id="ch12-min-region">
<svg viewBox="0 0 320 196" role="img" aria-label="Triangle with corners (0, 3), (6, 1) and (0, 7) between the lines x plus 3y equals 9 and x plus y equals 7" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M34,38.8L34,113.8L232,151.2Z" class="uf" fill-opacity="0.2" stroke="none"/><path d="M28,170H306M34,176V12" stroke-width="1.2"/><path d="M313,170l-9,4v-8z M34,5l-4,9h8z" fill="currentColor" stroke="none"/><text x="310" y="186" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">x</text><text x="21" y="14" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">y</text><path d="M100,170v4" stroke-width="1"/><text x="100" y="186" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">2</text><path d="M166,170v4" stroke-width="1"/><text x="166" y="186" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">4</text><path d="M232,170v4" stroke-width="1"/><text x="232" y="186" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">6</text><path d="M34,132.5h-4" stroke-width="1"/><text x="27" y="136.5" text-anchor="end" font-size="11" fill="currentColor" stroke="none">2</text><path d="M34,95h-4" stroke-width="1"/><text x="27" y="99" text-anchor="end" font-size="11" fill="currentColor" stroke="none">4</text><path d="M34,57.5h-4" stroke-width="1"/><text x="27" y="61.5" text-anchor="end" font-size="11" fill="currentColor" stroke="none">6</text><path d="M34,113.8L298,163.8" class="u" stroke-width="2.2"/><path d="M34,38.8L265,170" class="u" stroke-width="2.2"/><text x="73.6" y="144.7" text-anchor="start" font-size="12" fill="currentColor" stroke="none">x + 3y = 9</text><text x="149.5" y="89.4" text-anchor="start" font-size="12" fill="currentColor" stroke="none">x + y = 7</text><circle cx="34" cy="113.8" r="3.4" fill="currentColor" stroke="none"/><text x="42" y="103.8" text-anchor="start" font-size="12" fill="currentColor" stroke="none">(0, 3)</text><circle cx="232" cy="151.2" r="5" fill="#E0B400" stroke="none"/><text x="236" y="141.2" text-anchor="start" font-size="12" fill="currentColor" stroke="none">(6, 1)</text><circle cx="34" cy="38.8" r="3.4" fill="currentColor" stroke="none"/><text x="44" y="38.8" text-anchor="start" font-size="12" fill="currentColor" stroke="none">(0, 7)</text></svg>
<figcaption>The region is a triangle. The origin is not in it.</figcaption>
</figure>

:::skeleton Worked example: minimise (3 marks)
*Minimise $Z=4x+15y$ subject to $x+3y\ge9$, $x+y\le7$, $x,y\ge0$.*

**Lines:** $x+3y=9$ through $(9,0)$ and $(0,3)$

$x+y=7$ through $(7,0)$ and $(0,7)$

The origin fails the first test and passes the second. Graph drawn, region shaded [1½]

**Crossing:** subtract: $2y=2$, so $y=1$, $x=6$ [½]

$Z$ at $(0,3)$: 45; at $(6,1)$: 39; at $(0,7)$: 105 [½]

**Conclusion** [½]

$$\boxed{Z_{\min}=39\text{ at }(6,1)}$$
:::

A negative coefficient changes nothing in the method. Take $Z=-5x+4y$ on the potter's region. Its corner values are $0$, $-40$, $-14$ and $32$. Its minimum is $-40$, the value furthest to the left on the number line.

```ng-fill
id: fill-minimum
title: Least value on the same triangle
cols: Objective on (0, 3), (6, 1), (0, 7) | Minimum
row: $Z=x+y$ | [[3 at (0, 3)]]
row: $Z=x+4y$ | [[10 at (6, 1)]]
row: $Z=2x-y$ | [[−7 at (0, 7)]]
```

**In one breath:** Same graph, same table, pick the smallest. Check whether the origin is a corner at all, and remember that −40 is less than 0.

## A tie: the whole edge wins

*NCERT Example 3 and its Remark · Exercise 12.1 Q 6, 7, 8*

What if the sliding line is parallel to an edge? Then it leaves along that edge.

```ng-figure
id: ch12-edge-optimal
title: A whole edge of winners
svg: <svg viewBox="0 0 330 196" role="img" aria-label="Region A B C D; the gold edge from B (20, 0) to C (4, 8) lies along x plus 2y equals 20" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M108.7,170L283.1,170L83.8,60.9L58.9,115.5Z" class="uf" fill-opacity="0.2" stroke="none"/><path d="M28,170H316M34,176V12" stroke-width="1.2"/><path d="M323,170l-9,4v-8z M34,5l-4,9h8z" fill="currentColor" stroke="none"/><text x="320" y="186" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">x</text><text x="21" y="14" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">y</text><path d="M108.7,170v4" stroke-width="1"/><text x="108.7" y="186" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">6</text><path d="M183.5,170v4" stroke-width="1"/><text x="183.5" y="186" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">12</text><path d="M283.1,170v4" stroke-width="1"/><text x="283.1" y="186" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">20</text><path d="M34,115.5h-4" stroke-width="1"/><text x="27" y="119.5" text-anchor="end" font-size="11" fill="currentColor" stroke="none">4</text><path d="M34,60.9h-4" stroke-width="1"/><text x="27" y="64.9" text-anchor="end" font-size="11" fill="currentColor" stroke="none">8</text><path d="M34,33.6L283.1,170" class="u" stroke-width="2.2"/><path d="M34,88.2L108.7,170" class="u" stroke-width="2.2"/><path d="M34,170L102.5,20" class="u" stroke-width="2.2"/><path d="M283.1,170L83.8,60.9" stroke="#E0B400" stroke-width="5"/><text x="190.9" y="107.3" text-anchor="start" font-size="12" fill="currentColor" stroke="none">x + 2y = 20</text><text x="98.8" y="135.9" text-anchor="start" font-size="12" fill="currentColor" stroke="none">x + y = 6</text><text x="107.5" y="32.3" text-anchor="start" font-size="12" fill="currentColor" stroke="none">y = 2x</text><circle cx="108.7" cy="170" r="3.4" fill="currentColor" stroke="none"/><text x="114.7" y="162" text-anchor="start" font-size="12" fill="currentColor" stroke="none">A</text><circle cx="283.1" cy="170" r="3.4" fill="currentColor" stroke="none"/><text x="283.1" y="160" text-anchor="start" font-size="12" fill="currentColor" stroke="none">B</text><circle cx="83.8" cy="60.9" r="3.4" fill="currentColor" stroke="none"/><text x="93.8" y="54.9" text-anchor="start" font-size="12" fill="currentColor" stroke="none">C</text><circle cx="58.9" cy="115.5" r="3.4" fill="currentColor" stroke="none"/><text x="46.9" y="115.5" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">D</text></svg>
caption: A(6, 0), B(20, 0), C(4, 8), D(2, 4). Along the gold edge Z is 60 everywhere.
part: 221, 136 | The winning edge BC | Here x + 2y = 20, so 3x + 6y = 60 at every point.
part: 72, 87 | Edge CD | It lies on y = 2x. The region is to its right, where y ≤ 2x.
part: 177, 150 | Inside | (11, 2) gives Z = 45: feasible, but it never wins.
```

:::skeleton Worked example: three limits, both ends, a tie (5 marks)
*Find the least and the greatest value of $Z=3x+6y$ subject to $x+2y\le20$, $x+y\ge6$, $y\le2x$, $x,y\ge0$.*

**Lines:** $x+2y=20$ through $(20,0)$, $(0,10)$

$x+y=6$ through $(6,0)$, $(0,6)$

$y=2x$ through $(0,0)$, $(4,8)$; test point $(1,0)$

Graph drawn, region $ABCD$ shaded; bounded [2]

**Crossings:** $x+4x=20$ gives $C(4,8)$; $x+2x=6$ gives $D(2,4)$ [1]

$Z$ at $A(6,0)$: 18; $B(20,0)$: 60; $C(4,8)$: 60; $D(2,4)$: 30 [1]

**Conclusion** [1]

$$\boxed{\begin{gathered}Z_{\min}=18\text{ at }(6,0)\\[4pt]Z_{\max}=60\text{ on all of }BC\end{gathered}}$$
:::

You can see the tie coming: $3:6=1:2$, the same ratio as in $x+2y=20$. So $Z$ is just $3(x+2y)$, which is 60 all along that edge.

```ng-derive
id: derive-tie
title: Prove that a tie fills the whole edge
prompt: $Z=ax+by$ has the same value $M$ at $P(x_1,y_1)$ and $Q(x_2,y_2)$. Prove that $Z=M$ at every point of the segment $PQ$.
time: 5
check: Any point of $PQ$ is $\big((1-t)x_1+tx_2,\ (1-t)y_1+ty_2\big)$ with $0\le t\le1$ | 1
check: Put it in $Z$ and group: $(1-t)(ax_1+by_1)+t(ax_2+by_2)$ | 1
check: $=(1-t)M+tM=M$, whatever $t$ is | 1
```

:::tip Two corners are not two answers
If the maximum occurs at both $B$ and $C$, write "at every point of the segment $BC$": infinitely many solutions, not two.
:::

```ng-fill
id: fill-tie
title: On the same region, spot the tie first
cols: Objective | Optimal along an edge?
row: $Z=5x+10y$ | [[yes: maximum on BC]]
row: $Z=7x+7y$ | [[yes: minimum on AD]]
row: $Z=2x+3y$ | [[no: parallel to no edge]]
```

**In one breath:** Equal best values at two neighbouring corners mean that every point of the edge between them is optimal.

## When the price changes

*Exercise and MCQ idea: the condition on p and q*

Clay and shelf stay. Only the earnings change: $Z=px+qy$ with $p,q>0$. The region does not move; the *steepness* of the sliding line does.

<figure class="fig" id="ch12-price">
<svg viewBox="0 0 330 240" role="img" aria-label="Three objective lines of different steepness, each touching the potter region at a different corner: C, B and A" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M34,214L202.6,214L160.5,158.6L34,103.1Z" class="uf" fill-opacity="0.2" stroke="none"/><path d="M28,214H316M34,220V12" stroke-width="1.2"/><path d="M323,214l-9,4v-8z M34,5l-4,9h8z" fill="currentColor" stroke="none"/><text x="320" y="230" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">x</text><text x="21" y="14" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">y</text><path d="M118.3,214v4" stroke-width="1"/><text x="118.3" y="230" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">4</text><path d="M286.9,214v4" stroke-width="1"/><text x="286.9" y="230" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">12</text><path d="M34,158.6h-4" stroke-width="1"/><text x="27" y="162.6" text-anchor="end" font-size="11" fill="currentColor" stroke="none">4</text><path d="M34,103.1h-4" stroke-width="1"/><text x="27" y="107.1" text-anchor="end" font-size="11" fill="currentColor" stroke="none">8</text><path d="M34,47.7h-4" stroke-width="1"/><text x="27" y="51.7" text-anchor="end" font-size="11" fill="currentColor" stroke="none">12</text><path d="M34,103.1L308,193.2" stroke="#E0B400" stroke-width="2.6" stroke-dasharray="6 4"/><path d="M34,47.7L223.7,214" stroke="#E0B400" stroke-width="3.2"/><path d="M92,20L202.6,214" stroke-width="1.4" stroke-dasharray="4 4"/><text x="227.9" y="155.8" text-anchor="start" font-size="12" fill="currentColor" stroke="none">dear jugs</text><text x="48.8" y="40.8" text-anchor="start" font-size="12" fill="currentColor" stroke="none">4 : 3</text><text x="139.4" y="39.4" text-anchor="start" font-size="12" fill="currentColor" stroke="none">dear plates</text><circle cx="202.6" cy="214" r="3.4" fill="currentColor" stroke="none"/><text x="202.6" y="230" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">A</text><circle cx="160.5" cy="158.6" r="3.4" fill="currentColor" stroke="none"/><text x="148.5" y="172.6" text-anchor="start" font-size="12" fill="currentColor" stroke="none">B</text><circle cx="34" cy="103.1" r="3.4" fill="currentColor" stroke="none"/><text x="42" y="117.1" text-anchor="start" font-size="12" fill="currentColor" stroke="none">C</text></svg>
<figcaption>Three price lists, three winners: C when jugs are dear, B at 4 : 3, A when plates are dear.</figcaption>
</figure>

Equal values at $B$ and $C$ mean $6p+4q=8q$: the ratio is $3p=2q.$ Equal values at $B$ and $A$ mean $6p+4q=8p$: the ratio is $p=2q.$ Between these two price ratios $B$ wins:

$$\frac23<\frac pq<2$$

So 6 plates and 4 jugs stays the best plan while prices move quite a lot. Then at a ratio of 2 it jumps to a new corner.

```ng-numerical
id: num-price-tie
title: The price at which the plan changes
question: On the potter's region, corners $(0,0)$, $(8,0)$, $(6,4)$, $(0,8)$, a jug earns ₹{{q}}. At what earning per plate do $(8,0)$ and $(6,4)$ give the same $Z$?
var: q | 15 | 60 | 5
answer: 2*q
unit: ₹
dp: 0
tol: 0.01
step: Let a plate earn $p$. Equal values: $8p=6p+4\times{{q}}$.
step: $2p={{4*q:0}}$, so $p=$ **₹{{2*q:0}}**
step: Dearer plates than this make $(8,0)$ the best day.
```

**In one breath:** Prices turn the line, limits fix the region. Two corners tie exactly when their values of Z are equal; one equation gives the condition.

## Crossings that are not corners

*NCERT 12.2.2, footnote on corner points*

Give the potter a third limit: at most 11 pieces a day, $x+y\le11$.

<figure class="fig" id="ch12-false-corners">
<svg viewBox="0 0 330 250" role="img" aria-label="Ten crossing points of the lines and axes; four gold ones are corners of the region, six hollow ones lie outside it" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M34,224L202.6,224L160.5,176L34,128Z" class="uf" fill-opacity="0.2" stroke="none"/><path d="M28,224H316M34,230V12" stroke-width="1.2"/><path d="M323,224l-9,4v-8z M34,5l-4,9h8z" fill="currentColor" stroke="none"/><text x="320" y="240" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">x</text><text x="21" y="14" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">y</text><path d="M118.3,224v4" stroke-width="1"/><text x="118.3" y="240" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">4</text><path d="M202.6,224v4" stroke-width="1"/><text x="202.6" y="240" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">8</text><path d="M286.9,224v4" stroke-width="1"/><text x="286.9" y="240" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">12</text><path d="M34,176h-4" stroke-width="1"/><text x="27" y="180" text-anchor="end" font-size="11" fill="currentColor" stroke="none">4</text><path d="M34,128h-4" stroke-width="1"/><text x="27" y="132" text-anchor="end" font-size="11" fill="currentColor" stroke="none">8</text><path d="M34,80h-4" stroke-width="1"/><text x="27" y="84" text-anchor="end" font-size="11" fill="currentColor" stroke="none">12</text><path d="M34,32h-4" stroke-width="1"/><text x="27" y="36" text-anchor="end" font-size="11" fill="currentColor" stroke="none">16</text><path d="M34,128L286.9,224" class="u" stroke-width="2.2"/><path d="M34,32L202.6,224" class="u" stroke-width="2.2"/><path d="M34,92L265.8,224" stroke-width="1.4" stroke-dasharray="4 4"/><text x="185.8" y="160.4" text-anchor="start" font-size="12" fill="currentColor" stroke="none">x + y = 11</text><circle cx="34" cy="32" r="3.4" fill="none" stroke-width="1.6"/><circle cx="286.9" cy="224" r="3.4" fill="none" stroke-width="1.6"/><circle cx="139.4" cy="152" r="3.4" fill="none" stroke-width="1.6"/><circle cx="223.7" cy="200" r="3.4" fill="none" stroke-width="1.6"/><circle cx="34" cy="92" r="3.4" fill="none" stroke-width="1.6"/><circle cx="265.8" cy="224" r="3.4" fill="none" stroke-width="1.6"/><circle cx="34" cy="224" r="5" fill="#E0B400" stroke="none"/><circle cx="202.6" cy="224" r="5" fill="#E0B400" stroke="none"/><circle cx="160.5" cy="176" r="5" fill="#E0B400" stroke="none"/><circle cx="34" cy="128" r="5" fill="#E0B400" stroke="none"/></svg>
<figcaption>Ten crossings, but only the four gold ones are corners.</figcaption>
</figure>

The dashed line cuts off nothing. At the corners $x+y$ is $0$, $8$, $10$ and $8$, never more than 11. Such a limit is called [[redundant|redundant-constraint]]. Draw it, say so, and go on.

The three lines and two axes cross at ten places. Only four belong to the region. A crossing is a corner only if it obeys *every* constraint: $(5,6)$ lies on two lines, but it needs $10+18=28$ kg of clay.

```ng-video
id: video-check-points
title: Is this point a solution of the system?
youtube: https://www.youtube.com/watch?v=YjT3QYfoy4Q
channel: Khan Academy
note: Do the same for (9, 2) and (6, 4) in the potter's three constraints. One fails.
```

```ng-fill
id: fill-false-corner
title: Corner or only a crossing?
cols: Crossing | Verdict
row: (9, 2) | [[no: needs 20 shelf places]]
row: (0, 16) | [[no: 48 kg of clay]]
row: (6, 4) | [[corner: 24 kg, 16 places, 10 pieces]]
```

**In one breath:** Test each crossing in every constraint. Only the ones that pass go into the table.

## A region that never ends

*NCERT 12.2.2, step 3(ii) · Exercise 12.1 Q 4*

A hospital kitchen mixes two foods. Each spoon of the first gives 2 units of iron and 1 of zinc and costs ₹30. Each spoon of the second gives 1 and 2, and costs ₹40. A patient needs at least 8 units of iron and 10 of zinc. Now every limit says *at least*, so the region has a near side and no far side. It is [[**unbounded**|unbounded-region]].

```ng-figure
id: ch12-unbounded-region
title: A region with no far side
svg: <svg viewBox="0 0 330 230" role="img" aria-label="Unbounded region above the lines 2x plus y equals 8 and x plus 2y equals 10, with corners (0, 8), (2, 4) and (10, 0); a dashed gold line touches it only at (2, 4)" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M262.3,204L308,204L308,20L34,20L34,70.2L79.7,137.1Z" class="uf" fill-opacity="0.2" stroke="none"/><path d="M28,204H316M34,210V12" stroke-width="1.2"/><path d="M323,204l-9,4v-8z M34,5l-4,9h8z" fill="currentColor" stroke="none"/><text x="320" y="220" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">x</text><text x="21" y="14" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">y</text><path d="M125.3,204v4" stroke-width="1"/><text x="125.3" y="220" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">4</text><path d="M262.3,204v4" stroke-width="1"/><text x="262.3" y="220" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">10</text><path d="M34,137.1h-4" stroke-width="1"/><text x="27" y="141.1" text-anchor="end" font-size="11" fill="currentColor" stroke="none">4</text><path d="M34,70.2h-4" stroke-width="1"/><text x="27" y="74.2" text-anchor="end" font-size="11" fill="currentColor" stroke="none">8</text><path d="M34,70.2L125.3,204" class="u" stroke-width="2.2"/><path d="M34,120.4L262.3,204" class="u" stroke-width="2.2"/><path d="M34,112L201.4,204" stroke="#E0B400" stroke-width="2.6" stroke-dasharray="6 4"/><text x="63.7" y="100.3" text-anchor="start" font-size="12" fill="currentColor" stroke="none">2x + y = 8</text><text x="175.6" y="155.5" text-anchor="start" font-size="12" fill="currentColor" stroke="none">x + 2y = 10</text><circle cx="34" cy="70.2" r="3.4" fill="currentColor" stroke="none"/><text x="44" y="82.2" text-anchor="start" font-size="12" fill="currentColor" stroke="none">(0, 8)</text><circle cx="79.7" cy="137.1" r="5" fill="#E0B400" stroke="none"/><text x="89.7" y="133.1" text-anchor="start" font-size="12" fill="currentColor" stroke="none">(2, 4)</text><circle cx="262.3" cy="204" r="3.4" fill="currentColor" stroke="none"/><text x="264.3" y="195" text-anchor="start" font-size="12" fill="currentColor" stroke="none">(10, 0)</text></svg>
caption: The dashed line 30x + 40y = 220 touches the region only at (2, 4).
part: 205, 70 | Unbounded region | More of both foods is always allowed, so it goes on up and to the right for ever.
part: 66, 181 | Cheaper than ₹220 | The open half-plane 30x + 40y < 220. No feasible point lies in it.
```

Theorem 2 is no longer there to help. The smallest corner value is a *candidate*. You must show that nothing in the region beats it.

:::formula The extra check
$M$ and $m$: the largest and the smallest corner value of $Z$.

$M$ is the maximum only if the open half-plane $ax+by>M$ has **no** point in common with the region.

$m$ is the minimum only if the open half-plane $ax+by<m$ has **no** point in common with the region.
:::

:::skeleton Worked example: unbounded, a minimum exists (3 marks)
*Minimise $Z=30x+40y$ subject to $2x+y\ge8$, $x+2y\ge10$, $x,y\ge0$.*

**Lines:** $2x+y=8$ through $(4,0)$, $(0,8)$

$x+2y=10$ through $(10,0)$, $(0,5)$; they meet at $(2,4)$

Graph drawn, region shaded, corners $(0,8)$, $(2,4)$, $(10,0)$ [1½]

$Z$: 320, **220**, 300. Smallest: $m=220$ [½]

The region is *unbounded*. Divide by 10 and draw $3x+4y=22$. The half-plane $3x+4y<22$ has no point in common with the region [½]

**Conclusion** [½]

$$\boxed{Z_{\min}=220\text{ at }(2,4)}$$
:::

There is no maximum: you can always buy more.

```ng-draw
id: draw-unbounded-region
title: Draw the kitchen's region and the dashed line
svg: ref: notes#ch12-unbounded-region
time: 5
```

```ng-video
id: video-lpp-unbounded
title: A minimum on an unbounded region
youtube: https://www.youtube.com/watch?v=Zq3J3mPDCb8
channel: Mathispower4u
note: In a CBSE answer add one more step at the end: draw the line $ax+by=m$ and say that the open half-plane $ax+by<m$ has no point in common with the region.
```

```ng-numerical
id: num-unbounded-minimum
title: The cheapest mixture
question: In the kitchen's problem the region is unbounded, with corners $(0,8)$, $(2,4)$ and $(10,0)$. The two foods now cost ₹{{p}} and ₹{{q}} a spoon. Find the least cost.
var: p | 10 | 60 | 5
var: q | 10 | 60 | 5
answer: min(8*q, 2*p+4*q, 10*p)
unit: ₹
dp: 0
tol: 0.01
step: $Z$ at $(0,8)$: ${{8*q:0}}$; at $(2,4)$: ${{2*p+4*q:0}}$; at $(10,0)$: ${{10*p:0}}$.
step: Smallest corner value: $m={{min(8*q, 2*p+4*q, 10*p):0}}$.
step: Both costs are positive, so $Z$ only grows as you go up or to the right. The half-plane ${{p}}x+{{q}}y<{{min(8*q, 2*p+4*q, 10*p):0}}$ misses the region.
step: The minimum exists: **₹{{min(8*q, 2*p+4*q, 10*p):0}}**
```

**In one breath:** Unbounded region: best corner value first, then the half-plane check in words and on the graph.

## One region, four answers

*NCERT Example 4 · Exercise 12.1 Q 9*

Is the check just a formality? Take the region $x+y\ge5$, $x-2y\ge-4$, $x,y\ge0$, and minimise four different objectives.

<figure class="fig" id="ch12-four-answers">
<svg viewBox="0 0 330 210" role="img" aria-label="Unbounded region to the right of x plus y equals 5 and below x minus 2y equals minus 4, with corners (5, 0) and (2, 3)" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M131.9,184L308,184L308,28.6L73.1,132.2Z" class="uf" fill-opacity="0.2" stroke="none"/><path d="M28,184H316M34,190V12" stroke-width="1.2"/><path d="M323,184l-9,4v-8z M34,5l-4,9h8z" fill="currentColor" stroke="none"/><text x="320" y="200" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">x</text><text x="21" y="14" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">y</text><path d="M131.9,184v4" stroke-width="1"/><text x="131.9" y="200" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">5</text><path d="M229.7,184v4" stroke-width="1"/><text x="229.7" y="200" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">10</text><path d="M34,149.5h-4" stroke-width="1"/><text x="27" y="153.5" text-anchor="end" font-size="11" fill="currentColor" stroke="none">2</text><path d="M34,97.7h-4" stroke-width="1"/><text x="27" y="101.7" text-anchor="end" font-size="11" fill="currentColor" stroke="none">5</text><path d="M34,97.7L131.9,184" class="u" stroke-width="2.2"/><path d="M34,149.5L308,28.6" class="u" stroke-width="2.2"/><circle cx="131.9" cy="184" r="3.4" fill="currentColor" stroke="none"/><text x="137.9" y="176" text-anchor="start" font-size="12" fill="currentColor" stroke="none">(5, 0)</text><circle cx="73.1" cy="132.2" r="5" fill="#E0B400" stroke="none"/><text x="85.1" y="138.2" text-anchor="start" font-size="12" fill="currentColor" stroke="none">(2, 3)</text><circle cx="190.6" cy="80.4" r="3.4" fill="currentColor" stroke="none"/><text x="196.4" y="97.7" text-anchor="start" font-size="12" fill="currentColor" stroke="none">(8, 6)</text><text x="40.9" y="166.7" text-anchor="start" font-size="12" fill="currentColor" stroke="none">x + y = 5</text><text x="139.7" y="52.8" text-anchor="end" font-size="12" fill="currentColor" stroke="none">x − 2y = −4</text><text x="198.4" y="139.1" text-anchor="start" font-size="12" fill="currentColor" stroke="none">goes on for ever</text></svg>
<figcaption>One unbounded region with two corners, (5, 0) and (2, 3).</figcaption>
</figure>

```ng-fill
id: fill-four-answers
title: Same region, minimise each Z
cols: Objective | At (5, 0) and (2, 3) | Minimum
row: $2x+y$ | [[10 and 7]] | [[7, at (2, 3)]]
row: $x+y$ | [[5 and 5]] | [[5, along the edge]]
row: $x-2y$ | [[5 and −4]] | [[−4, along the ray y = (x + 4)/2]]
row: $x-3y$ | [[5 and −7]] | [[none]]
```

The last row is the trap. The table offers $-7$. But $(8,6)$ is feasible and brings the value down to −10. Further along the edge it is lower still.

:::skeleton Worked example: the check fails (2 marks)
*Show that $Z=x-3y$ has no minimum on this region.*

$Z(5,0)=5$, $Z(2,3)=-7$, so the candidate is $m=-7$ [1]

The region is unbounded, and $x-3y<-7$ has points in common with it, for example $(8,6)$: $8+6\ge5$, $8-12\ge-4$, and $Z=-10$ [½]

**Conclusion** [½]

$$\boxed{Z\text{ has no minimum}}$$
:::

One feasible point that beats the candidate is a complete proof. Look for it along the edge that runs off to infinity.

:::tip Do not stop at the table
With an unbounded region the table alone is an incomplete answer, even when its value turns out to be right.
:::

```ng-compare
id: bounded-vs-unbounded
title: Bounded vs unbounded region
cols: Bounded | Unbounded
row: Shape | fits inside a circle | runs on without end
row: Best values | maximum and minimum both exist | either may be missing
row: After the table | pick largest or smallest | check the open half-plane
row: Common sign | mostly ≤ | mostly ≥
```

**In one breath:** On an unbounded region a corner value can be the answer, tie along an edge, or be beaten. Only the half-plane tells.

## Nothing fits

*NCERT Example 5 · Exercise 12.1 Q 10*

A shop orders at least 7 plates and 5 jugs for tomorrow. The potter's clay and shelf are the same.

<figure class="fig" id="ch12-no-region">
<svg viewBox="0 0 330 220" role="img" aria-label="The potter region and the region x at least 7, y at least 5 do not overlap" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M34,194L202.6,194L160.5,136L34,78Z" class="uf" fill-opacity="0.2" stroke="none"/><path d="M28,194H316M34,200V12" stroke-width="1.2"/><path d="M323,194l-9,4v-8z M34,5l-4,9h8z" fill="currentColor" stroke="none"/><text x="320" y="210" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">x</text><text x="21" y="14" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">y</text><path d="M118.3,194v4" stroke-width="1"/><text x="118.3" y="210" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">4</text><path d="M181.5,194v4" stroke-width="1"/><text x="181.5" y="210" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">7</text><path d="M286.9,194v4" stroke-width="1"/><text x="286.9" y="210" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">12</text><path d="M34,121.5h-4" stroke-width="1"/><text x="27" y="125.5" text-anchor="end" font-size="11" fill="currentColor" stroke="none">5</text><path d="M34,78h-4" stroke-width="1"/><text x="27" y="82" text-anchor="end" font-size="11" fill="currentColor" stroke="none">8</text><path d="M181.5,121.5L308,121.5L308,20L181.5,20Z" fill="#E0B400" fill-opacity="0.3" stroke="none"/><path d="M181.5,121.5L181.5,20" stroke="#E0B400" stroke-width="2.4"/><path d="M181.5,121.5L308,121.5" stroke="#E0B400" stroke-width="2.4"/><path d="M34,78L286.9,194" class="u" stroke-width="2.2"/><path d="M76.2,20L202.6,194" class="u" stroke-width="2.2"/><circle cx="181.5" cy="121.5" r="3.4" fill="currentColor" stroke="none"/><text x="191.5" y="111.5" text-anchor="start" font-size="12" fill="currentColor" stroke="none">(7, 5)</text><text x="67.7" y="150.5" text-anchor="start" font-size="12" fill="currentColor" stroke="none">possible</text><text x="223.7" y="59.1" text-anchor="start" font-size="12" fill="currentColor" stroke="none">ordered</text></svg>
<figcaption>The order (gold) and the possible days (shaded) have no point in common.</figcaption>
</figure>

7 plates and 5 jugs already need 29 kg (14 for the plates, 15 for the jugs). No point obeys all the limits, so there is no feasible region and no solution. The problem is [[infeasible]]. Do not write "$Z=0$": zero would be an answer.

```ng-fill
id: fill-infeasible
title: Is there a region? (x, y ≥ 0)
cols: Constraints | Verdict
row: $x+y\le4$ and $x+y\ge6$ | [[none: parallel lines]]
row: $x+y\ge9$ and $x+2y\le8$ | [[none: x + 2y is never less than x + y]]
row: $x+y\le4$ and $x+y\ge4$ | [[yes: just a segment]]
```

**In one breath:** Contradictory limits leave no common point: no feasible region, so no solution.

## Read the picture backwards

*The shaded-graph question of recent papers*

Often the graph is given and the constraints are asked.

<figure class="fig" id="ch12-read-back">
<svg viewBox="0 0 320 220" role="img" aria-label="Shaded five-sided region between line 1 through (8, 0) and (0, 8), line 2 through (2, 0) and (0, 4), and line 3 at height 6" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M89.6,194L256.3,194L89.6,84.1L34,84.1L34,120.7Z" class="uf" fill-opacity="0.2" stroke="none"/><path d="M28,194H306M34,200V12" stroke-width="1.2"/><path d="M313,194l-9,4v-8z M34,5l-4,9h8z" fill="currentColor" stroke="none"/><text x="310" y="210" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">x</text><text x="21" y="14" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">y</text><path d="M89.6,194v4" stroke-width="1"/><text x="89.6" y="210" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">2</text><path d="M256.3,194v4" stroke-width="1"/><text x="256.3" y="210" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">8</text><path d="M34,120.7h-4" stroke-width="1"/><text x="27" y="124.7" text-anchor="end" font-size="11" fill="currentColor" stroke="none">4</text><path d="M34,84.1h-4" stroke-width="1"/><text x="27" y="88.1" text-anchor="end" font-size="11" fill="currentColor" stroke="none">6</text><path d="M34,47.5h-4" stroke-width="1"/><text x="27" y="51.5" text-anchor="end" font-size="11" fill="currentColor" stroke="none">8</text><path d="M34,47.5L256.3,194" class="u" stroke-width="2.2"/><path d="M34,120.7L89.6,194" class="u" stroke-width="2.2"/><path d="M34,84.1L298,84.1" class="u" stroke-width="2.2"/><circle cx="89.6" cy="194" r="3.4" fill="currentColor" stroke="none"/><circle cx="256.3" cy="194" r="3.4" fill="currentColor" stroke="none"/><circle cx="89.6" cy="84.1" r="3.4" fill="currentColor" stroke="none"/><circle cx="34" cy="84.1" r="3.4" fill="currentColor" stroke="none"/><circle cx="34" cy="120.7" r="3.4" fill="currentColor" stroke="none"/><circle cx="256.3" cy="194" r="3.4" fill="currentColor" stroke="none"/><text x="264.3" y="188" text-anchor="start" font-size="12" fill="currentColor" stroke="none">P</text><circle cx="89.6" cy="84.1" r="3.4" fill="currentColor" stroke="none"/><text x="97.6" y="78.1" text-anchor="start" font-size="12" fill="currentColor" stroke="none">Q</text><text x="189.6" y="135.4" text-anchor="start" font-size="12" fill="currentColor" stroke="none">line 1</text><text x="82.6" y="164.7" text-anchor="start" font-size="12" fill="currentColor" stroke="none">line 2</text><text x="217.4" y="76.8" text-anchor="start" font-size="12" fill="currentColor" stroke="none">line 3</text></svg>
<figcaption>Line 1 cuts the axes at 8 and 8, line 2 at 2 and 4. Line 3 is level, at height 6.</figcaption>
</figure>

A line that cuts the axes at $a$ and $b$ has the equation

$$\frac xa+\frac yb=1$$

Line 1: $\frac x8+\frac y8=1$, that is $x+y=8$. Line 2: $\frac x2+\frac y4=1$, that is $2x+y=4$. Line 3: $y=6$. Now ask a point *inside* the shading, say $(2,2)$. It gives $4\le8$, $6\ge4$ and $2\le6$, so the signs are

$$x+y\le8,\quad 2x+y\ge4,\quad y\le6$$

and $x,y\ge0$.

```ng-fill
id: fill-read-back
title: Finish the question: Z = 3x + 2y
cols: Corner | Z
row: (2, 0) | [[6]]
row: P(8, 0) | [[24, the maximum]]
row: Q, where x + y = 8 meets y = 6 | [[(2, 6): 18]]
row: (0, 6) and (0, 4) | [[12 and 8]]
row: Minimum | [[6 at (2, 0)]]
```

**In one breath:** Intercepts give the line, a point inside the shading gives the sign.

## Ten seconds of checking

*NCERT, steps of the Corner Point Method*

```ng-fill
id: fill-lpp-outcomes
title: What the table tells you
cols: Situation | Conclusion
row: Bounded, largest corner value $M$ | [[maximum is $M$]]
row: Two neighbouring corners tie for best | [[every point of that edge]]
row: Unbounded, $ax+by>M$ meets the region | [[no maximum]]
row: Unbounded, $ax+by<m$ misses the region | [[minimum is $m$]]
row: No common region | [[no solution]]
```

Before you leave the question: does every corner obey *all* the constraints? Did you write *bounded* or *unbounded*? Does the conclusion give the value *and* the point?

And the clay? One more kilogram would raise the potter's best profit by exactly ₹5. Why ₹5 is a [famous idea](#/12/science/maths/ch-12/sheets) of its own.

:::tip Corners with fractions
If a corner is $\left(\frac{20}{7},\frac{9}{7}\right)$, keep the fractions; it is the answer to the problem as printed. Half a jug is a question for another branch of mathematics.
:::

```ng-explain
id: explain-why-corners
prompt: In three lines, explain why only the corner points of a bounded feasible region need to be tested.
lines: 3
answer: Points with equal Z lie on a line, and lines for different values are parallel. Slide the line across the region in the direction of better Z. The last place it touches is a corner, or a whole edge, whose ends are corners.
```

**In one breath:** Every corner checked, bounded or unbounded said, value and point written. That is a full-marks ending.

# Ch 13 · Two Variables, One Line

In Chapter 2 you met one unknown at a time: find the number that makes $3x+5=20$ true. Real questions usually hide **two** unknowns. A canteen bill tells you that 3 samosas and 2 juices cost ₹90, but not what each costs. This chapter follows one question all the way through: **one equation gives a whole line of answers, so how many answers do two lines share?**

:::tip You need from earlier
- **Solving a linear equation in one variable** (Class 7–8, Chapter 2): do the same to both sides until the unknown stands alone.
- **Coordinates** (Chapter 1): the point $(x, y)$, the axes, the origin and the four quadrants.
- **The line $y=ax+b$** (Chapter 2): $a$ is the slope ("a tilts"), $b$ the y-intercept ("b lifts").
- **Ratios and fractions** (Class 6–8): comparing $\tfrac23$ and $\tfrac46$, and clearing fractions by multiplying.
:::

**Where this goes next:** Class 10 Chapter 3, *Pair of Linear Equations in Two Variables* (more methods and harder word problems), and Chapter 7, *Coordinate Geometry*.

## Two unknowns, one bill

Your friend pays ₹90 for 3 samosas and 2 juices. Call the price of a samosa ₹$x$ and of a juice ₹$y$. The samosas cost $3x$, the juices $2y$, and together

$$3x+2y=90$$

Both sides mean the same thing, the bill in rupees. This is a **[[linear equation in two variables|linear-equation-in-two-variables]]**: two [[variable|variable]]s, each to the power 1, never multiplied together.

Can you find the prices? Try samosa ₹20: then $2y=30$ and a juice costs ₹15. But samosa ₹10 gives juice ₹30, and samosa ₹16 gives juice ₹21. Every one of these fits the bill. **One equation in two unknowns is not enough to pin down the answer.** Hold that thought; by the end of the chapter a second bill will settle it.

```ng-fill
id: canteen-pairs
title: Which prices fit 3x + 2y = 90?
cols: Samosa ₹x, juice ₹y | Fits the bill?
row: 20 and 15 | [[yes: 60 + 30 = 90]]
row: 14 and 24 | [[yes: 42 + 48 = 90]]
row: 25 and 10 | [[no: 75 + 20 = 95]]
```

**In one breath:** A situation with two unknowns gives an equation like $3x+2y=90$. Many pairs of values fit one such equation, so one equation alone cannot fix both unknowns.

## The standard form ax + by + c = 0

Any equation that can be rearranged into

$$ax+by+c=0$$

with $a$, $b$, $c$ real numbers and **$a$ and $b$ not both zero**, is a linear equation in two variables. This is its **[[standard form|standard-form]]**: $a$ and $b$ are the [[coefficient|coefficient]]s of $x$ and $y$, and $c$ is the [[constant|constant]] term.

To get there, bring everything to one side:

- $4x-3y=1.5$ becomes $4x-3y-1.5=0$: $a=4$, $b=-3$, $c=-1.5$.
- $\tfrac{y}{3}=\tfrac{x}{2}+1$: multiply by 6 to clear fractions, $2y=3x+6$, so $3x-2y+6=0$.
- $2y=7$ is still allowed: $0\cdot x+2y-7=0$, with $a=0$.
- $x=-5$ is $1\cdot x+0\cdot y+5=0$, with $b=0$.

Multiplying the whole equation by $-1$ gives another correct set ($-4x+3y+1.5=0$), so always say which form you used.

:::tip Who is twice whom?
"A notebook costs three times a pen" is $n=3p$, not $p=3n$. Test with numbers: pen ₹10, notebook ₹30, and $30=3\times10$.
:::

Writing the sum of two batsmen's runs as $x+y=176$ is a fine equation too: one fact, two unknowns.

```ng-fill
id: standard-form-check
title: Put each into ax + by + c = 0
cols: Equation | a, b, c
row: $y-9=4x$ | [[$4x-y+9=0$: $a=4,\ b=-1,\ c=9$]]
row: $5x=2y$ | [[$5x-2y=0$: $a=5,\ b=-2,\ c=0$]]
row: $x=6$ | [[$x+0y-6=0$: $a=1,\ b=0,\ c=-6$]]
```

**In one breath:** Every linear equation in two variables can be written $ax+by+c=0$ with $a$, $b$ not both zero. Clear fractions by multiplying, and test word statements like "three times" with real numbers.

## A solution is an ordered pair

A **[[solution|solution-of-an-equation]]** of a linear equation in two variables is a pair of values that **[[satisfies|satisfy]]** it: put them in and both sides agree. Take

$$2x+5y=20$$

- $x=5,\ y=2$: $10+10=20$. A solution, written $(5, 2)$.
- $x=-5,\ y=6$: $-10+30=20$. Another, $(-5, 6)$.
- $x=3,\ y=3$: $6+15=21\ne20$. Not a solution.

The order matters, x first and y second, so a solution is an **[[ordered pair|ordered-pair]]**: $(5, 2)$ works but $(2, 5)$ gives $4+25=29$.

How many solutions are there? Choose **any** $x$ you like, put it in, and you are left with an equation in $y$ alone. With $x=1$: $5y=18$, so $y=3.6$. Every choice of $x$ gives one $y$, so a linear equation in two variables has **infinitely many solutions**.

The same idea runs backwards. If $(2, -3)$ is a solution of both $kx+2y=4$ and $3x+my=18$, then $2k-6=4$ gives $k=5$, and $6-3m=18$ gives $m=-4$.

```ng-numerical
id: find-k-from-point
title: Find the unknown coefficient
question: The point ({{p}}, {{q}}) lies on the line $kx+3y={{c}}$. Find $k$.
var: p | 1 | 5 | 1
var: q | -3 | 3 | 1
var: c | 10 | 30 | 2
answer: (c - 3*q)/p
dp: 2
tol: 1
step: Substitute $x={{p}}$, $y={{q}}$: ${{p}}k+3({{q}})={{c}}$
step: ${{p}}k={{c-3*q}}$, so $k=$ **{{(c-3*q)/p:2}}**
```

**In one breath:** A solution is an ordered pair $(x, y)$ that makes both sides equal. Pick any $x$ and solve for $y$: so one linear equation in two variables has infinitely many solutions.

## Every solution is a point on a line

Plot the solutions of $2x+3y=12$ and something neat happens: they all fall on one straight line. Rearranging shows why:

$$3y=-2x+12\ \Rightarrow\ y=-\tfrac23x+4$$

That is the line $y=ax+b$ of Chapter 2, with slope $-\tfrac23$ and [[y-intercept|y-intercept]] 4. So **every solution is a point on the line, and every point on the line is a solution.**

The quickest two points are where the line meets the axes. Put $x=0$: $3y=12$, $y=4$, the point B (0, 4). Put $y=0$: $2x=12$, $x=6$, the point A (6, 0), the **[[x-intercept|x-intercept]]**.

```ng-figure
id: line-2x-3y
title: The line 2x + 3y = 12
svg:
<svg viewBox="0 0 330 220" role="img" aria-label="Graph of 2x + 3y = 12 through A (6, 0), B (0, 4) and C (3, 2); the point E (4, 3) is off the line" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M8,180 H312 M40,214 V18" stroke-width="1"/><path d="M306,176 L312,180 L306,184 M36,24 L40,18 L44,24" stroke-width="1"/><path d="M72,177 V183" stroke-width="1"/><path d="M104,177 V183" stroke-width="1"/><path d="M136,177 V183" stroke-width="1"/><path d="M168,177 V183" stroke-width="1"/><path d="M200,177 V183" stroke-width="1"/><path d="M232,177 V183" stroke-width="1"/><path d="M264,177 V183" stroke-width="1"/><path d="M296,177 V183" stroke-width="1"/><path d="M37,152 H43" stroke-width="1"/><path d="M37,124 H43" stroke-width="1"/><path d="M37,96 H43" stroke-width="1"/><path d="M37,68 H43" stroke-width="1"/><path d="M37,40 H43" stroke-width="1"/><path d="M8,49 L280,208" class="u" stroke-width="2"/><circle cx="232" cy="180" r="3" fill="currentColor" stroke="none"/><circle cx="40" cy="68" r="3" fill="currentColor" stroke="none"/><circle cx="136" cy="124" r="3" fill="currentColor" stroke="none"/><circle cx="168" cy="96" r="3" fill="#E0B400" stroke="none"/><path d="M102,146 L130,128" stroke-width="1" stroke-dasharray="2 2"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="308" y="194" font-size="11" text-anchor="middle" font-style="italic">x</text><text x="50" y="22" font-size="11" text-anchor="start" font-style="italic">y</text><text x="104" y="194" font-size="10" text-anchor="middle">2</text><text x="168" y="194" font-size="10" text-anchor="middle">4</text><text x="232" y="194" font-size="10" text-anchor="middle">6</text><text x="296" y="194" font-size="10" text-anchor="middle">8</text><text x="30" y="128" font-size="10" text-anchor="middle">2</text><text x="30" y="72" font-size="10" text-anchor="middle">4</text><text x="32" y="194" font-size="10" text-anchor="middle">O</text><text x="242" y="165" font-size="12" text-anchor="start">A (6, 0)</text><text x="51" y="58" font-size="12" text-anchor="start">B (0, 4)</text><text x="78" y="154" font-size="12" text-anchor="middle">C (3, 2)</text><text x="181" y="68" font-size="11" text-anchor="start">E (4, 3): off the line</text><text x="206" y="121" font-size="12" text-anchor="start" class="uf">2x + 3y = 12</text></g></svg>
caption: Every solution of 2x + 3y = 12 is on the line; E (4, 3) is not, because 8 + 9 = 17.
part: 56, 77 | Towards B (0, 4) | Put x = 0: 3y = 12, so the line cuts the y-axis at 4.
part: 210, 167 | Towards A (6, 0) | Put y = 0: 2x = 12, so the x-intercept is 6.
part: 136, 124 | C (3, 2) | A third point to check the ruler: 6 + 6 = 12.
part: 168, 96 | E (4, 3) | Off the line: 8 + 9 = 17, not 12. Not a solution.
```

```ng-steps
id: draw-line-steps
title: Drawing ax + by = c in four moves
step: **Put x = 0** and solve for $y$: the point where the line meets the y-axis.
step: **Put y = 0** and solve for $x$: the point where it meets the x-axis.
step: **Find a third point** (say $x=3$) as a check: all three must lie in a row.
step: **Rule the line** through them, extend it both ways, and label it with its equation.
```

Solutions live in other [[quadrant|quadrant]]s too: $(-3, 6)$ in the second and $(9, -2)$ in the fourth both satisfy $2x+3y=12$.

```ng-draw
id: draw-line-2x-3y
title: Draw the graph of 2x + 3y = 12
svg: ref: notes#line-2x-3y
time: 4
```

Slide the coefficients and watch both intercepts move:

```ng-graph
id: line-from-abc
title: The line ax + by = c
x: x (input) | -6 | 10
y: y (output) | -6 | 10
curve: y = (c − ax)/b | (c - a*x)/b
slider: a | $a$ | -4 | 6 | 1 | 2
slider: b | $b$ | 1 | 6 | 1 | 3
slider: c | $c$ | -12 | 24 | 1 | 12
preset: 2x + 3y = 12 | a=2, b=3, c=12
preset: Through the origin | a=3, b=4, c=0
note: The line meets the y-axis at c/b and the x-axis at c/a. Make c = 0 and it passes through the origin.
```

```ng-fill
id: intercepts-check
title: Where does 5x + 2y = 20 meet the axes?
cols: Put | Point
row: $x=0$ | [[$2y=20$: (0, 10)]]
row: $y=0$ | [[$5x=20$: (4, 0)]]
```

**In one breath:** The graph of a linear equation in two variables is a straight line: every solution is a point on it and every point on it is a solution. Put $x=0$, then $y=0$, to get the two intercepts fast.

## Same line, many equations

Double every term of $2x+3y=12$ and you get $4x+6y=24$. Any pair that satisfies one satisfies the other, so they draw **the same line**. In general $ax+by=c$ and $kax+kby=kc$ have exactly the same solutions for any $k\ne0$: dividing by $k$ takes you straight back.

Why must $k\ne0$? Multiplying by 0 gives $0=0$, which every pair satisfies, so all the information is lost.

**Lines through the [[origin|origin]].** If $c=0$, the equation is $ax+by=0$, and $(0, 0)$ satisfies it: $a\cdot0+b\cdot0=0$. So $3x-4y=0$ passes through the origin (and through $(4, 3)$). The two axes are special cases: $x=0$ is the y-axis and $y=0$ is the x-axis. When $c\ne0$, as in $2x+3y=12$, the origin is **not** on the line.

**On the line means satisfies.** A point drawn on the graph satisfies the equation, and a point that satisfies the equation sits on the graph. There is no point that does one without the other; a point that looks close to the line on paper must still be checked by substituting.

```ng-explain
id: why-c-zero-origin
prompt: In two lines, explain why every line ax + by = 0 passes through the origin, and why 2x + 3y = 12 does not.
lines: 2
answer: Putting x = 0 and y = 0 in ax + by = 0 gives 0 = 0, so (0, 0) is a solution and lies on the line. In 2x + 3y = 12 it gives 0 = 12, which is false.
```

**In one breath:** Multiplying an equation by any $k\ne0$ gives the same line. When $c=0$ the line passes through the origin; a point is on the line exactly when it satisfies the equation.

## Slope: rise over run

Cycling up a gentle slope is easy; a steep one makes your legs burn. Mathematics measures steepness with the **[[slope|slope]]** (also called the **[[gradient|gradient]]**). Go from one point of a line to another:

- the **run** is the change in $x$, $x_2-x_1$ (positive when you move right);
- the **rise** is the change in $y$, $y_2-y_1$ (negative when the line goes down).

$$\text{slope}=\frac{\text{rise}}{\text{run}}=\frac{y_2-y_1}{x_2-x_1}$$

This is **[[rise over run|rise-over-run]]**. From P (1, 1) to Q (5, 4) the run is 4 and the rise is 3, so the slope is $\tfrac34$: for every 4 steps right, the line climbs 3.

```ng-figure
id: rise-run
title: Rise over run
svg:
<svg viewBox="0 0 340 200" role="img" aria-label="A line through P (1, 1) and Q (5, 4) with the run of 4 and the rise of 3 drawn as a right-angled step" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M17,180 H307 M30,191 V11" stroke-width="1"/><path d="M301,176 L307,180 L301,184 M26,17 L30,11 L34,17" stroke-width="1"/><path d="M30,171 L290,4" class="u" stroke-width="2"/><path d="M72,144 H240 V36" stroke="#E0B400" stroke-width="2" stroke-dasharray="5 3"/><circle cx="72" cy="144" r="3" fill="currentColor" stroke="none"/><circle cx="240" cy="36" r="3" fill="currentColor" stroke="none"/><path d="M232,144 V136 H240" stroke-width="1"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="303" y="194" font-size="11" text-anchor="middle" font-style="italic">x</text><text x="40" y="15" font-size="11" text-anchor="start" font-style="italic">y</text><text x="36" y="118" font-size="12" text-anchor="start">P (1, 1)</text><text x="222" y="22" font-size="12" text-anchor="end">Q (5, 4)</text><text x="156" y="170" font-size="12" text-anchor="middle">run = 4</text><text x="262" y="94" font-size="12" text-anchor="start">rise = 3</text></g></svg>
caption: From P to Q: run 4, rise 3, slope 3/4.
part: 72, 144 | P (1, 1) | The starting point (x₁, y₁).
part: 240, 36 | Q (5, 4) | The end point (x₂, y₂).
part: 200, 144 | Run | x₂ − x₁ = 5 − 1 = 4 to the right.
part: 240, 90 | Rise | y₂ − y₁ = 4 − 1 = 3 upwards.
```

A loading ramp that rises 1.5 m over a run of 6 m has slope $\tfrac{1.5}{6}=0.25$. Guidelines for wheelchair ramps often ask for **1 in 12**, a rise of 1 for every 12 along the ground, so a 45 cm step needs a ramp $45\times12=540$ cm $=5.4$ m long.

```ng-numerical
id: ramp-length
title: How long must the ramp be?
question: A ramp must rise 1 cm for every {{r}} cm along the ground. How long (horizontally) must it be to climb {{h}} cm? Give the answer in metres.
var: r | 10 | 16 | 1
var: h | 15 | 60 | 5
answer: r*h/100
unit: m
dp: 2
tol: 1
step: Slope $=\dfrac{1}{ {{r}} }$, so run $={{r}}\times\text{rise}$
step: Run $={{r}}\times{{h}}={{r*h}}$ cm $=$ **{{r*h/100:2}} m**
```

```ng-fill
id: ski-hills
title: Rank three slopes, least steep first
cols: Hill | Rise ÷ run | Slope
row: A | 50 m over 80 m | [[0.625 (second)]]
row: B | 60 m over 120 m | [[0.5 (least steep)]]
row: C | 90 m over 120 m | [[0.75 (steepest)]]
```

**In one breath:** Slope is rise over run, $\dfrac{y_2-y_1}{x_2-x_1}$: up is a positive rise, right is a positive run. A ramp of 1 in 12 needs 12 cm of ground for every 1 cm it climbs.

## The same slope everywhere, and why m is the slope

Does it matter **which** two points you pick? On the line through P (1, 1) and Q (5, 4), the point R (9, 7) also lies. P to Q: $\tfrac34$. Q to R: $\tfrac{3}{4}$. P to R: $\tfrac{6}{8}=\tfrac34$. The same each time. Swap the order (Q first): $\tfrac{1-4}{1-5}=\tfrac{-3}{-4}=\tfrac34$, still the same, because both signs flip.

A falling line works the same way: from A (−3, 7) to B (1, −1), slope $=\tfrac{-1-7}{1-(-3)}=\tfrac{-8}{4}=-2$.

**The proof.** Take any two points $(x_1, y_1)$ and $(x_2, y_2)$ on $y=mx+d$. Then $y_1=mx_1+d$ and $y_2=mx_2+d$, so

$$\frac{y_2-y_1}{x_2-x_1}=\frac{m(x_2-x_1)}{x_2-x_1}=m$$

The $d$ cancels and so do the run's. That is why you can **read the slope straight off** $y=mx+d$: this is the **[[slope-intercept form|slope-intercept-form]]**.

From standard form, divide by $b$ (if $b\ne0$): $ax+by+c=0$ gives $y=-\tfrac{a}{b}x-\tfrac{c}{b}$, so

$$m=-\frac{a}{b},\qquad d=-\frac{c}{b}$$

For $4x+2y-6=0$: $y=-2x+3$. Slope $-2$ means each step right takes the line 2 down; it crosses the y-axis at (0, 3).

```ng-derive
id: derive-slope-is-m
title: Prove that m is the slope of y = mx + d
prompt: Two points $(x_1, y_1)$ and $(x_2, y_2)$, with $x_1\ne x_2$, lie on the line $y=mx+d$. Prove that $\dfrac{y_2-y_1}{x_2-x_1}=m$, and explain why this means the slope is the same for every pair of points.
time: 4
check: Both points satisfy the equation: $y_1=mx_1+d$, $y_2=mx_2+d$ | 1
check: Subtract: $y_2-y_1=m(x_2-x_1)$, the $d$ cancels | 1
check: Divide by $x_2-x_1\ne0$ to get $m$ | 1
check: $m$ does not depend on which points were chosen, so the slope is the same everywhere | 1
```

```ng-numerical
id: slope-two-points
title: Slope from two points
question: Find the slope of the line through ({{x1}}, {{y1}}) and ({{x2}}, {{y2}}).
var: x1 | -4 | 0 | 1
var: y1 | -3 | 3 | 1
var: x2 | 1 | 6 | 1
var: y2 | -3 | 6 | 1
answer: (y2 - y1)/(x2 - x1)
dp: 2
tol: 1
step: Rise $={{y2}}-({{y1}})={{y2-y1}}$, run $={{x2}}-({{x1}})={{x2-x1}}$
step: Slope $=\dfrac{ {{y2-y1}} }{ {{x2-x1}} }=$ **{{(y2-y1)/(x2-x1):2}}**
```

**In one breath:** Any two points of a line give the same slope, in either order. Subtracting $y_1=mx_1+d$ from $y_2=mx_2+d$ shows the slope is $m$; from standard form, $m=-\tfrac ab$ and $d=-\tfrac cb$.

## Four kinds of slope

```ng-figure
id: four-slopes
title: Four kinds of slope
svg:
<svg viewBox="0 0 330 124" role="img" aria-label="Four small graphs: a line rising to the right, a line falling, a horizontal line and a vertical line" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M8,58 H72 M40,94 V14" stroke-width="1"/><path d="M12,88 L70,20" class="u" stroke-width="2"/><path d="M88,58 H152 M120,94 V14" stroke-width="1"/><path d="M92,20 L150,88" class="u" stroke-width="2"/><path d="M168,58 H232 M200,94 V14" stroke-width="1"/><path d="M170,36 L232,36" class="u" stroke-width="2"/><path d="M248,58 H312 M280,94 V14" stroke-width="1"/><path d="M298,94 L298,14" class="u" stroke-width="2"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="40" y="114" font-size="10.5" text-anchor="middle">m > 0: up</text><text x="120" y="114" font-size="10.5" text-anchor="middle">m < 0: down</text><text x="200" y="114" font-size="10.5" text-anchor="middle">m = 0: flat</text><text x="280" y="114" font-size="10.5" text-anchor="middle">undefined: x = k</text></g></svg>
caption: Up, down, flat and straight up: positive, negative, zero and undefined slope.
part: 58, 34 | Positive slope | Rises to the right: as x grows, y grows. Example y = 2x − 1.
part: 102, 32 | Negative slope | Falls to the right: as x grows, y shrinks. Example y = −3x + 2.
part: 222, 36 | Zero slope | Horizontal: y = 4. The rise is always 0.
part: 298, 70 | Undefined slope | Vertical: x = −2. The run is 0, and dividing by 0 has no meaning.
```

- **Positive** ($m>0$): $y=2x-1$ climbs 2 for every 1 to the right.
- **Negative** ($m<0$): $y=-3x+2$ drops 3 for every 1 to the right.
- **Zero** ($m=0$): $y=4$ is horizontal, [[parallel|parallel-lines]] to the x-axis; $y$ never changes.
- **Undefined:** $x=-2$ is vertical. Any two of its points have run 0, and $\tfrac{\text{rise}}{0}$ has no value, so it has an **[[undefined slope|undefined-slope]]**. It cannot be written as $y=mx+d$ at all.

```ng-mnemonic
id: hoy-vux
title: Horizontal or vertical?
trick: **HOY VUX**
meaning: **H**orizontal line: slope **0**, equation **y** = k.
meaning: **V**ertical line: slope **U**ndefined, equation **x** = k.
prompt: What are the slope and the equation of a horizontal line, and of a vertical line?
```

```ng-fill
id: kind-of-slope
title: What is the slope?
cols: Line | Slope
row: $y=7$ | [[0 (horizontal)]]
row: $x=7$ | [[undefined (vertical)]]
row: $2x+y=3$ | [[$-2$ (falls)]]
row: $x-y=0$ | [[1 (rises)]]
```

**In one breath:** A rising line has positive slope, a falling one negative, a horizontal line $y=k$ slope 0, and a vertical line $x=k$ an undefined slope (the run is zero).

## Two facts, two equations

Back at the canteen, a second bill arrives: 1 samosa and 4 juices for ₹80. Now we have **two** facts about the same two prices:

$$3x+2y=90,\qquad x+4y=80$$

This is a **[[pair of linear equations|pair-of-linear-equations]]**. A solution of the pair is an ordered pair that satisfies **both** at once. In general,

$$a_1x+b_1y+c_1=0,\qquad a_2x+b_2y+c_2=0$$

Many puzzles become pairs. "Two numbers add to 31 and differ by 7": $x+y=31$, $x-y=7$. You could hunt with a table (25 and 6? 20 and 11? 19 and 12!), but the equations will find it directly.

A museum charges one price for adults (₹$x$) and another for children (₹$y$). One family pays ₹540 for 2 adults and 3 children; another pays ₹530 for 3 adults and 1 child: $2x+3y=540$, $3x+y=530$.

:::tip Say what x and y stand for
Write "Let ₹x be the price of one adult ticket" before any equation. A taxi fare with a fixed charge ₹$x$ and ₹$y$ per km gives $x+5y=110$ for a 5 km ride: the fixed part has no km attached.
:::

```ng-fill
id: frame-the-pair
title: Frame the pair (do not solve yet)
cols: Situation | Pair of equations
row: Taxi: 5 km for ₹110, 9 km for ₹170 | [[$x+5y=110,\ x+9y=170$]]
row: 300 people paid ₹27 500; adults ₹120, children ₹70 | [[$x+y=300,\ 120x+70y=27500$]]
```

**In one breath:** Two facts about the same two unknowns give a pair of linear equations; a solution of the pair satisfies both at once. Always say first what each letter stands for.

## The substitution method

To solve a pair we turn it into **one** equation in **one** unknown, which we already know how to solve. The **[[substitution method|substitution-method]]** does it by writing one unknown in terms of the other.

:::skeleton Solve 3x + 2y = 90 and x + 4y = 80 by substitution
**Step 1.** From the easier equation, $x=80-4y$.<br>
**Step 2.** Put it in the other: $3(80-4y)+2y=90$, so $240-12y+2y=90$, $-10y=-150$, $y=15$.<br>
**Step 3.** Back-substitute: $x=80-4(15)=20$.<br>
**Check:** $3(20)+2(15)=90$ ✓ and $20+4(15)=80$ ✓.<br>
$$\boxed{\text{samosa ₹20, juice ₹15}}$$
:::

So the second bill settles the question the first one could not.

```ng-steps
id: substitution-steps
title: Substitution in four moves
step: **Choose** the equation where one unknown is easiest to free (a coefficient of 1 is ideal).
step: **Express** that unknown in terms of the other: $x=80-4y$.
step: **Substitute** into the other equation and solve the one-unknown equation: $y=15$.
step: **Back-substitute** to get the other unknown, then **check** in both original equations.
```

It works with any pair. Two angles of a triangle are $x^\circ$ and $y^\circ$ with $y=3x$, and the third is $72^\circ$: then $x+3x+72=180$, $4x=108$, $x=27^\circ$, $y=81^\circ$. Answers can be fractions too; do not round in the middle.

```ng-video
id: watch-substitution
title: The substitution method | Systems of equations | 8th grade | Khan Academy
youtube: https://www.youtube.com/watch?v=uzyd_mIJaoc
channel: Khan Academy
note: Afterwards, solve $x+y=31$, $x-y=7$ on paper by substitution and check your pair in both equations.
```

```ng-numerical
id: sum-difference
title: Two numbers from their sum and difference
question: Two numbers add to {{s}} and differ by {{d}}. Find the larger number.
var: s | 20 | 60 | 2
var: d | 2 | 18 | 2
answer: (s + d)/2
dp: 0
tol: 1
step: $x+y={{s}}$ and $x-y={{d}}$ give $x={{d}}+y$
step: $({{d}}+y)+y={{s}}$, so $y={{(s-d)/2}}$ and $x=$ **{{(s+d)/2}}**
```

**In one breath:** Substitution frees one unknown from one equation, puts it into the other, solves the single-unknown equation and back-substitutes. Always check the pair in both original equations.

## The elimination method

The **[[elimination method|elimination-method]]** makes one unknown cancel by adding or subtracting the equations, after scaling them so its coefficients match.

<aside class="discovery"><span class="discovery__kicker">Discovery · China, about 2 000 years ago</span><b class="discovery__title">Counting rods and the fangcheng method</b><p>The <i>Nine Chapters on the Mathematical Art</i>, put together over several centuries and in its known form by about the 1st century CE, gives a whole chapter to problems with several unknowns. The numbers of each condition were laid out as a column of counting rods on a board, and whole columns were multiplied and subtracted from one another until a column held a single unknown.</p><p class="discovery__why"><b>Why it matters here:</b> that column-by-column cancelling is the elimination method you are about to use, centuries before it was written down in Europe.</p></aside>

Two people's incomes are in the ratio 5 : 4 and their spending in the ratio 7 : 5; each saves ₹3000 a month. Let the incomes be $5x$, $4x$ and the spending $7y$, $5y$ (the [[fangcheng|fangcheng]] way: one row per fact).

:::skeleton Incomes 5 : 4, spending 7 : 5, each saves ₹3000
**Equations:** $5x-7y=3000$ … (1), $4x-5y=3000$ … (2)<br>
**Match y:** (1) × 5: $25x-35y=15000$; (2) × 7: $28x-35y=21000$<br>
**Subtract:** $3x=6000$, so $x=2000$; then $10000-7y=3000$, $y=1000$.<br>
**Check:** incomes ₹10 000 and ₹8 000; spending ₹7 000 and ₹5 000 (ratio 7 : 5) ✓
$$\boxed{\text{₹10 000 and ₹8 000}}$$
:::

**Digit puzzles** fit too. A two-digit number plus its reverse is 121, and its digits differ by 3. With tens digit $x$ and units digit $y$, the number is $10x+y$ and its reverse $10y+x$: $11(x+y)=121$, so $x+y=11$, and $x-y=3$. Adding: $2x=14$, $x=7$, $y=4$: the number 74. If the tens digit may be the **smaller** one, 47 works as well.

**Which method?** Substitution suits a coefficient of 1; elimination suits matching or easily matched coefficients.

<aside class="side-note"><b>Side note:</b> In the early 1800s Gauss used systematic elimination to work out the orbit of the asteroid Pallas from many observations; that is why the method is often called <i>Gaussian elimination</i>.</aside>

```ng-mnemonic
id: match-cancel-solve-check
title: Elimination in order
trick: **M**ake **C**hai, **S**ip **S**lowly, **C**heck
meaning: **M**ultiply to match one coefficient, **C**ancel by adding or subtracting, **S**olve for the other unknown, **S**ubstitute back, **C**heck in both equations.
prompt: What are the five steps of the elimination method?
```

```ng-video
id: watch-elimination
title: Solving systems of equations by elimination | Algebra Basics | Khan Academy
youtube: https://www.youtube.com/watch?v=vA-55wZtLeE
channel: Khan Academy
end: 6:30
note: Afterwards, solve the museum pair $2x+3y=540$, $3x+y=530$ on paper by elimination and check it against the story.
```

```ng-numerical
id: eliminate-fresh
title: Solve by elimination
question: Solve $2x+3y={{2*p+3*q}}$ and $3x-y={{3*p-q}}$. Find $x$.
var: p | 1 | 9 | 1
var: q | 1 | 9 | 1
answer: p
dp: 0
tol: 1
step: Multiply the second by 3: $9x-3y={{9*p-3*q}}$
step: Add to the first: $11x={{11*p}}$, so $x=$ **{{p}}** (and $y={{q}}$)
```

**In one breath:** Elimination scales the equations so one unknown has matching coefficients, then adds or subtracts to cancel it. Fix what each letter means first, and check your answer against the story.

## One solution, none, or infinitely many?

Does every pair have exactly one answer? Try eliminating in

$$x+2y=6,\qquad 3x+6y=18$$

Multiply the first by 3 and **both** unknowns vanish: $0=0$. The two equations are the same line, so the pair has **infinitely many** solutions. Now change 18 to 20: eliminating gives $0=2$, which is impossible, so there is **no** solution.

Compare the ratios of matching coefficients:

$$\frac{a_1}{a_2},\qquad \frac{b_1}{b_2},\qquad \frac{c_1}{c_2}$$

- $\dfrac{a_1}{a_2}\ne\dfrac{b_1}{b_2}$: a **[[unique solution|unique-solution]]**.
- $\dfrac{a_1}{a_2}=\dfrac{b_1}{b_2}=\dfrac{c_1}{c_2}$: infinitely many solutions.
- $\dfrac{a_1}{a_2}=\dfrac{b_1}{b_2}\ne\dfrac{c_1}{c_2}$: no solution.

When a coefficient is 0, do not divide by it: compare the equations directly. $x=3$ and $2x=5$ are two vertical lines, so no solution.

```ng-mnemonic
id: ratio-rule
title: Reading the three ratios
trick: **Differ → one. All equal → all. Only c differs → none.**
meaning: $\tfrac{a_1}{a_2}\ne\tfrac{b_1}{b_2}$: one solution. All three equal: every point of the line. First two equal but not the third: no solution.
prompt: How do the ratios a₁/a₂, b₁/b₂, c₁/c₂ tell you how many solutions a pair has?
```

The same test finds unknown constants. For $3x+py=7$ and $6x+4y=9$ to have one solution, $\tfrac36\ne\tfrac p4$, so $p\ne2$.

```ng-fill
id: classify-pairs
title: How many solutions?
cols: Pair | Ratios | Solutions
row: $3x-2y+5=0$, $2x+5y-1=0$ | [[$\tfrac32\ne-\tfrac25$]] | [[one]]
row: $6x+9y-15=0$, $2x+3y-5=0$ | [[$3=3=3$]] | [[infinitely many]]
row: $4x-6y+3=0$, $2x-3y+7=0$ | [[$2=2\ne\tfrac37$]] | [[none]]
```

**In one breath:** If elimination kills both unknowns, the pair has infinitely many solutions ($0=0$) or none ($0=$ a non-zero number). The ratios say which: $a_1/a_2\ne b_1/b_2$ one; all three equal, infinitely many; only $c$ differs, none.

## Seeing the answer: two lines on one graph

Each equation is a line, and a solution of the pair must lie on **both** lines. Draw both:

```ng-figure
id: canteen-lines
title: The two canteen bills as lines
svg:
<svg viewBox="0 0 340 220" role="img" aria-label="Graph of 3x + 2y = 90 and x + 4y = 80 crossing at (20, 15)" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M33,196 H324 M40,204 V5" stroke-width="1"/><path d="M318,192 L324,196 L318,200 M36,11 L40,5 L44,11" stroke-width="1"/><path d="M73,193 V199" stroke-width="1"/><path d="M106,193 V199" stroke-width="1"/><path d="M139,193 V199" stroke-width="1"/><path d="M172,193 V199" stroke-width="1"/><path d="M205,193 V199" stroke-width="1"/><path d="M238,193 V199" stroke-width="1"/><path d="M271,193 V199" stroke-width="1"/><path d="M304,193 V199" stroke-width="1"/><path d="M37,157 H43" stroke-width="1"/><path d="M37,118 H43" stroke-width="1"/><path d="M37,79 H43" stroke-width="1"/><path d="M37,40 H43" stroke-width="1"/><path d="M40,20 L139,196" class="u" stroke-width="2"/><path d="M40,118 L304,196" stroke="#E0B400" stroke-width="2"/><path d="M106,138 V196 M106,138 H40" stroke-width="1" stroke-dasharray="3 3"/><circle cx="40" cy="20" r="3" fill="currentColor" stroke="none"/><circle cx="139" cy="196" r="3" fill="currentColor" stroke="none"/><circle cx="40" cy="118" r="3" fill="currentColor" stroke="none"/><circle cx="304" cy="196" r="3" fill="currentColor" stroke="none"/><circle cx="106" cy="138" r="3" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="320" y="210" font-size="11" text-anchor="middle" font-style="italic">x (₹)</text><text x="50" y="9" font-size="11" text-anchor="start" font-style="italic">y (₹)</text><text x="106" y="210" font-size="10" text-anchor="middle">20</text><text x="172" y="210" font-size="10" text-anchor="middle">40</text><text x="238" y="210" font-size="10" text-anchor="middle">60</text><text x="28" y="161" font-size="10" text-anchor="middle">10</text><text x="28" y="122" font-size="10" text-anchor="middle">20</text><text x="28" y="83" font-size="10" text-anchor="middle">30</text><text x="28" y="44" font-size="10" text-anchor="middle">40</text><text x="50" y="24" font-size="11" text-anchor="start">(0, 45)</text><text x="143" y="188" font-size="11" text-anchor="start">(30, 0)</text><text x="50" y="112" font-size="11" text-anchor="start">(0, 20)</text><text x="300" y="186" font-size="11" text-anchor="end">(80, 0)</text><text x="122" y="118" font-size="12" text-anchor="start" font-weight="bold">(20, 15)</text><text x="80" y="40" font-size="11" text-anchor="start" class="uf">3x + 2y = 90</text><text x="198" y="145" font-size="11" text-anchor="start">x + 4y = 80</text></g></svg>
caption: 3x + 2y = 90 and x + 4y = 80 cross at (20, 15): samosa ₹20, juice ₹15.
part: 70, 73 | 3x + 2y = 90 | Through (0, 45) and (30, 0): every price pair that fits the first bill.
part: 220, 171 | x + 4y = 80 | Through (0, 20) and (80, 0): every price pair that fits the second bill.
part: 106, 138 | Point of intersection | (20, 15) is on both lines: the only pair that fits both bills.
```

The [[point of intersection|point-of-intersection]] answers the pair. Only three pictures are possible:

```ng-figure
id: three-pairs
title: Three ways two lines can sit
svg:
<svg viewBox="0 0 336 132" role="img" aria-label="Three graphs: two lines crossing at one point, two parallel lines, and two lines lying on top of each other" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M6,92 H102 M20,106 V12" stroke-width="1"/><path d="M24,96 L98,22" class="u" stroke-width="2"/><path d="M24,26 L98,84" stroke="#E0B400" stroke-width="2"/><circle cx="63" cy="57" r="3" fill="currentColor" stroke="none"/><path d="M116,92 H212 M130,106 V12" stroke-width="1"/><path d="M134,82 L208,26" class="u" stroke-width="2"/><path d="M146,96 L212,46" stroke="#E0B400" stroke-width="2"/><path d="M226,92 H322 M240,106 V12" stroke-width="1"/><path d="M244,88 L318,22" class="u" stroke-width="5" stroke-opacity="0.45"/><path d="M244,88 L318,22" stroke="#E0B400" stroke-width="1.6" stroke-dasharray="6 4"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="54" y="122" font-size="10" text-anchor="middle">intersect: one solution</text><text x="164" y="122" font-size="10" text-anchor="middle">parallel: none</text><text x="274" y="122" font-size="10" text-anchor="middle">coincide: infinitely many</text></g></svg>
caption: Intersecting, parallel or coincident lines: one solution, none, or infinitely many.
part: 63, 57 | Intersecting lines | Cross at one point: a unique solution.
part: 176, 50 | Parallel lines | Never meet: no solution.
part: 296, 42 | Coincident lines | One line on top of the other: every point is a solution.
```

These match the ratios exactly: **[[intersecting lines|intersecting-lines]]** when $\tfrac{a_1}{a_2}\ne\tfrac{b_1}{b_2}$, parallel lines when only $\tfrac{c_1}{c_2}$ differs, **[[coincident lines|coincident-lines]]** when all three are equal.

**Why equal slopes mean parallel.** If $y=mx+d_1$ and $y=mx+d_2$ shared a point, subtracting would give $0=d_1-d_2$. So when $d_1\ne d_2$ they never meet.

```ng-draw
id: draw-canteen-lines
title: Draw both canteen lines and read off the crossing
svg: ref: notes#canteen-lines
time: 5
```

```ng-explain
id: graph-vs-algebra
prompt: In three lines, say what the crossing point of two lines means for the pair of equations, and why parallel lines give no solution.
lines: 3
answer: The crossing point lies on both lines, so its coordinates satisfy both equations: it is the solution. Parallel lines have no common point, so no pair (x, y) satisfies both equations.
```

**In one breath:** Graph both equations: intersecting lines give one solution (read the crossing), parallel lines none, coincident lines infinitely many. Equal slopes with different intercepts never meet.

## Lines at work: plans, tanks and robots

**Which phone plan?** Plan A costs ₹70 a month plus ₹0.20 a minute; Plan B ₹30 plus ₹0.45 a minute. Cost $y$ for $x$ minutes: $y=70+0.2x$ and $y=30+0.45x$. They cost the same where $70+0.2x=30+0.45x$: $0.25x=40$, $x=160$ minutes, ₹102. Below 160 minutes B is cheaper; above it, A. That crossing is the **[[break-even point|break-even-point]]**.

```ng-graph
id: two-plans
title: Two phone plans: where do they cross?
x: minutes of calls | 0 | 400
y: monthly cost (₹) | 0 | 250
curve: Plan A | fa + ra*x
curve: Plan B | fb + rb*x
slider: fa | Plan A fee (₹) | 0 | 120 | 10 | 70
slider: ra | Plan A per minute (₹) | 0.05 | 0.6 | 0.05 | 0.2
slider: fb | Plan B fee (₹) | 0 | 120 | 10 | 30
slider: rb | Plan B per minute (₹) | 0.05 | 0.6 | 0.05 | 0.45
preset: The two plans | fa=70, ra=0.2, fb=30, rb=0.45
preset: Equal rates | fa=70, ra=0.3, fb=30, rb=0.3
note: The fee is the y-intercept and the rate is the slope. Equal rates give parallel lines: the cheaper plan stays cheaper for ever.
```

**A filling tank.** The water level is $y=2.5x+10$ cm after $x$ minutes: it starts at 10 cm (the intercept) and rises 2.5 cm a minute (the slope). After 6 minutes it is at 25 cm; it reaches 60 cm when $2.5x=50$, at 20 minutes.

**Two robots.** Robot 1 starts at the origin and repeats "2 right, 3 up": its corners lie on $y=1.5x$. Robot 2 starts at (5, 0) and repeats "1 right, 3 up": $y=3(x-5)$. Then $1.5x=3x-15$ gives $x=10$, $y=15$, and (10, 15) is a corner of both paths.

**Intercepts and counts.** The line $y=mx+d$ (with $m\ne0$) meets the x-axis where $0=mx+d$, at $x=-\tfrac{d}{m}$. Infinitely many lines have a given slope (all parallel), but exactly one has that slope **and** passes through a given point. Temperature conversion $F=\tfrac95C+32$ is a line too: 25 °C is 77 °F, and 104 °F is 40 °C.

```ng-numerical
id: break-even
title: When do two plans cost the same?
question: Plan A costs ₹{{fa}} plus ₹{{ra}} a minute; Plan B costs ₹{{fb}} plus ₹{{ra+d:2}} a minute. After how many minutes do they cost the same?
var: fa | 50 | 100 | 10
var: fb | 10 | 40 | 10
var: ra | 0.1 | 0.3 | 0.05
var: d | 0.1 | 0.3 | 0.05
answer: (fa - fb)/d
unit: minutes
dp: 0
tol: 1
step: Equal costs: ${{fa}}+{{ra}}x={{fb}}+{{ra+d:2}}x$
step: ${{fa-fb}}={{d:2}}x$, so $x=$ **{{(fa-fb)/d:0}} minutes**
```

**In one breath:** Fixed charge plus rate gives a line whose intercept is the fixed part and whose slope is the rate; two such lines cross at the break-even point. The x-intercept of $y=mx+d$ is $-\tfrac dm$.

## Going further (enrichment, not assessed)

The book's starred questions turn harder stories into pairs. Two with our own numbers:

- **Angles of a cyclic quadrilateral:** opposite angles add to 180° (Chapter 5). If $\angle A=(2x+4)^\circ$, $\angle C=(4x-10)^\circ$, $\angle B=(3y+5)^\circ$, $\angle D=(y+15)^\circ$, then $6x-6=180$ and $4y+20=180$: $x=31$, $y=40$; the angles are 66°, 125°, 114°, 55°.
- **A train's speed:** distance = speed × time. If 5 km/h faster saves 4 hours and 5 km/h slower costs 6 hours, then $(v+5)(t-4)=vt$ and $(v-5)(t+6)=vt$. Expanding, the $vt$ terms cancel and leave a pair: $-4v+5t=20$, $6v-5t=30$. So $v=25$ km/h, $t=24$ h and the distance is 600 km.
- **Three unknowns:** the *Nine Chapters* solved three equations in three unknowns by the same cancelling; Class 11 returns to it.

```ng-explain
id: why-product-cancels
prompt: In two lines, explain why the train problem, which starts with products like (v + 5)(t − 4), still gives a pair of linear equations.
lines: 2
answer: Expanding (v + 5)(t − 4) gives vt − 4v + 5t − 20, and the vt on both sides cancels. What remains has v and t only to the power 1, so it is linear.
```

**In one breath:** Harder stories (cyclic quadrilaterals, trains, ages) still reduce to two linear equations once each fact is written down and like terms cancel; three unknowns yield to the same elimination idea.

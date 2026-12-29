# Ch 11 · Three Dimensional Geometry

Stand in a room and look at a wire stretched from one corner of the floor to the opposite corner of the ceiling. How do you tell someone exactly where it runs? You need two facts and no more: ***a point it passes through, and which way it goes.*** This whole chapter is those two facts. Questions about *angles* use only the direction. Questions about *meeting* use the points too. Questions about *distance* use both.

*Read beside the book:* [NCERT Mathematics Part II, Chapter 11](https://ncert.nic.in/textbook.php?lemh2=5-7). Planes are not in the 2026–27 syllabus, so this chapter is about lines only.

:::tip You need from earlier
- **Points $(x,y,z)$ and distance** (Class 11, Introduction to Three Dimensional Geometry).
- **Dot product:** zero means a right angle (Class 12 Ch 10).
- **Cross product** by a determinant: at right angles to both vectors (Class 12 Ch 10).
- **Two linear equations** in two unknowns (Class 10).
:::

## One room for the whole chapter

*NCERT 11.1 · Class 11 revision*

The room is 2 m wide ($x$), 4 m long ($y$) and 4 m high ($z$). A floor corner is the [[origin]] $O$. These stay with us to the last page:

- the **wire**, from $O$ to the far ceiling corner $P(2,4,4)$
- the **cable**, across the ceiling from $(2,0,4)$ to $(0,4,4)$
- the **lamp**, at $(1,0,4)$

```ng-figure
id: ch11-room
title: The room
svg: <svg viewBox="0 0 330 240" role="img" aria-label="A room 2 m by 4 m by 4 m drawn as a box, with a wire from the floor corner O to the opposite ceiling corner P, a cable across the ceiling and a lamp on a ceiling edge" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M84,180L32,220L232,220L284,180Z" fill="currentColor" fill-opacity="0.1" stroke="none"/><g opacity="0.6"><path d="M84,180L32,220" stroke-width="1.1"/><path d="M84,180L284,180" stroke-width="1.1"/><path d="M84,180L84,36" stroke-width="1.1"/><path d="M32,220L232,220" stroke-width="1.1"/><path d="M32,220L32,76" stroke-width="1.1"/><path d="M284,180L232,220" stroke-width="1.1"/><path d="M284,180L284,36" stroke-width="1.1"/><path d="M232,220L232,76" stroke-width="1.1"/><path d="M84,36L32,76" stroke-width="1.1"/><path d="M84,36L284,36" stroke-width="1.1"/><path d="M32,76L232,76" stroke-width="1.1"/><path d="M284,36L232,76" stroke-width="1.1"/></g><path d="M84,180L232,76" class="u" stroke-width="3"/><path d="M32,76L284,36" stroke-width="3"/><circle cx="58" cy="56" r="6" fill="#E0B400" stroke="none"/><circle cx="84" cy="180" r="4" fill="currentColor" stroke="none"/><circle cx="232" cy="76" r="4" fill="currentColor" stroke="none"/><text x="92" y="197" text-anchor="start" font-size="13" fill="currentColor" stroke="none">O</text><text x="240" y="92" text-anchor="start" font-size="13" fill="currentColor" stroke="none">P</text><text x="44" y="40" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">lamp</text><text x="24" y="228" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">x</text><text x="304" y="184" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">y</text><text x="84" y="22" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">z</text><text x="118" y="168" text-anchor="start" font-size="13" fill="currentColor" stroke="none">wire</text><text x="196" y="28" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">cable</text></svg>
caption: One corner is the origin. The three edges that meet there are the axes.
part: 158, 127 | The wire | From O to P. It climbs 2 across, 4 along and 4 up.
part: 128, 65 | The cable | It stays on the ceiling, so z = 4 all along it.
part: 58, 56 | The lamp | At (1, 0, 4), the middle of a ceiling edge.
part: 180, 208 | The floor | Every point of the floor has z = 0. It is the xy-plane.
```

Two readings are worth having at once. A [[coordinate plane|coordinate-planes]] is where *one* coordinate is zero: $z=0$ is the floor. An axis is where *two* are zero: on the $x$-axis, $y=0$ and $z=0$.

So the point of the $x$-axis nearest to $(a,b,c)$ is $(a,0,0)$. Its distance is $\sqrt{b^2+c^2}$: the coordinate you walk along drops out.

```ng-numerical
id: num-distance-from-axis
title: Distance of a point from an axis
question: Find the distance of the point $({{a}},{{b}},{{c}})$ from the $x$-axis.
var: a | 1 | 6 | 1
var: b | 1 | 6 | 1
var: c | 1 | 6 | 1
answer: sqrt(b^2+c^2)
unit: units
dp: 3
step: The foot of the perpendicular on the $x$-axis is $({{a}},0,0)$.
step: Distance $=\sqrt{\,{{b}}^2+{{c}}^2}=\sqrt{\,{{b^2+c^2:0}}\,}=$ **{{sqrt(b^2+c^2):3}} units**
```

**In one breath:** One zero coordinate puts you on a wall or the floor; two put you on an axis. The distance from an axis uses the other two coordinates.

## Three angles, one condition

*NCERT 11.2 · Examples 1, 4 · Exercise 11.1*

A line through $O$ makes angles $\alpha,\beta,\gamma$ with the $x$-, $y$- and $z$-axes. These are its [[direction angles|direction-angles]]. Their cosines $l,m,n$ are the [[direction cosines|direction-cosines]].

<figure class="fig" id="ch11-direction-box">
<svg viewBox="0 0 320 190" role="img" aria-label="A box with edges a, b and c along the x-, y- and z-axes; its diagonal OP has length root of a squared plus b squared plus c squared and makes angle gamma with the z-axis" fill="none" stroke="currentColor">
<path d="M110,130 L40,182 M110,130 H305 M110,130 V12" stroke-width="1"/>
<path d="M70,160 H220 L260,130 M220,160 V70 L260,40 V130 M220,70 H70 V160 M70,70 L110,40 H260" stroke-width="1" stroke-dasharray="4 3" opacity="0.7"/>
<path d="M110,130 L70,160" class="u" stroke-width="3"/><path d="M110,130 H260" class="u" stroke-width="3"/><path d="M110,130 V40" class="u" stroke-width="3"/>
<path d="M110,130 L220,70" stroke="#E0B400" stroke-width="3"/><circle cx="220" cy="70" r="4" fill="#E0B400" stroke="none"/>
<path d="M110,98 A32,32 0 0 1 138.1,114.7"/>
<g fill="currentColor" stroke="none" font-size="13"><text x="116" y="146">O</text><text x="226" y="66">P</text><text x="76" y="140">a</text><text x="190" y="146">b</text><text x="96" y="84">c</text><text x="114" y="118">γ</text><text x="30" y="178">x</text><text x="308" y="134">y</text><text x="106" y="10">z</text></g>
</svg>
<figcaption>A line is the diagonal of a box with edges a, b, c. Each direction cosine is an edge divided by the diagonal: cos γ = c ÷ OP.</figcaption>
</figure>

For the wire the diagonal is $\sqrt{4+16+16}=6$, so $l=\frac26$, $m=\frac46$ and $n=\frac46$. Square and add:

$$\left(\tfrac13\right)^2+\left(\tfrac23\right)^2+\left(\tfrac23\right)^2=1$$

That is Pythagoras in the box, divided by the diagonal squared. So it is true for every line.

:::formula The condition on direction cosines
$$l^2+m^2+n^2=1$$
:::

<figure class="fig" id="ch11-squares">
<svg viewBox="0 0 320 96" role="img" aria-label="A bar of length 1 cut into one ninth, four ninths and four ninths" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="20" y="34" width="31" height="26" class="uf" fill-opacity="0.75" stroke="none"/><rect x="51" y="34" width="124.5" height="26" class="uf" fill-opacity="0.4" stroke="none"/><rect x="175.5" y="34" width="124.5" height="26" class="uf" fill-opacity="0.2" stroke="none"/><rect x="20" y="34" width="280" height="26"/><text x="35" y="24" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">l²</text><text x="113" y="24" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">m²</text><text x="238" y="24" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">n²</text><text x="35" y="80" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">1/9</text><text x="113" y="80" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">4/9</text><text x="238" y="80" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">4/9</text></svg>
<figcaption>One whole, shared by three squares. These are the shares of the wire.</figcaption>
</figure>

You are therefore not free to choose all three angles. Two of them nearly fix the third.

:::skeleton Worked example: the third angle (2 marks)
*A line makes $60°$ with the $x$-axis and $45°$ with the $y$-axis. What angle does it make with the $z$-axis?*

$n^2=1-\cos^2 60°-\cos^2 45°=1-\dfrac14-\dfrac12=\dfrac14$ [1]

$n=\pm\dfrac12$, so $\gamma=\boxed{60°\text{ or }120°}$ [1]
:::

:::tip Some angles are impossible
$30°$ with one axis and $45°$ with another cannot happen: $\dfrac34+\dfrac12$ is already more than 1.
:::

```ng-fill
id: fill-cosines-known
title: Lines you should know on sight
cols: Line | $l,\ m,\ n$
row: The $x$-axis | [[1, 0, 0]]
row: The $z$-axis | [[0, 0, 1]]
row: Equal angles with all three axes | [[$\pm\dfrac{1}{\sqrt3}$ each]]
row: $90°,\ 45°,\ 135°$ | [[$0,\ \dfrac{1}{\sqrt2},\ -\dfrac{1}{\sqrt2}$]]
```

**In one breath:** Direction cosines are the cosines of the angles with the axes. Their squares always add to 1, so they share out one whole.

## Any numbers in the same ratio

*NCERT 11.2 · Example 2 · Exercise 11.1*

The wire climbs $2,4,4$. Half of it climbs $1,2,2$. Both describe the same direction. Any three numbers in proportion to $l,m,n$ are [[direction ratios|direction-ratios]]. A line has endless sets of ratios, but only two sets of cosines: one for each way along it.

```ng-mnemonic
id: ratios-to-cosines
title: Direction ratios to direction cosines
trick: **Divide by the root of the sum of squares**
meaning: $l=\dfrac{a}{\sqrt{a^2+b^2+c^2}}$, and $m$, $n$ come the same way from $b$ and $c$.
meaning: Direction cosines obey $l^2+m^2+n^2=1$; direction ratios can be any proportional numbers.
prompt: How do you turn direction ratios a, b, c into direction cosines?
```

:::skeleton Worked example: ratios to cosines (2 marks)
*A line has direction ratios $-6,\ 2,\ 3$. Find its direction cosines.*

$\sqrt{(-6)^2+2^2+3^2}=\sqrt{49}=7$ [1]

$\boxed{-\dfrac67,\ \dfrac27,\ \dfrac37}$, or all three signs changed for the opposite way [1]
:::

:::tip All signs or none
Walking the other way changes *every* sign. Changing one sign gives a different line.
:::

```ng-numerical
id: num-ratio-to-cosine
title: The cosine with the vertical
question: A cable has direction ratios {{a}}, {{b}}, {{c}}. What is the cosine of the angle it makes with the $z$-axis?
var: a | 1 | 4 | 1
var: b | 1 | 4 | 1
var: c | 2 | 6 | 1
answer: c/sqrt(a^2+b^2+c^2)
dp: 3
step: Root of the sum of squares: $\sqrt{ {{a^2+b^2+c^2:0}} }={{sqrt(a^2+b^2+c^2):3}}$
step: $n=\dfrac{ {{c}} }{ {{sqrt(a^2+b^2+c^2):3}} }=$ **{{c/sqrt(a^2+b^2+c^2):3}}**
```

**In one breath:** Ratios only say the direction, so any multiple will do. Divide by $\sqrt{a^2+b^2+c^2}$ to turn them into cosines.

## Two points give a direction

*NCERT 11.2.1 · Examples 3, 5 · Exercise 11.1*

From $(x_1,y_1,z_1)$ to $(x_2,y_2,z_2)$ the steps are $x_2-x_1,\ y_2-y_1,\ z_2-z_1$. Those are the direction ratios. The length of the segment is the number you divide by.

:::skeleton Worked example: direction cosines from two points (2 marks)
*Find the direction cosines of the line through $(1,-2,3)$ and $(3,4,-6)$.*

End minus start: $2,\ 6,\ -9$ [1]

$\sqrt{4+36+81}=11$, so they are $\boxed{\dfrac{2}{11},\ \dfrac{6}{11},\ -\dfrac{9}{11}}$ [1]
:::

```ng-video
id: video-direction-of-a-line
title: The direction of a line in 3D
youtube: https://www.youtube.com/watch?v=UXgiobhYfBc
channel: Khan Academy India - English
note: Afterwards draw the box of the section above from memory for the ratios 2, 3, 6 and write its diagonal and the three cosines beside it.
```

Three points are [[collinear]] when the step from the first to the second runs the same way as the step from the second to the third.

<figure class="fig" id="ch11-collinear">
<svg viewBox="0 0 330 150" role="img" aria-label="Three points A, B, C; the step from B to C is twice the step from A to B in the same direction" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M40,130L109,95.5" class="u" stroke-width="2.6"/><path d="M117,91.5L110.3,100.4L105.8,91.5Z" class="uf" stroke="none"/><path d="M120,90L268,16" stroke-width="2.6"/><path d="M276,12L269.3,20.9L264.8,12Z" fill="currentColor" stroke="none"/><circle cx="40" cy="130" r="4" fill="currentColor" stroke="none"/><circle cx="120" cy="90" r="5" fill="#E0B400" stroke="none"/><circle cx="280" cy="10" r="4" fill="currentColor" stroke="none"/><text x="52" y="142" text-anchor="start" font-size="13" fill="currentColor" stroke="none">A</text><text x="130" y="104" text-anchor="start" font-size="13" fill="currentColor" stroke="none">B</text><text x="288" y="28" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">C</text><text x="66" y="98" text-anchor="end" font-size="13" fill="currentColor" stroke="none">2, 3, 4</text><text x="178" y="44" text-anchor="end" font-size="13" fill="currentColor" stroke="none">4, 6, 8</text></svg>
<figcaption>The second step is twice the first, in the same direction, and both touch B.</figcaption>
</figure>

:::skeleton Worked example: collinear points (2 marks)
*Show that $A(1,2,-1)$, $B(3,5,3)$ and $C(7,11,11)$ are collinear.*

$AB$ has ratios $2,3,4$ and $BC$ has ratios $4,6,8$, which are proportional. So $AB\parallel BC$ [1]

$B$ lies on both, so $A$, $B$, $C$ are on one line [1]
:::

:::tip Say the second sentence
Proportional ratios prove only that the lines are parallel. The shared point $B$ makes them one line. That sentence carries a mark.
:::

```ng-numerical
id: num-collinear-point
title: Find the missing coordinate
question: The points $(1,2,3)$, $({{1+a}},{{2+b}},{{3+c}})$ and $({{1+3*a}},{{2+3*b}},z)$ are collinear. Find $z$.
var: a | 1 | 4 | 1
var: b | 1 | 5 | 1
var: c | 1 | 6 | 1
answer: 3+3*c
dp: 0
step: First step: ${{a}},\ {{b}},\ {{c}}$.
step: From the first point to the third: ${{3*a}},\ {{3*b}},\ z-3$. That is 3 times as far.
step: $z-3=3\times{{c}}$, so $z=$ **{{3+3*c}}**
```

**In one breath:** Direction ratios are end minus start. Proportional steps with a shared point mean one straight line.

## Start somewhere, then keep stepping

*NCERT 11.3.1 · Example 6 · Exercise 11.2*

Now the line itself. Go from $O$ to any point $A$ on it, along the [[position vector|position-vector]] $\vec a$. Then take $\lambda$ steps of $\vec b$, a vector [[parallel]] to the line.

<figure class="fig" id="ch11-line-lambda">
<svg viewBox="0 0 330 180" role="img" aria-label="From the origin O the vector a reaches the point A on a line; adding lambda times b slides along the line; points for lambda equal to minus 1, 0, 1 and 2 are marked" fill="none" stroke="currentColor">
<line x1="20" y1="75" x2="315" y2="16" class="u" stroke-width="2"/>
<line x1="95" y1="160" x2="110" y2="57" stroke-width="1.5"/><polygon points="110,57 103.3,67.8 113.2,69.3" fill="currentColor" stroke="none"/>
<line x1="95" y1="160" x2="240" y2="31" stroke="#E0B400" stroke-width="2.5"/><polygon points="240,31 227.7,35.2 234.4,42.7" fill="#E0B400" stroke="none"/>
<line x1="110" y1="57" x2="175" y2="44" class="u" stroke-width="4"/>
<g class="uf" stroke="none"><circle cx="45" cy="70" r="4"/><circle cx="110" cy="57" r="4"/><circle cx="175" cy="44" r="4"/><circle cx="240" cy="31" r="4"/></g>
<g fill="currentColor" stroke="none" font-size="12"><text x="80" y="174">O (origin)</text><text x="86" y="118">a</text><text x="180" y="108">r = a + 2b</text><text x="140" y="68">b</text><text x="26" y="58">λ = −1</text><text x="90" y="44">λ = 0</text><text x="155" y="32">λ = 1</text><text x="219" y="19">λ = 2</text></g>
</svg>
<figcaption>Go to A along a, then slide along the line in steps of b. λ counts the steps; negative λ goes backwards.</figcaption>
</figure>

:::formula Vector equation of a line
$$\vec r=\vec a+\lambda\vec b$$

$\vec a$ = a point on it · $\vec b$ = its direction · $\lambda$ = how many steps
:::

The number $\lambda$ is a [[parameter]]. Each value gives one point, and each point has one value. The wire is

$$\vec r=\lambda(\hat i+2\hat j+2\hat k)$$

At $\lambda=0$ we are at $O$, at $\lambda=1$ in the middle, and at $\lambda=2$ at $P$.

:::skeleton Worked example: is the point on the line? (2 marks)
*Write the line through $A(4,-1,3)$ parallel to $2\hat i+3\hat j-6\hat k$. Does it pass through $(8,5,-9)$?*

$\boxed{\vec r=(4\hat i-\hat j+3\hat k)+\lambda(2\hat i+3\hat j-6\hat k)}$ [1]

$x$: $4+2\lambda=8$ gives $\lambda=2$. Then $y=-1+6=5$ and $z=3-12=-9$. Both agree, so yes [1]
:::

```ng-video
id: video-equation-of-a-line
title: The equation of a line in space
youtube: https://www.youtube.com/watch?v=UR7bf8yjYHQ
channel: Khan Academy India - English
note: Then write the line through $(1,-2,4)$ parallel to $2\hat i+\hat j-3\hat k$ in both forms on paper, without looking back.
```

:::tip One line, many equations
Start from another point of the line, or double $\vec b$, and the equation looks different. The line is the same. So your answer may differ from the book's and still be right.
:::

```ng-numerical
id: num-point-on-line
title: Which step are we at?
question: The line $\vec r=(\hat i+2\hat j-\hat k)+\lambda({{p}}\hat i+{{q}}\hat j+{{s}}\hat k)$ passes through a point whose $x$-coordinate is {{1+p*t}}. What is the $z$-coordinate of that point?
var: p | 2 | 5 | 1
var: q | 2 | 5 | 1
var: s | 2 | 6 | 1
var: t | 2 | 4 | 1
answer: s*t-1
dp: 0
step: $1+{{p}}\lambda={{1+p*t}}$, so $\lambda={{t}}$
step: $z=-1+{{s}}\times{{t}}=$ **{{s*t-1}}**
```

**In one breath:** $\vec r=\vec a+\lambda\vec b$ says: get to the line, then slide along it. One value of $\lambda$ for each point.

## The same line without vectors

*NCERT 11.3.1 · Example 6 · Exercise 11.2*

Write $\vec r=x\hat i+y\hat j+z\hat k$ and match the three components:

$$\begin{aligned}x&=x_1+a\lambda\\ y&=y_1+b\lambda\\ z&=z_1+c\lambda\end{aligned}$$

These are the [[parametric equations|parametric-equations]]. As a point, $(x_1+a\lambda,\ y_1+b\lambda,\ z_1+c\lambda)$ is the [[general point|general-point]], the key to half of this chapter. Solve each one for $\lambda$ and set the three equal:

:::formula Cartesian equation of a line
$$\frac{x-x_1}{a}=\frac{y-y_1}{b}=\frac{z-z_1}{c}$$

The numbers taken away are the point. The numbers below are the direction.
:::

The [[Cartesian form|cartesian-form]] can have a zero below. The cable has ratios $-1,2,0$, so it is written

$$\frac{x-2}{-1}=\frac y2=\frac{z-4}{0}$$

Nobody is dividing by zero. It is shorthand for "$z$ never changes": $\dfrac{x-2}{-1}=\dfrac y2$ and $z=4$.

```ng-fill
id: fill-special-lines
title: Lines along the axes
cols: Line | Equations
row: The $x$-axis | [[$y=0,\ z=0$]]
row: Parallel to the $z$-axis, through $(2,5,1)$ | [[$x=2,\ y=5$]]
row: Parallel to the $y$-axis, through $(2,5,1)$ | [[$x=2,\ z=1$]]
```

**In one breath:** Solve each coordinate for $\lambda$ and set the answers equal. A zero below means that coordinate stays fixed.

## Tidy it before you read it

*NCERT 11.3, 11.4 · Exercise 11.2*

You may read off the point and the direction only when each top is exactly $x-x_1$, with coefficient $+1$. Examiners disguise lines on purpose.

:::skeleton Worked example: an untidy line (2 marks)
*Find a point on, and direction ratios of, the line $\dfrac{3-x}{2}=\dfrac{2y-6}{5}=z+1$.*

$\dfrac{x-3}{-2}=\dfrac{y-3}{5/2}=\dfrac{z-(-1)}{1}$ [1]

Point $\boxed{(3,3,-1)}$. Ratios $-2,\ \dfrac52,\ 1$, that is $\boxed{-4,\ 5,\ 2}$ [1]
:::

Two moves cover every case. For $3-x$, change the sign above *and* below. For $2y-6$, take the 2 out and send it below.

:::tip The sign of the point
$z+1$ is $z-(-1)$, so the point has $z=-1$. The sign you see is never the sign you want.
:::

```ng-fill
id: fill-read-the-line
title: Read the point and the direction ratios
cols: Line | Point; ratios
row: $\tfrac{x-1}{2}=\tfrac{y+3}{4}=\tfrac{z-5}{-1}$ | [[$(1,-3,5)$; $\ 2,4,-1$]]
row: $\tfrac{1-x}{3}=\tfrac{y-2}{2}=\tfrac z5$ | [[$(1,2,0)$; $\ -3,2,5$]]
row: $3x-1=6y+2=1-z$ | [[$\left(\tfrac13,-\tfrac13,1\right)$; $\ 2,1,-6$]]
row: $(2\hat i-\hat j)+\lambda(\hat i+\hat j-3\hat k)$ | [[$(2,-1,0)$; $\ 1,1,-3$]]
```

**In one breath:** Make every coefficient $+1$ first. Then the point is what is taken away, and the direction is what stands below.

## Through two points, and through a wall

*NCERT 11.3 · Miscellaneous Exercise*

Two points give a direction, so they give a line: $\vec r=\vec a+\lambda(\vec b-\vec a)$. At $\lambda=0$ you are at the first point, at $\lambda=1$ at the second.

:::skeleton Worked example: where does it hit the floor? (3 marks)
*A laser beam passes through $A(1,5,6)$ and then $B(3,3,3)$. Where does it meet the floor $z=0$?*

Direction $B-A$: $2,-2,-3$ [1]

General point: $(1+2\lambda,\ 5-2\lambda,\ 6-3\lambda)$ [1]

$6-3\lambda=0$ gives $\lambda=2$, so the beam lands at $\boxed{(5,1,0)}$ [1]
:::

Any "where does it cross…" question goes the same way: write the general point, put in the condition, solve for $\lambda$, and go back for the point.

```ng-numerical
id: num-hits-floor
title: Where does the beam land?
question: A beam leaves $({{a}},{{b}},{{3*t}})$ in the direction ${{p}}\hat i+{{q}}\hat j-3\hat k$. What is the $x$-coordinate of the point where it meets the plane $z=0$?
var: a | 1 | 5 | 1
var: b | 1 | 5 | 1
var: p | 2 | 5 | 1
var: q | 2 | 4 | 1
var: t | 1 | 4 | 1
answer: a+p*t
dp: 0
step: $z={{3*t}}-3\lambda=0$ gives $\lambda={{t}}$
step: $x={{a}}+{{p}}\times{{t}}=$ **{{a+p*t}}**
```

**In one breath:** Two points: start at one, step by the difference. For any crossing, put the condition into the general point.

## The angle ignores where the lines are

*NCERT 11.4 · Examples 7, 8 · Exercise 11.2*

Two lines in space need not meet, yet they still have an angle. Slide one, without turning it, until it touches the other. Sliding changes the point, not the direction. So only $\vec b_1$ and $\vec b_2$ matter.

<figure class="fig" id="ch11-slide">
<svg viewBox="0 0 330 176" role="img" aria-label="Two lines that do not meet; a dashed copy of the second is slid across to touch the first and the angle is marked there" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M14,142L196,81.3" class="u" stroke-width="3"/><path d="M230,20L310,120" stroke-width="3"/><path d="M90,53.3L170,153.3" stroke-width="2.4" stroke-dasharray="5 4"/><path d="M248,52L136.7,79.8" stroke="#E0B400" stroke-width="2"/><path d="M128,82L136.5,74.7L138.9,84.4Z" fill="#E0B400" stroke="none"/><path d="M156.6,94.5A28,28 0 0 1 147.5,125.2" stroke-width="1.6"/><circle cx="130" cy="103.3" r="3.5" fill="currentColor" stroke="none"/><text x="168" y="120" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">θ</text><text x="30" y="120" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">L₁</text><text x="306" y="140" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">L₂</text><text x="176" y="172" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">L₂, slid across</text></svg>
<figcaption>Slide L₂ until it touches L₁. The angle between the lines is θ, although they never meet.</figcaption>
</figure>

Two crossing lines make two angles that add to $180°$. We quote the [[acute one|acute-angle]], and the [[modulus|absolute-value]] picks it for us.

:::formula Angle between two lines
$$\cos\theta=\frac{|\vec b_1\cdot\vec b_2|}{|\vec b_1|\,|\vec b_2|}$$

$$=\frac{|a_1a_2+b_1b_2+c_1c_2|}{\sqrt{a_1^2+b_1^2+c_1^2}\,\sqrt{a_2^2+b_2^2+c_2^2}}$$
:::

:::skeleton Worked example: the wire and the cable (2 marks)
*Find the angle between lines with direction ratios $1,2,2$ and $-1,2,0$.*

$\vec b_1\cdot\vec b_2=-1+4+0=3$, with lengths $3$ and $\sqrt5$ [1]

$\cos\theta=\dfrac{3}{3\sqrt5}=\dfrac{1}{\sqrt5}$

$\theta=\boxed{\cos^{-1}\dfrac{1}{\sqrt5}\approx63.4°}$ [1]
:::

```ng-video
id: video-angle-between-lines
title: Angle between two lines
youtube: https://www.youtube.com/watch?v=r4hNmx5AEI0
channel: Khan Academy India - English
note: Then find the angle between lines with direction ratios 1, 2, 2 and 2, 2, 1 on paper. You should get $\cos\theta=\dfrac89$.
```

```ng-numerical
id: num-angle-between-lines
title: Angle between two lines
question: Two lines have direction ratios ${{a}},{{b}},{{c}}$ and ${{d}},{{e}},{{f}}$. Find $\cos\theta$, where $\theta$ is the angle between them.
var: a | 1 | 3 | 1
var: b | -2 | 2 | 1
var: c | 1 | 3 | 1
var: d | 1 | 3 | 1
var: e | 1 | 3 | 1
var: f | -2 | 2 | 1
answer: abs(a*d+b*e+c*f)/(sqrt(a^2+b^2+c^2)*sqrt(d^2+e^2+f^2))
dp: 3
step: $a_1a_2+b_1b_2+c_1c_2=({{a}})({{d}})+({{b}})({{e}})+({{c}})({{f}})={{a*d+b*e+c*f:0}}$
step: Magnitudes: $\sqrt{\,{{a^2+b^2+c^2:0}}\,}$ and $\sqrt{\,{{d^2+e^2+f^2:0}}\,}$
step: $\cos\theta=\dfrac{\lvert{{a*d+b*e+c*f:0}}\rvert}{\sqrt{\,{{a^2+b^2+c^2:0}}\,}\sqrt{\,{{d^2+e^2+f^2:0}}\,}}=$ **{{abs(a*d+b*e+c*f)/(sqrt(a^2+b^2+c^2)*sqrt(d^2+e^2+f^2)):3}}**
```

**In one breath:** Angle means directions only. Dot product over the two lengths, with the modulus, gives the acute angle.

## At right angles, or side by side

*NCERT 11.4 · Exercise 11.2 · Miscellaneous Exercise*

Two special answers are worth testing before any inverse cosine.

:::formula Perpendicular and parallel lines
Perpendicular: $a_1a_2+b_1b_2+c_1c_2=0$

Parallel: $\dfrac{a_1}{a_2}=\dfrac{b_1}{b_2}=\dfrac{c_1}{c_2}$
:::

:::skeleton Worked example: find the unknown (2 marks)
*For which $k$ are these two lines [[perpendicular]]?*

$$\begin{gathered}\frac{1-x}{2}=\frac{y+3}{k}=\frac{z-2}{4}\\[4pt]\frac{x+2}{k}=\frac{y-1}{3}=\frac{5-z}{1}\end{gathered}$$

Tidied, the ratios are $-2,k,4$ and $k,3,-1$ [1]

$-2k+3k-4=0$, so $\boxed{k=4}$ [1]
:::

```ng-video
id: video-parallel-perpendicular
title: Parallel and perpendicular lines in space
youtube: https://www.youtube.com/watch?v=7MOT17YwKdw
channel: Khan Academy India - English
note: Then write direction ratios for one line parallel and two different lines perpendicular to 1, 2, 2.
```

```ng-fill
id: fill-perp-parallel
title: Perpendicular, parallel or neither?
cols: Ratios | Verdict
row: $1,2,2$ and $2,1,-2$ | [[perpendicular: $2+2-4=0$]]
row: $2,-4,6$ and $-1,2,-3$ | [[parallel: each is $-2$ times]]
row: $1,2,2$ and $2,4,5$ | [[neither: dot is 20, not in ratio]]
row: $3,0,1$ and $0,5,0$ | [[perpendicular: the dot is 0]]
```

**In one breath:** Dot zero: at right angles. Ratios in proportion: parallel. Tidy both lines before you test.

## A line at right angles to two others

*NCERT 11.4 with 10.6.3*

A direction at right angles to both $\vec b_1$ and $\vec b_2$ is exactly what the [[cross product|cross-product]] makes.

<figure class="fig" id="ch11-cross">
<svg viewBox="0 0 320 176" role="img" aria-label="Two directions lying on a flat sheet and their cross product standing straight up from it" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M30,150L230,150L300,96L100,96Z" class="uf" fill-opacity="0.14" stroke="none"/><path d="M30,150L230,150" stroke-width="1"/><path d="M230,150L300,96" stroke-width="1"/><path d="M300,96L100,96" stroke-width="1"/><path d="M100,96L30,150" stroke-width="1"/><path d="M150,126L241,118.7" class="u" stroke-width="2.8"/><path d="M250,118L240.4,123.8L239.6,113.8Z" class="uf" stroke="none"/><path d="M150,126L188,106.2" class="u" stroke-width="2.8"/><path d="M196,102L189.4,111.1L184.8,102.2Z" class="uf" stroke="none"/><path d="M150,126L150,31" stroke="#E0B400" stroke-width="3.2"/><path d="M150,22L155,32L145,32Z" fill="#E0B400" stroke="none"/><text x="204" y="140" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">b₁</text><text x="212" y="92" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">b₂</text><text x="160" y="30" text-anchor="start" font-size="13" fill="currentColor" stroke="none">b₁ × b₂</text></svg>
<figcaption>Lay two pens on a table for the two directions. A third pen standing up is at right angles to both.</figcaption>
</figure>

:::skeleton Worked example: perpendicular to both (3 marks)
*Find the line through $(2,-1,3)$ perpendicular to lines with direction ratios $2,-1,1$ and $1,3,-1$.*

$\vec b=\begin{vmatrix}\hat i&\hat j&\hat k\\2&-1&1\\1&3&-1\end{vmatrix}$ [1]

$\vec b=-2\hat i+3\hat j+7\hat k$ [1]

$\boxed{\dfrac{x-2}{-2}=\dfrac{y+1}{3}=\dfrac{z-3}{7}}$ [1]
:::

Check in ten seconds: $-4-3+7=0$ and $-2+9-7=0$.

```ng-numerical
id: num-perp-both
title: The third number
question: A line is perpendicular to two lines whose direction ratios are ${{a}},0,{{p}}$ and $0,{{b}},{{q}}$. Its direction ratios are ${{-p*b}},\ {{-a*q}},\ n$. Find $n$.
var: a | 1 | 4 | 1
var: b | 1 | 4 | 1
var: p | 1 | 5 | 1
var: q | 1 | 5 | 1
answer: a*b
dp: 0
step: Dot with the first line: ${{a}}\times({{-p*b}})+{{p}}n=0$, so $n=$ **{{a*b}}**
step: Check with the second: ${{b}}\times({{-a*q}})+{{q}}\times{{a*b}}=0$
```

**In one breath:** To be perpendicular to two lines, take the cross product of their directions. Two dot products of zero check it.

## Do they really meet?

*NCERT 11.5 · board favourite*

On a map two roads cross. On the ground one may be a flyover. In space, *looking* crossed proves nothing.

```ng-figure
id: ch11-plan
title: One pair of lines, two views
svg: <svg viewBox="0 0 330 190" role="img" aria-label="Two pictures of the same pair of lines: seen from above they cross, seen from the side one passes above the other" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="12" y="28" width="142" height="122" rx="6" stroke-width="1" opacity="0.6"/><rect x="176" y="28" width="142" height="122" rx="6" stroke-width="1" opacity="0.6"/><path d="M29.6,137.8L116.4,57.2" class="u" stroke-width="3"/><path d="M29.6,79.3L136,104" stroke-width="3"/><circle cx="80" cy="91" r="5" fill="#E0B400" stroke="none"/><path d="M193.6,123.4L300,74" class="u" stroke-width="3"/><path d="M199.2,118.2L288.8,55.8" stroke-width="3"/><path d="M244,100L244,87" stroke="#E0B400" stroke-width="3.4"/><circle cx="244" cy="100" r="3" fill="currentColor" stroke="none"/><circle cx="244" cy="87" r="3" fill="currentColor" stroke="none"/><text x="83" y="18" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">from above</text><text x="247" y="18" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">from the side</text><text x="83" y="170" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">they cross</text><text x="247" y="170" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">a gap of 1</text><text x="128" y="54" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">L₁</text><text x="36" y="72" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">L₂</text><text x="305" y="106" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">L₁</text><text x="276" y="50" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">L₂</text></svg>
caption: From above, x and y agree. From the side, the heights do not.
part: 80, 124 | They seem to cross | Here x and y are equal for both lines. This is what two equations tell you.
part: 244, 130 | The third check | The heights are 4 and 5. The lines miss each other.
```

Two lines need two parameters, $\lambda$ and $\mu$: two people reach a crossing after different numbers of steps. Match two coordinates to find $\lambda$ and $\mu$. Then *test* the third.

:::skeleton Worked example: do the lines meet? (3 marks)
*Show that $\vec r=(\hat i-3\hat j+2\hat k)+\lambda(\hat i+2\hat j+\hat k)$ and $\vec r=(5\hat i+7\hat k)+\mu(2\hat i-\hat j+3\hat k)$ [[intersect|point-of-intersection]], and find where.*

General points: $(1+\lambda,\ -3+2\lambda,\ 2+\lambda)$ and $(5+2\mu,\ -\mu,\ 7+3\mu)$ [1]

$x$ and $y$: $\lambda-2\mu=4$ and $2\lambda+\mu=3$, so $\lambda=2$, $\mu=-1$ [1]

$z$: $2+2=4$ and $7-3=4$. They agree, so the lines meet, at $\boxed{(3,1,4)}$ [1]
:::

Lift the second line by 1, so that it starts at height 8. The first two equations do not change, but now $z$ gives 4 and 5. That is the drawing above.

:::tip The third line is the proof
Two equations in two unknowns nearly always have a solution. It proves nothing until the third coordinate agrees.
:::

```ng-explain
id: explain-third-check
prompt: In three lines, say why equal $x$ and equal $y$ are not enough for two lines in space to meet. Use the flyover.
lines: 3
```

**In one breath:** Two names, $\lambda$ and $\mu$. Two coordinates to find them, the third to decide.

## Lines that can never meet

*NCERT 11.5*

In a flat plane, two lines either meet or are parallel. Space has a third case. Lines that are not parallel and still never meet are [[skew|skew-lines]]: no single plane holds them both. Parallel lines and crossing lines are [[coplanar]].

```ng-figure
id: skew-lines-room
title: One line on the floor, one on the ceiling
svg:
<svg viewBox="0 0 330 185" role="img" aria-label="Line L1 lies on the floor and line L2 on the ceiling, in different directions; the vertical gold segment joining them is the shortest distance" fill="none" stroke="currentColor">
<path d="M20,165 H230 L305,120 H95 Z" fill="currentColor" fill-opacity="0.07" stroke-width="1"/>
<path d="M20,65 H230 L305,20 H95 Z" fill="currentColor" fill-opacity="0.07" stroke-width="1"/>
<line x1="70" y1="135" x2="255" y2="150" class="u" stroke-width="3"/>
<line x1="100" y1="65" x2="240" y2="20" class="u" stroke-width="3"/>
<line x1="222" y1="147.3" x2="212" y2="29" stroke-width="1.5" stroke-dasharray="5 4"/>
<g fill="currentColor" stroke="none"><circle cx="222" cy="147.3" r="4"/><circle cx="212" cy="29" r="4"/></g>
<line x1="168.5" y1="143" x2="168.5" y2="43" stroke="#E0B400" stroke-width="4"/>
<path d="M168.5,133 L178.5,133.8 V143.8 M168.5,53 L178,50 V40" stroke-width="1"/>
<g fill="currentColor" stroke="none" font-size="13"><text x="262" y="156">L₁</text><text x="246" y="15">L₂</text><text x="24" y="180">floor</text><text x="24" y="80">ceiling</text></g>
</svg>
caption: Skew lines always lie in two parallel planes, like a floor and a ceiling. The shortest distance is the height of the room.
part: 168.5, 93 | Shortest distance | Perpendicular to both lines, so it runs along $\vec b_1\times\vec b_2$.
part: 217, 90 | The join $\vec a_2-\vec a_1$ | It connects the two given points and is usually slanted, so it is longer than the gold segment.
part: 105, 138 | Line L₁ | Through $\vec a_1$ in the direction $\vec b_1$.
part: 125, 57 | Line L₂ | Through $\vec a_2$ in the direction $\vec b_2$.
```

```ng-fill
id: fill-skew-edges
title: Our room: meet, parallel or skew?
cols: Pair | Verdict
row: Wire and the floor edge on the $x$-axis | [[meet, at $O$]]
row: Wire and cable | [[skew]]
row: A floor edge and the ceiling edge above it | [[parallel]]
row: The $z$-axis and the cable | [[skew]]
```

**In one breath:** Skew means not parallel and not meeting. Skew lines always lie in two parallel planes, like a floor and a ceiling.

## The shortest bridge

*NCERT 11.5.1 · Example 9 · Exercise 11.2*

How close does the wire come to the cable? Lay the shortest straight bridge between them. If it leaned towards either line, we could shorten it by sliding that end. So the shortest one is at right angles to *both* lines: the [[common perpendicular|common-perpendicular]]. Its length is the [[shortest distance|shortest-distance]].

```ng-figure
id: ch11-bridge
title: Wire, cable and the bridge between them
svg: <svg viewBox="0 0 330 240" role="img" aria-label="The room again: the wire from O to P, the cable across the ceiling, the short gold bridge ST between them and the dashed join from O to Q" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M84,180L32,220L232,220L284,180Z" fill="currentColor" fill-opacity="0.1" stroke="none"/><g opacity="0.6"><path d="M84,180L32,220" stroke-width="1.1"/><path d="M84,180L284,180" stroke-width="1.1"/><path d="M84,180L84,36" stroke-width="1.1"/><path d="M32,220L232,220" stroke-width="1.1"/><path d="M32,220L32,76" stroke-width="1.1"/><path d="M284,180L232,220" stroke-width="1.1"/><path d="M284,180L284,36" stroke-width="1.1"/><path d="M232,220L232,76" stroke-width="1.1"/><path d="M84,36L32,76" stroke-width="1.1"/><path d="M84,36L284,36" stroke-width="1.1"/><path d="M32,76L232,76" stroke-width="1.1"/><path d="M284,36L232,76" stroke-width="1.1"/></g><path d="M84,180L232,76" class="u" stroke-width="3"/><path d="M32,76L284,36" stroke-width="3"/><path d="M84,180L32,76" stroke-width="1.8" stroke-dasharray="5 4"/><path d="M199.1,99.1L200,49.3" stroke="#E0B400" stroke-width="4.5"/><circle cx="199.1" cy="99.1" r="4" fill="currentColor" stroke="none"/><circle cx="200" cy="49.3" r="4" fill="currentColor" stroke="none"/><circle cx="84" cy="180" r="4" fill="currentColor" stroke="none"/><circle cx="32" cy="76" r="4" fill="currentColor" stroke="none"/><text x="92" y="197" text-anchor="start" font-size="13" fill="currentColor" stroke="none">O</text><text x="22" y="66" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">Q</text><text x="212" y="112" text-anchor="start" font-size="13" fill="currentColor" stroke="none">S</text><text x="194" y="32" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">T</text><text x="240" y="92" text-anchor="start" font-size="13" fill="currentColor" stroke="none">P</text></svg>
caption: The gold bridge meets both lines at right angles. The dashed join does not.
part: 199, 74 | The bridge ST | Length 4/3 m. It runs along b₁ × b₂.
part: 58, 129 | The join OQ | From the given point of one line to the given point of the other. Its shadow on the bridge's direction is d.
part: 128, 65 | The cable | Direction b₂ = −1, 2, 0.
part: 124, 152 | The wire | Direction b₁ = 1, 2, 2.
```

We do not need to know where the bridge stands. Its direction is $\vec b_1\times\vec b_2$. Take the join of any two points, $\vec a_2-\vec a_1$, and find how much of it runs along that direction. That is its [[projection]].

:::formula Shortest distance between skew lines
$$d=\left|\frac{(\vec a_2-\vec a_1)\cdot(\vec b_1\times\vec b_2)}{|\vec b_1\times\vec b_2|}\right|$$

Lines $\vec r=\vec a_1+\lambda\vec b_1$ and $\vec r=\vec a_2+\mu\vec b_2$
:::

:::skeleton Worked example: how far is the wire from the cable? (3 marks)
*Find the shortest distance between $\vec r=\lambda(\hat i+2\hat j+2\hat k)$ and $\vec r=(2\hat i+4\hat k)+\mu(-\hat i+2\hat j)$.*

$\vec a_2-\vec a_1=2\hat i+4\hat k$ [½]

$\vec b_1\times\vec b_2=-4\hat i-2\hat j+4\hat k$, of length $6$ [1½]

$d=\left|\dfrac{-8+0+16}{6}\right|=\boxed{\dfrac43\text{ m}}$ [1]
:::

```ng-video
id: video-skew-distance
title: Distance between skew lines, the idea first
youtube: https://www.youtube.com/watch?v=t7vDAe3-PV8
channel: Khan Academy India - English
note: The first two minutes are a 3D animation. Pause there and hold two pens as skew lines; find the shortest gap with a ruler, then watch the formula arrive.
```

```ng-mnemonic
id: join-dot-cross
title: Shortest distance between skew lines
trick: **Join · cross ÷ size of cross**
meaning: **Join** the two given points: $\vec a_2-\vec a_1$. **Cross** the two directions: $\vec b_1\times\vec b_2$.
meaning: Dot them, divide by $\lvert\vec b_1\times\vec b_2\rvert$, take the modulus. Parallel lines need the other formula.
prompt: Say the skew-line shortest-distance formula in words.
```

```ng-draw
id: draw-bridge
title: Draw the room, both lines and the bridge
svg: ref: notes#ch11-bridge
time: 4
```

```ng-derive
id: derive-skew-formula
title: Derive the shortest-distance formula
prompt: The skew lines $\vec r=\vec a_1+\lambda\vec b_1$ and $\vec r=\vec a_2+\mu\vec b_2$ are given. Derive the formula for the shortest distance between them, with a figure.
time: 7
check: Figure: both lines, given points $S$ and $T$, and the shortest segment $PQ$ | 1
check: $PQ$ is perpendicular to both lines, so it runs along $\hat n=\dfrac{\vec b_1\times\vec b_2}{\lvert\vec b_1\times\vec b_2\rvert}$ | 1.5
check: $\overrightarrow{ST}=\vec a_2-\vec a_1$, and $d$ is the projection of $\overrightarrow{ST}$ on $\hat n$ | 1.5
check: Formula, with the modulus | 1
```

```ng-steps
id: steps-shortest-distance
title: Shortest distance between two skew lines
step: Put both lines in standard form and read $\vec a_1,\vec b_1,\vec a_2,\vec b_2$.
step: Find $\vec a_2-\vec a_1$.
step: Find $\vec b_1\times\vec b_2$ by the determinant, then its magnitude.
step: Take the dot product $(\vec a_2-\vec a_1)\cdot(\vec b_1\times\vec b_2)$.
step: Divide, take the modulus, write "units". Zero means the lines intersect.
```

```ng-numerical
id: num-skew-distance
title: Shortest distance with fresh numbers
question: Find the shortest distance between the lines $\vec r=(\hat i+2\hat j+\hat k)+\lambda(\hat i+\hat j)$ and $\vec r=({{p}}\hat i+{{q}}\hat j+{{r}}\hat k)+\mu(\hat j+2\hat k)$.
var: p | 4 | 8 | 1
var: q | 3 | 4 | 1
var: r | 3 | 7 | 1
answer: (2*p-2*q+r+1)/3
unit: units
dp: 2
step: Join: $\vec a_2-\vec a_1={{p-1:0}}\hat i+({{q-2:0}})\hat j+{{r-1:0}}\hat k$
step: Cross: $\vec b_1\times\vec b_2=2\hat i-2\hat j+\hat k$, with magnitude $\sqrt{4+4+1}=3$
step: Dot: $2({{p-1:0}})-2({{q-2:0}})+{{r-1:0}}={{2*p-2*q+r+1:0}}$
step: $d=\dfrac{ {{2*p-2*q+r+1:0}} }{3}=$ **{{(2*p-2*q+r+1)/3:2}} units**
```

**In one breath:** Join the given points, cross the directions, take the join's shadow along the cross. Zero means the lines meet.

## When the lines come in Cartesian form

*NCERT 11.5.1 · Exercise 11.2*

Nothing new happens. Tidy, read two points and two directions, and go on as before. The top is one determinant: the join in the first row, then the two directions.

:::skeleton Worked example: Cartesian lines (5 marks)
*Find the shortest distance between these lines.*

$$\begin{gathered}\frac{x-1}{2}=\frac{2-y}{2}=\frac{z+1}{3}\\[4pt]\frac{x-3}{4}=\frac{1-y}{1}=\frac{z-4}{3}\end{gathered}$$

Points $(1,2,-1)$ and $(3,1,4)$. Directions $2,-2,3$ and $4,-1,3$ [1]

$\vec a_2-\vec a_1=2\hat i-\hat j+5\hat k$ [½]

$\vec b_1\times\vec b_2=-3\hat i+6\hat j+6\hat k$, of length $\sqrt{81}=9$ [2]

Dot product: $2(-3)+(-1)(6)+5(6)=18$ [½]

$d=\dfrac{18}{9}=\boxed{2\text{ units}}$ [1]
:::

```ng-derive
id: derive-shortest-distance
title: Shortest distance, Cartesian form
prompt: Find the shortest distance between the lines $$\begin{gathered}\frac{x-1}{2}=\frac{y}{1}=\frac{z-2}{2}\\[4pt]\frac{x-4}{2}=\frac{3-y}{2}=\frac{2-z}{1}\end{gathered}$$
time: 8
check: Points $(1,0,2)$ and $(4,3,2)$; directions $2,1,2$ and $2,-2,-1$ | 1
check: $\vec a_2-\vec a_1=3\hat i+3\hat j$ | 0.5
check: $\vec b_1\times\vec b_2=3\hat i+6\hat j-6\hat k$, magnitude $9$ | 1.5
check: Formula written | 0.5
check: $d=\dfrac{\lvert9+18+0\rvert}{9}=3$ units | 1.5
```

**In one breath:** Tidy both lines, then join, cross, dot, divide. Every sign slip in this question happens in the tidying.

## Parallel lines need another formula

*NCERT 11.5.2 · Example 10*

Parallel lines have $\vec b_1\times\vec b_2=\vec0$, so the skew formula gives $\dfrac00$. It is not wrong. It has no bridge direction to use, because every direction square to one line is square to the other.

Fix a rail 3 m straight above the wire and parallel to it. Is the gap 3 m? No: straight up is not the short way.

<figure class="fig" id="ch11-parallel">
<svg viewBox="0 0 320 214" role="img" aria-label="Two parallel sloping lines; the vertical gap is 3 and the shorter perpendicular gap is root 5" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M70,196L211.6,69.3" class="u" stroke-width="3"/><path d="M70,82L143.6,16.1" class="u" stroke-width="3"/><path d="M70,196L70,82" stroke-width="1.8" stroke-dasharray="5 4"/><path d="M70,82L126.6,145.3" stroke="#E0B400" stroke-width="4"/><path d="M119.9,151.3L113.9,144.6L120.6,138.6" stroke-width="1.1"/><circle cx="70" cy="196" r="4" fill="currentColor" stroke="none"/><circle cx="70" cy="82" r="4" fill="currentColor" stroke="none"/><circle cx="126.6" cy="145.3" r="4" fill="currentColor" stroke="none"/><text x="56" y="140" text-anchor="end" font-size="13" fill="currentColor" stroke="none">3</text><text x="118" y="118" text-anchor="start" font-size="13" font-weight="700" fill="currentColor" stroke="none">d</text><text x="58" y="206" text-anchor="end" font-size="13" fill="currentColor" stroke="none">A₁</text><text x="58" y="78" text-anchor="end" font-size="13" fill="currentColor" stroke="none">A₂</text><text x="214" y="86" text-anchor="start" font-size="13" fill="currentColor" stroke="none">line 1</text><text x="150" y="30" text-anchor="start" font-size="13" fill="currentColor" stroke="none">line 2</text></svg>
<figcaption>Drawn true to scale. Straight up is 3 m; the shortest gap d is √5 m.</figcaption>
</figure>

The join leans at an angle $\theta$ to the lines, so $d=|\vec a_2-\vec a_1|\sin\theta$. A sine is what the cross product carries:

:::formula Distance between parallel lines
$$d=\frac{|\vec b\times(\vec a_2-\vec a_1)|}{|\vec b|}$$

$\vec b$ = the common direction
:::

:::skeleton Worked example: the wire and the rail (3 marks)
*Find the distance between $\vec r=\lambda(\hat i+2\hat j+2\hat k)$ and $\vec r=3\hat k+\mu(\hat i+2\hat j+2\hat k)$.*

Same $\vec b$, so parallel. $|\vec b|=3$ and $\vec a_2-\vec a_1=3\hat k$ [1]

$\vec b\times3\hat k=6\hat i-3\hat j$, of length $3\sqrt5$ [1]

$d=\dfrac{3\sqrt5}{3}=\boxed{\sqrt5\approx2.24\text{ m}}$ [1]
:::

```ng-numerical
id: num-parallel-distance
title: Two parallel pipes
question: Two pipes run in the direction $2\hat i+\hat j+2\hat k$. One passes through the origin and the other through $(0,0,{{h}})$. How far apart are they?
var: h | 1 | 9 | 1
answer: h*sqrt(5)/3
unit: units
dp: 2
step: $\vec b\times{{h}}\hat k={{h}}\hat i-{{2*h}}\hat j$, of length ${{h}}\sqrt5$
step: $|\vec b|=3$, so $d=\dfrac{ {{h}}\sqrt5}{3}=$ **{{h*sqrt(5)/3:2}} units**
```

**In one breath:** Parallel lines: cross the join with the common direction, divide by its length. Test for parallel before you choose the formula.

## The nearest point of a line

*Not a section of the book, but asked almost every year*

Where on the wire is the lamp nearest? That point is the [[foot of the perpendicular|foot-of-the-perpendicular]]. Take the general point $Q(\lambda,2\lambda,2\lambda)$ and let it slide.

```ng-graph
id: ch11-lamp-distance
title: Slide along the wire and watch the distance
x: λ (steps) | 0 | 2
y: distance (m) | 0 | 5
curve: distance | sqrt((x-1)^2+(2*x)^2+(2*x-h)^2)
slider: h | lamp height $h$ (m) | 0 | 4 | 0.5 | 4
preset: our lamp | h=4
preset: on the floor | h=0
note: For $h=4$ the lowest point is at $\lambda=1$. Lower the lamp and the nearest point slides down the wire, to $\lambda=\dfrac{1+2h}{9}$.
```

The curve has one lowest point, and there the string is square to the wire. So replace "nearest" by "dot product zero".

:::skeleton Worked example: the lamp and the wire (3 marks)
*Find the foot of the perpendicular from $A(1,0,4)$ to $\dfrac x1=\dfrac y2=\dfrac z2$, and its length.*

$Q(\lambda,2\lambda,2\lambda)$, and $AQ$ has ratios $\lambda-1,\ 2\lambda,\ 2\lambda-4$ [1]

$1(\lambda-1)+2(2\lambda)+2(2\lambda-4)=0$, so $9\lambda=9$ and $\lambda=1$ [1]

Foot $\boxed{(1,2,2)}$, length $\sqrt{0+4+4}=\boxed{2\sqrt2\text{ m}}$ [1]
:::

:::tip Dot with the line, not with the point
The two directions are $AQ$ and the line. Students often dot the line with $A$ itself.
:::

```ng-numerical
id: num-foot-of-perpendicular
title: Find the foot with fresh numbers
question: $Q$ is the foot of the perpendicular from $P({{a}},{{b}},{{c}})$ to the line $\dfrac{x-1}{1}=\dfrac{y}{2}=\dfrac{z-2}{2}$. Find the $x$-coordinate of $Q$.
var: a | 2 | 6 | 1
var: b | 1 | 5 | 1
var: c | 3 | 7 | 1
answer: 1+((a-1)+2*b+2*(c-2))/9
dp: 2
step: General point: $Q(1+\lambda,\ 2\lambda,\ 2+2\lambda)$
step: $PQ$ has ratios $\lambda-{{a-1:0}},\ 2\lambda-{{b}},\ 2\lambda-{{c-2:0}}$
step: $1(\lambda-{{a-1:0}})+2(2\lambda-{{b}})+2(2\lambda-{{c-2:0}})=0$
step: $9\lambda={{(a-1)+2*b+2*(c-2):0}}$, so $\lambda={{((a-1)+2*b+2*(c-2))/9:3}}$
step: $x=1+\lambda=$ **{{1+((a-1)+2*b+2*(c-2))/9:2}}**
```

**In one breath:** General point, ratios to it, dot with the line's direction, equal to zero. Solve for $\lambda$ and go back.

## The mirror image

*Not a section of the book; board favourite*

Fold space about the line. The point $P$ lands on its [[image|image-of-a-point]] $P'$, as far behind the line as $P$ is in front. So the foot $Q$ is the [[mid-point|midpoint]] of $PP'$.

<figure class="fig" id="ch11-foot-image">
<svg viewBox="0 0 320 190" role="img" aria-label="A point P above a line, the foot Q of the perpendicular from P on the line, and the image P dash on the other side with Q as mid-point" fill="none" stroke="currentColor">
<line x1="20" y1="120" x2="300" y2="80" class="u" stroke-width="2.5"/>
<line x1="150" y1="25" x2="160" y2="100" stroke-width="1.5"/>
<line x1="160" y1="100" x2="170" y2="175" stroke-width="1.5" stroke-dasharray="5 4"/>
<polyline points="170.9,98.4 172.2,108.3 161.3,109.9" stroke-width="1"/>
<g fill="#E0B400" stroke="none"><circle cx="150" cy="25" r="4"/><circle cx="160" cy="100" r="4"/><circle cx="170" cy="175" r="4"/></g>
<g font-size="13" fill="currentColor" stroke="none"><text x="160" y="28">P (given point)</text><text x="92" y="130">Q (foot)</text><text x="180" y="180">P′ (image)</text><text x="262" y="76">line</text></g>
</svg>
<figcaption>PQ is square to the line, and PQ = QP′.</figcaption>
</figure>

:::formula Image of a point in a line
$$P'=2Q-P$$

Double the foot, take away the point.
:::

For the lamp:

$$P'=2(1,2,2)-(1,0,4)=(1,4,0)$$

That is a point on the floor, at the opposite edge.

:::skeleton Worked example: foot, distance and image (5 marks)
*Find the image of $P(5,-3,2)$ in the line $\dfrac{x-1}{2}=\dfrac{y+2}{1}=\dfrac{z-3}{-2}$, and the distance of $P$ from the line.*

$Q(1+2\lambda,\ -2+\lambda,\ 3-2\lambda)$ [1]

$PQ$: $2\lambda-4,\ \lambda+1,\ 1-2\lambda$ [1]

$2(2\lambda-4)+(\lambda+1)-2(1-2\lambda)=0$, so $9\lambda=9$ and $\lambda=1$ [1]

$Q(3,-1,1)$, and $PQ=\sqrt{4+4+1}=\boxed{3\text{ units}}$ [1]

$P'=2Q-P=\boxed{(1,1,0)}$ [1]
:::

```ng-steps
id: steps-foot-and-image
title: Foot of the perpendicular and image
step: Put the line equal to $\lambda$ and write the general point $Q$ with $\lambda$ in it.
step: Write the direction ratios of $PQ$ (coordinates of $Q$ minus those of $P$).
step: $PQ\perp$ line: (direction ratios of $PQ$) · (direction ratios of the line) $=0$. Solve for $\lambda$.
step: Substitute $\lambda$ to get the foot $Q$; the distance is $\lvert PQ\rvert$.
step: Image: $Q$ is the mid-point of $PP'$, so $P'=2Q-P$.
```

```ng-draw
id: draw-foot-image
title: Draw P, the foot Q and the image P′
svg: ref: notes#ch11-foot-image
time: 2
```

```ng-fill
id: fill-image
title: Foot known: write the image
cols: Point and foot | Image
row: $P(1,0,4)$, $Q(1,2,2)$ | [[$(1,4,0)$]]
row: $P(2,3,-1)$, $Q(4,1,0)$ | [[$(6,-1,1)$]]
row: $P(3,5,7)$ in the $x$-axis: foot $(3,0,0)$ | [[$(3,-5,-7)$]]
```

**In one breath:** The foot is half-way to the image. Find the foot, then $P'=2Q-P$.

## Two answers, one, or none

*Board favourite*

Which points of the wire are exactly 3 m from the lamp? Tie a 3 m string to the lamp and sweep it round.

```ng-figure
id: ch11-reach
title: How many points at a given distance?
svg: <svg viewBox="0 0 330 196" role="img" aria-label="The wire as a level line of length 6 with the lamp above its middle; three strings of lengths 2.83, 3 and 4.12 reach it" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M16,150L310,150" class="u" stroke-width="3"/><path d="M162,25.5L162,150" stroke="#E0B400" stroke-width="3"/><path d="M162,25.5L118,150" stroke-width="1.8"/><path d="M162,25.5L206,150" stroke-width="1.8"/><path d="M162,25.5L30,150" stroke-width="1.6" stroke-dasharray="5 4"/><path d="M162,25.5L294,150" stroke-width="1.6" stroke-dasharray="5 4"/><circle cx="30" cy="150" r="4" fill="currentColor" stroke="none"/><circle cx="118" cy="150" r="4" fill="currentColor" stroke="none"/><circle cx="162" cy="150" r="4" fill="currentColor" stroke="none"/><circle cx="206" cy="150" r="4" fill="currentColor" stroke="none"/><circle cx="294" cy="150" r="4" fill="currentColor" stroke="none"/><circle cx="162" cy="25.5" r="6" fill="#E0B400" stroke="none"/><text x="176" y="29.5" text-anchor="start" font-size="13" fill="currentColor" stroke="none">lamp</text><text x="30" y="172" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">O</text><text x="294" y="172" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">P</text><text x="162" y="172" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">1</text><text x="118" y="172" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">2/3</text><text x="206" y="172" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">4/3</text><text x="162" y="190" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">values of λ</text><text x="74" y="90" text-anchor="end" font-size="13" fill="currentColor" stroke="none">√17</text></svg>
caption: The wire laid flat, true to scale. Below the shortest length the string never arrives.
part: 162, 100 | Shortest: 2√2 m | Length about 2.83 m. One point only, the foot.
part: 197, 125 | 3 m | Two points, equally far on each side of the foot.
part: 56, 125 | √17 m | Both ends of the wire are this far from the lamp.
```

:::skeleton Worked example: points at a given distance (3 marks)
*Find the points of $\dfrac x1=\dfrac y2=\dfrac z2$ at a distance of 3 units from $A(1,0,4)$.*

$(\lambda-1)^2+(2\lambda)^2+(2\lambda-4)^2=9$ [1]

$9\lambda^2-18\lambda+8=0$, so $(3\lambda-2)(3\lambda-4)=0$ [1]

$\lambda=\dfrac23$ or $\dfrac43$, which give

$\boxed{\left(\dfrac23,\dfrac43,\dfrac43\right)\text{ and }\left(\dfrac43,\dfrac83,\dfrac83\right)}$ [1]
:::

A quadratic in $\lambda$ gives two points, one, or none. One root means you have found the foot.

:::tip From a point on the line itself
Then no quadratic is needed. If $|\vec b|=3$ and the distance is 6, take $\lambda=\pm2$.
:::

```ng-numerical
id: num-given-distance
title: Along the line, both ways
question: From the point $(1,2,3)$ on the line $\dfrac{x-1}{2}=\dfrac{y-2}{1}=\dfrac{z-3}{2}$ you move {{3*t}} units in the direction of increasing $x$. What is your $x$-coordinate now?
var: t | 1 | 9 | 1
answer: 1+2*t
dp: 0
step: One step of $\lambda$ covers $\sqrt{4+1+4}=3$ units.
step: ${{3*t}}$ units is $\lambda={{t}}$
step: $x=1+2\times{{t}}=$ **{{1+2*t}}**
```

**In one breath:** Square the distance to the general point and solve for $\lambda$. Two points, one or none, by how long the string is.

## Which tool does this question want?

*Whole chapter · Miscellaneous Exercise*

Ask what the question needs: the directions, the points, or both.

```ng-fill
id: fill-choose-tool
title: Name the first step
cols: The question says | First step
row: "angle", "perpendicular", "parallel" | [[directions only: dot, or compare ratios]]
row: "perpendicular to two lines" | [[cross product]]
row: "do they intersect?" | [[two general points, $\lambda$ and $\mu$]]
row: "shortest distance" | [[same direction? then choose the formula]]
row: "foot", "nearest", "image" | [[general point, dot $=0$]]
row: "at a distance of 7" | [[general point, distance squared]]
```

```ng-explain
id: explain-chapter
prompt: Explain to a friend in four lines how a point and a direction fix a line, and which of the two you need for an angle, a meeting and a distance.
lines: 4
```

**In one breath:** A point and a direction. Angles use the directions, meetings use the points, distances use both.

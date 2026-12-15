# Ch 2 · Introduction to Linear Polynomials

A taxi meter, a phone plan, a water tank emptying, a row of tiles growing by the same number every time: all of them follow a rule of one simple shape, *start + step × how many*. In algebra that shape is a **[[linear polynomial]]**, and on a graph it is a **straight line**. This chapter builds the words first ([[term]], [[variable]], [[coefficient]], [[degree]]), then uses linear polynomials to solve problems, spot patterns, model growth and decay, and finally draw them as lines whose tilt and height you can read at a glance.

:::tip You need from earlier
- **Algebraic expressions** (Class 7–8): $3x+5$ means "three times a number, plus five".
- **Solving simple equations** (Class 7–8): do the same thing to both sides.
- **Negative numbers:** $3\times(-2)=-6$ and $(-2)^2=4$.
- **Plotting points** (Class 9, Chapter 1): $(x,\,y)$ is across first, then up.
:::

**Where this goes next:** Class 10 Chapter 2, *Polynomials*, and Chapter 3, *Pair of Linear Equations in Two Variables*; in this book, Chapter 8 (sequences) and Chapter 13 (*Two Variables, One Line*).

## Letters for numbers: where algebra came from

Using a letter for a number you do not know yet feels ordinary now, but it took people more than a thousand years to settle how to write it.

<aside class="discovery"><span class="discovery__kicker">Discovery · India, 628 CE</span><b class="discovery__title">Unknowns named by colours</b><p>Brahmagupta's <i>Brāhmasphuṭasiddhānta</i> gives rules for solving equations. Indian algebraists called the first unknown <i>yāvat-tāvat</i> ("as much as so much") and further unknowns by colours, such as <i>kālaka</i> (black) and <i>nīlaka</i> (blue).</p><p class="discovery__why"><b>Why it matters here:</b> a colour or a letter is just a name for a number you have not found yet. That is all a variable is.</p></aside>

<aside class="discovery"><span class="discovery__kicker">Discovery · Baghdad, c. 820 CE</span><b class="discovery__title">Balance both sides</b><p>Al-Khwārizmī wrote a book on solving equations by two moves: moving a subtracted amount to the other side, and cancelling equal amounts from both sides. The first move, <i>al-jabr</i>, gave us the word <b>algebra</b>.</p><p class="discovery__why"><b>Why it matters here:</b> every linear equation in this chapter is solved by keeping both sides in balance.</p></aside>

<aside class="discovery"><span class="discovery__kicker">Discovery · London, 1557</span><b class="discovery__title">Two parallel lines for "equals"</b><p>Robert Recorde, tired of writing "is equal to" again and again, drew two short parallel lines in <i>The Whetstone of Witte</i>, because, he said, no two things could be more equal.</p><p class="discovery__why"><b>Why it matters here:</b> the "=" in $2x+3=11$ is barely 470 years old. In 1591 François Viète began using letters for whole classes of numbers, and algebra as you write it was born.</p></aside>

```ng-fill
id: history-check
title: Who gave us what?
cols: Idea | Where it came from
row: Unknowns named by colours | [[Brahmagupta, India, 628]]
row: The word *algebra* | [[al-Khwārizmī, Baghdad, c. 820]]
row: The sign = | [[Robert Recorde, 1557]]
```

**In one breath:** Indian, Arabic and European mathematicians slowly turned words into symbols: colours for unknowns, balancing both sides, the equals sign, letters for numbers. Algebra is that shorthand.

## Expressions: terms, variables and coefficients

A school canteen sells veg rolls at ₹30 each and juice at ₹20 a glass, and charges ₹10 for delivery to a classroom. If a class orders $x$ rolls and $y$ juices, the bill is

$$30x+20y+10$$

This is an **[[algebraic expression|algebraic-expression]]**. Its parts have names:

- **terms:** the pieces joined by + or −: $30x$, $20y$ and $10$;
- **variables:** the letters that can take different values: $x$ and $y$ (earlier books called them *letter-numbers*);
- **coefficients:** the numbers multiplying the variables: 30 is the coefficient of $x$, 20 of $y$;
- **[[constant]] term:** the term with no variable: $10$.

Now a courtyard $l$ m long and $w$ m wide gets a steel edging along both lengths at ₹120 a metre, a brick edging along both widths at ₹90 a metre, and floor tiles at ₹400 a square metre. The cost is

$$240l+180w+400lw$$

Here one term, $400lw$, has **two variables multiplied together**: the tile cost depends on the area, not on one side alone.

Last, bend a 24 cm wire into rectangles. If one side is $x$ cm, the other is $(12-x)$ cm (the two sides make half the wire). The area is $x(12-x)=12x-x^2$: **one variable**, but with a square in it.

```ng-video
id: watch-variables-expressions
title: What are variables, expressions, and equations? | Introduction to algebra | Algebra I | Khan Academy
youtube: https://www.youtube.com/watch?v=vDqOoI-4Z6M
channel: Khan Academy
note: Then write your own expression with three terms on paper and label each variable, coefficient and constant.
```

```ng-fill
id: parts-check
title: Name the parts of $7p-3q+12$
cols: Part | Answer
row: Terms | [[$7p$, $-3q$, $12$]]
row: Coefficient of $q$ | [[$-3$ (the sign goes with it)]]
row: Constant term | [[$12$]]
```

**In one breath:** An algebraic expression is made of terms; letters are variables, the numbers in front of them are coefficients, and a term with no letter is the constant. The sign before a term belongs to its coefficient.

## Polynomials in one variable, and their degree

From here on we use expressions with **one** variable, such as $12x-x^2$, $3z+7$ or $5y^3+y^2+2y-1$. When the variable appears only with **whole-number powers** (0, 1, 2, 3, …), the expression is a **[[polynomial]] in one variable**, also called a **[[univariate]]** polynomial ("one variable").

The **highest power** of the variable is the **degree** of the polynomial, and it gives the polynomial its name:

| Example | Degree | Name |
|---|---|---|
| $8$ (that is, $8x^0$) | 0 | constant |
| $3z+7$ | 1 | **linear** |
| $x^2+5x+1$ | 2 | quadratic |
| $5y^3+y^2+2y-1$ | 3 | cubic |

```ng-mnemonic
id: clqc
title: Names by degree, 0 to 3
trick: **C**an **L**ions **Q**uietly **C**limb? (0, 1, 2, 3)
meaning: **C**onstant (0) · **L**inear (1) · **Q**uadratic (2) · **C**ubic (3).
prompt: Name polynomials of degree 0, 1, 2 and 3.
```

Two things students get wrong:

- **A missing power has coefficient 0.** In $2x^4+5x^2-x+9$ there is no $x^3$ term, so the coefficient of $x^3$ is $0$.
- **The sign travels with the number.** In $9x^3+5x^2-8x-10$ the constant term is $-10$, and the coefficient of $x$ is $-8$.

:::tip Not every expression is a polynomial
$\dfrac{1}{x}+2$ and $\sqrt{x}+1$ are **not** polynomials: the powers of $x$ are $-1$ and $\tfrac12$, not whole numbers. A plain number like $-9$ **is** a polynomial, of degree 0.
:::

```ng-fill
id: degree-check
title: Degree and name
cols: Polynomial | Degree | Name
row: $4t-11$ | [[1]] | [[linear]]
row: $6-y^2+2y$ | [[2]] | [[quadratic]]
row: $-9$ | [[0]] | [[constant]]
```

**In one breath:** A polynomial in one variable uses only whole-number powers of that variable. Its highest power is its degree: 0 constant, 1 linear, 2 quadratic, 3 cubic.

## Linear polynomials: equal steps

A **linear polynomial** has degree 1: it looks like $ax+b$ with $a\neq0$. Two everyday cases:

- **The perimeter of a square** of side $x$ is $4x$. Sides 1, 1.5, 2, 2.5 cm give perimeters 4, 6, 8, 10 cm: each extra 0.5 cm of side adds exactly 2 cm.
- **A gym** charges a joining fee of ₹500 and ₹80 a class. After $m$ classes a member has paid $500+80m$ rupees: ₹580, ₹660, ₹740, … rising by the same ₹80 every time.

That is the signature of every linear polynomial: **when the variable goes up in equal steps, the value goes up (or down) in equal steps too.** For $ax+b$, each step of 1 in $x$ changes the value by exactly $a$. Patterns with a constant difference like this are called **[[linear patterns|linear-pattern]]**.

Compare the wire rectangles, $12x-x^2$: for $x=1,2,3,4$ the areas are 11, 20, 27, 32; the differences 9, 7, 5 keep shrinking. Not linear.

```ng-numerical
id: gym-fee
title: How many classes?
question: A gym charges a joining fee of ₹{{J}} and ₹{{r}} for each class. A member has paid ₹{{J+r*m:0}} in all. How many classes has she attended?
var: J | 200 | 800 | 100
var: r | 40 | 120 | 10
var: m | 5 | 30 | 1
answer: m
unit: classes
dp: 0
tol: 1
step: $ {{J}}+{{r}}m={{J+r*m:0}}$
step: $ {{r}}m={{r*m:0}}$, so $m=$ **{{m}} classes**
```

**In one breath:** A linear polynomial is $ax+b$ with $a\neq0$. Equal steps in $x$ give equal steps of size $a$ in the value: a constant difference is the sign of "linear".

## Solving a linear equation

Set a linear polynomial equal to a number and you get a **[[linear equation]]**, which has exactly one answer. The method is al-Khwārizmī's: keep both sides in balance until the variable stands alone. Then **check by putting the answer back**.

*Two numbers add up to 90, and one is 14 more than the other.* Let the smaller be $x$; the larger is $x+14$. Then $x+(x+14)=90$, so $2x+14=90$, $2x=76$, $x=38$. The numbers are **38 and 52** (check: $38+52=90$ ✓).

:::skeleton Worked example: ages (3 marks)
*A mother is four times as old as her daughter. In 6 years their ages will add up to 72. Find their present ages.*

**Let** the daughter's present age be $x$ years; the mother's is $4x$. [½]

In 6 years: $(x+6)+(4x+6)=72$ [1]

$$5x+12=72$$
$$5x=60,\quad x=12$$ [1]

$$\boxed{\text{Daughter }12\text{ years, mother }48\text{ years}}$$

**Check:** $18+54=72$ ✓ [½]
:::

:::tip Both people get older
In "after 6 years" problems, add 6 to **each** age. Writing $x+4x+6=72$ (only one person ages) gives the wrong answer.
:::

Three more shapes of the same idea, each with our own numbers:

- **Ratio:** two numbers in the ratio $3:8$ differ by 45. Write them as $3k$ and $8k$: $8k-3k=45$, $k=9$, numbers **27 and 72**.
- **Coins:** Asha has four times as many ₹2 coins as ₹5 coins, ₹78 in all. With $c$ five-rupee coins: $5c+2(4c)=78$, $13c=78$, $c=6$: **6 five-rupee and 24 two-rupee coins**.
- **A rope** 240 m long is cut so one piece is three times the other: $x+3x=240$, pieces **60 m and 180 m**.

```ng-numerical
id: rectangle-perimeter
title: Find the width
question: The length of a rectangle is 3 cm more than twice its width, and its perimeter is {{P}} cm. Find its width.
var: P | 24 | 72 | 6
answer: (P-6)/6
unit: cm
dp: 0
tol: 1
step: Width $w$, length $2w+3$: $2(w+2w+3)={{P}}$
step: $6w+6={{P}}$, so $w=$ **{{(P-6)/6:0}} cm**
```

**In one breath:** A linear equation is a linear polynomial set equal to a number. Name the unknown, write one equation, balance both sides, and always check by substituting back.

## A polynomial as an input–output machine

Think of $2x+3$ as a machine. Feed in a number, it doubles it and adds 3, and out comes the value.

```ng-figure
id: machine
title: The machine 2x + 3
svg:
<svg viewBox="0 0 320 140" role="img" aria-label="An input-output machine: 4 goes in, the machine doubles it and adds 3, 11 comes out" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="10" y="50" width="60" height="40" rx="4"/><path d="M70,70 H106 M100,64 L108,70 L100,76"/><rect x="110" y="35" width="110" height="70" rx="6" class="u" stroke-width="2"/><path d="M220,70 H256 M250,64 L258,70 L250,76"/><rect x="260" y="50" width="50" height="40" rx="4" stroke="#E0B400" stroke-width="2.5"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="40" y="76" font-size="16">4</text><text x="40" y="40">input x</text><text x="165" y="62">× 2</text><text x="165" y="84">then + 3</text><text x="165" y="25">rule 2x + 3</text><text x="285" y="76" font-size="16">11</text><text x="285" y="40">output</text><text x="160" y="130">x = −6 gives 2(−6) + 3 = −9</text></g></svg>
caption: Each input gives exactly one output. Here p(4) = 11 and p(−6) = −9.
part: 18, 86 | Input | The value you choose for x.
part: 116, 100 | Rule | The polynomial: double, then add 3.
part: 304, 86 | Output | The value of the polynomial, p(4) = 11.
```

A rule that gives **exactly one output for every input** is called a **[[function]]**. We name the polynomial $p(x)=2x+3$ and write its value at 4 as $p(4)=11$. You will meet functions properly in later classes; for now, **[[evaluate]]** just means *substitute and work it out*.

The wire rectangle's area $A(x)=12x-x^2$ is a machine too: $A(5)=60-25=35$ cm². It is a **quadratic** function; $2x+3$ is a **linear** function.

:::tip Bracket the negative input
For $q(s)=3s^2-2s+1$ at $s=-2$: write $3(-2)^2-2(-2)+1=12+4+1=17$. Without brackets students get $-12$ for the first term or $-4$ for the second.
:::

```ng-fill
id: evaluate-check
title: Run the machines
cols: Polynomial and input | Output
row: $4x-7$ at $x=0$ | [[$-7$]]
row: $4x-7$ at $x=-2$ | [[$-15$]]
row: $3s^2-2s+1$ at $s=-2$ | [[$17$]]
```

**In one breath:** A polynomial works like a machine: put in a value of the variable, get out exactly one value. $p(4)$ means "the output when the input is 4"; bracket negative inputs.

## Linear patterns: finding the rule

Matchsticks make a row of squares. Each new square needs only 3 more sticks, because it shares a side with the last one.

```ng-figure
id: matchstick-squares
title: A growing row of matchstick squares
svg:
<svg viewBox="0 0 330 110" role="img" aria-label="Three stages of matchstick squares in a row: one square with 4 sticks, two with 7, three with 10" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"><path d="M20,40 H50 V70 H20 Z" class="u"/><path d="M80,40 H140 V70 H80 Z M110,40 V70" class="u"/><path d="M170,40 H260 V70 H170 Z M200,40 V70 M230,40 V70" class="u"/><path d="M230,40 H260 V70 H230" stroke="#E0B400"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="35" y="95">Stage 1: 4</text><text x="110" y="95">Stage 2: 7</text><text x="215" y="95">Stage 3: 10</text><text x="165" y="14">+3 sticks each stage</text></g></svg>
caption: Stage n needs 3n + 1 sticks. The highlighted 3 sticks are the ones stage 3 adds.
part: 20, 55 | Stage 1 | A square needs 4 sticks.
part: 140, 55 | Stage 2 | 7 sticks: the new square borrows one side.
part: 260, 55 | New sticks | Every stage adds the same 3, so the pattern is linear.
```

| Stage $n$ | Sticks | Difference |
|---|---|---|
| 1 | 4 | |
| 2 | 7 | +3 |
| 3 | 10 | +3 |
| 4 | 13 | +3 |
| 5 | 16 | +3 |

The step is 3, so the rule starts with $3n$. But $3\times1=3$ while stage 1 has 4, so add 1: **sticks $=3n+1$**. Check stage 5: $16$ ✓. Now any stage is easy: stage 20 needs 61 sticks, and 100 sticks make stage 33.

```ng-mnemonic
id: step-then-patch
title: Finding the rule of a linear pattern
trick: **Step times n, then patch the start**
meaning: Multiply $n$ by the **step** (the constant difference), then add or subtract whatever makes stage 1 come out right.
prompt: How do you find the rule of a linear pattern from its first few terms?
```

The same thinking works for money and fares:

- **Pocket money:** Ravi has ₹250 and spends ₹15 a day. After $n$ days he has $250-15n$. He is down to ₹70 when $15n=180$, after **12 days**; the money runs out after $250\div15\approx16.7$, so during the 17th day.
- **An auto fare** is ₹30 for the first 2 km, then ₹14 for every further km. For $n$ km (with $n\ge2$) the fare is $30+14(n-2)=14n+2$. A 10 km ride costs $142$ rupees; a ₹184 fare means $14n=182$, **13 km**.

:::tip The "first 2 km" trap
Only $(n-2)$ km are charged at ₹14. Writing $30+14n$ overcharges by ₹28.
:::

```ng-numerical
id: pattern-rule
title: Term of a linear pattern
question: A linear pattern starts {{f}}, {{f+d:0}}, {{f+2*d:0}}, … Find its {{n}}th term.
var: f | 2 | 9 | 1
var: d | 2 | 7 | 1
var: n | 12 | 40 | 1
answer: d*n + f - d
unit: 
dp: 0
tol: 1
step: Step $={{d}}$, so the rule is ${{d}}n+({{f-d:0}})$
step: $n={{n}}$: ${{d}}\times{{n}}+({{f-d:0}})=$ **{{d*n+f-d:0}}**
```

**In one breath:** A linear pattern rises or falls by the same step each time, and its rule is step × n, patched so the first term comes out right. Read word problems for where the steps really start.

## Linear growth and linear decay

Many real quantities change by a fixed amount in each equal interval of time or distance.

**Linear [[growth|linear-growth]].** A cab charges ₹50 to start plus ₹18 a km: $C(d)=50+18d$.

| $d$ (km) | $C$ (₹) |
|---|---|
| 0 | 50 |
| 1 | 68 |
| 2 | 86 |
| 3 | 104 |

Each extra km adds the same ₹18.

**Linear [[decay|linear-decay]].** A drip bag in a hospital holds 500 mL of saline and runs at a steady 2.5 mL a minute. The volume left after $t$ minutes is $V(t)=500-2.5t$: 350 mL after an hour, empty after $500\div2.5=200$ minutes. Nurses use exactly this sum to know when to change the bag.

Other everyday decays: a phone bought for ₹12,000 that loses ₹1,500 of value each year ([[depreciation]]: $v=12000-1500t$, worth nothing after 8 years); a tank that loses 0.3 m of water a month.

:::tip A model has limits
$V(t)=500-2.5t$ gives $-100$ mL at $t=240$, which is nonsense. A linear model holds only while the quantity makes sense: here $0\le t\le200$.
:::

```ng-fill
id: growth-decay-check
title: Growth or decay?
cols: Situation | Rule | Kind
row: Savings ₹800, +₹250 a month | [[$800+250t$]] | [[growth]]
row: Rally of 120, 9 leave each hour | [[$120-9t$]] | [[decay]]
row: Plant 1.75 ft, grows 0.5 ft a month | [[$1.75+0.5t$]] | [[growth]]
```

**In one breath:** Linear growth adds the same amount in each equal interval; linear decay takes the same amount away. Both are $b+at$; the sign of $a$ decides which, and the model only holds while the numbers make sense.

## Finding the rule from two facts

Often you know two results and must find the rule $y=ax+b$ behind them. A phone plan has a fixed monthly fee plus a charge per GB. One month 5 GB cost ₹275; another month 12 GB cost ₹436.

:::skeleton Worked example: a bill rule from two months (3 marks)
**Given:** $y=ax+b$; $x=5$ gives $y=275$; $x=12$ gives $y=436$.<br>
**To find:** $a$ and $b$.

$$275=5a+b\quad\text{and}\quad436=12a+b$$ [1]

Subtract the first from the second (the fee $b$ cancels):

$$161=7a,\qquad a=23$$ [1]

$$b=275-5\times23=160$$

$$\boxed{y=23x+160}$$ [1]
:::

Now read the numbers: **$a=23$ is the charge per GB** (the step), and **$b=160$ is the fixed fee** (the bill for 0 GB). In general, for two points $(x_1,\,y_1)$ and $(x_2,\,y_2)$:

:::formula Line through two facts
$$a=\dfrac{y_2-y_1}{x_2-x_1}$$
$$b=y_1-a\,x_1$$
:::

```ng-derive
id: derive-two-facts
title: Find a and b from two facts
prompt: If $y=ax+b$ gives $y_1$ at $x_1$ and $y_2$ at $x_2$, show that $a=\dfrac{y_2-y_1}{x_2-x_1}$ and $b=y_1-ax_1$.
time: 4
check: Write $y_1=ax_1+b$ and $y_2=ax_2+b$ | 1
check: Subtract: $y_2-y_1=a(x_2-x_1)$, so $b$ cancels | 1
check: Divide by $x_2-x_1$ (not zero) to get $a$ | 1
check: Put $a$ back into the first equation: $b=y_1-ax_1$ | 1
```

**Temperature scales.** Water freezes at 0 °C = 32 °F and boils at 100 °C = 212 °F. With $F=aC+b$: $a=\dfrac{212-32}{100-0}=1.8$ and $b=32$, so $F=1.8C+32$. A healthy body at 37 °C is $1.8\times37+32=98.6$ °F, and a fever of 102.2 °F is 39 °C.

```ng-numerical
id: two-bills
title: Find the rate per unit
question: A plan charges a fixed fee plus a rate per unit. {{x1}} units cost ₹{{b+a*x1:0}} and {{x1+k:0}} units cost ₹{{b+a*(x1+k):0}}. Find the rate per unit.
var: a | 15 | 40 | 1
var: b | 100 | 300 | 10
var: x1 | 4 | 10 | 1
var: k | 3 | 8 | 1
answer: a
unit: ₹ per unit
dp: 0
tol: 1
step: Difference in bills: ${{b+a*(x1+k):0}}-{{b+a*x1:0}}={{a*k:0}}$ for ${{k}}$ more units
step: Rate $=\dfrac{ {{a*k:0}} }{ {{k}} }=$ **₹{{a}} per unit**
```

**In one breath:** Two facts fix a straight-line rule. Subtract the two equations to kill $b$ and find $a$ (the step per unit); put $a$ back to get $b$ (the starting value).

## Drawing the line y = ax + b

Every rule $y=ax+b$ draws a **straight line**, so **two points are enough** to draw it. Take a third point as a check: if the three are not in a line, there is a slip.

```ng-steps
id: plot-a-line
title: Drawing y = 3x − 2 in four steps
step: **Make a table** of three easy $x$ values: $x=0,\,2,\,3$ give $y=-2,\,4,\,7$.
step: **Plot** $(0,-2)$, $(2,4)$, $(3,7)$ on axes with a clear scale.
step: **Join with a ruler** and extend the line past both end points, with arrows.
step: **Label** the line $y=3x-2$.
```

```ng-figure
id: line-graph
title: The line y = 3x − 2
svg:
<svg viewBox="0 0 300 250" role="img" aria-label="Graph of y equals 3x minus 2 through (0, −2), (2, 4) and (3, 7), with a step of 1 across and 3 up marked" fill="none" stroke="currentColor" stroke-width="1.5"><g stroke-width="0.3" opacity="0.5"><path d="M30,30 V240 M60,30 V240 M120,30 V240 M150,30 V240 M180,30 V240 M210,30 V240 M240,30 V240 M270,30 V240"/><path d="M20,30 H280 M20,60 H280 M20,90 H280 M20,120 H280 M20,150 H280 M20,210 H280 M20,240 H280"/></g><path d="M20,180 H286 M90,246 V20" stroke-width="1.4"/><path d="M280,176 L286,180 L280,184 M86,26 L90,20 L94,26" stroke-width="1.2"/><path d="M75,232.5 L201,43.5" class="u" stroke-width="2.4"/><path d="M150,120 H180" stroke-dasharray="4 3"/><path d="M180,120 V75" stroke="#E0B400" stroke-width="2.5"/><g fill="currentColor" stroke="none"><circle cx="90" cy="210" r="3.5"/><circle cx="150" cy="120" r="3.5"/><circle cx="180" cy="75" r="3.5"/></g><g fill="currentColor" stroke="none" font-size="11"><text x="292" y="196" text-anchor="end">x</text><text x="98" y="20">y</text><text x="82" y="172" text-anchor="end">O</text><text x="150" y="194" text-anchor="middle">2</text><text x="210" y="194" text-anchor="middle">4</text><text x="82" y="124" text-anchor="end">4</text><text x="112" y="236">A(0, −2)</text><text x="142" y="114" text-anchor="end">B(2, 4)</text><text x="172" y="70" text-anchor="end">C(3, 7)</text><text x="208" y="44" class="uf">y = 3x − 2</text><text x="165" y="138" text-anchor="middle">1</text><text x="200" y="96">3</text></g></svg>
caption: Scale: 1 unit across = 30 px, 1 unit up = 15 px. Each step of 1 across goes 3 up.
part: 90, 210 | y-intercept | The line cuts the y-axis at (0, −2): b = −2.
part: 135, 142 | Any point on the line | Its coordinates satisfy y = 3x − 2, e.g. (1, 1).
part: 180, 108 | Slope 3 | 1 across, 3 up: a = 3.
part: 110, 180 | Crosses the x-axis | Where y = 0: 3x − 2 = 0, x = 2/3.
```

```ng-draw
id: draw-line-graph
title: Draw y = 3x − 2 from a table
svg: ref: notes#line-graph
time: 5
```

**A point is on a line exactly when its coordinates satisfy the equation.** Is $(4,\,10)$ on $y=3x-2$? $3\times4-2=10$ ✓, yes. Is $(-1,\,-4)$? $3(-1)-2=-5\neq-4$, no.

Run it backwards too: the points $(-2,-8)$, $(0,0)$, $(1,4)$, $(3,12)$ lie on a line, and every $y$ is four times its $x$, so the line is $y=4x$.

```ng-fill
id: on-the-line-check
title: On the line y = 3x − 2?
cols: Point | Yes or no
row: $(4,\,10)$ | [[yes: 12 − 2 = 10]]
row: $(-1,\,-4)$ | [[no: −3 − 2 = −5]]
row: $(0,\,-2)$ | [[yes: it is the y-intercept]]
```

**In one breath:** $y=ax+b$ is always a straight line: plot two points from a table, check with a third, join with a ruler and extend. A point lies on the line exactly when its coordinates satisfy the equation.

## Slope: how steep, and which way

Draw $y=ax$ for several values of $a$. Every such line passes through the **origin**, since $x=0$ gives $y=0$. What changes is the tilt.

```ng-figure
id: slopes
title: Lines y = ax through the origin
svg:
<svg viewBox="0 0 300 240" role="img" aria-label="Five lines through the origin: y = 3x, y = x and y = x/3 rising, y = −x and y = −3x falling" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M10,120 H290 M150,232 V8" stroke-width="1.2" opacity="0.7"/><path d="M114,228 L186,12" class="u" stroke-width="2.2"/><path d="M50,220 L250,20" class="u" stroke-width="2.2"/><path d="M10,166.7 L290,73.3" class="u" stroke-width="2.2"/><path d="M50,20 L250,220" stroke-dasharray="6 4" stroke-width="2"/><path d="M114,12 L186,228" stroke-dasharray="6 4" stroke-width="2"/><g fill="currentColor" stroke="none" font-size="11"><text x="190" y="18" class="uf">y = 3x</text><text x="254" y="26" class="uf">y = x</text><text x="286" y="64" text-anchor="end" class="uf">y = x/3</text><text x="46" y="18" text-anchor="end">y = −x</text><text x="110" y="10" text-anchor="end">y = −3x</text><text x="144" y="136" text-anchor="end">O</text><text x="286" y="136" text-anchor="end">x</text><text x="156" y="16">y</text></g></svg>
caption: Solid lines rise (a > 0); dashed lines fall (a < 0). Bigger |a|, steeper line.
part: 174, 48 | y = 3x | a = 3 > 1: steeper than y = x.
part: 90, 180 | y = x | a = 1: equally tilted to both axes (45°).
part: 30, 160 | y = x/3 | 0 < a < 1: less steep than y = x.
part: 230, 200 | y = −x | a = −1: falls as you go right.
part: 126, 48 | y = −3x | a = −3: falls steeply.
```

The number $a$ is the **[[slope]]** of the line: **how much $y$ changes when $x$ goes up by 1**.

- $a>1$: steeper than $y=x$; $0<a<1$: less steep.
- $a>0$: the line **rises** from left to right (linear growth).
- $a<0$: the line **falls** from left to right (linear decay); $y=-3x$ falls as steeply as $y=3x$ rises.

The slope is the same thing as the **step** of a linear pattern. The matchstick rule $y=3x+1$ has slope 3: three new sticks per stage.

```ng-mnemonic
id: a-tilts-b-lifts
title: What a and b do in y = ax + b
trick: **a tilts, b lifts**
meaning: Changing $a$ **tilts** the line about its y-axis point (steeper, flatter, rising or falling). Changing $b$ **lifts** the whole line up or down without tilting it.
prompt: In y = ax + b, what does changing a do, and what does changing b do?
```

Play with both numbers here: watch what moves and what stays put.

```ng-graph
id: line-slider
title: Tilt and lift the line y = ax + b
x: x (input) | -6 | 6
y: y (output) | -10 | 10
curve: y = ax + b | a*x + b
curve: y = x (reference) | x
slider: a | slope $a$ | -3 | 3 | 0.5 | 2
slider: b | y-intercept $b$ | -6 | 6 | 1 | 1
preset: Growth, slope 3 | a=3, b=-2
preset: Decay, slope −2 | a=-2, b=5
preset: Through the origin | a=0.5, b=0
note: Slide $a$: the line pivots about $(0,\,b)$. Slide $b$: it moves up or down and stays parallel. At $a=0$ the line is flat: no growth, no decay.
```

```ng-video
id: watch-slope-from-graph
title: Finding the slope of a line from its graph | Algebra I | Khan Academy
youtube: https://www.youtube.com/watch?v=R948Tsyq4vA
channel: Khan Academy
note: Then draw two lines of your own on squared paper, one rising and one falling, and find each slope as rise over run.
```

```ng-fill
id: slope-check
title: Read the slope
cols: Line | Rises or falls? | Steeper than y = x?
row: $y=5x$ | [[rises]] | [[yes]]
row: $y=\tfrac14x$ | [[rises]] | [[no]]
row: $y=-2x$ | [[falls]] | [[yes]]
```

**In one breath:** In $y=ax$, the slope $a$ is the change in $y$ for each step of 1 in $x$. Positive slope rises (growth), negative slope falls (decay), and a bigger $|a|$ means a steeper line.

## The y-intercept and parallel lines

Now keep $a$ fixed and change $b$. The lines $y=2x-1$, $y=2x+1$ and $y=2x+4$ all have slope 2, so they tilt the same way: they are **[[parallel]]**. They differ only in where they cross the y-axis.

```ng-figure
id: parallel-lines
title: Same slope, different b
svg:
<svg viewBox="0 0 300 240" role="img" aria-label="Three parallel lines of slope 2 crossing the y-axis at 4, 1 and −1" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M10,150 H290 M150,236 V6" stroke-width="1.2" opacity="0.7"/><path d="M70,230 L180,10" class="u" stroke-width="2.2"/><path d="M100,230 L210,10" class="u" stroke-width="2.2"/><path d="M120,230 L225,20" class="u" stroke-width="2.2"/><path d="M104,130 H146 M156,188 L152,174" stroke-dasharray="2 3" stroke-width="1"/><g fill="#E0B400" stroke="none"><circle cx="150" cy="70" r="4"/><circle cx="150" cy="130" r="4"/><circle cx="150" cy="170" r="4"/></g><g fill="currentColor" stroke="none" font-size="11"><text x="142" y="66" text-anchor="end">(0, 4)</text><text x="100" y="126" text-anchor="end">(0, 1)</text><text x="160" y="194">(0, −1)</text><text x="290" y="228" text-anchor="end">a = 2 for all three</text><text x="286" y="166" text-anchor="end">x</text><text x="156" y="16">y</text></g></svg>
caption: y = 2x + 4, y = 2x + 1 and y = 2x − 1: parallel lines, y-intercepts 4, 1 and −1.
part: 100, 170 | y = 2x + 4 | Cuts the y-axis at (0, 4).
part: 190, 50 | y = 2x + 1 | Cuts the y-axis at (0, 1).
part: 220, 30 | y = 2x − 1 | Cuts the y-axis at (0, −1).
part: 150, 214 | y-axis | Every line y = ax + b cuts it at (0, b).
```

Put $x=0$ in $y=ax+b$ and you get $y=b$: the line always cuts the y-axis at $(0,\,b)$. The number $b$ is the **[[y-intercept]]**. For $y=x+3$ it is 3 (3 units above O); for $y=3x-2$ it is $-2$ (2 units below O).

So the whole story of a line is in its two numbers:

- **$a$ is the slope**; **$b$ is the y-intercept**.
- Same $a$, different $b$: **parallel lines**.
- Same $b$, different $a$: lines through the **same point** $(0,\,b)$ of the y-axis, at different tilts.

:::tip Get y alone first
In $2y=4x+7$ the slope is not 4. Divide by 2: $y=2x+3.5$, so the slope is 2 and the y-intercept 3.5.
:::

```ng-fill
id: intercept-check
title: Slope, intercept, parallel?
cols: Pair of lines | Parallel? | Why
row: $y=3x-1$ and $y=3x+4$ | [[yes]] | [[same slope 3]]
row: $y=-2x$ and $y=2x+3$ | [[no]] | [[slopes −2 and 2]]
row: $y=5-x$ and $y=-x$ | [[yes]] | [[both slope −1]]
```

**In one breath:** The line $y=ax+b$ cuts the y-axis at $(0,\,b)$: $b$ is the y-intercept. Lines with the same slope and different $b$ are parallel.

## Going further (enrichment, not assessed)

The book's starred questions, which its own note says are not for exams, stretch the same ideas.

- **Digit puzzles:** a two-digit number with digits $p$ and $q$ is $10p+q$. Reversed it is $10q+p$; the sum is $11(p+q)$. If the sum is 110 and the digits differ by 2, then $p+q=10$: the numbers are **64 and 46**.
- **A polynomial from two points:** if $p(x)=ax+b$ passes through $(2,\,7)$ and $(5,\,16)$, then $a=\dfrac{16-7}{5-2}=3$ and $b=7-6=1$: $p(x)=3x+1$, which cuts the x-axis at $x=-\tfrac13$.
- **A family of lines:** every $f(x)=ax+a$ gives $f(-1)=0$, so all of them pass through $(-1,\,0)$.

```ng-fill
id: further-check
title: Try the stretch ideas
cols: Question | Answer
row: Triangles in a row of matchsticks: 3, 5, 7, … Sticks at stage $n$? | [[$2n+1$]]
row: Line through $(1,\,5)$ and $(3,\,11)$? | [[$y=3x+2$]]
```

**In one breath:** The same tools crack digit puzzles, find a line through two points and reveal families of lines. These are stretch ideas, not exam content.

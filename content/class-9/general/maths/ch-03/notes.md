# Ch 3 · The World of Numbers

Every number you have ever used was invented because people needed it. Herders needed to **count**, so they got $1, 2, 3, \dots$ Traders needed **nothing** and **debt**, so zero and the negatives arrived. Sharing and measuring needed **parts**, so fractions came. Then a square with side 1 produced a diagonal that **no fraction can measure**, and the number line had to grow again. This chapter walks that road in order: [[natural numbers|natural-number]], [[whole numbers|whole-number]], [[integers|integer]], [[rational numbers|rational-number]], [[irrational numbers|irrational-number]] and, together, the [[real numbers|real-number]]. At each stop ask one question: **what can this new kind of number do that the old ones could not?**

:::tip You need from earlier
- **Fractions** (Class 6–7): equivalent fractions, adding with a common denominator, dividing by multiplying with the reciprocal.
- **Integers** (Class 6–7): the number line, $(-3)\times(-4)=12$.
- **Squares and square roots** (Class 8): $\sqrt{49}=7$; $\sqrt2$ is not a fraction.
- **Prime factorisation** (Class 6): $60=2^2\times3\times5$.
:::

**Where this goes next:** Class 10 Chapter 1, *Real Numbers* (proving $\sqrt3$, $\sqrt5$ irrational; which fractions terminate); in this book, Chapter 11 (gcd and Euclid's algorithm).

## Counting began with pebbles and bones

Picture a herder thousands of years ago with no words for numbers. Each morning, one pebble goes into a pot for every cow that leaves; each evening, one pebble comes out for every cow that returns. An empty pot means the herd is safe. Matching things one to one like this is counting without numerals, and the numbers it gives, $1, 2, 3, \dots$, are the **natural numbers**, written $\mathbb N$.

<aside class="discovery"><span class="discovery__kicker">Discovery · Ishango, Congo, c. 20 000 BCE</span><b class="discovery__title">A bone with prime numbers on it</b><p>A small bone found near the source of the Nile carries three columns of tally marks. One column holds groups of 11, 13, 17 and 19 notches, the prime numbers between 10 and 20; another seems to show doubling. An even older notched bone comes from the Lebombo Mountains in southern Africa.</p><p class="discovery__why"><b>Why it matters here:</b> the idea of a number, apart from the things counted, is tens of thousands of years old.</p></aside>

Notches like these are [[tally marks|tally-mark]], and the Ishango groups 11, 13, 17, 19 are exactly the [[prime numbers|prime-number]] between 10 and 20. Later, Indian traders in Harappan cities such as Lothal used standard weights, and the Vedas named every power of ten up to $10^{12}$ (*parārdha*). Counting in powers of ten led to the **[[place value|place-value]]** system you write today.

Natural numbers are **closed** under addition and multiplication: add or multiply two of them and you get another. They are **not** closed under subtraction: $7-9$ is not a natural number. That gap is the next chapter of the story.

```ng-fill
id: natural-check
title: Natural numbers: in or out?
cols: Calculation | Answer a natural number?
row: $15+28$ | [[yes, 43]]
row: $6\times 9$ | [[yes, 54]]
row: $7-9$ | [[no: $-2$ is not natural]]
row: Trade: 9 ingots for every 4 bags; 20 bags give | [[45 ingots]]
```

**In one breath:** Counting began as matching one pebble or notch to one object; it gives the natural numbers $1, 2, 3, \dots$ They are closed under $+$ and $\times$, but not under $-$.

## Zero: when nothing became a number

For a long time a number line began at 1. Babylonian and Maya scribes used a mark for an empty place in a number, but nobody added or multiplied with "nothing". In India the idea of *śūnyatā* (emptiness), important in yoga, meditation and Buddhist thought, made "nothing" a respectable idea, and *śūnya* became the word for zero.

<aside class="discovery"><span class="discovery__kicker">Discovery · India, 628 CE</span><b class="discovery__title">Zero gets rules</b><p>The Bakhshālī manuscript writes zero as a bold dot; carbon dating in 2017 placed its oldest leaves in the 3rd or 4th century CE. In 628 CE Brahmagupta's <i>Brāhmasphuṭasiddhānta</i> defined zero as a number minus itself and gave rules for calculating with it.</p><p class="discovery__why"><b>Why it matters here:</b> a symbol becomes a number only when it has rules. Zero is the first number defined by a rule, $a-a=0$.</p></aside>

Brahmagupta's rules for zero, in symbols:

$$a+0=a \qquad a-0=a \qquad a\times0=0$$

Add zero to the natural numbers and you get the **whole numbers** $0, 1, 2, 3, \dots$

:::tip Never divide by zero
$a\div0$ has no answer: no number times $0$ gives $a$ (if $a\neq0$), and every number times $0$ gives $0$ (if $a=0$). That is why every fraction needs a non-zero denominator.
:::

```ng-fill
id: zero-check
title: Brahmagupta's rules for zero
cols: Calculation | Value
row: $47+0$ | [[$47$]]
row: $0\times 2026$ | [[$0$]]
row: $9-9$ | [[$0$ (zero's definition)]]
row: $5\div 0$ | [[not defined]]
```

**In one breath:** Zero came from the Indian idea of emptiness and became a true number when Brahmagupta (628 CE) gave it rules: $a+0=a$, $a-0=a$, $a\times0=0$. Division by zero is never allowed.

## Integers: fortunes and debts

Brahmagupta asked the next question: if $5-5=0$, what is $3-5$? He answered with money. A **fortune** (*dhana*) is a positive number; a **debt** (*ṛṇa*) is a negative number. Debts sit to the **left of zero** on the [[number line]], fortunes to the right. Together with zero they form the **integers**, $\mathbb Z$ (from the German *Zahlen*, "numbers").

<figure class="fig" id="integer-line">
<svg viewBox="0 0 330 90" role="img" aria-label="Number line from minus 4 to 4, debts on the left of zero and fortunes on the right" fill="none" stroke="currentColor" stroke-width="1.5">
<path d="M10,50 H320 M314,45 L322,50 L314,55 M16,45 L8,50 L16,55"/>
<path d="M45,45 V55 M80,45 V55 M115,45 V55 M150,45 V55 M200,45 V55 M235,45 V55 M270,45 V55 M305,45 V55"/>
<path d="M175,42 V58" class="u" stroke-width="2.5"/>
<path d="M160,24 H40 M46,19 L38,24 L46,29" stroke="#E0B400" stroke-width="2"/>
<path d="M190,24 H310 M304,19 L312,24 L304,29" class="u" stroke-width="2"/>
<g fill="currentColor" stroke="none" font-size="12" text-anchor="middle">
<text x="45" y="72">−4</text><text x="80" y="72">−3</text><text x="115" y="72">−2</text><text x="150" y="72">−1</text><text x="175" y="72">0</text><text x="200" y="72">1</text><text x="235" y="72">2</text><text x="270" y="72">3</text><text x="305" y="72">4</text>
<text x="100" y="14">debts (ṛṇa)</text><text x="250" y="14">fortunes (dhana)</text><text x="175" y="87" font-size="11">zero (śūnya)</text>
</g>
</svg>
<figcaption>Integers: debts to the left of zero, fortunes to the right.</figcaption>
</figure>

His rules, still used exactly:

- fortune + fortune = fortune: $5+4=9$;
- debt + debt = debt: $(-5)+(-4)=-9$ (owe ₹5, borrow ₹4 more: you owe ₹9);
- debt × fortune = debt: $(-3)\times4=-12$ (four debts of ₹3);
- debt × debt = fortune: $(-3)\times(-4)=12$.

**Why does a debt times a debt give a fortune?** Multiplying by $-4$ means *taking away four times*. If someone takes away four of your debts of ₹3 each, you are ₹12 better off. The same idea explains subtraction: $10-(-5)=15$, because cancelling a debt of ₹5 leaves you ₹5 richer.

```ng-mnemonic
id: sign-friends
title: Signs when you multiply
trick: **Same signs smile, different signs frown.**
meaning: $(+)(+)$ and $(-)(-)$ give $+$; $(+)(-)$ and $(-)(+)$ give $-$.
meaning: Division follows the same rule: $(-20)\div4=-5$, $(-20)\div(-4)=5$.
prompt: What sign does the product of two negative numbers have?
```

*Worked:* a spice trader borrows ₹600, makes a profit of ₹950, then loses ₹280. His position is $-600+950-280=+70$: a fortune of ₹70.

```ng-numerical
id: cold-night
title: The temperature at midnight
question: In a high desert the temperature is {{T}} °C at noon. By midnight it falls by {{d}} °C. What is the midnight temperature?
var: T | 2 | 12 | 1
var: d | 10 | 25 | 1
answer: T - d
unit: °C
dp: 0
tol: 1
step: Falling by {{d}} means adding $-{{d}}$.
step: ${{T}}+(-{{d}})=$ **{{T-d}} °C**
```

**In one breath:** Integers are the whole numbers with their negatives: fortunes right of zero, debts left. Same signs multiply to $+$, different signs to $-$, and subtracting a negative is adding.

## Rational numbers: p over q

Sharing a field among three children or measuring half a cup of ghee needs **parts of a whole**: fractions. Every positive fraction has an [[additive inverse]], its negative: $\tfrac34$ and $-\tfrac34$ add to $0$. The minus sign can sit anywhere: $-\tfrac15=\tfrac{-1}{5}=\tfrac{1}{-5}$.

All integers and all fractions, positive and negative, make the **rational numbers**, $\mathbb Q$ (for *quotient*):

:::formula Rational number
$\dfrac{p}{q}$, with $p$ and $q$ integers and $q\neq0$
:::

Three facts to hold on to:

- **Integers are rational:** $5=\tfrac51$, $-10=\tfrac{-10}{1}$.
- **One number, many names:** $-\tfrac13=-\tfrac26=-\tfrac{9}{27}$. We usually write it in **[[lowest terms]]**, with $p$ and $q$ **[[co-prime]]** (no common factor but 1).
- **Equality test:** $\tfrac ab=\tfrac cd$ exactly when $ad=bc$. *Example:* $\tfrac69$ and $\tfrac{10}{15}$: $6\times15=90=9\times10$, so they are equal.

The rules for calculating (Brahmagupta gave these too):

$$\frac ab+\frac cb=\frac{a+c}{b}$$
$$\frac ab\times\frac cd=\frac{ac}{bd}$$
$$\frac ab\div\frac cd=\frac ab\times\frac dc$$

*Worked:* $\tfrac34+\tfrac56=\tfrac{9}{12}+\tfrac{10}{12}=\tfrac{19}{12}$; $\;-\tfrac25\times\tfrac{15}{8}=-\tfrac{30}{40}=-\tfrac34$; $\;\tfrac37\div\tfrac{9}{14}=\tfrac37\times\tfrac{14}{9}=\tfrac23$.

Addition and multiplication are **[[commutative]]** (order does not matter) and multiplication is **[[distributive|distributive-law]]** over addition: $p(q+r)=pq+pr$. Rationals are **[[closed|closure]]** under $+$, $-$, $\times$, and under $\div$ except by zero.

*Worked equation:* find $x$ if $\tfrac23x+\tfrac14=\tfrac12x+\tfrac56$. Collect: $\tfrac16x=\tfrac56-\tfrac14=\tfrac{7}{12}$, so $x=\tfrac{7}{12}\times6=\tfrac72$.

*Worked:* a tailor has $17\tfrac12$ m of silk and a kurta needs $2\tfrac14$ m. $\tfrac{35}{2}\div\tfrac94=\tfrac{70}{9}=7\tfrac79$, so he can make **7 kurtas**, with $17.5-15.75=1.75$ m left.

```ng-fill
id: rational-check
title: Work these out
cols: Calculation | Answer
row: $\tfrac{2}{3}+\tfrac{1}{6}$ | [[$\tfrac56$]]
row: $-\tfrac{4}{9}\times\tfrac{3}{8}$ | [[$-\tfrac16$]]
row: $\tfrac{5}{6}\div\tfrac{10}{9}$ | [[$\tfrac34$]]
row: Is $\tfrac{8}{12}=\tfrac{10}{15}$? | [[yes: $8\times15=120=12\times10$]]
```

**In one breath:** A rational number is $\tfrac pq$ with integers $p, q$ and $q\neq0$; integers are rational too. Equal when $ad=bc$; closed under $+$, $-$, $\times$ and $\div$ (never by zero).

## Rational numbers on the number line

To mark $\tfrac pq$ on the number line, cut each unit into $q$ equal parts and count $p$ parts from 0: to the right if positive, to the left if negative. So $\tfrac34$ is three quarters of the way from 0 to 1, and $\tfrac94=2\tfrac14$ is one quarter past 2.

```ng-figure
id: rational-line
title: Some rational numbers on the line
svg:
<svg viewBox="0 0 330 100" role="img" aria-label="Number line from minus 2 to 3 with minus three quarters, one half and nine quarters marked" fill="none" stroke="currentColor" stroke-width="1.5">
<path d="M10,60 H320"/>
<path d="M30,54 V66 M90,54 V66 M150,54 V66 M210,54 V66 M270,54 V66"/>
<path d="M105,57 V63 M120,57 V63 M135,57 V63 M165,57 V63 M180,57 V63 M195,57 V63 M285,57 V63 M300,57 V63" stroke-width="1"/>
<g fill="currentColor" stroke="none"><circle cx="105" cy="60" r="4" class="uf"/><circle cx="180" cy="60" r="4" class="uf"/><circle cx="285" cy="60" r="4" fill="#E0B400"/></g>
<g fill="currentColor" stroke="none" font-size="12" text-anchor="middle">
<text x="30" y="84">−2</text><text x="90" y="84">−1</text><text x="150" y="84">0</text><text x="210" y="84">1</text><text x="270" y="84">2</text>
<text x="100" y="32">−3/4</text><text x="184" y="32">1/2</text><text x="292" y="32">9/4</text>
</g>
</svg>
caption: Each unit is cut into quarters. −3/4 is three quarters left of 0; 9/4 is one quarter right of 2.
part: 105, 60 | −3/4 | Three of the four quarters to the left of 0.
part: 180, 60 | 1/2 | Two quarters, which is one half, to the right of 0.
part: 285, 60 | 9/4 = 2¼ | One quarter past 2.
```

The **[[absolute value]]** $|x|$ is the distance of $x$ from 0, so it is never negative: $|\tfrac53|=\tfrac53$, $|-\tfrac53|=\tfrac53$, $|0|=0$. The distance between two numbers $a$ and $b$ is $|a-b|$. From $-4$ to $3$ is $|3-(-4)|=7$ units.

```ng-graph
id: distance-graph
title: Distance from a point
x: x | -6 | 6
y: distance | 0 | 10
curve: distance from a | abs(x - a)
slider: a | point $a$ | -4 | 4 | 0.5 | 1
preset: Distance from 0 | a=0
preset: Distance from −2.5 | a=-2.5
note: The V touches zero only at $x=a$. Two numbers, one on each side, can be the same distance from $a$: from $a=1$, both $-2$ and $4$ are 3 units away.
```

```ng-numerical
id: gap-on-line
title: How far apart?
question: How far apart are {{a}} and {{b}} on the number line?
var: a | -9 | -1 | 0.5
var: b | 1 | 9 | 0.25
answer: abs(b - a)
unit: units
dp: 2
tol: 1
step: Distance $=|b-a|=|{{b}}-({{a}})|$
step: $=$ **{{abs(b-a):2}} units**
```

**In one breath:** Cut each unit into $q$ parts and count $p$ of them to place $\tfrac pq$. The absolute value $|x|$ is the distance from 0; the distance between $a$ and $b$ is $|a-b|$.

## Between any two rationals, another

Between 1 and 2 lies $\tfrac32$; between 1 and $\tfrac32$ lies $\tfrac54$; and so on for ever. The rational numbers are **[[dense]]**: between any two of them there is always another. The surest way to find one is the **[[average]]**:

:::formula Average of two rationals
$\dfrac{a+b}{2}$ lies between $a$ and $b$, and is rational
:::

It is rational because sums and halves of rationals are rational; it lies between them because it is exactly halfway.

**To find many at once**, write both numbers with a large common denominator. *Find three rationals between $-\tfrac13$ and $\tfrac12$:* with denominator 6 they are $-\tfrac26$ and $\tfrac36$, so $-\tfrac16$, $0$ and $\tfrac16$ lie between. Need more? Use 12: $-\tfrac{4}{12}$ and $\tfrac{6}{12}$ leave nine numbers between.

**With decimals**, add a digit: between 2.718 and 2.719 lie 2.7181, 2.7185 and 2.7189.

```ng-explain
id: why-average-between
prompt: In two or three lines, explain why the average of two different rational numbers is a rational number that lies between them.
lines: 3
```

**In one breath:** The rationals are dense: between any two there is another, for example their average $\tfrac{a+b}{2}$. A bigger common denominator gives as many in-between numbers as you want.

## Irrational numbers: √2 is not a fraction

Dense as they are, the rationals leave **gaps**. Draw a square of side 1. By the Baudhāyana–Pythagoras theorem its diagonal $d$ has $d^2=1^2+1^2=2$, so $d=\sqrt2$. Baudhāyana's *Śulbasūtra* (about 800 BCE), a manual for building fire altars, already gives a very close value for it. But **no fraction is exactly $\sqrt2$**. A number on the line that cannot be written as $\tfrac pq$ is **irrational**.

The classic proof, credited to Hippasus of the Pythagorean school, is a **[[proof by contradiction]]**: assume the opposite and show it leads to something impossible.

:::skeleton Proof · √2 is irrational (5 marks)
**Assume** $\sqrt2=\tfrac pq$ in lowest terms ($p$, $q$ co-prime, $q\neq0$) [1].
**Square:** $2q^2=p^2$, so $p^2$ is even, so $p$ is even; write $p=2k$ [1].
**Substitute:** $2q^2=4k^2$, so $q^2=2k^2$: $q^2$ is even, so $q$ is even [1].
**Contradiction:** $p$ and $q$ share the factor 2, but we said they were co-prime [1].
**Conclude:** the assumption is false, so $\sqrt2$ is irrational [1].
:::

:::tip If p² is even, p is even
Why? An odd number squared is odd: $(2m+1)^2=4m^2+4m+1$. So an even square cannot come from an odd number. The same proof works for $\sqrt3$ with "multiple of 3", and for $\sqrt5$, $\sqrt7$, $\sqrt{10}$. It fails for $\sqrt4$, because $\sqrt4=2$ really is rational.
:::

```ng-derive
id: derive-root2
title: Prove that √2 is irrational
prompt: Prove, by contradiction, that $\sqrt2$ cannot be written as $\dfrac pq$ with integers $p, q$ and $q\neq0$.
time: 6
check: Assume $\sqrt2=\dfrac pq$ in lowest terms ($p$, $q$ co-prime) | 1
check: Square: $2q^2=p^2$, so $p$ is even, $p=2k$ | 1
check: Substitute: $q^2=2k^2$, so $q$ is even | 1
check: Both even contradicts "lowest terms" | 1
check: Conclude $\sqrt2$ is irrational | 1
```

```ng-mnemonic
id: assume-square-clash
title: The four moves of the √2 proof
trick: **A**ll **S**tudents **S**ee **C**lash: Assume, Square, Substitute, Clash.
meaning: **A**ssume $\sqrt2=\tfrac pq$ in lowest terms; **S**quare to get $p$ even; **S**ubstitute $p=2k$ to get $q$ even; **C**lash with "lowest terms".
prompt: Name the four moves of the proof that √2 is irrational.
```

**In one breath:** The diagonal of a unit square is $\sqrt2$, which is not $\tfrac pq$ for any integers. Assume it is, in lowest terms; squaring forces $p$ and then $q$ to be even, a contradiction.

## Marking √2, √3, √5 on the number line

An irrational length can still be **drawn exactly** with a ruler and compass, and so placed on the number line.

```ng-figure
id: root2-construction
title: Constructing √2 on the number line
svg:
<svg viewBox="0 40 300 155" role="img" aria-label="Square root of 2 on the number line: a unit step OA, a unit perpendicular AB, and an arc from O through B meeting the line at P" fill="none" stroke="currentColor" stroke-width="1.5">
<path d="M10,160 H290"/>
<path d="M60,154 V166 M150,154 V166 M240,154 V166"/>
<path d="M60,160 L150,70" class="u" stroke-width="2"/>
<path d="M150,160 V70" stroke-width="2"/>
<path d="M140,160 V150 H150" stroke-width="1"/>
<path d="M150,70 A127.28,127.28 0 0 1 187.28,160" stroke="#E0B400" stroke-width="2" stroke-dasharray="5 4"/>
<g fill="currentColor" stroke="none"><circle cx="60" cy="160" r="3.5"/><circle cx="150" cy="70" r="3.5"/><circle cx="187.28" cy="160" r="4" fill="#E0B400"/></g>
<g fill="currentColor" stroke="none" font-size="13" text-anchor="middle">
<text x="60" y="184">0</text><text x="150" y="184">1</text><text x="240" y="184">2</text>
<text x="40" y="150">O</text><text x="132" y="150">A</text><text x="170" y="56">B</text><text x="206" y="148">P</text>
<text x="162" y="102">1</text><text x="90" y="104">√2</text><text x="240" y="70" font-size="12">OP = OB = √2</text>
</g>
</svg>
caption: OA = 1 along the line, AB = 1 straight up, so OB = √2. The arc with centre O through B meets the line at P = √2.
part: 60, 160 | O, the origin | The compass point goes here for the arc.
part: 150, 132 | Perpendicular AB | 1 unit, at right angles to the line at A.
part: 150, 70 | B | OB² = 1² + 1² = 2, so OB = √2.
part: 187.28, 160 | P | The arc lands at the point √2 ≈ 1.414.
```

```ng-steps
id: root2-steps
title: Construct √2, then √3
step: **Mark OA = 1** on the number line, from 0 to 1.
step: **Draw AB ⊥ OA** at A with AB = 1. Join OB: by the theorem, $OB^2=1+1=2$, so $OB=\sqrt2$.
step: **Swing an arc** with centre O and radius OB down to the line. It meets the line at P, the point $\sqrt2$.
step: **For √3**, draw a unit perpendicular at B to OB and join O to its end: $1^2+(\sqrt2)^2=3$. Swing that length down too.
```

```ng-draw
id: draw-root2
title: Construct √2 on paper
svg: ref: notes#root2-construction
time: 5
```

Keep going, a unit step at right angles each time, and you get the **square root spiral**: its [[hypotenuses|hypotenuse]] are $\sqrt2, \sqrt3, \sqrt4=2, \sqrt5, \dots$ The $n$th triangle has legs $\sqrt n$ and 1, so its hypotenuse is $\sqrt{n+1}$. A quicker way to $\sqrt5$: legs 2 and 1, since $2^2+1^2=5$.

```ng-figure
id: root-spiral
title: The square root spiral
svg:
<svg viewBox="0 0 260 190" role="img" aria-label="Square root spiral: six right triangles with an outer side of 1, hypotenuses root 2 to root 7 from a common corner O" fill="none" stroke="currentColor" stroke-width="1.5">
<path d="M150,150 H190 V110 L161.7,81.7 L122.3,75 L84.8,88.8 L57.4,118 L44.3,155.8" class="u" stroke-width="2"/>
<path d="M150,150 L190,110 M150,150 L161.7,81.7 M150,150 L122.3,75 M150,150 L84.8,88.8 M150,150 L57.4,118 M150,150 L44.3,155.8"/>
<path d="M150,150 L44.3,155.8" stroke="#E0B400" stroke-width="2"/>
<g fill="currentColor" stroke="none" font-size="11" text-anchor="middle">
<text x="136" y="172">O</text><text x="170" y="172">1</text><text x="204" y="134">1</text>
<text x="206" y="100">√2</text><text x="170" y="66">√3</text><text x="118" y="60">√4</text><text x="68" y="74">√5</text><text x="36" y="108">√6</text><text x="26" y="176">√7</text>
</g>
</svg>
caption: Each new triangle has its outer side 1 and its other side the last hypotenuse. The nth hypotenuse is √(n + 1).
part: 150, 150 | O, the common corner | Every hypotenuse starts here.
part: 172, 128 | √2 | The first hypotenuse: 1² + 1² = 2.
part: 111, 113 | √5 | Fourth triangle: (√4)² + 1² = 5.
part: 97, 153 | √7 | Sixth triangle: (√6)² + 1² = 7.
```

```ng-numerical
id: spiral-hyp
title: The nth hypotenuse of the spiral
question: In the square root spiral, the first triangle has legs 1 and 1. What is the hypotenuse of triangle number {{n}}? Give it to three decimal places.
var: n | 2 | 15 | 1
answer: sqrt(n + 1)
unit: units
dp: 3
tol: 0.5
step: Triangle {{n}} has legs $\sqrt{ {{n}} }$ and $1$.
step: Hypotenuse $=\sqrt{ {{n}}+1 }=\sqrt{ {{n+1}} }\approx$ **{{sqrt(n+1):3}}**
```

**In one breath:** A unit step and a unit perpendicular give a hypotenuse $\sqrt2$; an arc from O puts it on the line. Repeating the step gives $\sqrt3, \sqrt4, \sqrt5, \dots$, the square root spiral.

## π and Mādhava's endless sum

The most famous irrational number is $\pi$, the circumference of any circle divided by its diameter. In 499 CE Āryabhaṭa gave a rule that works out to $\tfrac{62832}{20000}=3.1416$, and called it *āsanna*, "approaching", a near value, not an exact one. He was right to be careful: Johann Lambert proved in 1761 that $\pi$ is irrational, so **no fraction is exactly $\pi$**.

<aside class="discovery"><span class="discovery__kicker">Discovery · Kerala, c. 1400 CE</span><b class="discovery__title">An exact π from an endless sum</b><p>Mādhava of Saṅgamagrāma, founder of the Kerala school of astronomy and mathematics, found that $\pi$ can be written exactly as an infinite series of fractions. Europe met the same series about 270 years later, through Gregory and Leibniz.</p><p class="discovery__why"><b>Why it matters here:</b> one fraction can never equal an irrational number, but endlessly many fractions added together can close in on it.</p></aside>

:::formula Mādhava's series for π
$\pi=4\left(1-\dfrac13+\dfrac15-\dfrac17+\cdots\right)$
:::

Such an [[infinite series]] never ends. "Adding infinitely many terms" means: keep adding and see what value the totals **close in on**. The totals swing above and below $\pi$, getting nearer each time:

| Terms added | 4 × total |
|---|---|
| 1 | 4.0000 |
| 2 | 2.6667 |
| 3 | 3.4667 |
| 5 | 3.3397 |
| 10 | 3.0418 |

The series is beautiful but slow; Mādhava also found ways to speed it up.

```ng-fill
id: pi-check
title: Check the π facts
cols: Question | Answer
row: $4\left(1-\tfrac13+\tfrac15\right)$ to 4 decimals | [[3.4667]]
row: Āryabhaṭa's value | [[$\tfrac{62832}{20000}=3.1416$]]
row: Who proved π irrational, and when? | [[Lambert, 1761]]
```

<aside class="side-note admin-link"><b>Watch on YouTube:</b> <a href="https://www.youtube.com/watch?v=ypxKzWi-Bwg">Powell's Pi Paradox: the genius 14th century Indian solution</a> · Mathologer. Why adding Mādhava's series term by term behaves strangely, and how Mādhava's correction terms fix it. Write the first five terms on paper and add them by hand to see how slowly they close in on π/4. <i>Opens YouTube in a new tab.</i></aside>

**In one breath:** $\pi$ is irrational (Lambert, 1761), so fractions like 3.1416 are only near values. Mādhava wrote it exactly as an endless sum, $4(1-\tfrac13+\tfrac15-\cdots)$.

## Real numbers and their decimals

Put the rationals and the irrationals together and the line has **no gaps** at all: these are the **real numbers**, $\mathbb R$. The quickest way to tell rational from irrational is the decimal expansion. Divide $p$ by $q$ and exactly one of two things happens:

- it **stops**: a **[[terminating decimal]]**, like $\tfrac38=0.375$;
- it **loops** for ever: a **[[repeating decimal]]**, like $\tfrac{5}{11}=0.4545\ldots=0.\overline{45}$ (the bar sits over the repeating block).

**Why must it loop?** Dividing by 7, the only possible remainders are 1 to 6 (a remainder 0 would stop the division). So within six steps a remainder must come back, and from then on the digits repeat.

**Which fractions stop?** Write $\tfrac pq$ in lowest terms and factorise $q$:

:::formula Terminating test
$\dfrac pq$ (lowest terms) terminates exactly when $q=2^m\times5^n$
:::

because then you can multiply top and bottom up to a power of 10. *Example:* $\tfrac{7}{40}$, with $40=2^3\times5$: $\tfrac{7\times25}{1000}=0.175$, three places, since the larger power is 3. But $\tfrac{5}{12}$ has a 3 in $12=2^2\times3$, so it repeats: $0.41\overline6$.

```ng-mnemonic
id: two-five-stop
title: Which decimals stop?
trick: **Ten is two times five**: only 2s and 5s below, and the decimal stops.
meaning: Lowest-terms denominator $2^m5^n$: terminating, with as many places as the larger of $m$ and $n$.
meaning: Any other prime (3, 7, 11, …) in the denominator: repeating.
prompt: Which denominators give terminating decimals?
```

```ng-fill
id: decimal-check
title: Stop or loop?
cols: Number | Terminates or repeats? | Why
row: $\tfrac{13}{125}$ | [[terminates: 0.104]] | [[$125=5^3$]]
row: $\tfrac{4}{15}$ | [[repeats]] | [[$15=3\times5$ has a 3]]
row: $\tfrac{9}{24}$ | [[terminates: 0.375]] | [[lowest terms $\tfrac38$, $8=2^3$]]
```

**In one breath:** Rationals and irrationals together are the reals. A rational's decimal either stops or repeats; in lowest terms it stops exactly when the denominator is $2^m5^n$.

## Turning repeating decimals into fractions

**Terminating** is easy: $0.35=\tfrac{35}{100}=\tfrac{7}{20}$. For a repeating decimal, multiply by a power of 10 so that the repeating tails line up, then subtract.

```ng-steps
id: repeat-to-fraction
title: Convert 0.4333… to p/q
step: **Name it:** $x=0.4\overline3=0.4333\ldots$
step: **Move the non-repeating digit** (one digit) past the point: $10x=4.333\ldots$
step: **Move one full repeating block** (one digit) more: $100x=43.333\ldots$
step: **Subtract** so the tails cancel: $100x-10x=43.333\ldots-4.333\ldots$, so $90x=39$.
step: **Solve and simplify:** $x=\tfrac{39}{90}=\tfrac{13}{30}$. Check: $13\div30=0.4333\ldots$ ✓
```

More examples:

- **Pure, one digit:** $x=0.\overline7$; $10x=7.\overline7$; subtract: $9x=7$, $x=\tfrac79$.
- **Pure, two digits:** $x=0.\overline{36}$; $100x=36.\overline{36}$; $99x=36$, $x=\tfrac{36}{99}=\tfrac{4}{11}$.
- **General:** $x=1.2\overline{45}$; $10x=12.\overline{45}$, $1000x=1245.\overline{45}$; $990x=1233$, $x=\tfrac{1233}{990}=\tfrac{137}{110}$.

:::tip Multiply by the right power
Multiply by $10^m$ for the $m$ digits that do **not** repeat, then by $10^n$ more for the $n$ digits that **do**. For $0.\overline{36}$, two digits repeat, so $100x$, not $10x$: with $10x=3.6363\ldots$ the tails do not line up.
:::

```ng-fill
id: convert-check
title: Write as p/q in lowest terms
cols: Decimal | Fraction
row: $0.\overline{5}$ | [[$\tfrac59$]]
row: $0.\overline{27}$ | [[$\tfrac{27}{99}=\tfrac{3}{11}$]]
row: $0.1\overline{6}$ | [[$\tfrac{15}{90}=\tfrac16$]]
```

**In one breath:** To convert a repeating decimal, multiply by 10 for each non-repeating digit, then by 10 for each repeating digit, subtract so the tails cancel, and simplify.

## Cyclic numbers, and why 0.999… = 1

$\tfrac17=0.\overline{142857}$, and its block is a **[[cyclic number]]**: multiply it by 1 to 6 and the same six digits come back, only rotated.

| × | 142857 × k |
|---|---|
| 2 | 285714 |
| 3 | 428571 |
| 6 | 857142 |

That is because $\tfrac27, \tfrac37, \dots, \tfrac67$ all use the same loop of remainders. Try $\tfrac1{13}=0.\overline{076923}$: $\tfrac3{13}$ and $\tfrac4{13}$ rotate the same block, but $\tfrac2{13}=0.\overline{153846}$ starts a **second** loop. Thirteen's twelve fractions split into two families of six.

**Two decimals, one number.** Let $x=0.\overline9$. Then $10x=9.\overline9$; subtract: $9x=9$, so $x=1$. And $0.\overline9=1$ is exact, not "nearly 1": try to write a number between them and you cannot, because any decimal smaller than $0.999\ldots$ must have a digit less than 9 somewhere. In the same way $2.47=2.46\overline9$: every terminating decimal has a twin ending in repeating 9s.

```ng-fill
id: cyclic-check
title: Rotate the block
cols: Product | Value
row: $142857\times4$ | [[571428]]
row: $142857\times5$ | [[714285]]
row: $142857\times7$ | [[999999 (since $\tfrac77=0.\overline9=1$)]]
```

**In one breath:** The block 142857 of $\tfrac17$ rotates when multiplied by 1–6, because $\tfrac k7$ share one loop of remainders. $0.\overline9=1$ exactly: a terminating decimal also has a repeating-9s form.

## The family of numbers, and beyond

An **irrational** number's decimal neither stops nor repeats: $\sqrt2=1.41421356\ldots$, $\pi=3.14159265\ldots$ A decimal with a pattern is not always repeating: $1.010010001\ldots$ (one more 0 each time) never repeats **one block**, so it is irrational.

```ng-figure
id: number-family
title: The family of real numbers
svg:
<svg viewBox="0 0 320 210" role="img" aria-label="Nested boxes: natural numbers inside whole numbers inside integers inside rational numbers; irrational numbers beside them; all inside the real numbers" fill="none" stroke="currentColor" stroke-width="1.5">
<rect x="6" y="6" width="308" height="198" rx="8" stroke-width="2"/>
<rect x="16" y="30" width="206" height="166" rx="6" class="u" stroke-width="2"/>
<rect x="26" y="62" width="170" height="126" rx="5"/>
<rect x="36" y="94" width="134" height="86" rx="5"/>
<rect x="46" y="126" width="98" height="46" rx="4" stroke="#E0B400" stroke-width="2"/>
<rect x="232" y="30" width="74" height="166" rx="6" stroke-dasharray="5 4"/>
<g fill="currentColor" stroke="none" font-size="11">
<text x="14" y="22">ℝ real numbers</text><text x="24" y="50">ℚ rational: 3/4, −0.6, 0.3̅</text><text x="34" y="82">ℤ integers: −7, −1</text><text x="44" y="114">whole numbers: 0</text><text x="54" y="146">ℕ natural</text><text x="54" y="162">1, 2, 3, …</text>
<text x="240" y="50">irrational</text><text x="244" y="82">√2, √5</text><text x="244" y="104">π</text><text x="240" y="126">1.0100…</text>
</g>
</svg>
caption: Natural numbers sit inside the whole numbers, inside the integers, inside the rationals. Irrationals sit beside them; together they are the real numbers.
part: 130, 140 | Natural numbers ℕ | The counting numbers 1, 2, 3, …
part: 157, 150 | Whole numbers | Natural numbers and 0.
part: 183, 130 | Integers ℤ | Whole numbers and their negatives.
part: 209, 120 | Rational numbers ℚ | Every p/q, q ≠ 0: terminating or repeating decimals.
part: 268, 170 | Irrational numbers | Not p/q: decimals that never stop or repeat.
```

```ng-draw
id: draw-number-family
title: Draw the family of numbers from memory
svg: ref: notes#number-family
time: 3
```

```ng-mnemonic
id: nested-family
title: The family from the inside out
trick: **N**ew **W**ords **Z**oom **Q**uickly **R**ound: N, W, Z, Q, R.
meaning: Natural ⊂ Whole ⊂ Integers (ℤ) ⊂ Rationals (ℚ) ⊂ Reals (ℝ); the irrationals fill the rest of ℝ.
prompt: Name the number sets from the smallest to the largest.
```

```ng-compare
id: rational-vs-irrational
title: Rational vs irrational
cols: Rational | Irrational
row: Form | can be written p/q, q ≠ 0 | cannot be written p/q
row: Decimal | stops or repeats | never stops, never repeats
row: Examples | 5, −2/3, 0.125, 0.3̅ | √2, √3, π
```

**Beyond the line.** No real number squared is negative, since $(+)(+)$ and $(-)(-)$ are both positive. So $\sqrt{-1}$ is not on the number line. Mathematicians stepped off the line and named a new number $i$ with $i^2=-1$: the **[[imaginary numbers|imaginary-number]]**, used today in electrical engineering and in the signals inside your phone. You meet them in Class 11.

```ng-explain
id: why-no-root-minus-one
prompt: In two lines, explain why no real number can be the square root of −1.
lines: 2
```

**In one breath:** Natural ⊂ whole ⊂ integers ⊂ rationals; with the irrationals (decimals that never stop or repeat) they make the reals. $\sqrt{-1}$ is not real, which leads to imaginary numbers later.

## Going further (enrichment, not assessed)

The book's starred questions are for curious readers, not for the exam. Try them on paper:

- **Finger counting:** the thumb counts the 3 joints on each of the other 4 fingers: 12 on one hand, a reason some cultures counted in twelves (dozens).
- **More cyclic numbers:** $\tfrac1{17}$ and $\tfrac1{19}$ also have one loop that holds every remainder. Which other primes do?
- **Five between, with whole numerators:** to fit $n$ fractions with whole-number numerators between $\tfrac{k_1}{m}$ and $\tfrac{k_2}{m}$, you need $k_2-k_1\ge n+1$. For $\tfrac7{12}$ and $\tfrac56=\tfrac{10}{12}$, scale to 24ths: $\tfrac{14}{24}$ and $\tfrac{20}{24}$ leave exactly five.
- **A neat proof:** if $x+y+z=0$ and $xy+yz+zx=0$, square the first: $x^2+y^2+z^2=0$, so all three are 0.

**In one breath:** Starred ideas (dozens from finger joints, cyclic primes, fitting $n$ fractions between two, sums of squares) are for enjoyment, not for the exam.

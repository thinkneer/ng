# Ch 7 · Integrals

In Ch 5 you took functions apart: you differentiated. Now someone hands you the pieces and asks for the function. So this chapter puts one question to every problem: ***what was differentiated to make this?*** Every method undoes one rule. Substitution undoes the [[chain rule|chain-rule]]. Partial fractions undo an addition. Integration by parts undoes the [[product rule|product-rule]].

*Read beside the book:* [NCERT Mathematics Part II, Chapter 7](https://ncert.nic.in/textbook.php?lemh2=1-7).

:::tip You need from earlier
- **Derivatives of the standard functions**, with the chain rule and the product rule (Class 12 Ch 5).
- **Inverse trigonometric functions** (Class 12 Ch 2).
- **Double-angle and product-to-sum identities** (Class 11, Trigonometric Functions).
- **Factorising and [[completing the square|completing-the-square]]** (Class 10, Quadratic Equations).
:::

## Two questions, one answer

*NCERT 7.1*

**Question one.** What is the area under a curve? Archimedes answered it for a [[parabola]] about 2,200 years ago: fill the region with small shapes and add them up.

<figure class="fig" id="ch07-strips">
<svg viewBox="0 0 320 196" role="img" aria-label="Area under a curve cut into thin vertical strips" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M30,160 H304 M40,170 V14" stroke-width="1"/><rect x="60" y="143.5" width="25" height="16.5" fill="#E0B400" fill-opacity="0.3" stroke-width="0.8"/><rect x="85" y="136.8" width="25" height="23.2" fill="#E0B400" fill-opacity="0.3" stroke-width="0.8"/><rect x="110" y="128.6" width="25" height="31.4" fill="#E0B400" fill-opacity="0.3" stroke-width="0.8"/><rect x="135" y="118.9" width="25" height="41.1" fill="#E0B400" fill-opacity="0.3" stroke-width="0.8"/><rect x="160" y="107.7" width="25" height="52.3" fill="#E0B400" fill-opacity="0.3" stroke-width="0.8"/><rect x="185" y="95.0" width="25" height="65.0" fill="#E0B400" fill-opacity="0.3" stroke-width="0.8"/><rect x="210" y="80.8" width="25" height="79.2" fill="#E0B400" fill-opacity="0.3" stroke-width="0.8"/><rect x="235" y="65.1" width="25" height="94.9" fill="#E0B400" fill-opacity="0.3" stroke-width="0.8"/><path d="M40,150.0 L50,148.3 L60,146.3 L70,144.1 L80,141.7 L90,139.0 L100,136.1 L110,132.9 L120,129.5 L130,125.9 L140,122.0 L150,117.9 L160,113.5 L170,108.9 L180,104.1 L190,99.0 L200,93.7 L210,88.1 L220,82.3 L230,76.3 L240,70.0 L250,63.5 L260,56.7 L270,49.7 L280,42.5 L290,35.0" class="u" stroke-width="2"/><text x="60" y="176" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">a</text><text x="260" y="176" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">b</text><text x="300" y="174" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">x</text><text x="34" y="18" font-size="11" text-anchor="end" fill="currentColor" stroke="none">y</text><text x="232" y="34" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">y = f(x)</text><text x="160" y="190" font-size="10" text-anchor="middle" fill="currentColor" stroke="none">one strip: height f(x), width dx</text></svg>
<figcaption>Cut the region into thin strips and add them up: that sum, with the strips made thinner and thinner, is the integral.</figcaption>
</figure>

**Question two.** If you know the slope everywhere, what is the curve? Can you find the distance a car has gone from its speedometer alone?

In the 1600s Isaac Newton and Gottfried Leibniz, working separately, saw that the two questions have *one* answer. Finding an area is finding a slope, run backwards. Leibniz wrote the sum with a stretched S, for *summa*: $\displaystyle\int f(x)\,dx$ says "add up strips of height $f(x)$ and width $dx$". That is an **[[integral]]**. The function inside is the [[integrand]].

```ng-video
id: video-fundamental-theorem
title: Why area is slope run backwards
youtube: https://www.youtube.com/watch?v=rfG8ce4nNh0
channel: 3Blue1Brown
note: Watch how the distance travelled appears as thin strips under a speed graph. Then draw the strips figure above from memory and label one strip $f(x)$ by $dx$.
```

```ng-fill
id: fill-strips-close-in
title: Thinner strips, closer answer
cols: Area under $y=x^2$, 0 to 3 | Total of the strips
row: 3 strips, width 1 (left-edge heights 0, 1, 4) | [[$0+1+4=5$]]
row: 6 strips, width 0.5 | [[6.875]]
row: 30 strips, width 0.1 | [[8.555]]
row: the integral $\int_0^3x^2\,dx$ | [[$\dfrac{3^3}{3}=9$, exactly]]
```

**In one breath:** An integral adds up endless thin strips. The surprise is that differentiation, run backwards, gives the total.

## A family of curves

*NCERT 7.2 · Example 4*

If $\dfrac{d}{dx}F(x)=f(x)$, then $F$ is an **[[antiderivative]]** of $f$. But $x^2$, $x^2+5$ and $x^2-3$ all have the [[derivative]] $2x$. The slope tells you the shape of the curve. It cannot tell you the height.

```ng-figure
id: ch07-family
title: Same slope, different heights
svg:
<svg viewBox="0 0 320 212" role="img" aria-label="Three copies of one curve at different heights. At the same x all three have parallel tangents" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M16,150L304,150" stroke-opacity="0.6"/><path d="M160,190L160,10" stroke-opacity="0.6"/><path d="M45.6,88.1L49.4,93.9L53.2,99.4L57,104.8L60.9,110L64.7,115L68.5,119.8L72.3,124.3L76.1,128.7L79.9,132.9L83.7,136.9L87.5,140.8L91.4,144.4L95.2,147.8L99,151L102.8,154L106.6,156.9L110.4,159.5L114.2,161.9L118.1,164.2L121.9,166.2L125.7,168.1L129.5,169.8L133.3,171.2L137.1,172.5L140.9,173.6L144.7,174.4L148.6,175.1L152.4,175.6L156.2,175.9L160,176L163.8,175.9L167.6,175.6L171.4,175.1L175.3,174.4L179.1,173.6L182.9,172.5L186.7,171.2L190.5,169.8L194.3,168.1L198.1,166.2L201.9,164.2L205.8,161.9L209.6,159.5L213.4,156.9L217.2,154L221,151L224.8,147.8L228.6,144.4L232.5,140.8L236.3,136.9L240.1,132.9L243.9,128.7L247.7,124.3L251.5,119.8L255.3,115L259.1,110L263,104.8L266.8,99.4L270.6,93.9L274.4,88.1" class="u" stroke-width="2.4"/><path d="M193,172.6L241.4,135.4" stroke="#E0B400" stroke-width="3"/><circle cx="217.2" cy="154" r="3" fill="currentColor" stroke="none"/><path d="M45.6,41.3L49.4,47.1L53.2,52.6L57,58L60.9,63.2L64.7,68.2L68.5,73L72.3,77.5L76.1,81.9L79.9,86.1L83.7,90.1L87.5,94L91.4,97.6L95.2,101L99,104.2L102.8,107.2L106.6,110.1L110.4,112.7L114.2,115.1L118.1,117.4L121.9,119.4L125.7,121.3L129.5,123L133.3,124.4L137.1,125.7L140.9,126.8L144.7,127.6L148.6,128.3L152.4,128.8L156.2,129.1L160,129.2L163.8,129.1L167.6,128.8L171.4,128.3L175.3,127.6L179.1,126.8L182.9,125.7L186.7,124.4L190.5,123L194.3,121.3L198.1,119.4L201.9,117.4L205.8,115.1L209.6,112.7L213.4,110.1L217.2,107.2L221,104.2L224.8,101L228.6,97.6L232.5,94L236.3,90.1L240.1,86.1L243.9,81.9L247.7,77.5L251.5,73L255.3,68.2L259.1,63.2L263,58L266.8,52.6L270.6,47.1L274.4,41.3" class="u" stroke-width="2.4"/><path d="M193,125.8L241.4,88.6" stroke="#E0B400" stroke-width="3"/><circle cx="217.2" cy="107.2" r="3" fill="currentColor" stroke="none"/><path d="M59.7,14.8L63,19.2L66.4,23.5L69.7,27.6L73,31.6L76.4,35.5L79.7,39.1L83.1,42.7L86.4,46L89.8,49.3L93.1,52.4L96.5,55.3L99.8,58.1L103.1,60.7L106.5,63.2L109.8,65.5L113.2,67.7L116.5,69.7L119.9,71.6L123.2,73.3L126.6,74.9L129.9,76.3L133.2,77.6L136.6,78.7L139.9,79.7L143.3,80.5L146.6,81.2L150,81.7L153.3,82.1L156.7,82.3L160,82.4L163.3,82.3L166.7,82.1L170,81.7L173.4,81.2L176.7,80.5L180.1,79.7L183.4,78.7L186.8,77.6L190.1,76.3L193.4,74.9L196.8,73.3L200.1,71.6L203.5,69.7L206.8,67.7L210.2,65.5L213.5,63.2L216.9,60.7L220.2,58.1L223.5,55.3L226.9,52.4L230.2,49.3L233.6,46L236.9,42.7L240.3,39.1L243.6,35.5L247,31.6L250.3,27.6L253.6,23.5L257,19.2L260.3,14.8" class="u" stroke-width="2.4"/><path d="M193,79L241.4,41.8" stroke="#E0B400" stroke-width="3"/><circle cx="217.2" cy="60.4" r="3" fill="currentColor" stroke="none"/><path d="M217.2,183.8L217.2,12.2" stroke-dasharray="4 4" stroke-opacity="0.7"/><text x="217.2" y="206" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">same x</text><text x="310" y="166" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">x</text><text x="150" y="20" text-anchor="end" font-size="13" fill="currentColor" stroke="none">y</text></svg>
caption: Three antiderivatives of the same function. Gold: at the same x the tangents are parallel.
part: 204, 66 | Parallel tangents | Adding C lifts the curve but does not turn it.
part: 74, 122 | The lowest curve | Its C is negative: the whole curve sits lower.
```

So we write the whole family at once: $\displaystyle\int f(x)\,dx=F(x)+C$. This is the **[[indefinite integral|indefinite-integral]]**, and $C$ is the [[constant of integration|constant-of-integration]]. One known point picks out one curve.

:::skeleton Worked example: one curve from the family (2 marks)
*Find $f(x)$ if $f'(x)=6x^2-4x$ and $f(1)=5$.*

$f(x)=\displaystyle\int(6x^2-4x)\,dx=2x^3-2x^2+C$ [1]

$f(1)=2-2+C=5$, so $C=5$ and $\boxed{f(x)=2x^3-2x^2+5}$ [1]
:::

:::tip The easiest half mark in the paper
Every indefinite integral ends with $+C$. Leaving it out costs ½ mark.
:::

```ng-graph
id: graph-family
title: Lift the curve, watch the tangent
x: x | -3 | 3
y: height y | -5 | 5
curve: F(x) = x³/3 − x + C | x^3/3 - x + C
curve: tangent at x = a | (a^2-1)*(x-a) + a^3/3 - a + C
slider: C | $C$ | -3 | 3 | 0.5 | 0
slider: a | $a$ | -2 | 2 | 0.25 | 1.5
note: Move $C$: the tangent rises with the curve and never turns. Move $a$: now it turns, because the slope is $a^2-1$, and $C$ is not in it.
```

```ng-video
id: video-antiderivatives
title: Antiderivatives and the constant C
youtube: https://www.youtube.com/watch?v=x3feH-6BFeE
channel: Khan Academy India - English
note: Pause when the $+C$ appears and say why it is needed. Then write ten derivatives you know and, beside each, the integral it gives.
```

```ng-numerical
id: num-find-the-constant
title: One known point fixes C
question: A curve has $f'(x)={{a}}x^2+{{b}}$ and passes through $(0,\,{{c}})$. Find $f(2)$.
var: a | 3 | 9 | 3
var: b | 1 | 5 | 1
var: c | 1 | 6 | 1
answer: 8*a/3+2*b+c
dp: 0
tol: 1
step: Integrate: $f(x)={{a/3:0}}x^3+{{b}}x+C$.
step: At $x=0$, $f={{c}}$, so $C={{c}}$.
step: $f(2)={{a/3:0}}\times8+{{b}}\times2+{{c}}=$ **{{8*a/3+2*b+c:0}}**
```

**In one breath:** The slope gives the shape, not the height. So write $+C$, and use a known point to fix it.

## The list you already know

*NCERT 7.2.1 · Examples 1–3 · Exercise 7.1*

Read your table of derivatives from right to left and you have a table of integrals.

:::formula Read backwards
$\displaystyle\int x^n\,dx=\dfrac{x^{n+1}}{n+1}$ for $n\ne-1$

$\displaystyle\int\dfrac{dx}{x}=\log|x|$   $\displaystyle\int e^x\,dx=e^x$   $\displaystyle\int a^x\,dx=\dfrac{a^x}{\log a}$

$\displaystyle\int\sin x\,dx=-\cos x$   $\displaystyle\int\cos x\,dx=\sin x$

$\displaystyle\int\sec^2x\,dx=\tan x$   $\displaystyle\int\operatorname{cosec}^2x\,dx=-\cot x$

$\displaystyle\int\sec x\tan x\,dx=\sec x$   $\displaystyle\int\operatorname{cosec}x\cot x\,dx=-\operatorname{cosec}x$

$\displaystyle\int\dfrac{dx}{\sqrt{1-x^2}}=\sin^{-1}x$   $\displaystyle\int\dfrac{dx}{1+x^2}=\tan^{-1}x$

(each $+C$)
:::

Why the [[modulus|absolute-value]] in $\log|x|$? Because $\dfrac1x$ also exists for negative $x$, where $\log x$ does not. There $\log(-x)$ does the job: its derivative is $\dfrac1x$ too.

Sums split and constants come out in front. **Products and quotients do not split.** So break the integrand into a sum *first*.

:::skeleton Worked example: divide term by term (2 marks)
*Find $\displaystyle\int\dfrac{2x^3+3x-4}{x^2}\,dx$.*

$\dfrac{2x^3+3x-4}{x^2}=2x+\dfrac3x-4x^{-2}$ [1]

Integral $=\boxed{x^2+3\log|x|+\dfrac4x+C}$ [1]
:::

In the same way $\dfrac{3-2\sin x}{\cos^2x}$ is $3\sec^2x-2\sec x\tan x,$ and its integral is $3\tan x-2\sec x+C.$

```ng-fill
id: fill-basic-list
title: What was differentiated?
cols: Integrand | Integral (+ C)
row: $\sqrt x$ | [[$\dfrac23x^{3/2}$]]
row: $5^x$ | [[$\dfrac{5^x}{\log5}$]]
row: $\sec x(\sec x+\tan x)$ | [[$\tan x+\sec x$]]
row: $\left(x+\dfrac1x\right)^2$ | [[$\dfrac{x^3}{3}+2x-\dfrac1x$]]
row: $e^{3\log x}$ | [[it is $x^3$, so $\dfrac{x^4}{4}$]]
```

**In one breath:** Expand, divide or simplify until every term is on the list. Never integrate a product factor by factor.

## Undo the chain rule

*NCERT 7.3.1 · Example 5 · Exercise 7.2*

Differentiate $\sin(2x^3+1)$ and you get $\cos(2x^3+1)\cdot6x^2$. That is the footprint of the chain rule: *a function, with the derivative of its inside beside it*. Call the inside $t$. This is **[[integration by substitution|integration-by-substitution]]**.

:::skeleton Worked example: substitution (2 marks)
*Find $\displaystyle\int\dfrac{(\tan^{-1}x)^3}{1+x^2}\,dx$.*

Put $\tan^{-1}x=t$, so $\dfrac{dx}{1+x^2}=dt$ [1]

$\displaystyle\int t^3\,dt=\dfrac{t^4}{4}+C=\boxed{\dfrac{(\tan^{-1}x)^4}{4}+C}$ [1]
:::

**A missing number is no problem.** In $\displaystyle\int\dfrac{x^2}{(x^3+5)^2}\,dx$ put $x^3+5=t$. Then $x^2\,dx=\dfrac13\,dt$, and the answer is $-\dfrac{1}{3(x^3+5)}+C$.

**Inside $ax+b$?** Integrate as usual and divide by $a$: $\displaystyle\int\cos3x\,dx=\dfrac13\sin3x+C$.

```ng-mnemonic
id: spot-the-derivative
title: When to substitute
trick: **Spot a function sitting next to its own derivative**
meaning: $\int\dfrac{f'(x)}{f(x)}\,dx=\log\lvert f(x)\rvert+C$ and $\int f'(x)\,[f(x)]^n\,dx=\dfrac{[f(x)]^{n+1}}{n+1}+C$.
meaning: Put $t$ = the inside function; its derivative, already present, becomes $dt$.
prompt: What do you look for before choosing a substitution?
```

```ng-video
id: video-u-substitution
title: Substitution: spotting the inside function
youtube: https://www.youtube.com/watch?v=b76wePnIBdU
channel: Khan Academy
note: The video writes $u$ where we write $t$. Pause before the substitution and choose it yourself, then work the first two rows of the table below on paper.
```

```ng-fill
id: fill-choose-t
title: Choose t, then finish on paper
cols: Integrand | Put t, and get (+ C)
row: $2x\sin(x^2+1)$ | [[$t=x^2+1$ gives $-\cos(x^2+1)$]]
row: $\dfrac{1}{x\log x}$ | [[$t=\log x$ gives $\log\lvert\log x\rvert$]]
row: $\dfrac{e^{\tan^{-1}x}}{1+x^2}$ | [[$t=\tan^{-1}x$ gives $e^{\tan^{-1}x}$]]
row: $\dfrac{\cos\sqrt x}{\sqrt x}$ | [[$t=\sqrt x$ gives $2\sin\sqrt x$]]
row: $\dfrac{\sin x}{(1+\cos x)^2}$ | [[$t=1+\cos x$ gives $\dfrac{1}{1+\cos x}$]]
```

**In one breath:** Inside function with its derivative beside it: call the inside $t$, and change *every* $x$, including $dx$.

## When the derivative is not there

*NCERT Exercise 7.2, Q 7, 10–12*

Substitute anyway, to turn a root into a plain letter.

:::skeleton Worked example: a leftover x (3 marks)
*Find $\displaystyle\int x\sqrt{x+3}\,dx$.*

Put $x+3=t$. Then $dx=dt$ and the leftover $x$ is $t-3$ [1]

$\displaystyle\int(t-3)\sqrt t\,dt=\int\left(t^{3/2}-3t^{1/2}\right)dt$ [1]

$=\boxed{\dfrac25(x+3)^{5/2}-2(x+3)^{3/2}+C}$ [1]
:::

**Two different roots?** Choose the power that clears both. For $\displaystyle\int\dfrac{dx}{\sqrt x+\sqrt[4]x}$ the roots need 2 and 4, so put $x=t^4$ and $dx=4t^3\,dt$:

$$\begin{aligned}\int\frac{4t^3}{t^2+t}\,dt&=4\int\frac{t^2}{t+1}\,dt\\&=4\int\left(t-1+\frac{1}{t+1}\right)dt\end{aligned}$$

The answer is $2\sqrt x-4\sqrt[4]x+4\log\left(1+\sqrt[4]x\right)+C.$

```ng-fill
id: fill-clear-roots
title: What would you put?
cols: Integrand | First move
row: $x\sqrt{x+2}$ | [[$t=x+2$, so $x=t-2$]]
row: $\dfrac{1}{\sqrt x+\sqrt[3]x}$ | [[$x=t^6$]]
row: $\dfrac{1}{x+\sqrt x}$ | [[$\sqrt x=t$: bottom is $\sqrt x(\sqrt x+1)$]]
row: $\dfrac{1}{\sqrt{x+2}+\sqrt x}$ | [[multiply by $\sqrt{x+2}-\sqrt x$]]
```

**In one breath:** Name the ugliest root $t$ and rewrite everything. An ordinary power of $t$ is always easier.

## Top is the derivative of the bottom

*NCERT 7.3.1 · Example 6(iii) · Exercise 7.2, Q 19–34*

Then the answer is a [[logarithm]]. That one line gives four results to know by heart.

- $\tan x=\dfrac{\sin x}{\cos x}$. The top is *minus* the derivative of $\cos x$, so $\displaystyle\int\tan x\,dx=-\log|\cos x|+C=\log|\sec x|+C$.
- $\cot x=\dfrac{\cos x}{\sin x}$, so $\displaystyle\int\cot x\,dx=\log|\sin x|+C$.
- $\sec x$ needs a push: multiply top and bottom by $\sec x+\tan x$. Then $\displaystyle\int\sec x\,dx=\log|\sec x+\tan x|+C$.
- In the same way $\displaystyle\int\operatorname{cosec}x\,dx=\log|\operatorname{cosec}x-\cot x|+C$.

If the top is not the derivative, *build* it: top $=A\,(\text{bottom})+B\,(\text{its derivative})$.

:::skeleton Worked example: build the top (3 marks)
*Find $\displaystyle\int\dfrac{\sin x+3\cos x}{\sin x+\cos x}\,dx$.*

Let $\sin x+3\cos x=A(\sin x+\cos x)+B(\cos x-\sin x)$ [½]

$\sin x$: $A-B=1$. $\cos x$: $A+B=3$. So $A=2$, $B=1$ [1]

$I=\displaystyle\int2\,dx+\int\dfrac{\cos x-\sin x}{\sin x+\cos x}\,dx$ [½]

$=\boxed{2x+\log|\sin x+\cos x|+C}$ [1]
:::

```ng-fill
id: fill-log-pattern
title: See the derivative on top
cols: Integrand | Integral (+ C)
row: $\dfrac{2x+3}{x^2+3x+7}$ | [[$\log\lvert x^2+3x+7\rvert$]]
row: $\dfrac{e^x-e^{-x}}{e^x+e^{-x}}$ | [[$\log(e^x+e^{-x})$]]
row: $\dfrac{1+\cos x}{x+\sin x}$ | [[$\log\lvert x+\sin x\rvert$]]
row: $\dfrac{1}{1+\cot x}$, first step | [[write it as $\dfrac{\sin x}{\sin x+\cos x}$]]
```

**In one breath:** Derivative over function gives log of the function. If it is not quite there, build it.

## Powers of sine and cosine

*NCERT 7.3.2 · Examples 6, 7 · Exercise 7.3*

$\sin^2x$ is not on the list. But look at its graph: a faster wave, swinging evenly about the level ½.

<figure class="fig" id="ch07-share">
<svg viewBox="0 0 334 146" role="img" aria-label="Graphs of sin squared and cos squared from 0 to pi, waving about the level one half" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M14,120L326,120" stroke-opacity="0.6"/><path d="M24,130L24,16" stroke-opacity="0.6"/><path d="M24,120L24,120L28.8,119.8L33.6,119L38.5,117.8L43.3,116.2L48.1,114.1L52.9,111.6L57.7,108.7L62.5,105.4L67.4,101.9L72.2,98L77,93.9L81.8,89.6L86.6,85.1L91.4,80.6L96.3,76L101.1,71.4L105.9,66.9L110.7,62.4L115.5,58.1L120.3,54L125.2,50.1L130,46.6L134.8,43.3L139.6,40.4L144.4,37.9L149.2,35.8L154.1,34.2L158.9,33L163.7,32.2L168.5,32L173.3,32.2L178.1,33L183,34.2L187.8,35.8L192.6,37.9L197.4,40.4L202.2,43.3L207.1,46.6L211.9,50.1L216.7,54L221.5,58.1L226.3,62.4L231.1,66.9L236,71.4L240.8,76L245.6,80.6L250.4,85.1L255.2,89.6L260,93.9L264.9,98L269.7,101.9L274.5,105.4L279.3,108.7L284.1,111.6L288.9,114.1L293.8,116.2L298.6,117.8L303.4,119L308.2,119.8L313,120L313,120Z" class="uf" fill-opacity="0.16" stroke="none"/><path d="M24,120L28.8,119.8L33.6,119L38.5,117.8L43.3,116.2L48.1,114.1L52.9,111.6L57.7,108.7L62.5,105.4L67.4,101.9L72.2,98L77,93.9L81.8,89.6L86.6,85.1L91.4,80.6L96.3,76L101.1,71.4L105.9,66.9L110.7,62.4L115.5,58.1L120.3,54L125.2,50.1L130,46.6L134.8,43.3L139.6,40.4L144.4,37.9L149.2,35.8L154.1,34.2L158.9,33L163.7,32.2L168.5,32L173.3,32.2L178.1,33L183,34.2L187.8,35.8L192.6,37.9L197.4,40.4L202.2,43.3L207.1,46.6L211.9,50.1L216.7,54L221.5,58.1L226.3,62.4L231.1,66.9L236,71.4L240.8,76L245.6,80.6L250.4,85.1L255.2,89.6L260,93.9L264.9,98L269.7,101.9L274.5,105.4L279.3,108.7L284.1,111.6L288.9,114.1L293.8,116.2L298.6,117.8L303.4,119L308.2,119.8L313,120" class="u" stroke-width="2.4"/><path d="M24,32L28.8,32.2L33.6,33L38.5,34.2L43.3,35.8L48.1,37.9L52.9,40.4L57.7,43.3L62.5,46.6L67.4,50.1L72.2,54L77,58.1L81.8,62.4L86.6,66.9L91.4,71.4L96.3,76L101.1,80.6L105.9,85.1L110.7,89.6L115.5,93.9L120.3,98L125.2,101.9L130,105.4L134.8,108.7L139.6,111.6L144.4,114.1L149.2,116.2L154.1,117.8L158.9,119L163.7,119.8L168.5,120L173.3,119.8L178.1,119L183,117.8L187.8,116.2L192.6,114.1L197.4,111.6L202.2,108.7L207.1,105.4L211.9,101.9L216.7,98L221.5,93.9L226.3,89.6L231.1,85.1L236,80.6L240.8,76L245.6,71.4L250.4,66.9L255.2,62.4L260,58.1L264.9,54L269.7,50.1L274.5,46.6L279.3,43.3L284.1,40.4L288.9,37.9L293.8,35.8L298.6,34.2L303.4,33L308.2,32.2L313,32" stroke-dasharray="5 4" stroke-width="1.8"/><path d="M24,76L313,76" stroke="#E0B400" stroke-width="3"/><path d="M24,32L313,32" stroke-dasharray="4 4" stroke-opacity="0.7"/><text x="168.5" y="24" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">sin²x</text><text x="48" y="24" text-anchor="start" font-size="13" fill="currentColor" stroke="none">cos²x</text><text x="313" y="137" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">π</text><text x="168.5" y="137" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">π/2</text><text x="18" y="80" text-anchor="end" font-size="13" fill="currentColor" stroke="none">½</text><text x="18" y="36" text-anchor="end" font-size="13" fill="currentColor" stroke="none">1</text></svg>
<figcaption>The two squares add up to 1 and share it equally. From 0 to π the shaded area is exactly half the rectangle: π/2.</figcaption>
</figure>

That picture is the double-angle [[identity]]: $\sin^2x=\dfrac{1-\cos2x}{2}$ and $\cos^2x=\dfrac{1+\cos2x}{2}.$

- **Even power: lower it.** $\displaystyle\int\sin^23x\,dx=\int\dfrac{1-\cos6x}{2}\,dx=\dfrac x2-\dfrac{\sin6x}{12}+C$. For a fourth power, do it twice.
- **Odd power: keep one factor aside.** It becomes the $dt$.
- **Powers of tan:** use $\tan^2x=\sec^2x-1$. So $\displaystyle\int\tan^3x\,dx=\int\tan x\,(\sec^2x-1)\,dx=\dfrac{\tan^2x}{2}-\log|\sec x|+C$.

:::skeleton Worked example: an odd power (2 marks)
*Find $\displaystyle\int\cos^3x\,dx$.*

$\cos^3x=(1-\sin^2x)\cos x$. Put $\sin x=t$, $\cos x\,dx=dt$ [1]

$\displaystyle\int(1-t^2)\,dt=\boxed{\sin x-\dfrac{\sin^3x}{3}+C}$ [1]
:::

:::tip Two right answers
The identity for $\cos3x$ gives $\dfrac{3\sin x}{4}+\dfrac{\sin3x}{12}+C$ instead. It is the same function. Not sure? Differentiate both.
:::

```ng-fill
id: fill-sin-cos-powers
title: Even or odd?
cols: Integrand | Plan
row: $\cos^2(3x)$ | [[lower: $\dfrac{1+\cos6x}{2}$]]
row: $\sin^5x$ | [[keep one $\sin x$; $t=\cos x$]]
row: $\sin^2x\cos^3x$ | [[keep one $\cos x$; $t=\sin x$]]
row: $\sin^4x$ | [[lower twice]]
row: $\tan^4x$ | [[$\tan^2x\,(\sec^2x-1)$]]
```

**In one breath:** Even powers: lower with the double angle. Odd powers: save one factor and substitute.

## Three tricks with angles

*NCERT Examples 6(ii), 7(ii) · Exercise 7.3*

**A product of two different angles:** turn it into a sum. $2\cos A\cos B=\cos(A+B)+\cos(A-B),$ so

$$\begin{aligned}&\int\cos5x\cos3x\,dx\\&=\frac12\int(\cos8x+\cos2x)\,dx\\&=\frac{\sin8x}{16}+\frac{\sin2x}{4}+C\end{aligned}$$

:::tip Trick 1: write 1 as sin²x + cos²x
$\dfrac{1}{\sin^2x\cos^2x}=\dfrac{\sin^2x+\cos^2x}{\sin^2x\cos^2x}=\sec^2x+\operatorname{cosec}^2x$, so the integral is $\tan x-\cot x+C$.
:::

:::tip Trick 2: multiply by the conjugate
For $\dfrac{1}{1-\cos x}$ multiply top and bottom by the [[conjugate]] $1+\cos x$. You get $\operatorname{cosec}^2x+\operatorname{cosec}x\cot x$, so the integral is $-\cot x-\operatorname{cosec}x+C$.
:::

:::skeleton Worked example: Trick 3, use the angle below (3 marks)
*Find $\displaystyle\int\dfrac{\sin(x-a)}{\sin x}\,dx$.*

$\sin(x-a)=\sin x\cos a-\cos x\sin a$ [1]

$I=\displaystyle\int(\cos a-\sin a\cot x)\,dx$ [1]

$=\boxed{x\cos a-\sin a\,\log|\sin x|+C}$ [1]
:::

If the shifted angle is *below*, as in $\dfrac{\sin x}{\sin(x+a)}$, write the top angle as $x=(x+a)-a$ and expand.

```ng-fill
id: fill-trig-moves
title: Trigonometric integrals: which move?
cols: You see | Do this
row: $\sin^2x$ or $\cos^2x$ | [[double-angle identity]]
row: $\sin^3x$, $\cos^5x$ (odd power) | [[keep one factor, convert the rest, substitute]]
row: $\sin3x\cos2x$ | [[product to sum]]
row: $\tan^2x$ | [[$\sec^2x-1$]]
row: $\dfrac{1}{\sin^2x\cos^2x}$ | [[write $1=\sin^2x+\cos^2x$]]
row: $\dfrac{1}{1+\sin x}$ | [[multiply by $1-\sin x$]]
row: $\dfrac{\sin x}{\sin(x+a)}$ | [[write $x=(x+a)-a$]]
```

**In one breath:** Product to sum; 1 as $\sin^2x+\cos^2x$; the conjugate; the angle below. One of these opens almost every trigonometric integral.

## Six special integrals

*NCERT 7.4 · Exercise 7.4, Q 1–9*

:::formula The six special integrals
$\displaystyle\int\dfrac{dx}{x^2+a^2}=\dfrac1a\tan^{-1}\dfrac xa$

$\displaystyle\int\dfrac{dx}{x^2-a^2}=\dfrac{1}{2a}\log\left|\dfrac{x-a}{x+a}\right|$

$\displaystyle\int\dfrac{dx}{a^2-x^2}=\dfrac{1}{2a}\log\left|\dfrac{a+x}{a-x}\right|$

$\displaystyle\int\dfrac{dx}{\sqrt{a^2-x^2}}=\sin^{-1}\dfrac xa$

$\displaystyle\int\dfrac{dx}{\sqrt{x^2\pm a^2}}=\log\left|x+\sqrt{x^2\pm a^2}\right|$

(each $+C$)
:::

They come from [[Pythagoras|pythagoras-theorem]]. A root of two squares is one side of a right triangle, so let an angle do the work.

<figure class="fig" id="ch07-triangles">
<svg viewBox="0 44 338 146" role="img" aria-label="Three right triangles: for a squared minus x squared, x squared plus a squared, and x squared minus a squared" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M14,120L86,120L86,60Z"/><path d="M14,120L86,120" stroke="#E0B400" stroke-width="3"/><path d="M77,120L77,111L86,111" stroke-opacity="0.6"/><path d="M34,120A20,20 0 0 0 29.4,107.2"/><text x="42" y="115" text-anchor="start" font-size="13" fill="currentColor" stroke="none">θ</text><text x="50" y="136" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">√</text><text x="90" y="95" text-anchor="start" font-size="13" fill="currentColor" stroke="none">x</text><text x="46" y="80" text-anchor="end" font-size="13" fill="currentColor" stroke="none">a</text><text x="58" y="162" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">√(a² − x²)</text><text x="58" y="180" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">x = a sin θ</text><path d="M128,120L200,120L200,60Z"/><path d="M128,120L200,60" stroke="#E0B400" stroke-width="3"/><path d="M191,120L191,111L200,111" stroke-opacity="0.6"/><path d="M148,120A20,20 0 0 0 143.4,107.2"/><text x="156" y="115" text-anchor="start" font-size="13" fill="currentColor" stroke="none">θ</text><text x="164" y="136" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">a</text><text x="204" y="95" text-anchor="start" font-size="13" fill="currentColor" stroke="none">x</text><text x="160" y="80" text-anchor="end" font-size="13" fill="currentColor" stroke="none">√</text><text x="172" y="162" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">√(x² + a²)</text><text x="172" y="180" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">x = a tan θ</text><path d="M242,120L314,120L314,60Z"/><path d="M314,120L314,60" stroke="#E0B400" stroke-width="3"/><path d="M305,120L305,111L314,111" stroke-opacity="0.6"/><path d="M262,120A20,20 0 0 0 257.4,107.2"/><text x="270" y="115" text-anchor="start" font-size="13" fill="currentColor" stroke="none">θ</text><text x="278" y="136" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">a</text><text x="318" y="95" text-anchor="start" font-size="13" fill="currentColor" stroke="none">√</text><text x="274" y="80" text-anchor="end" font-size="13" fill="currentColor" stroke="none">x</text><text x="286" y="162" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">√(x² − a²)</text><text x="286" y="180" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">x = a sec θ</text></svg>
<figcaption>Gold: the side that is the root. Choose the angle, and the root becomes one trigonometric ratio.</figcaption>
</figure>

The middle one: $x=a\tan\theta$ gives $dx=a\sec^2\theta\,d\theta$ and $x^2+a^2=a^2\sec^2\theta$. So $\displaystyle\int\dfrac{dx}{x^2+a^2}=\int\dfrac1a\,d\theta=\dfrac1a\tan^{-1}\dfrac xa+C$.

:::tip The number in front of x²
$\displaystyle\int\dfrac{dx}{25+4x^2}$: here the square is $(2x)^2$, so $2x$ is the letter. Use $a=5$, then divide by 2: $\dfrac12\cdot\dfrac15\tan^{-1}\dfrac{2x}{5}+C$.
:::

```ng-fill
id: fill-standard-forms
title: Six standard forms
cols: Integral | Result (+ C)
row: $\int\dfrac{dx}{x^2+a^2}$ | [[$\dfrac1a\tan^{-1}\dfrac xa$]]
row: $\int\dfrac{dx}{x^2-a^2}$ | [[$\dfrac{1}{2a}\log\left\lvert\dfrac{x-a}{x+a}\right\rvert$]]
row: $\int\dfrac{dx}{a^2-x^2}$ | [[$\dfrac{1}{2a}\log\left\lvert\dfrac{a+x}{a-x}\right\rvert$]]
row: $\int\dfrac{dx}{\sqrt{a^2-x^2}}$ | [[$\sin^{-1}\dfrac xa$]]
row: $\int\dfrac{dx}{\sqrt{x^2+a^2}}$ | [[$\log\left\lvert x+\sqrt{x^2+a^2}\right\rvert$]]
row: $\int\dfrac{dx}{\sqrt{x^2-a^2}}$ | [[$\log\left\lvert x+\sqrt{x^2-a^2}\right\rvert$]]
```

**In one breath:** No root, plus: $\tan^{-1}$. No root, minus: log of a ratio. Root of $a^2-x^2$: $\sin^{-1}$. Any other root: log of $x$ plus the root.

## Complete the square first

*NCERT Examples 8, 9 · Exercise 7.4, Q 10–15*

Any [[quadratic|quadratic-expression]] becomes one of the six when you complete the square.

:::skeleton Worked example: a minus in front of x² (2 marks)
*Find $\displaystyle\int\dfrac{dx}{\sqrt{8+2x-x^2}}$.*

$8+2x-x^2=9-(x^2-2x+1)=3^2-(x-1)^2$ [1]

Integral $=\boxed{\sin^{-1}\dfrac{x-1}{3}+C}$ [1]
:::

:::skeleton Worked example: a number in front of x² (2 marks)
*Find $\displaystyle\int\dfrac{dx}{2x^2-4x+10}$.*

Take out the 2: $2x^2-4x+10=2\left[(x-1)^2+2^2\right]$ [1]

$\dfrac12\displaystyle\int\dfrac{dx}{(x-1)^2+2^2}=\boxed{\dfrac14\tan^{-1}\dfrac{x-1}{2}+C}$ [1]
:::

:::tip Under a root, take the number out as a root
$\sqrt{2x^2+\dots}=\sqrt2\,\sqrt{x^2+\dots}$. So the number in front is $\dfrac{1}{\sqrt2}$, not $\dfrac12$.
:::

```ng-numerical
id: num-complete-square
title: Complete the square
question: Write $x^2+{{2*h:0}}x+{{h^2+k:0}}$ as $(x+{{h}})^2+k$. Which number is $k$?
var: h | 1 | 6 | 1
var: k | 2 | 16 | 1
answer: k
dp: 0
tol: 1
step: Half of ${{2*h:0}}$ is ${{h}}$, and ${{h}}^2={{h^2:0}}$.
step: $k={{h^2+k:0}}-{{h^2:0}}=$ **{{k}}**
step: So the integral of 1 over it is $\dfrac{1}{\sqrt{ {{k}} }}\tan^{-1}\dfrac{x+{{h}}}{\sqrt{ {{k}} }}+C$.
```

**In one breath:** Take out the number in front, halve the $x$ [[coefficient]], square it, and read off one of the six.

## A linear top

*NCERT Example 10 · Exercise 7.4, Q 16–23*

With $px+q$ on top, split it: one part *is* the derivative of the quadratic, the other is only a number.

:::skeleton Worked example: linear over a root (3 marks)
*Find $\displaystyle\int\dfrac{x+5}{\sqrt{3-2x-x^2}}\,dx$.*

$\dfrac{d}{dx}(3-2x-x^2)=-2-2x$, and $x+5=-\dfrac12(-2-2x)+4$ [1]

First part: $-\dfrac12\displaystyle\int\dfrac{dt}{\sqrt t}=-\sqrt{3-2x-x^2}$ [1]

Second part: $3-2x-x^2=4-(x+1)^2$, giving $4\sin^{-1}\dfrac{x+1}{2}$ [½]

$\boxed{-\sqrt{3-2x-x^2}+4\sin^{-1}\dfrac{x+1}{2}+C}$ [½]
:::

Without the root the first part is a log. For $\dfrac{2x+7}{x^2+4x+13}$ the top is $(2x+4)+3$, and the bottom is $(x+2)^2+3^2$. The integral is $\log(x^2+4x+13)+\tan^{-1}\dfrac{x+2}{3}+C.$

```ng-steps
id: steps-quadratic-denominator
title: Integrals of (px + q) over a quadratic
step: Write the numerator as $px+q=A\cdot\dfrac{d}{dx}(\text{quadratic})+B$ and find $A$, $B$ by comparing coefficients.
step: Split into two integrals.
step: First part: put $t$ = the quadratic. It gives a log (no root) or $2\sqrt t$ (with root).
step: Second part: complete the square and use a standard form.
```

```ng-numerical
id: num-linear-top
title: Find A and B
question: ${{2*A}}x+{{A*m+B}}=A\,(2x+{{m}})+B$. What is $B$?
var: A | 2 | 5 | 1
var: m | 2 | 8 | 2
var: B | 1 | 9 | 1
answer: B
dp: 0
tol: 1
step: Coefficient of $x$: $2A={{2*A}}$, so $A={{A}}$.
step: Constant: $B={{A*m+B}}-{{A}}\times{{m}}=$ **{{B}}**
```

**In one breath:** Top = $A\times$ (derivative of the quadratic) $+\,B$. The first piece substitutes, the second completes the square.

## Undo the adding of fractions

*NCERT 7.5 · Example 11 · Exercise 7.5, Q 1–5*

$\dfrac{2}{x-1}-\dfrac{1}{x+3}$ is easy to integrate. Add the two fractions and you get $\dfrac{x+7}{(x-1)(x+3)}$, which looks hard. So go back to the first form. The pieces are called **[[partial fractions|partial-fractions]]**.

:::skeleton Worked example: two different factors (3 marks)
*Find $\displaystyle\int\dfrac{x+7}{(x-1)(x+3)}\,dx$.*

Let $\dfrac{x+7}{(x-1)(x+3)}=\dfrac{A}{x-1}+\dfrac{B}{x+3}$ [½]

$x+7=A(x+3)+B(x-1)$. Put $x=1:$ $A=2$. Put $x=-3$: $B=-1$ [1½]

$\boxed{2\log|x-1|-\log|x+3|+C}$ [1]
:::

The statement is an identity, true for *every* $x$, so choose the values that wipe out a term.

:::tip A ten-second check
Cover the factor $(x-1)$ in the original fraction and put $x=1$ in what is left: $\dfrac{8}{4}=2$. That is $A$. Use it only to check, and only for factors that appear once.
:::

```ng-video
id: video-partial-fractions
title: Integrating with partial fractions
youtube: https://www.youtube.com/watch?v=Mt92Ozs7aJg
channel: Khan Academy
note: Check the degrees first, as the video does. Then integrate $\dfrac{1}{x^2-1}$ on paper by partial fractions and compare with the special form $\dfrac{1}{x^2-a^2}$.
```

```ng-numerical
id: num-cover-up
title: Find the constant over the first factor
question: $\dfrac{ {{p}}x+{{q}} }{(x-{{a}})(x+{{b}})}=\dfrac{A}{x-{{a}}}+\dfrac{B}{x+{{b}}}$. Find $A$.
var: p | 1 | 5 | 1
var: q | 1 | 9 | 1
var: a | 1 | 4 | 1
var: b | 1 | 5 | 1
answer: (p*a+q)/(a+b)
dp: 2
step: Put $x={{a}}$ in ${{p}}x+{{q}}=A(x+{{b}})+B(x-{{a}})$.
step: ${{p*a+q}}={{a+b}}A$, so $A=$ **{{(p*a+q)/(a+b):2}}**
```

**In one breath:** One fraction for each factor. Find each constant by choosing the $x$ that makes the other terms vanish.

## Repeated and quadratic factors

*NCERT Table 7.2 · Examples 13, 16 · Exercise 7.5*

A factor that appears twice needs two fractions. A quadratic that will not factorise needs a linear top.

:::skeleton Worked example: a repeated factor (3 marks)
*Find $\displaystyle\int\dfrac{9}{(x-1)^2(x+2)}\,dx$.*

$9=A(x-1)(x+2)+B(x+2)+C(x-1)^2$ [½]

$x=1:$ $B=3$. $x=-2$: $C=1$. Coefficient of $x^2$: $A+C=0$, so $A=-1$ [1½]

$\boxed{\log\left|\dfrac{x+2}{x-1}\right|-\dfrac{3}{x-1}+C}$ [1]
:::

:::skeleton Worked example: a quadratic factor (3 marks)
*Find $\displaystyle\int\dfrac{5x}{(x-1)(x^2+4)}\,dx$.*

$5x=A(x^2+4)+(Bx+C)(x-1)$ [½]

$x=1:$ $A=1$. $x^2$: $B=-1$. Constant: $4A-C=0$, so $C=4$ [1½]

$\displaystyle\int\left(\dfrac{1}{x-1}-\dfrac{x}{x^2+4}+\dfrac{4}{x^2+4}\right)dx$ gives
$\boxed{\begin{aligned}&\log|x-1|-\tfrac12\log(x^2+4)\\&\quad+2\tan^{-1}\tfrac x2+C\end{aligned}}$ [1]
:::

:::tip The squared piece is not a log
$\displaystyle\int\dfrac{dx}{(x-1)^2}=-\dfrac{1}{x-1}+C$. Only the *first* power below gives a logarithm.
:::

```ng-fill
id: fill-partial-fractions
title: Which partial fractions?
cols: Denominator has | Write
row: $(x-a)(x-b)$ | [[$\dfrac{A}{x-a}+\dfrac{B}{x-b}$]]
row: $(x-a)^2(x-b)$ | [[$\dfrac{A}{x-a}+\dfrac{B}{(x-a)^2}+\dfrac{C}{x-b}$]]
row: $(x-a)(x^2+bx+c)$, quadratic not factorisable | [[$\dfrac{A}{x-a}+\dfrac{Bx+C}{x^2+bx+c}$]]
row: degree of numerator ≥ degree of denominator | [[divide first]]
```

**In one breath:** Twice means two fractions. A quadratic that will not split takes $Bx+C$ on top.

## Divide first, or change the letter

*NCERT Examples 12, 14, 15 · Exercise 7.5, Q 15–21*

Partial fractions need a *proper* [[rational function|rational-function]]: the top must have the lower [[degree]]. Otherwise divide first:

$$\frac{x^2+3}{x^2-1}=1+\frac{4}{x^2-1}$$

So the integral is $x+2\log\left|\dfrac{x-1}{x+1}\right|+C$.

**Only $x^2$ appears?** Write $x^2=y$ to find the constants, then put $x^2$ back *before* integrating.

:::skeleton Worked example: x² as one letter (3 marks)
*Find $\displaystyle\int\dfrac{x^2}{(x^2+4)(x^2+9)}\,dx$.*

With $x^2=y$: $\dfrac{y}{(y+4)(y+9)}=\dfrac{A}{y+4}+\dfrac{B}{y+9}$ [½]

$y=-4$: $A=-\dfrac45$. $y=-9$: $B=\dfrac95$ [1]

$I=-\dfrac45\displaystyle\int\dfrac{dx}{x^2+4}+\dfrac95\int\dfrac{dx}{x^2+9}$ [½]

$=\boxed{-\dfrac25\tan^{-1}\dfrac x2+\dfrac35\tan^{-1}\dfrac x3+C}$ [1]
:::

**A fraction in disguise?** Substitute, and it shows itself.

- $\displaystyle\int\dfrac{\cos x\,dx}{(1+\sin x)(2+\sin x)}$: put $\sin x=t$. Answer: $\log\left|\dfrac{1+\sin x}{2+\sin x}\right|+C$.
- $\displaystyle\int\dfrac{dx}{e^x+2}$: put $e^x=t$, so $dx=\dfrac{dt}{t}$. Answer: $\dfrac12\log\dfrac{e^x}{e^x+2}+C$.
- $\displaystyle\int\dfrac{dx}{x(x^5+1)}$: multiply top and bottom by $x^4$, put $x^5=t$. Answer: $\dfrac15\log\left|\dfrac{x^5}{x^5+1}\right|+C$.

:::tip x² = y is for the algebra only
Do not integrate in $y$. You have not changed $dx$.
:::

```ng-fill
id: fill-disguise
title: What is the first line?
cols: Integrand | First line
row: $\dfrac{x^3}{x^2-1}$ | [[divide: $x+\dfrac{x}{x^2-1}$]]
row: $\dfrac{1}{x(x^4+1)}$ | [[multiply by $x^3$, put $x^4=t$]]
row: $\dfrac{x^2+1}{(x^2+2)(x^2+5)}$ | [[put $x^2=y$ for the constants]]
row: $\dfrac{1}{e^x-1}$ | [[put $e^x=t$: $\dfrac{1}{t(t-1)}$]]
```

**In one breath:** Improper: divide. Disguised: substitute. Only $x^2$: call it $y$ until the constants are found.

## Undo the product rule

*NCERT 7.6 · Example 17 · Exercise 7.6*

The product rule says $(uv)'=u'v+uv'$. Integrate both sides, move one term across, and you *trade* one integral for another: **[[integration by parts|integration-by-parts]]**.

```ng-figure
id: ch07-parts
title: Integration by parts is a rectangle
svg:
<svg viewBox="0 0 334 196" role="img" aria-label="A rectangle u by v cut by a rising curve into two areas" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M50,170L50,147.5L53.2,146.9L56.4,146.2L59.7,145.4L62.9,144.6L66.1,143.7L69.3,142.7L72.5,141.7L75.8,140.6L79,139.5L82.2,138.3L85.4,137.1L88.6,135.9L91.9,134.6L95.1,133.3L98.3,131.9L101.5,130.5L104.7,129.1L108,127.6L111.2,126.1L114.4,124.5L117.6,122.9L120.8,121.3L124.1,119.6L127.3,117.9L130.5,116.2L133.7,114.4L136.9,112.6L140.2,110.8L143.4,108.9L146.6,107L149.8,105L153,103.1L156.3,101L159.5,99L162.7,96.9L165.9,94.8L169.1,92.6L172.4,90.5L175.6,88.2L178.8,86L182,83.7L185.2,81.4L188.5,79L191.7,76.7L194.9,74.2L198.1,71.8L201.3,69.3L204.6,66.8L207.8,64.2L211,61.7L214.2,59L217.4,56.4L220.7,53.7L223.9,51L227.1,48.2L230.3,45.5L233.5,42.7L236.8,39.8L240,36.9L243.2,34L243.2,170Z" class="uf" fill-opacity="0.16" stroke="none"/><path d="M50,34L50,147.5L53.2,146.9L56.4,146.2L59.7,145.4L62.9,144.6L66.1,143.7L69.3,142.7L72.5,141.7L75.8,140.6L79,139.5L82.2,138.3L85.4,137.1L88.6,135.9L91.9,134.6L95.1,133.3L98.3,131.9L101.5,130.5L104.7,129.1L108,127.6L111.2,126.1L114.4,124.5L117.6,122.9L120.8,121.3L124.1,119.6L127.3,117.9L130.5,116.2L133.7,114.4L136.9,112.6L140.2,110.8L143.4,108.9L146.6,107L149.8,105L153,103.1L156.3,101L159.5,99L162.7,96.9L165.9,94.8L169.1,92.6L172.4,90.5L175.6,88.2L178.8,86L182,83.7L185.2,81.4L188.5,79L191.7,76.7L194.9,74.2L198.1,71.8L201.3,69.3L204.6,66.8L207.8,64.2L211,61.7L214.2,59L217.4,56.4L220.7,53.7L223.9,51L227.1,48.2L230.3,45.5L233.5,42.7L236.8,39.8L240,36.9L243.2,34Z" fill="#E0B400" fill-opacity="0.4" stroke="none"/><path d="M50,184L50,14" stroke-opacity="0.6"/><path d="M36,170L300,170" stroke-opacity="0.6"/><path d="M50,34L243.2,34L243.2,170" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M50,147.5L53.2,146.9L56.4,146.2L59.7,145.4L62.9,144.6L66.1,143.7L69.3,142.7L72.5,141.7L75.8,140.6L79,139.5L82.2,138.3L85.4,137.1L88.6,135.9L91.9,134.6L95.1,133.3L98.3,131.9L101.5,130.5L104.7,129.1L108,127.6L111.2,126.1L114.4,124.5L117.6,122.9L120.8,121.3L124.1,119.6L127.3,117.9L130.5,116.2L133.7,114.4L136.9,112.6L140.2,110.8L143.4,108.9L146.6,107L149.8,105L153,103.1L156.3,101L159.5,99L162.7,96.9L165.9,94.8L169.1,92.6L172.4,90.5L175.6,88.2L178.8,86L182,83.7L185.2,81.4L188.5,79L191.7,76.7L194.9,74.2L198.1,71.8L201.3,69.3L204.6,66.8L207.8,64.2L211,61.7L214.2,59L217.4,56.4L220.7,53.7L223.9,51L227.1,48.2L230.3,45.5L233.5,42.7L236.8,39.8L240,36.9L243.2,34" class="u" stroke-width="2.4"/><circle cx="243.2" cy="34" r="4" fill="currentColor" stroke="none"/><text x="165" y="150" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">∫ u dv</text><text x="100.6" y="74" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">∫ v du</text><text x="243.2" y="188" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">v</text><text x="42" y="38" text-anchor="end" font-size="13" fill="currentColor" stroke="none">u</text><text x="251.2" y="38" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">corner (v, u)</text></svg>
caption: The two areas fill the rectangle, so ∫ u dv = uv − ∫ v du.
part: 176, 118 | The area you want | Strips standing up: height u, width dv.
part: 62, 106 | The area you trade it for | Strips lying down: length v, thickness du.
part: 226, 78 | The whole rectangle | Its area is u times v.
```

:::formula Integration by parts
$$\begin{aligned}\int u\,v\,dx&=u\int v\,dx\\ &\quad-\int\left[\frac{du}{dx}\int v\,dx\right]dx\end{aligned}$$
Choose the first function $u$ by **ILATE**: Inverse trig, Logarithmic, Algebraic, Trigonometric, Exponential.
:::

Choose $u$ so that differentiating it makes life *simpler*. In $x\cos3x$ take $x$: its derivative is 1. Take $\cos3x$ instead and the power of $x$ goes *up*.

:::skeleton Worked example: inverse function first (3 marks)
*Find $\displaystyle\int x^2\tan^{-1}x\,dx$.*

$u=\tan^{-1}x$, $v=x^2$: $I=\dfrac{x^3}{3}\tan^{-1}x-\dfrac13\displaystyle\int\dfrac{x^3}{1+x^2}\,dx$ [1]

$\dfrac{x^3}{1+x^2}=x-\dfrac{x}{1+x^2}$ [1]

$\boxed{\dfrac{x^3}{3}\tan^{-1}x-\dfrac{x^2}{6}+\dfrac16\log(1+x^2)+C}$ [1]
:::

```ng-mnemonic
id: ilate
title: Which function goes first?
trick: **I L A T E**
meaning: **I**nverse trig, **L**ogarithmic, **A**lgebraic, **T**rigonometric, **E**xponential: the one that comes earlier is the first function $u$.
meaning: $\int x\,e^x\,dx$: $x$ (A) before $e^x$ (E). $\int\log x\,dx$: take $\log x$ first and 1 as the second function.
prompt: In ∫ x² log x dx, which is the first function?
```

```ng-draw
id: draw-parts
title: Draw the rectangle that proves integration by parts
svg: ref: notes#ch07-parts
time: 3
```

```ng-steps
id: steps-by-parts
title: Integration by parts
step: Choose the first function $u$ by ILATE; the other is $v$.
step: Write $\int u\,v\,dx=u\int v\,dx-\int\left[\dfrac{du}{dx}\int v\,dx\right]dx$.
step: Integrate $v$ once; do not add a constant at this stage.
step: Simplify the new integral and integrate it; repeat by parts if needed.
step: Add $+C$ at the very end.
```

```ng-video
id: video-by-parts
title: Integration by parts comes from the product rule
youtube: https://www.youtube.com/watch?v=dh__n9FVKA0
channel: Khan Academy
note: Write the product rule on paper, integrate both sides and rearrange. You should arrive at the formula in the box above.
```

```ng-fill
id: fill-first-function
title: Which is u, and where does it lead?
cols: Integrand | First function and answer (+ C)
row: $x\sin x$ | [[$u=x$: $-x\cos x+\sin x$]]
row: $x\log x$ | [[$u=\log x$: $\dfrac{x^2}{2}\log x-\dfrac{x^2}{4}$]]
row: $x\,e^x$ | [[$u=x$: $e^x(x-1)$]]
row: $x\cos3x$ | [[$u=x$: $\dfrac{x\sin3x}{3}+\dfrac{\cos3x}{9}$]]
row: $x\sec^2x$ | [[$u=x$: $x\tan x-\log\lvert\sec x\rvert$]]
```

**In one breath:** First × integral of second, minus the integral of (derivative of first × integral of second). ILATE picks the first.

## Alone, twice, or back again

*NCERT Examples 18–21, 38 · Exercise 7.6*

**Alone.** $\log x$ is a product: $\log x\times1$. With $u=\log x$:

$$\begin{aligned}\int\log x\,dx&=x\log x-\int\frac1x\cdot x\,dx\\&=x\log x-x+C\end{aligned}$$

The same trick opens $\tan^{-1}x$ and $\sin^{-1}x$.

**Twice.** A square on $x$ needs two rounds: $\displaystyle\int x^2\cos x\,dx=x^2\sin x+2x\cos x-2\sin x+C$.

**Back again.** If the original integral returns, call it $I$ and solve for it.

:::skeleton Worked example: the integral that comes back (3 marks)
*Find $\displaystyle\int e^{2x}\cos x\,dx$.*

By parts, $u=e^{2x}$: $I=e^{2x}\sin x-2\displaystyle\int e^{2x}\sin x\,dx$ [1]

Again, $u=e^{2x}$: $\displaystyle\int e^{2x}\sin x\,dx=-e^{2x}\cos x+2I$ [1]

$I=e^{2x}\sin x+2e^{2x}\cos x-4I$, so $\boxed{I=\dfrac{e^{2x}}{5}(\sin x+2\cos x)+C}$ [1]
:::

:::tip Keep to the same kind
In the second round take the *same kind* of function first ($e^{2x}$ both times). Swap, and you only get $I=I$.
:::

:::tip Simplify an inverse function first
$\sin^{-1}\dfrac{2x}{1+x^2}$ is only $2\tan^{-1}x$ for $-1\le x\le1$ (Class 12 Ch 2).
:::

```ng-video
id: video-parts-returns
title: Integration by parts: ∫eˣcos(x)dx | AP Calculus BC | Khan Academy
youtube: https://www.youtube.com/watch?v=LJqNdG6Y2cM
channel: Khan Academy
note: Stop when the first integral appears again on the right. Finish it yourself, then find the integral of $e^x\sin x$ the same way.
```

```ng-fill
id: fill-parts-plan
title: How many rounds?
cols: Integrand | Plan
row: $\log x$ | [[one round, second function 1]]
row: $x^2e^x$ | [[two rounds: $e^x(x^2-2x+2)$]]
row: $x(\log x)^2$ | [[two rounds, the log first each time]]
row: $e^x\sin x$ | [[two rounds, then solve for $I$]]
row: $\sin^{-1}x$ | [[one round: $x\sin^{-1}x+\sqrt{1-x^2}$]]
```

**In one breath:** Lone function: multiply by 1. Power of $x$: one round for each power. If $I$ returns, solve for it.

## The e to the x pattern

*NCERT 7.6.1 · Example 22 · Exercise 7.6, Q 16–20*

Differentiate $e^xf(x)$ and you get $e^xf(x)+e^xf'(x).$ So whenever $e^x$ multiplies *a function plus its own derivative*, the answer is already in front of you.

:::formula The e to the x shortcut
$$\int e^x\left[f(x)+f'(x)\right]dx=e^xf(x)+C$$
:::

Write down which part is $f$ and which is $f'$: that is the method mark.

:::skeleton Worked example: split the fraction (2 marks)
*Find $\displaystyle\int\dfrac{(x+2)\,e^x}{(x+3)^2}\,dx$.*

$\dfrac{x+2}{(x+3)^2}=\dfrac{(x+3)-1}{(x+3)^2}=\dfrac{1}{x+3}-\dfrac{1}{(x+3)^2}$ [1]

Here $f(x)=\dfrac{1}{x+3}$ and $f'(x)=-\dfrac{1}{(x+3)^2}$, so the integral is $\boxed{\dfrac{e^x}{x+3}+C}$ [1]
:::

With trigonometry, first use a form such as $1+\cos x=2\cos^2\dfrac x2$. A $\sec^2$ and a $\tan$ appear, one the derivative of the other.

```ng-fill
id: fill-f-plus-fdash
title: Find f
cols: Integrand | $f$ and the answer (+ C)
row: $e^x(\sin x+\cos x)$ | [[$f=\sin x$: $e^x\sin x$]]
row: $e^x\left(\dfrac1x-\dfrac{1}{x^2}\right)$ | [[$f=\dfrac1x$: $\dfrac{e^x}{x}$]]
row: $e^x(\tan x+\log\sec x)$ | [[$f=\log\sec x$: $e^x\log\sec x$]]
row: $e^x\sec x(1+\tan x)$ | [[$f=\sec x$: $e^x\sec x$]]
row: $e^x(\sin x-\cos x)$ | [[$f=-\cos x$: $-e^x\cos x$]]
```

**In one breath:** $e^x$ times a sum: hunt for a function and its derivative. The answer is $e^x$ times the function.

## The root of a quadratic

*NCERT 7.6.2 · Exercise 7.7*

$y=\sqrt{a^2-x^2}$ is the top half of a circle. Stop at any $x$, and the area is a triangle plus a slice.

```ng-figure
id: ch07-circle
title: The area under a circle, from 0 to x
svg:
<svg viewBox="0 0 318 198" role="img" aria-label="Quarter circle. The area from 0 to x is a sector and a right triangle" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M56,176L240,176" stroke-opacity="0.6"/><path d="M70,190L70,12" stroke-opacity="0.6"/><path d="M70,26A150,150 0 0 1 220,176" class="u" stroke-width="2.4"/><path d="M70,176L70,26A150,150 0 0 1 162.3,57.8Z" fill="#E0B400" fill-opacity="0.4" stroke="none"/><path d="M70,176L162.3,57.8L162.3,176Z" class="uf" fill-opacity="0.16" stroke="none"/><path d="M70,176L162.3,57.8"/><path d="M162.3,57.8L162.3,176"/><circle cx="162.3" cy="57.8" r="4" fill="currentColor" stroke="none"/><path d="M70,142A34,34 0 0 1 90.9,149.2"/><text x="86" y="134" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">θ</text><text x="116.2" y="191" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">x</text><text x="236" y="128" text-anchor="start" font-size="13" fill="currentColor" stroke="none">√(a² − x²)</text><path d="M165.3,124L231,124" stroke-dasharray="4 4" stroke-opacity="0.7"/><text x="62" y="101" text-anchor="end" font-size="13" fill="currentColor" stroke="none">a</text><text x="220" y="191" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">a</text></svg>
caption: The two terms of the formula are two shapes.
part: 128, 146 | The triangle | Half base times height: ½ x √(a² − x²).
part: 100, 66 | The slice | Half a² times θ, and sin θ = x/a.
```

:::formula Integrals of the root of a quadratic
$$\begin{aligned}\int\sqrt{a^2-x^2}\,dx&=\frac x2\sqrt{a^2-x^2}\\&\quad+\frac{a^2}{2}\sin^{-1}\frac xa\end{aligned}$$

$$\begin{aligned}&\int\sqrt{x^2+a^2}\,dx\\&=\frac x2\sqrt{x^2+a^2}\\&\quad+\frac{a^2}{2}\log\left|x+\sqrt{x^2+a^2}\right|\end{aligned}$$

$$\begin{aligned}&\int\sqrt{x^2-a^2}\,dx\\&=\frac x2\sqrt{x^2-a^2}\\&\quad-\frac{a^2}{2}\log\left|x+\sqrt{x^2-a^2}\right|\end{aligned}$$

(each $+C$)
:::

One memory for all three: *half of $x$ times the same root, then half of $a^2$ times the matching special integral*.

:::skeleton Worked example: root of a quadratic (3 marks)
*Find $\displaystyle\int\sqrt{x^2+6x+13}\,dx$.*

$x^2+6x+13=(x+3)^2+2^2$ [1]

Use $\displaystyle\int\sqrt{X^2+a^2}\,dX$ with $X=x+3$, $a=2$ [1]

$\boxed{\begin{aligned}&\dfrac{x+3}{2}\sqrt{x^2+6x+13}\\&+2\log\left|x+3+\sqrt{x^2+6x+13}\right|+C\end{aligned}}$ [1]
:::

```ng-draw
id: draw-circle-area
title: Draw the area under a circle as a triangle and a slice
svg: ref: notes#ch07-circle
time: 4
```

```ng-numerical
id: num-quarter-circle
title: Check the formula on a quarter circle
question: Use the formula to evaluate $\displaystyle\int_0^{ {{a}} }\sqrt{ {{a^2:0}}-x^2}\,dx$.
var: a | 2 | 9 | 1
answer: pi*a^2/4
dp: 2
step: At $x={{a}}$ the root is 0 and $\sin^{-1}1=\dfrac\pi2$. At $x=0$ everything is 0.
step: Value $=\dfrac{ {{a^2:0}} }{2}\cdot\dfrac\pi2=$ **{{pi*a^2/4:2}}**, a quarter of the circle's area.
```

**In one breath:** Complete the square, then triangle plus slice: $\dfrac x2\times$ root, and $\dfrac{a^2}{2}\times$ the special integral.

## Ten seconds of looking

*NCERT Miscellaneous Exercise, Q 1–23*

Most marks are lost by starting with the wrong method. So spend ten seconds only *looking*.

```ng-steps
id: steps-which-method
title: The method ladder: stop at the first yes
step: **Can I simplify it first?** Expand a bracket, divide term by term, or use a trig identity. Many 2-markers finish here.
step: **Is a function sitting next to its own derivative?** Substitute: put that function equal to $t$.
step: **Is there a quadratic in the denominator (with or without a root) and nothing to substitute?** Complete the square and use one of the six special integrals. Linear numerator: write it as $A\times$(derivative of the quadratic) $+B$.
step: **Is it a fraction whose denominator factorises?** Partial fractions. Divide first if the top is not of lower degree.
step: **Is it a product of two different kinds of function, or a lone $\log x$ or $\tan^{-1}x$?** Integration by parts with ILATE. For $e^x$ times a sum, look for $f+f'$.
step: **Are there limits?** Look at them before anything else: $-a$ to $a$ (odd or even?), $0$ to $\dfrac\pi2$ or $0$ to $\pi$ (use a property), a modulus (split the range).
```

:::tip Some integrals have no answer on the list
$\displaystyle\int e^{-x^2}dx$ exists, but no combination of the functions you know has the derivative $e^{-x^2}$. It is the bell curve of statistics, so its areas are read from a table.
:::

```ng-fill
id: fill-spot-the-method
title: Spot the method before you integrate
cols: Integrand | Method
row: $\dfrac{2x}{1+x^2}$ | [[substitution: $t=1+x^2$]]
row: $\dfrac{1}{x^2+4x+8}$ | [[complete the square, then $\tan^{-1}$]]
row: $\dfrac{1}{x^2+4x+3}$ | [[it factorises: partial fractions]]
row: $x\cos x$ | [[by parts, $u=x$]]
row: $e^x(\tan x+\sec^2x)$ | [[$e^x[f+f']$ with $f=\tan x$]]
row: $\sin^2x$ | [[identity: $\dfrac{1-\cos2x}{2}$]]
row: $\dfrac{x^2+1}{x^2-1}$ | [[divide first, then partial fractions]]
row: $\int_{-1}^{1}x^3\cos x\,dx$ | [[odd function: 0]]
```

```ng-explain
id: explain-which-method
prompt: Without integrating, say in three lines how you decide between substitution, partial fractions and by parts.
lines: 3
answer: Substitution when a function sits beside its own derivative. Partial fractions when it is a fraction of polynomials whose denominator factorises. By parts when it is a product of two different kinds of function, or a lone log or inverse trig function.
```

**In one breath:** Simplify, substitute, special form, partial fractions, by parts. Then differentiate to check.

## From a family to a number

*NCERT 7.7, 7.8 · Example 25 · Exercise 7.8*

Fix the two ends and the integral becomes a number: the **[[definite integral|definite-integral]]** $\displaystyle\int_a^bf(x)\,dx$, with its [[limits|limits-of-integration]] $a$ and $b$. Now let the right-hand end move.

```ng-figure
id: ch07-area-function
title: The area function
svg:
<svg viewBox="0 0 326 184" role="img" aria-label="Area under a curve from a to x with one thin extra strip of width h" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M56,160L56,107.7L58.4,106L60.9,104.3L63.3,102.6L65.7,100.9L68.1,99.2L70.6,97.5L73,95.8L75.4,94.1L77.8,92.5L80.3,90.8L82.7,89.2L85.1,87.6L87.5,86L90,84.5L92.4,82.9L94.8,81.4L97.3,79.9L99.7,78.5L102.1,77L104.5,75.6L107,74.2L109.4,72.9L111.8,71.6L114.2,70.3L116.7,69.1L119.1,67.9L121.5,66.7L123.9,65.6L126.4,64.6L128.8,63.5L131.2,62.5L133.7,61.6L136.1,60.7L138.5,59.8L140.9,59L143.4,58.3L145.8,57.6L148.2,56.9L150.6,56.3L153.1,55.7L155.5,55.2L157.9,54.7L160.3,54.3L162.8,54L165.2,53.7L167.6,53.4L170.1,53.2L172.5,53L174.9,52.9L177.3,52.9L179.8,52.8L182.2,52.9L184.6,53L187,53.1L189.5,53.3L191.9,53.5L194.3,53.8L196.7,54.1L199.2,54.5L201.6,54.9L201.6,160Z" class="uf" fill-opacity="0.16" stroke="none"/><path d="M201.6,160L201.6,54.9L223.4,54.9L223.4,160Z" fill="#E0B400" fill-opacity="0.4" stroke="none"/><path d="M14,160L318,160" stroke-opacity="0.6"/><path d="M30,172L30,14" stroke-opacity="0.6"/><path d="M30,125.5L34.5,122.5L39,119.5L43.5,116.4L48,113.3L52.5,110.1L57,106.9L61.5,103.8L66.1,100.6L70.6,97.5L75.1,94.4L79.6,91.3L84.1,88.3L88.6,85.4L93.1,82.5L97.6,79.7L102.1,77L106.6,74.4L111.1,72L115.6,69.6L120.1,67.4L124.6,65.3L129.1,63.4L133.7,61.6L138.2,60L142.7,58.5L147.2,57.2L151.7,56L156.2,55.1L160.7,54.3L165.2,53.7L169.7,53.2L174.2,52.9L178.7,52.8L183.2,52.9L187.7,53.2L192.2,53.6L196.7,54.1L201.3,54.9L205.8,55.8L210.3,56.8L214.8,58L219.3,59.3L223.8,60.7L228.3,62.3L232.8,63.9L237.3,65.7L241.8,67.6L246.3,69.5L250.8,71.5L255.3,73.6L259.8,75.7L264.3,77.9L268.9,80.1L273.4,82.3L277.9,84.5L282.4,86.7L286.9,88.9L291.4,91L295.9,93.1L300.4,95.2" class="u" stroke-width="2.4"/><path d="M56,160L56,107.7"/><path d="M201.6,160L201.6,54.9"/><path d="M223.4,160L223.4,54.9"/><path d="M201.6,54.9L223.4,54.9"/><text x="56" y="176" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">a</text><text x="201.6" y="176" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">x</text><text x="227.4" y="176" text-anchor="start" font-size="13" fill="currentColor" stroke="none">x + h</text><text x="128.8" y="127.8" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">A(x)</text><text x="269.2" y="64.2" text-anchor="start" font-size="13" fill="currentColor" stroke="none">y = f(x)</text></svg>
caption: Move the edge a little, by h. The area grows by one thin strip.
part: 100, 146 | The area so far | A(x) runs from a up to x.
part: 212, 118 | The new strip | Its area is nearly f(x) times h.
```

The extra strip is about $f(x)\times h$. So the area grows at the rate $f(x)$: its derivative is $A'(x)=f(x)$. The [[area function|area-function]] is an antiderivative of the curve! This is the **[[fundamental theorem of calculus|fundamental-theorem-of-calculus]]**, and its useful half is

$$\int_a^bf(x)\,dx=F(b)-F(a)$$

The $C$ cancels, so there is no $+C$. For example

$$\begin{aligned}\int_1^3(x^2+2)\,dx&=\left[\frac{x^3}{3}+2x\right]_1^3\\&=15-\frac73=\frac{38}{3}\end{aligned}$$

<figure class="fig" id="ch07-trap">
<svg viewBox="0 0 330 180" role="img" aria-label="The curve 1 over x squared shoots up without limit at 0" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M165,25.2L134.3,25.2L134.3,25.2L131.8,43.7L129.2,58.3L126.7,70.2L124.1,79.8L121.5,87.9L119,94.6L116.4,100.3L113.9,105.1L111.3,109.3L108.8,112.9L106.2,116.1L103.6,118.8L101.1,121.3L98.5,123.5L96,125.4L93.4,127.1L90.8,128.7L88.3,130.1L85.7,131.3L83.2,132.5L80.6,133.5L78.1,134.5L75.5,135.4L72.9,136.2L70.4,136.9L70,150L165,150Z" class="uf" fill-opacity="0.16" stroke="none"/><path d="M134.3,25.2L131.8,43.7L129.2,58.3L126.7,70.2L124.1,79.8L121.5,87.9L119,94.6L116.4,100.3L113.9,105.1L111.3,109.3L108.8,112.9L106.2,116.1L103.6,118.8L101.1,121.3L98.5,123.5L96,125.4L93.4,127.1L90.8,128.7L88.3,130.1L85.7,131.3L83.2,132.5L80.6,133.5L78.1,134.5L75.5,135.4L72.9,136.2L70.4,136.9L67.8,137.6L65.3,138.2L62.7,138.8L60.1,139.3L57.6,139.8L55,140.3L52.5,140.7L49.9,141.1L47.4,141.5L44.8,141.9L42.2,142.2L39.7,142.5L37.1,142.8L34.6,143.1L32,143.4" class="u" stroke-width="2.4"/><path d="M165,25.2L195.7,25.2L195.7,25.2L198.2,43.7L200.8,58.3L203.3,70.2L205.9,79.8L208.5,87.9L211,94.6L213.6,100.3L216.1,105.1L218.7,109.3L221.2,112.9L223.8,116.1L226.4,118.8L228.9,121.3L231.5,123.5L234,125.4L236.6,127.1L239.2,128.7L241.7,130.1L244.3,131.3L246.8,132.5L249.4,133.5L251.9,134.5L254.5,135.4L257.1,136.2L259.6,136.9L260,150L165,150Z" class="uf" fill-opacity="0.16" stroke="none"/><path d="M195.7,25.2L198.2,43.7L200.8,58.3L203.3,70.2L205.9,79.8L208.5,87.9L211,94.6L213.6,100.3L216.1,105.1L218.7,109.3L221.2,112.9L223.8,116.1L226.4,118.8L228.9,121.3L231.5,123.5L234,125.4L236.6,127.1L239.2,128.7L241.7,130.1L244.3,131.3L246.8,132.5L249.4,133.5L251.9,134.5L254.5,135.4L257.1,136.2L259.6,136.9L262.2,137.6L264.7,138.2L267.3,138.8L269.9,139.3L272.4,139.8L275,140.3L277.5,140.7L280.1,141.1L282.6,141.5L285.2,141.9L287.8,142.2L290.3,142.5L292.9,142.8L295.4,143.1L298,143.4" class="u" stroke-width="2.4"/><path d="M14,150L316,150" stroke-opacity="0.6"/><path d="M165,160L165,12" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M70,150L70,137"/><path d="M260,150L260,137"/><text x="70" y="167" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">−1</text><text x="260" y="167" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">1</text><text x="165" y="174" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">0</text><text x="217.2" y="50" text-anchor="start" font-size="13" fill="currentColor" stroke="none">no top here</text></svg>
<figcaption>y = 1/x² between −1 and 1. The curve has a break at 0.</figcaption>
</figure>

:::tip Look for a break first
For $\dfrac{1}{x^2}$ the formula gives $\left[-\dfrac1x\right]_{-1}^{1}=-2$. A curve that is always *above* the axis cannot have a negative area. The theorem needs $f$ to be [[continuous|continuity]] on the whole of $[a,b]$, and here it is not.
:::

```ng-numerical
id: num-power-definite
title: A definite integral with fresh numbers
question: Evaluate $\displaystyle\int_0^{\,{{a}}\,}x^{\,{{n}}\,}\,dx$.
var: a | 1 | 4 | 1
var: n | 1 | 3 | 1
answer: a^(n+1)/(n+1)
dp: 2
step: $\displaystyle\int x^{\,{{n}}\,}dx=\dfrac{x^{\,{{n+1:0}}\,}}{\,{{n+1:0}}\,}$
step: Upper limit minus lower limit: $\dfrac{\,{{a}}^{\,{{n+1:0}}\,}}{\,{{n+1:0}}\,}-0=$ **{{a^(n+1)/(n+1):2}}**
```

**In one breath:** The area grows at the rate of the height. So find any antiderivative and take top value minus bottom value.

## New letter, new limits

*NCERT 7.9 · Examples 26, 27 · Exercise 7.9*

When $x$ goes, its limits must go too. Change them at once and you never come back to $x$.

<figure class="fig" id="ch07-limits">
<svg viewBox="0 0 320 276" role="img" aria-label="Two regions of different shape and equal area: one from x = 0 to 1, one from t = 1 to 2" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M26,226L26,226L27.2,223.5L28.5,221.1L29.7,218.6L30.9,216.1L32.2,213.6L33.4,211.1L34.6,208.6L35.9,206.1L37.1,203.6L38.3,201L39.6,198.4L40.8,195.8L42,193.2L43.3,190.5L44.5,187.9L45.7,185.2L47,182.4L48.2,179.6L49.4,176.8L50.7,174L51.9,171.1L53.1,168.2L54.4,165.2L55.6,162.2L56.8,159.2L58.1,156.1L59.3,153L60.5,149.8L61.8,146.5L63,143.3L64.2,139.9L65.5,136.5L66.7,133.1L67.9,129.6L69.2,126.1L70.4,122.4L71.6,118.8L72.9,115L74.1,111.3L75.3,107.4L76.6,103.5L77.8,99.5L79,95.5L80.3,91.4L81.5,87.2L82.7,83L84,78.7L85.2,74.4L86.4,69.9L87.7,65.5L88.9,60.9L90.1,56.3L91.4,51.6L92.6,46.8L93.8,42L95.1,37L96.3,32.1L97.5,27L98.8,21.9L100,16.7L100,226Z" class="uf" fill-opacity="0.16" stroke="none"/><path d="M16,226L118,226" stroke-opacity="0.6"/><path d="M26,236L26,12" stroke-opacity="0.6"/><path d="M26,226L27.2,223.5L28.5,221.1L29.7,218.6L30.9,216.1L32.2,213.6L33.4,211.1L34.6,208.6L35.9,206.1L37.1,203.6L38.3,201L39.6,198.4L40.8,195.8L42,193.2L43.3,190.5L44.5,187.9L45.7,185.2L47,182.4L48.2,179.6L49.4,176.8L50.7,174L51.9,171.1L53.1,168.2L54.4,165.2L55.6,162.2L56.8,159.2L58.1,156.1L59.3,153L60.5,149.8L61.8,146.5L63,143.3L64.2,139.9L65.5,136.5L66.7,133.1L67.9,129.6L69.2,126.1L70.4,122.4L71.6,118.8L72.9,115L74.1,111.3L75.3,107.4L76.6,103.5L77.8,99.5L79,95.5L80.3,91.4L81.5,87.2L82.7,83L84,78.7L85.2,74.4L86.4,69.9L87.7,65.5L88.9,60.9L90.1,56.3L91.4,51.6L92.6,46.8L93.8,42L95.1,37L96.3,32.1L97.5,27L98.8,21.9L100,16.7" class="u" stroke-width="2.4"/><path d="M100,226L100,16.7"/><text x="26" y="250" text-anchor="start" font-size="13" fill="currentColor" stroke="none">0</text><text x="100" y="250" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">1</text><text x="70" y="268" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">letter x</text><path d="M196,226L196,152L197.2,151.4L198.5,150.8L199.7,150.2L200.9,149.6L202.2,149L203.4,148.4L204.6,147.8L205.9,147.2L207.1,146.6L208.3,146.1L209.6,145.5L210.8,144.9L212,144.4L213.3,143.8L214.5,143.3L215.7,142.7L217,142.2L218.2,141.6L219.4,141.1L220.7,140.6L221.9,140L223.1,139.5L224.4,139L225.6,138.4L226.8,137.9L228.1,137.4L229.3,136.9L230.5,136.4L231.8,135.9L233,135.4L234.2,134.9L235.5,134.4L236.7,133.9L237.9,133.4L239.2,132.9L240.4,132.4L241.6,131.9L242.9,131.4L244.1,130.9L245.3,130.5L246.6,130L247.8,129.5L249,129L250.3,128.6L251.5,128.1L252.7,127.6L254,127.2L255.2,126.7L256.4,126.3L257.7,125.8L258.9,125.3L260.1,124.9L261.4,124.4L262.6,124L263.8,123.6L265.1,123.1L266.3,122.7L267.5,122.2L268.8,121.8L270,121.3L270,226Z" fill="#E0B400" fill-opacity="0.4" stroke="none"/><path d="M168,226L300,226" stroke-opacity="0.6"/><path d="M196,152L197.2,151.4L198.5,150.8L199.7,150.2L200.9,149.6L202.2,149L203.4,148.4L204.6,147.8L205.9,147.2L207.1,146.6L208.3,146.1L209.6,145.5L210.8,144.9L212,144.4L213.3,143.8L214.5,143.3L215.7,142.7L217,142.2L218.2,141.6L219.4,141.1L220.7,140.6L221.9,140L223.1,139.5L224.4,139L225.6,138.4L226.8,137.9L228.1,137.4L229.3,136.9L230.5,136.4L231.8,135.9L233,135.4L234.2,134.9L235.5,134.4L236.7,133.9L237.9,133.4L239.2,132.9L240.4,132.4L241.6,131.9L242.9,131.4L244.1,130.9L245.3,130.5L246.6,130L247.8,129.5L249,129L250.3,128.6L251.5,128.1L252.7,127.6L254,127.2L255.2,126.7L256.4,126.3L257.7,125.8L258.9,125.3L260.1,124.9L261.4,124.4L262.6,124L263.8,123.6L265.1,123.1L266.3,122.7L267.5,122.2L268.8,121.8L270,121.3" class="u" stroke-width="2.4"/><path d="M196,226L196,152"/><path d="M270,226L270,121.3"/><text x="196" y="250" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">1</text><text x="270" y="250" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">2</text><text x="233" y="268" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">letter t</text><text x="233" y="104" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">y = √t</text><text x="110" y="34" text-anchor="start" font-size="13" fill="currentColor" stroke="none">y = 2x√(x² + 1)</text><path d="M122,170L160,170" stroke="#E0B400" stroke-width="3"/><path d="M152,164L160,170L152,176" stroke="#E0B400" stroke-width="3"/><text x="141" y="158" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">t = x² + 1</text></svg>
<figcaption>Drawn to one scale. The substitution changes the shape of the region, not its area: 1.219 both times.</figcaption>
</figure>

Both integrals in the picture are $\dfrac23\left(2\sqrt2-1\right)$.

:::skeleton Worked example: change the limits (2 marks)
*Evaluate $\displaystyle\int_0^{\sqrt3}\dfrac{(\tan^{-1}x)^2}{1+x^2}\,dx$.*

Put $\tan^{-1}x=t$, $\dfrac{dx}{1+x^2}=dt$. $x=0\Rightarrow t=0;$ $x=\sqrt3\Rightarrow t=\dfrac\pi3$ [1]

$\displaystyle\int_0^{\pi/3}t^2\,dt=\left[\dfrac{t^3}{3}\right]_0^{\pi/3}=\boxed{\dfrac{\pi^3}{81}}$ [1]
:::

:::tip If the limits come out upside down
With $t=\cos x$ and $x$ from 0 to $\pi$, $t$ runs from 1 *down* to $-1$. Keep that order, or swap *and* change the sign: $\displaystyle\int_a^b=-\int_b^a$.
:::

```ng-video
id: video-definite-substitution
title: u-substitution: definite integrals | AP Calculus AB | Khan Academy
youtube: https://www.youtube.com/watch?v=paNqHnR3-aM
channel: Khan Academy
note: The video shows both ways: new limits, and going back to x. Do the worked example above both ways on paper and see which is shorter.
```

```ng-numerical
id: num-new-limits
title: Change the limits
question: Evaluate $\displaystyle\int_0^{ {{a}} }\dfrac{2x}{x^2+{{c}}}\,dx$.
var: a | 1 | 5 | 1
var: c | 1 | 6 | 1
answer: ln((a^2+c)/c)
dp: 3
step: Put $x^2+{{c}}=t$. The limits become ${{c}}$ and ${{a^2+c:0}}$.
step: $\displaystyle\int\dfrac{dt}{t}=\log\dfrac{ {{a^2+c:0}} }{ {{c}} }=$ **{{ln((a^2+c)/c):3}}**
```

**In one breath:** New variable, new limits, and no going back.

## Split where the sign changes

*NCERT 7.10, P2 · Examples 28, 41 · Exercise 7.10*

A modulus is two formulas in one. Find where the inside changes sign and split the range there.

<figure class="fig" id="ch07-modulus">
<svg viewBox="0 0 324 168" role="img" aria-label="Graph of the modulus of x squared minus 2x from minus 1 to 3. The middle part is folded up" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M24,112L24,28L26.1,31.7L28.1,35.3L30.2,38.9L32.3,42.4L34.3,45.9L36.4,49.3L38.5,52.6L40.5,55.9L42.6,59.1L44.7,62.2L46.7,65.3L48.8,68.3L50.9,71.3L52.9,74.2L55,77L57.1,79.8L59.1,82.5L61.2,85.1L63.3,87.7L65.3,90.2L67.4,92.7L69.5,95.1L71.5,97.4L73.6,99.7L75.7,101.9L77.7,104L79.8,106.1L81.9,108.1L83.9,110.1L86,112L86,112Z" class="uf" fill-opacity="0.16" stroke="none"/><path d="M86,112L86,112L90.1,108.4L94.3,105L98.4,101.9L102.5,99.1L106.7,96.4L110.8,94.1L114.9,92L119.1,90.1L123.2,88.5L127.3,87.1L131.5,86L135.6,85.1L139.7,84.5L143.9,84.1L148,84L152.1,84.1L156.3,84.5L160.4,85.1L164.5,86L168.7,87.1L172.8,88.5L176.9,90.1L181.1,92L185.2,94.1L189.3,96.4L193.5,99.1L197.6,101.9L201.7,105L205.9,108.4L210,112L210,112Z" fill="#E0B400" fill-opacity="0.4" stroke="none"/><path d="M210,112L210,112L212.1,110.1L214.1,108.1L216.2,106.1L218.3,104L220.3,101.9L222.4,99.7L224.5,97.4L226.5,95.1L228.6,92.7L230.7,90.2L232.7,87.7L234.8,85.1L236.9,82.5L238.9,79.8L241,77L243.1,74.2L245.1,71.3L247.2,68.3L249.3,65.3L251.3,62.2L253.4,59.1L255.5,55.9L257.5,52.6L259.6,49.3L261.7,45.9L263.7,42.4L265.8,38.9L267.9,35.3L269.9,31.7L272,28L272,112Z" class="uf" fill-opacity="0.16" stroke="none"/><path d="M12,112L318,112" stroke-opacity="0.6"/><path d="M86,150L86,10" stroke-opacity="0.6"/><path d="M86,112L90.1,115.6L94.3,119L98.4,122.1L102.5,124.9L106.7,127.6L110.8,129.9L114.9,132L119.1,133.9L123.2,135.5L127.3,136.9L131.5,138L135.6,138.9L139.7,139.5L143.9,139.9L148,140L152.1,139.9L156.3,139.5L160.4,138.9L164.5,138L168.7,136.9L172.8,135.5L176.9,133.9L181.1,132L185.2,129.9L189.3,127.6L193.5,124.9L197.6,122.1L201.7,119L205.9,115.6L210,112" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M19.7,20L21.9,24.1L24.1,28.1L26.3,32.1L28.5,36L30.7,39.8L32.9,43.5L35.1,47.2L37.4,50.8L39.6,54.3L41.8,57.8L44,61.2L46.2,64.5L48.4,67.8L50.6,70.9L52.8,74L55,77.1L57.3,80L59.5,82.9L61.7,85.7L63.9,88.5L66.1,91.1L68.3,93.7L70.5,96.3L72.7,98.7L74.9,101.1L77.2,103.4L79.4,105.7L81.6,107.9L83.8,110L86,112" class="u" stroke-width="2.4"/><path d="M210,112L212.2,110L214.4,107.9L216.6,105.7L218.8,103.4L221.1,101.1L223.3,98.7L225.5,96.3L227.7,93.7L229.9,91.1L232.1,88.5L234.3,85.7L236.5,82.9L238.7,80L241,77.1L243.2,74L245.4,70.9L247.6,67.8L249.8,64.5L252,61.2L254.2,57.8L256.4,54.3L258.6,50.8L260.9,47.2L263.1,43.5L265.3,39.8L267.5,36L269.7,32.1L271.9,28.1L274.1,24.1L276.3,20" class="u" stroke-width="2.4"/><path d="M86,112L90.1,108.4L94.3,105L98.4,101.9L102.5,99.1L106.7,96.4L110.8,94.1L114.9,92L119.1,90.1L123.2,88.5L127.3,87.1L131.5,86L135.6,85.1L139.7,84.5L143.9,84.1L148,84L152.1,84.1L156.3,84.5L160.4,85.1L164.5,86L168.7,87.1L172.8,88.5L176.9,90.1L181.1,92L185.2,94.1L189.3,96.4L193.5,99.1L197.6,101.9L201.7,105L205.9,108.4L210,112" stroke="#E0B400" stroke-width="3"/><path d="M24,112L24,28"/><path d="M272,112L272,28"/><text x="24" y="129" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">−1</text><text x="95" y="129" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">0</text><text x="214" y="129" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">2</text><text x="272" y="129" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">3</text><text x="148" y="158" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">folded up from here</text><text x="148" y="74" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">4/3</text><text x="44" y="100" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">4/3</text><text x="253" y="100" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">4/3</text></svg>
<figcaption>y = |x² − 2x| from −1 to 3. The gold arch was below the axis and is folded up.</figcaption>
</figure>

:::skeleton Worked example: integral of a modulus (3 marks)
*Evaluate $\displaystyle\int_{-1}^{3}|x^2-2x|\,dx$.*

$x^2-2x=x(x-2)$ is $\ge0$ on $[-1,0]$, $\le0$ on $[0,2]$ and $\ge0$ on $[2,3]$ [1]

With $F(x)=\dfrac{x^3}{3}-x^2$: $I=\big[F\big]_{-1}^{0}-\big[F\big]_0^2+\big[F\big]_2^3$ [1]

$=\dfrac43+\dfrac43+\dfrac43=\boxed{4}$ [1]
:::

Two moduli, as in $|x-1|+|x-3|$? Integrate each by itself: a straight-line modulus is only two triangles.

:::tip Every piece must be positive
Each piece is an area above the axis. A negative piece in your working means a sign was not changed.
:::

```ng-numerical
id: num-modulus
title: Two triangles
question: Evaluate $\displaystyle\int_0^{ {{b}} }\lvert x-{{a}}\rvert\,dx$.
var: a | 1 | 4 | 1
var: b | 5 | 9 | 1
answer: (a^2+(b-a)^2)/2
dp: 1
step: Split at $x={{a}}$: a triangle of side ${{a}}$ and a triangle of side ${{b-a:0}}$.
step: $\dfrac{ {{a^2:0}} }{2}+\dfrac{ {{(b-a)^2:0}} }{2}=$ **{{(a^2+(b-a)^2)/2:1}}**
```

**In one breath:** Zeros, signs, split, add. No piece may be negative.

## Fold the graph in half

*NCERT 7.10, P5–P7 · Examples 29, 31*

Before you integrate from $-a$ to $a$, find $f(-x)$.

```ng-figure
id: ch07-even-odd
title: Even and odd
svg:
<svg viewBox="0 0 334 180" role="img" aria-label="An even curve with equal areas on both sides and an odd curve with one area above and one below" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M84,84L84,68.7L86.2,68.7L88.3,68.5L90.5,68.3L92.6,68L94.8,67.6L96.9,67L99.1,66.5L101.2,65.8L103.4,65L105.5,64.1L107.7,63.2L109.8,62.1L112,61L114.1,59.7L116.3,58.4L118.5,57L120.6,55.4L122.8,53.8L124.9,52.1L127.1,50.4L129.2,48.5L131.4,46.5L133.5,44.4L135.7,42.3L137.8,40L140,37.7L142.1,35.3L144.3,32.7L146.4,30.1L148.6,27.4L148.6,84Z" class="uf" fill-opacity="0.16" stroke="none"/><path d="M84,84L84,68.7L81.8,68.7L79.7,68.5L77.5,68.3L75.4,68L73.2,67.6L71.1,67L68.9,66.5L66.8,65.8L64.6,65L62.5,64.1L60.3,63.2L58.2,62.1L56,61L53.9,59.7L51.7,58.4L49.5,57L47.4,55.4L45.2,53.8L43.1,52.1L40.9,50.4L38.8,48.5L36.6,46.5L34.5,44.4L32.3,42.3L30.2,40L28,37.7L25.9,35.3L23.7,32.7L21.6,30.1L19.4,27.4L19.4,84Z" class="uf" fill-opacity="0.16" stroke="none"/><path d="M10,84L158,84" stroke-opacity="0.6"/><path d="M84,150L84,12" stroke-opacity="0.6"/><path d="M17.5,25L19.7,27.8L21.9,30.6L24.1,33.3L26.4,35.9L28.6,38.3L30.8,40.7L33,43L35.2,45.2L37.4,47.3L39.7,49.3L41.9,51.2L44.1,53L46.3,54.7L48.5,56.3L50.8,57.8L53,59.2L55.2,60.5L57.4,61.7L59.6,62.8L61.8,63.8L64.1,64.8L66.3,65.6L68.5,66.3L70.7,67L72.9,67.5L75.1,67.9L77.3,68.3L79.6,68.5L81.8,68.7L84,68.7L86.2,68.7L88.4,68.5L90.7,68.3L92.9,67.9L95.1,67.5L97.3,67L99.5,66.3L101.7,65.6L103.9,64.8L106.2,63.8L108.4,62.8L110.6,61.7L112.8,60.5L115,59.2L117.2,57.8L119.5,56.3L121.7,54.7L123.9,53L126.1,51.2L128.3,49.3L130.6,47.3L132.8,45.2L135,43L137.2,40.7L139.4,38.3L141.6,35.9L143.9,33.3L146.1,30.6L148.3,27.8L150.5,25" class="u" stroke-width="2.4"/><text x="19.4" y="101" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">−a</text><text x="148.6" y="101" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">a</text><path d="M250,84L250,84L252.2,83.2L254.3,82.4L256.5,81.5L258.6,80.7L260.8,79.8L262.9,78.9L265.1,78L267.2,77L269.4,76L271.5,74.9L273.7,73.7L275.8,72.5L278,71.2L280.1,69.8L282.3,68.3L284.5,66.7L286.6,65.1L288.8,63.3L290.9,61.4L293.1,59.4L295.2,57.3L297.4,55L299.5,52.6L301.7,50L303.8,47.3L306,44.5L308.1,41.5L310.3,38.3L312.4,34.9L314.6,31.3L314.6,84Z" class="uf" fill-opacity="0.16" stroke="none"/><path d="M250,84L250,84L247.8,84.8L245.7,85.6L243.5,86.5L241.4,87.3L239.2,88.2L237.1,89.1L234.9,90L232.8,91L230.6,92L228.5,93.1L226.3,94.3L224.2,95.5L222,96.8L219.9,98.2L217.7,99.7L215.5,101.3L213.4,102.9L211.2,104.7L209.1,106.6L206.9,108.6L204.8,110.7L202.6,113L200.5,115.4L198.3,118L196.2,120.7L194,123.5L191.9,126.5L189.7,129.7L187.6,133.1L185.4,136.7L185.4,84Z" fill="#E0B400" fill-opacity="0.4" stroke="none"/><path d="M176,84L324,84" stroke-opacity="0.6"/><path d="M250,150L250,12" stroke-opacity="0.6"/><path d="M183.5,140L185.7,136.1L187.9,132.5L190.2,129.1L192.4,125.8L194.6,122.8L196.8,119.9L199,117.1L201.2,114.5L203.4,112.1L205.7,109.8L207.9,107.7L210.1,105.7L212.3,103.8L214.5,102L216.8,100.4L219,98.8L221.2,97.3L223.4,96L225.6,94.7L227.8,93.5L230.1,92.3L232.3,91.3L234.5,90.2L236.7,89.2L238.9,88.3L241.1,87.4L243.3,86.5L245.6,85.7L247.8,84.8L250,84L252.2,83.2L254.4,82.3L256.6,81.5L258.9,80.6L261.1,79.7L263.3,78.8L265.5,77.8L267.7,76.7L269.9,75.7L272.2,74.5L274.4,73.3L276.6,72L278.8,70.7L281,69.2L283.2,67.6L285.5,66L287.7,64.2L289.9,62.3L292.1,60.3L294.3,58.2L296.6,55.9L298.8,53.5L301,50.9L303.2,48.1L305.4,45.2L307.6,42.2L309.9,38.9L312.1,35.5L314.3,31.9L316.5,28" class="u" stroke-width="2.4"/><text x="185.4" y="76" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">−a</text><text x="314.6" y="101" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">a</text><text x="84" y="170" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">even: twice one side</text><text x="250" y="170" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">odd: cancels to 0</text></svg>
caption: Fold each graph along the y-axis. Left, the halves match. Right, one is the other upside down.
part: 58, 70 | Even function | f(−x) = f(x), so the two halves are equal.
part: 186, 104 | Odd function | f(−x) = −f(x), so the two halves cancel.
```

:::formula Properties for symmetric limits
If $f$ is [[even|even-function]]: $\displaystyle\int_{-a}^{a}f(x)\,dx=2\int_0^af(x)\,dx$

If $f$ is [[odd|odd-function]]: $\displaystyle\int_{-a}^{a}f(x)\,dx=0$

Folding at the middle of $[0,2a]$: $\displaystyle\int_0^{2a}f(x)\,dx=2\int_0^af(x)\,dx$ if $f(2a-x)=f(x)$, and $0$ if $f(2a-x)=-f(x)$
:::

A sum can be treated term by term. In $\displaystyle\int_{-2}^{2}(x^5-3x^2+x\cos x)\,dx$ the first and last terms are odd and vanish. What is left is $-2\displaystyle\int_0^23x^2\,dx=-16$.

```ng-fill
id: fill-fold
title: Fold it before you integrate
cols: Integral | Value and reason
row: $\int_{-\pi/2}^{\pi/2}\sin^7x\,dx$ | [[0: odd]]
row: $\int_{-1}^{1}\lvert x\rvert\,dx$ | [[1: even, $2\int_0^1x\,dx$]]
row: $\int_{-1}^{1}x^{17}\cos^4x\,dx$ | [[0: odd × even is odd]]
row: $\int_0^{\pi}\cos^5x\,dx$ | [[0: $f(\pi-x)=-f(x)$]]
row: $\int_{-\pi/4}^{\pi/4}\sec^2x\,dx$ | [[2: even]]
```

**In one breath:** Limits $-a$ to $a$: find $f(-x)$ first. Odd gives 0. Even gives twice one half.

## Turn the graph round

*NCERT 7.10, P3, P4 · Examples 30, 32, 33 · Exercise 7.10*

Look at a graph from behind the paper: left and right change places, the area does not. The mirror sends $x$ to $a+b-x$:

$$\int_a^bf(x)\,dx=\int_a^bf(a+b-x)\,dx$$

(Proof: put $t=a+b-x$. The limits swap, $dx=-dt$, and the two minus signs cancel.) Sometimes a curve and its mirror fit together like two pieces of a puzzle.

```ng-figure
id: ch07-king
title: A curve and its mirror fill a rectangle
svg:
<svg viewBox="0 0 324 176" role="img" aria-label="A curve and its mirror image about pi by 4. Curve and mirror together fill a rectangle of height 1" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M34,150L34,150L34.1,147.2L34.4,144.5L34.9,141.9L35.6,139.4L36.5,137.1L37.6,134.8L38.9,132.7L40.3,130.7L42,128.7L43.9,126.8L45.9,125L48.1,123.3L50.5,121.6L53.1,120L55.8,118.5L58.7,117L61.8,115.5L65,114.2L68.4,112.8L72,111.5L75.6,110.3L79.4,109L83.4,107.9L87.4,106.7L91.6,105.6L95.9,104.5L100.3,103.4L104.8,102.4L109.3,101.4L114,100.4L118.7,99.4L123.5,98.4L128.4,97.5L133.3,96.5L138.3,95.6L143.3,94.7L148.4,93.7L153.4,92.8L158.5,91.9L163.6,91L168.7,90.1L173.8,89.2L178.8,88.3L183.9,87.3L188.9,86.4L193.8,85.5L198.8,84.5L203.6,83.6L208.4,82.6L213.2,81.6L217.8,80.6L222.4,79.6L226.9,78.6L231.3,77.5L235.6,76.4L239.8,75.3L243.8,74.1L247.8,73L251.6,71.7L255.2,70.5L258.8,69.2L262.1,67.8L265.4,66.5L268.4,65L271.3,63.5L274.1,62L276.7,60.4L279.1,58.7L281.3,57L283.3,55.2L285.2,53.3L286.8,51.3L288.3,49.3L289.6,47.2L290.7,44.9L291.6,42.6L292.3,40.1L292.8,37.5L293.1,34.8L293.2,32L293.2,150Z" class="uf" fill-opacity="0.16" stroke="none"/><path d="M34,32L34,150L34.1,147.2L34.4,144.5L34.9,141.9L35.6,139.4L36.5,137.1L37.6,134.8L38.9,132.7L40.3,130.7L42,128.7L43.9,126.8L45.9,125L48.1,123.3L50.5,121.6L53.1,120L55.8,118.5L58.7,117L61.8,115.5L65,114.2L68.4,112.8L72,111.5L75.6,110.3L79.4,109L83.4,107.9L87.4,106.7L91.6,105.6L95.9,104.5L100.3,103.4L104.8,102.4L109.3,101.4L114,100.4L118.7,99.4L123.5,98.4L128.4,97.5L133.3,96.5L138.3,95.6L143.3,94.7L148.4,93.7L153.4,92.8L158.5,91.9L163.6,91L168.7,90.1L173.8,89.2L178.8,88.3L183.9,87.3L188.9,86.4L193.8,85.5L198.8,84.5L203.6,83.6L208.4,82.6L213.2,81.6L217.8,80.6L222.4,79.6L226.9,78.6L231.3,77.5L235.6,76.4L239.8,75.3L243.8,74.1L247.8,73L251.6,71.7L255.2,70.5L258.8,69.2L262.1,67.8L265.4,66.5L268.4,65L271.3,63.5L274.1,62L276.7,60.4L279.1,58.7L281.3,57L283.3,55.2L285.2,53.3L286.8,51.3L288.3,49.3L289.6,47.2L290.7,44.9L291.6,42.6L292.3,40.1L292.8,37.5L293.1,34.8L293.2,32Z" fill="#E0B400" fill-opacity="0.4" stroke="none"/><path d="M20,150L318,150" stroke-opacity="0.6"/><path d="M34,162L34,14" stroke-opacity="0.6"/><path d="M34,32L293.2,32L293.2,150" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M34,150L34.1,147.2L34.4,144.5L34.9,141.9L35.6,139.4L36.5,137.1L37.6,134.8L38.9,132.7L40.3,130.7L42,128.7L43.9,126.8L45.9,125L48.1,123.3L50.5,121.6L53.1,120L55.8,118.5L58.7,117L61.8,115.5L65,114.2L68.4,112.8L72,111.5L75.6,110.3L79.4,109L83.4,107.9L87.4,106.7L91.6,105.6L95.9,104.5L100.3,103.4L104.8,102.4L109.3,101.4L114,100.4L118.7,99.4L123.5,98.4L128.4,97.5L133.3,96.5L138.3,95.6L143.3,94.7L148.4,93.7L153.4,92.8L158.5,91.9L163.6,91L168.7,90.1L173.8,89.2L178.8,88.3L183.9,87.3L188.9,86.4L193.8,85.5L198.8,84.5L203.6,83.6L208.4,82.6L213.2,81.6L217.8,80.6L222.4,79.6L226.9,78.6L231.3,77.5L235.6,76.4L239.8,75.3L243.8,74.1L247.8,73L251.6,71.7L255.2,70.5L258.8,69.2L262.1,67.8L265.4,66.5L268.4,65L271.3,63.5L274.1,62L276.7,60.4L279.1,58.7L281.3,57L283.3,55.2L285.2,53.3L286.8,51.3L288.3,49.3L289.6,47.2L290.7,44.9L291.6,42.6L292.3,40.1L292.8,37.5L293.1,34.8L293.2,32" class="u" stroke-width="2.4"/><path d="M34,32L34.1,34.8L34.4,37.5L34.9,40.1L35.6,42.6L36.5,44.9L37.6,47.2L38.9,49.3L40.3,51.3L42,53.3L43.9,55.2L45.9,57L48.1,58.7L50.5,60.4L53.1,62L55.8,63.5L58.7,65L61.8,66.5L65,67.8L68.4,69.2L72,70.5L75.6,71.7L79.4,73L83.4,74.1L87.4,75.3L91.6,76.4L95.9,77.5L100.3,78.6L104.8,79.6L109.3,80.6L114,81.6L118.7,82.6L123.5,83.6L128.4,84.5L133.3,85.5L138.3,86.4L143.3,87.3L148.4,88.3L153.4,89.2L158.5,90.1L163.6,91L168.7,91.9L173.8,92.8L178.8,93.7L183.9,94.7L188.9,95.6L193.8,96.5L198.8,97.5L203.6,98.4L208.4,99.4L213.2,100.4L217.8,101.4L222.4,102.4L226.9,103.4L231.3,104.5L235.6,105.6L239.8,106.7L243.8,107.9L247.8,109L251.6,110.3L255.2,111.5L258.8,112.8L262.1,114.2L265.4,115.5L268.4,117L271.3,118.5L274.1,120L276.7,121.6L279.1,123.3L281.3,125L283.3,126.8L285.2,128.7L286.8,130.7L288.3,132.7L289.6,134.8L290.7,137.1L291.6,139.4L292.3,141.9L292.8,144.5L293.1,147.2L293.2,150" stroke-dasharray="6 4" stroke-width="2"/><path d="M163.6,150L163.6,32" stroke-dasharray="4 4" stroke-opacity="0.7"/><text x="34" y="168" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">0</text><text x="293.2" y="168" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">π/2</text><text x="163.6" y="168" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">π/4</text><text x="26" y="36" text-anchor="end" font-size="13" fill="currentColor" stroke="none">1</text><text x="190.8" y="131.1" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">I</text><text x="136.3" y="58" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">I again</text></svg>
caption: f(x) = √sin x / (√sin x + √cos x), solid, and its mirror, dashed.
part: 246, 116 | The integral I | The area under the curve.
part: 72, 60 | The same area again | The mirror has the area I too, and f + mirror = 1.
```

The rectangle is $\dfrac\pi2$ wide and 1 high, so $2I=\dfrac\pi2$ and $I=\dfrac\pi4$.

:::skeleton Worked example: get rid of the x (5 marks)
*Evaluate $\displaystyle\int_0^\pi x\sin^3x\,dx$.*

Let $I=\displaystyle\int_0^\pi x\sin^3x\,dx$ … (1). Using $\displaystyle\int_0^af(x)\,dx=\int_0^af(a-x)\,dx$: [½]

$I=\displaystyle\int_0^\pi(\pi-x)\sin^3x\,dx$ … (2) [1]

Adding: $2I=\pi\displaystyle\int_0^\pi\sin^3x\,dx=\pi\int_0^\pi(1-\cos^2x)\sin x\,dx$ [1½]

Put $\cos x=t$; limits 1 and $-1$: $2I=\pi\displaystyle\int_{-1}^{1}(1-t^2)\,dt=\dfrac{4\pi}{3}$ [1½]

$\boxed{I=\dfrac{2\pi}{3}}$ [½]
:::

:::tip When to think of the mirror
Limits $0$ to $\dfrac\pi2$ with $\sin$ and $\cos$ changing places; a loose $x$ beside a trigonometric function with limits $0$ to $\pi$; or a form like $\dfrac{f(x)}{f(x)+f(a+b-x)}$.
:::

```ng-mnemonic
id: king-property
title: The property that solves most 5-markers
trick: The **king** property: replace $x$ by **(upper + lower − x)**
meaning: $\int_a^bf(x)\,dx=\int_a^bf(a+b-x)\,dx$; with lower limit 0, replace $x$ by $a-x$.
meaning: Then **add** the two forms: $2I$ is usually an easy integral.
prompt: What do you replace x by in the property for ∫ from a to b?
```

```ng-draw
id: draw-king
title: Draw a curve and its mirror filling the rectangle
svg: ref: notes#ch07-king
time: 4
```

```ng-derive
id: derive-king-property
title: Use the property
prompt: Evaluate $\displaystyle\int_0^{\pi/2}\dfrac{\sin x}{\sin x+\cos x}\,dx$.
time: 4
check: Let $I$ be the integral; replace $x$ by $\dfrac\pi2-x$: $I=\displaystyle\int_0^{\pi/2}\dfrac{\cos x}{\cos x+\sin x}\,dx$ | 1
check: Add: $2I=\displaystyle\int_0^{\pi/2}1\,dx=\dfrac\pi2$ | 1.5
check: $I=\dfrac\pi4$ | 0.5
```

```ng-derive
id: derive-log-one-plus-tan
title: A property question with a log
prompt: Evaluate $\displaystyle\int_0^{\pi/4}\log(1+\tan x)\,dx$.
time: 6
check: Let $I$ be the integral; replace $x$ by $\dfrac\pi4-x$ | 1
check: $\tan\left(\dfrac\pi4-x\right)=\dfrac{1-\tan x}{1+\tan x}$, so $1+\tan\left(\dfrac\pi4-x\right)=\dfrac{2}{1+\tan x}$ | 1.5
check: $I=\displaystyle\int_0^{\pi/4}\log2\,dx-I$, so $2I=\dfrac\pi4\log2$ | 1.5
check: $I=\dfrac\pi8\log2$ | 1
```

```ng-graph
id: graph-mirror
title: Any power, always half
x: x | 0 | 1
y: height y | 0 | 1
curve: f(x) | x^n/(x^n+(1-x)^n)
curve: its mirror, f(1 − x) | (1-x)^n/(x^n+(1-x)^n)
slider: n | $n$ | 0.5 | 8 | 0.5 | 3
note: $f(x)=\dfrac{x^n}{x^n+(1-x)^n}$. Change $n$: the curve bends, but curve + mirror is always 1. So $\int_0^1f(x)\,dx=\dfrac12$ for every $n$.
```

```ng-fill
id: fill-which-property
title: No long integration needed
cols: Integral | Property and value
row: $\int_0^{\pi/2}\log\tan x\,dx$ | [[$x\to\frac\pi2-x$ gives $I=-I$: 0]]
row: $\int_2^8\dfrac{\sqrt{10-x}}{\sqrt x+\sqrt{10-x}}\,dx$ | [[$x\to10-x$, add: $2I=6$, so $I=3$]]
row: $\int_0^1x(1-x)^5\,dx$ | [[$x\to1-x$: $\int_0^1(x^5-x^6)\,dx=\dfrac{1}{42}$]]
row: $\int_{\pi/6}^{\pi/3}\dfrac{dx}{1+\cot x}$ | [[$x\to\frac\pi2-x$, add: $2I=\frac\pi6$, $I=\frac{\pi}{12}$]]
```

**In one breath:** Name it $I$, replace $x$ by $a+b-x$, add the two forms, halve.

## When it still looks impossible

*NCERT Examples 34, 39, 42 · Miscellaneous, Q 24–30*

**Divide by cos²x.** With only squares of sine and cosine below, the top becomes $\sec^2x$, which is $dt$ for $t=\tan x$.

:::skeleton Worked example: divide by cos²x (3 marks)
*Evaluate $\displaystyle\int_0^{\pi/2}\dfrac{dx}{4\cos^2x+9\sin^2x}$.*

$I=\displaystyle\int_0^{\pi/2}\dfrac{\sec^2x\,dx}{4+9\tan^2x}$; put $\tan x=t$ [1]

$I=\displaystyle\int_0^\infty\dfrac{dt}{4+9t^2}=\dfrac16\left[\tan^{-1}\dfrac{3t}{2}\right]_0^\infty$ [1]

$=\dfrac16\cdot\dfrac\pi2=\boxed{\dfrac{\pi}{12}}$ [1]
:::

If the limits are $0$ to $\pi$, fold to $0$ to $\dfrac\pi2$ first. $\tan x$ breaks at $\dfrac\pi2$, and you may not substitute across a break.

**Divide by x².** For $\dfrac{x^2+1}{x^4+1}$ divide top and bottom by $x^2$. The top, $1+\dfrac{1}{x^2}$, is the derivative of $x-\dfrac1x$, and the bottom is $\left(x-\dfrac1x\right)^2+2$. The answer is $\dfrac{1}{\sqrt2}\tan^{-1}\dfrac{x^2-1}{\sqrt2\,x}+C$.

**Use the property twice.** $\displaystyle\int_0^{\pi/2}\log\sin x\,dx$ has no antiderivative on your list. Turn it round, add, fold, and it solves itself: the value is $-\dfrac\pi2\log2$. It is worked in full on this chapter's Sheets page.

```ng-explain
id: explain-tan-break
prompt: In two lines, explain why $\displaystyle\int_0^\pi\sec^2x\,dx$ is not $\tan\pi-\tan0=0$.
lines: 2
answer: sec²x is always positive, so an area of 0 is impossible. The function has a break at x = π/2, inside the interval, so the fundamental theorem cannot be used.
```

**In one breath:** Divide by $\cos^2x$, divide by $x^2$, or turn it round twice. And always look for a break between the limits.

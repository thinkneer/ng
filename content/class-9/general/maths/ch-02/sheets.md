## Derivation sheet: The line through two points

*About 8 lines · 4 minutes · the method behind every "find a and b" question.*

**To prove:** if $y=ax+b$ passes through $(x_1,\,y_1)$ and $(x_2,\,y_2)$ with $x_1\neq x_2$, then
$$a=\dfrac{y_2-y_1}{x_2-x_1},\qquad b=y_1-a\,x_1$$

<figure class="fig">
<svg viewBox="0 0 300 190" role="img" aria-label="A rising line through P and Q; a right-angled step from P across to the point below Q, then up to Q" fill="none" stroke="currentColor" stroke-width="1.5">
<path d="M20,160 H290 M50,180 V10" stroke-width="1"/>
<path d="M40,150 L270,35" class="u" stroke-width="2"/>
<path d="M100,120 H220 V60" stroke-dasharray="5 4"/>
<path d="M208,120 V108 H220" stroke-width="1"/>
<path d="M220,120 V60" stroke="#E0B400" stroke-width="2.5"/>
<g fill="currentColor" stroke="none"><circle cx="100" cy="120" r="3.5"/><circle cx="220" cy="60" r="3.5"/><circle cx="50" cy="145" r="3.5"/></g>
<g fill="currentColor" stroke="none" font-size="11">
<text x="96" y="110" text-anchor="end">P(x₁, y₁)</text><text x="214" y="52" text-anchor="end">Q(x₂, y₂)</text>
<text x="160" y="136" text-anchor="middle">x₂ − x₁</text><text x="228" y="94">y₂ − y₁</text>
<text x="58" y="160">(0, b)</text><text x="286" y="176" text-anchor="end">x</text><text x="56" y="20">y</text>
</g>
</svg>
<figcaption>Going from P to Q, x changes by x₂ − x₁ and y by y₂ − y₁. The slope is their ratio.</figcaption>
</figure>

1. **Both points satisfy the equation:**
$$y_1=ax_1+b$$
$$y_2=ax_2+b$$
2. **Subtract** the first from the second; $b$ cancels:
$$y_2-y_1=a(x_2-x_1)$$
3. **Divide** by $x_2-x_1$, which is not zero:
$$\boxed{a=\dfrac{y_2-y_1}{x_2-x_1}}$$
4. **Substitute** $a$ in the first equation:
$$\boxed{b=y_1-a\,x_1}$$
5. **Meaning:** $a$ is the rise for each 1 across (the step, the rate); $b$ is the value at $x=0$ (the fixed start).

**Marks examiners look for:** both equations written; subtraction shown with $b$ cancelling; the condition $x_1\neq x_2$; $b$ found by substituting; the final rule $y=ax+b$ written with numbers when numbers are given.

## Famous problem: Diophantus' age

A riddle in the Greek Anthology (put together around 500 CE) is said to be carved on the tomb of Diophantus of Alexandria, the "father of algebra" (about 250 CE). In our words: *his boyhood lasted one-sixth of his life; his beard grew after one-twelfth more; after one-seventh more he married; five years later a son was born; the son lived to half his father's age; and Diophantus died four years after his son.* **How long did Diophantus live?**

**Try it on paper first:** call his age $x$ and write every stage of his life in terms of $x$. Which whole numbers can $x$ be, if $\tfrac{x}{6}$, $\tfrac{x}{12}$ and $\tfrac{x}{7}$ are all whole years?

<details><summary>Our worked solution</summary>

**One equation.** The stages add up to his whole life:
$$\dfrac{x}{6}+\dfrac{x}{12}+\dfrac{x}{7}+5+\dfrac{x}{2}+4=x$$

**Clear the fractions.** The LCM of 6, 12, 7 and 2 is 84. Multiply every term by 84:
$$14x+7x+12x+420+42x+336=84x$$
$$75x+756=84x$$
$$9x=756$$
$$\boxed{x=84\text{ years}}$$

**Check:** boyhood 14, beard at 21, married at 33, son born at 38, son lived 42 years (died when Diophantus was 80), Diophantus died at 84 ✓.

**The shortcut:** $x$ must be a multiple of 6, 12 and 7, so a multiple of 84; an age of 168 is impossible, so 84 is the only sensible answer even before solving.

**What it teaches:** one unknown, one balance, many fractions: a linear equation hides inside a story. Nobody knows if the riddle tells his real age.
</details>

## Famous problem: When do Celsius and Fahrenheit agree?

Celsius and Fahrenheit scales disagree almost everywhere: 0 °C is 32 °F, 100 °C is 212 °F, and a healthy 37 °C is 98.6 °F. **Is there one temperature where both thermometers show the same number?**

**Try it on paper first:** the rule is $F=1.8C+32$. Make a table for $C=40,\,0,\,-20,\,-40$. Is $F-C$ shrinking?

<details><summary>Our worked solution</summary>

**Table.** $C=40$: $F=104$ (gap 64). $C=0$: $F=32$ (gap 32). $C=-20$: $F=-4$ (gap 16). The gap halves every 20 °C going down, and is $0.8C+32$ in general.

**Equation.** Same number means $F=C$:
$$C=1.8C+32$$
$$-0.8C=32$$
$$\boxed{C=-40}$$

So $-40$ °C is exactly $-40$ °F.

**On a graph:** draw $F=1.8C+32$ and the line $F=C$. They have different slopes (1.8 and 1), so they are not parallel and must cross, once, at $(-40,\,-40)$. Two lines with equal slopes would never meet: that is why parallel lines matter.

**Going further:** Kelvin is Celsius moved by 273: $K=C+273$. Same slope 1, so the Kelvin and Celsius lines are parallel and the two scales never show the same number.
</details>

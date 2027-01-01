# Ch 12 · Limits and Derivatives — must know

## Most-repeated board questions

School year: stars are estimates of what school papers ask. ★★★ most years · ★★ often · ★ sometimes. Marks in square brackets.

1. ★★★ Limit of the form 0/0: factorise and cancel. [1–2]
2. ★★★ Derivative from first principle. [3–5]
3. ★★★ Product and quotient rule with sin, cos, tan. [2–3]
4. ★★★ Limits with sin ax and tan bx. [1–3]
5. ★★ Function in pieces: does the limit exist, find k. [3]
6. ★★ Prove the sine limit. [5]
7. ★★ Slope of a tangent, speed at a moment. [1–3]
8. ★ Limits with e and ln. [1–2]

## Must-know lines and definitions

- **Limit of f at a:** the number f(x) heads for as x comes near a.
- **Left-hand limit:** x comes near a through smaller numbers.
- **Right-hand limit:** x comes near a through larger numbers.
- **Limit exists:** left and right limits are the same number.
- **Limit and value:** f(a) may differ from the limit, or be missing.
- **Form 0/0:** not an answer; rewrite, cancel, put in again.
- **Number over 0:** no limit.
- **Sandwich theorem:** both walls tend to l, so the middle does too.
- **Basic inequality:** sin x < x < tan x for 0 < x < π/2.
- **Derivative at a:** limit of [f(a + h) − f(a)]/h as h → 0.
- **First principle:** finding f′(x) directly from this definition.
- **Geometric meaning of f′(a):** slope of the tangent at x = a.
- **Physical meaning of f′(a):** rate of change at that moment.
- **Derivative of a constant:** 0.
- **Sign of the derivative:** plus rises, minus falls, zero is flat.

## Key formulas

:::formula Limit of a power quotient
$$\lim_{x\to a}\frac{x^n-a^n}{x-a}=n\,a^{n-1}$$
:::

:::formula Sine and tangent limits
$$\lim_{x\to0}\frac{\sin x}x=\lim_{x\to0}\frac{\tan x}x=1$$
radians; same angle above and below
:::

:::formula Cosine limits
$$\lim_{x\to0}\frac{1-\cos x}x=0$$
$$\lim_{x\to0}\frac{1-\cos x}{x^2}=\frac12$$
:::

:::formula Exponential and logarithm limits
$$\lim_{x\to0}\frac{e^x-1}x=1$$
$$\lim_{x\to0}\frac{\ln(1+x)}x=1$$
:::

:::formula First principle of the derivative
$$f'(x)=\lim_{h\to0}\frac{f(x+h)-f(x)}h$$
:::

:::formula Power rule
$$(x^n)'=n\,x^{n-1}$$
roots and fractions: write them as powers first
:::

:::formula Product rule
$$(uv)'=u'v+uv'$$
:::

:::formula Quotient rule
$$\left(\frac uv\right)'=\frac{u'v-uv'}{v^2}$$
minus stands before ${u\,v'}$
:::

:::formula Derivatives of sin, cos, tan
$$\begin{aligned}(\sin x)'&=\cos x\\(\cos x)'&=-\sin x\\(\tan x)'&=\sec^2x\end{aligned}$$
:::

:::formula Derivatives of cot, sec, cosec
$$\begin{aligned}(\cot x)'&=-\text{cosec}^2x\\(\sec x)'&=\sec x\tan x\\(\text{cosec}\,x)'&=-\text{cosec}\,x\cot x\end{aligned}$$
:::

## Answer skeletons

:::skeleton Limit of the form 0/0 (2 marks)
Say that it is 0/0, factorise [1] → cancel, put in, value [1]
:::

:::skeleton First principle (3 marks)
Definition with the function put in [1] → simplify until h cancels [1] → limit and result [1]
:::

:::skeleton Find k so that a limit exists (3 marks)
Left limit with its rule [1] → right limit with its rule [1] → equation and k [1]
:::

:::skeleton Prove the sine limit (5 marks)
Labelled unit circle [1] → three areas [1] → double inequality [1] → negative x [1] → sandwich theorem [1]
:::

:::skeleton Quotient rule (3 marks)
u, v, u′, v′ [1] → put into the rule [1] → simplify [1]
:::

## Quick 1-mark facts (MCQ, A–R)

- Limit of |x|/x at 0: does not exist (−1 and 1).
- Limit of [x] at a whole number: does not exist.
- Limit of sin ax / sin bx at 0: a/b.
- Limit of (1 − cos x)/x at 0: 0.
- Derivative of √x: 1/(2√x).
- Derivative of 1/x: −1/x².
- Derivative of sin 2x: 2 cos 2x.
- Trig derivatives with a minus: cos, cot, cosec.
- Speed from s(t): the derivative of s at that moment.

## Mark-losing traps

:::tip Dropping the word lim
Write lim in every line until the number is put in.
:::

:::tip Product of derivatives
The derivative of a product is not the product of the derivatives.
:::

:::tip Order in the quotient rule
Derivative of the upper part first. Bracket the part after the minus.
:::

:::tip Degrees in a limit
The sine limit is 1 only in radians.
:::

:::tip Angles that do not match
sin 3x over x tends to 3, not to 1.
:::

:::tip Value in place of limit
For a function in pieces use the rules beside the point, not the value at it.
:::

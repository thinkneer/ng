# Ch 7 · Binomial Theorem — must know

## Most-repeated board questions

School year: stars are estimates of what school papers ask. ★★★ most years · ★★ often · ★ sometimes. Marks in square brackets.

1. ★★★ Expand a power such as (2x − 3y)⁵ or (x + 2/x)⁴. [2–3]
2. ★★★ Show a divisibility or a remainder, such as 6ⁿ − 5n by 25. [3–5]
3. ★★ (a + b)ⁿ plus or minus (a − b)ⁿ, then a value with roots. [3–5]
4. ★★ Work out a power such as 98⁵ or 102⁴. [2–3]
5. ★★ Which is larger, or an approximation with three terms. [2–3]
6. ★ Sum of a row by putting in a number for x. [1–2]
7. ★ Prove the theorem. [5]

## Must-know lines and definitions

- **Binomial expression:** an expression with two terms.
- **Rule for multiplying out:** one letter from each bracket, in every possible way.
- **Meaning of ⁿCᵣ here:** ways to choose the r brackets that give b.
- **Number of terms:** one more than the power, n + 1.
- **Powers in every term:** a falls, b rises, their sum is n.
- **Pascal's triangle:** two neighbours add up to the number below.
- **Signs of (a − b)ⁿ:** alternate, starting with plus.
- **Sum of the coefficients:** put 1 for every letter.
- **Even and odd places:** equal sums, 2ⁿ⁻¹ each.
- **Remainder method:** write the base as a multiple plus 1.
- **Factor of aⁿ − bⁿ:** a − b, for every natural number n.
- **Test of an expansion:** put x = 1 on both sides.

## Key formulas

:::formula Binomial theorem
$$(a+b)^n=\sum_{r=0}^{n}{}^{n}C_{r}\,a^{n-r}b^{r}$$
${n}$ a natural number
:::

:::formula Power of one plus x
$$1+nx+\frac{n(n-1)}2x^2+\cdots+x^n$$
the bare numbers of row ${n}$
:::

:::formula Power of a difference
$$(a-b)^n=\sum_{r=0}^{n}(-1)^r\,{}^{n}C_{r}\,a^{n-r}b^{r}$$
odd powers of b are negative
:::

:::formula Sum of a row
$${}^{n}C_{0}+{}^{n}C_{1}+\cdots+{}^{n}C_{n}=2^n$$
put ${x=1}$
:::

:::formula Alternating sum of a row
$${}^{n}C_{0}-{}^{n}C_{1}+\cdots+(-1)^n\,{}^{n}C_{n}=0$$
put ${x=-1}$
:::

:::formula Bernoulli's inequality
$$(1+x)^n\ge1+nx$$
for ${x>0}{,}$ because all other terms are positive
:::

## Answer skeletons

:::skeleton Expand (2–3 marks)
Theorem with brackets round each part [1] → powers and numbers worked out [1] → signs and final line [1]
:::

:::skeleton Remainder (3 marks)
Base = multiple + 1, expand [1] → take out the common factor [1] → “k is a whole number”, sentence with the remainder [1]
:::

:::skeleton Plus and minus together (3 marks)
Say which powers cancel [1] → short formula [1] → put in the roots, value [1]
:::

:::skeleton Which is larger (2 marks)
Split as 1 + x, all terms positive [1] → first two terms and comparison [1]
:::

## Quick 1-mark facts (MCQ, A–R)

- Terms in (a + b)¹⁰: 11.
- Row for power 5: 1, 5, 10, 10, 5, 1.
- Row for power 6: 1, 6, 15, 20, 15, 6, 1.
- Coefficient of x² in (1 + x)ⁿ: n(n − 1) ÷ 2.
- Sum of coefficients of (3x − 2y)⁷: 1.
- Constant term of (x + 1/x)⁴: 6.
- Last term of (1 − 2x)⁵: −32x⁵.
- Value of ∑ 2ʳ·ⁿCᵣ: 3ⁿ.
- Remainder of 8¹⁰⁰ by 7: 1.
- Products before collecting in (a + b)⁷: 2⁷ = 128.

## Mark-losing traps

:::tip Power only on x
(3x)⁴ is 81x⁴. The 3 has the power too.
:::

:::tip Middle terms forgotten
(a + b)ⁿ is not aⁿ + bⁿ. With a = 5, b = 3: 64, not 34.
:::

:::tip Counting the terms
(a + b)⁷ has 8 terms. The powers of b start at 0.
:::

:::tip Signs of a difference
The minus belongs to b: even powers of it are plus.
:::

:::tip Missing words about k
Say that k is a whole number. Without this, nothing is shown.
:::

:::tip Row and digits of 11⁵
Row 5 has tens in it. Carry them: 161051.
:::

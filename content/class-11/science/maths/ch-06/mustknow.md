# Ch 6 · Permutations and Combinations — must know

## Most-repeated board questions

School year: stars are estimates of what school papers ask. ★★★ most years · ★★ often · ★ sometimes. Marks in square brackets.

1. ★★★ Arrange the letters of a word with equal letters, with conditions. [3–5]
2. ★★★ Committee or team with “exactly”, “at least”, “at most”. [3–5]
3. ★★★ Numbers from given digits: even, no zero in front, no repetition. [2–3]
4. ★★ Find n or r from an equation with ⁿPᵣ or ⁿCᵣ. [2–3]
5. ★★ Vowels together, or no two together. [3–5]
6. ★★ Cards: one suit, one colour, exactly one ace. [3–5]
7. ★ Place of a word in the dictionary; chords and diagonals. [3]

## Must-know lines and definitions

- **Multiplication principle:** m ways, then n ways: m × n ways together.
- **Addition principle:** either m ways or n other ways: m + n.
- **Permutation of things:** an arrangement in a definite order.
- **Combination of things:** a selection in which order does not count.
- **Factorial of n:** the product of all natural numbers from 1 to n.
- **Value of 0!:** 1, by definition.
- **Test for order:** swap two chosen things; a new result means permutation.
- **Link between P and C:** choose r things, then arrange them in r! ways.
- **Always together:** tie one parcel, arrange, then arrange inside.
- **No two together:** arrange the others first, then use the gaps.
- **At least two:** add the cases, or all minus the forbidden cases.
- **Someone must be in the team:** seat them, choose the rest from the others.

## Key formulas

:::formula Permutations without repetition
$${}^{n}P_{r}=\frac{n!}{(n-r)!}$$
${r}$ factors, counting down from ${n}$
:::

:::formula Permutations with repetition
$$n^r$$
${n}$ choices for each of ${r}$ places
:::

:::formula Permutations with equal things
$$\frac{n!}{p_1!\,p_2!\cdots p_k!}$$
one factorial below for each group
:::

:::formula Combinations
$${}^{n}C_{r}=\frac{n!}{r!\,(n-r)!}$$
order does not count
:::

:::formula Choosing r or leaving r
$${}^{n}C_{r}={}^{n}C_{n-r}$$
:::

:::formula Pascal's rule
$${}^{n}C_{r}+{}^{n}C_{r-1}={}^{n+1}C_{r}$$
:::

:::formula Diagonals of a polygon
$$\frac{n(n-3)}2$$
:::

## Answer skeletons

:::skeleton Letters with a condition (3 marks)
Table of letters and the number of all orders [1] → parcel or fixed place, objects left [1] → order inside, result [1]
:::

:::skeleton Team with at least (5 marks)
List the cases [1] → each case as a product of ⁿCᵣ [2] → values [1] → sum in a sentence [1]
:::

:::skeleton Number from digits (2 marks)
Boxes, strictest box first with its reason [1] → product [1]
:::

:::skeleton Find n (3 marks)
Write as products [1] → cancel and solve [1] → reject what is negative or too small [1]
:::

## Quick 1-mark facts (MCQ, A–R)

- Value of ⁿC₀ and ⁿCₙ: 1 each.
- Value of ⁿP₀: 1.
- Value of ⁿPₙ: n!.
- Value of ⁿC₂: n(n − 1) ÷ 2.
- Handshakes of 10 people: 45.
- Results of 5 coin tosses: 2⁵ = 32.
- Words from the letters of BANANA: 60.
- Subsets of a set with n elements: 2ⁿ.
- Triangles from 6 points, no three on a line: 20.
- Face cards in a pack: 12.
- If ⁿC₇ = ⁿC₅, then n: 12.
- Four-digit numbers in all: 9 × 10 × 10 × 10 = 9000.

## Mark-losing traps

:::tip Zero in front
034 is no three-digit number. The first box has no 0.
:::

:::tip Adding factorials
3! + 4! = 30, not 7!.
:::

:::tip Handshakes counted twice
10 × 9 counts each handshake from both sides. Divide by 2.
:::

:::tip Forgotten inside of the parcel
Three vowels together: times 3! for their own order.
:::

:::tip Safe seats for at least
“Take 2 girls first, then any 2” counts many teams several times. Use cases.
:::

:::tip Not all together
This is not the same as no two together. Subtract for the first, gaps for the second.
:::

:::tip Base and exponent
Places go into the exponent: 3-digit codes are 10³, not 3¹⁰.
:::

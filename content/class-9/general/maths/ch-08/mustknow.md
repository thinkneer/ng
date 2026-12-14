# Ch 8 · Sequences and Progressions — must know

## Most-repeated board questions

Class 9 has no board exam: stars estimate how often school papers ask it (★★★ most papers · ★★ often · ★ sometimes). Marks in square brackets. New book from 2026-27, so these are NCERT-based, not past papers.

Type tags: `S` solve / find · `E` explain · `C` case study · `MCQ` 1-mark objective / A–R

1. ★★★ `S` Find the nth term of an AP or GP, or which term a given number is. [1–3]
2. ★★★ `S` Find the AP from two of its terms (two equations in a and d). [3]
3. ★★ `S` Sum 1 + 2 + … + n, a run of numbers, or how many multiples lie in a range. [2–3]
4. ★★ `S` First terms from an explicit or recursive rule; is a number a term? [2]
5. ★★ `C` Salary, fare, bouncing ball or medicine as an AP or GP case study. [4–5]
6. ★ `E` Sierpiński triangle: number of pieces and area left at stage n. [3]

## Must-know lines and definitions

- **Sequence of numbers:** an ordered list of numbers; each number is a term.
- **Term notation t_n:** the term in position n; n is 1, 2, 3, ….
- **Finite sequence:** a sequence that stops after some number of terms.
- **Explicit rule:** gives t_n directly from the position n, like t_n = 2n − 1.
- **Recursive rule:** gives each term from earlier terms, plus a starting term.
- **Test for a term:** solve t_n = the number; n must come out a natural number.
- **Arithmetic progression (AP):** the same number is added at every step.
- **Common difference d:** any term minus the term before it.
- **Geometric progression (GP):** each term is the one before times the same number.
- **Common ratio r:** any term divided by the term before it.
- **AP on a graph:** points (n, t_n) lie on a straight line of slope d.
- **GP on a graph:** points (n, t_n) lie on a curve, not a line.
- **Triangular numbers:** 1, 3, 6, 10, 15, …; the nth is n(n + 1)/2.
- **Sum of first n odd numbers:** equals n².
- **Virahāṅka sequence rule:** 1, 2, 3, 5, 8, …; each term adds the two before.
- **Sierpiński triangle at stage n:** 3ⁿ black triangles, area (3/4)ⁿ.

```ng-mnemonic
id: gp-powers-to-know
title: Powers worth knowing for GP questions
trick: **"2 to the 10 is a thousand and 24; 3 to the 5 is 243."**
meaning: $2^8=256$, $2^{10}=1024$, $3^4=81$, $3^5=243$, $5^4=625$: match the power to find which term.
prompt: Which power of 2 is 256, and of 3 is 243?
```

## Key formulas

:::formula nth term of an AP
$t_n=a+(n-1)d$
:::

:::formula nth term of a GP
$t_n=ar^{n-1}$
:::

:::formula Sum of 1 to n
$1+2+\dots+n=\dfrac{n(n+1)}{2}$
:::

:::formula Sum of an AP by pairing
sum $=\dfrac{n(\text{first}+\text{last})}{2}$
:::

## Answer skeletons

Step marks in square brackets are the usual split (estimates).

:::skeleton S · Which term is it? (2 marks)
$a$ and $d$ (or $r$) found [½] → $t_n=$ the number written as an equation [½] → solved for $n$ [½] → "$n$ is natural, so it is the $n$th term" (or not a term) [½].
:::

:::skeleton S · AP from two terms (3 marks)
Two equations $a+(p-1)d=\dots$, $a+(q-1)d=\dots$ [1] → subtract to get $d$, then $a$ [1] → required term [1].
:::

:::skeleton S · Sum of a run (2 marks)
Count the terms: last − first + 1 (or by $t_n$) [½] → $S=\dfrac{n(\text{first}+\text{last})}{2}$ or $S_m-S_{k}$ [1] → value [½].
:::

## Quick 1-mark facts (MCQ, A–R)

- Common difference of 10, 7, 4: −3.
- Common ratio of 32, 16, 8: ½.
- 1 + 2 + … + 10: 55.
- 1 + 2 + … + 100: 5050.
- Sum of the first 10 odd numbers: 100.
- Next Virahāṅka number after 8, 13, 21: 34.
- Two-digit multiples of 4: 22 numbers.
- Sierpiński triangle stage 3: 27 black triangles.
- Constant sequence 5, 5, 5: an AP with d = 0 and a GP with r = 1.

## Mark-losing traps

:::tip n − 1, not n
The nth term has $(n-1)$ steps of $d$, or the power $r^{n-1}$.
:::

:::tip Later minus earlier
Common difference is $t_2-t_1$; for 50, 44, 38 it is −6, not 6.
:::

:::tip Fraction n means not a term
If solving $t_n=$ the number gives a decimal $n$, say "not a term" with the reason.
:::

:::tip Count with plus one
From 30 to 70 there are 41 numbers, not 40.
:::

:::tip Ratios, not differences, for a GP
Test a GP by dividing terms; equal differences test an AP.
:::

# Ch 11 · The World of Algorithms — must know

## Most-repeated board questions

Class 9 has no board exam: stars estimate how often school papers ask it (★★★ most papers · ★★ often · ★ sometimes). Marks in square brackets. New book from 2026-27, so these are NCERT-based, not past papers.

Type tags: `S` solve / find · `P` prove · `E` explain · `W` write an algorithm · `MCQ` 1-mark objective / A–R

1. ★★★ `S` Find the gcd of two numbers by Euclid's division method, showing every line. [2–3]
2. ★★★ `W` Write the steps of an algorithm (divisors of n, gcd from lists, prime(n), lcm) and execute it on a small number. [3]
3. ★★ `P` Prove that gcd(m, n) = gcd(n, m − n) for m ≥ n. [3]
4. ★★ `E` Explain why column addition works (place value, the carry) and why it is faster than counting. [2–3]
5. ★★ `S` Trace Euclid's subtraction method and count its steps; compare with division. [3–5]
6. ★ `S` lcm from the gcd: lcm = m × n ÷ gcd. [2]

## Must-know lines and definitions

- **Algorithm (meaning):** an exact list of steps that solves every problem of one kind.
- **Origin of the word algorithm:** from al-Khwārizmī, whose book taught the Indian numeral methods.
- **Basic step of an algorithm:** a step we already know how to do directly.
- **Loop in an algorithm:** a step repeated for each item or until a condition holds.
- **Conditional step:** a step done only if a condition holds ("if … then …").
- **Executing an algorithm:** following its steps one by one on given numbers.
- **Correct algorithm:** always gives the right answer, with a reason why.
- **Efficient algorithm:** its work grows slowly as the numbers grow.
- **Carry in column addition:** 1 passed left when a column makes 10 or more.
- **Largest possible carry:** 1, since 9 + 9 + 1 = 19.
- **Why addition columns work:** units add to units; each ten regroups into the next place.
- **Divisor of n:** a number that divides n exactly; it lies between 1 and n.
- **Greatest common divisor (gcd):** the largest number dividing both numbers; the same as the HCF.
- **Data structure:** a way of storing values, such as an ordered list, for an algorithm.
- **gcd from ordered lists:** the last entry of the list of common divisors.
- **Scanning for common divisors:** stop at the smaller number; work grows with its size.
- **Euclid's subtraction rule:** for m ≥ n, gcd(m, n) = gcd(n, m − n).
- **Euclid's stopping rule:** gcd(m, 0) = m.
- **m mod n:** the remainder when m is divided by n.
- **Āryabhaṭa's division rule:** gcd(m, n) = gcd(n, m mod n).
- **gcd by the ladder:** the last non-zero remainder (the last divisor).
- **lcm from the gcd:** lcm(m, n) = m × n ÷ gcd(m, n).
- **prime(n) test:** n is prime when divisors(n) has exactly two entries.

```ng-mnemonic
id: ladder-recall
title: The ladder in one line
trick: **"Divide, drop, repeat; the last divisor wins."**
meaning: Divide; the divisor drops down as the next dividend and the remainder becomes the divisor; repeat until the remainder is 0.
prompt: How do you read the gcd off the long-division ladder?
```

## Key formulas

:::formula Euclid's subtraction step
$m\ge n:\ \gcd(m,n)=\gcd(n,\ m-n)$
:::

:::formula Euclid's division step
$\gcd(m,n)=\gcd(n,\ m \bmod n)$<br>
stop: $\gcd(m,0)=m$
:::

:::formula Division with remainder
$m=qn+r,\quad 0\le r<n$<br>
$r=m \bmod n$
:::

:::formula lcm from the gcd
$\operatorname{lcm}(m,n)=\dfrac{m\times n}{\gcd(m,n)}$
:::

## Answer skeletons

Step marks in square brackets are the usual split (estimates).

:::skeleton S · gcd by Euclid's division (3 marks)
Larger number first [½] → each line $m=qn+r$ with the divisor moving to the dividend and the remainder to the divisor [1½] → remainder 0 reached [½] → gcd = last divisor, boxed [½].
:::

:::skeleton W · Write and execute an algorithm (3 marks)
Numbered steps with the input named and an empty starting list or value [1] → the loop and the condition written exactly [1] → executed on the given number with the result [1].
:::

:::skeleton P · gcd(m, n) = gcd(n, m − n) (3 marks)
$d$ divides $m$, $n$: $m=ad$, $n=bd$, so $m-n=(a-b)d$ [1] → converse: $n=xd$, $m-n=yd$ give $m=(x+y)d$ [1] → same common divisors, so the same gcd [1].
:::

## Quick 1-mark facts (MCQ, A–R)

- gcd(84, 120) = 12; lcm(84, 120) = 840.
- 17 mod 5 = 2; 40 mod 8 = 0.
- gcd(m, 0) = m; gcd(m, 1) = 1.
- gcd(99, 2) takes about 50 subtractions but 2 divisions.
- Divisors of 20: 1, 2, 4, 5, 10, 20.
- 1 is not prime: divisors(1) has one entry.
- Adding one digit multiplies counting work by 10 but adds one column.

## Mark-losing traps

:::tip Carry at exactly 10
A column making 10 writes 0 and carries 1.
:::

:::tip Swap before subtracting
In Euclid's steps, put the larger number first.
:::

:::tip gcd is the last divisor
Report the divisor of the line with remainder 0, not the 0.
:::

:::tip Show every ladder line
Write each $m=qn+r$; a bare answer loses the step marks.
:::

:::tip Both directions in the proof
Show common divisors of $m,n$ divide $m-n$, and the converse.
:::

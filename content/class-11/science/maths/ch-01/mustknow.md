# Ch 1 · Sets — must know

## Most-repeated board questions

School year: stars are estimates of what school papers ask. ★★★ most years · ★★ often · ★ sometimes. Marks in square brackets.

1. ★★★ Verify a De Morgan or distributive law for given sets. [3]
2. ★★★ Change between roster form, set-builder form and intervals. [1–2]
3. ★★ Prove two sets equal, or show that A ⊂ B, A ∪ B = B and A ∩ B = A say the same. [3–5]
4. ★★ True or false with a reason: ∈, ⊂ and φ. [1–3]
5. ★★ Venn diagram with two or three sets, as a case. [4]

## Must-know lines and definitions

- **Well-defined collection:** everyone gives the same yes or no; that is a set.
- **Roster form:** all members in braces; order and repeats do not matter.
- **Set-builder form:** {x : home of x, condition on x}.
- **Empty set φ:** has no members; {0} and {φ} have one each.
- **Finite set:** counting its members comes to an end; φ is finite.
- **Equal sets:** exactly the same members.
- **Subset A ⊂ B:** every member of A is in B.
- **Proper subset:** A ⊂ B and A ≠ B.
- **Subsets every set has:** φ and the set itself.
- **Open interval (a, b):** both ends out.
- **Closed interval [a, b]:** both ends in.
- **Universal set U:** holds everything under discussion; it is chosen.
- **Union A ∪ B:** in A or in B or in both.
- **Intersection A ∩ B:** in A and in B.
- **Disjoint sets:** no common member, A ∩ B = φ.
- **Difference A − B:** in A but not in B.
- **Complement A′:** in U but not in A.

## Key formulas

:::formula Number of subsets
$2^n$ for $n$ members

Proper subsets: $2^n-1$
:::

:::formula Difference as an intersection
$A-B=A\cap B'$
:::

:::formula De Morgan’s laws
$(A\cup B)'=A'\cap B'$

$(A\cap B)'=A'\cup B'$
:::

:::formula Distributive laws
$A\cap(B\cup C)=(A\cap B)\cup(A\cap C)$

$A\cup(B\cap C)=(A\cup B)\cap(A\cup C)$
:::

:::formula Complement laws
$A\cup A'=U$ and $A\cap A'=\phi$

$(A')'=A$
:::

:::formula Equality of sets
$A=B\iff A\subset B$ and $B\subset A$
:::

## Answer skeletons

:::skeleton Verify a law (3 marks)
Write the sets as lists [½] → left side, step by step [1] → right side, step by step [1] → “both sides are equal, hence verified” [½]
:::

:::skeleton Prove two sets equal (3 marks)
Let $x$ be in the left side … so $x$ is in the right side: ⊂ [1½] → let $x$ be in the right side … back to the left [1] → hence equal [½]
:::

:::skeleton True or false (1 mark each)
False: give actual sets and point to the member that breaks it. True: argue with a general $x$.
:::

:::skeleton Venn diagram with three sets (4–5 marks)
List the sets → fill the middle → the other overlaps → the rest of each circle → the outside → check the total.
:::

## Quick 1-mark facts (MCQ, A–R)

- Set of natural numbers N: starts at 1 in this book.
- Subsets of φ: only one, φ itself.
- Union with a subset: if B ⊂ A, then A ∪ B = A.
- Intersection with a subset: if A ⊂ B, then A ∩ B = A.
- Complement of U: φ. Complement of φ: U.
- Real numbers minus rationals: the irrational numbers T.
- Complements turn the order: A ⊂ B gives B′ ⊂ A′.
- Length of an interval: b − a, whatever the brackets.
- A − B, A ∩ B, B − A: disjoint in pairs, together A ∪ B.
- Integers in [a, b), for integers a and b: b − a of them.

## Mark-losing traps

:::tip Member or subset
In {1, {2, 3}} the set {2, 3} is a member, not a subset.
:::

:::tip Empty set in braces
{φ} is not empty. Write φ or { }, never both together.
:::

:::tip Brackets of an interval
{2, 7}, [2, 7] and (2, 7) are three different sets.
:::

:::tip Infinity
∞ always takes a round bracket.
:::

:::tip Ends of a difference
[−2, 5) minus (1, 8] is [−2, 1]: the 1 stays in A − B.
:::

:::tip Cancelling with sets
A ∩ B = A ∩ C does not give B = C.
:::

:::tip Proof by picture
A Venn diagram or one example verifies; it does not prove.
:::

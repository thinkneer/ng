# Ch 14 · Probability — must know

## Most-repeated board questions

School year: stars are estimates of what school papers ask. ★★★ most years · ★★ often · ★ sometimes. Marks in square brackets.

1. ★★★ P(A ∪ B), neither, only one, from given values. [2–3]
2. ★★★ One card or two dice: several events. [3–5]
3. ★★★ Balls or people chosen together, with ⁿCᵣ. [3–5]
4. ★★ Mutually exclusive or exhaustive? Give a reason. [1–3]
5. ★★ At least one. [2–3]
6. ★★ Is this assignment of probabilities valid? [1–2]
7. ★ Random orders, digits, letters in envelopes. [3–5]

## Must-know lines and definitions

- **Sample space:** the set of all possible outcomes.
- **Event as a set:** any subset of the sample space.
- **Occurrence of an event:** the outcome you got lies in E.
- **Simple event:** exactly one outcome.
- **Compound event:** more than one outcome.
- **Impossible event:** the empty set φ, probability 0.
- **Sure event:** the whole sample space, probability 1.
- **Mutually exclusive events:** A ∩ B = φ, they cannot happen together.
- **Exhaustive events:** their union is S, nothing is left out.
- **First axiom of probability:** P(E) ≥ 0 for every event.
- **Second axiom of probability:** P(S) = 1.
- **Third axiom of probability:** for exclusive events the probabilities add.
- **Event “neither A nor B”:** A′ ∩ B′ = (A ∪ B)′.
- **Event “A but not B”:** A − B = A ∩ B′.

## Key formulas

:::formula Probability with weights
P(E) = sum of the probabilities of its outcomes

works always
:::

:::formula Probability by counting
$$P(E)=\frac{n(E)}{n(S)}$$
only if all outcomes are equally likely
:::

:::formula Complement rule
$$P(A')=1-P(A)$$
:::

:::formula Addition rule
$$\begin{aligned}P(A\cup B)=\;&P(A)+P(B)\\&-P(A\cap B)\end{aligned}$$
exclusive events: the last term is 0
:::

:::formula Only A
$$P(A)-P(A\cap B)$$
:::

:::formula Exactly one of A and B
$$P(A)+P(B)-2P(A\cap B)$$
:::

:::formula Neither A nor B
$$1-P(A\cup B)$$
:::

:::formula At least one
$$1-P(\text{none})$$
:::

:::formula Choosing together
$$P=\frac{\text{fitting choices}}{{}^nC_r}$$
:::

## Answer skeletons

:::skeleton A or B from given values (3 marks)
Name the events [1] → rule with numbers [1] → result in words [1]
:::

:::skeleton Chosen together (3 marks)
Total ⁿCᵣ [1] → fitting choices, multiplied [1] → fraction in lowest terms [1]
:::

:::skeleton At least one (3 marks)
Opposite event in words [1] → P(none) [1] → 1 minus it [1]
:::

:::skeleton Derive the addition rule (5 marks)
A ∪ B cut in two [1] → axiom 3 [1] → B cut in two [1] → eliminate P(B − A) [1] → result [1]
:::

## Quick 1-mark facts (MCQ, A–R)

- Sample space of two dice: 36 ordered pairs.
- Sample space of n coins: 2ⁿ rows.
- Most likely sum of two dice: 7, with 6/36.
- Number of events for n outcomes: 2ⁿ.
- Simple events of one experiment: always mutually exclusive.
- A and A′ together: mutually exclusive and exhaustive.
- Event A inside event B: P(A) ≤ P(B).
- Face cards in a pack: 12, jack, queen and king.
- Leap year with 53 Sundays: 2/7.
- Probability above 1 or below 0: a mistake, always.

## Mark-losing traps

:::tip Counting names, not weights
“Rain or no rain” is two outcomes, not ½ each.
:::

:::tip Forgetting the overlap
Two events that can happen together: take “both” away once.
:::

:::tip “Or” without “both”
A or B includes both. “Only one” does not.
:::

:::tip Equal numbers on two dice
(5, 5) is one square; (4, 6) and (6, 4) are two.
:::

:::tip Exclusive is not exhaustive
No overlap says nothing about a gap.
:::

:::tip Order above, no order below
Use ⁿCᵣ in both places, or arrangements in both.
:::

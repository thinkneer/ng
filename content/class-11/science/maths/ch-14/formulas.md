# Ch 14 · Probability

## Events as sets

:::formula The language of events
not A: A′ = S − A

A or B: A ∪ B

A and B: A ∩ B

A but not B: A − B = A ∩ B′
:::

:::formula De Morgan
neither: (A ∪ B)′ = A′ ∩ B′

not both: (A ∩ B)′ = A′ ∪ B′
:::

:::formula Exclusive and exhaustive
mutually exclusive: A ∩ B = φ

exhaustive: A ∪ B ∪ … = S
:::

## Axioms

:::formula Three axioms
P(E) ≥ 0

P(S) = 1

P(E ∪ F) = P(E) + P(F) if E ∩ F = φ
:::

:::formula What follows
P(φ) = 0 and 0 ≤ P(E) ≤ 1

if A ⊂ B, then P(A) ≤ P(B)
:::

## Calculating

:::formula Probability of an event
P(E) = sum of the weights of its outcomes
$$P(E)=\frac{n(E)}{n(S)}$$
the fraction only for equally likely outcomes
:::

:::formula Not A
$$P(A')=1-P(A)$$
:::

:::formula A or B
$$\begin{aligned}P(A\cup B)=\;&P(A)+P(B)\\&-P(A\cap B)\end{aligned}$$
:::

:::formula Regions
only A: P(A) − P(A ∩ B)

exactly one: P(A) + P(B) − 2 P(A ∩ B)

neither: 1 − P(A ∪ B)
:::

:::formula Three events
P(A ∪ B ∪ C) = P(A) + P(B) + P(C)

− P(A ∩ B) − P(B ∩ C) − P(A ∩ C)

\+ P(A ∩ B ∩ C)
:::

:::formula At least one
$$P(\text{at least one})=1-P(\text{none})$$
:::

## Counting helps

:::formula Chosen together
$$P=\frac{\text{fitting choices}}{{}^nC_r}$$
:::

:::formula Sizes of sample spaces
n coins: 2ⁿ

n dice: 6ⁿ

n things in a row: n!

r chosen from n: ⁿCᵣ
:::

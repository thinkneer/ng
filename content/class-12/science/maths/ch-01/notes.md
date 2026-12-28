# Ch 1 · Relations and Functions

This chapter is less about calculation and more about saying things exactly. Carry two questions through it. For a relation, ask ***what do the related elements share?*** For a function, ask ***how many arrows land here?*** The first question turns long proofs into one line of algebra. The second settles one-one and onto. Near the end the two questions turn out to be one.

*Read beside the book:* [NCERT Mathematics Part I, Chapter 1](https://ncert.nic.in/textbook.php?lemh1=1-6). The line in italics under each heading says where the idea sits in the book.

:::tip You need from earlier
- **Sets, subsets and ordered pairs** (Class 11, Sets): $A\times B$ is the set of all pairs $(a,b)$.
- **Domain and range of a function** (Class 11, Relations and Functions).
- **Divisibility and integers**: $a-b=4k$ means "multiple of 4" (Class 9–10, Number systems and Real numbers).
- **The multiplication principle** for counting choices (Class 11, Permutations and Combinations).
:::

## A relation is a set of pairs

*NCERT 1.1, 1.2 · Definitions 1 and 2 · Example 1*

In daily speech a relation needs a reason: sister of, taller than, lives near. In mathematics it needs only a list. A **[[relation]]** $R$ on a set $A$ is any set of [[ordered pairs|ordered-pair]] of elements of $A$, that is, any [[subset]] of the [[Cartesian product|cartesian-product]] $A\times A$. If $(a,b)\in R$ we say "$a$ is related to $b$" and may write $a\,R\,b$.

Two extreme cases have names.

- **Empty relation:** no pair at all. On $\{1,2,3,4\}$, "$a-b=10$" is empty.
- **[[Universal relation|universal-relation]]:** every pair, $R=A\times A$. On the same set, "$|a-b|<5$" holds for all sixteen pairs.

Order matters. $(1,2)$ says that 1 is related to 2, and it says nothing about 2 being related to 1.

```ng-video
id: video-relations-intro
title: Relations and functions | Functions and their graphs | Algebra II | Khan Academy
youtube: https://www.youtube.com/watch?v=Uz0MtFlLD-k
channel: Khan Academy
note: A relation is just a set of pairs. Afterwards, write three relations on $\{1,2,3\}$ of your own on paper and test each one for self, swap and chain.
```

```ng-fill
id: fill-list-the-pairs
title: From a rule to a list, on the set 1 to 4
cols: Rule for (a, b) | Pairs
row: $b=a+2$ | [[(1, 3), (2, 4)]]
row: $b=3a$ | [[(1, 3)]]
row: $a+b=9$ | [[none: the empty relation]]
row: $a+b<9$ | [[all 16: universal]]
```

**In one breath:** A relation on $A$ is any subset of $A\times A$. No pairs: empty. All pairs: universal.

## Self, swap, chain: the three properties

*NCERT 1.2 · Definition 3 · Example 4*

Draw each element as a dot and each pair $(a,b)$ as an arrow from $a$ to $b$. Three questions can now be asked by eye.

- **[[Reflexive]] (self):** $(a,a)\in R$ for *every* $a\in A$. Every dot has a loop.
- **[[Symmetric]] (swap):** if $(a,b)\in R$ then $(b,a)\in R$. Every arrow has a return arrow.
- **[[Transitive]] (chain):** if $(a,b)\in R$ and $(b,c)\in R$ then $(a,c)\in R$. Two steps can always be done in one.

```ng-figure
id: ch01-self-swap-chain
title: Self, swap, chain
svg:
<svg viewBox="0 0 350 190" role="img" aria-label="Three pictures: dots with loops, two dots with arrows both ways, and a chain of two arrows closed by a direct arrow" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="32" cy="120" r="3.6" fill="currentColor" stroke="none"/><path d="M28.6,113.9C8.8,95.1 55.2,95.1 35.8,113.0" class="u" stroke-width="1.8"/><path d="M35.8,113.0L42.1,110.9L38.4,106.9Z" class="uf" fill="currentColor" stroke="none"/><circle cx="60" cy="72" r="3.6" fill="currentColor" stroke="none"/><path d="M56.6,65.9C36.8,47.1 83.2,47.1 63.8,65.0" class="u" stroke-width="1.8"/><path d="M63.8,65.0L70.1,62.9L66.4,58.9Z" class="uf" fill="currentColor" stroke="none"/><circle cx="88" cy="120" r="3.6" fill="currentColor" stroke="none"/><path d="M84.6,113.9C64.8,95.1 111.2,95.1 91.8,113.0" class="u" stroke-width="1.8"/><path d="M91.8,113.0L98.1,110.9L94.4,106.9Z" class="uf" fill="currentColor" stroke="none"/><text x="60" y="166" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">self</text><text x="60" y="183" text-anchor="middle" font-size="11.5" fill="currentColor" stroke="none">every one has a loop</text><circle cx="145" cy="100" r="3.6" fill="currentColor" stroke="none"/><circle cx="205" cy="100" r="3.6" fill="currentColor" stroke="none"/><path d="M150.1,95.2Q175.0,72.0 196.2,91.8" class="u" stroke-width="1.8"/><path d="M199.9,95.2L196.9,88.1L192.6,92.8Z" class="uf" fill="currentColor" stroke="none"/><path d="M199.9,104.8Q175.0,128.0 153.8,108.2" stroke="#E0B400" stroke-width="2.4"/><path d="M150.1,104.8L153.1,111.9L157.4,107.2Z" fill="#E0B400" stroke="none"/><text x="145" y="120" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">a</text><text x="205" y="120" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">b</text><text x="175" y="166" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">swap</text><text x="175" y="183" text-anchor="middle" font-size="11.5" fill="currentColor" stroke="none">every arrow returns</text><circle cx="252" cy="120" r="3.6" fill="currentColor" stroke="none"/><circle cx="290" cy="66" r="3.6" fill="currentColor" stroke="none"/><circle cx="328" cy="120" r="3.6" fill="currentColor" stroke="none"/><path d="M256.0,114.3L283.1,75.8" class="u" stroke-width="1.8"/><path d="M286.0,71.7L279.4,75.6L284.5,79.3Z" class="uf" fill="currentColor" stroke="none"/><path d="M294.0,71.7L321.1,110.2" class="u" stroke-width="1.8"/><path d="M324.0,114.3L322.5,106.7L317.4,110.4Z" class="uf" fill="currentColor" stroke="none"/><path d="M259.0,120.0L316.0,120.0" stroke="#E0B400" stroke-width="2.4"/><path d="M321.0,120.0L314.0,116.8L314.0,123.2Z" fill="#E0B400" stroke="none"/><text x="252" y="140" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">a</text><text x="290" y="56" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">b</text><text x="328" y="140" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">c</text><text x="290" y="166" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">chain</text><text x="290" y="183" text-anchor="middle" font-size="11.5" fill="currentColor" stroke="none">two steps, one step</text></svg>
caption: Gold marks the arrow that the others force. If a loop or a gold arrow is missing even once, the property fails.
part: 60, 100 | Self | Reflexive: every element, without exception, has its loop.
part: 175, 60 | Swap | Symmetric: an arrow from a to b forces one from b to a.
part: 290, 100 | Chain | Transitive: a to b and b to c force a to c.
```

```ng-mnemonic
id: rst-self-swap-chain
title: The three properties of a relation
trick: **R S T** = **self, swap, chain**
meaning: **R**eflexive: every element is related to it**self**, $(a,a)\in R$.
meaning: **S**ymmetric: **swap** the pair and it is still there, $(a,b)\Rightarrow(b,a)$.
meaning: **T**ransitive: a **chain** closes, $(a,b)$ and $(b,c)\Rightarrow(a,c)$.
prompt: What do reflexive, symmetric and transitive each ask you to check?
```

Notice the "if" in the last two. They promise nothing when there is no arrow to start from. So on $\{1,2,3\}$ the relation $\{(1,2)\}$ **is** transitive: no chain exists, so no chain is broken.

```ng-fill
id: reflexive-symmetric-transitive
title: Reflexive, symmetric, transitive: what to check
cols: Property | Check | Disprove with
row: Reflexive | [[$(a,a)$ for all $a$]] | one $(a,a)$ missing
row: Symmetric | [[$(a,b)\Rightarrow(b,a)$]] | one reverse missing
row: Transitive | [[$(a,b),(b,c)$ give $(a,c)$]] | one open chain
```

**In one breath:** Reflexive: every loop is there. Symmetric: every arrow returns. Transitive: every chain has its short cut.

## Testing a relation given as a list

*NCERT Exercise 1.1, Q 1, 3, 6, 15*

With a list, work in a fixed order. First look for all the pairs $(a,a)$. Next take each pair with two *different* elements and look for its reverse. Last, take each pair $(a,b)$ and see where $b$ can go next.

Take $A=\{1,2,3,4\}$ and $R=\{(1,1),(2,2),(3,3),(4,4),(1,3),(3,4)\}$. All four loops are there, so it is reflexive. $(1,3)$ is there without $(3,1)$: not symmetric. $(1,3)$ and $(3,4)$ are there without $(1,4)$: not transitive.

Chains that return to the start are the ones most often missed. On $\{1,2,3\}$, $R=\{(1,2),(2,1)\}$ is symmetric. Go from 1 to 2 and back: the chain asks for $(1,1)$, which is absent. So it is **not** transitive.

Quick check on $A=\{1,2,3\}$: $R_1=\{(1,1),(2,2),(3,3),(1,2)\}$, $R_2=\{(1,1),(2,2),(1,2),(2,1)\}$, and $R_3$ = all three $(a,a)$ with $(1,2),(2,1),(2,3),(3,2)$. Each fails exactly one property.

```ng-fill
id: fill-which-property-fails
title: Which property fails?
cols: Relation | Fails | Because
row: $R_1$ | [[symmetric]] | [[no $(2,1)$]]
row: $R_2$ | [[reflexive]] | [[no $(3,3)$]]
row: $R_3$ | [[transitive]] | [[$(1,2),(2,3)$ but no $(1,3)$]]
```

**In one breath:** Loops first, then returns, then chains. A chain that comes back to its start demands a loop.

## Testing a relation given by a rule

*NCERT Exercise 1.1, Q 2, 4, 5*

On the [[real numbers|real-number]] you cannot list pairs. To prove a property, argue with letters. To disprove it, one [[counter-example|counterexample]] is a complete answer. The skill is knowing where to look for one.

Take "$a\le b^2$". Reflexive would need $a\le a^2$ for every $a$. Squaring makes a number between 0 and 1 *smaller*, so look there. Now slide $p$ to 3 below: for "$a\le b^3$" the trouble also appears below $-1$.

```ng-graph
id: graph-a-and-a-power
title: Where is a at most its own power?
x: value of a | -2 | 2
y: height | -3 | 3
curve: a itself | x
curve: a to the power p | x^p
slider: p | power $p$ | 2 | 3 | 1 | 2
preset: a ≤ b² | p=2
preset: a ≤ b³ | p=3
note: Reflexive needs the line to stay on or below the curve for every $a$. Wherever the line is above the curve, $(a,a)$ is missing.
```

:::skeleton Worked example: three counter-examples (3 marks)
*Show that $R=\{(a,b):a\le b^2\}$ on $\mathbb R$ is neither reflexive, nor symmetric, nor transitive.*

Not reflexive: $\dfrac13\le\dfrac19$ is false, so $\left(\dfrac13,\dfrac13\right)\notin R$ [1]

Not symmetric: $2\le5^2$, so $(2,5)\in R$. But $5\le2^2$ is false, so $(5,2)\notin R$ [1]

Not transitive: $10\le4^2$ and $4\le(-2)^2$, so $(10,4),(4,-2)\in R$. But $10\le(-2)^2$ is false, so $(10,-2)\notin R$ [1]
:::

:::tip Numbers prove nothing
Checking a property with particular numbers does not prove it. Use numbers only for a counter-example. A proof starts with "Let $a,b\in A$ …".
:::

```ng-explain
id: explain-hunt-cube
prompt: On $\mathbb R$, $a\,R\,b$ means $a\le b^3$. In three lines, give one counter-example each for reflexive, symmetric and transitive.
lines: 3
answer: Not reflexive: ½ ≤ ⅛ is false. Not symmetric: 1 ≤ 2³ but 2 ≤ 1³ is false. Not transitive: 9 ≤ 3³ and 3 ≤ 2³, but 9 ≤ 2³ is false.
```

**In one breath:** Prove with letters, disprove with one case. For powers, look between 0 and 1 and at negative numbers.

## The properties are independent

*NCERT Example 3 · Exercise 1.1, Q 1(v), 10*

Having two of the properties never forces the third. Real relations show it. Safe transfusion of red cells, by ABO group alone, is one: group O can give to everyone, AB can receive from everyone.

```ng-figure
id: ch01-blood-groups
title: Who can give red cells to whom?
svg:
<svg viewBox="0 0 344 214" role="img" aria-label="Blood groups O, A, B and AB with arrows showing who can give red cells to whom" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="52" cy="105" r="17"/><text x="52" y="110" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">O</text><circle cx="172" cy="45" r="17"/><text x="172" y="50" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">A</text><circle cx="172" cy="165" r="17"/><text x="172" y="170" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">B</text><circle cx="292" cy="105" r="17"/><text x="292" y="110" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">AB</text><path d="M69.0,96.5L150.5,55.7" class="u" stroke-width="1.8"/><path d="M155.0,53.5L147.3,53.8L150.2,59.4Z" class="uf" fill="currentColor" stroke="none"/><path d="M69.0,113.5L150.5,154.3" class="u" stroke-width="1.8"/><path d="M155.0,156.5L150.2,150.6L147.3,156.2Z" class="uf" fill="currentColor" stroke="none"/><path d="M189.0,53.5L270.5,94.3" class="u" stroke-width="1.8"/><path d="M275.0,96.5L270.2,90.6L267.3,96.2Z" class="uf" fill="currentColor" stroke="none"/><path d="M189.0,156.5L270.5,115.7" class="u" stroke-width="1.8"/><path d="M275.0,113.5L267.3,113.8L270.2,119.4Z" class="uf" fill="currentColor" stroke="none"/><path d="M71.0,105.0L268.0,105.0" class="u" stroke-width="1.8"/><path d="M273.0,105.0L266.0,101.8L266.0,108.2Z" class="uf" fill="currentColor" stroke="none"/><path d="M45.4,89.3C29.9,64.6 74.1,64.6 59.0,88.4" stroke="#E0B400" stroke-width="2.2"/><path d="M59.0,88.4L65.4,84.2L60.1,80.8Z" fill="#E0B400" stroke="none"/><path d="M165.4,29.3C149.9,4.6 194.1,4.6 179.0,28.4" stroke="#E0B400" stroke-width="2.2"/><path d="M179.0,28.4L185.4,24.2L180.1,20.8Z" fill="#E0B400" stroke="none"/><path d="M178.6,180.7C194.1,205.4 149.9,205.4 165.0,181.6" stroke="#E0B400" stroke-width="2.2"/><path d="M165.0,181.6L158.6,185.8L163.9,189.2Z" fill="#E0B400" stroke="none"/><path d="M285.4,89.3C269.9,64.6 314.1,64.6 299.0,88.4" stroke="#E0B400" stroke-width="2.2"/><path d="M299.0,88.4L305.4,84.2L300.1,80.8Z" fill="#E0B400" stroke="none"/></svg>
caption: Every group can give to itself, and gifts pass along a chain. But nothing flows backwards from AB to O. (Real matching also checks the Rh factor and more.)
part: 22, 74 | Self | Every group can give to its own group: reflexive.
part: 215, 88 | O to AB directly | O to A and A to AB, so O to AB: transitive.
part: 128, 48 | One way only | O gives to A, but A cannot give to O: not symmetric.
```

```ng-fill
id: fill-three-verdicts
title: R, S, T for relations you know
cols: Relation | Verdict
row: can give red cells to (ABO) | [[R and T, not S]]
row: is perpendicular to (lines) | [[S only]]
row: is exactly 7 cm taller than | [[none]]
row: is less than (numbers) | [[T only]]
row: is at most 1 apart from (integers) | [[R and S, not T]]
row: same workplace (all have one) | [[R, S and T]]
```

:::tip "Symmetric and transitive, so reflexive"?
A famous false proof: "$(a,b)$ gives $(b,a)$, and the chain gives $(a,a)$." It needs a $b$ to begin with. An element related to nobody has no $b$. On $\{1,2,3\}$, $\{(1,1),(1,2),(2,1),(2,2)\}$ is symmetric and transitive, but 3 has no loop.
:::

**In one breath:** The three properties are independent. Give each its own line, with its own proof or its own counter-example.

## Equivalence relations: listen for "same"

*NCERT Definition 4 · Examples 2, 5, 6 · Exercise 1.1, Q 7–9*

A relation that is reflexive, symmetric **and** transitive is an **[[equivalence relation|equivalence-relation]]**. Nearly every one you will meet says that $a$ and $b$ have the **same** something: same number of pages, same remainder, same direction. "Same" passes all three tests at once, which tells you the answer before you write the proof.

:::skeleton Worked example: equivalence relation and a class (3 marks)
*Let $A=\{1,2,\dots,14\}$ and $R=\{(a,b):|a-b|\text{ is a multiple of }4\}$. Show that $R$ is an equivalence relation. Find all elements related to 2.*

Reflexive: for any $a\in A$, $|a-a|=0=4\times0$, so $(a,a)\in R$ [½]

Symmetric: if $(a,b)\in R$ then $|a-b|$ is a multiple of 4. Since $|b-a|=|a-b|$, $(b,a)\in R$ [½]

Transitive: if $(a,b),(b,c)\in R$ then $a-b=4k$ and $b-c=4m$ for integers $k,m$. Adding, $a-c=4(k+m)$, so $(a,c)\in R$ [1]

Hence $R$ is reflexive, symmetric and transitive: an equivalence relation [½]

Related to 2: $\boxed{\{2,6,10,14\}}$ [½]
:::

:::tip Name all three in the conclusion
The last line, "reflexive, symmetric and transitive, hence an equivalence relation", carries its own ½ mark. Do not stop after the transitive step.
:::

```ng-derive
id: derive-equivalence-divisible
title: Prove a relation is an equivalence relation
prompt: Show that the relation $R=\{(a,b):a-b\text{ is divisible by }5\}$ on the set $\mathbb Z$ of integers is an equivalence relation.
time: 5
check: Reflexive: $a-a=0$ is divisible by 5, so $(a,a)\in R$ for every $a\in\mathbb Z$ | 1
check: Symmetric: $a-b=5k\Rightarrow b-a=5(-k)$, so $(b,a)\in R$ | 1
check: Transitive: $a-b=5k$, $b-c=5m\Rightarrow a-c=5(k+m)$, so $(a,c)\in R$; conclusion stated | 1
```

```ng-video
id: video-equivalence-three-tests
title: Equivalence Relations - Reflexive, Symmetric, and Transitive
youtube: https://www.youtube.com/watch?v=T6RUxvJR8i4
channel: Dr. Trefor Bazett
note: Pause before each test and say what it asks. Then prove on paper that "same remainder on division by 6" passes all three.
```

**In one breath:** Equivalence = reflexive + symmetric + transitive. If the rule says "same something", expect all three and then prove each.

## Classes: the set falls into heaps

*NCERT 1.2, text after Example 5 · Example 20*

An equivalence relation sorts its set. The **[[equivalence class|equivalence-class]]** of $a$ is everything related to $a$: $[a]=\{x\in A:(x,a)\in R\}$. In the last example the numbers 1 to 14 fall into four heaps, one for each remainder.

```ng-figure
id: ch01-heaps
title: Four heaps of the numbers 1 to 14
svg:
<svg viewBox="0 0 330 174" role="img" aria-label="The numbers 1 to 14 sorted into four heaps by their remainder on division by 4" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="20" y="11" width="188" height="32" rx="16" class="u uf" fill="currentColor" fill-opacity="0.14"/><text x="48" y="32" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">1</text><text x="92" y="32" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">5</text><text x="136" y="32" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">9</text><text x="180" y="32" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">13</text><text x="222" y="31" text-anchor="start" font-size="13" fill="currentColor" stroke="none">remainder 1</text><rect x="20" y="53" width="188" height="32" rx="16" fill="#E0B400" fill-opacity="0.28" stroke="#E0B400" stroke-width="2"/><text x="48" y="74" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">2</text><text x="92" y="74" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">6</text><text x="136" y="74" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">10</text><text x="180" y="74" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">14</text><text x="222" y="73" text-anchor="start" font-size="13" fill="currentColor" stroke="none">remainder 2</text><rect x="20" y="95" width="144" height="32" rx="16" class="u uf" fill="currentColor" fill-opacity="0.14"/><text x="48" y="116" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">3</text><text x="92" y="116" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">7</text><text x="136" y="116" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">11</text><text x="222" y="115" text-anchor="start" font-size="13" fill="currentColor" stroke="none">remainder 3</text><rect x="20" y="137" width="144" height="32" rx="16" class="u uf" fill="currentColor" fill-opacity="0.14"/><text x="48" y="158" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">4</text><text x="92" y="158" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">8</text><text x="136" y="158" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">12</text><text x="222" y="157" text-anchor="start" font-size="13" fill="currentColor" stroke="none">remainder 0</text></svg>
caption: Any member can name its heap: [2], [6], [10] and [14] are four names for the gold heap.
part: 316, 68 | The class [2] | 2, 6, 10, 14: any two of them differ by a multiple of 4.
part: 316, 131 | Two sizes | Heaps need not be equal: two have 4 members and two have 3.
```

```ng-draw
id: draw-heaps
title: Draw the four heaps
svg: ref: notes#ch01-heaps
time: 3
```

Two facts are always true. Every element lies in some heap, because $a\in[a]$. And two heaps are either identical or completely separate: one shared member would join them by a chain. Such a splitting is called a **[[partition]]**. It works backwards too: any splitting into heaps gives an equivalence relation, "in the same heap".

The grid of pairs shows it. For "both odd or both even" on 1 to 6, list the odd numbers first, and the scattered boxes close up into solid square blocks.

<figure class="fig" id="ch01-blocks">
<svg viewBox="0 0 336 174" role="img" aria-label="A checkerboard grid turns into two solid square blocks when odd numbers are listed before even ones" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="30" y="111" width="19" height="19" class="uf" fill="currentColor" fill-opacity="0.55" stroke-width="0.8"/><rect x="30" y="92" width="19" height="19" stroke-width="0.8"/><rect x="30" y="73" width="19" height="19" class="uf" fill="currentColor" fill-opacity="0.55" stroke-width="0.8"/><rect x="30" y="54" width="19" height="19" stroke-width="0.8"/><rect x="30" y="35" width="19" height="19" class="uf" fill="currentColor" fill-opacity="0.55" stroke-width="0.8"/><rect x="30" y="16" width="19" height="19" stroke-width="0.8"/><text x="39.5" y="144" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">1</text><text x="21" y="125" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">1</text><rect x="49" y="111" width="19" height="19" stroke-width="0.8"/><rect x="49" y="92" width="19" height="19" class="uf" fill="currentColor" fill-opacity="0.55" stroke-width="0.8"/><rect x="49" y="73" width="19" height="19" stroke-width="0.8"/><rect x="49" y="54" width="19" height="19" class="uf" fill="currentColor" fill-opacity="0.55" stroke-width="0.8"/><rect x="49" y="35" width="19" height="19" stroke-width="0.8"/><rect x="49" y="16" width="19" height="19" class="uf" fill="currentColor" fill-opacity="0.55" stroke-width="0.8"/><text x="58.5" y="144" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">2</text><text x="21" y="106" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">2</text><rect x="68" y="111" width="19" height="19" class="uf" fill="currentColor" fill-opacity="0.55" stroke-width="0.8"/><rect x="68" y="92" width="19" height="19" stroke-width="0.8"/><rect x="68" y="73" width="19" height="19" class="uf" fill="currentColor" fill-opacity="0.55" stroke-width="0.8"/><rect x="68" y="54" width="19" height="19" stroke-width="0.8"/><rect x="68" y="35" width="19" height="19" class="uf" fill="currentColor" fill-opacity="0.55" stroke-width="0.8"/><rect x="68" y="16" width="19" height="19" stroke-width="0.8"/><text x="77.5" y="144" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">3</text><text x="21" y="87" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">3</text><rect x="87" y="111" width="19" height="19" stroke-width="0.8"/><rect x="87" y="92" width="19" height="19" class="uf" fill="currentColor" fill-opacity="0.55" stroke-width="0.8"/><rect x="87" y="73" width="19" height="19" stroke-width="0.8"/><rect x="87" y="54" width="19" height="19" class="uf" fill="currentColor" fill-opacity="0.55" stroke-width="0.8"/><rect x="87" y="35" width="19" height="19" stroke-width="0.8"/><rect x="87" y="16" width="19" height="19" class="uf" fill="currentColor" fill-opacity="0.55" stroke-width="0.8"/><text x="96.5" y="144" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">4</text><text x="21" y="68" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">4</text><rect x="106" y="111" width="19" height="19" class="uf" fill="currentColor" fill-opacity="0.55" stroke-width="0.8"/><rect x="106" y="92" width="19" height="19" stroke-width="0.8"/><rect x="106" y="73" width="19" height="19" class="uf" fill="currentColor" fill-opacity="0.55" stroke-width="0.8"/><rect x="106" y="54" width="19" height="19" stroke-width="0.8"/><rect x="106" y="35" width="19" height="19" class="uf" fill="currentColor" fill-opacity="0.55" stroke-width="0.8"/><rect x="106" y="16" width="19" height="19" stroke-width="0.8"/><text x="115.5" y="144" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">5</text><text x="21" y="49" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">5</text><rect x="125" y="111" width="19" height="19" stroke-width="0.8"/><rect x="125" y="92" width="19" height="19" class="uf" fill="currentColor" fill-opacity="0.55" stroke-width="0.8"/><rect x="125" y="73" width="19" height="19" stroke-width="0.8"/><rect x="125" y="54" width="19" height="19" class="uf" fill="currentColor" fill-opacity="0.55" stroke-width="0.8"/><rect x="125" y="35" width="19" height="19" stroke-width="0.8"/><rect x="125" y="16" width="19" height="19" class="uf" fill="currentColor" fill-opacity="0.55" stroke-width="0.8"/><text x="134.5" y="144" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">6</text><text x="21" y="30" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">6</text><rect x="206" y="111" width="19" height="19" class="uf" fill="currentColor" fill-opacity="0.55" stroke-width="0.8"/><rect x="206" y="92" width="19" height="19" class="uf" fill="currentColor" fill-opacity="0.55" stroke-width="0.8"/><rect x="206" y="73" width="19" height="19" class="uf" fill="currentColor" fill-opacity="0.55" stroke-width="0.8"/><rect x="206" y="54" width="19" height="19" stroke-width="0.8"/><rect x="206" y="35" width="19" height="19" stroke-width="0.8"/><rect x="206" y="16" width="19" height="19" stroke-width="0.8"/><text x="215.5" y="144" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">1</text><text x="197" y="125" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">1</text><rect x="225" y="111" width="19" height="19" class="uf" fill="currentColor" fill-opacity="0.55" stroke-width="0.8"/><rect x="225" y="92" width="19" height="19" class="uf" fill="currentColor" fill-opacity="0.55" stroke-width="0.8"/><rect x="225" y="73" width="19" height="19" class="uf" fill="currentColor" fill-opacity="0.55" stroke-width="0.8"/><rect x="225" y="54" width="19" height="19" stroke-width="0.8"/><rect x="225" y="35" width="19" height="19" stroke-width="0.8"/><rect x="225" y="16" width="19" height="19" stroke-width="0.8"/><text x="234.5" y="144" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">3</text><text x="197" y="106" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">3</text><rect x="244" y="111" width="19" height="19" class="uf" fill="currentColor" fill-opacity="0.55" stroke-width="0.8"/><rect x="244" y="92" width="19" height="19" class="uf" fill="currentColor" fill-opacity="0.55" stroke-width="0.8"/><rect x="244" y="73" width="19" height="19" class="uf" fill="currentColor" fill-opacity="0.55" stroke-width="0.8"/><rect x="244" y="54" width="19" height="19" stroke-width="0.8"/><rect x="244" y="35" width="19" height="19" stroke-width="0.8"/><rect x="244" y="16" width="19" height="19" stroke-width="0.8"/><text x="253.5" y="144" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">5</text><text x="197" y="87" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">5</text><rect x="263" y="111" width="19" height="19" stroke-width="0.8"/><rect x="263" y="92" width="19" height="19" stroke-width="0.8"/><rect x="263" y="73" width="19" height="19" stroke-width="0.8"/><rect x="263" y="54" width="19" height="19" class="uf" fill="currentColor" fill-opacity="0.55" stroke-width="0.8"/><rect x="263" y="35" width="19" height="19" class="uf" fill="currentColor" fill-opacity="0.55" stroke-width="0.8"/><rect x="263" y="16" width="19" height="19" class="uf" fill="currentColor" fill-opacity="0.55" stroke-width="0.8"/><text x="272.5" y="144" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">2</text><text x="197" y="68" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">2</text><rect x="282" y="111" width="19" height="19" stroke-width="0.8"/><rect x="282" y="92" width="19" height="19" stroke-width="0.8"/><rect x="282" y="73" width="19" height="19" stroke-width="0.8"/><rect x="282" y="54" width="19" height="19" class="uf" fill="currentColor" fill-opacity="0.55" stroke-width="0.8"/><rect x="282" y="35" width="19" height="19" class="uf" fill="currentColor" fill-opacity="0.55" stroke-width="0.8"/><rect x="282" y="16" width="19" height="19" class="uf" fill="currentColor" fill-opacity="0.55" stroke-width="0.8"/><text x="291.5" y="144" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">4</text><text x="197" y="49" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">4</text><rect x="301" y="111" width="19" height="19" stroke-width="0.8"/><rect x="301" y="92" width="19" height="19" stroke-width="0.8"/><rect x="301" y="73" width="19" height="19" stroke-width="0.8"/><rect x="301" y="54" width="19" height="19" class="uf" fill="currentColor" fill-opacity="0.55" stroke-width="0.8"/><rect x="301" y="35" width="19" height="19" class="uf" fill="currentColor" fill-opacity="0.55" stroke-width="0.8"/><rect x="301" y="16" width="19" height="19" class="uf" fill="currentColor" fill-opacity="0.55" stroke-width="0.8"/><text x="310.5" y="144" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">6</text><text x="197" y="30" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">6</text><path d="M154,73H178" stroke="#E0B400" stroke-width="2.4"/><path d="M184.0,73.0L177.0,69.8L177.0,76.2Z" fill="#E0B400" stroke="none"/><text x="87" y="166" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">in counting order</text><text x="263" y="166" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">odds first, then evens</text></svg>
<figcaption>A shaded box is a pair in R. Each heap of k elements gives a k × k block, so it holds k² pairs.</figcaption>
</figure>

```ng-numerical
id: num-heap-pairs
title: How many pairs are in the relation?
question: On $A=\{1,2,\dots,{{N}}\}$, $a\,R\,b$ means $a$ and $b$ leave the same remainder when divided by {{m}}. How many ordered pairs does $R$ contain?
var: m | 3 | 6 | 1
var: k | 2 | 5 | 1
let: N = m*k
answer: m*k^2
dp: 0
tol: 0.01
step: Each of the {{m}} remainders has ${{N}}\div{{m}}={{k}}$ numbers.
step: A heap of {{k}} gives ${{k}}\times{{k}}={{k^2}}$ pairs.
step: Total $={{m}}\times{{k^2}}=$ **{{m*k^2:0}}**
```

```ng-video
id: video-equivalence-relations
title: 2.7.4 Equivalence Relations: Video
youtube: https://www.youtube.com/watch?v=s-E5T3igntw
channel: MIT OpenCourseWare
audience: admin
note: A university view of the same idea: an equivalence relation is "same value of some function", and its classes split the set. Afterwards, write the classes of "same remainder on division by 3" on $\{0,1,\dots,8\}$ on paper.
```

```ng-explain
id: explain-equivalence-class
prompt: In three lines, say what an equivalence class is and why two classes can never partly overlap.
lines: 3
```

**In one breath:** The class of $a$ is everything related to $a$. Classes never partly overlap, and together they cover the set.

## Heaps of points, lines and triangles

*NCERT Exercise 1.1, Q 11–14*

The same idea sorts shapes. Ask what the members share, and the class describes itself.

<figure class="fig" id="ch01-geometry-heaps">
<svg viewBox="0 0 344 176" role="img" aria-label="Circles round O, parallel lines, and similar triangles: three ways to sort by something the members share" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M14,80H112M62,132V26" stroke-width="1"/><circle cx="62" cy="80" r="14" class="u" stroke-width="1.6"/><circle cx="62" cy="80" r="40" class="u" stroke-width="1.6"/><circle cx="62" cy="80" r="27" stroke="#E0B400" stroke-width="2.6"/><circle cx="78.2" cy="58.4" r="3.6" fill="currentColor" stroke="none"/><text x="83" y="52" text-anchor="start" font-size="13" fill="currentColor" stroke="none">P</text><text x="62" y="154" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">same distance</text><text x="62" y="169" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">from O</text><path d="M122,120L162,40" class="u" stroke-width="1.6"/><path d="M139,120L179,40" class="u" stroke-width="1.6"/><path d="M156,120L196,40" stroke="#E0B400" stroke-width="2.6"/><path d="M173,120L213,40" class="u" stroke-width="1.6"/><path d="M190,120L230,40" class="u" stroke-width="1.6"/><text x="176" y="154" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">same direction</text><text x="176" y="169" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">y = 2x + c</text><path d="M248,120h32v-24Z" stroke="#E0B400" stroke-width="2.4"/><path d="M248,76h16v-12Z" stroke="#E0B400" stroke-width="2.4"/><path d="M296,120h12v-28.8Z" class="u" stroke-width="1.6"/><path d="M296,76h30v-10Z" class="u" stroke-width="1.6"/><text x="288" y="154" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">same shape</text><text x="288" y="169" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">3 : 4 : 5</text></svg>
<figcaption>Gold: one class in each. All points of one circle, one line out of a family of parallels, and triangles of one shape.</figcaption>
</figure>

- **Points at the same distance from O.** The class of $P(6,8)$ is every point at distance 10: the circle $x^2+y^2=100$.
- **Parallel lines.** Here a line counts as [[parallel]] to itself. The class of $y=2x+4$ is every line $y=2x+c$, with $c$ any real number.
- **Similar triangles.** Sides 3, 4, 5 and 6, 8, 10 are in one class, as $\frac63=\frac84=\frac{10}5$. Sides 5, 12, 13 are not.
- **Polygons with equally many sides.** The class of a right triangle is *all* triangles.

"Is perpendicular to" sorts nothing. If $l\perp m$ and $m\perp n$ in a plane, then $l\parallel n$, so the chain breaks each time.

```ng-fill
id: fill-name-the-class
title: Describe the class
cols: Relation | Class of | Is
row: same distance from O | $(5,12)$ | [[circle, radius 13]]
row: parallel | $y=3x-1$ | [[all $y=3x+c$]]
row: parallel | the $x$-axis | [[all $y=c$]]
row: same number of sides | a square | [[all quadrilaterals]]
```

**In one breath:** Find what the members share; the class is everything with that value. Circles, families of parallels and shapes are all classes.

## Relations on pairs: separate the letters

*NCERT Example 19*

The longest proofs use pairs from $\mathbb N\times\mathbb N$. The rule mixes four letters and hides the word "same". Move each pair's letters to its own side and it appears.

- $a+d=b+c$ becomes $a-b=c-d$: same **difference**.
- $ad=bc$ becomes $\dfrac ab=\dfrac cd$: same **ratio**.
- $a^2+d^2=b^2+c^2$ becomes $a^2-b^2=c^2-d^2$: same **difference of squares**.

```ng-figure
id: ch01-pair-classes
title: Classes of pairs, drawn as points
svg:
<svg viewBox="0 0 344 194" role="img" aria-label="Two grids of points. Left: slanting lines join pairs with the same difference. Right: rays from the corner join pairs with the same ratio" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M126,130L146,110" class="u" stroke-width="1.5"/><path d="M106,130L146,90" class="u" stroke-width="1.5"/><path d="M86,130L146,70" class="u" stroke-width="1.5"/><path d="M66,130L146,50" class="u" stroke-width="1.5"/><path d="M46,130L146,30" class="u" stroke-width="1.5"/><path d="M46,110L126,30" class="u" stroke-width="1.5"/><path d="M46,90L106,30" class="u" stroke-width="1.5"/><path d="M46,70L86,30" stroke="#E0B400" stroke-width="3"/><path d="M46,50L66,30" class="u" stroke-width="1.5"/><path d="M202,150L266,22" stroke="#E0B400" stroke-width="3"/><path d="M202,150L286,24" class="u" stroke-width="1.5"/><path d="M202,150L330,22" class="u" stroke-width="1.5"/><path d="M202,150L330,86" class="u" stroke-width="1.5"/><path d="M202,150L328,66" class="u" stroke-width="1.5"/><path d="M26,150H160M26,150V16" stroke-width="1.2"/><text x="46" y="165" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">1</text><text x="17" y="134" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">1</text><circle cx="46" cy="130" r="2.3" fill="currentColor" stroke="none"/><circle cx="46" cy="110" r="2.3" fill="currentColor" stroke="none"/><circle cx="46" cy="90" r="2.3" fill="currentColor" stroke="none"/><circle cx="46" cy="70" r="2.3" fill="currentColor" stroke="none"/><circle cx="46" cy="50" r="2.3" fill="currentColor" stroke="none"/><circle cx="46" cy="30" r="2.3" fill="currentColor" stroke="none"/><text x="66" y="165" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">2</text><text x="17" y="114" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">2</text><circle cx="66" cy="130" r="2.3" fill="currentColor" stroke="none"/><circle cx="66" cy="110" r="2.3" fill="currentColor" stroke="none"/><circle cx="66" cy="90" r="2.3" fill="currentColor" stroke="none"/><circle cx="66" cy="70" r="2.3" fill="currentColor" stroke="none"/><circle cx="66" cy="50" r="2.3" fill="currentColor" stroke="none"/><circle cx="66" cy="30" r="2.3" fill="currentColor" stroke="none"/><text x="86" y="165" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">3</text><text x="17" y="94" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">3</text><circle cx="86" cy="130" r="2.3" fill="currentColor" stroke="none"/><circle cx="86" cy="110" r="2.3" fill="currentColor" stroke="none"/><circle cx="86" cy="90" r="2.3" fill="currentColor" stroke="none"/><circle cx="86" cy="70" r="2.3" fill="currentColor" stroke="none"/><circle cx="86" cy="50" r="2.3" fill="currentColor" stroke="none"/><circle cx="86" cy="30" r="2.3" fill="currentColor" stroke="none"/><text x="106" y="165" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">4</text><text x="17" y="74" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">4</text><circle cx="106" cy="130" r="2.3" fill="currentColor" stroke="none"/><circle cx="106" cy="110" r="2.3" fill="currentColor" stroke="none"/><circle cx="106" cy="90" r="2.3" fill="currentColor" stroke="none"/><circle cx="106" cy="70" r="2.3" fill="currentColor" stroke="none"/><circle cx="106" cy="50" r="2.3" fill="currentColor" stroke="none"/><circle cx="106" cy="30" r="2.3" fill="currentColor" stroke="none"/><text x="126" y="165" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">5</text><text x="17" y="54" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">5</text><circle cx="126" cy="130" r="2.3" fill="currentColor" stroke="none"/><circle cx="126" cy="110" r="2.3" fill="currentColor" stroke="none"/><circle cx="126" cy="90" r="2.3" fill="currentColor" stroke="none"/><circle cx="126" cy="70" r="2.3" fill="currentColor" stroke="none"/><circle cx="126" cy="50" r="2.3" fill="currentColor" stroke="none"/><circle cx="126" cy="30" r="2.3" fill="currentColor" stroke="none"/><text x="146" y="165" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">6</text><text x="17" y="34" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">6</text><circle cx="146" cy="130" r="2.3" fill="currentColor" stroke="none"/><circle cx="146" cy="110" r="2.3" fill="currentColor" stroke="none"/><circle cx="146" cy="90" r="2.3" fill="currentColor" stroke="none"/><circle cx="146" cy="70" r="2.3" fill="currentColor" stroke="none"/><circle cx="146" cy="50" r="2.3" fill="currentColor" stroke="none"/><circle cx="146" cy="30" r="2.3" fill="currentColor" stroke="none"/><path d="M202,150H336M202,150V16" stroke-width="1.2"/><text x="222" y="165" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">1</text><text x="193" y="134" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">1</text><circle cx="222" cy="130" r="2.3" fill="currentColor" stroke="none"/><circle cx="222" cy="110" r="2.3" fill="currentColor" stroke="none"/><circle cx="222" cy="90" r="2.3" fill="currentColor" stroke="none"/><circle cx="222" cy="70" r="2.3" fill="currentColor" stroke="none"/><circle cx="222" cy="50" r="2.3" fill="currentColor" stroke="none"/><circle cx="222" cy="30" r="2.3" fill="currentColor" stroke="none"/><text x="242" y="165" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">2</text><text x="193" y="114" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">2</text><circle cx="242" cy="130" r="2.3" fill="currentColor" stroke="none"/><circle cx="242" cy="110" r="2.3" fill="currentColor" stroke="none"/><circle cx="242" cy="90" r="2.3" fill="currentColor" stroke="none"/><circle cx="242" cy="70" r="2.3" fill="currentColor" stroke="none"/><circle cx="242" cy="50" r="2.3" fill="currentColor" stroke="none"/><circle cx="242" cy="30" r="2.3" fill="currentColor" stroke="none"/><text x="262" y="165" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">3</text><text x="193" y="94" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">3</text><circle cx="262" cy="130" r="2.3" fill="currentColor" stroke="none"/><circle cx="262" cy="110" r="2.3" fill="currentColor" stroke="none"/><circle cx="262" cy="90" r="2.3" fill="currentColor" stroke="none"/><circle cx="262" cy="70" r="2.3" fill="currentColor" stroke="none"/><circle cx="262" cy="50" r="2.3" fill="currentColor" stroke="none"/><circle cx="262" cy="30" r="2.3" fill="currentColor" stroke="none"/><text x="282" y="165" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">4</text><text x="193" y="74" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">4</text><circle cx="282" cy="130" r="2.3" fill="currentColor" stroke="none"/><circle cx="282" cy="110" r="2.3" fill="currentColor" stroke="none"/><circle cx="282" cy="90" r="2.3" fill="currentColor" stroke="none"/><circle cx="282" cy="70" r="2.3" fill="currentColor" stroke="none"/><circle cx="282" cy="50" r="2.3" fill="currentColor" stroke="none"/><circle cx="282" cy="30" r="2.3" fill="currentColor" stroke="none"/><text x="302" y="165" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">5</text><text x="193" y="54" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">5</text><circle cx="302" cy="130" r="2.3" fill="currentColor" stroke="none"/><circle cx="302" cy="110" r="2.3" fill="currentColor" stroke="none"/><circle cx="302" cy="90" r="2.3" fill="currentColor" stroke="none"/><circle cx="302" cy="70" r="2.3" fill="currentColor" stroke="none"/><circle cx="302" cy="50" r="2.3" fill="currentColor" stroke="none"/><circle cx="302" cy="30" r="2.3" fill="currentColor" stroke="none"/><text x="322" y="165" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">6</text><text x="193" y="34" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">6</text><circle cx="322" cy="130" r="2.3" fill="currentColor" stroke="none"/><circle cx="322" cy="110" r="2.3" fill="currentColor" stroke="none"/><circle cx="322" cy="90" r="2.3" fill="currentColor" stroke="none"/><circle cx="322" cy="70" r="2.3" fill="currentColor" stroke="none"/><circle cx="322" cy="50" r="2.3" fill="currentColor" stroke="none"/><circle cx="322" cy="30" r="2.3" fill="currentColor" stroke="none"/><text x="96" y="186" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">same b − a: slanting lines</text><text x="268" y="186" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">same b ÷ a: rays</text></svg>
caption: Left, gold: the class of (2, 5), pairs with b = a + 3. Right, gold: the class of (1, 2), pairs with b = 2a. Each point lies on exactly one line of its kind.
part: 106, 16 | Class of (2, 5) | (1, 4), (2, 5), (3, 6) and so on for ever.
part: 238, 18 | Class of (1, 2) | (1, 2), (2, 4), (3, 6): one ratio, one ray.
```

:::skeleton Worked example: same ratio (5 marks)
*On $\mathbb N\times\mathbb N$, $(a,b)\,R\,(c,d)$ if and only if $ad=bc$. Show that $R$ is an equivalence relation.*

Reflexive: $ab=ba$, so $(a,b)\,R\,(a,b)$ [1]

Symmetric: let $(a,b)\,R\,(c,d)$. Then $ad=bc$, so $cb=da$, i.e. $(c,d)\,R\,(a,b)$ [1]

Transitive: let $(a,b)\,R\,(c,d)$ and $(c,d)\,R\,(e,f)$. Then $ad=bc$ and $cf=de$ [1]

Multiplying: $ad\cdot cf=bc\cdot de$. Since $c$ and $d$ are [[natural numbers|natural-number]], $cd\ne0$; cancel it to get $af=be$, i.e. $(a,b)\,R\,(e,f)$ [1½]

So $R$ is reflexive, symmetric and transitive: an equivalence relation [½]
:::

```ng-mnemonic
id: separate-the-letters
title: A relation on pairs with four letters
trick: **Give each pair its own side, and read the word SAME.**
meaning: $a+d=b+c$: same difference, $a-b=c-d$. To prove transitive, **add**.
meaning: $ad=bc$: same ratio, $\frac ab=\frac cd$. To prove transitive, **multiply**.
prompt: How do you see at once that $a+d=b+c$ gives an equivalence relation?
```

```ng-explain
id: explain-class-of-pair
prompt: $(a,b)\,R\,(c,d)$ means $a+d=b+c$ on $\mathbb N\times\mathbb N$. In three lines, separate the letters, say what is the same, and write the class of $(4,2)$.
lines: 3
answer: a − b = c − d, so related pairs have the same difference. For (4, 2) it is 2. The class is (3, 1), (4, 2), (5, 3), … : all (a, b) with a = b + 2.
```

**In one breath:** Put each pair on its own side to see what is the same. Add for sums, multiply for products, then cancel the middle pair.

## Two equivalence relations together

*NCERT Example 18*

Let $R_1$ and $R_2$ both be equivalence relations on $A$. Keep only the pairs in both, $R_1\cap R_2$. Every property survives.

- **Reflexive:** $(a,a)$ is in $R_1$ and in $R_2$, so it is in both.
- **Symmetric:** if $(a,b)$ is in both, each relation gives $(b,a)$.
- **Transitive:** if $(a,b)$ and $(b,c)$ are in both, each relation gives $(a,c)$.

With "same remainder on division by 2" and "same remainder on division by 3", both together say "same remainder on division by 6".

The **union** can fail. Take the same two relations. $(1,3)$ is in the first and $(3,6)$ is in the second, but 1 and 6 differ by 5, which neither 2 nor 3 divides. The chain breaks.

```ng-fill
id: fill-both-or-either
title: Both, or either?
cols: Property | R₁ ∩ R₂ | R₁ ∪ R₂
row: Reflexive | [[yes]] | [[yes]]
row: Symmetric | [[yes]] | [[yes]]
row: Transitive | [[yes]] | [[may fail]]
```

**In one breath:** The intersection of two equivalence relations is an equivalence relation. The union may break the chain.

## Functions: how many arrows land here?

*NCERT 1.3 · Definitions 5, 6, 7 · Fig 1.2 · Example 7*

A [[function]] $f:A\to B$ sends each element of $A$ (the [[domain]]) to exactly one element of $B$ (the [[codomain]]). So exactly one arrow *leaves* each input. Nothing is promised about how many arrows *land* on each element of $B$. That is what the new words describe.

- **[[One-one|one-one-function]] (injective):** **at most one** arrow lands on each. Different inputs, different outputs. Otherwise $f$ is **[[many-one|many-one-function]]**.
- **[[Onto|onto-function]] (surjective):** **at least one** lands on each. The [[range]] is the whole codomain.
- **[[Bijective]]:** **exactly one** lands on each.

<figure class="fig" id="ch01-arrow-diagrams">
<svg viewBox="0 0 336 300" role="img" aria-label="Four arrow diagrams: one-one only, onto only, both, and neither" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="36" cy="60" rx="20" ry="50"/><ellipse cx="124" cy="60" rx="20" ry="50"/><path d="M42.0,33.4L113.1,26.6" class="u" stroke-width="1.8"/><path d="M118.0,26.1L110.8,23.6L111.4,29.9Z" class="uf" fill="currentColor" stroke="none"/><path d="M41.9,59.2L113.1,49.9" class="u" stroke-width="1.8"/><path d="M118.1,49.3L110.7,47.1L111.5,53.3Z" class="uf" fill="currentColor" stroke="none"/><path d="M41.9,85.0L113.1,73.3" class="u" stroke-width="1.8"/><path d="M118.1,72.5L110.7,70.5L111.7,76.7Z" class="uf" fill="currentColor" stroke="none"/><circle cx="36" cy="34" r="3.6" fill="currentColor" stroke="none"/><circle cx="36" cy="60" r="3.6" fill="currentColor" stroke="none"/><circle cx="36" cy="86" r="3.6" fill="currentColor" stroke="none"/><circle cx="124" cy="25.5" r="3.6" fill="currentColor" stroke="none"/><circle cx="124" cy="48.5" r="3.6" fill="currentColor" stroke="none"/><circle cx="124" cy="71.5" r="3.6" fill="currentColor" stroke="none"/><circle cx="124" cy="94.5" r="4.4" fill="#E0B400" stroke="none"/><text x="80" y="128" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">one-one, not onto</text><text x="80" y="143" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">one left out</text><ellipse cx="212" cy="60" rx="20" ry="50"/><ellipse cx="300" cy="60" rx="20" ry="50"/><path d="M218.0,26.1L289.1,32.9" stroke="#E0B400" stroke-width="2.4"/><path d="M294.0,33.4L287.4,29.6L286.8,35.9Z" fill="#E0B400" stroke="none"/><path d="M217.9,47.5L289.1,35.8" stroke="#E0B400" stroke-width="2.4"/><path d="M294.1,35.0L286.7,33.0L287.7,39.2Z" fill="#E0B400" stroke="none"/><path d="M217.9,70.7L289.1,61.4" class="u" stroke-width="1.8"/><path d="M294.1,60.8L286.7,58.6L287.5,64.8Z" class="uf" fill="currentColor" stroke="none"/><path d="M218.0,93.9L289.1,87.1" class="u" stroke-width="1.8"/><path d="M294.0,86.6L286.8,84.1L287.4,90.4Z" class="uf" fill="currentColor" stroke="none"/><circle cx="212" cy="25.5" r="3.6" fill="currentColor" stroke="none"/><circle cx="212" cy="48.5" r="3.6" fill="currentColor" stroke="none"/><circle cx="212" cy="71.5" r="3.6" fill="currentColor" stroke="none"/><circle cx="212" cy="94.5" r="3.6" fill="currentColor" stroke="none"/><circle cx="300" cy="34" r="3.6" fill="currentColor" stroke="none"/><circle cx="300" cy="60" r="3.6" fill="currentColor" stroke="none"/><circle cx="300" cy="86" r="3.6" fill="currentColor" stroke="none"/><text x="256" y="128" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">onto, not one-one</text><text x="256" y="143" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">one is shared</text><ellipse cx="36" cy="210" rx="20" ry="50"/><ellipse cx="124" cy="210" rx="20" ry="50"/><path d="M41.8,185.7L113.5,206.9" class="u" stroke-width="1.8"/><path d="M118.2,208.3L112.4,203.3L110.6,209.3Z" class="uf" fill="currentColor" stroke="none"/><path d="M41.8,208.3L113.5,187.1" class="u" stroke-width="1.8"/><path d="M118.2,185.7L110.6,184.7L112.4,190.7Z" class="uf" fill="currentColor" stroke="none"/><path d="M42.0,236.0L113.0,236.0" class="u" stroke-width="1.8"/><path d="M118.0,236.0L111.0,232.8L111.0,239.2Z" class="uf" fill="currentColor" stroke="none"/><circle cx="36" cy="184" r="3.6" fill="currentColor" stroke="none"/><circle cx="36" cy="210" r="3.6" fill="currentColor" stroke="none"/><circle cx="36" cy="236" r="3.6" fill="currentColor" stroke="none"/><circle cx="124" cy="184" r="3.6" fill="currentColor" stroke="none"/><circle cx="124" cy="210" r="3.6" fill="currentColor" stroke="none"/><circle cx="124" cy="236" r="3.6" fill="currentColor" stroke="none"/><text x="80" y="278" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">both: bijective</text><text x="80" y="293" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">exactly one each</text><ellipse cx="212" cy="210" rx="20" ry="50"/><ellipse cx="300" cy="210" rx="20" ry="50"/><path d="M218.0,184.0L289.0,184.0" stroke="#E0B400" stroke-width="2.4"/><path d="M294.0,184.0L287.0,180.8L287.0,187.2Z" fill="#E0B400" stroke="none"/><path d="M217.8,208.3L289.5,187.1" stroke="#E0B400" stroke-width="2.4"/><path d="M294.2,185.7L286.6,184.7L288.4,190.7Z" fill="#E0B400" stroke="none"/><path d="M217.8,234.3L289.5,213.1" class="u" stroke-width="1.8"/><path d="M294.2,211.7L286.6,210.7L288.4,216.7Z" class="uf" fill="currentColor" stroke="none"/><circle cx="212" cy="184" r="3.6" fill="currentColor" stroke="none"/><circle cx="212" cy="210" r="3.6" fill="currentColor" stroke="none"/><circle cx="212" cy="236" r="3.6" fill="currentColor" stroke="none"/><circle cx="300" cy="184" r="3.6" fill="currentColor" stroke="none"/><circle cx="300" cy="210" r="3.6" fill="currentColor" stroke="none"/><circle cx="300" cy="236" r="4.4" fill="#E0B400" stroke="none"/><text x="256" y="278" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">neither</text><text x="256" y="293" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">one shared, one left out</text></svg>
<figcaption>Gold marks the trouble: an element nobody reaches, or one that two inputs share. All four kinds exist.</figcaption>
</figure>

```ng-draw
id: draw-arrow-diagrams
title: Draw the four arrow diagrams
svg: ref: notes#ch01-arrow-diagrams
time: 4
```

```ng-mnemonic
id: one-one-onto-arrows
title: One-one or onto? Look at the arrows
trick: One-one: **no sharing**. Onto: **no one left out**.
meaning: **One-one:** no two arrows land on the same element of the codomain.
meaning: **Onto:** no element of the codomain is left without an arrow, so range = codomain.
prompt: In an arrow diagram, how do you spot one-one and onto?
```

Roll numbers show the gap between the two. No two students of a class share one, so student → roll number is one-one. As a function into $\mathbb N$ it is not onto: in a class of 50, nobody has number 51.

```ng-video
id: video-onto-one-one
title: Surjective (onto) and injective (one-to-one) functions | Linear Algebra | Khan Academy
youtube: https://www.youtube.com/watch?v=xKNX8BUWR0g
channel: Khan Academy
note: Watch the arrow pictures, not the linear-algebra words. Then draw one arrow diagram on paper for each case: one-one only, onto only, both, neither.
```

```ng-fill
id: fill-arrows-landing
title: Arrows landing on each element of B
cols: Arrows landing | Name
row: 1, 1, 1, 0 | [[one-one, not onto]]
row: 2, 1, 1 | [[onto, not one-one]]
row: 1, 1, 1, 1 | [[bijective]]
row: 3, 0 | [[neither]]
```

**In one breath:** At most one arrow on each: one-one. At least one: onto. Exactly one: bijective.

## Read it from the graph

*NCERT Figs 1.3, 1.4 · Example 11*

On a graph, "how many arrows land on $y$?" becomes "how many times does the horizontal line at height $y$ meet the curve?"

<figure class="fig" id="ch01-horizontal-lines">
<svg viewBox="0 0 344 186" role="img" aria-label="Horizontal lines across three curves: x cubed is met once by every line, x squared twice, once or never, 2 to the x once or never" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M8,80H104M56,16V142" stroke-width="1"/><path d="M14.0,139.0L16.1,130.5L18.2,123.0L20.3,116.2L22.4,110.2L24.5,104.9L26.6,100.2L28.7,96.2L30.8,92.7L32.9,89.8L35.0,87.4L37.1,85.4L39.2,83.8L41.3,82.5L43.4,81.6L45.5,80.9L47.6,80.5L49.7,80.2L51.8,80.1L53.9,80.0L56.0,80.0L58.1,80.0L60.2,79.9L62.3,79.8L64.4,79.5L66.5,79.1L68.6,78.4L70.7,77.5L72.8,76.2L74.9,74.6L77.0,72.6L79.1,70.2L81.2,67.3L83.3,63.8L85.4,59.8L87.5,55.1L89.6,49.8L91.7,43.8L93.8,37.0L95.9,29.5L98.0,21.0" class="u" stroke-width="2.2"/><path d="M10,47H102" stroke="#E0B400" stroke-width="2"/><circle cx="90.614" cy="47" r="3.4" fill="currentColor" stroke="none"/><path d="M10,102H102" stroke="#E0B400" stroke-width="2"/><circle cx="25.7619" cy="102" r="3.4" fill="currentColor" stroke="none"/><text x="56" y="162" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">y = x³</text><text x="56" y="178" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">always 1</text><path d="M124,110H220M172,16V142" stroke-width="1"/><path d="M131.5,18.9L133.5,27.8L135.6,36.2L137.6,44.2L139.6,51.7L141.6,58.7L143.7,65.3L145.7,71.5L147.7,77.2L149.7,82.4L151.8,87.2L153.8,91.5L155.8,95.4L157.8,98.8L159.8,101.8L161.9,104.3L163.9,106.4L165.9,107.9L167.9,109.1L170.0,109.8L172.0,110.0L174.0,109.8L176.1,109.1L178.1,107.9L180.1,106.4L182.1,104.3L184.2,101.8L186.2,98.8L188.2,95.4L190.2,91.5L192.2,87.2L194.3,82.4L196.3,77.2L198.3,71.5L200.3,65.3L202.4,58.7L204.4,51.7L206.4,44.2L208.4,36.2L210.5,27.8L212.5,18.9" class="u" stroke-width="2.2"/><path d="M126,56H218" stroke="#E0B400" stroke-width="2"/><circle cx="140.823" cy="56" r="3.4" fill="currentColor" stroke="none"/><circle cx="203.177" cy="56" r="3.4" fill="currentColor" stroke="none"/><path d="M126,110H218" stroke="#E0B400" stroke-width="2"/><circle cx="172" cy="110" r="3.4" fill="currentColor" stroke="none"/><path d="M126,128H218" stroke="#E0B400" stroke-width="2"/><text x="172" y="162" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">y = x²</text><text x="172" y="178" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">2, 1 or 0</text><path d="M240,110H336M288,16V142" stroke-width="1"/><path d="M243.0,106.8L244.8,106.5L246.6,106.2L248.3,105.8L250.1,105.5L251.9,105.1L253.7,104.7L255.5,104.2L257.2,103.7L259.0,103.2L260.8,102.6L262.6,102.0L264.4,101.3L266.2,100.5L267.9,99.7L269.7,98.8L271.5,97.9L273.3,96.8L275.1,95.7L276.8,94.5L278.6,93.1L280.4,91.7L282.2,90.1L284.0,88.4L285.8,86.6L287.5,84.6L289.3,82.4L291.1,80.0L292.9,77.4L294.7,74.6L296.4,71.6L298.2,68.3L300.0,64.7L301.8,60.8L303.6,56.6L305.3,52.1L307.1,47.1L308.9,41.7L310.7,35.8L312.5,29.5L314.2,22.5" class="u" stroke-width="2.2"/><path d="M242,58H334" stroke="#E0B400" stroke-width="2"/><circle cx="303" cy="58" r="3.4" fill="currentColor" stroke="none"/><path d="M242,128.2H334" stroke="#E0B400" stroke-width="2"/><text x="288" y="162" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">y = 2ˣ</text><text x="288" y="178" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">1 or 0</text></svg>
<figcaption>As functions from ℝ to ℝ: x³ is bijective, x² is neither one-one nor onto, and 2ˣ is one-one but not onto.</figcaption>
</figure>

```ng-graph
id: graph-horizontal-line
title: Slide the line and count the meetings
x: input x | -3 | 3
y: height | -4 | 6
curve: f(x) = x² | x^2
curve: the line at height k | k
slider: k | height $k$ | -3 | 5 | 1 | 4
preset: two inputs | k=4
preset: one input | k=0
preset: no input | k=-2
note: At $k=4$ two inputs share an output, so $f$ is not one-one. At $k=-2$ nothing lands, so $f:\mathbb R\to\mathbb R$ is not onto.
```

A curve that only rises, or only falls, meets each line at most once. So it is one-one: $x^3$, $2^x$ and $3-4x$ are examples.

:::tip The graph finds the answer, the algebra proves it
A sketch tells you which way to argue. The marks are for the written argument or the counter-example.
:::

```ng-fill
id: fill-line-count
title: What do the counts say? (ℝ to ℝ)
cols: Every line meets the curve | So f is
row: exactly once | [[bijective]]
row: once or never | [[one-one, not onto]]
row: once, twice or three times | [[onto, not one-one]]
```

**In one breath:** Each horizontal line at most once: one-one. Each line in the codomain at least once: onto.

## Proving one-one and onto

*NCERT Examples 8, 9 · Exercise 1.2, Q 7, 10*

```ng-steps
id: steps-one-one-onto
title: Showing a function is one-one and onto
step: **One-one:** take $f(x_1)=f(x_2)$ for $x_1,x_2$ in the domain.
step: Simplify until you reach $x_1=x_2$. Write: "so $f$ is one-one".
step: **Onto:** take any $y$ in the codomain and put $y=f(x)$.
step: Solve for $x$ in terms of $y$ and check that this $x$ lies in the domain.
step: Write: "every $y$ has a pre-image, so range = codomain and $f$ is onto". To disprove either, one counter-example is enough.
```

:::skeleton Worked example: show a function is bijective (3 marks)
*Show that $f:\mathbb R-\{4\}\to\mathbb R-\{2\}$, $f(x)=\dfrac{2x+1}{x-4}$, is one-one and onto.*

One-one: let $f(x_1)=f(x_2)$. Then

$$(2x_1+1)(x_2-4)=(2x_2+1)(x_1-4)$$

Cancelling $2x_1x_2$ and $-4$: $-8x_1+x_2=-8x_2+x_1$, so $9x_1=9x_2$ and $x_1=x_2$. So $f$ is one-one [1½]

Onto: let $y\in\mathbb R-\{2\}$. Solving $y=\dfrac{2x+1}{x-4}$ gives

$$x=\frac{4y+1}{y-2}$$

It is real because $y\ne2$. It is never 4, as that needs $4y+1=4y-8$. So every $y$ has a [[pre-image]] in the domain and $f$ is onto [1]

Hence $f$ is bijective [½]
:::

Why are just those two numbers removed? At $x=4$ the formula breaks. And $y=2$ is the one height it never reaches. Take each away and the match is perfect.

```ng-numerical
id: num-pre-image
title: Find the pre-image
question: $f:\mathbb R-\{ {{b}} \}\to\mathbb R-\{ {{a}} \}$ is given by $f(x)=\dfrac{ {{a}}x+1}{x-{{b}} }$. Which $x$ has $f(x)={{y}}$?
var: a | 2 | 5 | 1
var: b | 1 | 6 | 1
var: d | 1 | 4 | 1
let: y = a+d
answer: (b*y+1)/d
dp: 2
tol: 1
step: ${{y}}(x-{{b}})={{a}}x+1$
step: ${{y}}x-{{a}}x={{b*y}}+1$, so ${{d}}x={{b*y+1}}$
step: $x=$ **{{(b*y+1)/d:2}}**
```

**In one breath:** One-one: from $f(x_1)=f(x_2)$ reach $x_1=x_2$. Onto: take any $y$, solve for $x$, and check that $x$ is in the domain.

## Functions with two rules

*NCERT Examples 10, 12 · Exercise 1.2, Q 9*

When odd and even inputs follow different rules, two inputs could collide in three ways: both odd, both even, or one of each. The mixed case is the one students leave out.

:::skeleton Worked example: a swap (3 marks)
*$f:\mathbb Z\to\mathbb Z$ is given by $f(n)=n+3$ if $n$ is even and $f(n)=n-3$ if $n$ is odd. Show that $f$ is one-one and onto.*

Even $n$ gives odd $f(n)$, and odd $n$ gives even $f(n)$. So if $f(n_1)=f(n_2)$, then $n_1,n_2$ are both even or both odd [½]

Both even: $n_1+3=n_2+3$. Both odd: $n_1-3=n_2-3$. Each gives $n_1=n_2$: one-one [1]

Onto: take any $y\in\mathbb Z$. If $y$ is odd, $y-3$ is even and $f(y-3)=y$. If $y$ is even, $y+3$ is odd and $f(y+3)=y$ [1]

So $f$ is one-one and onto [½]
:::

<figure class="fig" id="ch01-swap-pairs">
<svg viewBox="0 0 344 192" role="img" aria-label="Numbers on a line: 0 and 3, 2 and 5, 4 and 7 swap places" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><text x="32" y="112" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">−1</text><text x="64" y="112" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">0</text><text x="96" y="112" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">1</text><text x="128" y="112" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">2</text><text x="160" y="112" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">3</text><text x="192" y="112" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">4</text><text x="224" y="112" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">5</text><text x="256" y="112" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">6</text><text x="288" y="112" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">7</text><path d="M66.5,92.9Q112.0,36.0 154.4,89.0" class="u" stroke-width="1.8"/><path d="M157.5,92.9L155.6,85.4L150.7,89.4Z" class="uf" fill="currentColor" stroke="none"/><path d="M130.5,92.9Q176.0,36.0 218.4,89.0" class="u" stroke-width="1.8"/><path d="M221.5,92.9L219.6,85.4L214.7,89.4Z" class="uf" fill="currentColor" stroke="none"/><path d="M194.5,92.9Q240.0,36.0 282.4,89.0" class="u" stroke-width="1.8"/><path d="M285.5,92.9L283.6,85.4L278.7,89.4Z" class="uf" fill="currentColor" stroke="none"/><path d="M157.5,121.1Q112.0,178.0 69.6,125.0" stroke="#E0B400" stroke-width="2.4"/><path d="M66.5,121.1L68.4,128.6L73.3,124.6Z" fill="#E0B400" stroke="none"/><path d="M221.5,121.1Q176.0,178.0 133.6,125.0" stroke="#E0B400" stroke-width="2.4"/><path d="M130.5,121.1L132.4,128.6L137.3,124.6Z" fill="#E0B400" stroke="none"/><path d="M285.5,121.1Q240.0,178.0 197.6,125.0" stroke="#E0B400" stroke-width="2.4"/><path d="M194.5,121.1L196.4,128.6L201.3,124.6Z" fill="#E0B400" stroke="none"/><text x="172" y="30" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">even n → n + 3</text><text x="172" y="182" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">odd n → n − 3</text><circle cx="0" cy="0" r="0" fill="currentColor" stroke="none"/></svg>
<figcaption>The numbers change places in pairs: 0 with 3, 2 with 5, 4 with 7. Everyone gets exactly one arrow.</figcaption>
</figure>

Another pair of rules behaves differently. Let $g:\mathbb N\to\mathbb N$ with $g(n)=\dfrac n2$ for even $n$ and $g(n)=\dfrac{n+3}2$ for odd $n$. Then $g(1)=2=g(4)$, so $g$ is not one-one. But $g(2y)=y$ for every $y$, so $g$ is onto.

```ng-fill
id: fill-two-rules
title: Follow the two rules
cols: Question | Answer
row: $f(10)$ and $f(13)$ | [[13 and 10]]
row: Pre-image of 8 under $f$ | [[11]]
row: Two pre-images of 5 under $g$ | [[10 and 7]]
```

**In one breath:** Check same-kind and mixed inputs. For onto, give a pre-image for odd $y$ and for even $y$.

## Same rule, different sets

*NCERT Exercise 1.2, Q 1, 2*

A function is a rule **and** two sets. Change a set and the verdict can change.

- $x^2$ from $\mathbb R$ to $\mathbb R$: neither. $2$ and $-2$ share 4; nothing gives $-1$.
- $x^2$ from $\mathbb N$ to $\mathbb N$: one-one, since the negatives are gone. Not onto: 2 is not a perfect square.
- $x^2$ from $\mathbb R$ to $[0,\infty)$: onto, not one-one.
- $x^2$ from $[0,\infty)$ to $[0,\infty)$: bijective.

:::tip Onto depends on the codomain
Read the sets in $f:A\to B$ before you decide. A smaller domain helps one-one. A smaller codomain helps onto.
:::

```ng-fill
id: fill-one-one-onto
title: One-one? Onto?
cols: Function | One-one? | Onto?
row: $x^3$, $\mathbb R\to\mathbb R$ | [[yes]] | [[yes]]
row: $x^3$, $\mathbb Z\to\mathbb Z$ | [[yes]] | [[no: 2 is not a cube]]
row: $2x$, $\mathbb N\to\mathbb N$ | [[yes]] | [[no: 3 has no pre-image]]
row: $\frac1x$, $\mathbb R-\{0\}$ to itself | [[yes]] | [[yes]]
row: $\frac1x$, $\mathbb N\to\mathbb R-\{0\}$ | [[yes]] | [[no: 2 needs $x=\frac12$]]
```

**In one breath:** The rule alone decides nothing. Look at the domain for one-one and at the codomain for onto.

## Three graphs worth knowing by sight

*NCERT Exercise 1.2, Q 3, 4, 5*

The modulus function, the [[greatest integer function|greatest-integer-function]] and the [[signum function|signum-function]] are all neither one-one nor onto from $\mathbb R$ to $\mathbb R$. Each needs two counter-examples.

<figure class="fig" id="ch01-three-graphs">
<svg viewBox="0 0 344 186" role="img" aria-label="Graphs of modulus x, greatest integer of x and signum of x" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M8,80H104M56,18V140" stroke-width="1"/><path d="M12,36L56,80L100,36" class="u" stroke-width="2.4"/><text x="56" y="162" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">|x|</text><text x="56" y="178" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">range [0, ∞)</text><path d="M124,80H220M172,18V140" stroke-width="1"/><path d="M128,124H147" class="u" stroke-width="2.6"/><circle cx="128" cy="124" r="3.2" class="uf" fill="currentColor" stroke="none"/><circle cx="150" cy="124" r="3" class="u" stroke-width="1.4"/><path d="M150,102H169" class="u" stroke-width="2.6"/><circle cx="150" cy="102" r="3.2" class="uf" fill="currentColor" stroke="none"/><circle cx="172" cy="102" r="3" class="u" stroke-width="1.4"/><path d="M172,80H191" class="u" stroke-width="2.6"/><circle cx="172" cy="80" r="3.2" class="uf" fill="currentColor" stroke="none"/><circle cx="194" cy="80" r="3" class="u" stroke-width="1.4"/><path d="M194,58H213" class="u" stroke-width="2.6"/><circle cx="194" cy="58" r="3.2" class="uf" fill="currentColor" stroke="none"/><circle cx="216" cy="58" r="3" class="u" stroke-width="1.4"/><text x="172" y="162" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">[x]</text><text x="172" y="178" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">range ℤ</text><path d="M240,80H336M288,18V140" stroke-width="1"/><path d="M240,108H285M291,52H336" class="u" stroke-width="2.6"/><circle cx="288" cy="108" r="3" class="u"/><circle cx="288" cy="52" r="3" class="u"/><circle cx="288" cy="80" r="3.8" fill="#E0B400" stroke="none"/><text x="300" y="48" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">1</text><text x="300" y="113" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">−1</text><text x="288" y="162" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">signum</text><text x="288" y="178" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">range {−1, 0, 1}</text></svg>
<figcaption>[x] is the greatest integer less than or equal to x, so [−1.5] = −2. Signum gives only the sign: 1, 0 or −1.</figcaption>
</figure>

```ng-fill
id: fill-three-graphs
title: Two counter-examples each
cols: Function | Not one-one | Not onto
row: $\lvert x\rvert$ | [[3 and −3 both give 3]] | [[−1 is never reached]]
row: $[x]$ | [[1.2 and 1.7 both give 1]] | [[0.5 is never reached]]
row: signum | [[2 and 7 both give 1]] | [[5 is never reached]]
```

**In one breath:** For $|x|$, $[x]$ and signum, name two inputs with one output, and one real number that is never an output.

## Finite sets: one-one means onto

*NCERT Examples 13, 14 and the remark after them*

Let $f$ go from a set of $n$ elements to itself.

- If $f$ is one-one, the $n$ inputs have $n$ different outputs. There are only $n$ places, so all are used: $f$ is onto.
- If $f$ is onto, all $n$ places are used by $n$ arrows. None can spare a second arrow: $f$ is one-one.

Six coats on six pegs, one coat a peg: no peg is empty. This is the [[pigeonhole principle|pigeonhole-principle]] at work.

For an infinite set the argument collapses. On $\mathbb N$, $f(n)=n+1$ is one-one but misses 1. And $f(n)=2n$ is one-one but misses every odd number. This difference is so deep that it can serve as the *definition* of an infinite set.

```ng-video
id: video-infinite-hotel
title: The Infinite Hotel Paradox - Jeff Dekofsky
youtube: https://www.youtube.com/watch?v=Uj3_KqkI9Zo
channel: TED-Ed
note: Stop after the full hotel takes in one bus. Write the two functions used, n → n + 1 and n → 2n, and say of each: one-one? onto?
```

```ng-fill
id: fill-finite-infinite
title: Finite or infinite?
cols: Function | One-one? | Onto?
row: $\{1,2,3,4\}$ to itself, no two outputs equal | [[yes]] | [[yes, it must be]]
row: $n+1$, $\mathbb N\to\mathbb N$ | [[yes]] | [[no: 1 is missed]]
row: $n+1$, $\mathbb Z\to\mathbb Z$ | [[yes]] | [[yes]]
```

**In one breath:** On a finite set, one-one and onto come together. On an infinite set one can hold without the other.

## Where the two questions meet

*NCERT Example 21*

Take any function $f:X\to Y$, and call $a$ and $b$ related when $f(a)=f(b)$. The rule says "same output". So it is an equivalence relation:

- $f(a)=f(a)$;
- $f(a)=f(b)$ gives $f(b)=f(a)$;
- $f(a)=f(b)$ and $f(b)=f(c)$ give $f(a)=f(c)$.

Its classes are the heaps of inputs that share an output.

<figure class="fig" id="ch01-same-output">
<svg viewBox="0 0 320 198" role="img" aria-label="Inputs with the same square sit in one heap; each heap goes to its own output" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="28" y="16" width="96" height="30" rx="15" class="u uf" fill="currentColor" fill-opacity="0.14"/><text x="76" y="37" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">{−3, 3}</text><path d="M130.0,32.0L243.0,32.0" class="u" stroke-width="1.8"/><path d="M248.0,32.0L241.0,28.9L241.0,35.1Z" class="uf" fill="currentColor" stroke="none"/><circle cx="270" cy="32" r="14"/><text x="270" y="37" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">9</text><rect x="28" y="56" width="96" height="30" rx="15" class="u uf" fill="currentColor" fill-opacity="0.14"/><text x="76" y="77" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">{−2, 2}</text><path d="M130.0,72.0L243.0,72.0" class="u" stroke-width="1.8"/><path d="M248.0,72.0L241.0,68.8L241.0,75.2Z" class="uf" fill="currentColor" stroke="none"/><circle cx="270" cy="72" r="14"/><text x="270" y="77" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">4</text><rect x="28" y="96" width="96" height="30" rx="15" class="u uf" fill="currentColor" fill-opacity="0.14"/><text x="76" y="117" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">{−1, 1}</text><path d="M130.0,112.0L243.0,112.0" class="u" stroke-width="1.8"/><path d="M248.0,112.0L241.0,108.8L241.0,115.2Z" class="uf" fill="currentColor" stroke="none"/><circle cx="270" cy="112" r="14"/><text x="270" y="117" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">1</text><rect x="28" y="136" width="96" height="30" rx="15" class="u uf" fill="currentColor" fill-opacity="0.14"/><text x="76" y="157" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">{0}</text><path d="M130.0,152.0L243.0,152.0" class="u" stroke-width="1.8"/><path d="M248.0,152.0L241.0,148.8L241.0,155.2Z" class="uf" fill="currentColor" stroke="none"/><circle cx="270" cy="152" r="14"/><text x="270" y="157" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">0</text><text x="76" y="190" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">heaps of inputs</text><text x="270" y="190" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">outputs</text><text x="189" y="24" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">x²</text></svg>
<figcaption>f(x) = x² on the integers from −3 to 3. Seven inputs, four heaps, four outputs.</figcaption>
</figure>

So the two questions are one. *What do they share?* An output. *How many arrows land here?* As many as the heap has members. And $f$ is one-one exactly when every heap holds a single element.

```ng-fill
id: fill-same-output
title: Heaps made by a function
cols: Function | One heap
row: number of pages of a book | [[all books of 200 pages]]
row: remainder of an integer on division by 3 | [[…, −2, 1, 4, 7, …]]
row: distance of a point from O | [[one circle]]
row: a one-one function | [[a single element]]
```

**In one breath:** "Same output" is always an equivalence relation. Its classes are the heaps of inputs that share an output.

## Counting relations

*NCERT Examples 23, 24 · Miscellaneous Exercise, Q 6, 7*

Think of the grid. A set of $n$ elements gives $n^2$ boxes, and a relation shades some of them.

```ng-figure
id: ch01-pair-grid
title: Sixteen boxes for four elements
svg:
<svg viewBox="0 0 336 190" role="img" aria-label="A four by four grid of pairs with its diagonal, the six boxes above it and the six below it" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="46" y="114" width="34" height="34" fill="#E0B400" fill-opacity="0.55" stroke-width="1"/><rect x="46" y="80" width="34" height="34" class="uf" fill="currentColor" fill-opacity="0.35" stroke-width="1"/><rect x="46" y="46" width="34" height="34" class="uf" fill="currentColor" fill-opacity="0.35" stroke-width="1"/><rect x="46" y="12" width="34" height="34" class="uf" fill="currentColor" fill-opacity="0.35" stroke-width="1"/><text x="63" y="164" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">1</text><text x="36" y="136" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">1</text><rect x="80" y="114" width="34" height="34"  stroke-width="1"/><rect x="80" y="80" width="34" height="34" fill="#E0B400" fill-opacity="0.55" stroke-width="1"/><rect x="80" y="46" width="34" height="34" class="uf" fill="currentColor" fill-opacity="0.35" stroke-width="1"/><rect x="80" y="12" width="34" height="34" class="uf" fill="currentColor" fill-opacity="0.35" stroke-width="1"/><text x="97" y="164" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">2</text><text x="36" y="102" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">2</text><rect x="114" y="114" width="34" height="34"  stroke-width="1"/><rect x="114" y="80" width="34" height="34"  stroke-width="1"/><rect x="114" y="46" width="34" height="34" fill="#E0B400" fill-opacity="0.55" stroke-width="1"/><rect x="114" y="12" width="34" height="34" class="uf" fill="currentColor" fill-opacity="0.35" stroke-width="1"/><text x="131" y="164" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">3</text><text x="36" y="68" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">3</text><rect x="148" y="114" width="34" height="34"  stroke-width="1"/><rect x="148" y="80" width="34" height="34"  stroke-width="1"/><rect x="148" y="46" width="34" height="34"  stroke-width="1"/><rect x="148" y="12" width="34" height="34" fill="#E0B400" fill-opacity="0.55" stroke-width="1"/><text x="165" y="164" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">4</text><text x="36" y="34" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">4</text><text x="208" y="40" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">above: 6 boxes</text><text x="208" y="82" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">diagonal: 4 boxes</text><text x="208" y="124" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">below: 6 copies</text><text x="114" y="182" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">first element a</text></svg>
caption: Reflexive: the gold diagonal is forced and 12 boxes are free. Symmetric: choose the diagonal and the boxes above it; those below are copies.
part: 97, 97 | The diagonal | Reflexive needs all of these: no choice.
part: 63, 63 | Above the diagonal | Symmetric: choose freely here.
part: 165, 131 | Below the diagonal | Symmetric: these must copy the boxes above.
```

- All relations: every box free, $2^{n^2}$.
- Reflexive: the diagonal is fixed, $2^{n^2-n}$.
- Symmetric: diagonal and upper half free, $2^{\frac{n(n+1)}2}$.

For equivalence relations, count the ways to split the set into heaps. Three elements have five.

<figure class="fig" id="ch01-five-splits">
<svg viewBox="0 0 344 104" role="img" aria-label="The five ways to split 1, 2, 3 into heaps" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="38" cy="31" r="10.5" class="u uf" fill="currentColor" fill-opacity="0.14" stroke-width="1.3"/><circle cx="25" cy="54" r="10.5" class="u uf" fill="currentColor" fill-opacity="0.14" stroke-width="1.3"/><circle cx="51" cy="54" r="10.5" class="u uf" fill="currentColor" fill-opacity="0.14" stroke-width="1.3"/><text x="38" y="35.5" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">1</text><text x="25" y="58.5" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">2</text><text x="51" y="58.5" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">3</text><text x="38" y="96" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">3 pairs</text><rect x="74.8" y="32.0" width="47.4" height="21" rx="10.5" transform="rotate(119.5 98.5 42.5)" class="u uf" fill="currentColor" fill-opacity="0.14" stroke-width="1.3"/><circle cx="118" cy="54" r="10.5" class="u uf" fill="currentColor" fill-opacity="0.14" stroke-width="1.3"/><text x="105" y="35.5" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">1</text><text x="92" y="58.5" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">2</text><text x="118" y="58.5" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">3</text><text x="105" y="96" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">5 pairs</text><rect x="154.8" y="32.0" width="47.4" height="21" rx="10.5" transform="rotate(60.5 178.5 42.5)" class="u uf" fill="currentColor" fill-opacity="0.14" stroke-width="1.3"/><circle cx="159" cy="54" r="10.5" class="u uf" fill="currentColor" fill-opacity="0.14" stroke-width="1.3"/><text x="172" y="35.5" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">1</text><text x="159" y="58.5" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">2</text><text x="185" y="58.5" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">3</text><text x="172" y="96" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">5 pairs</text><rect x="215.5" y="43.5" width="47.0" height="21" rx="10.5" transform="rotate(0.0 239.0 54.0)" class="u uf" fill="currentColor" fill-opacity="0.14" stroke-width="1.3"/><circle cx="239" cy="31" r="10.5" class="u uf" fill="currentColor" fill-opacity="0.14" stroke-width="1.3"/><text x="239" y="35.5" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">1</text><text x="226" y="58.5" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">2</text><text x="252" y="58.5" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">3</text><text x="239" y="96" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">5 pairs</text><circle cx="306" cy="45" r="28" stroke="#E0B400" stroke-width="2" fill="#E0B400" fill-opacity="0.2"/><text x="306" y="35.5" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">1</text><text x="293" y="58.5" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">2</text><text x="319" y="58.5" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">3</text><text x="306" y="96" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">9 pairs</text></svg>
<figcaption>The five equivalence relations on {1, 2, 3}. In exactly two of them, 1 and 2 share a heap.</figcaption>
</figure>

```ng-numerical
id: num-count-relations
title: Count the relations
question: Set $A$ has {{m}} elements and set $B$ has {{n}} elements. How many relations are there from $A$ to $B$?
var: m | 2 | 3 | 1
var: n | 2 | 4 | 1
answer: 2^(m*n)
dp: 0
tol: 0.01
step: $A\times B$ has ${{m}}\times{{n}}={{m*n}}$ ordered pairs.
step: A relation is any subset of $A\times B$, so the number of relations is $2^{\,{{m*n}}\,}=$ **{{2^(m*n):0}}**
```

**In one breath:** Count the free boxes and raise 2 to that number. Count equivalence relations as splittings into heaps: 5 for three elements.

## Counting functions

*NCERT Example 22 · Miscellaneous Exercise, Q 4*

Let $A$ have $m$ elements and $B$ have $n$. Each input chooses one output, so there are $n\times n\times\cdots=n^m$ functions. For one-one functions, each input must avoid the outputs already taken.

:::formula Counting functions from $A$ ($m$ elements) to $B$ ($n$ elements)
All functions: $n^m$<br>
One-one: $n(n-1)\cdots(n-m+1)$ if $n\ge m$, otherwise $0$<br>
Bijections from $A$ to itself: $m!$
:::

From 3 elements to 4 there are $4^3=64$ functions and $4\times3\times2=24$ one-one functions, but none is onto: three arrows cannot reach four places. From 3 elements to 2 there are $2^3=8$, and the two constant ones miss a place, so $8-2=6$ are onto. A set of $m$ elements has $m!$ onto functions to itself ([[factorial]]), because there onto means one-one.

```ng-fill
id: fill-counting
title: Counting results to know cold
cols: What is counted | Number
row: Relations on a set with $n$ elements | [[$2^{n^2}$]]
row: Reflexive relations on a set with $n$ elements | [[$2^{n^2-n}$]]
row: Functions from $A$ ($m$ elements) to $B$ ($n$ elements) | [[$n^m$]]
row: One-one functions from $A$ to $B$, $n\ge m$ | [[$n(n-1)\cdots(n-m+1)$]]
row: Bijections from a set with $m$ elements to itself | [[$m!$]]
row: Equivalence relations on $\{1,2,3\}$ | [[5]]
```

**In one breath:** $n^m$ functions; choose different outputs one at a time for one-one; $m!$ bijections of a set to itself.

## Equal functions, and sums that spoil

*NCERT Examples 25, 26 · Miscellaneous Exercise, Q 5*

Two functions are **equal** when they have the same domain and codomain and agree at every input. Their formulas may look different. On $\{0,1\}$, $x^2$ and $x$ are equal functions. On $\{0,1,2\}$ they are not, because $4\ne2$.

Adding can destroy a good property. On $\mathbb N$, $f(x)=x$ is onto, but $f+f$ gives $2x$, which misses the odd numbers. On $\mathbb R$, $x$ and $-x$ are both one-one, but their sum is 0 everywhere: every input shares one output.

The book's section 1.4, composition of functions and invertible functions, is **not in syllabus** for 2026–27.

```ng-fill
id: fill-equal-functions
title: Equal or not?
cols: Functions | Domain | Equal?
row: $x^3$ and $x$ | $\{-1,0,1\}$ | [[yes]]
row: $x^3$ and $x$ | $\{0,1,2\}$ | [[no: 8 and 2]]
row: $\lvert x\rvert$ and $x$ | $\mathbb N$ | [[yes]]
row: $\lvert x\rvert$ and $x$ | $\mathbb Z$ | [[no: at $-1$]]
```

**In one breath:** Equal functions agree at every input. The sum of two one-one functions need not be one-one, and the sum of two onto functions need not be onto.

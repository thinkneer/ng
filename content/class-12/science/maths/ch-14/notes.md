# Activities · Relations and functions on a board

Ten of your marks in Maths come from **activities**: small experiments with paper, wire, nails and thread. You do ten in the year, write them in a file, and then talk about them. This page has the first four. They need one board, eight wires and some string, and they turn two hard words of Ch 1, [[equivalence relation|equivalence-relation]] and [[onto|onto-function]], into things you can touch.

:::tip You need from earlier
- **[[Reflexive]], [[symmetric]], [[transitive]]:** Ch 1.
- **[[One-one|one-one-function]] and [[onto|onto-function]] functions:** Ch 1.
- **[[Parallel]] and [[perpendicular]] lines:** Class 9.
- **[[Ordered pair|ordered-pair]]:** (a, b) and (b, a) are different (Class 11).
:::

## One board of eight wires

**You need:** a piece of plywood or thick cardboard, white paper, eight straight wires (thin sticks also work), nails, a set square.

Paste the paper on the board. Fix the wires so that some are parallel, some are perpendicular and at least one is neither. Check every pair with the set square, not by eye. Then name them l₁ to l₈. This one board serves two activities.

```ng-figure
id: act-board
title: Eight lines on one board
svg:
<svg viewBox="0 0 340 220" role="img" aria-label="Eight straight wires nailed on a board, some parallel, some perpendicular" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="10" y="10" width="320" height="200" rx="4"/><path d="M30,50L150,50" stroke-width="2.6"/><circle cx="30" cy="50" r="2.6" fill="currentColor" stroke="none"/><circle cx="150" cy="50" r="2.6" fill="currentColor" stroke="none"/><path d="M30,90L150,90" stroke-width="2.6"/><circle cx="30" cy="90" r="2.6" fill="currentColor" stroke="none"/><circle cx="150" cy="90" r="2.6" fill="currentColor" stroke="none"/><path d="M30,130L150,130" stroke-width="2.6"/><circle cx="30" cy="130" r="2.6" fill="currentColor" stroke="none"/><circle cx="150" cy="130" r="2.6" fill="currentColor" stroke="none"/><path d="M110,38L110,152" class="u" stroke-width="2.4"/><circle cx="110" cy="38" r="2.6" fill="currentColor" stroke="none"/><circle cx="110" cy="152" r="2.6" fill="currentColor" stroke="none"/><path d="M190,110L250,50" stroke-width="2.6"/><circle cx="190" cy="110" r="2.6" fill="currentColor" stroke="none"/><circle cx="250" cy="50" r="2.6" fill="currentColor" stroke="none"/><path d="M250,150L310,90" stroke-width="2.6"/><circle cx="250" cy="150" r="2.6" fill="currentColor" stroke="none"/><circle cx="310" cy="90" r="2.6" fill="currentColor" stroke="none"/><path d="M200,50L264,114" class="u" stroke-width="2.4"/><circle cx="200" cy="50" r="2.6" fill="currentColor" stroke="none"/><circle cx="264" cy="114" r="2.6" fill="currentColor" stroke="none"/><path d="M40,195L200,172" stroke-width="2.6"/><circle cx="40" cy="195" r="2.6" fill="currentColor" stroke="none"/><circle cx="200" cy="172" r="2.6" fill="currentColor" stroke="none"/><text x="160" y="54" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">l₁</text><text x="160" y="94" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">l₂</text><text x="160" y="134" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">l₃</text><text x="110" y="30" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">l₄</text><text x="256" y="48" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">l₅</text><text x="192" y="46" text-anchor="end" font-size="12.5" fill="currentColor" stroke="none">l₆</text><text x="314" y="86" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">l₇</text><text x="210" y="176" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">l₈</text></svg>
caption: Our board. Yours may look different: what matters is that you list your own pairs from it.
part: 50, 70 | Three parallel wires | l₁, l₂ and l₃ point the same way.
part: 110, 110 | l₄ | Perpendicular to l₁, l₂ and l₃.
part: 280, 120 | l₅ and l₇ | Parallel to each other.
part: 244, 94 | l₆ | Perpendicular to l₅ and to l₇.
part: 90, 188 | l₈ | A loner: parallel and perpendicular to none of them.
```

```ng-draw
id: draw-act-board
title: Draw the board for your file
svg: ref: notes#act-board
time: 4
```

Take **L** as the [[set]] of these eight lines. A [[relation]] on L is only a list of ordered pairs. So the whole activity is honest book-keeping: which pairs are in, and which are out?

```ng-fill
id: act-board-pairs
title: Read the board
cols: Pair | Parallel or perpendicular?
row: l₁ and l₃ | [[parallel]]
row: l₄ and l₂ | [[perpendicular]]
row: l₅ and l₆ | [[perpendicular]]
row: l₅ and l₇ | [[parallel]]
row: l₈ and l₁ | [[neither]]
```

**In one breath:** Fix eight wires, test each pair with a set square, name them, and write the list of pairs before you say anything about the relation.

## Perpendicular: symmetric only

**Aim (Activity 1).** To verify that R = {(l, m) : l ⊥ m} on the lines of the board is symmetric but neither reflexive nor transitive.

Ask three questions and answer each from the board.

1. **Reflexive?** Is l₁ perpendicular to itself? A line makes an angle of 0° with itself, so no. One failure is enough.
2. **Symmetric?** l₁ ⊥ l₄. Turn the board and look from l₄: it is perpendicular to l₁ too. An angle of 90° does not care which line you name first.
3. **Transitive?** l₁ ⊥ l₄ and l₄ ⊥ l₂. Is l₁ ⊥ l₂? Look at them: they are **parallel**.

The third answer holds on every flat board, not only on ours. Two lines that are both perpendicular to a third are parallel to each other. So in a plane transitivity fails each time it is tested.

:::formula Slopes behind Activity 1
$$m_1m_4=-1,\quad m_4m_2=-1$$
$$\Rightarrow\ m_1=m_2$$

Equal [[slopes|slope]] mean parallel, not perpendicular. (Both lines need a slope: take the board turned a little.)
:::

:::tip No needs one pair, yes needs all
To show that a property **fails**, one pair from the board is a full proof: it is a [[counterexample]]. To show that it **holds**, you must argue for every pair. The wires suggest it; the reason proves it.
:::

```ng-fill
id: act-perp-table
title: Observation table, Activity 1
cols: Look at | What you write
row: l₄ and itself | [[(l₄, l₄) ∉ R, so not reflexive]]
row: l₆ ⊥ l₅. Is l₅ ⊥ l₆? | [[yes, and this happens for every pair: symmetric]]
row: l₅ ⊥ l₆ and l₆ ⊥ l₇ | [[l₅ ∥ l₇, so (l₅, l₇) ∉ R: not transitive]]
row: How many ordered pairs are in R? | [[10: five pairs, each written both ways]]
```

**In one breath:** Perpendicular works both ways, never with itself, and two steps of it bring you to parallel.

## Parallel: an equivalence relation

**Aim (Activity 2).** To verify that R = {(l, m) : l ∥ m} on the same lines is an equivalence relation.

Use the same board. Here a line is taken as parallel to itself, because it points the same way as itself. Write that sentence in your file: the whole reflexive part rests on it.

Symmetric is easy again. For transitive, use a chain: l₁ ∥ l₂ and l₂ ∥ l₃, and the set square shows l₁ ∥ l₃. All three point one way, so the property cannot break.

Now comes the best part, which many files leave out. Sort the eight wires into heaps of "same direction".

```ng-fill
id: act-heaps
title: The heaps are the equivalence classes
cols: Heap | Wires in it
row: Same direction as l₁ | [[l₁, l₂, l₃]]
row: Same direction as l₄ | [[l₄ alone]]
row: Same direction as l₅ | [[l₅, l₇]]
row: Same direction as l₆ | [[l₆ alone]]
row: Same direction as l₈ | [[l₈ alone]]
```

Each heap is an [[equivalence class|equivalence-class]]. No wire is in two heaps, and no wire is left out. Every equivalence relation cuts its set into heaps like this, and "direction" is the name of what the members share.

Inside a heap of $n$ wires every ordered pair is in R, so the heap gives $n^2$ pairs.

```ng-numerical
id: act-pairs-count
title: Count the pairs in R
question: On another board the parallel wires make heaps of {{a}}, {{b}} and {{c}} wires. How many ordered pairs are in R (parallel, a line being parallel to itself)?
var: a | 2 | 5 | 1
var: b | 2 | 4 | 1
var: c | 1 | 3 | 1
answer: a^2+b^2+c^2
unit: pairs
dp: 0
tol: 0.1
step: A heap of n wires gives n × n ordered pairs.
step: ${{a}}^2+{{b}}^2+{{c}}^2=$ **{{a^2+b^2+c^2}}**
```

```ng-compare
id: act-perp-vs-par
title: One board, two relations
cols: ⊥ | ∥
row: Reflexive | no | yes
row: Sym­metric | yes | yes
row: Transitive | no | yes
```

```ng-mnemonic
id: act-dost
title: Which one is the equivalence relation?
trick: **P**arallel **P**asses all three
meaning: Parallel lines are like classmates: I am in my own class, you are in mine if I am in yours, and a classmate of a classmate is a classmate.
meaning: Perpendicular passes only the middle test, symmetry.
prompt: Which relation on lines is an equivalence relation, ∥ or ⊥?
```

**In one breath:** "Parallel" passes all three tests, so it sorts the wires into heaps that share one direction.

## Onto, but not one-one

**Aim (Activity 3).** To demonstrate a [[function]] which is not one-one but is onto.

**You need:** cardboard, two strips, nails, string. Fix four nails on the left strip and name them 1, 2, 3, 4. This is the [[domain]] X. Fix three nails on the right strip, a, b, c: this is the [[codomain]] Y. Tie **exactly one** string from every nail on the left. That rule makes it a function.

```ng-figure
id: act-onto
title: Two strings meet at a
svg:
<svg viewBox="0 0 320 190" role="img" aria-label="Strings from four nails to three nails; every nail on the right is reached" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="70" y="20" width="26" height="160" rx="4" class="uf" fill-opacity="0.18"/><rect x="224" y="20" width="26" height="160" rx="4" class="uf" fill-opacity="0.18"/><path d="M83,40L237,40" stroke="#E0B400" stroke-width="3"/><path d="M83,80L237,40" stroke="#E0B400" stroke-width="3"/><path d="M83,120L237,100" stroke-width="2.6"/><path d="M83,160L237,160" stroke-width="2.6"/><circle cx="83" cy="40" r="3.6" fill="currentColor" stroke="none"/><text x="50" y="44" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">1</text><circle cx="83" cy="80" r="3.6" fill="currentColor" stroke="none"/><text x="50" y="84" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">2</text><circle cx="83" cy="120" r="3.6" fill="currentColor" stroke="none"/><text x="50" y="124" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">3</text><circle cx="83" cy="160" r="3.6" fill="currentColor" stroke="none"/><text x="50" y="164" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">4</text><circle cx="237" cy="40" r="3.6" fill="currentColor" stroke="none"/><text x="272" y="44" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">a</text><circle cx="237" cy="100" r="3.6" fill="currentColor" stroke="none"/><text x="272" y="104" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">b</text><circle cx="237" cy="160" r="3.6" fill="currentColor" stroke="none"/><text x="272" y="164" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">c</text><text x="83" y="14" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">X</text><text x="237" y="14" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">Y</text></svg>
caption: Four nails, three partners. Somebody has to share.
part: 118, 40 | String from 1 | Ends at a.
part: 176, 56 | String from 2 | Also ends at a: so not one-one.
part: 237, 70 | Nail on the right | Every nail in Y has a string, so the function is onto.
```

```ng-draw
id: draw-act-onto
title: Draw the string diagram
svg: ref: notes#act-onto
time: 3
```

Read the board from each side. From the **left**, two different nails share the partner a, so it is not one-one. From the **right**, no nail is bare: each of a, b, c has a [[pre-image]], so it is onto.

Could you retie the strings to make it one-one? No. Four strings on three nails always leave two together. That is a fact about counting, not about your knots.

```ng-explain
id: act-why-share
prompt: Your examiner says, "Tie the four strings again so that the function becomes one-one." What do you answer?
lines: 2
answer: It cannot be done. There are four elements in X and only three in Y, so at least two strings must end at the same nail.
```

**In one breath:** Look from the left for sharing (one-one) and from the right for bare nails (onto).

## One-one, but not onto

**Aim (Activity 4).** To demonstrate a function which is one-one but not onto.

Turn the numbers round: three nails on the left, four on the right. Tie the strings to three different nails.

```ng-figure
id: act-oneone
title: One nail stays bare
svg:
<svg viewBox="0 0 320 190" role="img" aria-label="Strings from three nails to four nails; one nail on the right has no string" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="70" y="20" width="26" height="160" rx="4" class="uf" fill-opacity="0.18"/><rect x="224" y="20" width="26" height="160" rx="4" class="uf" fill-opacity="0.18"/><path d="M83,40L237,40" stroke-width="2.6"/><path d="M83,100L237,120" stroke-width="2.6"/><path d="M83,160L237,160" stroke-width="2.6"/><circle cx="83" cy="40" r="3.6" fill="currentColor" stroke="none"/><text x="50" y="44" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">a</text><circle cx="83" cy="100" r="3.6" fill="currentColor" stroke="none"/><text x="50" y="104" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">b</text><circle cx="83" cy="160" r="3.6" fill="currentColor" stroke="none"/><text x="50" y="164" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">c</text><circle cx="237" cy="40" r="3.6" fill="currentColor" stroke="none"/><text x="272" y="44" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">1</text><circle cx="237" cy="80" r="3.6" fill="currentColor" stroke="none"/><text x="272" y="84" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">2</text><circle cx="237" cy="120" r="3.6" fill="currentColor" stroke="none"/><text x="272" y="124" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">3</text><circle cx="237" cy="160" r="3.6" fill="currentColor" stroke="none"/><text x="272" y="164" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">4</text><text x="83" y="14" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">X</text><text x="237" y="14" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">Y</text><circle cx="237" cy="80.0" r="9" stroke="#E0B400" stroke-width="2.6"/></svg>
caption: No sharing, but 2 has no string. The gold ring marks it.
part: 160, 40 | String from a | Ends at 1, and nobody else does.
part: 160, 160 | String from c | Ends at 4.
part: 216, 80 | The bare nail | 2 is in the codomain but not in the range: not onto.
```

```ng-draw
id: draw-act-oneone
title: Draw it, and ring the bare nail
svg: ref: notes#act-oneone
time: 3
```

The [[range]] is {1, 3, 4} and the codomain is {1, 2, 3, 4}. **Onto** means that these two are equal. Here they are not.

There is a nice repair. Pull out the bare nail 2 and the same strings now make a one-one **and** onto function, a [[bijective]] one. Nothing about the strings changed, only the codomain. This is exactly what Ch 2 does when it cuts down $\sin x$ so that $\sin^{-1}x$ can exist.

In how many ways could you have tied the strings? The first has every nail to choose from, the next has one fewer, and so on.

```ng-numerical
id: act-count-oneone
title: Count the one-one ties
question: Three nails on the left and {{n}} on the right. In how many ways can you tie the strings so that the function is one-one?
var: n | 3 | 7 | 1
answer: n*(n-1)*(n-2)
unit: ways
dp: 0
tol: 0.1
step: Choices: {{n}} for the first string, then {{n-1}}, then {{n-2}}.
step: ${{n}}\times{{n-1}}\times{{n-2}}=$ **{{n*(n-1)*(n-2)}}**
```

```ng-mnemonic
id: act-left-right
title: Which side do I check?
trick: **L**eft: **L**onely partners? **R**ight: **R**eached?
meaning: Left side: does each string have a partner all to itself? Then one-one.
meaning: Right side: is every nail reached? Then onto.
prompt: Which side of the string board tells you whether a function is onto?
```

```ng-derive
id: act-proof-parallel
title: Prove what the board suggests
prompt: Prove on paper that R = {(l, m) : l ∥ m} on all lines of a plane is an equivalence relation, and name the class of the line y = 2x + 4.
time: 5
check: Reflexive: every line has the same direction as itself, so (l, l) ∈ R | 1
check: Symmetric: l ∥ m gives m ∥ l, so (m, l) ∈ R | 1
check: Transitive: l ∥ m and m ∥ n give l ∥ n, so (l, n) ∈ R | 1
check: The class is all lines y = 2x + c, c any real number | 1
```

**In one breath:** No two strings share, one nail is bare: one-one but not onto, and pulling out the bare nail makes it both.

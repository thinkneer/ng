# Ch 9 · Propositions and their Converses

A friend says, "If you wake up early, you score well." You know someone who wakes at five and still scores badly, so the claim is shaky. Another says, "Everyone who scores well wakes up early." That is a different claim, even though it uses the same words. Mathematics is careful about exactly this: **what a sentence claims, what it does not claim, and how to show it is true or false.** One question runs through the chapter: **if X gives Y, does Y give X?**

:::tip You need from earlier
- **Factors and multiples** (Class 6–7): 36 = 4 × 9, so 4 and 9 are factors of 36.
- **Prime and composite numbers** (Class 6): 13 is prime; 15 = 3 × 5 is composite.
- **Congruent triangles** (Class 7): SSS, SAS, ASA and RHS; angle sum 180°.
- **The Baudhāyana–Pythagoras theorem** (Class 7–8): in a right triangle, $a^2+b^2=c^2$.
:::

**Where this goes next:** every theorem from now on comes with its converse. Class 10 Chapter 6, *Triangles*, proves the basic proportionality theorem and then its converse; Class 10 Chapter 10, *Circles*, does the same with tangents; Class 11 gives logic a chapter of its own.

## Why mathematicians check both ways

People have argued about what follows from what for as long as they have argued. Around 350 BCE Aristotle wrote down rules for which conclusions follow from which statements. About fifty years later, Euclid's *Elements* showed the habit this chapter teaches: prove a theorem, then ask whether it works backwards.

<aside class="discovery"><span class="discovery__kicker">Discovery · Alexandria, about 300 BCE</span><b class="discovery__title">Euclid ends Book I with a converse</b><p>The first book of Euclid's <i>Elements</i> builds up, step by step, to the theorem on the squares of the sides of a right triangle (Proposition 47). Its very last result, Proposition 48, is the converse: if the squares on two sides add up to the square on the third, the angle between those two sides is a right angle.</p><p class="discovery__why"><b>Why it matters here:</b> you will prove the same converse in this chapter, with the same idea of building a second triangle.</p></aside>

The habit matters outside mathematics too. A good screening test is positive for every person who has a certain infection, yet a positive result does not always mean infection: some healthy people test positive as well. "Infected, so positive" and "positive, so infected" are two different sentences, and only careful thinking keeps them apart.

```ng-explain
id: early-riser
prompt: In two lines, say how "If you wake up early, you score well" differs from "Everyone who scores well wakes up early."
lines: 2
answer: The first starts from early risers and says they all score well. The second starts from good scorers and says they all rose early. One can be true while the other is false.
```

**In one breath:** A claim and its reverse are different claims. Mathematicians, from Euclid on, prove a result and then ask separately whether it also works backwards.

## Propositions: sentences that are true or false

A **[[proposition]]** is a sentence that is either true or false, though we may not yet know which. "15 is a multiple of 5" is a true proposition. "15 is a multiple of 4" is a false one; it is still a proposition, because it makes a clear claim we can check.

Not every sentence is a proposition. A question ("Is 7 prime?"), an order ("Draw a triangle.") or a feeling ("What a lovely sum!") claims nothing, so it can be neither true nor false. A sentence like "$x+3=7$" is not a proposition yet either: it is true when $x=4$ and false otherwise, so it becomes one only once we know $x$.

The chapter opens with a fact about triangles you met earlier: **if two sides of a triangle are equal, then the angles opposite those sides are equal.** This is a true proposition; it is the isosceles triangle theorem.

```ng-fill
id: is-it-a-proposition
title: Proposition or not?
cols: Sentence | Proposition? | True or false?
row: 91 is a prime number. | [[yes]] | [[false: 91 = 7 × 13]]
row: Find the factors of 24. | [[no: an order]] | —
row: Every square has four equal sides. | [[yes]] | [[true]]
row: Is 0 an even number? | [[no: a question]] | —
row: The angles of a triangle add up to 200°. | [[yes]] | [[false: 180°]]
```

**In one breath:** A proposition makes a claim that is either true or false. Questions, orders and exclamations are not propositions; a false claim still is one.

## If X, then Y: the converse swaps the parts

Many propositions have the shape **"if X, then Y"**. X is the **[[hypothesis]]**, the part you start from; Y is the **[[conclusion]]**, the part that follows. We also write it as **"X [[implies]] Y"**.

Swap the two parts and you get a new proposition, **"if Y, then X"**: the **[[converse]]** of the first.

- Proposition: if two sides of a triangle are equal, then the angles opposite them are equal.
- Converse: if two angles of a triangle are equal, then the sides opposite them are equal.

The question of the chapter is now sharp: **if a proposition is true, must its converse be true?** Picture "if X, then Y" as one region sitting **inside** another: everything that is X is also Y. The converse asks whether everything that is Y is also X, and that is a different question.

```ng-figure
id: if-then-regions
title: "If X, then Y" as one region inside another
svg:
<svg viewBox="0 0 320 200" role="img" aria-label="The multiples of 6 drawn as a circle inside the larger region of the multiples of 3; numbers like 9 lie in the larger region only; 7 lies outside both" fill="none" stroke="currentColor" stroke-width="1.5"><ellipse cx="160" cy="108" rx="140" ry="82" class="u" stroke-width="2"/><circle cx="208" cy="112" r="56" stroke="#E0B400" stroke-width="2.5"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="208" y="100">multiples of 6</text><text x="208" y="120">6, 12, 18, …</text><text x="90" y="82">multiples of 3</text><text x="90" y="104">3, 9, 15, …</text><text x="298" y="16">7, 10, …</text></g></svg>
caption: Every multiple of 6 lies inside the multiples of 3, so "if a multiple of 6, then a multiple of 3" is true. The converse fails at 9, 15, …
part: 208, 152 | X inside Y | Every multiple of 6 lies inside: "if a multiple of 6, then a multiple of 3" is true.
part: 90, 140 | Where the converse fails | 9, 15, … are multiples of 3 but not of 6: counterexamples to the converse.
part: 282, 44 | Outside both | 7 is neither, and tells us nothing.
```

```ng-mnemonic
id: if-given-then-prove
title: The two parts of a proposition
trick: **If = Given, Then = To prove.**
meaning: In a proof, the "if" part is what you are given and the "then" part is what you must show.
meaning: The converse swaps them: the old "To prove" becomes the new "Given".
prompt: In "if X, then Y", which part is given and which must be proved?
```

```ng-fill
id: write-the-converse
title: Write the converse
cols: Proposition | Converse
row: If a number ends in 0, it is even. | [[If a number is even, it ends in 0.]]
row: If a triangle is equilateral, its angles are all 60°. | [[If a triangle's angles are all 60°, it is equilateral.]]
row: If it is a Sunday, the school is shut. | [[If the school is shut, it is a Sunday.]]
```

**In one breath:** "If X, then Y" (X implies Y) starts from the hypothesis X and gives the conclusion Y. Its converse, "if Y, then X", swaps the parts and must be checked on its own.

## The isosceles triangle, both ways

You proved the isosceles triangle theorem in an earlier class. Is its converse true too? Take a triangle ABC with $\angle B=\angle C$. We want to show $AB=AC$. The trick is to draw the **[[altitude]]** from A: the perpendicular AD to BC.

```ng-figure
id: isosceles-altitude
title: Proving the converse with an altitude
svg:
<svg viewBox="0 0 300 200" role="img" aria-label="Triangle ABC with angle B equal to angle C and the altitude AD drawn to BC" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M150,24 L60,170 L240,170 Z" class="u" stroke-width="2"/><path d="M150,24 L150,170" stroke="#E0B400" stroke-width="2.5" stroke-dasharray="6 4"/><path d="M150,160 H160 V170" stroke-width="1.2"/><path d="M82,170 A22,22 0 0 0 71.5,151.3"/><path d="M228.5,151.3 A22,22 0 0 0 218,170"/><g fill="currentColor" stroke="none" font-size="13" text-anchor="middle"><text x="150" y="16">A</text><text x="50" y="182">B</text><text x="250" y="182">C</text><text x="150" y="190">D</text><text x="96" y="164" font-size="11">x</text><text x="204" y="164" font-size="11">x</text></g></svg>
caption: ∠B = ∠C = x; the altitude AD makes right angles at D and splits ABC into two triangles.
part: 150, 100 | Altitude AD | The perpendicular from A to BC.
part: 76, 162 | Angle B | Given equal to angle C.
part: 224, 162 | Angle C | Given equal to angle B.
part: 150, 150 | Right angles at D | ∠ADB = ∠ADC = 90°.
part: 105, 97 | Side AB | Turns out equal to AC.
```

Compare △ABD and △ACD:

1. $\angle B=\angle C$ (given).
2. $\angle ADB=\angle ADC=90^\circ$ (AD is an altitude).
3. So the third angles are equal too: $\angle BAD=\angle CAD$ (angle sum 180°).
4. AD is common to both triangles.

By ASA (angles at A and D with the side AD between them), $\triangle ABD\cong\triangle ACD$, so the matching sides are equal: $AB=AC$. **The converse is true.** Both directions together say: in a triangle, **two sides are equal exactly when the angles opposite them are equal**.

```ng-derive
id: derive-isosceles-converse
title: Prove that equal angles face equal sides
prompt: In △ABC, ∠B = ∠C. Prove that AB = AC.
time: 5
check: Draw the altitude AD to BC and say why ∠ADB = ∠ADC = 90° | 1
check: Third angles ∠BAD = ∠CAD by the angle sum | 1
check: △ABD ≅ △ACD by ASA with AD common | 1
check: Corresponding sides: AB = AC | 1
```

```ng-draw
id: draw-isosceles-altitude
title: Draw the altitude proof
svg: ref: notes#isosceles-altitude
time: 3
```

```ng-video
id: watch-isosceles-both-ways
title: Congruent legs and base angles of isosceles triangles | Congruence | Geometry | Khan Academy
youtube: https://www.youtube.com/watch?v=7UISwx2Mr4c
channel: Khan Academy
note: Sal proves both directions: equal sides give equal base angles, and then the converse. Afterwards, write both proofs on paper with your own figure, marking the hypothesis and the conclusion of each.
```

```ng-explain
id: why-the-altitude
prompt: In two lines, explain why drawing the altitude AD helps prove AB = AC.
lines: 2
answer: It cuts the triangle into two triangles that share the side AD and have two pairs of equal angles, so they are congruent and their matching sides AB and AC are equal.
```

**In one breath:** In a triangle, equal sides face equal angles, and equal angles face equal sides. The converse is proved by dropping the altitude and showing the two halves are congruent.

## Counterexamples: one is enough

Now a proposition whose converse fails. "If it rains, then the road is wet" is true. Its converse, "if the road is wet, then it has rained", is not: a water tanker may have spilled its load on a dry day. That one situation is a **[[counterexample]]**: an example that meets the "if" part but not the "then" part.

A counterexample is powerful because **one is enough**. To prove "every X is Y" you need an argument that covers every case. To disprove it you need just one X that is not Y.

<aside class="discovery"><span class="discovery__kicker">Discovery · Toulouse 1640, St Petersburg 1732</span><b class="discovery__title">Fermat's guess and Euler's 641</b><p>Pierre de Fermat noticed that $2^1+1=3$, $2^2+1=5$, $2^4+1=17$, $2^8+1=257$ and $2^{16}+1=65537$ are all prime, and in a letter of 1640 he suggested that every number $2^{2^n}+1$ is prime. Nearly a century later Leonhard Euler showed that the next one, $2^{32}+1=4\,294\,967\,297$, equals $641\times6\,700\,417$.</p><p class="discovery__why"><b>Why it matters here:</b> five examples made the claim look safe; one counterexample ended it.</p></aside>

These are the **[[Fermat numbers|fermat-number]]**. No one has found a sixth prime among them, though they have been checked far beyond the fifth.

```ng-mnemonic
id: one-counterexample
title: Proving versus disproving
trick: **A thousand examples can't prove it; one counterexample kills it.**
meaning: Examples only make a claim believable; a proof must cover every case.
meaning: A single case where the "if" holds and the "then" fails shows the claim is false.
prompt: How many counterexamples does it take to show a claim is false?
```

:::tip Wrong: "It works for 1, 2, 3 and 4, so it is true"
The expression $n^2+n+17$ gives primes for $n=0,1,2,\dots,15$, sixteen in a row. At $n=16$ it gives $289=17\times17$. Checking cases is how you **find** a counterexample; it is never a proof.
:::

```ng-fill
id: find-a-counterexample
title: Find a counterexample
cols: Claim | A counterexample
row: Every odd number is prime. | [[9 = 3 × 3]]
row: Every multiple of 4 is a multiple of 8. | [[12]]
row: A shape with four equal sides is a square. | [[a rhombus with angles 60° and 120°]]
row: If $n$ is odd, $2^n-1$ is prime. | [[n = 9: 511 = 7 × 73]]
```

**In one breath:** A counterexample satisfies the "if" part but breaks the "then" part, and one is enough to show a claim is false. Many examples never prove a claim; only an argument for every case does.

## True one way only: multiples and divisibility

Take P: **if a number is a multiple of 6, then it is a multiple of 3.** Why is it true? A multiple of 6 is $6k$ for some whole number $k$, and $6k=3\times(2k)$, so it is also a multiple of 3. This works for **every** $k$: that is a proof.

The converse Q, **if a number is a multiple of 3, then it is a multiple of 6**, is false: 9 is a multiple of 3 but not of 6. The picture with one region inside another showed exactly this.

Divisibility gives many such pairs. "If a number is **[[divisible]]** by 12, then it is divisible by 3 and by 4" is true, since $12k=3(4k)=4(3k)$. Its converse is true as well: 3 and 4 have no common factor other than 1, so a number divisible by both is divisible by $3\times4=12$. But "if divisible by both 4 and 6, then divisible by 24" is false: 12 is divisible by 4 and by 6, not by 24. The numbers 4 and 6 share the factor 2, so a number only needs $\mathrm{LCM}(4,6)=12$.

:::tip A test by two smaller numbers
Divisible by $a$ and by $b$ means divisible by $a\times b$ **only when $a$ and $b$ share no factor but 1**. Divisible by 2 and 4 does not give 8: try 12.
:::

```ng-fill
id: one-way-or-both
title: Is the converse true too?
cols: Proposition (true) | Converse true? | Why
row: If divisible by 18, then divisible by 2 and 9. | [[yes]] | [[2 and 9 share no factor, so 2 × 9 = 18]]
row: If divisible by 36, then divisible by 6 and 12. | [[no]] | [[12 is divisible by 6 and 12, not by 36]]
row: If divisible by 10, then divisible by 2 and 5. | [[yes]] | [[2 × 5 = 10, no common factor]]
```

**In one breath:** To prove "every multiple of 6 is a multiple of 3", write $6k=3(2k)$. The converse fails at 9; divisible by $a$ and $b$ gives divisible by $ab$ only when $a$ and $b$ share no factor.

## Squares and odd numbers of factors: true both ways

Here is a pair from an earlier class, for $n$ a positive whole number.

- P: if $n$ is a **[[perfect square|perfect-square]]**, then $n$ has an odd number of **[[factors|factor]]**.
- Q: if $n$ has an odd number of factors, then $n$ is a perfect square.

Factors come in **partner pairs** whose product is $n$. For 36: $1\times36$, $2\times18$, $3\times12$, $4\times9$, and $6\times6$, where 6 is its own partner.

```ng-figure
id: factor-rainbow
title: The factors of 36 paired with their partners
svg:
<svg viewBox="0 0 320 150" role="img" aria-label="The factors of 36 on a line, with arcs joining each factor to its partner: 1 and 36, 2 and 18, 3 and 12, 4 and 9; the factor 6 has a loop because its partner is itself" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M20,120 A140,92 0 0 1 300,120" class="u"/><path d="M55,120 A105,72 0 0 1 265,120" class="u"/><path d="M90,120 A70,52 0 0 1 230,120" class="u"/><path d="M125,120 A35,32 0 0 1 195,120" class="u"/><circle cx="160" cy="106" r="10" stroke="#E0B400" stroke-width="2.5"/><circle cx="20" cy="120" r="2.5" fill="currentColor" stroke="none"/><circle cx="55" cy="120" r="2.5" fill="currentColor" stroke="none"/><circle cx="90" cy="120" r="2.5" fill="currentColor" stroke="none"/><circle cx="125" cy="120" r="2.5" fill="currentColor" stroke="none"/><circle cx="160" cy="120" r="2.5" fill="currentColor" stroke="none"/><circle cx="195" cy="120" r="2.5" fill="currentColor" stroke="none"/><circle cx="230" cy="120" r="2.5" fill="currentColor" stroke="none"/><circle cx="265" cy="120" r="2.5" fill="currentColor" stroke="none"/><circle cx="300" cy="120" r="2.5" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="20" y="138">1</text><text x="55" y="138">2</text><text x="90" y="138">3</text><text x="125" y="138">4</text><text x="160" y="138">6</text><text x="195" y="138">9</text><text x="230" y="138">12</text><text x="265" y="138">18</text><text x="300" y="138">36</text></g></svg>
caption: 36 has 9 factors: four partner pairs and 6 on its own, because 6 × 6 = 36.
part: 274.7, 67.2 | 1 × 36 | The outer pair: 1 × 36 = 36.
part: 106.4, 86.6 | 3 × 12 | 3 × 12 = 36; each factor has a different partner.
part: 160, 96 | 6 × 6 | 6 is its own partner, so it is counted once: 9 factors.
```

**Proving Q.** Suppose $n$ has an odd number of factors. If every factor had a different partner, the factors would split into pairs and their number would be even. So some factor $f$ must be its own partner: $f\times f=n$. Then $n=f^2$ is a perfect square.

**Proving P.** Now start from $n=f^2$. Then $f$ is its own partner. Could a second factor $g$ also be its own partner? Then $g^2=n=f^2$, so $g=f$. So exactly one factor is unpaired, every other factor sits in a pair, and the count is $2\times(\text{pairs})+1$: odd.

Both directions hold, so we say $n$ is a perfect square **[[if and only if|if-and-only-if]]** it has an odd number of factors. Notice that the argument for Q alone did not prove P: each direction needed its own step.

```ng-mnemonic
id: squares-keep-a-twin
title: Why squares have an odd number of factors
trick: **Squares keep a twin.**
meaning: In a square, one factor is its own partner (6 × 6 = 36); it is counted once, so the total is odd.
prompt: Why does a perfect square have an odd number of factors?
```

```ng-fill
id: count-the-factors
title: Count the factors
cols: Number | Partner pairs | Number of factors
row: 49 | [[1 × 49, 7 × 7]] | [[3 (odd: a square)]]
row: 48 | [[1×48, 2×24, 3×16, 4×12, 6×8]] | [[10 (even: not a square)]]
row: 100 | [[1×100, 2×50, 4×25, 5×20, 10×10]] | [[9 (odd: a square)]]
```

**In one breath:** Factors pair up into products equal to $n$; only a square has a factor that is its own partner, and only one. So a number is a perfect square exactly when it has an odd number of factors, and each direction needs its own proof.

## All four pairs can happen

So far we have seen "true, converse false" and "true, converse true". Two more combinations are possible.

**True–false, the other way round.** P: if two triangles have the same area, then they are **[[congruent]]**. Q: if two triangles are congruent, then they have the same area. Q is true: congruent triangles fit exactly on each other, so they cover the same area. P is false. A right triangle with legs 6 cm and 4 cm has area 12 cm²; so does a triangle with base 8 cm and height 3 cm, and the two are clearly not congruent.

<figure class="fig">
<svg viewBox="0 0 300 120" role="img" aria-label="Two triangles of area 12 square centimetres that are not congruent: a right triangle with legs 6 and 4, and a triangle with base 8 and height 3" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M20,100 L92,100 L20,52 Z" class="u" stroke-width="2"/><path d="M20,92 H28 V100" stroke-width="1.2"/><path d="M140,100 L236,100 L176,64 Z" class="u" stroke-width="2"/><path d="M176,64 V100" stroke="#E0B400" stroke-dasharray="4 3"/><g fill="currentColor" stroke="none" font-size="11" text-anchor="middle"><text x="56" y="114">6 cm</text><text x="10" y="80">4</text><text x="188" y="114">8 cm</text><text x="183" y="88">3</text><text x="56" y="20">area 12 cm²</text><text x="188" y="20">area 12 cm²</text></g></svg>
<figcaption>Same area, different shapes: one counterexample to "same area, so congruent".</figcaption>
</figure>

**Both false.** P: if a number is odd, then it is prime (false: 9). Its converse, if a number is prime, then it is odd, is also false: 2 is prime and even.

So knowing whether a proposition is true tells you **nothing** about its converse. Each one is checked on its own.

```ng-fill
id: four-pairs
title: The four possible pairs
cols: Proposition | Converse | Example
row: true | true | [[isosceles: equal sides ↔ equal angles]]
row: true | false | [[multiple of 6 → multiple of 3]]
row: false | true | [[same area → congruent]]
row: false | false | [[odd → prime]]
```

**In one breath:** A proposition and its converse can be true–true, true–false, false–true or false–false. The truth of one never settles the other.

## The converse of the Baudhāyana–Pythagoras theorem

The **[[Baudhāyana–Pythagoras theorem|pythagoras-theorem]]**: let $a$, $b$, $c$ be the sides of a triangle; **if the angle between $a$ and $b$ is a right angle, then $a^2+b^2=c^2$.** For the converse we keep the first sentence and swap the rest: **if $a^2+b^2=c^2$, then the angle between $a$ and $b$ is a right angle.** Is it true?

<aside class="discovery"><span class="discovery__kicker">Discovery · India, about 800–500 BCE</span><b class="discovery__title">Right angles from a cord</b><p>The Śulbasūtras, manuals for building fire altars, describe stretching cords to lay out exact shapes. Baudhāyana's Śulbasūtra states the rule for the diagonal of a rectangle and uses side lengths such as 3, 4, 5 and 5, 12, 13 to make right angles on the ground.</p><p class="discovery__why"><b>Why it matters here:</b> making a right angle from three lengths is the converse at work.</p></aside>

Take △ABC with sides $BC=a$, $CA=b$, $AB=c$ and $a^2+b^2=c^2$. We do not know the angle at C. **Build a second triangle** XYZ with a right angle at Z, $YZ=a$ and $ZX=b$.

```ng-figure
id: pythagoras-converse
title: Two triangles for the converse
svg:
<svg viewBox="0 0 330 190" role="img" aria-label="Left: triangle ABC with sides a, b, c and a question mark at C. Right: triangle XYZ with a right angle at Z and legs a and b" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M30,150 L140,150 L30,60 Z" class="u" stroke-width="2"/><path d="M190,150 L300,150 L190,60 Z" stroke-width="2"/><path d="M190,140 H200 V150" stroke-width="1.2"/><path d="M190,60 L300,150" stroke="#E0B400" stroke-width="2.5"/><g fill="currentColor" stroke="none" font-size="13" text-anchor="middle"><text x="22" y="166">C</text><text x="148" y="166">A</text><text x="24" y="54">B</text><text x="182" y="166">Z</text><text x="308" y="166">X</text><text x="184" y="54">Y</text><text x="16" y="110">a</text><text x="85" y="168">b</text><text x="104" y="92">c</text><text x="176" y="110">a</text><text x="245" y="168">b</text><text x="60" y="142" font-size="12">?</text><text x="268" y="92" font-size="12">√(a²+b²)</text><text x="85" y="186" font-size="11">a² + b² = c²</text><text x="245" y="186" font-size="11">built with a right angle</text></g></svg>
caption: △ABC has a² + b² = c²; △XYZ is built with a right angle at Z and the same two sides a and b.
part: 36, 130 | Angle C | Unknown at first; the proof shows it is 90°.
part: 85, 105 | Side AB = c | The given side with a² + b² = c².
part: 205, 128 | Right angle at Z | Built to be 90°.
part: 225, 88.6 | XY | By the theorem XY² = a² + b², so XY = c.
```

1. In △XYZ the angle at Z is 90°, so by the theorem $XY^2=a^2+b^2$.
2. We are given $a^2+b^2=c^2$, so $XY^2=c^2$ and $XY=c$.
3. The two triangles have sides $a$, $b$, $c$ each, so $\triangle ABC\cong\triangle YZX$ by SSS.
4. Matching angles are equal: $\angle C=\angle Z=90^\circ$.

So △ABC is right-angled after all, and **the converse is true**. Masons and gardeners use it daily: a rope loop with 12 equal knots, pulled tight into sides 3, 4 and 5, makes a right angle.

<figure class="fig" id="rope-triangle">
<svg viewBox="0 0 220 150" role="img" aria-label="A rope loop with 12 equally spaced knots pulled into a triangle with sides 3, 4 and 5 knot-spaces; the corner between the 3 and 4 sides is a right angle" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M40,130 L40,40 L160,130 Z" class="u" stroke-width="2"/><path d="M40,120 H50 V130" stroke="#E0B400" stroke-width="2"/><circle cx="40" cy="130" r="3" fill="currentColor" stroke="none"/><circle cx="40" cy="100" r="3" fill="currentColor" stroke="none"/><circle cx="40" cy="70" r="3" fill="currentColor" stroke="none"/><circle cx="40" cy="40" r="3" fill="currentColor" stroke="none"/><circle cx="64" cy="58" r="3" fill="currentColor" stroke="none"/><circle cx="88" cy="76" r="3" fill="currentColor" stroke="none"/><circle cx="112" cy="94" r="3" fill="currentColor" stroke="none"/><circle cx="136" cy="112" r="3" fill="currentColor" stroke="none"/><circle cx="160" cy="130" r="3" fill="currentColor" stroke="none"/><circle cx="130" cy="130" r="3" fill="currentColor" stroke="none"/><circle cx="100" cy="130" r="3" fill="currentColor" stroke="none"/><circle cx="70" cy="130" r="3" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="24" y="90">3</text><text x="100" y="146">4</text><text x="112" y="78">5</text></g></svg>
<figcaption>3² + 4² = 9 + 16 = 25 = 5², so the angle between the 3 and 4 sides must be 90°.</figcaption>
</figure>

Open a hinge between two sticks of lengths $a$ and $b$, and watch the gap $c$ between their ends. The gap equals $\sqrt{a^2+b^2}$ at **one** angle only: 90°.

```ng-graph
id: hinge-graph
title: Open the hinge: when is the gap √(a² + b²)?
x: angle between a and b (degrees) | 0 | 180
y: length | 0 | 20
curve: gap c | sqrt(a^2 + b^2 - 2*a*b*cos(x*pi/180))
curve: √(a² + b²) | sqrt(a^2 + b^2)
slider: a | side $a$ | 1 | 10 | 1 | 6
slider: b | side $b$ | 1 | 10 | 1 | 8
preset: 6 and 8 | a=6, b=8
preset: 3 and 4 | a=3, b=4
preset: 5 and 10 | a=5, b=10
note: The two curves cross at exactly 90° whatever $a$ and $b$ are. A smaller angle gives $c^2<a^2+b^2$, a bigger one $c^2>a^2+b^2$. (The gap curve uses a rule you will meet in Class 11; here just read it.)
```

```ng-derive
id: derive-pythagoras-converse
title: Prove the converse of the Baudhāyana–Pythagoras theorem
prompt: In △ABC, BC = a, CA = b, AB = c and a² + b² = c². Prove that ∠C = 90°.
time: 7
check: Construct △XYZ with ∠Z = 90°, YZ = a, ZX = b | 1
check: By the theorem in △XYZ, XY² = a² + b² = c², so XY = c | 1
check: △ABC ≅ △YZX by SSS | 1
check: Matching angles: ∠C = ∠Z = 90° | 1
```

```ng-draw
id: draw-pythagoras-converse
title: Draw the two triangles
svg: ref: notes#pythagoras-converse
time: 4
```

```ng-numerical
id: right-angle-test
title: Is it a right triangle? Fresh numbers
question: A triangle has sides {{p}} cm, {{q}} cm and {{r}} cm. Work out $p^2+q^2-r^2$ for the two shorter sides $p$, $q$ and the longest side $r$. (If it is 0, the triangle is right-angled.)
var: k | 1 | 6 | 1
var: e | 0 | 2 | 1
let: p = 3*k
let: q = 4*k
let: r = 5*k + e
answer: p^2 + q^2 - r^2
dp: 0
tol: 0.5
step: $p^2+q^2={{p*p}}+{{q*q}}={{p*p+q*q}}$
step: $r^2={{r*r}}$
step: $p^2+q^2-r^2=$ **{{p*p+q*q-r*r:0}}**: right-angled only if this is 0.
```

<aside class="side-note x-link"><b>Explained on X:</b> <a href="https://x.com/misterwootube/status/1212861641097760770">An unusual proof of Pythagoras' theorem using lengths</a> · Eddie Woo (@misterwootube), 2020. A well-known maths teacher on a proof that uses lengths instead of areas. It proves the theorem, not its converse: write both statements on paper and underline what changes. <i>Opens X in a new tab.</i></aside>

**In one breath:** If $a^2+b^2=c^2$, the angle between $a$ and $b$ is 90°: build a right triangle with legs $a$ and $b$, find its third side is $c$, and use SSS. Both the theorem and its converse are true.

## Many ways to say if–then

"If X, then Y" can be said in other words, and exam questions use them all. These sentences make the **same** claim:

- If a number is a perfect square, then it has an odd number of factors.
- A perfect square has an odd number of factors.
- A number has an odd number of factors **when** it is a perfect square.
- Being a perfect square **implies** having an odd number of factors.
- **Every** perfect square has an odd number of factors.

To find the converse, first rewrite the sentence as "if …, then …", then swap. "Every square is a rhombus" becomes "if a shape is a square, then it is a rhombus" (true), whose converse is "if a shape is a rhombus, then it is a square" (false: a rhombus with angles 60° and 120°).

:::tip "Y when X" is still "if X, then Y"
In "Y when X", the **when** part is the hypothesis. "The road is wet when it rains" means "if it rains, then the road is wet", not the reverse.
:::

```ng-fill
id: rewrite-as-if-then
title: Rewrite as if–then
cols: Sentence | If … | then …
row: Every rectangle has equal diagonals. | [[a shape is a rectangle]] | [[its diagonals are equal]]
row: Water boils when it reaches 100 °C at sea level. | [[water reaches 100 °C at sea level]] | [[it boils]]
row: A multiple of 10 ends in 0. | [[a number is a multiple of 10]] | [[it ends in 0]]
```

**In one breath:** "Y when X", "X implies Y" and "every X is Y" all mean "if X, then Y". Rewrite in if–then form first, then swap to get the converse.

## Converses at work: equations, numbers and shapes

**Solving equations.** "If $x=y$, then $x+5=y+5$" is true, and so is its converse (take 5 away from both sides). That pair is why adding or subtracting the same number on both sides never changes the answer. With multiplying, be careful: "if $x=y$, then $3x=3y$" has a true converse (divide by 3), but "if $x=y$, then $0\times x=0\times y$" does not: $0\times2=0\times7$, yet $2\ne7$. That is why we never divide by zero.

**Powers.** "If $x=y$, then $x^2=y^2$" is true; the converse is false, since $(-4)^2=4^2$. With cubes the converse is true: different **[[real numbers|real-number]]** have different cubes, so $x^3=y^3$ forces $x=y$.

**Primes and factors.** "If $n$ is the square of a prime, then it has exactly 3 factors" ($49$: 1, 7, 49), and the converse is true too. "If $n$ is a product of two different **[[primes|prime-number]]**, then it has exactly 4 factors" ($15$: 1, 3, 5, 15), but the converse fails: $8$ has 4 factors (1, 2, 4, 8) and is a prime cubed.

**Divisibility tests.** The **[[digit-sum test|divisibility-test]]** for 3 works both ways: a number is divisible by 3 **if and only if** its digit sum is.

**Lines and angles.** "If two lines are parallel, then the **[[corresponding angles]]** made by a **[[transversal]]** are equal", and the converse is the usual test for parallel lines: both true.

**Quadrilaterals and their diagonals.** "If a quadrilateral is a rectangle, then its **[[diagonals|diagonal]]** are equal" is true. Its converse is false: an **[[isosceles trapezium]]** also has equal diagonals.

```ng-figure
id: diagonal-sticks
title: Two equal sticks as diagonals
svg:
<svg viewBox="0 0 330 150" role="img" aria-label="Three quadrilaterals with equal diagonals: a rectangle whose diagonals bisect each other, an isosceles trapezium, and a lopsided four-sided shape" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M12,40 L98,40 L98,110 L12,110 Z" class="u" stroke-width="2"/><path d="M12,40 L98,110 M98,40 L12,110" stroke="#E0B400" stroke-width="2"/><path d="M138,40 L192,40 L214,110 L116,110 Z" class="u" stroke-width="2"/><path d="M138,40 L214,110 M192,40 L116,110" stroke="#E0B400" stroke-width="2"/><path d="M247.4,66.8 L296.0,42.4 L321.1,118.4 L251.0,120.4 Z" class="u" stroke-width="2"/><path d="M247.4,66.8 L321.1,118.4 M296.0,42.4 L251.0,120.4" stroke="#E0B400" stroke-width="2"/><g fill="currentColor" stroke="none" font-size="11" text-anchor="middle"><text x="55" y="132">rectangle</text><text x="165" y="132">isosceles</text><text x="165" y="146">trapezium</text><text x="275" y="146">lopsided</text><text x="55" y="28">equal, cut in half</text><text x="165" y="28">equal</text><text x="275" y="28">equal</text></g></svg>
caption: Equal diagonals give a rectangle only when they also cut each other in half.
part: 55, 75 | Rectangle | Equal diagonals that cut each other in half.
part: 165, 64.9 | Isosceles trapezium | Equal diagonals, but not cut in half.
part: 272, 84 | Lopsided | Equal sticks crossed off-centre at a slant.
```

So if you join two equal sticks as diagonals and want a rectangle, it matters **how** you join them: cross them at their midpoints. Then the diagonals bisect each other (a **[[parallelogram]]**) and are equal, which makes a rectangle; crossing them at right angles as well makes a square.

```ng-steps
id: test-a-proposition
title: How to test a proposition and its converse
step: **Rewrite** the sentence as "if X, then Y" and underline X and Y.
step: **Swap** them to write the converse, "if Y, then X".
step: **Test each one separately.** Look for a counterexample first: one case where the "if" holds and the "then" fails.
step: **Prove** whichever you cannot break, with an argument for every case (algebra like $6k=3(2k)$, or congruent triangles).
step: **Conclude:** true–true means "X if and only if Y".
```

```ng-explain
id: sticks-rectangle
prompt: In three lines, explain why two equal sticks crossed at any point do not always make a rectangle, and how to cross them so that they do.
lines: 3
answer: A rectangle has equal diagonals, but equal diagonals alone do not make a rectangle: crossed off-centre they give a trapezium or a lopsided shape. Cross them at their midpoints, so the diagonals bisect each other and are equal; that gives a rectangle.
```

**In one breath:** Adding to both sides works both ways; multiplying by zero and squaring do not. A rectangle has equal diagonals, but equal diagonals need to bisect each other as well before you have a rectangle.

## Going further (enrichment, not assessed)

The book's starred problem is a hard converse in geometry. In △ABC the bisectors of angles B and C meet at the **[[incentre]]** I and go on to meet the opposite sides at E and F. If $AB=AC$, then $IE=IF$ by symmetry. Is the converse true: does $IE=IF$ force $AB=AC$? It does, but the proof is long; try it after Class 10.

**The contrapositive.** From "if X, then Y" you can also form "**if not Y, then not X**". Unlike the converse, it is **always** true when the original is: "if a number is a multiple of 6, it is a multiple of 3" gives "if a number is not a multiple of 3, it is not a multiple of 6". You will meet this in Class 11.

**Prime-making formulas.** No simple formula gives only primes. Euler's $n^2+n+41$ is prime for $n=0$ to $39$, then fails at $n=40$: $1681=41^2$. (The Sheets page has the full story.)

```ng-explain
id: contrapositive-check
prompt: Write the contrapositive of "If a triangle is equilateral, then it is isosceles," and say whether it is true.
lines: 2
answer: If a triangle is not isosceles, then it is not equilateral. True, as the original is true: a triangle with no two equal sides cannot have all three equal.
```

**In one breath:** The contrapositive "if not Y, then not X" always agrees with the original, unlike the converse. Formulas that look prime-making always break somewhere.

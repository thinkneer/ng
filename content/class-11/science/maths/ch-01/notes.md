# Ch 1 · Sets

Put any object in front of a set and ask one question: **is it in or out?** A set is nothing more than a clear answer to that question, for everything you can think of. The signs of this chapter only combine such answers.

*Read beside the book:* [NCERT Mathematics Class 11, Chapter 1](https://ncert.nic.in/textbook.php?kemh1=1-14). The italic line under a heading names the place there. Gold always marks what is **in** the set we are looking for.

:::tip You need from earlier
- **Kinds of numbers**: natural, integer, rational, irrational (Class 9, Number Systems).
- **Primes, factors and multiples** (Class 10, Real Numbers).
- **Solving simple linear and quadratic equations** (Class 10).
- **The number line and signs like** $x\le5$ (Class 9).
:::

## Six questions to settle

*NCERT 1.1*

<figure class="fig" id="six">
<svg viewBox="0 0 340 206" role="img" aria-label="Six small pictures: a list of best songs with a question mark, an empty box beside a box holding an empty box, a pizza with six toppings, a number line that starts just after 3, four blood drops marked A, B, AB and O, and a sign that says not over 60 or unwell" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="6" width="106" height="92" rx="8" stroke-opacity="0.35"/><text x="17" y="22" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><rect x="118" y="6" width="106" height="92" rx="8" stroke-opacity="0.35"/><text x="129" y="22" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">2</text><rect x="230" y="6" width="106" height="92" rx="8" stroke-opacity="0.35"/><text x="241" y="22" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3</text><rect x="6" y="108" width="106" height="92" rx="8" stroke-opacity="0.35"/><text x="17" y="124" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">4</text><rect x="118" y="108" width="106" height="92" rx="8" stroke-opacity="0.35"/><text x="129" y="124" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">5</text><rect x="230" y="108" width="106" height="92" rx="8" stroke-opacity="0.35"/><text x="241" y="124" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">6</text><text x="36" y="40" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">1.</text><path d="M46,37L78,37"/><text x="36" y="59" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">2.</text><path d="M46,56L78,56"/><text x="36" y="78" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">3.</text><path d="M46,75L78,75"/><text x="94" y="64" font-size="24" text-anchor="middle" fill="currentColor" stroke="none">?</text><rect x="131" y="44" width="34" height="34" rx="6"/><rect x="175" y="36" width="42" height="42" rx="6"/><rect x="186" y="54" width="20" height="20" rx="6"/><text x="148" y="92" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">empty</text><text x="196" y="92" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">empty?</text><circle cx="283" cy="55" r="30" class="u" stroke-width="2"/><circle cx="299.579" cy="62.0095" r="4.5" fill="#E0B400" fill-opacity="0.9" stroke="none"/><circle cx="285.219" cy="72.8627" r="4.5"/><circle cx="268.64" cy="65.8532" r="4.5" fill="#E0B400" fill-opacity="0.9" stroke="none"/><circle cx="266.421" cy="47.9905" r="4.5"/><circle cx="280.781" cy="37.1373" r="4.5" fill="#E0B400" fill-opacity="0.9" stroke="none"/><circle cx="297.36" cy="44.1468" r="4.5"/><text x="322" y="92" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">?</text><path d="M16,160L104,160"/><path d="M40,160L104,160" stroke="#E0B400" stroke-width="5"/><circle cx="40" cy="160" r="5" fill="none"/><text x="40" y="183" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">3</text><text x="72" y="146" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">first?</text><path d="M148,128C133,148 138,158 148,158C158,158 163,148 148,128Z" class="u"/><text x="148" y="152" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">A</text><path d="M194,128C179,148 184,158 194,158C204,158 209,148 194,128Z" class="u"/><text x="194" y="152" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">B</text><path d="M148,164C133,184 138,194 148,194C158,194 163,184 148,164Z" class="u"/><text x="148" y="188" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">AB</text><path d="M194,164C179,184 184,194 194,194C204,194 209,184 194,164Z" class="u"/><text x="194" y="188" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">O</text><rect x="242" y="132" width="82" height="46" rx="6"/><text x="283" y="150" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">NOT (over 60</text><text x="283" y="166" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">or unwell)</text><path d="M283,178L283,194"/></svg>
<figcaption>Six small questions. Guess first.</figcaption>
</figure>

1. "The five best songs of this year." Is that a set?
2. An empty box, and a box with an empty box inside. The same?
3. Six toppings. Take any, all or none. How many different pizzas?
4. What is the smallest number greater than 3?
5. Red blood cells may carry marker A and marker B. How many groups does that make?
6. A ride is closed to anyone "over 60 or unwell". Who may ride?

```ng-explain
id: six-guess
prompt: On paper, write 1 to 6 with a guess for each. Leave a line free under every guess.
lines: 3
answer: Keep the page. The section “The six questions, settled” returns to all of them.
```

**In one breath:** For every object, a set answers in or out.

## A set is a clear yes or no

*NCERT 1.2 · Exercise 1.1, Q 1*

<figure class="fig" id="gate">
<svg viewBox="0 0 340 122" role="img" aria-label="Numbers 12, 7 and 30 meet the question is it a multiple of 3. 12 and 30 go into the set, 7 stays out" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="118" y="18" width="104" height="88" rx="8" class="u" stroke-width="2"/><text x="170" y="40" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">Is it a</text><text x="170" y="58" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">multiple</text><text x="170" y="76" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">of 3?</text><circle cx="28" cy="30" r="13"/><text x="28" y="34.5" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">12</text><circle cx="28" cy="64" r="13"/><text x="28" y="68.5" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">7</text><circle cx="28" cy="98" r="13"/><text x="28" y="102.5" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">30</text><path d="M48,62L106,62"/><path d="M99,57L107,62L99,67"/><path d="M234,40L262,40"/><path d="M255,35L263,40L255,45"/><rect x="268" y="20" width="66" height="40" rx="6" stroke="#E0B400" stroke-width="2.4"/><text x="301" y="45" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">12, 30</text><text x="247" y="29" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">yes</text><path d="M234,88L262,88"/><path d="M255,83L263,88L255,93"/><text x="301" y="93" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">7</text><text x="247" y="77" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">no</text></svg>
<figcaption>The set is everything that gets a yes.</figcaption>
</figure>

A **[[set]]** is a **[[well-defined]]** collection of objects. *Well-defined*: two people who test the same object always reach the same answer.

"Rivers that flow through Bihar" passes: look at a map. "Beautiful rivers of Bihar" fails. Only one thing counts: does the rule leave room for opinion?

```ng-fill
id: well-defined-fill
title: Set or not?
cols: Collection | Set? | Because
row: teachers in your school today | [[yes]] | [[the register decides]]
row: good teachers in your school | [[no]] | [["good" is an opinion]]
row: prime numbers below 1000 | [[yes]] | [[divide and see]]
row: large numbers | [[no]] | [[large for whom?]]
row: numbers larger than 10⁹ | [[yes]] | [[compare with 10⁹]]
```

**In one breath:** A set needs a rule that everybody applies in the same way.

## In and not in

*NCERT 1.2 · Exercise 1.1, Q 2*

The objects in a set are its **[[elements|set-element]]** or members.

- $a\in A$: "$a$ belongs to $A$".
- $b\notin A$: "$b$ does not belong to $A$".

Take the set $A$ of [[factors|factor]] of 28. So $7\in A$, but $8\notin A$.

```ng-fill
id: reserved-letters
title: Letters that are taken
cols: Letter | Stands for
row: $\mathbf N$ | [[natural numbers 1, 2, 3, …]]
row: $\mathbf Z$ | [[integers …, −1, 0, 1, …]]
row: $\mathbf Q$ | [[rational numbers]]
row: $\mathbf R$ | [[real numbers]]
row: $\mathbf Z^+,\ \mathbf Q^+,\ \mathbf R^+$ | [[only the positive ones]]
```

:::tip Is 0 in N?
Not in this book: $\mathbf N$ begins with 1. So "[[natural number|natural-number]] less than 4" gives 1, 2, 3.
:::

```ng-explain
id: belongs-check
prompt: Write ∈ or ∉ between each pair: 0 and N; −3 and Z; 2/5 and Z; √9 and N; √3 and Q.
lines: 2
answer: 0 ∉ N; −3 ∈ Z; 2/5 ∉ Z; √9 ∈ N because √9 = 3; √3 ∉ Q.
```

**In one breath:** ∈ says in, ∉ says out, and N starts at 1.

## Write it as a list

*NCERT 1.2, roster form · Exercise 1.1, Q 3, 5*

In **[[roster form|roster-form]]** you list the members between braces: the factors of 28 are $\{1,2,4,7,14,28\}$.

Since a set only answers *in or out*, two things cannot matter:

- **Order.** $\{1,2,4\}$ and $\{4,1,2\}$ are the same set.
- **Repeats.** Nothing can be "in" twice. The letters of BANANA make the set $\{B,A,N\}$, with three members.

A pattern without end takes three dots: $\{5,10,15,\dots\}$.

```ng-fill
id: roster-fill
title: Make the list
cols: Set | Roster form
row: letters of the word ASSESSMENT | [[{A, S, E, M, N, T}]]
row: prime factors of 90 | [[{2, 3, 5}]]
row: two-digit numbers whose digits add up to 3 | [[{12, 21, 30}]]
row: integers from −2 up to 2 | [[{−2, −1, 0, 1, 2}]]
```

**In one breath:** List each member once, in any order.

## Write it as a rule

*NCERT 1.2, set-builder form · Example 3 · Exercise 1.1, Q 4*

```ng-figure
id: builder
title: How to read a rule
svg:
<svg viewBox="0 0 340 136" role="img" aria-label="The set of all x such that x is a natural number and x lies between 3 and 8, with each part named" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><text x="16" y="72" font-size="34" text-anchor="middle" fill="currentColor" stroke="none">{</text><text x="45" y="68" font-size="20" text-anchor="middle" fill="currentColor" stroke="none">x</text><text x="78" y="68" font-size="20" text-anchor="middle" fill="currentColor" stroke="none">:</text><text x="140" y="68" font-size="19" text-anchor="middle" fill="currentColor" stroke="none">x ∈ N,</text><text x="238" y="68" font-size="19" text-anchor="middle" fill="currentColor" stroke="none">3 &lt; x &lt; 8</text><text x="318" y="72" font-size="34" text-anchor="middle" fill="currentColor" stroke="none">}</text><path d="M34,80V84H56V80" class="u"/><path d="M45,84L45,98" class="u"/><text x="45" y="110" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">every x</text><path d="M68,80V84H88V80" class="u"/><path d="M78,84L78,116" class="u"/><text x="78" y="128" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">such that</text><path d="M108,80V84H170V80" class="u"/><path d="M139,84L139,98" class="u"/><text x="139" y="110" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">where it comes from</text><path d="M190,80V84H286V80" class="u"/><path d="M238,84L238,116" class="u"/><text x="238" y="128" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">what it must do</text></svg>
caption: Read aloud: "the set of all x such that x is a natural number and x lies between 3 and 8". It is {4, 5, 6, 7}.
part: 45, 34 | The name | Any letter does the job. {y : y ∈ N, 3 < y < 8} is the same set.
part: 140, 34 | The home | Where x may come from. Change N to R and the set changes completely.
part: 238, 34 | The condition | What x has to satisfy to get in.
```

In **[[set-builder form|set-builder-form]]** you give the rule instead of the list. To find a rule, ask what all the members share **and nothing else has**.

- $\{4,8,12,16,20\}=\{x:x=4n,\ n\in\mathbf N,\ n\le5\}$
- $\{1,8,27,64\}=\{x:x=n^3,\ n\in\mathbf N,\ n\le4\}$

Without the bound on $n$, 24 would get in too.

```ng-video
id: video-roster-builder
title: Roster and Set-builder form | Sets | Grade 11 | Math | Khan Academy
youtube: https://www.youtube.com/watch?v=sMgy1FC8OFY
channel: Khan Academy India - English
note: Pause before each answer. Then write the set of odd numbers from 11 to 19 on paper in both forms.
```

```ng-fill
id: builder-fill
title: Find the rule
cols: List | Rule for x
row: $\{7,14,21,28\}$ | [[$x=7n,\ n\in\mathbf N,\ n\le4$]]
row: $\{3,9,27,81\}$ | [[$x=3^n,\ n\in\mathbf N,\ n\le4$]]
row: $\{1,3,5,\dots\}$ | [[$x=2n-1,\ n\in\mathbf N$]]
row: $\{\frac12,\frac14,\frac16,\frac18\}$ | [[$x=\frac1{2n},\ n\in\mathbf N,\ n\le4$]]
```

**In one breath:** Give a rule that lets in every member and nobody else.

## From the rule back to the list

*NCERT Examples 1, 2, 5 · Exercise 1.1, Q 5, 6*

**Find everything the condition allows, then keep only what lives in the right home.**

:::skeleton Worked example: the same condition, two homes (3 marks)
*Write in roster form: $A=\{x:x\in\mathbf Z,\ x^2\le11\}$, $B=\{x:x\in\mathbf N,\ x^2\le11\}$ and $C=\{x:x\in\mathbf N,\ 2x^2+x-6=0\}$.*

$3^2=9\le11$ but $4^2=16>11$. So the integers run from $-3$ to 3: [½]

$$A=\{-3,-2,-1,0,1,2,3\}$$ [½]

$\mathbf N$ keeps only the positive ones: $B=\{1,2,3\}$ [½]

$2x^2+x-6=(2x-3)(x+2)$, so $x=\dfrac32$ or $x=-2$ [1]

Neither is a natural number: $C$ has no member at all [½]
:::

:::tip Read the home first
Common slips: negative members of $\mathbf Z$ forgotten, a fraction kept in $\mathbf N$. Underline "$x\in\dots$" before you solve.
:::

```ng-explain
id: rule-to-list-check
prompt: Write as lists: P = {x : x ∈ Z, −1/2 < x < 7/2} and Q = {x : x ∈ N, x² − 4x − 12 = 0}.
lines: 2
answer: P = {0, 1, 2, 3}. For Q, (x − 6)(x + 2) = 0 gives 6 and −2; only 6 is a natural number, so Q = {6}.
```

**In one breath:** Solve the condition, then check who belongs to the home set.

## The set with nobody in it

*NCERT 1.3, Definition 1 · Exercise 1.2, Q 1*

The set $C$ above is still a set: the answer is always "out". It is the **[[empty set|empty-set]]** (null set, void set) and is written $\phi$ or $\{\ \}$.

<figure class="fig" id="boxes">
<svg viewBox="0 0 340 130" role="img" aria-label="Three boxes: one with nothing in it, one holding the number 0, one holding an empty box" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="8" y="30" width="100" height="70" rx="8" class="u" stroke-width="2"/><text x="58" y="20" font-size="16" text-anchor="middle" fill="currentColor" stroke="none">φ</text><text x="58" y="120" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">no member</text><rect x="120" y="30" width="100" height="70" rx="8" class="u" stroke-width="2"/><text x="170" y="20" font-size="16" text-anchor="middle" fill="currentColor" stroke="none">{0}</text><text x="170" y="120" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">one member: 0</text><text x="170" y="73" font-size="20" text-anchor="middle" fill="currentColor" stroke="none">0</text><rect x="232" y="30" width="100" height="70" rx="8" class="u" stroke-width="2"/><text x="282" y="20" font-size="16" text-anchor="middle" fill="currentColor" stroke="none">{φ}</text><text x="282" y="120" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">one member: φ</text><rect x="264" y="48" width="36" height="34" rx="5"/></svg>
<figcaption>Only the first box has nothing in it.</figcaption>
</figure>

Two look-alikes are **not** empty:

- $\{0\}$ has one member, the number 0.
- $\{\phi\}$ has one member, an empty box.

There is only one empty set. "Even primes above 2" and "triangles with four sides" have the same members: none.

```ng-fill
id: empty-fill
title: Empty or not?
cols: Set | Empty? | Members
row: $\{x:x\in\mathbf N,\ x<1\}$ | [[yes]] | [[none]]
row: $\{x:x\in\mathbf Z,\ x<1\}$ | [[no]] | [[0, −1, −2, …]]
row: $\{x:x\in\mathbf R,\ x^2+4=0\}$ | [[yes]] | [[none]]
row: $\{x:x\in\mathbf R,\ x^2=0\}$ | [[no]] | [[0]]
row: $\{\phi\}$ | [[no]] | [[φ]]
```

**In one breath:** φ has no members; {0} and {φ} have one each.

## Finite or infinite

*NCERT 1.4, Definition 2 · Example 6 · Exercise 1.2, Q 2, 3*

If counting the members comes to an end, the set is **finite**. The empty set counts as finite. Otherwise it is **infinite**. The number of different members of a finite set $S$ is written $n(S)$: for the letters of BANANA, $n(S)=3$.

*Very many* is not *infinite*. Nobody knows the exact number of red cells in your body. It is roughly 25 million million, but the count ends.

```ng-fill
id: finite-fill
title: Would the count end?
cols: Set | Finite or infinite
row: hairs on all heads in India | [[finite]]
row: multiples of 7 | [[infinite]]
row: multiples of 7 below one crore | [[finite]]
row: circles through a given point | [[infinite]]
row: real numbers between 0 and 1 | [[infinite]]
row: solutions of $x^2=x$ | [[finite: 0 and 1]]
```

$\mathbf R$ has no roster form: whatever row of real numbers you write, some are left out.

**In one breath:** Finite means that the count ends, however long it takes.

## Equal sets

*NCERT 1.5, Definition 3 · Examples 7, 8, 23 · Exercise 1.2, Q 4–6*

$A=B$ means that they have **exactly the same members**.

Let $A=\{x:x\in\mathbf R,\ x^2-7x+10=0\}$ and $B$ = the prime factors of 40. The equation gives 2 and 5; $40=2^3\times5$. So $A=B=\{2,5\}$.

:::tip Write both as lists
Then compare. For **not** equal, one object is enough: in one set, out of the other.
:::

```ng-explain
id: equal-check
prompt: Which of these are equal? P = letters of “EARTH”, Q = letters of “HEART”, R = letters of “HEATER”, S = letters of “HATE”.
lines: 3
answer: All of P, Q and R are {E, A, R, T, H}, so P = Q = R. S = {H, A, T, E} has no R, so it is different.
```

**In one breath:** Equal sets: same members, whatever the wording.

## Subset: all of A comes along

*NCERT 1.6, Definition 4 · Example 9 · Exercise 1.3, Q 1, 2*

<figure class="fig" id="sub">
<svg viewBox="0 0 340 176" role="img" aria-label="Left: circle A lies wholly inside circle B. Right: A and B overlap, and one member of A lies outside B" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="85" cy="80" r="66" class="u" stroke-width="2"/><circle cx="85" cy="96" r="34" stroke="#E0B400" stroke-width="2.6"/><text x="38" y="24" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">B</text><text x="85" y="78" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">A</text><circle cx="72" cy="98" r="2.6" fill="currentColor" stroke="none"/><circle cx="95" cy="94" r="2.6" fill="currentColor" stroke="none"/><circle cx="84" cy="114" r="2.6" fill="currentColor" stroke="none"/><circle cx="56" cy="56" r="2.6" fill="currentColor" stroke="none"/><circle cx="112" cy="52" r="2.6" fill="currentColor" stroke="none"/><circle cx="138" cy="86" r="2.6" fill="currentColor" stroke="none"/><text x="85" y="166" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">A ⊂ B</text><circle cx="230" cy="84" r="44" stroke="#E0B400" stroke-width="2.6"/><circle cx="284" cy="84" r="44" class="u" stroke-width="2"/><text x="196" y="40" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">A</text><text x="318" y="40" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">B</text><circle cx="256" cy="78" r="2.6" fill="currentColor" stroke="none"/><circle cx="258" cy="98" r="2.6" fill="currentColor" stroke="none"/><circle cx="302" cy="76" r="2.6" fill="currentColor" stroke="none"/><circle cx="210" cy="86" r="4" fill="currentColor" stroke="none"/><text x="257" y="166" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">A ⊄ B: one member stays out</text></svg>
<figcaption>Left: every member of A is in B. Right: one member (the large dot) is enough to spoil it.</figcaption>
</figure>

$A\subset B$, "$A$ is a **[[subset]]** of $B$", means: **whoever is in $A$ is also in $B$.** In signs, with ⇒ for "implies":

$$a\in A\ \Rightarrow\ a\in B$$

One member of $A$ outside $B$ gives $A\not\subset B$. Two results follow at once.

- $A\subset A$ for every set.
- $\phi\subset A$ for every set. To deny it you would have to show a member of $\phi$ that is not in $A$. There is none to show.

If $A\subset B$ and $A\ne B$, then $A$ is a **[[proper subset|proper-subset]]** of $B$, and $B$ is a **[[superset]]** of $A$. A set with one member is a **[[singleton]]**.

:::tip Two styles of the sign
In this book ⊂ also allows equality. Many other books write ⊆ for that and keep ⊂ for proper subsets.
:::

```ng-fill
id: subset-fill
title: ⊂ or ⊄?
cols: First | Sign | Second
row: $\{2,5\}$ | [[⊂]] | factors of 40
row: factors of 12 | [[⊄]] | factors of 40
row: squares | [[⊂]] | rectangles
row: $\phi$ | [[⊂]] | $\{0\}$
row: multiples of 9 | [[⊂]] | multiples of 3
```

**In one breath:** A ⊂ B: everyone in A is in B. One stranger spoils it.

## Two subsets make an equality

*NCERT 1.6 · Example 25*

If everyone in $A$ is in $B$, and everyone in $B$ is in $A$, then nobody is left on either side:

:::formula Equality in two halves
$$A=B\iff A\subset B\ \text{ and }\ B\subset A$$
:::

The sign ⇔ is read "[[if and only if|if-and-only-if]]", often shortened to *iff*. Nearly every proof in this chapter runs this way: **one inclusion, then the other.**

Example: let $A$ be the numbers divisible by both 2 and 3, and $B$ those divisible by 6. Multiples of 6 are multiples of 2 and of 3, so $B\subset A$. If 2 and 3 divide $n$, both are among its prime factors, so 6 divides $n$: $A\subset B$. Hence $A=B$.

```ng-explain
id: two-halves-check
prompt: Let A be the numbers divisible by 4 and by 6, and B those divisible by 24. Which half of A = B is true, and which one fails?
lines: 2
answer: B ⊂ A is true: 4 and 6 both divide 24. A ⊂ B fails: 12 is divisible by 4 and 6 but not by 24. (A is the set of multiples of 12.)
```

**In one breath:** To prove two sets equal, prove ⊂ in both directions.

## Member or subset?

*NCERT Example 11 · Exercise 1.3, Q 3*

```ng-figure
id: bags
title: A bag inside a bag
svg:
<svg viewBox="0 0 340 126" role="img" aria-label="A big bag A holds three things: 1, a small bag with 2 and 3 in it, and 4" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="10" y="26" width="320" height="92" rx="14" class="u" stroke-width="2"/><text x="34" y="18" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">A</text><circle cx="60" cy="72" r="17"/><text x="60" y="77" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">1</text><rect x="112" y="42" width="116" height="60" rx="12" stroke="#E0B400" stroke-width="2.6"/><circle cx="142" cy="72" r="15"/><text x="142" y="77" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">2</text><circle cx="196" cy="72" r="15"/><text x="196" y="77" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">3</text><circle cx="280" cy="72" r="17"/><text x="280" y="77" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">4</text></svg>
caption: A = {1, {2, 3}, 4}. Open the big bag once and count: three things.
part: 170, 100 | {2, 3} ∈ A | The small bag itself is one of the three things in A.
part: 60, 100 | 1 ∈ A and {1} ⊂ A | The number is a member. In braces it becomes a subset with one member.
part: 280, 100 | Where is 2? | Not in A. You would have to open a second bag.
```

- **∈ asks:** is this whole thing one of the objects in the bag?
- **⊂ asks:** take off its outer braces. Is each thing that falls out in the bag?

- $\{2,3\}\in A$: one of the three things.
- $\{2,3\}\not\subset A$, because $2\notin A$.
- $\{\{2,3\}\}\subset A$

```ng-fill
id: member-subset-fill
title: For A = {1, {2, 3}, 4}
cols: Statement | True? | Why
row: $4\in A$ | [[true]] | [[4 lies in the bag]]
row: $4\subset A$ | [[false]] | [[4 is not a set here]]
row: $\{1,4\}\subset A$ | [[true]] | [[1 and 4 are both in]]
row: $\{1,4\}\in A$ | [[false]] | [[no such small bag]]
row: $\phi\subset A$ | [[true]] | [[true for every set]]
row: $\phi\in A$ | [[false]] | [[no empty bag in A]]
```

```ng-mnemonic
id: mn-braces
title: ∈ or ⊂?
trick: **∈ looks at the thing. ⊂ takes off its braces first.**
meaning: $\{2,3\}\in A$: the bag $\{2,3\}$ is lying in $A$.
meaning: $\{2,3\}\subset A$: 2 and 3 are lying in $A$.
prompt: What is the first step when you check $\{p,q\}\subset A$?
```

**In one breath:** ∈ is about the object, ⊂ about its contents.

## How many subsets?

*NCERT Example 24 · Exercise 1.3, Q 4*

To build a subset of $\{a,b,c\}$, go through the members one by one and answer *take it or leave it*.

<figure class="fig" id="tree">
<svg viewBox="0 0 340 200" role="img" aria-label="Tree of choices for a, b and c. Each is taken or not, which gives eight subsets, from abc down to the empty set" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><text x="170.5" y="18" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">Take a?</text><path d="M170.5,24L84.5,58" stroke-opacity="0.5"/><text x="84.5" y="72" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">b?</text><path d="M170.5,24L256.5,58" stroke-opacity="0.5"/><text x="256.5" y="72" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">b?</text><path d="M84.5,78L41.5,104" stroke-opacity="0.5"/><text x="41.5" y="118" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">c?</text><path d="M84.5,78L127.5,104" stroke-opacity="0.5"/><text x="127.5" y="118" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">c?</text><path d="M256.5,78L213.5,104" stroke-opacity="0.5"/><text x="213.5" y="118" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">c?</text><path d="M256.5,78L299.5,104" stroke-opacity="0.5"/><text x="299.5" y="118" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">c?</text><path d="M41.5,124L20,146" stroke-opacity="0.5"/><rect x="2" y="148" width="36" height="24" rx="6" fill="#E0B400" fill-opacity="0.5" stroke="none"/><text x="20" y="165" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">abc</text><path d="M41.5,124L63,146" stroke-opacity="0.5"/><rect x="45" y="148" width="36" height="24" rx="6" class="u"/><text x="63" y="165" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">ab</text><path d="M127.5,124L106,146" stroke-opacity="0.5"/><rect x="88" y="148" width="36" height="24" rx="6" class="u"/><text x="106" y="165" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">ac</text><path d="M127.5,124L149,146" stroke-opacity="0.5"/><rect x="131" y="148" width="36" height="24" rx="6" class="u"/><text x="149" y="165" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">a</text><path d="M213.5,124L192,146" stroke-opacity="0.5"/><rect x="174" y="148" width="36" height="24" rx="6" class="u"/><text x="192" y="165" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">bc</text><path d="M213.5,124L235,146" stroke-opacity="0.5"/><rect x="217" y="148" width="36" height="24" rx="6" class="u"/><text x="235" y="165" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">b</text><path d="M299.5,124L278,146" stroke-opacity="0.5"/><rect x="260" y="148" width="36" height="24" rx="6" class="u"/><text x="278" y="165" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">c</text><path d="M299.5,124L321,146" stroke-opacity="0.5"/><rect x="303" y="148" width="36" height="24" rx="6" fill="#E0B400" fill-opacity="0.5" stroke="none"/><text x="321" y="165" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">φ</text><text x="72" y="46" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">yes</text><text x="270" y="46" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">no</text><text x="170" y="192" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">8 subsets (abc stands for {a, b, c})</text></svg>
<figcaption>Three yes-or-no choices, eight ends. Gold: the whole set and the empty set are subsets too.</figcaption>
</figure>

Each new member doubles the count: 1 subset for $\phi$, then 2, 4, 8, 16.

:::formula Number of subsets
A set with $n$ members has $2^n$ subsets.

Leaving out the set itself: $2^n-1$ proper subsets.
:::

Six toppings: $2^6=64$ pizzas, plain and "everything" included.

<aside class="side-note"><b>Side note:</b> the set of all subsets of A is called its power set. The name was dropped from the present book; the idea of listing all subsets was not.</aside>

```ng-graph
id: graph-subsets
title: Members and subsets
x: number of members n | 0 | 6
y: how many | 0 | 64
curve: subsets | 2^x
curve: members | x
note: The members grow by one step at a time. The subsets double.
```

```ng-numerical
id: num-subsets
title: Count the proper subsets
question: A set has {{n}} members. How many proper subsets does it have?
var: n | 3 | 9 | 1
let: T = 2^n
answer: 2^n-1
dp: 0
tol: 0.01
step: Each member is taken or left: $2^{ {{n}} }={{T}}$ subsets.
step: Leave out the set itself: ${{T}}-1=$ **{{2^n-1:0}}**
```

**In one breath:** One yes or no for each member, so 2ⁿ subsets.

## The number sets, one inside another

*NCERT 1.6.1*

```ng-figure
id: number-sets
title: Where does a number live?
svg:
<svg viewBox="0 0 340 192" role="img" aria-label="Nested boxes: N inside Z inside Q, all inside R. The irrational numbers T fill the rest of R" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="8" width="328" height="176" rx="10"/><text x="22" y="28" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">R</text><rect x="18" y="40" width="206" height="132" rx="12" class="u" stroke-width="2"/><text x="34" y="59" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">Q</text><rect x="38" y="70" width="150" height="90" rx="12" class="u" stroke-width="2"/><text x="54" y="88" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">Z</text><rect x="66" y="96" width="92" height="50" rx="12" stroke="#E0B400" stroke-width="2.6"/><text x="82" y="114" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">N</text><text x="118" y="130" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">1, 2, 3</text><text x="118" y="88" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">0, −1, −2</text><text x="150" y="60" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">½, −2.4</text><rect x="236" y="40" width="88" height="132" rx="12" stroke-dasharray="5 4"/><text x="254" y="59" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">T</text><text x="280" y="94" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">√2</text><text x="280" y="122" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">π</text><text x="280" y="150" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">−√5</text></svg>
caption: N ⊂ Z ⊂ Q ⊂ R. The irrational numbers T make up the rest of R.
part: 170, 128 | N ⊂ Z | Every natural number is an integer.
part: 204, 100 | Q outside Z | Fractions such as ½ are rational but not whole.
part: 312, 60 | T = {x : x ∈ R, x ∉ Q} | Decimals that neither end nor repeat.
```

- $\mathbf Q=\{x:x=\frac pq,\ p,q\in\mathbf Z,\ q\ne0\}$. An [[integer]] such as $-5=\frac{-5}1$ belongs too.
- $\mathbf T$, the [[irrational numbers|irrational-number]], is everything in $\mathbf R$ that is not in $\mathbf Q$. So $\mathbf T\subset\mathbf R$, but $\mathbf N\not\subset\mathbf T$.

```ng-fill
id: smallest-home
title: The smallest of N, Z, Q, R that holds it
cols: Number | Smallest home
row: $-\sqrt{49}$ | [[Z: it is −7]]
row: $0.\overline3$ | [[Q: it is 1/3]]
row: $\sqrt{12}$ | [[R: irrational]]
row: $\frac{18}6$ | [[N: it is 3]]
```

**In one breath:** N sits in Z, Z in Q, Q in R; T is the rest.

## Intervals: a piece of the line

*NCERT 1.6.2, Fig 1.1 · Exercise 1.3, Q 5, 6*

All [[real numbers|real-number]] between two ends form an **[[interval]]**. For each end, say in or out.

<figure class="fig" id="intervals">
<svg viewBox="0 0 340 190" role="img" aria-label="Four intervals from 1 to 5. A filled dot means the end belongs, a ring means it does not" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12,24L212,24" stroke-opacity="0.55"/><path d="M57,24L165,24" stroke="#E0B400" stroke-width="6" stroke-opacity="0.8"/><circle cx="57" cy="24" r="5.5" class="hole" style="fill:var(--bg, #fff)"/><circle cx="165" cy="24" r="5.5" class="hole" style="fill:var(--bg, #fff)"/><text x="270" y="21" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">(1, 5)</text><text x="270" y="37" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1 &lt; x &lt; 5</text><path d="M12,66L212,66" stroke-opacity="0.55"/><path d="M57,66L165,66" stroke="#E0B400" stroke-width="6" stroke-opacity="0.8"/><circle cx="57" cy="66" r="5.5" fill="currentColor"/><circle cx="165" cy="66" r="5.5" fill="currentColor"/><text x="270" y="63" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">[1, 5]</text><text x="270" y="79" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1 ≤ x ≤ 5</text><path d="M12,108L212,108" stroke-opacity="0.55"/><path d="M57,108L165,108" stroke="#E0B400" stroke-width="6" stroke-opacity="0.8"/><circle cx="57" cy="108" r="5.5" fill="currentColor"/><circle cx="165" cy="108" r="5.5" class="hole" style="fill:var(--bg, #fff)"/><text x="270" y="105" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">[1, 5)</text><text x="270" y="121" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1 ≤ x &lt; 5</text><path d="M12,150L212,150" stroke-opacity="0.55"/><path d="M57,150L165,150" stroke="#E0B400" stroke-width="6" stroke-opacity="0.8"/><circle cx="57" cy="150" r="5.5" class="hole" style="fill:var(--bg, #fff)"/><circle cx="165" cy="150" r="5.5" fill="currentColor"/><text x="270" y="147" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">(1, 5]</text><text x="270" y="163" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1 &lt; x ≤ 5</text><path d="M30,164L30,169"/><text x="30" y="182" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">0</text><path d="M57,164L57,169"/><text x="57" y="182" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">1</text><path d="M84,164L84,169"/><text x="84" y="182" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">2</text><path d="M111,164L111,169"/><text x="111" y="182" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">3</text><path d="M138,164L138,169"/><text x="138" y="182" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">4</text><path d="M165,164L165,169"/><text x="165" y="182" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">5</text><path d="M192,164L192,169"/><text x="192" y="182" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">6</text><path d="M12,166.5L212,166.5" stroke-opacity="0.55"/></svg>
<figcaption>Filled dot and square bracket: the end is in. Ring and round bracket: the end is out.</figcaption>
</figure>

$(a,b)$ is **open**, $[a,b]$ is **[[closed|closed-interval]]**. All four kinds have the same length, $b-a$.

```ng-draw
id: draw-intervals
title: Draw the four intervals
svg: ref: notes#intervals
time: 4
```

Question 4 is hidden here. In $(3,7]$ there is **no smallest number**. Whatever you name, say 3.001, the number half way back to 3 is smaller and still in.

:::tip Curly or square?
$\{1,5\}$ has two members. $[1,5]$ has endlessly many. And $\{x:x\in\mathbf Z,\ 1\le x\le5\}$ is no interval at all, only five separate points.
:::

```ng-video
id: video-intervals
title: Intervals and interval notation | Functions | Algebra I | Khan Academy
youtube: https://www.youtube.com/watch?v=UJQkqV2zGv0
channel: Khan Academy
note: Draw each interval on your own number line before the video does.
```

```ng-numerical
id: num-integers
title: Integers inside an interval
question: How many integers lie in the interval $[{{a}},{{b}})$?
var: a | -6 | -1 | 1
var: b | 3 | 9 | 1
let: last = b-1
answer: b-a
dp: 0
tol: 0.01
step: The first one is ${{a}}$, which is in. The last one is ${{last}}$, because ${{b}}$ is out.
step: From ${{a}}$ to ${{last}}$ there are ${{last}}-({{a}})+1=$ **{{b-a:0}}** integers.
```

**In one breath:** Square bracket: end in. Round bracket: end out.

## Rays, and a rule that becomes an interval

*NCERT 1.6.2*

<figure class="fig" id="rays">
<svg viewBox="0 0 340 96" role="img" aria-label="Two rays: from 3 onwards with 3 included, and everything below 3 with 3 left out" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12,24L212,24" stroke-opacity="0.55"/><path d="M110,24L210,24" stroke="#E0B400" stroke-width="6" stroke-opacity="0.8"/><circle cx="110" cy="24" r="5.5" fill="currentColor"/><path d="M204,18L212,24L204,30" stroke="#E0B400" stroke-width="2.4"/><text x="110" y="46" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">3</text><text x="270" y="21" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">[3, ∞)</text><text x="270" y="37" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">x ≥ 3</text><path d="M12,66L212,66" stroke-opacity="0.55"/><path d="M10,66L110,66" stroke="#E0B400" stroke-width="6" stroke-opacity="0.8"/><circle cx="110" cy="66" r="5.5" style="fill:var(--bg, #fff)"/><path d="M16,60L8,66L16,72" stroke="#E0B400" stroke-width="2.4"/><text x="110" y="88" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">3</text><text x="270" y="63" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">(−∞, 3)</text><text x="270" y="79" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">x &lt; 3</text></svg>
<figcaption>The arrow never ends, so ∞ always gets a round bracket.</figcaption>
</figure>

∞ is not a number, so it is never "in". $[0,\infty)$ is the set of non-negative numbers, and $(-\infty,\infty)$ is all of $\mathbf R$.

Many rules turn out to be intervals. Slide $k$: the set $\{x:x\in\mathbf R,\ x^2<k\}$ is the part of the $x$-axis where the curve lies below the line.

```ng-graph
id: graph-square-below-k
title: Where is x² below k?
x: value of x | -4 | 4
y: height | -1 | 12
curve: x squared | x^2
curve: the line k | k
slider: k | height $k$ | 0 | 9 | 1 | 4
preset: k = 4 | k=4
preset: k = 0 | k=0
note: For $k=4$ the set is $(-2,2)$. For $k=0$ no $x$ works and the set is empty.
```

```ng-fill
id: interval-fill
title: Rule and interval
cols: Rule, x ∈ R | Interval
row: $-6<x\le2$ | [[$(-6,2]$]]
row: $x\ge-1$ | [[$[-1,\infty)$]]
row: $x<10$ | [[$(-\infty,10)$]]
row: $x^2<9$ | [[$(-3,3)$]]
row: $2x+1\ge7$ and $x\le8$ | [[$[3,8]$]]
```

**In one breath:** ∞ is never in, so its bracket is always round.

## The universal set: who is asked at all?

*NCERT 1.7 · Exercise 1.3, Q 7, 8*

"Everyone who is not in the team": everyone in your class, or in the world? The set of all objects under discussion is the **[[universal set|universal-set]]**, $U$. Every other set in the problem must be a subset of it.

$U$ is a choice, and more than one choice may work. For $\{2,4\}$ and $\{0,5\}$, both $\{0,1,\dots,5\}$ and $\mathbf Z$ will do. $\mathbf N$ leaves out 0.

```ng-explain
id: universal-check
prompt: A = {−1, 1}, B = {0, 2, 4}, C = {½}. Which of N, Z, Q, R can serve as the universal set?
lines: 2
answer: Q and R. N lacks −1 and 0; Z lacks ½.
```

**In one breath:** U holds everything we talk about; it is chosen, not given by nature.

## A picture for in and out

*NCERT 1.8, Figs 1.2, 1.3*

A **[[Venn diagram|venn-diagram]]** draws $U$ as a rectangle and its subsets as circles. Inside means in, outside means out. One example from here on:

$$\begin{aligned}U&=\{1,2,3,\dots,12\}\\A&=\text{the even numbers in }U\\B&=\text{the multiples of 3 in }U\end{aligned}$$

```ng-figure
id: four-regions
title: Two circles, four regions
svg:
<svg viewBox="0 0 340 202" role="img" aria-label="U holds 1 to 12. Circle A holds the even numbers, circle B the multiples of 3. 6 and 12 lie in both, 1, 5, 7 and 11 in neither" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="6" width="328" height="190" rx="6"/><circle cx="130" cy="102" r="68" class="u" stroke-width="2"/><circle cx="210" cy="102" r="68" class="u" stroke-width="2"/><text x="78" y="40" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">A</text><text x="262" y="40" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">B</text><text x="20" y="26" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">U</text><text x="88" y="91" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">2</text><text x="108" y="73" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">4</text><text x="82" y="117" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">8</text><text x="104" y="141" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">10</text><text x="170" y="93" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">6</text><text x="170" y="127" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">12</text><text x="246" y="93" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">3</text><text x="240" y="127" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">9</text><text x="28" y="113" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="40" y="181" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">5</text><text x="304" y="181" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">7</text><text x="310" y="89" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">11</text></svg>
caption: In A? In B? Four regions, and exactly one place for each number.
part: 60, 82 | In A, not in B | 2, 4, 8, 10
part: 170, 58 | In A and in B | 6, 12
part: 284, 122 | In B, not in A | 3, 9
part: 170, 182 | In neither | 1, 5, 7, 11
```

Fill the **middle first**, then the rest of each circle, and last the outside.

```ng-draw
id: draw-four-regions
title: Draw the four regions and place 1 to 12
svg: ref: notes#four-regions
time: 4
```

<aside class="side-note"><b>Side note:</b> John Venn published these diagrams in 1880. He died in 1923; the date 1883 printed in some copies of the book is a slip.</aside>

```ng-explain
id: place-check
prompt: In the same picture, where would 15, 16 and 24 go if U were {1, 2, …, 24}?
lines: 2
answer: 15 in B only (odd, multiple of 3); 16 in A only (even, not a multiple of 3); 24 in the middle.
```

**In one breath:** Two circles cut U into four regions: A only, both, B only, neither.

## Union: in at least one

*NCERT 1.9.1, Definition 5 · Examples 12–14 · Exercise 1.4, Q 1–4*

<figure class="fig" id="union-fig">
<svg viewBox="0 0 340 202" role="img" aria-label="A ∪ B, both circles, is gold" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M167.8,45.5L164.0,43.1L160.1,41.0L156.0,39.2L151.9,37.6L147.6,36.3L143.3,35.3L138.9,34.6L134.4,34.1L130.0,34.0L125.6,34.1L121.1,34.6L116.7,35.3L112.4,36.3L108.1,37.6L104.0,39.2L99.9,41.0L96.0,43.1L92.2,45.5L88.6,48.1L85.2,50.9L81.9,53.9L78.9,57.2L76.1,60.6L73.5,64.2L71.1,68.0L69.0,71.9L67.2,76.0L65.6,80.1L64.3,84.4L63.3,88.7L62.6,93.1L62.1,97.6L62.0,102.0L62.1,106.4L62.6,110.9L63.3,115.3L64.3,119.6L65.6,123.9L67.2,128.0L69.0,132.1L71.1,136.0L73.5,139.8L76.1,143.4L78.9,146.8L81.9,150.1L85.2,153.1L88.6,155.9L92.2,158.5L96.0,160.9L99.9,163.0L104.0,164.8L108.1,166.4L112.4,167.7L116.7,168.7L121.1,169.4L125.6,169.9L130.0,170.0L134.4,169.9L138.9,169.4L143.3,168.7L147.6,167.7L151.9,166.4L156.0,164.8L160.1,163.0L164.0,160.9L167.8,158.5L170.0,156.9L172.2,158.5L176.0,160.9L179.9,163.0L184.0,164.8L188.1,166.4L192.4,167.7L196.7,168.7L201.1,169.4L205.6,169.9L210.0,170.0L214.4,169.9L218.9,169.4L223.3,168.7L227.6,167.7L231.9,166.4L236.0,164.8L240.1,163.0L244.0,160.9L247.8,158.5L251.4,155.9L254.8,153.1L258.1,150.1L261.1,146.8L263.9,143.4L266.5,139.8L268.9,136.0L271.0,132.1L272.8,128.0L274.4,123.9L275.7,119.6L276.7,115.3L277.4,110.9L277.9,106.4L278.0,102.0L277.9,97.6L277.4,93.1L276.7,88.7L275.7,84.4L274.4,80.1L272.8,76.0L271.0,71.9L268.9,68.0L266.5,64.2L263.9,60.6L261.1,57.2L258.1,53.9L254.8,50.9L251.4,48.1L247.8,45.5L244.0,43.1L240.1,41.0L236.0,39.2L231.9,37.6L227.6,36.3L223.3,35.3L218.9,34.6L214.4,34.1L210.0,34.0L205.6,34.1L201.1,34.6L196.7,35.3L192.4,36.3L188.1,37.6L184.0,39.2L179.9,41.0L176.0,43.1L172.2,45.5L170.0,47.1Z" fill-rule="evenodd" fill="#E0B400" fill-opacity="0.5" stroke="none"/><rect x="6" y="6" width="328" height="190" rx="6"/><circle cx="130" cy="102" r="68" class="u" stroke-width="2"/><circle cx="210" cy="102" r="68" class="u" stroke-width="2"/><text x="78" y="40" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">A</text><text x="262" y="40" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">B</text><text x="20" y="26" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">U</text><text x="88" y="91" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">2</text><text x="108" y="73" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">4</text><text x="82" y="117" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">8</text><text x="104" y="141" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">10</text><text x="170" y="93" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">6</text><text x="170" y="127" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">12</text><text x="246" y="93" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">3</text><text x="240" y="127" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">9</text><text x="28" y="113" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="40" y="181" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">5</text><text x="304" y="181" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">7</text><text x="310" y="89" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">11</text></svg>
<figcaption>A ∪ B = {2, 3, 4, 6, 8, 9, 10, 12}.</figcaption>
</figure>

The **[[union]]** collects everything that is in $A$ **or** in $B$:

$$A\cup B=\{x:x\in A\text{ or }x\in B\}$$

In mathematics *or* includes *both*. So 6 and 12 are in the union, written once each.

The union has 8 members, not 10: the two in the middle would count twice.

If $B\subset A$, the union brings nothing new: $A\cup B=A$.

```ng-numerical
id: num-union
title: Multiples of 2 or 3
question: Let $U=\{1,2,\dots,{{N}}\}$. How many members of $U$ are multiples of 2 or of 3?
var: k | 3 | 10 | 1
let: N = 6*k
let: a = 3*k
let: b = 2*k
let: m = k
answer: 4*k
dp: 0
tol: 0.01
step: Multiples of 2: {{a}}. Multiples of 3: {{b}}. Multiples of both, that is of 6: {{m}}.
step: Only 2: ${{a}}-{{m}}$. Only 3: ${{b}}-{{m}}$. Both: ${{m}}$.
step: Together $({{a}}-{{m}})+({{b}}-{{m}})+{{m}}=$ **{{4*k:0}}**
```

**In one breath:** A ∪ B: in A, or in B, or in both.

## Intersection: in both

*NCERT 1.9.2, Definition 6 · Examples 15–17 · Exercise 1.4, Q 5–8, 12*

The **[[intersection]]** keeps only what is in $A$ **and** in $B$:

$$A\cap B=\{x:x\in A\text{ and }x\in B\}$$

In our example $A\cap B=\{6,12\}$, the multiples of 6.

<figure class="fig" id="disjoint-fig">
<svg viewBox="0 0 340 146" role="img" aria-label="Left: two circles that do not touch. Right: A inside B, so their common part is A" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="4" width="160" height="112" rx="4"/><circle cx="48" cy="66" r="32" class="u" stroke-width="2"/><circle cx="120" cy="66" r="32" class="u" stroke-width="2"/><text x="22" y="34" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">A</text><text x="147" y="34" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">B</text><text x="84" y="136" font-size="13.5" text-anchor="middle" fill="currentColor" stroke="none">A ∩ B = φ</text><text x="48" y="71" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">2, 4</text><text x="120" y="71" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">1, 3</text><rect x="176" y="4" width="160" height="112" rx="4"/><path d="M276.0,75.3L276.0,72.7L275.6,70.1L274.9,67.6L274.5,66.3L273.3,64.0L272.6,62.9L271.0,60.8L270.1,59.9L268.2,58.1L267.1,57.4L264.8,56.1L263.7,55.5L261.2,54.7L259.9,54.4L257.3,54.0L256.0,54.0L253.4,54.2L252.1,54.4L249.6,55.1L248.3,55.5L246.0,56.7L244.9,57.4L242.8,59.0L241.9,59.9L241.0,60.8L239.4,62.9L238.1,65.2L237.5,66.3L236.7,68.8L236.4,70.1L236.0,72.7L236.0,74.0L236.0,75.3L236.4,77.9L237.1,80.4L237.5,81.7L238.7,84.0L239.4,85.1L240.1,86.2L241.9,88.1L242.8,89.0L244.9,90.6L247.2,91.9L248.3,92.5L250.8,93.3L252.1,93.6L254.7,94.0L256.0,94.0L257.3,94.0L259.9,93.6L261.2,93.3L263.7,92.5L266.0,91.3L267.1,90.6L268.2,89.9L270.1,88.1L271.9,86.2L272.6,85.1L273.3,84.0L274.5,81.7L274.9,80.4L275.6,77.9Z" fill-rule="evenodd" fill="#E0B400" fill-opacity="0.5" stroke="none"/><circle cx="256" cy="62" r="48" class="u" stroke-width="2"/><circle cx="256" cy="74" r="20" class="u" stroke-width="2"/><text x="300" y="26" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">B</text><text x="256" y="79" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">A</text><text x="256" y="136" font-size="13.5" text-anchor="middle" fill="currentColor" stroke="none">A ⊂ B: A ∩ B = A</text></svg>
<figcaption>Two special cases: no common member, and one set inside the other.</figcaption>
</figure>

If $A\cap B=\phi$, the sets are **[[disjoint|disjoint-sets]]**. When A lies inside B, $A\cap B=A$.

```ng-video
id: video-union-intersection
title: Intersection and union of sets | Probability and Statistics | Khan Academy
youtube: https://www.youtube.com/watch?v=jAfNg3ylZAI
channel: Khan Academy
note: Write both sets on paper first and ring the common members. Then read off union and intersection.
```

```ng-mnemonic
id: mn-cup-cap
title: Which is ∪, which is ∩?
trick: **∪ is a cUp: it collects everything. ∩ is a cap: it covers only what is common.**
meaning: ∪ looks like the **U** of **U**nion: **or**.
meaning: ∩ looks like the **n** of i**n**tersectio**n**: a**n**d.
prompt: Which sign means "in A and in B"?
```

```ng-fill
id: intersection-fill
title: Take the common part
cols: A and B | $A\cap B$
row: $\{1,4,9,16\}$ and even numbers | [[{4, 16}]]
row: rectangles and rhombuses | [[squares]]
row: primes and even numbers | [[{2}]]
row: $\mathbf Q$ and $\mathbf T$ | [[φ: disjoint]]
row: factors of 18 and factors of 24 | [[{1, 2, 3, 6}]]
```

**In one breath:** A ∩ B: in A and in B; empty means disjoint.

## Difference: in the first, out of the second

*NCERT 1.9.3, Figs 1.8, 1.9 · Examples 18, 19 · Exercise 1.4, Q 9–11*

<figure class="fig" id="difference">
<svg viewBox="0 0 340 146" role="img" aria-label="Left: only the part of A outside B is gold. Right: only the part of B outside A" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M82.1,32.4L80.0,31.1L77.8,29.9L75.5,28.9L73.2,28.0L70.8,27.3L68.4,26.7L66.0,26.3L63.5,26.1L61.0,26.0L58.5,26.1L56.0,26.3L53.6,26.7L51.2,27.3L48.8,28.0L46.5,28.9L44.2,29.9L42.0,31.1L39.9,32.4L37.9,33.9L35.9,35.4L34.1,37.1L32.4,38.9L30.9,40.9L29.4,42.9L28.1,45.0L26.9,47.2L25.9,49.5L25.0,51.8L24.3,54.2L23.7,56.6L23.3,59.0L23.1,61.5L23.0,64.0L23.1,66.5L23.3,69.0L23.7,71.4L24.3,73.8L25.0,76.2L25.9,78.5L26.9,80.8L28.1,83.0L29.4,85.1L30.9,87.1L32.4,89.1L34.1,90.9L35.9,92.6L37.9,94.1L39.9,95.6L42.0,96.9L44.2,98.1L46.5,99.1L48.8,100.0L51.2,100.7L53.6,101.3L56.0,101.7L58.5,101.9L61.0,102.0L63.5,101.9L66.0,101.7L68.4,101.3L70.8,100.7L73.2,100.0L75.5,99.1L77.8,98.1L80.0,96.9L82.1,95.6L84.0,94.2L81.9,92.6L80.1,90.9L78.4,89.1L76.9,87.1L75.4,85.1L74.1,83.0L72.9,80.8L71.9,78.5L71.0,76.2L70.3,73.8L69.7,71.4L69.3,69.0L69.1,66.5L69.0,64.0L69.1,61.5L69.3,59.0L69.7,56.6L70.3,54.2L71.0,51.8L71.9,49.5L72.9,47.2L74.1,45.0L75.4,42.9L76.9,40.9L78.4,38.9L80.1,37.1L81.9,35.4L84.0,33.8Z" fill-rule="evenodd" fill="#E0B400" fill-opacity="0.5" stroke="none"/><rect x="4" y="4" width="160" height="112" rx="4"/><circle cx="61" cy="64" r="38" class="u" stroke-width="2"/><circle cx="107" cy="64" r="38" class="u" stroke-width="2"/><text x="33.64" y="31.32" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">A</text><text x="134.36" y="31.32" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">B</text><text x="15" y="19" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">U</text><path d="M316.9,61.5L316.7,59.0L316.3,56.6L315.7,54.2L315.0,51.8L314.1,49.5L313.1,47.2L311.9,45.0L310.6,42.9L309.1,40.9L307.6,38.9L305.9,37.1L304.1,35.4L302.1,33.9L300.1,32.4L298.0,31.1L295.8,29.9L293.5,28.9L291.2,28.0L288.8,27.3L286.4,26.7L284.0,26.3L281.5,26.1L279.0,26.0L276.5,26.1L274.0,26.3L271.6,26.7L269.2,27.3L266.8,28.0L264.5,28.9L262.2,29.9L260.0,31.1L257.9,32.4L256.0,33.8L258.1,35.4L259.9,37.1L261.6,38.9L263.1,40.9L264.6,42.9L265.9,45.0L267.1,47.2L268.1,49.5L269.0,51.8L269.7,54.2L270.3,56.6L270.7,59.0L270.9,61.5L271.0,64.0L270.9,66.5L270.7,69.0L270.3,71.4L269.7,73.8L269.0,76.2L268.1,78.5L267.1,80.8L265.9,83.0L264.6,85.1L263.1,87.1L261.6,89.1L259.9,90.9L258.1,92.6L256.0,94.2L257.9,95.6L260.0,96.9L262.2,98.1L264.5,99.1L266.8,100.0L269.2,100.7L271.6,101.3L274.0,101.7L276.5,101.9L279.0,102.0L281.5,101.9L284.0,101.7L286.4,101.3L288.8,100.7L291.2,100.0L293.5,99.1L295.8,98.1L298.0,96.9L300.1,95.6L302.1,94.1L304.1,92.6L305.9,90.9L307.6,89.1L309.1,87.1L310.6,85.1L311.9,83.0L313.1,80.8L314.1,78.5L315.0,76.2L315.7,73.8L316.3,71.4L316.7,69.0L316.9,66.5L317.0,64.0Z" fill-rule="evenodd" fill="#E0B400" fill-opacity="0.5" stroke="none"/><rect x="176" y="4" width="160" height="112" rx="4"/><circle cx="233" cy="64" r="38" class="u" stroke-width="2"/><circle cx="279" cy="64" r="38" class="u" stroke-width="2"/><text x="205.64" y="31.32" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">A</text><text x="306.36" y="31.32" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">B</text><text x="187" y="19" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">U</text><text x="84" y="136" font-size="13.5" text-anchor="middle" fill="currentColor" stroke="none">A − B</text><text x="256" y="136" font-size="13.5" text-anchor="middle" fill="currentColor" stroke="none">B − A</text></svg>
<figcaption>The order matters.</figcaption>
</figure>

$$A-B=\{x:x\in A\text{ and }x\notin B\}$$

In our example $A-B=\{2,4,8,10\}$ and $B-A=\{3,9\}$. 

- $\mathbf R-\mathbf Q=\mathbf T$, the irrational numbers.
- $A-B$, $A\cap B$ and $B-A$ are disjoint in pairs, and together they make $A\cup B$.

```ng-fill
id: difference-fill
title: Strike out
cols: A and B | A − B | B − A
row: letters of PLANE, letters of PLATE | [[{N}]] | [[{T}]]
row: $\{1,2,3\}$ and $\{1,2,3,4\}$ | [[φ]] | [[{4}]]
row: $\{1,3\}$ and $\{2,4\}$ | [[{1, 3}]] | [[{2, 4}]]
```

**In one breath:** A − B: take A, strike out what is in B.

## Joining and cutting intervals

*NCERT 1.6.2 with 1.9*

Let $A=[-2,5)$ and $B=(1,8]$.

<figure class="fig" id="join">
<svg viewBox="0 0 320 206" role="img" aria-label="A runs from minus 2 to 5, B from 1 to 8. Their union, common part and difference are drawn below in gold" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M24,18L306,18" stroke-opacity="0.35"/><path d="M40,18L194,18" class="u" stroke-width="6" stroke-opacity="0.7"/><circle cx="40" cy="18" r="5" fill="currentColor"/><circle cx="194" cy="18" r="5" style="fill:var(--bg, #fff)"/><text x="12" y="23" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">A</text><path d="M24,48L306,48" stroke-opacity="0.35"/><path d="M106,48L260,48" class="u" stroke-width="6" stroke-opacity="0.7"/><circle cx="106" cy="48" r="5" style="fill:var(--bg, #fff)"/><circle cx="260" cy="48" r="5" fill="currentColor"/><text x="12" y="53" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">B</text><path d="M24,92L306,92" stroke-opacity="0.35"/><path d="M40,92L260,92" stroke="#E0B400" stroke-width="6" stroke-opacity="0.85"/><circle cx="40" cy="92" r="5" fill="currentColor"/><circle cx="260" cy="92" r="5" fill="currentColor"/><text x="150" y="82" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">A ∪ B = [−2, 8]</text><path d="M24,132L306,132" stroke-opacity="0.35"/><path d="M106,132L194,132" stroke="#E0B400" stroke-width="6" stroke-opacity="0.85"/><circle cx="106" cy="132" r="5" style="fill:var(--bg, #fff)"/><circle cx="194" cy="132" r="5" style="fill:var(--bg, #fff)"/><text x="150" y="122" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">A ∩ B = (1, 5)</text><path d="M24,172L306,172" stroke-opacity="0.35"/><path d="M40,172L106,172" stroke="#E0B400" stroke-width="6" stroke-opacity="0.85"/><circle cx="40" cy="172" r="5" fill="currentColor"/><circle cx="106" cy="172" r="5" fill="currentColor"/><text x="12" y="177" font-size="13" text-anchor="middle" fill="currentColor" stroke="none"> </text><text x="118" y="163" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none">A − B = [−2, 1]</text><text x="40" y="200" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">−2</text><text x="62" y="200" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">−1</text><text x="84" y="200" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">0</text><text x="106" y="200" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="128" y="200" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">2</text><text x="150" y="200" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">3</text><text x="172" y="200" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">4</text><text x="194" y="200" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">5</text><text x="216" y="200" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">6</text><text x="238" y="200" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">7</text><text x="260" y="200" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">8</text><path d="M40,18L40,186" stroke-dasharray="2 4" stroke-opacity="0.4" stroke-width="1"/><path d="M106,18L106,186" stroke-dasharray="2 4" stroke-opacity="0.4" stroke-width="1"/><path d="M194,18L194,186" stroke-dasharray="2 4" stroke-opacity="0.4" stroke-width="1"/><path d="M260,18L260,186" stroke-dasharray="2 4" stroke-opacity="0.4" stroke-width="1"/></svg>
<figcaption>Blue lines: A and B. Gold: the results. Look hard at each end.</figcaption>
</figure>

Test each end as a number: in or out?

- **1:** in $A$, out of $B$. So it is not in $A\cap B$, but it **is** in $A-B$.
- **5:** out of $A$, in $B$. So it is not in $A\cap B$, and it lies in $B-A=[5,8]$.

:::tip Taking away flips the bracket
Where $B$ starts with a round bracket, $A-B$ stops with a square one. The end point has to go somewhere.
:::

```ng-explain
id: join-check
prompt: Let P = (0, 6] and Q = [4, 9). Find P ∪ Q, P ∩ Q, P − Q and Q − P.
lines: 3
answer: P ∪ Q = (0, 9); P ∩ Q = [4, 6]; P − Q = (0, 4); Q − P = (6, 9).
```

**In one breath:** Draw the lines one below the other and test each end by itself.

## Complement: everybody else

*NCERT 1.10, Definition 7, Fig 1.10 · Examples 20, 21 · Exercise 1.5, Q 1–3, 6, 7*

<figure class="fig" id="complement-fig">
<svg viewBox="0 0 340 202" role="img" aria-label="Everything outside A is gold" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6.0,6.0L6.0,196.0L334.0,196.0L334.0,6.0ZM197.9,106.4L197.4,110.9L196.7,115.3L195.7,119.6L194.4,123.9L192.8,128.0L191.0,132.1L188.9,136.0L186.5,139.8L183.9,143.4L181.1,146.8L178.1,150.1L174.8,153.1L171.4,155.9L167.8,158.5L164.0,160.9L160.1,163.0L156.0,164.8L151.9,166.4L147.6,167.7L143.3,168.7L138.9,169.4L134.4,169.9L130.0,170.0L125.6,169.9L121.1,169.4L116.7,168.7L112.4,167.7L108.1,166.4L104.0,164.8L99.9,163.0L96.0,160.9L92.2,158.5L88.6,155.9L85.2,153.1L81.9,150.1L78.9,146.8L76.1,143.4L73.5,139.8L71.1,136.0L69.0,132.1L67.2,128.0L65.6,123.9L64.3,119.6L63.3,115.3L62.6,110.9L62.1,106.4L62.0,102.0L62.1,97.6L62.6,93.1L63.3,88.7L64.3,84.4L65.6,80.1L67.2,76.0L69.0,71.9L71.1,68.0L73.5,64.2L76.1,60.6L78.9,57.2L81.9,53.9L85.2,50.9L88.6,48.1L92.2,45.5L96.0,43.1L99.9,41.0L104.0,39.2L108.1,37.6L112.4,36.3L116.7,35.3L121.1,34.6L125.6,34.1L130.0,34.0L134.4,34.1L138.9,34.6L143.3,35.3L147.6,36.3L151.9,37.6L156.0,39.2L160.1,41.0L164.0,43.1L167.8,45.5L171.4,48.1L174.8,50.9L178.1,53.9L181.1,57.2L183.9,60.6L186.5,64.2L188.9,68.0L191.0,71.9L192.8,76.0L194.4,80.1L195.7,84.4L196.7,88.7L197.4,93.1L197.9,97.6L198.0,102.0Z" fill-rule="evenodd" fill="#E0B400" fill-opacity="0.5" stroke="none"/><rect x="6" y="6" width="328" height="190" rx="6"/><circle cx="130" cy="102" r="68" class="u" stroke-width="2"/><circle cx="210" cy="102" r="68" class="u" stroke-width="2"/><text x="78" y="40" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">A</text><text x="262" y="40" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">B</text><text x="20" y="26" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">U</text><text x="88" y="91" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">2</text><text x="108" y="73" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">4</text><text x="82" y="117" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">8</text><text x="104" y="141" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">10</text><text x="170" y="93" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">6</text><text x="170" y="127" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">12</text><text x="246" y="93" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">3</text><text x="240" y="127" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">9</text><text x="28" y="113" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="40" y="181" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">5</text><text x="304" y="181" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">7</text><text x="310" y="89" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">11</text></svg>
<figcaption>A′, everything in U outside A: {1, 3, 5, 7, 9, 11}. It includes a part of B.</figcaption>
</figure>

The **[[complement]]** of $A$ is what is left of $U$:

$$A'=\{x:x\in U\text{ and }x\notin A\}=U-A$$

It depends on $U$: in $\{1,\dots,12\}$ the even numbers have a complement of 6 members, in $\mathbf N$ an infinite one.

:::formula Laws of the complement
$A\cup A'=U$ and $A\cap A'=\phi$

$(A')'=A$

$\phi'=U$ and $U'=\phi$
:::

It also turns a difference into an intersection: **in $A$ and out of $B$** is $A-B=A\cap B'$.

```ng-fill
id: complement-fill
title: Everybody else, with U = N
cols: A | A′
row: multiples of 2 | [[odd numbers]]
row: $\{x:x\ge5\}$ | [[{1, 2, 3, 4}]]
row: $\{x:3x+2>14\}$ | [[{1, 2, 3, 4}]]
row: primes | [[1 and the composite numbers]]
row: $\{x:x+4=9\}$ | [[N − {5}]]
```

**In one breath:** A′ is U without A; change U and A′ changes.

## Four regions, four blood groups

*An example of ours for 1.8 to 1.10*

A red blood cell may carry marker A, marker B, both or neither. Two questions, four regions: these are the four ABO groups.

```ng-figure
id: blood-groups
title: The ABO groups as sets
svg:
<svg viewBox="0 0 340 164" role="img" aria-label="Red cells sorted by two markers. A only is group A, B only is group B, both is AB, neither is O" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="6" width="328" height="152" rx="6"/><circle cx="130" cy="84" r="58" class="u" stroke-width="2"/><circle cx="210" cy="84" r="58" class="u" stroke-width="2"/><text x="62" y="30" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">has A</text><text x="278" y="30" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">has B</text><text x="104" y="80" font-size="20" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">A</text><text x="104" y="98" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">A only</text><text x="170" y="80" font-size="20" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">AB</text><text x="170" y="98" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">both</text><text x="236" y="80" font-size="20" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">B</text><text x="236" y="98" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">B only</text><text x="36" y="126" font-size="20" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">O</text><text x="36" y="144" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">neither</text></svg>
caption: Circle A: all people whose cells carry marker A. Group A is only the left part of it.
part: 104, 122 | Group A = A − B | Marker A but not B.
part: 170, 122 | Group AB = A ∩ B | Both markers.
part: 36, 94 | Group O = (A ∪ B)′ | Neither marker.
```

A person of group AB is in **both** circles, so "carries marker A" means group A or group AB.

A third question, the Rh marker, doubles the four groups: O+, O−, A+ and so on, $2^3=8$. The doubling again.

<aside class="side-note"><b>Side note:</b> blood has many more markers than these three, so a hospital tests the two samples together before a transfusion.</aside>

```ng-explain
id: blood-check
prompt: In a class of 30, the cells of 11 students carry marker A, those of 9 carry marker B, and 3 carry both. How many students have group A, B, AB and O?
lines: 3
answer: AB 3; A only 11 − 3 = 8; B only 9 − 3 = 6; O 30 − (8 + 3 + 6) = 13. Always fill the middle first.
```

**In one breath:** n yes-or-no questions split U into 2ⁿ regions.

## Turn the sign over: De Morgan's laws

*NCERT 1.10 · Example 22 · Exercise 1.5, Q 4, 5*

Who is **not** (over 60 **or** unwell)? Somebody who is not over 60 **and** not unwell. When *not* moves inside the bracket, *or* turns into *and*.

```ng-steps
id: steps-demorgan
title: Shade A′, then B′
svg:
<svg viewBox="0 0 340 196" role="img" aria-label="Two circles. Lines one way cover all outside A, lines the other way all outside B; where both cross lies outside both circles" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><g data-step="1"><rect x="6" y="6" width="328" height="184" rx="6"/><circle cx="130" cy="98" r="62" class="u" stroke-width="2"/><circle cx="210" cy="98" r="62" class="u" stroke-width="2"/><text x="80" y="40" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">A</text><text x="262" y="40" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">B</text></g><g data-step="2"><path d="M331,6L334,9M320,6L334,20M309,6L334,31M298,6L334,42M287,6L334,53M276,6L334,64M265,6L334,75M254,6L334,86M243,6L334,97M232,6L334,108M221,6L334,119M210,6L334,130M199,6L334,141M188,6L334,152M177,6L334,163M166,6L334,174M155,6L334,185M144,6L328,190M133,6L317,190M122,6L160,44M184,68L306,190M111,6L142,37M191,86L295,190M100,6L130,36M192,98L284,190M89,6L120,37M191,108L273,190M78,6L111,39M189,117L262,190M67,6L103,42M186,125L251,190M56,6L96,46M182,132L240,190M45,6L90,51M177,138L229,190M34,6L84,56M172,144L218,190M23,6L79,62M166,149L207,190M12,6L75,69M159,153L196,190M6,11L72,77M151,156L185,190M6,22L69,85M143,159L174,190M6,33L68,95M133,160L163,190M6,44L69,107M121,159L152,190M6,55L73,122M106,155L141,190M6,66L130,190M6,77L119,190M6,88L108,190M6,99L97,190M6,110L86,190M6,121L75,190M6,132L64,190M6,143L53,190M6,154L42,190M6,165L31,190M6,176L20,190M6,187L9,190" stroke-width="1" stroke-opacity="0.55" class="u"/></g><g data-step="3"><path d="M6,11L11,6M6,22L22,6M6,33L33,6M6,44L44,6M6,55L55,6M6,66L66,6M6,77L77,6M6,88L88,6M6,99L99,6M6,110L110,6M6,121L121,6M6,132L132,6M6,143L143,6M6,154L154,6M6,165L165,6M6,176L176,6M6,187L187,6M14,190L198,6M25,190L209,6M36,190L154,72M184,42L220,6M47,190L149,88M200,37L231,6M58,190L148,100M212,36L242,6M69,190L149,110M222,37L253,6M80,190L152,118M230,40L264,6M91,190L155,126M238,43L275,6M102,190L159,133M245,47L286,6M113,190L164,139M251,52L297,6M124,190L169,145M257,57L308,6M135,190L175,150M262,63L319,6M146,190L182,154M266,70L330,6M157,190L190,157M269,78L334,13M168,190L199,159M271,87L334,24M179,190L209,160M272,97L334,35M190,190L221,159M271,109L334,46M201,190L237,154M266,125L334,57M212,190L334,68M223,190L334,79M234,190L334,90M245,190L334,101M256,190L334,112M267,190L334,123M278,190L334,134M289,190L334,145M300,190L334,156M311,190L334,167M322,190L334,178" stroke-width="1" stroke-opacity="0.55"/></g><g data-step="4"><path d="M6.0,6.0L6.0,190.0L334.0,190.0L334.0,6.0ZM170.0,50.7L172.3,48.8L175.6,46.4L179.0,44.3L182.6,42.4L186.3,40.7L190.1,39.3L194.0,38.1L197.9,37.2L201.9,36.5L205.9,36.1L210.0,36.0L214.1,36.1L218.1,36.5L222.1,37.2L226.0,38.1L229.9,39.3L233.7,40.7L237.4,42.4L241.0,44.3L244.4,46.4L247.7,48.8L250.9,51.4L253.8,54.2L256.6,57.1L259.2,60.3L261.6,63.6L263.7,67.0L265.6,70.6L267.3,74.3L268.7,78.1L269.9,82.0L270.8,85.9L271.5,89.9L271.9,93.9L272.0,98.0L271.9,102.1L271.5,106.1L270.8,110.1L269.9,114.0L268.7,117.9L267.3,121.7L265.6,125.4L263.7,129.0L261.6,132.4L259.2,135.7L256.6,138.9L253.8,141.8L250.9,144.6L247.7,147.2L244.4,149.6L241.0,151.7L237.4,153.6L233.7,155.3L229.9,156.7L226.0,157.9L222.1,158.8L218.1,159.5L214.1,159.9L210.0,160.0L205.9,159.9L201.9,159.5L197.9,158.8L194.0,157.9L190.1,156.7L186.3,155.3L182.6,153.6L179.0,151.7L175.6,149.6L172.3,147.2L170.0,145.3L167.7,147.2L164.4,149.6L161.0,151.7L157.4,153.6L153.7,155.3L149.9,156.7L146.0,157.9L142.1,158.8L138.1,159.5L134.1,159.9L130.0,160.0L125.9,159.9L121.9,159.5L117.9,158.8L114.0,157.9L110.1,156.7L106.3,155.3L102.6,153.6L99.0,151.7L95.6,149.6L92.3,147.2L89.1,144.6L86.2,141.8L83.4,138.9L80.8,135.7L78.4,132.4L76.3,129.0L74.4,125.4L72.7,121.7L71.3,117.9L70.1,114.0L69.2,110.1L68.5,106.1L68.1,102.1L68.0,98.0L68.1,93.9L68.5,89.9L69.2,85.9L70.1,82.0L71.3,78.1L72.7,74.3L74.4,70.6L76.3,67.0L78.4,63.6L80.8,60.3L83.4,57.1L86.2,54.2L89.1,51.4L92.3,48.8L95.6,46.4L99.0,44.3L102.6,42.4L106.3,40.7L110.1,39.3L114.0,38.1L117.9,37.2L121.9,36.5L125.9,36.1L130.0,36.0L134.1,36.1L138.1,36.5L142.1,37.2L146.0,38.1L149.9,39.3L153.7,40.7L157.4,42.4L161.0,44.3L164.4,46.4L167.7,48.8Z" fill-rule="evenodd" fill="#E0B400" fill-opacity="0.5" stroke="none"/></g></svg>
step: Two sets A and B in U.
step: Hatch A′: everything outside the circle A.
step: Now hatch B′ the other way: everything outside B.
step: Where **both** hatchings cross is A′ ∩ B′. It is exactly the outside of both circles, (A ∪ B)′.
```

:::formula De Morgan's laws
$$(A\cup B)'=A'\cap B'$$

$$(A\cap B)'=A'\cup B'$$
:::

<figure class="fig" id="demorgan">
<svg viewBox="0 0 340 146" role="img" aria-label="Left: all outside both circles is gold. Right: all but the middle is gold" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M4.0,4.0L4.0,116.0L164.0,116.0L164.0,4.0ZM84.0,33.8L85.9,32.4L88.0,31.1L90.2,29.9L92.5,28.9L94.8,28.0L97.2,27.3L99.6,26.7L102.0,26.3L104.5,26.1L107.0,26.0L109.5,26.1L112.0,26.3L114.4,26.7L116.8,27.3L119.2,28.0L121.5,28.9L123.8,29.9L126.0,31.1L128.1,32.4L130.1,33.9L132.1,35.4L133.9,37.1L135.6,38.9L137.1,40.9L138.6,42.9L139.9,45.0L141.1,47.2L142.1,49.5L143.0,51.8L143.7,54.2L144.3,56.6L144.7,59.0L144.9,61.5L145.0,64.0L144.9,66.5L144.7,69.0L144.3,71.4L143.7,73.8L143.0,76.2L142.1,78.5L141.1,80.8L139.9,83.0L138.6,85.1L137.1,87.1L135.6,89.1L133.9,90.9L132.1,92.6L130.1,94.1L128.1,95.6L126.0,96.9L123.8,98.1L121.5,99.1L119.2,100.0L116.8,100.7L114.4,101.3L112.0,101.7L109.5,101.9L107.0,102.0L104.5,101.9L102.0,101.7L99.6,101.3L97.2,100.7L94.8,100.0L92.5,99.1L90.2,98.1L88.0,96.9L85.9,95.6L84.0,94.2L82.1,95.6L80.0,96.9L77.8,98.1L75.5,99.1L73.2,100.0L70.8,100.7L68.4,101.3L66.0,101.7L63.5,101.9L61.0,102.0L58.5,101.9L56.0,101.7L53.6,101.3L51.2,100.7L48.8,100.0L46.5,99.1L44.2,98.1L42.0,96.9L39.9,95.6L37.9,94.1L35.9,92.6L34.1,90.9L32.4,89.1L30.9,87.1L29.4,85.1L28.1,83.0L26.9,80.8L25.9,78.5L25.0,76.2L24.3,73.8L23.7,71.4L23.3,69.0L23.1,66.5L23.0,64.0L23.1,61.5L23.3,59.0L23.7,56.6L24.3,54.2L25.0,51.8L25.9,49.5L26.9,47.2L28.1,45.0L29.4,42.9L30.9,40.9L32.4,38.9L34.1,37.1L35.9,35.4L37.9,33.9L39.9,32.4L42.0,31.1L44.2,29.9L46.5,28.9L48.8,28.0L51.2,27.3L53.6,26.7L56.0,26.3L58.5,26.1L61.0,26.0L63.5,26.1L66.0,26.3L68.4,26.7L70.8,27.3L73.2,28.0L75.5,28.9L77.8,29.9L80.0,31.1L82.1,32.4Z" fill-rule="evenodd" fill="#E0B400" fill-opacity="0.5" stroke="none"/><rect x="4" y="4" width="160" height="112" rx="4"/><circle cx="61" cy="64" r="38" class="u" stroke-width="2"/><circle cx="107" cy="64" r="38" class="u" stroke-width="2"/><text x="33.64" y="31.32" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">A</text><text x="134.36" y="31.32" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">B</text><text x="15" y="19" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">U</text><path d="M176.0,4.0L176.0,116.0L336.0,116.0L336.0,4.0ZM271.0,64.0L270.9,66.5L270.7,69.0L270.3,71.4L269.7,73.8L269.0,76.2L268.1,78.5L267.1,80.8L265.9,83.0L264.6,85.1L263.1,87.1L261.6,89.1L259.9,90.9L258.1,92.6L256.0,94.2L253.9,92.6L252.1,90.9L250.4,89.1L248.9,87.1L247.4,85.1L246.1,83.0L244.9,80.8L243.9,78.5L243.0,76.2L242.3,73.8L241.7,71.4L241.3,69.0L241.1,66.5L241.0,64.0L241.1,61.5L241.3,59.0L241.7,56.6L242.3,54.2L243.0,51.8L243.9,49.5L244.9,47.2L246.1,45.0L247.4,42.9L248.9,40.9L250.4,38.9L252.1,37.1L253.9,35.4L256.0,33.8L258.1,35.4L259.9,37.1L261.6,38.9L263.1,40.9L264.6,42.9L265.9,45.0L267.1,47.2L268.1,49.5L269.0,51.8L269.7,54.2L270.3,56.6L270.7,59.0L270.9,61.5Z" fill-rule="evenodd" fill="#E0B400" fill-opacity="0.5" stroke="none"/><rect x="176" y="4" width="160" height="112" rx="4"/><circle cx="233" cy="64" r="38" class="u" stroke-width="2"/><circle cx="279" cy="64" r="38" class="u" stroke-width="2"/><text x="205.64" y="31.32" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">A</text><text x="306.36" y="31.32" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">B</text><text x="187" y="19" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">U</text><text x="84" y="136" font-size="13.5" text-anchor="middle" fill="currentColor" stroke="none">(A ∪ B)′ = A′ ∩ B′</text><text x="256" y="136" font-size="13.5" text-anchor="middle" fill="currentColor" stroke="none">(A ∩ B)′ = A′ ∪ B′</text></svg>
<figcaption>Out of the union: out of both. Out of the intersection: out of at least one.</figcaption>
</figure>

With our numbers:

$$\begin{aligned}(A\cup B)'&=\{1,5,7,11\}\\ A'&=\{1,3,5,7,9,11\}\\ B'&=\{1,2,4,5,7,8,10,11\}\end{aligned}$$

The first is the common part of the other two.

```ng-mnemonic
id: mn-demorgan
title: De Morgan's laws
trick: **Break the bar, change the sign.**
meaning: The dash over the bracket breaks into a dash on each letter.
meaning: At the same moment ∪ turns into ∩, and ∩ into ∪.
prompt: What becomes of $(A\cap B)'$ when the dash moves inside?
```

```ng-video
id: video-demorgan
title: Demorgan's Law and other properties of Complement sets | Sets | Grade 11 | Math | Khan Academy
youtube: https://www.youtube.com/watch?v=ao8w25ypGXM
channel: Khan Academy India - English
note: Before you watch, shade (A ∩ B)′ and A′ ∪ B′ in two separate pictures and compare them.
```

```ng-draw
id: draw-demorgan
title: Shade both laws
svg: ref: notes#demorgan
time: 4
```

```ng-explain
id: demorgan-check
prompt: A form says: “Do not take this medicine if you are allergic to penicillin or have kidney disease.” Say in one sentence who may take it, and write it with sets P and K.
lines: 2
answer: Only a person who is not allergic to penicillin and has no kidney disease: (P ∪ K)′ = P′ ∩ K′. One “no” is not enough.
```

**In one breath:** Not (or) is and of nots; not (and) is or of nots.

## Prove it: follow one member

*NCERT 1.10 · Exercise 1.4, Q 3 · Miscellaneous Exercise, Q 6*

A Venn diagram shows, numbers check, but neither **proves**. A proof works for all sets. Take **any** member $x$ of the left side, turn signs into words, and arrive on the right.

:::skeleton Worked example: A = (A ∩ B) ∪ (A − B) (3 marks)
Let $x\in A$. Either $x\in B$ or $x\notin B$. [½]

If $x\in B$, then $x\in A\cap B$. If $x\notin B$, then $x\in A-B$. [½]

In both cases $x\in(A\cap B)\cup(A-B)$, so $A\subset(A\cap B)\cup(A-B)$ [½]

Now let $x\in(A\cap B)\cup(A-B)$. [½]

Then $x\in A\cap B$ or $x\in A-B$, and each of these gives $x\in A$ [½]

So the inclusion holds both ways, and the two sets are equal [½]
:::

```ng-derive
id: derive-demorgan
title: Prove De Morgan's first law
prompt: For any two subsets A and B of U, prove that $(A\cup B)'=A'\cap B'$ by following a member $x$.
time: 7
check: Let $x\in(A\cup B)'$. Then $x\in U$ and $x\notin A\cup B$ | 1
check: So $x\notin A$ **and** $x\notin B$, i.e. $x\in A'$ and $x\in B'$, so $x\in A'\cap B'$. Hence $(A\cup B)'\subset A'\cap B'$ | 1
check: Conversely let $x\in A'\cap B'$. Then $x\notin A$ and $x\notin B$, so $x\notin A\cup B$ and $x\in(A\cup B)'$ | 1
check: Hence $A'\cap B'\subset(A\cup B)'$, and by both inclusions the sets are equal | 1
```

**In one breath:** Let x be in the left side, translate, arrive on the right; then come back.

## Three circles, eight regions

*NCERT Fig 1.7 · Exercise 1.4, Q 4, 6 · Miscellaneous Exercise, Q 10*

Add to our example $C$, the factors of 12: $\{1,2,3,4,6,12\}$.

<figure class="fig" id="three-circles">
<svg viewBox="0 0 340 232" role="img" aria-label="Three circles: even numbers, multiples of 3, divisors of 12. 6 and 12 lie in all three, and the part shared by A and B alone is empty" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="6" width="328" height="222" rx="6"/><circle cx="130" cy="88" r="62" class="u" stroke-width="2"/><circle cx="210" cy="88" r="62" class="u" stroke-width="2"/><circle cx="170" cy="152" r="62" class="u" stroke-width="2"/><text x="76" y="42" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">A</text><text x="264" y="42" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">B</text><text x="242" y="200" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">C</text><text x="20" y="26" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">U</text><text x="98" y="69" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">8</text><text x="94" y="97" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">10</text><text x="246" y="83" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">9</text><text x="170" y="195" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="122" y="129" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">2</text><text x="140" y="145" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">4</text><text x="208" y="141" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">3</text><text x="170" y="108" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">6</text><text x="170" y="126" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">12</text><text x="34" y="125" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">5</text><text x="36" y="201" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">7</text><text x="308" y="135" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">11</text></svg>
<figcaption>Three questions, 2 × 2 × 2 = 8 regions. The part in A and B but not in C is empty.</figcaption>
</figure>

An empty region is no mistake. Whatever is in $A$ and in $B$ is also in $C$, that is $A\cap B\subset C$. Always draw all eight regions and let the members decide.

$A\cup B\cup C$ needs no brackets. As soon as ∪ and ∩ are **mixed**, brackets are needed.

```ng-explain
id: three-check
prompt: Read from the picture: A ∩ B ∩ C, (A ∪ B ∪ C)′, C − (A ∪ B) and (A ∩ C) − B.
lines: 2
answer: {6, 12}; {5, 7, 11}; {1}; {2, 4}.
```

**In one breath:** Three circles make eight regions, and some may be empty.

## The distributive laws

*NCERT 1.9.2, Fig 1.7*

You know $a(b+c)=ab+ac$. The [[same law|distributive-law]] holds for sets:

<figure class="fig" id="distributive">
<svg viewBox="0 0 346 142" role="img" aria-label="First B union C, then the part of it inside A; the same part appears when A meets B and A meets C are joined" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M100.2,35.3L99.7,31.9L98.9,28.6L97.6,25.4L95.9,22.5L93.8,19.8L91.4,17.4L88.7,15.3L85.7,13.6L82.6,12.3L79.3,11.4L75.9,11.0L72.5,11.0L69.1,11.4L65.8,12.3L62.7,13.6L59.7,15.3L57.0,17.4L54.6,19.8L52.5,22.5L50.8,25.4L49.5,28.6L48.7,31.9L48.2,35.3L48.2,37.0L48.3,39.5L45.9,40.5L42.9,42.2L40.2,44.3L39.0,45.4L37.8,46.7L35.7,49.4L34.0,52.3L33.3,53.9L32.2,57.1L31.6,60.4L31.4,63.8L31.6,67.2L32.2,70.6L32.7,72.2L34.0,75.4L35.7,78.3L37.8,81.0L39.0,82.3L41.5,84.5L42.9,85.5L44.4,86.4L47.4,87.9L50.7,89.0L52.3,89.4L55.7,89.8L57.4,89.9L59.1,89.8L62.5,89.4L65.8,88.5L67.4,87.9L70.4,86.4L71.9,85.5L74.6,83.4L77.0,81.0L79.1,78.3L80.8,75.4L82.1,72.2L82.9,68.9L83.4,65.5L83.4,63.8L83.3,61.3L85.7,60.3L87.2,59.5L90.1,57.6L91.4,56.5L93.8,54.1L95.9,51.4L96.8,50.0L98.3,46.9L99.4,43.7L99.7,42.0L100.2,38.7Z" fill-rule="evenodd" fill="#E0B400" fill-opacity="0.5" stroke="none"/><rect x="4.48" y="4.2" width="105.84" height="91.56" rx="4"/><circle cx="40.6" cy="36.96" r="26.04" class="u" stroke-width="1.7"/><circle cx="74.2" cy="36.96" r="26.04" class="u" stroke-width="1.7"/><circle cx="57.4" cy="63.84" r="26.04" class="u" stroke-width="1.7"/><text x="15.4" y="17.64" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">A</text><text x="99.4" y="17.64" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">B</text><text x="89.32" y="89.88" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">C</text><path d="M181.6,35.3L181.1,31.9L180.8,30.2L180.3,28.6L179.0,25.4L178.2,23.9L176.3,21.1L174.0,18.5L172.4,17.1L170.8,18.5L168.5,21.1L166.6,23.9L165.1,27.0L164.0,30.2L163.4,33.6L163.2,37.0L163.3,39.5L160.9,40.5L159.4,41.3L156.5,43.2L154.0,45.4L151.7,48.0L149.8,50.8L148.3,53.9L147.2,57.1L146.9,58.8L146.5,61.3L148.9,62.1L152.2,62.8L155.6,63.0L159.0,62.8L162.3,62.1L165.6,61.0L168.6,59.5L171.5,57.6L174.0,55.4L176.3,52.8L177.3,51.4L179.0,48.5L180.3,45.3L181.1,42.0L181.6,38.7Z" fill-rule="evenodd" fill="#E0B400" fill-opacity="0.5" stroke="none"/><rect x="119.48" y="4.2" width="105.84" height="91.56" rx="4"/><circle cx="155.6" cy="36.96" r="26.04" class="u" stroke-width="1.7"/><circle cx="189.2" cy="36.96" r="26.04" class="u" stroke-width="1.7"/><circle cx="172.4" cy="63.84" r="26.04" class="u" stroke-width="1.7"/><text x="130.4" y="17.64" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">A</text><text x="214.4" y="17.64" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">B</text><text x="204.32" y="89.88" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">C</text><path d="M296.4,33.6L296.1,31.9L295.3,28.6L294.0,25.4L293.2,23.9L291.3,21.1L290.2,19.8L289.0,18.5L287.4,17.1L285.8,18.5L283.5,21.1L281.6,23.9L280.1,27.0L279.0,30.2L278.4,33.6L278.2,37.0L278.3,39.5L275.9,40.5L274.4,41.3L271.5,43.2L269.0,45.4L266.7,48.0L264.8,50.8L263.3,53.9L262.2,57.1L261.9,58.8L261.5,61.3L263.9,62.1L267.2,62.8L270.6,63.0L274.0,62.8L277.3,62.1L280.6,61.0L283.6,59.5L286.5,57.6L289.0,55.4L291.3,52.8L293.2,50.0L294.7,46.9L295.8,43.7L296.4,40.4L296.6,37.0Z" fill-rule="evenodd" fill="#E0B400" fill-opacity="0.5" stroke="none"/><rect x="234.48" y="4.2" width="105.84" height="91.56" rx="4"/><circle cx="270.6" cy="36.96" r="26.04" class="u" stroke-width="1.7"/><circle cx="304.2" cy="36.96" r="26.04" class="u" stroke-width="1.7"/><circle cx="287.4" cy="63.84" r="26.04" class="u" stroke-width="1.7"/><text x="245.4" y="17.64" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">A</text><text x="329.4" y="17.64" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">B</text><text x="319.32" y="89.88" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">C</text><text x="57" y="118" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">B ∪ C</text><text x="172" y="118" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">A ∩ (B ∪ C)</text><text x="287" y="118" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">(A ∩ B)</text><text x="287" y="134" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">∪ (A ∩ C)</text><text x="172" y="134" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">cut by A</text><text x="57" y="134" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">first join</text></svg>
<figcaption>Join B and C, then keep the part in A. Or cut each with A and join the pieces.</figcaption>
</figure>

:::formula Distributive laws
$$A\cap(B\cup C)=(A\cap B)\cup(A\cap C)$$

$$A\cup(B\cap C)=(A\cup B)\cap(A\cup C)$$
:::

The second has no partner in arithmetic: $2+3\times4\ne(2+3)\times(2+4)$.

Our example: $B\cup C=\{1,2,3,4,6,9,12\}$, and its part in $A$ is $\{2,4,6,12\}$. On the other side $\{6,12\}\cup\{2,4,6,12\}$ gives the same.

```ng-explain
id: distributive-check
prompt: Check the second law with A = {1, 2}, B = {2, 3}, C = {3, 4}.
lines: 3
answer: B ∩ C = {3}, so the left side is {1, 2, 3}. A ∪ B = {1, 2, 3} and A ∪ C = {1, 2, 3, 4}; their common part is {1, 2, 3}. Equal.
```

**In one breath:** ∩ goes into a union, and ∪ goes into an intersection.

## The laws on one page

*NCERT 1.9.1, 1.9.2, 1.10, lists of properties*

```ng-fill
id: laws-fill
title: Every law comes in two versions
cols: Law | With ∪ | With ∩
row: Commutative | [[$A\cup B=B\cup A$]] | [[$A\cap B=B\cap A$]]
row: Idempotent | [[$A\cup A=A$]] | [[$A\cap A=A$]]
row: With φ | [[$A\cup\phi=A$]] | [[$A\cap\phi=\phi$]]
row: With U | [[$A\cup U=U$]] | [[$A\cap U=A$]]
row: Complement | [[$A\cup A'=U$]] | [[$A\cap A'=\phi$]]
```

The [[associative]] laws let you drop brackets. Swap ∪ with ∩ and $\phi$ with $U$, and one column turns into the other: learn only half.

**In one breath:** Swap ∪ and ∩, φ and U, and a true law stays true.

## Prove it with the laws

*NCERT Miscellaneous Exercise, Q 7, 9*

Some proofs need no $x$. Work as in algebra, one law per line, and **name the law**.

:::skeleton Worked example: simplify (3 marks)
*Show that $(A\cap B)\cup(A\cap B')=A$.*

$(A\cap B)\cup(A\cap B')=A\cap(B\cup B')$, distributive law read backwards [1½]

$=A\cap U$, since $B\cup B'=U$ [1]

$=A$ [½]
:::

When stuck, make a set **longer** first: replace $A$ by $A\cap U$ or $A\cup\phi$. Then the distributive law can work.

```ng-derive
id: derive-absorption
title: Swallowed whole: A ∪ (A ∩ B) = A
prompt: Using the laws of sets (no Venn diagram and no $x$), show that $A\cup(A\cap B)=A$.
time: 4
check: $A\cup(A\cap B)=(A\cap U)\cup(A\cap B)$, since $A=A\cap U$ | 1
check: $=A\cap(U\cup B)$ by the distributive law | 1
check: $=A\cap U=A$ | 1
```

**In one breath:** One law a line, with its name; write A as A ∩ U when stuck.

## Four ways to say the same thing

*NCERT Miscellaneous Exercise, Q 4, 5*

Each of the four means that the region *A only* is empty.

```ng-fill
id: four-ways
title: A ⊂ B, said four ways
cols: In signs | In words
row: $A\subset B$ | [[whoever is in A is in B]]
row: $A-B=\phi$ | [[nobody is in A alone]]
row: $A\cup B=B$ | [[A brings B nothing new]]
row: $A\cap B=A$ | [[all of A is in the common part]]
```

To prove such a list, go round in a circle: first ⇒ second ⇒ third ⇒ fourth ⇒ first.

Taking away more leaves less: if $A\subset B$, then $C-B\subset C-A$. With $C=U$ this says $B'\subset A'$. **The complement turns the order round.**

```ng-explain
id: order-check
prompt: “Every sparrow is a bird.” Say the same with complements, in words and in signs (S for sparrows, B for birds).
lines: 2
answer: Whatever is not a bird is not a sparrow: S ⊂ B gives B′ ⊂ S′.
```

**In one breath:** A ⊂ B: A only is empty, the union is B, the intersection is A.

## What you may not cancel

*NCERT Miscellaneous Exercise, Q 3, 8*

From $2b=2c$ follows $b=c$. With sets this fails.

<figure class="fig" id="cancel">
<svg viewBox="0 0 340 162" role="img" aria-label="A holds 1 and 5, B holds 5 and 7, C holds 5 and 9. Both B and C meet A in 5 alone" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="6" width="328" height="150" rx="6"/><circle cx="112" cy="82" r="60" class="u" stroke-width="2"/><path d="M150,50C200,18 300,14 304,52C306,80 230,84 196,86C168,88 128,106 126,84C126,68 136,58 150,50Z" class="u" stroke-width="2"/><path d="M150,114C200,146 300,150 304,112C306,84 230,80 196,78C168,76 128,58 126,80C126,96 136,106 150,114Z" stroke-dasharray="6 4" stroke-width="2"/><text x="148" y="87" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">5</text><text x="78" y="87" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="262" y="48" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">7</text><text x="262" y="122" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">9</text><text x="66" y="30" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">A</text><text x="314" y="34" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">B</text><text x="314" y="140" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">C</text></svg>
<figcaption>A = {1, 5}, B = {5, 7}, C = {5, 9}. A sees no difference between B and C.</figcaption>
</figure>

The intersection hides whatever $B$ and $C$ have outside $A$. A union with $A$ hides what they have **inside** $A$.

If **both** agree, nothing can hide: $B=C$. Take $x\in B$. If $x\in A$, use the intersections. If $x\notin A$, use the unions. The full proof is on *Sheets*.

```ng-explain
id: cancel-check
prompt: Give three sets with A ∪ B = A ∪ C but B ≠ C.
lines: 2
answer: For example A = {1, 2}, B = {1, 3}, C = {2, 3}: both unions are {1, 2, 3}.
```

**In one breath:** Never cancel A from one equation. Union and intersection together are enough.

## True or false? Hunt with small sets

*NCERT Example 11 · Miscellaneous Exercise, Q 2*

For "true or false, give reasons", try to **break** the claim first, with sets of one or two members. A [[counter-example|counterexample]] is a whole answer. If nothing breaks it, prove it with an $x$.

```ng-compare
id: break-or-prove
title: Break it or prove it
cols: Break it | Prove it
row: Claim | If A ⊄ B, then A ∩ B = φ | If A ⊂ B and B ∩ C = φ, then A ∩ C = φ
row: Work | A = {1, 2}, B = {2}: A ⊄ B, but 2 is common | If x were in A and C, then x ∈ B too, so x ∈ B ∩ C
row: Verdict | false | true
```

Bags inside bags break many claims about ∈. From $A\in B$ and $B\in C$ you cannot conclude $A\in C$: take

$$A=\{1\},\quad B=\{A\},\quad C=\{B\}$$

```ng-fill
id: true-false-fill
title: Your verdict
cols: Claim | Verdict
row: If $x\in A$ and $A\subset B$, then $x\in B$ | [[true: the definition]]
row: If $A\cup B=\phi$, then $A=\phi$ | [[true: A ⊂ A ∪ B]]
row: If $A\cap B=\phi$, then $A=\phi$ or $B=\phi$ | [[false: {1}, {2}]]
row: If $A-B=A$, then $A\cap B=\phi$ | [[true: nothing struck out]]
```

**In one breath:** Try to break it with tiny sets; if you cannot, prove it.

## The six questions, settled

1. **Five best songs.** Not a set: *best* is an opinion.
2. **The two boxes.** Different. $\phi$ has no member, $\{\phi\}$ has one.
3. **Pizzas.** $2^6=64$, one yes or no for each topping.
4. **After 3.** No such number: $(3,\infty)$ has no first member.
5. **Blood groups.** Two markers make 4 groups; with Rh, 8.
6. **The ride.** Those who are 60 or younger **and** well.

```ng-fill
id: say-fill
title: The question says … you write …
cols: The question says | You write
row: “or”, “at least one” | [[∪]]
row: “and”, “both”, “common” | [[∩]]
row: “but not”, “only A” | [[A − B = A ∩ B′]]
row: “neither … nor” | [[(A ∪ B)′ = A′ ∩ B′]]
row: “not both” | [[(A ∩ B)′ = A′ ∪ B′]]
row: “prove that A = B” | [[A ⊂ B, then B ⊂ A]]
row: “verify” | [[work out both sides and compare]]
row: “is it true that …?” | [[one counter-example, or a proof with x]]
```

**In one breath:** In or out? Or, and, but not, not: the four signs of this chapter answer it.

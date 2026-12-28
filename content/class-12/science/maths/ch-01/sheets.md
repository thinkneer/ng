# Ch 1 · Relations and Functions — sheets

## Derivation sheet: Two classes are equal or completely separate

*About 9 lines · 5 minutes · the fact behind every "find the class" question.*

**To prove:** if $R$ is an equivalence relation on $A$, then for any $a,b\in A$ either $[a]=[b]$ or $[a]$ and $[b]$ have no common element.

<figure class="fig">
<svg viewBox="0 0 324 150" role="img" aria-label="Two classes that seem to overlap at c; the chain a to c to b joins them into one" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="118" cy="80" r="62" class="u" stroke-width="2"/><circle cx="206" cy="80" r="62" class="u" stroke-width="2"/><path d="M89.0,80.0L150.0,80.0" class="u" stroke-width="1.8"/><path d="M155.0,80.0L148.0,76.8L148.0,83.2Z" class="uf" fill="currentColor" stroke="none"/><path d="M169.0,80.0L230.0,80.0" class="u" stroke-width="1.8"/><path d="M235.0,80.0L228.0,76.8L228.0,83.2Z" class="uf" fill="currentColor" stroke="none"/><path d="M87.6,84.2Q162.0,140.0 232.4,87.2" stroke="#E0B400" stroke-width="2.4"/><path d="M236.4,84.2L228.9,85.9L232.7,90.9Z" fill="#E0B400" stroke="none"/><circle cx="82" cy="80" r="4" fill="currentColor" stroke="none"/><circle cx="162" cy="80" r="4" fill="currentColor" stroke="none"/><circle cx="242" cy="80" r="4" fill="currentColor" stroke="none"/><text x="82" y="70" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">a</text><text x="162" y="68" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">c</text><text x="242" y="70" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">b</text><text x="50" y="20" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">[a]</text><text x="276" y="20" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">[b]</text></svg>
<figcaption>Suppose two classes shared c. The chain a → c → b joins a to b, and the two classes become one.</figcaption>
</figure>

1. If they have no common element, there is nothing to prove. So let $c$ be in both.
2. Then $(c,a)\in R$ and $(c,b)\in R$.
3. By symmetry, $(a,c)\in R$.
4. By the chain $a\to c\to b$:
$$(a,b)\in R$$
5. Now take any $x\in[a]$, so $(x,a)\in R$. With $(a,b)\in R$ the chain gives $(x,b)\in R$, so $x\in[b]$. Hence all of $[a]$ lies inside $[b]$.
6. In the same way, starting from $(b,a)\in R$, all of $[b]$ lies inside $[a]$.
$$\boxed{[a]=[b]}$$
7. Every $a$ is in $[a]$, because $R$ is reflexive. So no element is left out, and the classes split $A$ completely.

**Marks examiners look for:** the common element $c$ named · symmetry used before the chain · both inclusions, not only one.

**What to notice:** each of the three properties is used exactly where it is needed. Drop one and the heaps fall apart.

## Famous problem: The full hotel with room for one more

A hotel has rooms numbered 1, 2, 3, … without end. Every room is taken. A new guest arrives. The mathematician David Hilbert told this story in his lectures in the 1920s, and his manager does not send the guest away.

<figure class="fig">
<svg viewBox="0 0 350 112" role="img" aria-label="Hotel rooms 1 to 6 and on; every guest moves one room up and room 1 becomes free" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="22" y="18" width="34" height="46"/><text x="39" y="46" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">1</text><path d="M40.9,66.3Q66.0,96.0 87.8,70.1" class="u" stroke-width="1.8"/><path d="M91.1,66.3L84.1,69.6L89.0,73.7Z" class="uf" fill="currentColor" stroke="none"/><rect x="76" y="18" width="34" height="46"/><text x="93" y="46" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">2</text><path d="M94.9,66.3Q120.0,96.0 141.8,70.1" class="u" stroke-width="1.8"/><path d="M145.1,66.3L138.1,69.6L143.0,73.7Z" class="uf" fill="currentColor" stroke="none"/><rect x="130" y="18" width="34" height="46"/><text x="147" y="46" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">3</text><path d="M148.9,66.3Q174.0,96.0 195.8,70.1" class="u" stroke-width="1.8"/><path d="M199.1,66.3L192.1,69.6L197.0,73.7Z" class="uf" fill="currentColor" stroke="none"/><rect x="184" y="18" width="34" height="46"/><text x="201" y="46" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">4</text><path d="M202.9,66.3Q228.0,96.0 249.8,70.1" class="u" stroke-width="1.8"/><path d="M253.1,66.3L246.1,69.6L251.0,73.7Z" class="uf" fill="currentColor" stroke="none"/><rect x="238" y="18" width="34" height="46"/><text x="255" y="46" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">5</text><path d="M256.9,66.3Q282.0,96.0 303.8,70.1" class="u" stroke-width="1.8"/><path d="M307.1,66.3L300.1,69.6L305.0,73.7Z" class="uf" fill="currentColor" stroke="none"/><rect x="292" y="18" width="34" height="46"/><text x="309" y="46" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">6</text><text x="340" y="46" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">…</text><text x="39" y="104" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">free</text><circle cx="39" cy="84" r="4.4" fill="#E0B400" stroke="none"/></svg>
<figcaption>Everybody moves at the same moment, from room n to room n + 1.</figcaption>
</figure>

**Try it on paper.** (a) Which function from $\mathbb N$ to $\mathbb N$ frees room 1? (b) A bus arrives with infinitely many guests, in seats 1, 2, 3, … Find a function for the old guests and one for the new. (c) Why can a hotel with 50 full rooms not do this?

<details><summary>Our worked solution</summary>

**(a)** Use $f(n)=n+1$. If $n_1+1=n_2+1$ then $n_1=n_2$, so $f$ is one-one: nobody shares. But 1 is not an image, as $n+1=1$ gives $n=0\notin\mathbb N$. So $f$ is not onto, and room 1 is free.

**(b)** Send old guests to $g(n)=2n$. It is one-one, and its range is the even numbers, so every odd room is free. Send the guest in seat $k$ to room $h(k)=2k-1$. It is one-one, and its range is the odd numbers.

Every room is odd or even, never both. So all are used and none is shared.

**(c)** On a set of 50 elements, a one-one function to itself gives 50 different images out of 50. So it must be onto, and no room can be left free.

**The idea:** on an infinite set, "one-one" and "onto" can part company. In 1888 Richard Dedekind used this as his definition of an infinite set.

</details>

## Famous problem: The proof that proves too much

Here is a proof that has fooled many good students. *Let $R$ be symmetric and transitive. Take $(a,b)\in R$. By symmetry $(b,a)\in R$. By the chain, $(a,a)\in R$. So $R$ is reflexive. Hence the word "reflexive" in the definition of an equivalence relation is not needed.*

**Try it on paper.** (a) Find the exact word where the proof goes wrong. (b) On $\{1,2,3,4\}$ write a symmetric and transitive relation in which exactly two elements have loops. (c) What extra condition on $R$ would make the proof correct?

<details><summary>Our worked solution</summary>

**(a)** The word is "take". The proof takes a pair $(a,b)$, so it speaks only of an $a$ that is related to something. Reflexive speaks of **every** $a$. An element with no arrow at all is never reached.

**(b)** $\{(1,1),(1,2),(2,1),(2,2)\}$. Elements 3 and 4 are related to nothing. Even the empty relation is symmetric and transitive, with no loops.

**(c)** Suppose every element is related to at least one element. Then for each $a$ there is a $b$ to begin with, and the proof works.

**What to keep:** in an answer, prove reflexive on its own line, for every $a\in A$. Never "get" it from the other two.

</details>

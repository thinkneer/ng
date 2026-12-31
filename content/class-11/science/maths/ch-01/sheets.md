# Ch 1 · Sets — sheets

## Derivation sheet: The second law of De Morgan

*About 10 lines · 6 minutes · the first law is in the notes; this one is a favourite when the paper wants something fresh.*

**To prove:** $(A\cap B)'=A'\cup B'$ for any two subsets $A$ and $B$ of $U$.

<figure class="fig">
<svg viewBox="0 0 340 202" role="img" aria-label="Everything in U except the common part of A and B is gold" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6.0,6.0L6.0,196.0L334.0,196.0L334.0,6.0ZM198.0,102.0L197.9,106.4L197.4,110.9L196.7,115.3L195.7,119.6L194.4,123.9L192.8,128.0L191.0,132.1L188.9,136.0L186.5,139.8L183.9,143.4L181.1,146.8L178.1,150.1L174.8,153.1L171.4,155.9L170.0,156.9L168.6,155.9L165.2,153.1L161.9,150.1L158.9,146.8L156.1,143.4L153.5,139.8L151.1,136.0L149.0,132.1L147.2,128.0L145.6,123.9L144.3,119.6L143.3,115.3L142.6,110.9L142.1,106.4L142.0,102.0L142.1,97.6L142.6,93.1L143.3,88.7L144.3,84.4L145.6,80.1L147.2,76.0L149.0,71.9L151.1,68.0L153.5,64.2L156.1,60.6L158.9,57.2L161.9,53.9L165.2,50.9L168.6,48.1L170.0,47.1L171.4,48.1L174.8,50.9L178.1,53.9L181.1,57.2L183.9,60.6L186.5,64.2L188.9,68.0L191.0,71.9L192.8,76.0L194.4,80.1L195.7,84.4L196.7,88.7L197.4,93.1L197.9,97.6Z" fill-rule="evenodd" fill="#E0B400" fill-opacity="0.5" stroke="none"/><rect x="6" y="6" width="328" height="190" rx="6"/><circle cx="130" cy="102" r="68" class="u" stroke-width="2"/><circle cx="210" cy="102" r="68" class="u" stroke-width="2"/><text x="78" y="40" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">A</text><text x="262" y="40" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">B</text><text x="20" y="26" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">U</text></svg>
<figcaption>Everything except the middle: out of at least one of the two.</figcaption>
</figure>

1. Let $x\in(A\cap B)'$. Then $x\notin A\cap B$.
2. So $x$ is **not in both**. It is missing from at least one of them: $x\notin A$ **or** $x\notin B$.
3. That is, $x\in A'$ or $x\in B'$, so $x\in A'\cup B'$. Hence
$$(A\cap B)'\subset A'\cup B'$$
4. Now let $x\in A'\cup B'$. Then $x\notin A$ or $x\notin B$.
5. So $x$ cannot be in both, $x\notin A\cap B$, and $x\in(A\cap B)'$. Hence
$$A'\cup B'\subset(A\cap B)'$$
6. Both inclusions hold:
$$\boxed{(A\cap B)'=A'\cup B'}$$

**Marks examiners look for:** “let $x$ …” twice · the word **or** in lines 2 and 4 · both inclusions · the conclusion.

**A second way:** put $A'$ and $B'$ into the first law. $(A'\cup B')'=(A')'\cap(B')'=A\cap B$. Now take the complement of both sides.

## Derivation sheet: Union and intersection together leave no choice

*About 9 lines · 5 minutes.*

**To prove:** if $A\cap B=A\cap C$ and $A\cup B=A\cup C$, then $B=C$.

<figure class="fig">
<svg viewBox="0 0 340 162" role="img" aria-label="A holds 1 and 5, B holds 5 and 7, C holds 5 and 9. Both B and C meet A in 5 alone" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="6" width="328" height="150" rx="6"/><circle cx="112" cy="82" r="60" class="u" stroke-width="2"/><path d="M150,50C200,18 300,14 304,52C306,80 230,84 196,86C168,88 128,106 126,84C126,68 136,58 150,50Z" class="u" stroke-width="2"/><path d="M150,114C200,146 300,150 304,112C306,84 230,80 196,78C168,76 128,58 126,80C126,96 136,106 150,114Z" stroke-dasharray="6 4" stroke-width="2"/><text x="148" y="87" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">5</text><text x="78" y="87" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="262" y="48" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">7</text><text x="262" y="122" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">9</text><text x="66" y="30" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">A</text><text x="314" y="34" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">B</text><text x="314" y="140" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">C</text></svg>
<figcaption>One equation alone is not enough: here the intersections agree, the unions do not.</figcaption>
</figure>

1. Let $x\in B$. Either $x\in A$ or $x\notin A$.
2. **If $x\in A$:** $x\in A\cap B=A\cap C$, so $x\in C$.
3. **If $x\notin A$:** $x\in A\cup B=A\cup C$. Since $x\notin A$, it must be in $C$.
4. In both cases $x\in C$, so $B\subset C$.
5. Exchange the names $B$ and $C$: the two given equations stay the same. So $C\subset B$.
$$\boxed{B=C}$$

**The same with laws only:**
$$\begin{aligned}B&=B\cap(A\cup B)\\&=B\cap(A\cup C)\\&=(A\cap B)\cup(B\cap C)\\&=(A\cap C)\cup(B\cap C)\\&=C\cap(A\cup B)\\&=C\cap(A\cup C)=C\end{aligned}$$

**Marks examiners look for:** both cases · which given equation is used in which case · the second inclusion.

## Famous problem: Forty people, forty-five answers

In an office of 40 people, 25 say that they drink tea and 20 say that they drink coffee. That makes 45. Is somebody lying? And how many drink both?

<figure class="fig">
<svg viewBox="0 0 340 162" role="img" aria-label="Two circles, tea 25 and coffee 20, with x people in the middle" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="6" width="328" height="150" rx="6"/><circle cx="130" cy="84" r="60" class="u" stroke-width="2"/><circle cx="210" cy="84" r="60" class="u" stroke-width="2"/><text x="66" y="30" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">tea 25</text><text x="274" y="30" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">coffee 20</text><text x="100" y="89" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">25 − x</text><path d="M189.9,80.1L189.5,76.2L188.8,72.3L188.0,68.5L186.8,64.7L185.4,61.0L183.8,57.5L182.0,54.0L179.9,50.7L177.6,47.5L175.1,44.4L172.4,41.6L170.0,39.3L167.6,41.6L164.9,44.4L162.4,47.5L160.1,50.7L158.0,54.0L156.2,57.5L154.6,61.0L153.2,64.7L152.0,68.5L151.2,72.3L150.5,76.2L150.1,80.1L150.0,84.0L150.1,87.9L150.5,91.8L151.2,95.7L152.0,99.5L153.2,103.3L154.6,107.0L156.2,110.5L158.0,114.0L160.1,117.3L162.4,120.5L164.9,123.6L167.6,126.4L170.0,128.7L172.4,126.4L175.1,123.6L177.6,120.5L179.9,117.3L182.0,114.0L183.8,110.5L185.4,107.0L186.8,103.3L188.0,99.5L188.8,95.7L189.5,91.8L189.9,87.9L190.0,84.0Z" fill-rule="evenodd" fill="#E0B400" fill-opacity="0.5" stroke="none"/><text x="170" y="89" font-size="16" text-anchor="middle" fill="currentColor" stroke="none">x</text><text x="240" y="89" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">20 − x</text><text x="300" y="146" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">none</text></svg>
<figcaption>Let x people drink both.</figcaption>
</figure>

*Try it on paper before you open the solution: find the smallest and the largest possible x.*

<details>
<summary>Our worked solution</summary>

**Nobody lies.** Those who drink both have been counted twice. With $x$ in the middle, the four regions hold

$25-x$ (tea only), $x$ (both), $20-x$ (coffee only), and the rest (neither).

**In at least one circle:**
$$(25-x)+x+(20-x)=45-x$$

This cannot be more than 40, so $45-x\le40$ and $x\ge5$. Also no region may be negative, so $x\le20$.
$$\boxed{5\le x\le20}$$

*At least* 5 people drink both, and then nobody drinks neither. If all 20 coffee drinkers also drink tea, then 15 people drink neither.

**The rule behind it:** $n(A\cup B)=n(A)+n(B)-n(A\cap B)$. Add, then take the middle away once.

This counting formula is class work and not part of the annual paper this year. You will need the same idea for probability in Chapter 14.
</details>

## Famous problem: The barber of the village

In a village one man is the barber. **He shaves exactly those men of the village who do not shave themselves.** Who shaves the barber?

<figure class="fig">
<svg viewBox="0 0 340 132" role="img" aria-label="Two rooms: men who shave themselves and men who do not. The barber stands on the wall between them" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="8" y="8" width="150" height="96" rx="8" class="u" stroke-width="2"/><text x="83" y="26" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">shaves himself</text><rect x="182" y="8" width="150" height="96" rx="8" class="u" stroke-width="2"/><text x="257" y="26" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">does not</text><circle cx="170" cy="68" r="17" style="fill:var(--bg, #fff)"/><text x="170" y="73" font-size="18" text-anchor="middle" fill="currentColor" stroke="none">?</text><text x="170" y="124" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">Where does the barber go?</text></svg>
<figcaption>Two sets that should cover all the men, each man in exactly one.</figcaption>
</figure>

*Write down both possibilities and follow each to its end.*

<details>
<summary>Our worked solution</summary>

**Suppose he shaves himself.** Then he is one of those who shave themselves, and the barber shaves only the others. So he does not shave himself. Contradiction.

**Suppose he does not.** Then he is one of those whom the barber shaves. So he does shave himself. Contradiction again.

Both answers fail. **So there is no such village and no such barber.** The rule sounds clear, but it cannot be satisfied.

Bertrand Russell found the same trap in 1901 with sets. Let $M$ be “the set of all sets that are not members of themselves”. Is $M\in M$? If yes, then no; if no, then yes. So not every rule in words makes a set.

**What we learn for this chapter:** first fix a universal set $U$, then pick members from it. “$\{x:x\in U,\ \dots\}$” is safe. That is why every rule should begin with the home of $x$.
</details>

## Famous problem: As many even numbers as numbers?

Half of the natural numbers are even. So there should be fewer even numbers than natural numbers. Are there?

<figure class="fig">
<svg viewBox="0 0 340 114" role="img" aria-label="Every natural number n is joined to the even number 2n, with nobody left over in either row" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="30" cy="28" r="15" class="u" stroke-width="2"/><text x="30" y="33" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">1</text><path d="M30,46L30,72"/><path d="M26,66L30,73L34,66"/><circle cx="30" cy="92" r="15" stroke="#E0B400" stroke-width="2.4"/><text x="30" y="97" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">2</text><circle cx="80" cy="28" r="15" class="u" stroke-width="2"/><text x="80" y="33" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">2</text><path d="M80,46L80,72"/><path d="M76,66L80,73L84,66"/><circle cx="80" cy="92" r="15" stroke="#E0B400" stroke-width="2.4"/><text x="80" y="97" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">4</text><circle cx="130" cy="28" r="15" class="u" stroke-width="2"/><text x="130" y="33" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">3</text><path d="M130,46L130,72"/><path d="M126,66L130,73L134,66"/><circle cx="130" cy="92" r="15" stroke="#E0B400" stroke-width="2.4"/><text x="130" y="97" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">6</text><circle cx="180" cy="28" r="15" class="u" stroke-width="2"/><text x="180" y="33" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">4</text><path d="M180,46L180,72"/><path d="M176,66L180,73L184,66"/><circle cx="180" cy="92" r="15" stroke="#E0B400" stroke-width="2.4"/><text x="180" y="97" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">8</text><circle cx="230" cy="28" r="15" class="u" stroke-width="2"/><text x="230" y="33" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">5</text><path d="M230,46L230,72"/><path d="M226,66L230,73L234,66"/><circle cx="230" cy="92" r="15" stroke="#E0B400" stroke-width="2.4"/><text x="230" y="97" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">10</text><circle cx="280" cy="28" r="15" class="u" stroke-width="2"/><text x="280" y="33" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">6</text><path d="M280,46L280,72"/><path d="M276,66L280,73L284,66"/><circle cx="280" cy="92" r="15" stroke="#E0B400" stroke-width="2.4"/><text x="280" y="97" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">12</text><text x="326" y="33" font-size="16" text-anchor="middle" fill="currentColor" stroke="none">…</text><text x="326" y="97" font-size="16" text-anchor="middle" fill="currentColor" stroke="none">…</text></svg>
<figcaption>Every number is joined to its double.</figcaption>
</figure>

*How would you compare the number of chairs and of guests in a hall without counting either?*

<details>
<summary>Our worked solution</summary>

**Without counting:** ask everybody to sit down. If no chair is empty and nobody stands, there are equally many.

Do the same here. Seat $n$ on the chair $2n$. The guest 1 sits on 2, the guest 2 on 4, the guest 50 on 100. Every guest has a chair of their own, and every even number $m$ is taken, by the guest $\frac m2$. **Nobody stands, no chair is empty.** In this sense there are equally many.

Yet the even numbers are a **proper subset** of $\mathbf N$. For a finite set that is impossible: a proper subset always has fewer members. An infinite set can be matched with a part of itself. This is the clearest difference between finite and infinite.

Georg Cantor used this matching to compare infinite sets. In 1874 he proved that the real numbers **cannot** be matched with $\mathbf N$: whatever list you make, some real number is missing from it.
</details>

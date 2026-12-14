## Derivation sheet: the nth term of an AP and the sum 1 + 2 + … + n

*About 10 lines · 6 minutes · the two results behind almost every AP answer in this chapter.*

**To prove:** (a) the $n$th term of an AP with first term $a$ and common difference $d$ is $t_n=a+(n-1)d$; (b) $1+2+\dots+n=\dfrac{n(n+1)}{2}$.

<figure class="fig">
<svg viewBox="0 0 260 128" role="img" aria-label="Two staircases of 1, 2, 3, 4, 5, 6 squares, one shaded and one turned round, fit together into a rectangle of 6 rows and 7 columns" fill="none" stroke="currentColor" stroke-width="1"><rect x="70" y="14" width="16" height="16" fill="#E0B400" fill-opacity="0.55"/><rect x="86" y="14" width="16" height="16" class="uf" fill-opacity="0.18"/><rect x="102" y="14" width="16" height="16" class="uf" fill-opacity="0.18"/><rect x="118" y="14" width="16" height="16" class="uf" fill-opacity="0.18"/><rect x="134" y="14" width="16" height="16" class="uf" fill-opacity="0.18"/><rect x="150" y="14" width="16" height="16" class="uf" fill-opacity="0.18"/><rect x="166" y="14" width="16" height="16" class="uf" fill-opacity="0.18"/><rect x="70" y="30" width="16" height="16" fill="#E0B400" fill-opacity="0.55"/><rect x="86" y="30" width="16" height="16" fill="#E0B400" fill-opacity="0.55"/><rect x="102" y="30" width="16" height="16" class="uf" fill-opacity="0.18"/><rect x="118" y="30" width="16" height="16" class="uf" fill-opacity="0.18"/><rect x="134" y="30" width="16" height="16" class="uf" fill-opacity="0.18"/><rect x="150" y="30" width="16" height="16" class="uf" fill-opacity="0.18"/><rect x="166" y="30" width="16" height="16" class="uf" fill-opacity="0.18"/><rect x="70" y="46" width="16" height="16" fill="#E0B400" fill-opacity="0.55"/><rect x="86" y="46" width="16" height="16" fill="#E0B400" fill-opacity="0.55"/><rect x="102" y="46" width="16" height="16" fill="#E0B400" fill-opacity="0.55"/><rect x="118" y="46" width="16" height="16" class="uf" fill-opacity="0.18"/><rect x="134" y="46" width="16" height="16" class="uf" fill-opacity="0.18"/><rect x="150" y="46" width="16" height="16" class="uf" fill-opacity="0.18"/><rect x="166" y="46" width="16" height="16" class="uf" fill-opacity="0.18"/><rect x="70" y="62" width="16" height="16" fill="#E0B400" fill-opacity="0.55"/><rect x="86" y="62" width="16" height="16" fill="#E0B400" fill-opacity="0.55"/><rect x="102" y="62" width="16" height="16" fill="#E0B400" fill-opacity="0.55"/><rect x="118" y="62" width="16" height="16" fill="#E0B400" fill-opacity="0.55"/><rect x="134" y="62" width="16" height="16" class="uf" fill-opacity="0.18"/><rect x="150" y="62" width="16" height="16" class="uf" fill-opacity="0.18"/><rect x="166" y="62" width="16" height="16" class="uf" fill-opacity="0.18"/><rect x="70" y="78" width="16" height="16" fill="#E0B400" fill-opacity="0.55"/><rect x="86" y="78" width="16" height="16" fill="#E0B400" fill-opacity="0.55"/><rect x="102" y="78" width="16" height="16" fill="#E0B400" fill-opacity="0.55"/><rect x="118" y="78" width="16" height="16" fill="#E0B400" fill-opacity="0.55"/><rect x="134" y="78" width="16" height="16" fill="#E0B400" fill-opacity="0.55"/><rect x="150" y="78" width="16" height="16" class="uf" fill-opacity="0.18"/><rect x="166" y="78" width="16" height="16" class="uf" fill-opacity="0.18"/><rect x="70" y="94" width="16" height="16" fill="#E0B400" fill-opacity="0.55"/><rect x="86" y="94" width="16" height="16" fill="#E0B400" fill-opacity="0.55"/><rect x="102" y="94" width="16" height="16" fill="#E0B400" fill-opacity="0.55"/><rect x="118" y="94" width="16" height="16" fill="#E0B400" fill-opacity="0.55"/><rect x="134" y="94" width="16" height="16" fill="#E0B400" fill-opacity="0.55"/><rect x="150" y="94" width="16" height="16" fill="#E0B400" fill-opacity="0.55"/><rect x="166" y="94" width="16" height="16" class="uf" fill-opacity="0.18"/><path d="M70,14 H86 V30 H102 V46 H118 V62 H134 V78 H150 V94 H166 V110 H182" class="u" stroke-width="2.5"/><g fill="currentColor" stroke="none"><text x="126" y="126" font-size="11" text-anchor="middle">7 columns</text><text x="62" y="66" font-size="11" text-anchor="end">6 rows</text></g></svg>
<figcaption>Two copies of 1 + 2 + … + 6 make a 6 × 7 rectangle.</figcaption>
</figure>

1. **Terms as steps.** $t_1=a$, $t_2=a+d$, $t_3=a+2d$: the term in place $k$ carries $k-1$ steps of $d$.
2. **So** $\boxed{t_n=a+(n-1)d}$ (the $n$th term carries $n-1$ steps).
3. **Write the sum twice.** $S=1+2+\dots+n$ and $S=n+(n-1)+\dots+1$.
4. **Add column by column.** Each column is $n+1$; there are $n$ columns:
$$2S=n(n+1)$$
5. **Halve.**
$$\boxed{S=\frac{n(n+1)}{2}}$$
6. **The picture.** Two staircases of $1,2,\dots,n$ squares fill an $n\times(n+1)$ rectangle, which is step 4 drawn.

**Marks examiners look for:** the "$k-1$ steps" reason; the sum written forwards and backwards; "each column is $n+1$, $n$ columns"; both boxed results.

## Famous problem: Virahāṅka's rhythms of eight beats

A line of verse is built from short syllables (1 beat) and long ones (2 beats). In how many different ways can a line of **8 beats** be filled? (Order matters: short-long and long-short are different rhythms.) Try it on paper before you open the solution.

<details><summary>Our worked solution</summary>

Let $V_n$ be the number of rhythms of $n$ beats. One beat: only "short", so $V_1=1$. Two beats: short-short or long, so $V_2=2$.

Any rhythm of $n$ beats **begins** with a short syllable (then $n-1$ beats remain, $V_{n-1}$ ways) or a long one (then $n-2$ beats remain, $V_{n-2}$ ways). No rhythm is in both groups, so

$$V_n=V_{n-1}+V_{n-2}$$

Now just add: 1, 2, 3, 5, 8, 13, 21, **34**. A line of 8 beats can be filled in **34 ways**.

Check a small case by listing: 3 beats gives short-short-short, short-long, long-short: 3 ways ✓. Virahāṅka found this rule by exactly this kind of counting, more than five centuries before the same numbers reached Europe.

</details>

## Famous problem: Grains on a chessboard

An old Indian legend tells of a king who offered the inventor of chess any reward. The inventor asked for 1 grain of rice on the first square of the board, 2 on the second, 4 on the third, doubling on each of the 64 squares. How many grains are on the last square, and about how much rice is on the whole board? Try it on paper before you open the solution.

<details><summary>Our worked solution</summary>

The grains on each square form a GP with $a=1$, $r=2$, so square $n$ holds $2^{n-1}$ grains. The 64th square holds

$$2^{63}\approx9.2\times10^{18}\text{ grains}$$

For the whole board, look at the running totals: 1, 3, 7, 15, 31, …. Each is one less than the next square's count, because adding $2^{n-1}$ to $2^{n-1}-1$ gives $2^n-1$. So the board holds

$$2^{64}-1\approx1.8\times10^{19}\text{ grains}$$

At about 50 grains to a gram, that is about $3.7\times10^{17}$ g, or $3.7\times10^{11}$ tonnes. The whole world harvests roughly 500 million tonnes of rice a year, so the board would need **about 700 years** of the world's rice. Doubling looks harmless for the first few squares; a GP with $r=2$ always wins in the end.

</details>

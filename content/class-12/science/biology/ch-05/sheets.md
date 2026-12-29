# Ch 5 · Molecular Basis of Inheritance — sheets

## Derivation sheet: How much DNA stays hybrid?

*About 7 lines · 5 minutes · 3 marks.*

**To prove:** after $n$ generations in ¹⁴N, the hybrid share of the DNA is $1/2^{n-1}$, and it never reaches zero.

<figure class="fig" id="sheet-tree">
<svg viewBox="0 6 344 158" role="img" aria-label="One heavy molecule doubling three times; exactly two of the molecules keep an old strand" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M155.0,16v16" stroke-width="3"/><path d="M162.0,16v16" stroke-width="3"/><path d="M91.0,58v16" stroke-width="3"/><path d="M98.0,58v16" stroke="#E0B400" stroke-width="3"/><path d="M219.0,58v16" stroke="#E0B400" stroke-width="3"/><path d="M226.0,58v16" stroke-width="3"/><path d="M158.0,36L94.0,54" stroke-width="1" stroke-opacity="0.45"/><path d="M158.0,36L222.0,54" stroke-width="1" stroke-opacity="0.45"/><path d="M59.0,100v16" stroke-width="3"/><path d="M66.0,100v16" stroke="#E0B400" stroke-width="3"/><path d="M123.0,100v16" stroke="#E0B400" stroke-width="3"/><path d="M130.0,100v16" stroke="#E0B400" stroke-width="3"/><path d="M187.0,100v16" stroke="#E0B400" stroke-width="3"/><path d="M194.0,100v16" stroke="#E0B400" stroke-width="3"/><path d="M251.0,100v16" stroke="#E0B400" stroke-width="3"/><path d="M258.0,100v16" stroke-width="3"/><path d="M94.0,78L62.0,96" stroke-width="1" stroke-opacity="0.45"/><path d="M94.0,78L126.0,96" stroke-width="1" stroke-opacity="0.45"/><path d="M222.0,78L190.0,96" stroke-width="1" stroke-opacity="0.45"/><path d="M222.0,78L254.0,96" stroke-width="1" stroke-opacity="0.45"/><path d="M43.0,142v16" stroke-width="3"/><path d="M50.0,142v16" stroke="#E0B400" stroke-width="3"/><path d="M75.0,142v16" stroke="#E0B400" stroke-width="3"/><path d="M82.0,142v16" stroke="#E0B400" stroke-width="3"/><path d="M107.0,142v16" stroke="#E0B400" stroke-width="3"/><path d="M114.0,142v16" stroke="#E0B400" stroke-width="3"/><path d="M139.0,142v16" stroke="#E0B400" stroke-width="3"/><path d="M146.0,142v16" stroke="#E0B400" stroke-width="3"/><path d="M171.0,142v16" stroke="#E0B400" stroke-width="3"/><path d="M178.0,142v16" stroke="#E0B400" stroke-width="3"/><path d="M203.0,142v16" stroke="#E0B400" stroke-width="3"/><path d="M210.0,142v16" stroke="#E0B400" stroke-width="3"/><path d="M235.0,142v16" stroke="#E0B400" stroke-width="3"/><path d="M242.0,142v16" stroke="#E0B400" stroke-width="3"/><path d="M267.0,142v16" stroke="#E0B400" stroke-width="3"/><path d="M274.0,142v16" stroke-width="3"/><path d="M62.0,120L46.0,138" stroke-width="1" stroke-opacity="0.45"/><path d="M62.0,120L78.0,138" stroke-width="1" stroke-opacity="0.45"/><path d="M126.0,120L110.0,138" stroke-width="1" stroke-opacity="0.45"/><path d="M126.0,120L142.0,138" stroke-width="1" stroke-opacity="0.45"/><path d="M190.0,120L174.0,138" stroke-width="1" stroke-opacity="0.45"/><path d="M190.0,120L206.0,138" stroke-width="1" stroke-opacity="0.45"/><path d="M254.0,120L238.0,138" stroke-width="1" stroke-opacity="0.45"/><path d="M254.0,120L270.0,138" stroke-width="1" stroke-opacity="0.45"/><g fill="currentColor" stroke="none" font-size="12"><text x="336" y="29" text-anchor="end" font-size="11">start</text><text x="336" y="71" text-anchor="end" font-size="11">2 of 2</text><text x="336" y="113" text-anchor="end" font-size="11">2 of 4</text><text x="336" y="155" text-anchor="end" font-size="11">2 of 8</text></g>
</svg>
<figcaption>Plain strands are old and heavy, gold ones are new and light. The numbers count the hybrids.</figcaption>
</figure>

1. Start with one DNA molecule. Both its strands are heavy (¹⁵N).
2. Replication is semiconservative: each strand stays whole and gets a new, light partner.
3. After $n$ generations there are $2^n$ molecules.
4. The two old strands still exist. They were separated in the first round, so they are in **2 different** molecules.
5. So 2 molecules are hybrid, for every $n$ from 1 onwards. All the others are light.

$$\boxed{\frac{2}{2^n}=\frac{1}{2^{\,n-1}}}$$

6. Check: $n=1$ gives 1 (all hybrid); $n=2$ gives ½; at 80 minutes, $n=4$ gives ⅛ hybrid and ⅞ light, a ratio of **1 : 7**.

**Go on:** move the cells back into ¹⁵N instead, after one generation in ¹⁴N. What do you see one round later? Every molecule gets a heavy partner strand, so half the DNA is heavy and half is hybrid.

**Marks examiners look for:** $2^n$ molecules, two old strands in two molecules, the ratio, *semiconservative*.

## Famous problem: Three wrongs make a right

In 1961 nobody had yet read a single codon with certainty. Francis Crick, Sydney Brenner and their colleagues worked with a virus of bacteria. They could add or remove single bases in one of its genes, but could not see how many bases made a codon.

- One base added: the protein failed.
- Two bases added: it failed.
- Three bases added, close together: the protein worked again.

What does this prove, and why did the three have to be close together? Try it on paper with THE CAT SAW THE DOG.

<details><summary>Our worked solution</summary>

1. The code is read from a fixed start, in groups, without gaps. If a group has $k$ letters, adding one letter shifts every later group.
2. Adding two still leaves a shift, unless $k=2$. The protein failed, so $k\ne2$.
3. Adding three restores the frame only if 3 is a multiple of $k$. So $k=3$, since $k=1$ is ruled out by the first result.
4. With words: THE CAX TSA WTH EDO G is nonsense from the second word on. Add three letters together, THE CAX YZT SAW THE DOG, and after a short damaged stretch the old words return.
5. Between the first added base and the third, every codon is wrong. If they are close, only a few amino acids are wrong and the protein can still work. If they are far apart, the damaged stretch is long.

**The idea to keep:** they proved that the code is a triplet without reading any of it, only by counting how many mistakes cancel.

</details>

## Famous problem: A hundred years of reading

Someone offers to read your genome aloud, one letter every second, day and night: just one set, 3.3 × 10⁹ letters. When will they finish? How long is the part that codes for proteins? How often will they read a letter that differs from your neighbour's?

<details><summary>Our worked solution</summary>

1. A year has about $60\times60\times24\times365=3.15\times10^7$ seconds.
2. Time for the whole:

$$\frac{3.3\times10^9}{3.15\times10^7}\approx105\text{ years}$$

3. Less than 2 % codes for proteins: 2 % of 105 years is about **2 years**.
4. Two people share 99.9 %, so one letter in 1,000 differs. At one letter a second that is one every 1,000 seconds, about **17 minutes**.

$$\boxed{105\text{ years},\ 2\text{ years},\ 17\text{ minutes}}$$

**The idea to keep:** one small cell of yours does all this copying within the few hours of S phase. It can, because thousands of forks work at once.

</details>

## Famous problem: How many bands make a person?

A laboratory compares places in the DNA where people vary. Suppose that at each place there is a 1 in 4 chance that a stranger matches the sample. The places are independent. Ten places all match a suspect. Is that proof?

<details><summary>Our worked solution</summary>

1. Independent chances multiply:

$$\left(\tfrac14\right)^{10}=\frac{1}{4^{10}}\approx\frac{1}{10.5\text{ lakh}}$$

2. One in ten lakh sounds like proof. Now ask how many people in India, about 145 crore, would match by chance: $1.45\times10^9\div1.05\times10^6\approx$ **1,400 people**.
3. So the match alone does not name the person. With other evidence it is strong; without it, it is not.
4. How many places are needed for fewer than one chance match in the country? $4^{15}\approx1.07\times10^9$ is just short; $4^{16}\approx4.3\times10^9$ is enough. So **16 places**.

$$\boxed{16\text{ places}}$$

5. Two warnings. Identical twins match everywhere. And brothers match far more often than 1 in 4, because they got their DNA from the same parents.

**The idea to keep:** a mismatch at one place can clear a suspect. A match only becomes proof when the numbers are large enough.

</details>

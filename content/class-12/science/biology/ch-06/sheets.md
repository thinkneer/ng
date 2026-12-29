# Ch 6 · Evolution — sheets

## Derivation sheet: Why the frequencies do not change

*About 9 lines · 6 minutes · 3 marks.*

**To prove:** if parents pair by chance and nothing disturbs the population, the frequency of A among the children is again $p$.

<figure class="fig" id="sheet-square">
<svg viewBox="0 0 344 196" role="img" aria-label="A square with sides split 0.7 and 0.3: areas AA 0.49, Aa 0.21 twice, aa 0.09" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="92" y="46" width="98.0" height="98.0" class="uf" fill-opacity="0.4"/><rect x="190.0" y="46" width="42.0" height="98.0" class="uf" fill-opacity="0.15"/><rect x="92" y="144.0" width="98.0" height="42.0" class="uf" fill-opacity="0.15"/><rect x="190.0" y="144.0" width="42.0" height="42.0" fill="#E0B400" fill-opacity="0.8" stroke="currentColor"/><g fill="currentColor" stroke="none" font-size="12"><text x="141.0" y="36" text-anchor="middle">A 0.7</text><text x="211.0" y="36" text-anchor="middle">a 0.3</text><text x="84" y="99.0" text-anchor="end">A 0.7</text><text x="84" y="169.0" text-anchor="end">a 0.3</text><text x="141.0" y="93.0" text-anchor="middle" font-weight="700">AA</text><text x="141.0" y="109.0" text-anchor="middle">0.49</text><text x="211.0" y="93.0" text-anchor="middle" font-weight="700">Aa</text><text x="211.0" y="109.0" text-anchor="middle">0.21</text><text x="141.0" y="162.0" text-anchor="middle" font-weight="700">Aa</text><text x="141.0" y="178.0" text-anchor="middle">0.21</text><text x="211.0" y="162.0" text-anchor="middle" font-weight="700">aa</text><text x="211.0" y="178.0" text-anchor="middle">0.09</text><text x="162.0" y="14" text-anchor="middle" font-size="11">one parent gives</text><text x="24" y="76" text-anchor="middle" font-size="11">the other</text><text x="24" y="90" text-anchor="middle" font-size="11">gives</text></g>
</svg>
<figcaption>The case p = 0.7, q = 0.3. The proof below works for any p.</figcaption>
</figure>

1. Let $p$ and $q$ be the frequencies of A and a, with $p+q=1$.
2. A child gets A from the mother with chance $p$ and A from the father with chance $p$. The two are independent, so AA has frequency $p^2$.
3. In the same way aa has frequency $q^2$.
4. Aa can arise in two ways (A from either parent): $pq+qp=2pq$.
5. Now count alleles in the children. AA gives only A. Aa gives A in half its alleles.

$$p'=p^2+\tfrac12(2pq)$$

$$p'=p(p+q)$$

$$\boxed{p'=p}$$

6. The same is true in the next generation, and the next.

**Go on:** nowhere did we use which allele is dominant. So dominance alone can never make an allele more common.

**Marks examiners look for:** $p+q=1$, multiplying chances, the 2 in $2pq$, half of $2pq$ in step 5, the conclusion in words.

## Famous problem: The allele that would not die

A recessive allele has frequency $q_0=0.5$. From now on, nobody with genotype aa leaves any children. How many generations until the frequency is 0.05? How many more until it is 0.005?

<details><summary>Our worked solution</summary>

1. Parents are now only AA ($p^2$) and Aa ($2pq$). Their total is $p^2+2pq=p(1+q)$.
2. Only Aa carries a, in half its alleles, so the new frequency is

$$q_1=\frac{pq}{p(1+q)}=\frac{q}{1+q}$$

3. Turn it upside down:

$$\frac1{q_1}=\frac1q+1$$

So $\dfrac1q$ goes up by exactly 1 in each generation.
4. Start: $\dfrac1{0.5}=2$. Target 0.05 means $\dfrac1q=20$. That takes **18 generations**.
5. Target 0.005 means $\dfrac1q=200$. That takes **180 more**.

$$\boxed{18,\text{ then }180\text{ more}}$$

6. For people, at 25 years a generation, 180 generations is 4500 years.

**The idea to keep:** the rarer a recessive allele is, the better it hides in healthy carriers. Selection on aa can never quite finish the job.

</details>

## Famous problem: One cell in a hundred million

An infection has $10^8$ bacteria. A resistance mutation occurs about once in $10^7$ cell divisions. The antibiotic kills every sensitive cell. Survivors double every 30 minutes. If the body did nothing at all, how soon would the number be back to $10^8$?

<details><summary>Our worked solution</summary>

1. Before the drug, about $\dfrac{10^8}{10^7}=10$ resistant cells are already there. (This is a rough count: a cell that mutated early would have left more copies.)
2. After the drug only these 10 are left. To return to $10^8$ they must grow $10^7$ times.
3. Each doubling multiplies by 2. Since $2^{23}\approx8.4\times10^6$ and $2^{24}\approx1.7\times10^7$, it takes about **23 doublings**.
4. Time: $23\times30$ minutes $\approx11.5$ hours.

$$\boxed{\text{about half a day}}$$

5. In life the body's defences usually deal with the last few cells. That is why a drug works even though it rarely kills everything.
6. Two drugs together: a cell must resist both. If the chances are independent, that is one in $10^{14}$, far more than the cells present. This is why tuberculosis is treated with several drugs at once.

**The idea to keep:** the drug did not make the 10 cells. It removed the other 99,999,990.

</details>

## Famous problem: How many ancestors did you have?

You have 2 parents, 4 grandparents, 8 great-grandparents. Go back 40 generations, about 1000 years. How many ancestors should you have? What is wrong?

<details><summary>Our worked solution</summary>

1. Places in the family tree double each generation: $2^{40}\approx1.1\times10^{12}$, about **1.1 lakh crore**.
2. The world had only about 30 crore ($3\times10^8$) people 1000 years ago.
3. So the places must be filled by the same people again and again. On average each person would stand in

$$\frac{1.1\times10^{12}}{3\times10^8}\approx3700\text{ places}$$

4. The branches of your tree, followed back, join. So do the branches of any two people.

$$\boxed{\text{family trees must share ancestors}}$$

**The idea to keep:** common ancestry is not a strange claim about apes. It follows from counting, first for two strangers in a bus, and with enough time for all living things.

</details>

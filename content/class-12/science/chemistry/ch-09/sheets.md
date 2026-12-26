# Ch 9 · Amines — sheets

## Derivation sheet: How much of an amine is ionised?

*About 10 lines · 7 minutes · 3 marks.*

**To prove:** for a base and its own ion, $K_a\times K_b=K_w$. The share present as the ion then depends only on p$K_a$ − pH. At pH 7.4 it is 99.95 % for ethanamine and 0.17 % for aniline.

<figure class="fig" id="sheet-ion-share">
<svg viewBox="0 0 344 128" role="img" aria-label="Share of ethanamine and aniline present as ions at pH 7.4" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><text x="8" y="40.5" text-anchor="start" fill="currentColor" stroke="none">ethanamine</text><rect x="126" y="24" width="150" height="24" rx="4" fill="currentColor" fill-opacity="0.07"/><rect x="126" y="24" width="149.9" height="24" rx="4" fill="#E0B400" fill-opacity="0.6" stroke="#E0B400"/><text x="284" y="40.5" text-anchor="start" fill="currentColor" stroke="none">99.95 %</text><text x="8" y="90.5" text-anchor="start" fill="currentColor" stroke="none">aniline</text><rect x="126" y="74" width="150" height="24" rx="4" fill="currentColor" fill-opacity="0.07"/><rect x="126" y="74" width="2.0" height="24" rx="4" fill="#E0B400" fill-opacity="0.6" stroke="#E0B400"/><text x="284" y="90.5" text-anchor="start" fill="currentColor" stroke="none">0.17 %</text></svg>
<figcaption>Same water, same pH, two very different fates.</figcaption>
</figure>

1. The base takes a proton from water:

$$K_b=\frac{[\ce{RNH3+}][\ce{OH-}]}{[\ce{RNH2}]}$$

2. Its ion can give the proton back:

$$K_a=\frac{[\ce{RNH2}][\ce{H+}]}{[\ce{RNH3+}]}$$

3. Multiply. The amine and its ion both cancel:

$$K_a\times K_b=[\ce{H+}][\ce{OH-}]=K_w$$

$$\boxed{pK_a+pK_b=14}\quad(298\text{ K})$$

4. From step 2, call the ratio of ion to free amine $r$:

$$r=\frac{[\ce{RNH3+}]}{[\ce{RNH2}]}=\frac{[\ce{H+}]}{K_a}$$

$$\boxed{r=10^{\,pK_a-pH}}$$

5. The share present as the ion is $\dfrac{r}{1+r}$.
6. **Ethanamine:** p$K_b$ = 3.29, so p$K_a$ = 10.71. At pH 7.4, $r=10^{3.31}=2040$. Share = 99.95 %.
7. **Aniline:** p$K_b$ = 9.38, so p$K_a$ = 4.62. At pH 7.4, $r=10^{-2.78}=0.00166$. Share = 0.17 %.

At the pH of blood, an alkyl amine is almost all ion and aniline is almost all molecule. A shared lone pair decides which one it is.

**Marks examiners look for:** both expressions, the cancelling, and p$K_a$ taken for the **ion**, not for the amine.

## Derivation sheet: Name an amine from a gas jar

*About 9 lines · 6 minutes · 3 marks.*

**To prove:** 0.295 g of a primary aliphatic amine that gives 112 mL of nitrogen at STP must be $\ce{C3H9N}$.

<figure class="fig" id="sheet-gas-jar">
<svg viewBox="0 0 344 118" role="img" aria-label="Amine plus nitrous acid gives one nitrogen molecule for each amine group" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="8" y="30" width="112" height="46" rx="10" fill="currentColor" fill-opacity="0.07"/><rect x="236" y="30" width="100" height="46" rx="10" fill="#E0B400" fill-opacity="0.35" stroke="#E0B400"/><text x="64" y="57.5" text-anchor="middle" fill="currentColor" stroke="none">0.295 g amine</text><text x="286" y="57.5" text-anchor="middle" fill="currentColor" stroke="none">112 mL N₂</text><path d="M128,53L222,53" stroke-width="1.6"/><path d="M228,53L220,56.6L220,49.4Z" fill="currentColor" stroke="none"/><text x="178" y="40.5" text-anchor="middle" fill="currentColor" stroke="none">HNO₂</text><text x="172" y="104.5" text-anchor="middle" fill="currentColor" stroke="none">one –NH₂ gives one N₂</text></svg>
<figcaption>Weigh the amine, measure the gas.</figcaption>
</figure>

1. The reaction with nitrous acid:

$$\begin{aligned}&\ce{RNH2 + HNO2}\\&\ce{-> ROH + N2 + H2O}\end{aligned}$$

2. One –NH₂ group gives one molecule of $\ce{N2}$. For $x$ such groups in a molecule:

$$n_{\text{amine}}=\frac{n_{\ce{N2}}}{x}$$

3. Moles of nitrogen (22.4 L mol⁻¹ at STP):

$$n_{\ce{N2}}=\frac{112}{22400}=0.00500$$

4. So the molar mass is

$$M=\frac{0.295\,x}{0.00500}$$

$$\boxed{M=59x\ \text{g mol}^{-1}}$$

5. With one group, $x=1$ and $M=59$. Take away –NH₂ (16): the rest is 43, which is $\ce{C3H7}$. The amine is $\ce{C3H9N}$.
6. Only two primary amines fit: propan-1-amine and propan-2-amine.
7. To choose, test the alcohol formed. Propan-2-ol gives yellow iodoform; propan-1-ol does not.

The same gas jar once counted the free –NH₂ groups in proteins.

**Marks examiners look for:** the 1 : 1 mole ratio, the molar mass with its unit, and both isomers.

## Famous problem: Why will the tooth not go numb?

*A dentist's chair, any day of the week. Think first, then open the solution.*

In 1905 Alfred Einhorn made procaine, an injection that numbs a small area. Lidocaine and most later local anaesthetics keep the same trick: a **tertiary amine** at one end of the molecule.

The free amine B slips through the fatty membrane of a nerve. Its ion $\ce{BH+}$ cannot. Inside, the amine picks up a proton again, and it is mostly the ion that blocks the nerve. For lidocaine, p$K_a$ of $\ce{BH+}$ is 7.9.

Healthy tissue is at pH 7.4. Around an infected tooth it is more acidic; take pH 6.4. The same injection now works poorly.

<figure class="fig" id="sheet-numb">
<svg viewBox="0 0 344 128" role="img" aria-label="Share of anaesthetic present as free amine in healthy and inflamed tissue" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><text x="8" y="40.5" text-anchor="start" fill="currentColor" stroke="none">healthy, pH 7.4</text><rect x="126" y="24" width="150" height="24" rx="4" fill="currentColor" fill-opacity="0.07"/><rect x="126" y="24" width="36.0" height="24" rx="4" fill="#E0B400" fill-opacity="0.6" stroke="#E0B400"/><text x="284" y="40.5" text-anchor="start" fill="currentColor" stroke="none">24 %</text><text x="8" y="90.5" text-anchor="start" fill="currentColor" stroke="none">inflamed, pH 6.4</text><rect x="126" y="74" width="150" height="24" rx="4" fill="currentColor" fill-opacity="0.07"/><rect x="126" y="74" width="4.7" height="24" rx="4" fill="#E0B400" fill-opacity="0.6" stroke="#E0B400"/><text x="284" y="90.5" text-anchor="start" fill="currentColor" stroke="none">3.1 %</text></svg>
<figcaption>Free amine ready to cross into the nerve.</figcaption>
</figure>

**Try on paper:** (a) Find the share of free amine at pH 7.4. (b) Repeat at pH 6.4. (c) By what factor has it fallen? (d) A dentist may add a little sodium hydrogencarbonate to the injection. Why should this help? (e) Why is the anaesthetic sold as its hydrochloride?

<details><summary>Our worked solution</summary>

**(a)** The ratio of free amine to ion is $10^{\,pH-pK_a}$.

$$\frac{[\ce{B}]}{[\ce{BH+}]}=10^{-0.5}=0.316$$

Share $=\dfrac{0.316}{1.316}=$ **24 %**

**(b)**

$$\frac{[\ce{B}]}{[\ce{BH+}]}=10^{-1.5}=0.0316$$

Share $=\dfrac{0.0316}{1.0316}=$ **3.1 %**

**(c)** $\dfrac{24.0}{3.07}=7.8$. **About eight times less** free amine is ready to cross. Infected tissue has other changes too, but this one can be counted.

**(d)** Hydrogencarbonate raises the pH of the injection. More of the amine is then free, so it crosses sooner.

**(e)** The hydrochloride is ionic and **dissolves in water**. The free amine is oily and hardly dissolves.

One molecule needs both forms: the ion to travel in water, the free amine to cross fat.

</details>

## Famous problem: What was in Sandmeyer's flask?

*ETH Zurich, 1884. Think first, then open the solution.*

Traugott Sandmeyer had trained as an instrument maker. He wanted to join a benzene ring to ethyne. His plan was to warm benzenediazonium chloride with copper(I) acetylide and collect phenylethyne, $\ce{C6H5C#CH}$.

The flask gave off nitrogen, as he hoped. But the main product was something else: an oil that contained chlorine and no triple bond.

<figure class="fig" id="sheet-sandmeyer">
<svg viewBox="0 0 344 176" role="img" aria-label="What Sandmeyer wanted and what he found" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><text x="172" y="22.6" text-anchor="middle" fill="currentColor" stroke="none">C₆H₅N₂⁺ + copper(I) acetylide</text><path d="M130,32L88.8,62.4" stroke-width="1.6"/><path d="M84,66L88.3,58.3L92.6,64.1Z" fill="currentColor" stroke="none"/><path d="M214,32L255.2,62.4" stroke-width="1.6"/><path d="M260,66L251.4,64.1L255.7,58.3Z" fill="currentColor" stroke="none"/><rect x="8" y="72" width="148" height="60" rx="10" fill="currentColor" fill-opacity="0.07" stroke-dasharray="5 4"/><rect x="188" y="72" width="148" height="60" rx="10" fill="#E0B400" fill-opacity="0.35" stroke="#E0B400"/><text x="82" y="95.5" text-anchor="middle" fill="currentColor" stroke="none">C₆H₅–C≡CH</text><text x="82" y="119.5" text-anchor="middle" fill="currentColor" stroke="none">wanted</text><text x="262" y="96.6" text-anchor="middle" fill="currentColor" stroke="none" font-size="16" font-weight="700">?</text><text x="262" y="119.5" text-anchor="middle" fill="currentColor" stroke="none">main product</text><text x="172" y="160.6" text-anchor="middle" fill="currentColor" stroke="none">He had made the salt with HCl.</text></svg>
<figcaption>The plan on the left, the surprise on the right.</figcaption>
</figure>

**Try on paper:** (a) Name the oil. (b) Where did its chlorine come from? (c) Copper(I) acetylide meets acid in the flask. Which copper compound forms? (d) How would you test the idea that this compound, and not the acetylide, did the work? (e) What would you use to put –Br or –CN on the ring?

<details><summary>Our worked solution</summary>

**(a)** **Chlorobenzene**, $\ce{C6H5Cl}$. Nitrogen has left and chlorine has taken its place.

**(b)** From the hydrochloric acid used to make the diazonium salt.

**(c)** The acid destroys the acetylide and leaves **copper(I) chloride**:

$$\begin{aligned}&\ce{Cu2C2 + 2HCl}\\&\ce{-> 2CuCl + C2H2}\end{aligned}$$

**(d)** Leave the acetylide out. Warm the diazonium salt with **copper(I) chloride in HCl** alone. If chlorobenzene still forms, copper(I) chloride is what matters. It does form, and better.

**(e)** $\ce{CuBr}$ with $\ce{HBr}$ gives $\ce{C6H5Br}$. $\ce{CuCN}$ with KCN gives $\ce{C6H5CN}$.

The experiment failed at what it was meant to do. He looked at what it *had* done, and that is the reaction that carries his name.

</details>

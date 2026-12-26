# Ch 2 · Electrochemistry — sheets

## Derivation sheet: From a cell's voltage to its equilibrium constant

*About 7 lines · 5 minutes · 3 marks.*

**To prove:** at 298 K, $\log K_c=\dfrac{nE^\circ_\text{cell}}{0.059}$, and so $\Delta_rG^\circ=-2.303\,RT\log K_c$.

<figure class="fig">
<svg viewBox="0 0 344 212" role="img" aria-label="Voltage of a Daniell cell against the number of powers of ten by which the copper ions have fallen" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M46,172L46.0,23.0"/><path d="M46,16L49.4,23.0L42.6,23.0Z" fill="currentColor" stroke="none"/><path d="M46,172L327.0,172.0"/><path d="M334,172L327.0,175.4L327.0,168.6Z" fill="currentColor" stroke="none"/><path d="M46,40.0L67,51.7L305,172" class="u" stroke-width="2.6"/><path d="M46,172V177"/><text x="46" y="190" text-anchor="middle" fill="currentColor" stroke="none">1</text><path d="M116,172V177"/><text x="116" y="190" text-anchor="middle" fill="currentColor" stroke="none">10⁻¹⁰</text><path d="M186,172V177"/><text x="186" y="190" text-anchor="middle" fill="currentColor" stroke="none">10⁻²⁰</text><path d="M256,172V177"/><text x="256" y="190" text-anchor="middle" fill="currentColor" stroke="none">10⁻³⁰</text><text x="42" y="45" text-anchor="end" fill="currentColor" stroke="none">1.1</text><text x="42" y="176" text-anchor="end" fill="currentColor" stroke="none">0</text><text x="54" y="24" text-anchor="start" fill="currentColor" stroke="none">voltage (V)</text><text x="200" y="207" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">Cu²⁺ left (mol per litre)</text><path d="M67,52L67,172" stroke-dasharray="2 3" stroke-width="1"/><text x="130" y="48" text-anchor="start" fill="currentColor" stroke="none">99.9% used up:</text><text x="130" y="64" text-anchor="start" fill="currentColor" stroke="none">still 1.00 V</text><path d="M126,54L72,51" stroke-dasharray="2 3" stroke-width="1"/><circle cx="305" cy="172" r="5" fill="#E0B400" stroke="none"/><text x="334" y="98" text-anchor="end" fill="currentColor" stroke="none">dead: Q = K</text><path d="M305,104L305,164" stroke-dasharray="2 3" stroke-width="1"/></svg>
<figcaption>As the cell runs, Q grows and the voltage falls. The derivation is about the point where the line meets the axis.</figcaption>
</figure>

1. Write the Nernst equation for the cell reaction: $E_\text{cell}=E^\circ_\text{cell}-\dfrac{2.303\,RT}{nF}\log Q$.
2. At equilibrium no current can flow, so $E_\text{cell}=0$.
3. At equilibrium the reaction quotient is the equilibrium constant: $Q=K_c$.
4. Substitute: $E^\circ_\text{cell}=\dfrac{2.303\,RT}{nF}\log K_c$.
5. At 298 K, $\dfrac{2.303\,RT}{F}=0.059$ V. So $\boxed{\log K_c=\dfrac{nE^\circ_\text{cell}}{0.059}}$
6. Multiply step 4 by $-nF$. The left side becomes $-nFE^\circ_\text{cell}=\Delta_rG^\circ$.
7. So $\boxed{\Delta_rG^\circ=-2.303\,RT\log K_c}$

**Marks examiners look for:** the reason why $E_\text{cell}=0$ (equilibrium), $Q=K_c$, and the value 0.059 with 298 K written.

## Derivation sheet: The strength of a weak acid from its conductivity

*About 7 lines · 5 minutes · 3 marks.*

**To prove:** for a weak acid HA of concentration $c$, $K_a=\dfrac{c\,\Lambda_m^2}{\Lambda_m^\circ(\Lambda_m^\circ-\Lambda_m)}$.

<figure class="fig">
<svg viewBox="0 0 344 208" role="img" aria-label="The same ten ions between plates one centimetre apart, in a small volume and in a large volume" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="50" y="138" width="70" height="32" class="uf" fill="currentColor" fill-opacity="0.14" stroke="none"/><path d="M46,132V170M124,132V170" stroke-width="4"/><path d="M50,170H120" stroke-width="1"/><path d="M50,138H120" stroke-width="1"/><circle cx="60" cy="147" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="72.5" cy="147" r="5" fill="#E0B400" stroke="none"/><circle cx="85" cy="147" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="97.5" cy="147" r="5" fill="#E0B400" stroke="none"/><circle cx="110" cy="147" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="60" cy="161" r="5" fill="#E0B400" stroke="none"/><circle cx="72.5" cy="161" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="85" cy="161" r="5" fill="#E0B400" stroke="none"/><circle cx="97.5" cy="161" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="110" cy="161" r="5" fill="#E0B400" stroke="none"/><rect x="218" y="46" width="70" height="124" class="uf" fill="currentColor" fill-opacity="0.14" stroke="none"/><path d="M214,40V170M292,40V170" stroke-width="4"/><path d="M218,170H288" stroke-width="1"/><path d="M218,46H288" stroke-width="1"/><circle cx="230" cy="60" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="262" cy="56" r="5" fill="#E0B400" stroke="none"/><circle cx="276" cy="80" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="242" cy="86" r="5" fill="#E0B400" stroke="none"/><circle cx="228" cy="110" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="260" cy="108" r="5" fill="#E0B400" stroke="none"/><circle cx="278" cy="126" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="240" cy="138" r="5" fill="#E0B400" stroke="none"/><circle cx="264" cy="152" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="230" cy="162" r="5" fill="#E0B400" stroke="none"/><text x="85" y="122" text-anchor="middle" fill="currentColor" stroke="none">small volume V</text><text x="253" y="24" text-anchor="middle" fill="currentColor" stroke="none">large volume V</text><path d="M66,184L55.0,184.0"/><path d="M48,184L55.0,180.6L55.0,187.4Z" fill="currentColor" stroke="none"/><path d="M104,184L115.0,184.0"/><path d="M122,184L115.0,187.4L115.0,180.6Z" fill="currentColor" stroke="none"/><text x="85" y="188" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">1 cm</text><path d="M234,184L223.0,184.0"/><path d="M216,184L223.0,180.6L223.0,187.4Z" fill="currentColor" stroke="none"/><path d="M272,184L283.0,184.0"/><path d="M290,184L283.0,187.4L283.0,180.6Z" fill="currentColor" stroke="none"/><text x="253" y="188" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">1 cm</text><text x="85" y="204" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">crowded</text><text x="253" y="204" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">spread out</text></svg>
<figcaption>One mole at any concentration: the more it splits, the closer its molar conductivity comes to the limiting value.</figcaption>
</figure>

1. Write the equilibrium: $\ce{HA <=> H+ + A-}$. If a fraction $\alpha$ has split, the concentrations are $c(1-\alpha)$, $c\alpha$ and $c\alpha$.
2. So $K_a=\dfrac{c\alpha\cdot c\alpha}{c(1-\alpha)}=\dfrac{c\alpha^2}{1-\alpha}$.
3. Molar conductivity counts the ions from one mole. At infinite dilution all of it has split, so $\alpha=\dfrac{\Lambda_m}{\Lambda_m^\circ}$.
4. Then $1-\alpha=\dfrac{\Lambda_m^\circ-\Lambda_m}{\Lambda_m^\circ}$.
5. Put steps 3 and 4 into step 2. One $\Lambda_m^\circ$ cancels.
6. $\boxed{K_a=\dfrac{c\,\Lambda_m^2}{\Lambda_m^\circ(\Lambda_m^\circ-\Lambda_m)}}$

**Marks examiners look for:** the three equilibrium concentrations, $\alpha$ as the ratio of molar conductivities with its reason, and the final form.

## Famous problem: One split molecule in half a billion

Water looks like it does not conduct. In 1894 Friedrich Kohlrausch and Adolf Heydweiller distilled water again and again until its conductivity would fall no further. The best modern value at 298 K is $5.5\times10^{-8}$ S cm⁻¹. That tiny number tells you how many water molecules have split into ions. How many?

<figure class="fig">
<svg viewBox="0 0 344 150" role="img" aria-label="Finding the molar conductivity of water from three strong electrolytes" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="30" y="30" width="76" height="40" class="uf" fill="currentColor" fill-opacity="0.3" stroke="none"/><text x="68" y="55" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">HCl</text><text x="68" y="92" text-anchor="middle" fill="currentColor" stroke="none">425.9</text><rect x="134" y="30" width="76" height="40" class="uf" fill="currentColor" fill-opacity="0.3" stroke="none"/><text x="172" y="55" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">NaOH</text><text x="172" y="92" text-anchor="middle" fill="currentColor" stroke="none">249.2</text><rect x="238" y="30" width="76" height="40" class="uf" fill="currentColor" fill-opacity="0.12" stroke="none"/><text x="276" y="55" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">NaCl</text><text x="276" y="92" text-anchor="middle" fill="currentColor" stroke="none">126.4</text><text x="120" y="55" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">+</text><text x="224" y="55" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">−</text><path d="M30,106H314"/><text x="172" y="132" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">H⁺ and OH⁻ are left: 548.7</text></svg>
<figcaption>Molar conductivities at infinite dilution, in S cm² mol⁻¹. Sodium and chloride cancel.</figcaption>
</figure>

**Try it on paper first.** Find $\Lambda_m^\circ$ for water, treated as $\ce{H+}$ with $\ce{OH-}$. Then use $\Lambda_m=\dfrac{1000\,\kappa}{M}$ to find the concentration of ions. A litre of water holds 55.5 mol.

<details><summary>Our worked solution</summary>

**Molar conductivity of the ions of water.** Kohlrausch's law, with sodium and chloride cancelling:

$$425.9+249.2-126.4=548.7$$

(in S cm² mol⁻¹)

**Concentration of ions.** The ions are so few that they behave as if at infinite dilution.

$$[\ce{H+}]=\frac{1000\times5.5\times10^{-8}}{548.7}$$

$$=1.0\times10^{-7}\ \text{mol L}^{-1}$$

So the pH of pure water is 7, found with nothing but a resistance meter.

**One in how many?**

$$\frac{55.5}{1.0\times10^{-7}}=5.5\times10^{8}$$

One molecule in about 550 million.

**And $K_w$.**

$$K_w=(1.0\times10^{-7})^2=1.0\times10^{-14}$$

**The big idea.** Conductivity counts ions that no chemical test could find. Carbon dioxide from the air dissolves and adds ions, so water left open conducts many times better than this. Your book's table gives a higher value for the same reason.

</details>

## Famous problem: Count the atoms in a mole with a battery

You have two copper strips, copper sulphate solution, a battery, an ammeter, a clock and a good balance. A steady 0.500 A flows for one hour. The cathode gains 0.592 g. The charge on one electron is $1.602\times10^{-19}$ C. How many atoms are there in one mole of copper (63.5 g)?

<figure class="fig">
<svg viewBox="0 0 344 190" role="img" aria-label="A copper anode losing mass and a copper cathode gaining mass while a steady current flows" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M84,56V170H260V56"/><rect x="85" y="78" width="174" height="91" class="uf" fill="currentColor" fill-opacity="0.14" stroke="none"/><path d="M84,78H260" stroke-width="1"/><rect x="114" y="40" width="14" height="112" fill="#E0B400" fill-opacity="0.7"/><rect x="214" y="40" width="22" height="112" fill="#E0B400" fill-opacity="0.7"/><path d="M121,40V20H160M184,20H225V40"/><path d="M164,10V30M180,14V26" stroke-width="2"/><path d="M140,120L193.0,120.0"/><path d="M200,120L193.0,123.4L193.0,116.6Z" fill="currentColor" stroke="none"/><text x="170" y="112" text-anchor="middle" fill="currentColor" stroke="none">Cu²⁺</text><text x="76" y="40" text-anchor="end" fill="currentColor" stroke="none">anode</text><text x="76" y="56" text-anchor="end" fill="currentColor" stroke="none">gets lighter</text><text x="268" y="40" text-anchor="start" fill="currentColor" stroke="none">cathode</text><text x="268" y="56" text-anchor="start" fill="currentColor" stroke="none">gets heavier</text></svg>
<figcaption>Copper leaves one strip and settles on the other. The current counts the electrons; the balance weighs the atoms.</figcaption>
</figure>

**Try it on paper first.** How many electrons passed? How many atoms did they deposit? Then scale up to 63.5 g.

<details><summary>Our worked solution</summary>

**Charge.**

$$Q=0.500\times3600=1800\ \text{C}$$

**Electrons.**

$$\frac{1800}{1.602\times10^{-19}}=1.124\times10^{22}$$

**Atoms.** Each $\ce{Cu^2+}$ takes two electrons:

$$\frac{1.124\times10^{22}}{2}=5.62\times10^{21}$$

**Scale up to one mole.**

$$5.62\times10^{21}\times\frac{63.5}{0.592}$$

$$=6.03\times10^{23}$$

That is Avogadro's number, within 0.2% of the accepted $6.022\times10^{23}$.

**Check the cathode, not the anode.** An impure anode also loses bits that fall off, so its loss in mass is too large.

**The big idea.** Faraday's constant is just Avogadro's number times the charge on an electron. Know any two and you have the third.

</details>

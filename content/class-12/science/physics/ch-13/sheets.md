# Ch 13 · Nuclei — sheets

## Derivation sheet: Nuclear density is the same for every nucleus

*About 7 lines · 4 minutes · 2 or 3 marks.*

**To prove:** $\rho=\dfrac{3m}{4\pi R_0^3}$, which does not contain the mass number $A$.

<figure class="fig">
<svg viewBox="0 0 344 168" role="img" aria-label="Four nuclei to scale: helium-4 radius 1.9 fm, oxygen-16 3.0, iron-56 4.6, gold-197 7.0" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="24.1" cy="70" r="14.1" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="24.1" cy="70" r="14.1" stroke-width="1.6"/><path d="M24.1,70L34.1,60" stroke="#E0B400" stroke-width="2"/><text x="24.1" y="144" text-anchor="middle" fill="currentColor" stroke="none" >He-4</text><text x="24.1" y="161" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">1.9 fm</text><circle cx="84.6" cy="70" r="22.4" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="84.6" cy="70" r="22.4" stroke-width="1.6"/><path d="M84.6,70L100.5,54.1" stroke="#E0B400" stroke-width="2"/><text x="84.6" y="144" text-anchor="middle" fill="currentColor" stroke="none" >O-16</text><text x="84.6" y="161" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">3.0 fm</text><circle cx="160.9" cy="70" r="34" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="160.9" cy="70" r="34" stroke-width="1.6"/><path d="M160.9,70L185,45.9" stroke="#E0B400" stroke-width="2"/><text x="160.9" y="144" text-anchor="middle" fill="currentColor" stroke="none" >Fe-56</text><text x="160.9" y="161" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">4.6 fm</text><circle cx="266.6" cy="70" r="51.7" class="uf" fill="currentColor" fill-opacity="0.22"/><circle cx="266.6" cy="70" r="51.7" stroke-width="1.6"/><path d="M266.6,70L303.2,33.3" stroke="#E0B400" stroke-width="2"/><text x="266.6" y="144" text-anchor="middle" fill="currentColor" stroke="none" >Au-197</text><text x="266.6" y="161" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">7.0 fm</text></svg>
<figcaption>Four nuclei to one scale. The bigger ones hold more, but no more tightly packed.</figcaption>
</figure>

1. Let $m$ be the mass of one nucleon (proton and neutron nearly equal). A nucleus of mass number $A$ has mass
$$M\approx mA$$
2. Its radius, from scattering experiments:
$$R=R_0A^{1/3}$$
3. Its volume:
$$V=\frac43\pi R^3=\frac43\pi R_0^3A$$
4. Density:
$$\rho=\frac MV=\frac{mA}{\frac43\pi R_0^3A}$$
5. $A$ cancels:
$$\boxed{\rho=\frac{3m}{4\pi R_0^3}}$$
6. With $m=1.67\times10^{-27}$ kg and $R_0=1.2\times10^{-15}$ m:
$$\boxed{\rho\approx2.3\times10^{17}\ \text{kg m}^{-3}}$$

**Marks examiners look for:** mass proportional to $A$ · $R=R_0A^{1/3}$ cubed correctly · $A$ cancelled in so many words · the value with its unit.

## Derivation sheet: The barrier to fusion, and the temperature it asks for

*About 8 lines · 5 minutes · 3 marks.*

**To prove:** two protons that must come within 3.6 fm of each other face a barrier of about 400 keV, which needs $T\approx3\times10^9$ K.

<figure class="fig">
<svg viewBox="0 0 344 196" role="img" aria-label="Potential energy of two protons against separation: a hill of about 400 keV from Coulomb repulsion with a deep well inside; an average proton of 2 keV is turned back far out" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M44,120L331,120" stroke-width="1.6" /><path d="M338,120L331,123.3L331,116.7Z" fill="currentColor" stroke="none"/><path d="M44,186L44,21" stroke-width="1.6" /><path d="M44,14L47.3,21L40.7,21Z" fill="currentColor" stroke="none"/><text x="52" y="20" text-anchor="start" fill="currentColor" stroke="none" >potential energy</text><text x="338" y="138" text-anchor="end" fill="currentColor" stroke="none" >separation r</text><path d="M64,24C67,190 76,184 84,180C98,170 99,38 116,44L118,46.1L120,48L122,49.8L124,51.6L126,53.3L128,54.9L130,56.4L132,57.8L134,59.2L136,60.5L138,61.8L140,63L142,64.2L144,65.3L146,66.4L148,67.4L150,68.4L152,69.3L154,70.3L156,71.1L158,72L160,72.8L162,73.6L164,74.4L166,75.1L168,75.9L170,76.6L172,77.2L174,77.9L176,78.5L178,79.2L180,79.8L182,80.3L184,80.9L186,81.5L188,82L190,82.5L192,83L194,83.5L196,84L198,84.5L200,84.9L202,85.4L204,85.8L206,86.2L208,86.6L210,87L212,87.4L214,87.8L216,88.2L218,88.6L220,88.9L222,89.3L224,89.6L226,89.9L228,90.3L230,90.6L232,90.9L234,91.2L236,91.5L238,91.8L240,92.1L242,92.4L244,92.6L246,92.9L248,93.2L250,93.4L252,93.7L254,93.9L256,94.2L258,94.4L260,94.7L262,94.9L264,95.1L266,95.4L268,95.6L270,95.8L272,96L274,96.2L276,96.4L278,96.6L280,96.8L282,97L284,97.2L286,97.4L288,97.6L290,97.8L292,97.9L294,98.1L296,98.3L298,98.5L300,98.6L302,98.8L304,99L306,99.1L308,99.3L310,99.4L312,99.6L314,99.7L316,99.9L318,100L320,100.2L322,100.3L324,100.5L326,100.6L328,100.7L330,100.9L332,101L334,101.1" class="u" stroke-width="2.4"/><path d="M116,44L116,120" stroke-dasharray="3 3" stroke-width="1"/><path d="M300,112L239,112" stroke-width="1.6" /><path d="M232,112L239,108.7L239,115.3Z" fill="currentColor" stroke="none"/><circle cx="306" cy="112" r="4" fill="currentColor" stroke="none"/><path d="M300,34L157,34" stroke="#E0B400" stroke-width="2" /><path d="M150,34L157,30.7L157,37.3Z" fill="#E0B400" stroke="none"/><circle cx="306" cy="34" r="4" fill="#E0B400" stroke="none"/><text x="222" y="24" text-anchor="middle" fill="currentColor" stroke="none" >about 400 keV</text><text x="226" y="136" text-anchor="middle" fill="currentColor" stroke="none" >2 keV</text><text x="118" y="172" text-anchor="start" fill="currentColor" stroke="none" >nuclear force wins</text></svg>
<figcaption>The hill is Coulomb repulsion; the well is the nuclear force. Heights are not to one scale.</figcaption>
</figure>

1. Potential energy of two charges $e$ a distance $d$ apart:
$$U=\frac{1}{4\pi\varepsilon_0}\frac{e^2}{d}$$
2. Put in the numbers:
$$U=\frac{9\times10^9\times(1.6\times10^{-19})^2}{3.6\times10^{-15}}$$
$$U=6.4\times10^{-14}\ \text{J}$$
3. In electronvolts, divide by $1.6\times10^{-19}$:
$$\boxed{U\approx400\ \text{keV}}$$
4. The average kinetic energy of a particle in a gas is $\frac32kT$. Set it equal to $U$:
$$T=\frac{2U}{3k}$$
$$T=\frac{2\times6.4\times10^{-14}}{3\times1.38\times10^{-23}}$$
$$\boxed{T\approx3\times10^9\ \text{K}}$$
5. The centre of the Sun is at $1.5\times10^7$ K, so its average proton falls far short. Only the few fastest protons fuse.

**Marks examiners look for:** $U$ with the distance between *centres* · joule and keV kept apart · $\frac32kT$ · one line on why the Sun manages at a lower temperature.

## Famous problem: How do you weigh a particle nobody can see?

In 1932 James Chadwick had a radiation that left no track. He let it strike hydrogen and then nitrogen, and measured the fastest nuclei knocked out of each:

- hydrogen nuclei (mass 1 u): up to $3.3\times10^7$ m s⁻¹
- nitrogen nuclei (mass 14 u): up to $4.7\times10^6$ m s⁻¹

Suppose the radiation is a stream of particles, each of mass $m$ and speed $v$, and that these fastest nuclei were hit head-on by a perfectly elastic collision.

**Try it on paper first.** From Class 11: a mass $m$ moving at $v$ hits a mass $M$ at rest, head-on and elastically. $M$ moves off at $\dfrac{2mv}{m+M}$. Write this for hydrogen and for nitrogen. You have two equations. Neither $m$ nor $v$ is known. Can you still find $m$?

<details><summary>Our worked solution</summary>

**The two equations**
$$v_\text{H}=\frac{2mv}{m+1},\quad v_\text{N}=\frac{2mv}{m+14}$$

**Divide.** The unknown speed $v$ cancels:
$$\frac{v_\text{H}}{v_\text{N}}=\frac{m+14}{m+1}$$

**Put in the measurements**
$$\frac{3.3\times10^7}{4.7\times10^6}=7.02$$
$$m+14=7.02(m+1)$$
$$6.02\,m=6.98$$
$$\boxed{m\approx1.16\ \text{u}}$$

**What it means.** The particle weighs about as much as a proton. The speeds were hard to measure, so an error of about 15% is no surprise; soon afterwards Chadwick found a better value, between 1.005 and 1.008 u, from the energies of a nuclear reaction. Today's value is 1.00866 u.

**The trick to keep:** when two things are unknown and you care about only one, take two measurements and divide.

</details>

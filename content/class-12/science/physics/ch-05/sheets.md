## Derivation sheet: Relative permeability is 1 + χ

*About 7 lines · 3 minutes · 2 or 3 marks.*

**To prove:** for a material of susceptibility $\chi$
$$\mu_r=1+\chi$$

<figure class="fig">
<svg viewBox="5 14 330 156" role="img" aria-label="A solenoid with an iron core: a small H from the current and a large M from the core" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path class="uf" fill="currentColor" d="M40,62H300V108H40Z" opacity="0.16" stroke="none"/><path class="u" d="M40,62H300V108H40Z" stroke-width="1.8"/><circle cx="50" cy="50" r="6"/><circle cx="50" cy="50" r="1.6" fill="currentColor" stroke="none"/><circle cx="50" cy="120" r="6"/><path d="M46.5,116.5l7,7m0,-7l-7,7" stroke-width="1.2"/><circle cx="68.5" cy="50" r="6"/><circle cx="68.5" cy="50" r="1.6" fill="currentColor" stroke="none"/><circle cx="68.5" cy="120" r="6"/><path d="M65,116.5l7,7m0,-7l-7,7" stroke-width="1.2"/><circle cx="87" cy="50" r="6"/><circle cx="87" cy="50" r="1.6" fill="currentColor" stroke="none"/><circle cx="87" cy="120" r="6"/><path d="M83.5,116.5l7,7m0,-7l-7,7" stroke-width="1.2"/><circle cx="105.5" cy="50" r="6"/><circle cx="105.5" cy="50" r="1.6" fill="currentColor" stroke="none"/><circle cx="105.5" cy="120" r="6"/><path d="M102,116.5l7,7m0,-7l-7,7" stroke-width="1.2"/><circle cx="124" cy="50" r="6"/><circle cx="124" cy="50" r="1.6" fill="currentColor" stroke="none"/><circle cx="124" cy="120" r="6"/><path d="M120.5,116.5l7,7m0,-7l-7,7" stroke-width="1.2"/><circle cx="142.5" cy="50" r="6"/><circle cx="142.5" cy="50" r="1.6" fill="currentColor" stroke="none"/><circle cx="142.5" cy="120" r="6"/><path d="M139,116.5l7,7m0,-7l-7,7" stroke-width="1.2"/><circle cx="161" cy="50" r="6"/><circle cx="161" cy="50" r="1.6" fill="currentColor" stroke="none"/><circle cx="161" cy="120" r="6"/><path d="M157.5,116.5l7,7m0,-7l-7,7" stroke-width="1.2"/><circle cx="179.5" cy="50" r="6"/><circle cx="179.5" cy="50" r="1.6" fill="currentColor" stroke="none"/><circle cx="179.5" cy="120" r="6"/><path d="M176,116.5l7,7m0,-7l-7,7" stroke-width="1.2"/><circle cx="198" cy="50" r="6"/><circle cx="198" cy="50" r="1.6" fill="currentColor" stroke="none"/><circle cx="198" cy="120" r="6"/><path d="M194.5,116.5l7,7m0,-7l-7,7" stroke-width="1.2"/><circle cx="216.5" cy="50" r="6"/><circle cx="216.5" cy="50" r="1.6" fill="currentColor" stroke="none"/><circle cx="216.5" cy="120" r="6"/><path d="M213,116.5l7,7m0,-7l-7,7" stroke-width="1.2"/><circle cx="235" cy="50" r="6"/><circle cx="235" cy="50" r="1.6" fill="currentColor" stroke="none"/><circle cx="235" cy="120" r="6"/><path d="M231.5,116.5l7,7m0,-7l-7,7" stroke-width="1.2"/><circle cx="253.5" cy="50" r="6"/><circle cx="253.5" cy="50" r="1.6" fill="currentColor" stroke="none"/><circle cx="253.5" cy="120" r="6"/><path d="M250,116.5l7,7m0,-7l-7,7" stroke-width="1.2"/><circle cx="272" cy="50" r="6"/><circle cx="272" cy="50" r="1.6" fill="currentColor" stroke="none"/><circle cx="272" cy="120" r="6"/><path d="M268.5,116.5l7,7m0,-7l-7,7" stroke-width="1.2"/><circle cx="290.5" cy="50" r="6"/><circle cx="290.5" cy="50" r="1.6" fill="currentColor" stroke="none"/><circle cx="290.5" cy="120" r="6"/><path d="M287,116.5l7,7m0,-7l-7,7" stroke-width="1.2"/><path d="M56,74L78,74" stroke-width="2.2"/><path d="M84,74L77,77L77,71Z" fill="currentColor" stroke="none"/><path stroke="#E0B400" d="M56,96L274,96" stroke-width="3"/><path d="M282,96L273,100L273,92Z" fill="#E0B400" stroke="none"/><path d="M170,34V60" stroke-width="0.9" stroke-dasharray="2 3"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="92" y="79" text-anchor="start" font-size="12">H: from the current</text><text x="170" y="148" font-size="12">n turns per metre, current I</text><text x="170" y="30" font-size="12">iron core</text><text x="290" y="86" text-anchor="end" font-weight="bold">M</text></g></svg>
<figcaption>H is the share of the current, M the share of the material.</figcaption>
</figure>

1. The current in the solenoid alone gives $B_0=\mu_0nI$. Define the magnetic intensity
$$H=\frac{B_0}{\mu_0}=nI$$
2. The material has a net magnetic moment per unit volume $M$ (its magnetisation). It adds a field $\mu_0M$.
3. The total field in the material is
$$B=\mu_0(H+M)$$
4. For most materials $M$ is proportional to $H$:
$$M=\chi H$$
5. Put this in:
$$B=\mu_0(1+\chi)H$$
6. The permeability $\mu$ is defined by $B=\mu H$, and $\mu=\mu_0\mu_r$. Compare:
$$\boxed{\mu_r=1+\chi}$$

**Marks examiners look for:** M as moment *per unit volume* · $B=\mu_0(H+M)$ as the starting line · $M=\chi H$ named as the definition of $\chi$ · the comparison with $B=\mu H$.

## Derivation sheet: Energy of a magnet in a uniform field

*About 7 lines and one figure · 4 minutes · 2 marks.*

**To prove:** a magnet of moment $m$ at angle $\theta$ to a uniform field has
$$U=-mB\cos\theta=-\vec m\cdot\vec B$$

<figure class="fig">
<svg viewBox="0 0 348 240" role="img" aria-label="Potential energy of a magnet against its angle with the field" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M50,170L50,21" stroke-width="1.2"/><path d="M50,16L52.5,22L47.5,22Z" fill="currentColor" stroke="none"/><path d="M50,92L325,92" stroke-width="1.2"/><path d="M330,92L324,94.5L324,89.5Z" fill="currentColor" stroke="none"/><path class="u" d="M50,150L57.2,149.8L64.5,149.1L71.8,148L79,146.5L86.2,144.6L93.5,142.2L100.8,139.5L108,136.4L115.2,133L122.5,129.3L129.8,125.3L137,121L144.2,116.5L151.5,111.8L158.8,107L166,102.1L173.2,97.1L180.5,92L187.8,86.9L195,81.9L202.2,77L209.5,72.2L216.8,67.5L224,63L231.2,58.7L238.5,54.7L245.8,51L253,47.6L260.2,44.5L267.5,41.8L274.8,39.4L282,37.5L289.2,36L296.5,34.9L303.8,34.2L311,34" stroke-width="2.4"/><path d="M180.5,92V97M311,92V97M311,34V92" stroke-width="1" stroke-dasharray="3 3"/><path class="u" d="M39,196L67,196" stroke-width="2.4"/><path d="M73,196L66,199L66,193Z" class="uf" fill="currentColor" stroke="none"/><path class="u" d="M180.5,213L180.5,185" stroke-width="2.4"/><path d="M180.5,179L183.5,186L177.5,186Z" class="uf" fill="currentColor" stroke="none"/><path class="u" d="M328,196L300,196" stroke-width="2.4"/><path d="M294,196L301,193L301,199Z" class="uf" fill="currentColor" stroke="none"/><path stroke="#E0B400" d="M100,196L134,196" stroke-width="2"/><path d="M140,196L133,199L133,193Z" fill="#E0B400" stroke="none"/><circle cx="50" cy="150" r="3.6" fill="#E0B400" stroke="none"/><circle cx="311" cy="34" r="3.6" fill="#E0B400" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="42" y="24" text-anchor="end" font-style="italic">U</text><text x="42" y="154" text-anchor="end" font-size="12">−mB</text><text x="42" y="38" text-anchor="end" font-size="12">+mB</text><text x="42" y="96" text-anchor="end" font-size="12">0</text><text x="336" y="108" font-style="italic">θ</text><text x="180.5" y="110" font-size="12">90°</text><text x="311" y="110" font-size="12">180°</text><text x="120" y="188" font-weight="bold">B</text><text x="56" y="232" font-size="12">stable</text><text x="180" y="232" font-size="12">U = 0</text><text x="306" y="232" font-size="12">unstable</text></g></svg>
<figcaption>The energy is lowest when the magnet lies along the field.</figcaption>
</figure>

1. At angle $\theta$ the field turns the magnet back with a torque
$$\tau=mB\sin\theta$$
2. To turn it slowly by a small angle $d\theta$ we do work $dW=\tau\,d\theta$.
3. From $\theta_1$ to $\theta_2$:
$$W=\int_{\theta_1}^{\theta_2}mB\sin\theta\,d\theta$$
$$W=mB(\cos\theta_1-\cos\theta_2)$$
4. This work is stored as potential energy. **Choose** $U=0$ at $\theta_1=90^\circ$. Then, at any angle $\theta$,
$$\boxed{U=-mB\cos\theta}$$
5. As a dot product, $U=-\vec m\cdot\vec B$.
6. $U$ is least ($-mB$) at $0^\circ$: stable. It is greatest ($+mB$) at $180^\circ$: unstable.

**Marks examiners look for:** the torque with $\sin\theta$ · the integral with its limits · where the zero of energy is chosen · the minus sign · the two equilibrium positions.

## Famous problem: Can a magnet float a drop of water?

Water is diamagnetic. Its susceptibility is only −8.8 × 10⁻⁶. It is pushed out of a field, but so feebly that nobody notices. In 1997 physicists in Nijmegen floated a drop of water, a strawberry and a live frog above a strong magnet. How strong must the field be?

**Try it on paper first:** a small sample of volume $V$ in a field $B$ gets a moment $m=\chi VB/\mu_0$. In a field that changes with height, the force on a moment $m$ is $m$ times the change of $B$ per metre. Balance it against the weight. Which quantities cancel?

<details><summary>Our worked solution</summary>

**The magnetic force.** Write $B'$ for the change of $B$ per metre of height. The upward push on a sample has the size

$$F=\frac{|\chi|V}{\mu_0}\,B\,B'$$

**The weight** is $\rho Vg$. For floating, the two are equal. The volume $V$ cancels:

$$\boxed{B\,B'=\frac{\mu_0\rho g}{|\chi|}}$$

So a drop and a whole frog need the *same* field: size does not matter, only the material.

**Numbers for water:** $\rho=1000$ kg m⁻³, $g=9.8$ m s⁻².

$$BB'=\frac{4\pi\times10^{-7}\times1000\times9.8}{8.8\times10^{-6}}$$

$$BB'\approx1400\ \text{T}^2\,\text{m}^{-1}$$

A field of 16 T that changes by about 0.9 T in every centimetre does it: $16\times88\approx1400$. The Nijmegen magnet had about 16 T at its centre.

**Compare a good hand magnet:** 0.5 T, changing by 0.1 T per centimetre, gives $0.5\times10=5$ T² m⁻¹. That is 280 times too small, so a drop of water on the table stays there.

**Why it can hover without falling off.** A paramagnet or a piece of iron is drawn to the strongest field, so it always runs to the magnet. A diamagnet is pushed towards the *weakest* field, and a weakest point can exist in empty space. That is why only diamagnetic things float at rest in a steady field.

**What to remember:** diamagnetism is weak, but it acts on every atom of the body at once, just as gravity does. The balance is a contest of $\chi$ against density, not of size.
</details>

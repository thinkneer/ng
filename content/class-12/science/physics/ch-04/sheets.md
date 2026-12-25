## Derivation sheet: Torque on a rectangular current loop

*About 10 lines and one figure · 6 minutes · 3 marks.*

**To prove:** a loop of area $A$ carrying current $I$ in a uniform field feels
$$\vec\tau=\vec m\times\vec B,\qquad\vec m=I\vec A$$

<figure class="fig">
<svg viewBox="0 0 340 225" role="img" aria-label="A current loop seen from its edge in a uniform field" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M123.7,46L206.3,164" stroke-width="2.6"/><path d="M20,30L320,30" stroke-width="1"/><path d="M320,30L314,27.5L314,32.5Z" fill="currentColor" stroke="none"/><path d="M20,180L320,180" stroke-width="1"/><path d="M320,180L314,177.5L314,182.5Z" fill="currentColor" stroke="none"/><circle class="u" cx="123.7" cy="46" r="8" stroke-width="1.8"/><circle class="u uf" cx="123.7" cy="46" r="1.8" stroke-width="1.4"/><circle class="u" cx="206.3" cy="164" r="8" stroke-width="1.8"/><path d="M201.3,159L211.3,168.9M201.3,168.9L211.3,159" stroke-width="1.4"/><path d="M123.7,37L123.7,4" stroke="#E0B400" stroke-width="2.2"/><path d="M123.7,4L120.8,11L126.6,11Z" fill="#E0B400" stroke="none"/><path d="M206.3,173L206.3,206" stroke="#E0B400" stroke-width="2.2"/><path d="M206.3,206L209.2,199L203.4,199Z" fill="#E0B400" stroke="none"/><path class="u" d="M165,105L237.1,54.5" stroke-width="2"/><path class="uf" d="M237.1,54.5L229.7,56.1L233,60.9Z" stroke="none"/><path d="M165,105L265,105" stroke-width="1" stroke-dasharray="4 3"/><path d="M201,105L200.9,101.9L200.5,98.7L199.8,95.7L198.8,92.7L197.6,89.8L196.2,87L194.5,84.4" stroke-width="1"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="332" y="34" font-weight="bold">B</text><text x="115.7" y="18" text-anchor="end" font-style="italic">F</text><text x="214.3" y="198" text-anchor="start" font-style="italic">F</text><text x="242" y="52.2" text-anchor="start" font-weight="bold">m</text><text x="209" y="96" text-anchor="start" font-style="italic">θ</text><text x="175" y="147" text-anchor="end" font-style="italic">a</text></g></svg>
<figcaption>The loop seen from its edge. The sides of length b are seen end-on.</figcaption>
</figure>

1. Let the loop have sides $a$ and $b$, and let its normal make an angle $\theta$ with $\vec B$.
2. The forces on the two sides of length $a$ are equal, opposite and along the same line (the axis). They cancel and give no torque.
3. The two sides of length $b$ stay perpendicular to $\vec B$. On each
$$F=IbB$$
4. These two forces are equal and opposite, so the net force on the loop is zero. But they are not in one line. The perpendicular distance between them is $a\sin\theta$.
5. The torque of this couple is
$$\tau=IbB\times a\sin\theta$$
6. With $ab=A$:
$$\boxed{\tau=IAB\sin\theta}$$
7. Define $\vec m=I\vec A$ along the normal by the right-hand rule. Then $\vec\tau=\vec m\times\vec B$, and for $N$ turns $m=NIA$.

**Marks examiners look for:** the figure with both forces · why the other two forces cancel · the arm $a\sin\theta$ · $\theta$ named as the angle with the normal · the vector form.

## Derivation sheet: Force between two parallel currents

*About 9 lines and one figure · 5 minutes · 3 marks.*

**To prove:** two long parallel wires a distance $d$ apart pull or push each other with
$$\frac FL=\frac{\mu_0I_1I_2}{2\pi d}$$

<figure class="fig">
<svg viewBox="0 0 380 180" role="img" aria-label="Field lines round a straight wire, and two parallel currents attracting" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><circle class="u" cx="90" cy="90" r="7"/><circle class="u uf" cx="90" cy="90" r="1.8"/><circle class="u" cx="90" cy="90" r="25"/><path class="uf" d="M115,90L117,94.6L113,94.6Z" stroke="none"/><path class="uf" d="M65,90L63,85.4L67,85.4Z" stroke="none"/><circle class="u" cx="90" cy="90" r="45" stroke-dasharray="4 3"/><path class="uf" d="M135,90L137,94.6L133,94.6Z" stroke="none"/><path class="uf" d="M45,90L43,85.4L47,85.4Z" stroke="none"/><circle class="u" cx="90" cy="90" r="65"/><path class="uf" d="M155,90L157,94.6L153,94.6Z" stroke="none"/><path class="uf" d="M25,90L23,85.4L27,85.4Z" stroke="none"/><path d="M250,20L250,160" stroke-width="2.2"/><path d="M330,20L330,160" stroke-width="2.2"/><path d="M250,22L252.9,28.4L247.1,28.4Z" fill="currentColor" stroke="none"/><path d="M330,22L332.9,28.4L327.1,28.4Z" fill="currentColor" stroke="none"/><path d="M256,95L284,95" stroke="#E0B400" stroke-width="2"/><path d="M284,95L278.5,97.4L278.5,92.6Z" fill="#E0B400" stroke="none"/><path d="M324,95L296,95" stroke="#E0B400" stroke-width="2"/><path d="M296,95L301.5,92.6L301.5,97.4Z" fill="#E0B400" stroke="none"/><path d="M250,140L330,140"/><path d="M330,140L326.3,141.6L326.3,138.4Z" fill="currentColor" stroke="none"/><path d="M250,140L253.7,138.4L253.7,141.6Z" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="95" y="172" font-size="11">I out of page → B anticlockwise</text><text x="140" y="52" text-anchor="start" font-size="11">Amperian loop</text><text x="244" y="40" text-anchor="end">I₁</text><text x="336" y="40" text-anchor="start">I₂</text><text x="290" y="74" font-style="italic">F</text><text x="290" y="154" font-style="italic">d</text><text x="290" y="172" font-size="11">like currents attract</text></g></svg>
<figcaption>Right: wires with currents in the same direction attract.</figcaption>
</figure>

1. At wire 2 the field of wire 1 is
$$B_1=\frac{\mu_0I_1}{2\pi d}$$
at right angles to wire 2 (right-hand thumb rule).
2. A length $L$ of wire 2 carries $I_2$ across this field, so
$$F=I_2LB_1$$
3. Put in $B_1$:
$$\boxed{\frac FL=\frac{\mu_0I_1I_2}{2\pi d}}$$
4. Direction: with both currents up the page and wire 2 on the right, $\vec B_1$ at wire 2 is into the page. Then $\vec L\times\vec B_1$ points left, towards wire 1: **same direction, attraction**. Reverse one current and the force reverses.
5. The force of wire 2 on wire 1 has the same size and the opposite direction (Newton's third law).
6. Put $I_1=I_2=1$ A and $d=1$ m: the force is $2\times10^{-7}$ N on each metre. NCERT defines the ampere this way.

**Marks examiners look for:** $B_1$ with its direction · $F=I_2LB_1$ · the boxed result · attraction *shown*, not only stated · the definition of the ampere if it is asked.

## Famous problem: One wire, which coil turns hardest?

You have one metre of wire, a fixed current $I$ and a uniform field $B$. You may wind the wire into one big circle, or into many small turns. An electric motor needs torque. How many turns should you choose?

**Try it on paper first:** find the area and $NA$ for 1 turn, 2 turns and 4 turns. Then find the field at the centre of the coil in the same three cases. Do both go the same way?

<details><summary>Our worked solution</summary>

**Torque.** With $N$ turns each has circumference $\dfrac LN$ and radius $R=\dfrac{L}{2\pi N}$. Then

$$NA=N\pi R^2=\frac{L^2}{4\pi N}$$

$$\boxed{\tau_\text{max}=\frac{IBL^2}{4\pi N}}$$

More turns give *less* torque. For $L=1$ m, $NA$ is 0.080 m² with 1 turn, 0.040 m² with 2 and 0.020 m² with 4. **One big turn wins**, and a circle beats any other shape.

**Field at the centre.** Now ask the same coil a different question:

$$B_0=\frac{\mu_0NI}{2R}=\frac{\mu_0\pi N^2I}{L}$$

It grows as $N^2$: four turns make 16 times the field of one.

**So why do motors have hundreds of turns?** Because in a motor the length of the wire is not what is fixed. The *space* between the magnets is, so $A$ is fixed and $\tau=NIAB$ grows with every turn.

**The idea to keep:** before you say "more turns are better", ask what is being held constant.

</details>

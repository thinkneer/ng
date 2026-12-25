## Derivation sheet: Emf of a rod turning about one end

*About 8 lines and one figure · 4 minutes · 2 or 3 marks.*

**To prove:** a rod of length $l$ turning at $\omega$ about one end, in a field $B$ along the axis, has
$$\varepsilon=\tfrac12B\omega l^2$$

<figure class="fig">
<svg viewBox="0 0 340 226" role="img" aria-label="Rod OA turning about O in a field into the page, with a small element dr at distance r" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M70.5,112.5L77.5,119.5M70.5,119.5L77.5,112.5" class="u" stroke-width="1"/><path d="M108.5,74.5L115.5,81.5M108.5,81.5L115.5,74.5" class="u" stroke-width="1"/><path d="M108.5,112.5L115.5,119.5M108.5,119.5L115.5,112.5" class="u" stroke-width="1"/><path d="M108.5,150.5L115.5,157.5M108.5,157.5L115.5,150.5" class="u" stroke-width="1"/><path d="M146.5,150.5L153.5,157.5M146.5,157.5L153.5,150.5" class="u" stroke-width="1"/><path d="M146.5,188.5L153.5,195.5M146.5,195.5L153.5,188.5" class="u" stroke-width="1"/><path d="M184.5,150.5L191.5,157.5M184.5,157.5L191.5,150.5" class="u" stroke-width="1"/><path d="M212.5,106.5L219.5,113.5M212.5,113.5L219.5,106.5" class="u" stroke-width="1"/><ellipse cx="150" cy="116" rx="92" ry="92" stroke-dasharray="5 4" stroke-width="1"/><path d="M150,116L222.5,59.4" class="u" stroke-width="5"/><path d="M191,84L197.3,79.1" stroke="#E0B400" stroke-width="6"/><circle cx="150" cy="116" r="4" fill="currentColor" stroke="none"/><path d="M194.1,81.5L173.2,54.7" stroke="currentColor" stroke-width="1.8"/><path d="M173.2,54.7L181,58.8L175.3,63.3Z" stroke="none" fill="currentColor"/><path d="M198.1,85.5L262,122" stroke-width="1"/><path d="M255,101.2A106,106 0 0 0 245.3,69.5" stroke="#E0B400" stroke-width="2"/><path d="M244.4,67.9L251.3,73.4L244.9,76.6Z" stroke="none" fill="#E0B400"/><g fill="currentColor" stroke="none"><text x="140" y="132" text-anchor="middle">O</text><text x="230.5" y="57.4" text-anchor="start" font-weight="bold">A</text><text x="167.2" y="51.7" text-anchor="end">v = ωr</text><text x="266" y="127" text-anchor="start">dr at r</text><text x="266" y="90" text-anchor="start" font-weight="bold">ω</text><text x="334" y="204" text-anchor="end">B into page</text></g></svg>
<figcaption>The piece dr at distance r moves at ωr.</figcaption>
</figure>

1. Take a small piece $dr$ at a distance $r$ from the fixed end $O$. Its speed is
$$v=\omega r$$
2. It moves at right angles to itself and to $\vec B$, so its emf is
$$d\varepsilon=Bv\,dr=B\omega r\,dr$$
3. The pieces are in series. Add from $r=0$ to $r=l$:
$$\varepsilon=B\omega\int_0^lr\,dr$$
$$\boxed{\varepsilon=\tfrac12B\omega l^2}$$
4. **A second way, by area.** In time $dt$ the rod sweeps a thin sector of angle $\omega\,dt$ and area
$$dA=\tfrac12l^2\,\omega\,dt$$
5. The rate of cutting flux is the emf:
$$\varepsilon=B\frac{dA}{dt}=\tfrac12B\omega l^2$$

**Marks examiners look for:** $v=\omega r$ and not $\omega l$ · the integral with its limits · $\omega=2\pi\nu$ in the numerical part.

## Derivation sheet: Mutual inductance of two coaxial solenoids, both ways

*About 10 lines and one figure · 6 minutes · 3 marks.*

**To prove:** for two long coaxial solenoids of length $l$,
$$M_{12}=M_{21}=\mu_0n_1n_2\pi r_1^2l$$

<figure class="fig">
<svg viewBox="0 0 340 176" role="img" aria-label="Two coaxial solenoids of the same length, the inner one of radius r1" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M68.8,30A9,52 0 0 0 68.8,134" stroke-width="1.5"/><path d="M68.8,30A9,52 0 0 1 68.8,134" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M86.2,30A9,52 0 0 0 86.2,134" stroke-width="1.5"/><path d="M86.2,30A9,52 0 0 1 86.2,134" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M103.8,30A9,52 0 0 0 103.8,134" stroke-width="1.5"/><path d="M103.8,30A9,52 0 0 1 103.8,134" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M121.2,30A9,52 0 0 0 121.2,134" stroke-width="1.5"/><path d="M121.2,30A9,52 0 0 1 121.2,134" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M138.8,30A9,52 0 0 0 138.8,134" stroke-width="1.5"/><path d="M138.8,30A9,52 0 0 1 138.8,134" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M156.2,30A9,52 0 0 0 156.2,134" stroke-width="1.5"/><path d="M156.2,30A9,52 0 0 1 156.2,134" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M173.8,30A9,52 0 0 0 173.8,134" stroke-width="1.5"/><path d="M173.8,30A9,52 0 0 1 173.8,134" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M191.2,30A9,52 0 0 0 191.2,134" stroke-width="1.5"/><path d="M191.2,30A9,52 0 0 1 191.2,134" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M208.8,30A9,52 0 0 0 208.8,134" stroke-width="1.5"/><path d="M208.8,30A9,52 0 0 1 208.8,134" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M226.2,30A9,52 0 0 0 226.2,134" stroke-width="1.5"/><path d="M226.2,30A9,52 0 0 1 226.2,134" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M243.8,30A9,52 0 0 0 243.8,134" stroke-width="1.5"/><path d="M243.8,30A9,52 0 0 1 243.8,134" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M261.2,30A9,52 0 0 0 261.2,134" stroke-width="1.5"/><path d="M261.2,30A9,52 0 0 1 261.2,134" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M67.5,58A5,24 0 0 0 67.5,106" class="u" stroke-width="1.8"/><path d="M67.5,58A5,24 0 0 1 67.5,106" class="u" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M82.5,58A5,24 0 0 0 82.5,106" class="u" stroke-width="1.8"/><path d="M82.5,58A5,24 0 0 1 82.5,106" class="u" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M97.5,58A5,24 0 0 0 97.5,106" class="u" stroke-width="1.8"/><path d="M97.5,58A5,24 0 0 1 97.5,106" class="u" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M112.5,58A5,24 0 0 0 112.5,106" class="u" stroke-width="1.8"/><path d="M112.5,58A5,24 0 0 1 112.5,106" class="u" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M127.5,58A5,24 0 0 0 127.5,106" class="u" stroke-width="1.8"/><path d="M127.5,58A5,24 0 0 1 127.5,106" class="u" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M142.5,58A5,24 0 0 0 142.5,106" class="u" stroke-width="1.8"/><path d="M142.5,58A5,24 0 0 1 142.5,106" class="u" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M157.5,58A5,24 0 0 0 157.5,106" class="u" stroke-width="1.8"/><path d="M157.5,58A5,24 0 0 1 157.5,106" class="u" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M172.5,58A5,24 0 0 0 172.5,106" class="u" stroke-width="1.8"/><path d="M172.5,58A5,24 0 0 1 172.5,106" class="u" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M187.5,58A5,24 0 0 0 187.5,106" class="u" stroke-width="1.8"/><path d="M187.5,58A5,24 0 0 1 187.5,106" class="u" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M202.5,58A5,24 0 0 0 202.5,106" class="u" stroke-width="1.8"/><path d="M202.5,58A5,24 0 0 1 202.5,106" class="u" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M217.5,58A5,24 0 0 0 217.5,106" class="u" stroke-width="1.8"/><path d="M217.5,58A5,24 0 0 1 217.5,106" class="u" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M232.5,58A5,24 0 0 0 232.5,106" class="u" stroke-width="1.8"/><path d="M232.5,58A5,24 0 0 1 232.5,106" class="u" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M247.5,58A5,24 0 0 0 247.5,106" class="u" stroke-width="1.8"/><path d="M247.5,58A5,24 0 0 1 247.5,106" class="u" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M262.5,58A5,24 0 0 0 262.5,106" class="u" stroke-width="1.8"/><path d="M262.5,58A5,24 0 0 1 262.5,106" class="u" stroke-width="0.8" stroke-dasharray="3 3"/><path d="M40,82L304,82" stroke="#E0B400" stroke-width="1.8"/><path d="M304,82L296,85.6L296,78.4Z" stroke="none" fill="#E0B400"/><path d="M283,82L283,58" stroke-width="1"/><path d="M283,58L285.7,64L280.3,64Z" stroke="none" fill="currentColor"/><path d="M100,24L92,34" stroke-width="1"/><path d="M48,100L66,98" stroke-width="1"/><path d="M155,158L62,158" stroke="currentColor" stroke-width="1"/><path d="M62,158L70,154.4L70,161.6Z" stroke="none" fill="currentColor"/><path d="M175,158L268,158" stroke="currentColor" stroke-width="1"/><path d="M268,158L260,161.6L260,154.4Z" stroke="none" fill="currentColor"/><g fill="currentColor" stroke="none"><text x="310" y="86" text-anchor="start" font-weight="bold">B₂</text><text x="289" y="70" text-anchor="start">r₁</text><text x="166" y="20" text-anchor="middle">outer S₂: n₂, current I₂</text><text x="44" y="104" text-anchor="end">S₁</text><text x="44" y="120" text-anchor="end">(n₁)</text><text x="165" y="162.5" text-anchor="middle">l</text></g></svg>
<figcaption>S₁ is the inner solenoid (n₁, r₁); S₂ is the outer one (n₂).</figcaption>
</figure>

1. **Current in the outer solenoid.** $I_2$ in $S_2$ gives a uniform field inside:
$$B_2=\mu_0n_2I_2$$
2. $S_1$ has $n_1l$ turns, each of area $\pi r_1^2$. Its flux linkage is
$$N_1\Phi_1=(n_1l)(\pi r_1^2)(\mu_0n_2I_2)$$
3. By definition $N_1\Phi_1=M_{12}I_2$, so
$$M_{12}=\mu_0n_1n_2\pi r_1^2l$$
4. **Current in the inner solenoid.** $I_1$ in $S_1$ gives $B_1=\mu_0n_1I_1$, but **only inside $S_1$**. Outside it the field is zero.
5. So each turn of $S_2$, although larger, holds only the flux $B_1\pi r_1^2$:
$$N_2\Phi_2=(n_2l)(\pi r_1^2)(\mu_0n_1I_1)$$
6. Therefore
$$\boxed{M_{21}=\mu_0n_1n_2\pi r_1^2l=M_{12}}$$
7. With a core of relative permeability $\mu_r$ filling the inside, $M$ is $\mu_r$ times larger.

**Marks examiners look for:** a figure with $r_1$ and $n_1$, $n_2$ marked · the field of the solenoid that carries the current · the **inner** area both times, with the reason · the definition of $M$.

## Derivation sheet: Energy in a coil and in its field

*About 9 lines · 5 minutes · 3 marks.*

**To prove:**
$$U=\tfrac12LI^2\quad\text{and}\quad u_B=\frac{B^2}{2\mu_0}$$

1. While the current grows, the back emf at a moment has the size
$$\varepsilon=L\frac{di}{dt}$$
2. The power spent against it is $\varepsilon i$, so in time $dt$
$$dW=Li\,di$$
3. From 0 to the final current $I$:
$$W=\int_0^ILi\,di$$
$$\boxed{U=\tfrac12LI^2}$$
4. For a long solenoid $L=\mu_0n^2Al$ and $I=B/\mu_0n$. Put these in:
$$U=\tfrac12\,\mu_0n^2Al\,\frac{B^2}{\mu_0^2n^2}$$
$$U=\frac{B^2}{2\mu_0}\,Al$$
5. The field fills the volume $Al$. Divide by it:
$$\boxed{u_B=\frac{B^2}{2\mu_0}}$$

**Marks examiners look for:** power as emf × current · the integral with its limits · $B=\mu_0nI$ used to remove $I$ · the volume named.

## Famous problem: The rod that never quite stops

A metal rod slides on two smooth rails joined by a resistor, in a field at right angles to them. You give it a push and let go. The backward force is $B^2l^2v/R$. As the rod slows, the force fades too. So on paper the rod *never* quite reaches zero speed. Does it go on for ever, then? How far does it get?

**Try it on paper first:** a 20 g rod, 25 cm long, starts at 2.0 m s⁻¹. $B=0.40$ T and $R=0.50$ Ω. Before you reach for calculus, ask: how much charge must flow to take away all its momentum?

<details><summary>Our worked solution</summary>

**Momentum gives the charge.** In a short time the backward force $IlB$ takes away momentum $IlB\,\Delta t$. But $I\,\Delta t$ is the charge that flows. So to stop the rod completely, the total charge must satisfy

$$q\,l\,B=mv_0$$

$$q=\frac{mv_0}{Bl}=\frac{0.020\times2.0}{0.40\times0.25}=0.40\ \text{C}$$

**Charge gives the distance.** We know that induced charge depends only on the change of flux:

$$q=\frac{\Delta\Phi}{R}=\frac{Bl\,x}{R}$$

**Put them together:**

$$\boxed{x=\frac{mv_0R}{B^2l^2}}$$

$$x=\frac{0.020\times2.0\times0.50}{(0.40)^2(0.25)^2}=2.0\ \text{m}$$

So the rod never quite stops, yet it never gets beyond 2.0 m. An endless time, but a finite distance.

**How can that be?** The speed halves again and again, every 0.69 s here. So the distances covered in these equal times also halve: 1 m, then ½ m, ¼ m, ⅛ m … Add them for ever and you get 2 m. It is an old puzzle about an endless sum with a finite answer, acted out by a metal rod.

**Check by energy.** The heat in the resistor is the kinetic energy lost: $\tfrac12\times0.020\times(2.0)^2=0.040$ J.

**What to remember:** when a force goes as the speed, look for what does *not* depend on time. Here two such facts, momentum and induced charge, solved the problem without a single integral. (A real rod also has friction, which stops it for good.)
</details>

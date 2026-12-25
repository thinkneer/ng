## Derivation sheet: Ohm's law from the drift of electrons

*About 10 lines and one figure · 6 minutes · 3 marks.*

**To prove:** a metal obeys $V=IR$ with $R=\rho\dfrac lA$ and
$$\rho=\frac{m}{ne^2\tau}$$

<figure class="fig">
<svg viewBox="0 0 340 130" role="img" aria-label="Electrons drifting through a conductor of cross-section A" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="60" cy="65" rx="12" ry="30" fill="none"/><path d="M60,35L300,35"/><path d="M60,95L300,95"/><path d="M300,35 A12,30 0 0 1 300,95"/><ellipse class="u" cx="170" cy="65" rx="12" ry="30" fill="none"/><ellipse class="u" cx="250" cy="65" rx="12" ry="30" fill="none" stroke-dasharray="4 3"/><circle cx="195" cy="50" r="2.4" fill="currentColor"/><circle cx="215" cy="75" r="2.4" fill="currentColor"/><circle cx="235" cy="58" r="2.4" fill="currentColor"/><circle cx="205" cy="85" r="2.4" fill="currentColor"/><circle cx="225" cy="45" r="2.4" fill="currentColor"/><circle cx="240" cy="80" r="2.4" fill="currentColor"/><path d="M150,65L120,65"/><path d="M120,65L124.6,63L124.6,67Z" fill="currentColor" stroke="none"/><path d="M170,112L250,112"/><path d="M250,112L246.3,113.6L246.3,110.4Z" fill="currentColor" stroke="none"/><path d="M170,112L173.7,110.4L173.7,113.6Z" fill="currentColor" stroke="none"/><path d="M260,18L310,18" stroke="#E0B400" stroke-width="2"/><path d="M310,18L304.5,20.4L304.5,15.6Z" fill="#E0B400" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="135" y="58" font-size="11">e⁻ drift</text><text x="210" y="126" font-style="italic">v<tspan font-size="8" dy="3">d</tspan><tspan dy="-3"> Δt</tspan></text><text x="170" y="27">area A</text><text x="315" y="22" text-anchor="start" font-style="italic">E, I</text></g></svg>
<figcaption>In a time Δt every electron within the length $v_d\Delta t$ crosses the section.</figcaption>
</figure>

1. In a field $E$ each free electron has the acceleration $a=\dfrac{eE}{m}$ (opposite to $\vec E$).
2. A collision leaves it with a random velocity, and these average to zero. If the average time since the last collision is $\tau$, the average gain is
$$v_d=\frac{eE\tau}{m}$$
3. In time $\Delta t$ all the electrons in the volume $Av_d\Delta t$ cross the section. There are $nAv_d\Delta t$ of them, so
$$I=neAv_d$$
4. Put in $v_d$, and $E=\dfrac Vl$:
$$I=\frac{ne^2\tau A}{ml}\,V$$
5. At a fixed temperature everything in front of $V$ is constant. So $I\propto V$, which is Ohm's law, with
$$R=\frac{m}{ne^2\tau}\,\frac lA$$
6. Compare with $R=\rho\dfrac lA$:
$$\boxed{\rho=\frac{m}{ne^2\tau}}$$

**Marks examiners look for:** the meaning of $\tau$ · $I=neAv_d$ with the reason · $E=V/l$ · the words "at constant temperature" · the boxed result.

## Derivation sheet: Two cells in parallel

*About 9 lines and one figure · 6 minutes · 3 marks.*

**To prove:** cells $(\varepsilon_1,r_1)$ and $(\varepsilon_2,r_2)$ joined positive to positive act as one cell with
$$\varepsilon_\text{eq}=\frac{\varepsilon_1r_2+\varepsilon_2r_1}{r_1+r_2}$$
$$r_\text{eq}=\frac{r_1r_2}{r_1+r_2}$$

<figure class="fig">
<svg viewBox="0 0 330 155" role="img" aria-label="Two cells in parallel, positive to positive, driving a current through R" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M70,40L70,90"/><path d="M250,40L250,90"/><g transform="translate(110,40) rotate(0)"><path d="M-40,0L-3,0"/><path d="M-3,-5L-3,5" stroke-width="2.6"/><path d="M3,-11L3,11"/><path d="M3,0L40,0"/></g><g transform="translate(200,40) rotate(0)"><path d="M-50,0L-13,0L-10.8,-5L-6.5,5L-2.2,-5L2.2,5L6.5,-5L10.8,5L13,0L50,0"/></g><g transform="translate(110,90) rotate(0)"><path d="M-40,0L-3,0"/><path d="M-3,-5L-3,5" stroke-width="2.6"/><path d="M3,-11L3,11"/><path d="M3,0L40,0"/></g><g transform="translate(200,90) rotate(0)"><path d="M-50,0L-13,0L-10.8,-5L-6.5,5L-2.2,-5L2.2,5L6.5,-5L10.8,5L13,0L50,0"/></g><path d="M214,28L240,28" stroke="#E0B400" stroke-width="2"/><path d="M240,28L233.9,31.5L233.9,24.5Z" fill="#E0B400" stroke="none"/><path d="M214,78L240,78" stroke="#E0B400" stroke-width="2"/><path d="M240,78L233.9,81.5L233.9,74.5Z" fill="#E0B400" stroke="none"/><path d="M250,65L300,65L300,140L200,140"/><g transform="translate(160,140) rotate(0)"><path d="M-40,0L-13,0L-10.8,-5L-6.5,5L-2.2,-5L2.2,5L6.5,-5L10.8,5L13,0L40,0"/></g><path d="M120,140L25,140L25,65L70,65"/><path d="M300,85L300,112" stroke="#E0B400" stroke-width="2"/><path d="M300,112L296.5,105.9L303.5,105.9Z" fill="#E0B400" stroke="none"/><circle cx="70" cy="65" r="4" fill="currentColor" stroke="none"/><circle cx="250" cy="65" r="4" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="110" y="22" font-style="italic">ε₁</text><text x="200" y="22" font-style="italic">r₁</text><text x="110" y="72" font-style="italic">ε₂</text><text x="200" y="72" font-style="italic">r₂</text><text x="230" y="20" font-style="italic">I₁</text><text x="230" y="70" font-style="italic">I₂</text><text x="290" y="104" text-anchor="end" font-style="italic">I</text><text x="160" y="126" font-style="italic">R</text><text x="262" y="56" text-anchor="start">P</text><text x="58" y="56" text-anchor="end">N</text></g></svg>
<figcaption>Both cells have the same terminal voltage $V$. Their currents add at P.</figcaption>
</figure>

1. Both cells stand between P and N, so for each
$$V=\varepsilon_1-I_1r_1=\varepsilon_2-I_2r_2$$
2. So
$$I_1=\frac{\varepsilon_1-V}{r_1},\quad I_2=\frac{\varepsilon_2-V}{r_2}$$
3. At the junction $I=I_1+I_2$:
$$I=\left(\frac{\varepsilon_1}{r_1}+\frac{\varepsilon_2}{r_2}\right)-V\left(\frac1{r_1}+\frac1{r_2}\right)$$
4. Solve for $V$:
$$V=\frac{\varepsilon_1r_2+\varepsilon_2r_1}{r_1+r_2}-I\,\frac{r_1r_2}{r_1+r_2}$$
5. One cell would give $V=\varepsilon_\text{eq}-Ir_\text{eq}$. Compare the two lines:
$$\boxed{\varepsilon_\text{eq}=\frac{\varepsilon_1r_2+\varepsilon_2r_1}{r_1+r_2}}$$
$$\boxed{r_\text{eq}=\frac{r_1r_2}{r_1+r_2}}$$
6. A form that is easy to extend to many cells:
$$\frac{\varepsilon_\text{eq}}{r_\text{eq}}=\frac{\varepsilon_1}{r_1}+\frac{\varepsilon_2}{r_2}$$

**Marks examiners look for:** the figure with $I_1$, $I_2$, $I$ · "same terminal voltage" · the junction rule · the comparison with one cell · both results.

## Famous problem: The ladder that never ends

A ladder of 1 Ω resistors goes on for ever: one along the top, one down, one along, one down. What resistance do you measure between the two ends on the left?

<figure class="fig">
<svg viewBox="0 0 330 125" role="img" aria-label="Endless ladder of one ohm resistors" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><g transform="translate(70,30) rotate(0)"><path d="M-40,0L-13,0L-10.8,-5L-6.5,5L-2.2,-5L2.2,5L6.5,-5L10.8,5L13,0L40,0"/></g><g transform="translate(110,70) rotate(90)"><path d="M-40,0L-13,0L-10.8,-5L-6.5,5L-2.2,-5L2.2,5L6.5,-5L10.8,5L13,0L40,0"/></g><g transform="translate(150,30) rotate(0)"><path d="M-40,0L-13,0L-10.8,-5L-6.5,5L-2.2,-5L2.2,5L6.5,-5L10.8,5L13,0L40,0"/></g><g transform="translate(190,70) rotate(90)"><path d="M-40,0L-13,0L-10.8,-5L-6.5,5L-2.2,-5L2.2,5L6.5,-5L10.8,5L13,0L40,0"/></g><g transform="translate(230,30) rotate(0)"><path d="M-40,0L-13,0L-10.8,-5L-6.5,5L-2.2,-5L2.2,5L6.5,-5L10.8,5L13,0L40,0"/></g><g transform="translate(270,70) rotate(90)"><path d="M-40,0L-13,0L-10.8,-5L-6.5,5L-2.2,-5L2.2,5L6.5,-5L10.8,5L13,0L40,0"/></g><path d="M30,110L300,110"/><path d="M270,30L285,30"/><circle cx="26" cy="30" r="4"/><circle cx="26" cy="110" r="4"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="306" y="34" font-size="16">…</text><text x="312" y="114" font-size="16">…</text><text x="70" y="18">1 Ω</text><text x="150" y="18">1 Ω</text><text x="230" y="18">1 Ω</text><text x="98" y="74" text-anchor="end">1 Ω</text><text x="178" y="74" text-anchor="end">1 Ω</text><text x="258" y="74" text-anchor="end">1 Ω</text></g></svg>
<figcaption>Every resistor is 1 Ω. The ladder has no last rung.</figcaption>
</figure>

**Try it on paper first:** work out a ladder with one rung, then two, then three. Do the answers settle down? Then find a trick that needs only one line: what is left if you cut off the first two resistors?

<details><summary>Our worked solution</summary>

**Rung by rung.** One rung: $1+1=2$ Ω. Every new rung in front puts the old answer $x$ in parallel with 1 Ω and adds 1 Ω:

$$x_\text{new}=1+\frac{x}{1+x}$$

This gives 2, then 1.667, 1.625, 1.619, 1.618 … It settles.

**The trick.** Cut off the first two resistors. What remains is still an endless ladder, so it has the same resistance $x$. Then

$$x=1+\frac{x}{1+x}$$

$$x^2-x-1=0$$

$$\boxed{x=\frac{1+\sqrt5}{2}\approx1.618\ \Omega}$$

(The other root is negative, and a resistance cannot be.) This is the **golden ratio**, the number that also turns up in the Fibonacci series 1, 1, 2, 3, 5, 8 … In fact the rung-by-rung answers are $\frac21,\frac53,\frac{13}8,\frac{34}{21}$: Fibonacci numbers, every one.

**The idea to keep:** when a network contains a copy of itself, give the copy the same letter and write one equation.

</details>

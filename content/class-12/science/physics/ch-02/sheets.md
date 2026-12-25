## Derivation sheet: Potential of a point charge

*About 6 lines and one figure · 4 minutes · 2 marks.*

**To prove:** at a distance $r$ from a point charge $Q$,
$$V=\frac{1}{4\pi\varepsilon_0}\,\frac{Q}{r}$$

<figure class="fig">
<svg viewBox="0 0 330 84" role="img" aria-label="Charge Q at O, point P at distance r, and a unit positive charge at distance x being moved towards P" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M30,40H318" stroke-dasharray="3 3" stroke-width="1"/><circle cx="30" cy="40" r="9" class="uf" fill-opacity="0.2"/><path d="M26,40h8M30,36v8"/><circle cx="130" cy="40" r="3.4" fill="currentColor" stroke="none"/><circle cx="240" cy="40" r="5" fill="#E0B400" stroke="none"/><path d="M234,40H206M212,36L206,40L212,44" stroke="#E0B400" stroke-width="2.2"/><path d="M30,62H130M36,58L30,62L36,66M124,58L130,62L124,66" stroke-width="1"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="30" y="22">Q</text><text x="130" y="24">P</text><text x="250" y="24">+1 C, at distance x</text><text x="80" y="78" font-style="italic">r</text><text x="222" y="62">dx</text></g></svg>
<figcaption>A unit positive charge is brought in along the line from infinity to P.</figcaption>
</figure>

1. At distance $x$ the force on the unit charge is $\dfrac{kQ}{x^2}$, away from $Q$.
2. Our push is equal and opposite. For a small step $dx$ (negative, because $x$ is shrinking) the work is
$$dW=-\frac{kQ}{x^2}\,dx$$
3. Add the steps from infinity to $r$:
$$W=-\int_\infty^r\frac{kQ}{x^2}\,dx=\left[\frac{kQ}{x}\right]_\infty^r$$
4. Work per unit charge from infinity is the potential:
$$\boxed{V=\frac{1}{4\pi\varepsilon_0}\,\frac{Q}{r}}$$

**Marks examiners look for:** the definition (work per unit positive charge from infinity) · the minus sign explained · the limits $\infty$ to $r$ · the boxed result.

## Derivation sheet: Potential of a dipole

*About 9 lines and one figure · 6 minutes · 3 marks, often with a sketch of the equipotentials.*

**To prove:** at a distance $r\gg a$ from the centre, in a direction $\theta$ from $\vec p$,
$$V=\frac{1}{4\pi\varepsilon_0}\,\frac{p\cos\theta}{r^2}$$

<figure class="fig">
<svg viewBox="0 0 330 200" role="img" aria-label="Dipole with point P at distance r from its centre at angle theta" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20,150H310" stroke-dasharray="3 3" stroke-width="1"/><circle cx="98" cy="150" r="9" class="uf" fill-opacity="0.18"/><circle cx="98" cy="150" r="9"/><path d="M94,150H102"/><circle cx="202" cy="150" r="9" class="uf" fill-opacity="0.18"/><circle cx="202" cy="150" r="9"/><path d="M198,150H206"/><path d="M202,146V154"/><path d="M106,145L250,42" class="u"/><path d="M206,141L250,42" class="u"/><path d="M150,150L250,42" stroke-width="2"/><path d="M172,150A22,22 0 0 0 164.9,133.9"/><path d="M202,150L174.0,124.1" stroke="#E0B400" stroke-width="2" stroke-dasharray="4 3"/><path d="M150,150L174.0,124.1" stroke="#E0B400" stroke-width="3.4"/><circle cx="150" cy="150" r="2.6" fill="currentColor" stroke="none"/><circle cx="250" cy="42" r="3.4" fill="currentColor" stroke="none"/><path d="M110,183L190,183" stroke="#E0B400" stroke-width="2.4"/><path d="M190.0,183.0L182.7,179.7L182.7,186.3Z" fill="#E0B400" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="98" y="176">−q</text><text x="224" y="176">+q</text><text x="150" y="170">O</text><text x="262" y="40">P</text><text x="160" y="84" font-style="italic">r₂</text><text x="184" y="104" font-style="italic">r</text><text x="255" y="106" font-style="italic">r₁</text><text x="182" y="146" font-style="italic">θ</text><text x="198" y="190" text-anchor="start" font-style="italic">p</text><text x="262" y="143" text-anchor="middle" font-size="12">a cos θ is in gold</text></g></svg>
<figcaption>P is $r_1$ from $+q$ and $r_2$ from $-q$. The charges are $2a$ apart.</figcaption>
</figure>

1. Potentials add as numbers:
$$V=kq\left(\frac1{r_1}-\frac1{r_2}\right)$$
2. By the cosine rule,
$$r_1^2=r^2+a^2-2ar\cos\theta$$
$$r_2^2=r^2+a^2+2ar\cos\theta$$
3. For $r\gg a$ drop $a^2/r^2$ and use the binomial expansion:
$$\frac1{r_1}\approx\frac1r\left(1+\frac ar\cos\theta\right)$$
$$\frac1{r_2}\approx\frac1r\left(1-\frac ar\cos\theta\right)$$
4. Subtract, and put $p=2qa$:
$$V=\frac{kq}{r}\cdot\frac{2a\cos\theta}{r}$$
$$\boxed{V=\frac{1}{4\pi\varepsilon_0}\,\frac{p\cos\theta}{r^2}}$$
5. On the axis ($\theta=0$ or $180^\circ$) $V=\pm\dfrac{kp}{r^2}$. On the equatorial plane ($\theta=90^\circ$) $V=0$.

**Marks examiners look for:** the figure with $r_1$, $r_2$ and $\theta$ · the sum of two potentials with signs · "$r\gg a$" written down · $p=2qa$ · the two special cases.

## Derivation sheet: Energy stored in a capacitor

*About 8 lines and one graph · 5 minutes · 3 marks with the energy density.*

**To prove:** $U=\dfrac{Q^2}{2C}=\dfrac12CV^2$, and the energy in each unit of volume is $u=\dfrac12\varepsilon_0E^2$.

<figure class="fig">
<svg viewBox="0 0 330 186" role="img" aria-label="Voltage against charge for a capacitor: a straight line, the area under it is the stored energy" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M50,150L300,150" /><path d="M300.0,150.0L294.5,147.6L294.5,152.4Z" fill="currentColor" stroke="none"/><path d="M50,160L50,14" /><path d="M50.0,14.0L47.6,19.5L52.4,19.5Z" fill="currentColor" stroke="none"/><path d="M50,150L250,40V150Z" class="uf" fill-opacity="0.14"/><path d="M50,150L250,40" class="u" stroke-width="2.6"/><path d="M250,40V150M50,40H250" stroke-dasharray="3 3" stroke-width="1"/><path d="M150,95V150H164V87.3Z" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="56" y="22" text-anchor="start">voltage</text><text x="42" y="45" text-anchor="end" font-style="italic">V</text><text x="298" y="168" text-anchor="end">charge</text><text x="250" y="168" font-style="italic">Q</text><text x="157" y="168" font-style="italic">dq</text><text x="140" y="122" text-anchor="end" font-style="italic">q/C</text><text x="205" y="120">½QV</text></g></svg>
<figcaption>The area under the line is the work done.</figcaption>
</figure>

1. At some stage the charge is $q$ and the voltage is $q/C$.
2. Moving a further $dq$ across this voltage takes work $dW=\dfrac qC\,dq$.
3. Add from $0$ to $Q$:
$$U=\int_0^Q\frac qC\,dq=\frac{Q^2}{2C}$$
4. With $Q=CV$:
$$\boxed{U=\frac12CV^2=\frac12QV}$$
5. For parallel plates $C=\dfrac{\varepsilon_0A}{d}$ and $V=Ed$:
$$U=\frac12\,\frac{\varepsilon_0A}{d}\,(Ed)^2=\frac12\varepsilon_0E^2\,(Ad)$$
6. $Ad$ is the volume between the plates, so
$$\boxed{u=\frac12\varepsilon_0E^2}$$

**Marks examiners look for:** $dW=(q/C)\,dq$ · the integral with limits · one other form of $U$ · dividing by the volume $Ad$.

## Famous problem: Where did half the energy go?

A capacitor $C$ charged to $V$ is joined to an identical empty one. No charge is lost, yet half the energy disappears. You might blame the wire: use a thicker one, with less resistance, and less should be wasted. Does it work?

**Try it on paper first:** find the energy before and after. Then let the wire have resistance $R$ and add up the heat $I^2R$ made in it.

<details><summary>Our worked solution</summary>

**Before:** $U_i=\dfrac12CV^2$.

**After:** the charge $CV$ is shared equally, so each has the voltage $V/2$.

$$U_f=2\times\frac12C\left(\frac V2\right)^2=\frac14CV^2$$

Half is gone, whatever the wire is made of.

**The heat in the wire:** at first the whole voltage $V$ drives the current, so $I_0=V/R$. The current then dies away as $I=I_0e^{-2t/RC}$ (the two capacitors act in series, $C/2$).

$$H=\int_0^\infty I^2R\,dt=\frac{V^2}{R}\int_0^\infty e^{-4t/RC}\,dt$$

$$H=\frac{V^2}{R}\cdot\frac{RC}{4}=\frac14CV^2$$

$R$ cancels. A thick wire carries a larger current for a shorter time and makes exactly the same heat. If the resistance is made very small, the charge sloshes back and forth between the capacitors and radiates the energy away instead.

**The idea to keep:** charge is conserved; the energy of the capacitors is not. In a sharing problem, start from the charge.

</details>

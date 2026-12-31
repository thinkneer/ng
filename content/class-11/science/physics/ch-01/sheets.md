# Ch 1 · Units and Measurement — sheets

## Derivation sheet: Why relative doubts add in a product

*Length: half a page · 6 minutes*

**To prove:** if $A=l\,b$, then $\dfrac{\Delta A}{A}=\dfrac{\Delta l}{l}+\dfrac{\Delta b}{b}$, for small doubts.

<figure class="fig">
<svg viewBox="0 0 340 160" role="img" aria-label="A rectangle grows by a thin strip along each side when both sides are a little longer" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="60" y="40" width="190" height="80" rx="0" stroke="none" fill="var(--surface, #fff)"/><rect x="60" y="40" width="190" height="80" rx="0" class="uf" fill="currentColor" fill-opacity="0.12" stroke="currentColor" stroke-width="1.2"/><rect x="60" y="24" width="190" height="16" rx="0" fill="#E0B400" stroke="currentColor" stroke-width="0.9"/><rect x="250" y="40" width="20" height="80" rx="0" fill="#E0B400" stroke="currentColor" stroke-width="0.9"/><rect x="250" y="24" width="20" height="16" stroke-dasharray="3 2" stroke-width="1"/><path d="M60,136L250,136M245.5,133.8L250,136L245.5,138.2" stroke-width="1.1"/><path d="M250,136L60,136M64.5,138.2L60,136L64.5,133.8" stroke-width="1.1"/><text x="155" y="152" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">l</text><path d="M44,40L44,120M46.2,115.5L44,120L41.8,115.5" stroke-width="1.1"/><path d="M44,120L44,40M41.8,44.5L44,40L46.2,44.5" stroke-width="1.1"/><text x="30" y="84" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">b</text><text x="290" y="136" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">Δl</text><path d="M282,128L262,112" stroke-width="1" stroke-dasharray="2 2"/><text x="30" y="28" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">Δb</text><path d="M42,26L64,31" stroke-width="1" stroke-dasharray="2 2"/><text x="155" y="85" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">area l × b</text><text x="155" y="14" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">strip l × Δb</text><text x="312" y="72" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">strip</text><text x="312" y="87" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">b × Δl</text>
</svg>
<figcaption>The sides may be longer by Δl and Δb. The gold strips are the extra area.</figcaption>
</figure>

1. The largest possible area is $A+\Delta A=(l+\Delta l)(b+\Delta b)$.
2. Multiply out: $lb+l\,\Delta b+b\,\Delta l+\Delta l\,\Delta b$.
3. Take away $A=lb$. The two strips and the corner are left.
4. The corner $\Delta l\,\Delta b$ is a small part of a small part: leave it out.

$$\Delta A=l\,\Delta b+b\,\Delta l$$

5. Divide every term by $A=lb$:

$$\boxed{\frac{\Delta A}{A}=\frac{\Delta l}{l}+\frac{\Delta b}{b}}$$

**For a power:** $a^3=a\times a\times a$, so $\Delta a/a$ is added three times.

**Marks examiners look for:** the largest value written first · the product of two small terms left out, with the reason · division by the product.

**Test it:** $l=12.0\pm0.1$, $b=5.0\pm0.1$. The rule gives 1.7 cm². The real extremes are 61.71 and 58.31 cm², which is 1.7 on each side of 60.

## Famous problem: A secret in a photograph

In 1947 the United States printed photographs of the first atomic test, of July 1945. The energy released stayed secret. But each picture carried a time and a scale of length. The British physicist **G. I. Taylor** read off the radius of the ball of hot air. At $t=0.025$ s it was 130 m.

<figure class="fig">
<svg viewBox="0 0 340 166" role="img" aria-label="A growing half ball of hot air of radius R above the ground" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,140L320,140" stroke-width="1.6" /><path d="M80,140A90,90 0 0 1 260,140Z" stroke="none" fill="var(--surface, #fff)"/><path d="M80,140A90,90 0 0 1 260,140Z" class="uf" fill="currentColor" fill-opacity="0.16" stroke="currentColor" stroke-width="1.2"/><path d="M170,140L170,50" stroke-width="1" stroke-dasharray="3 3"/><path d="M170,140L233.6,76.4M228.9,78L233.6,76.4L232,81.1" stroke-width="1.5" stroke="#E0B400"/><path d="M233.6,76.4L170,140M174.7,138.4L170,140L171.6,135.3" stroke-width="1.5" stroke="#E0B400"/><text x="190" y="102" font-size="15" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">R</text><text x="300" y="60" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">air, ρ</text><text x="64" y="60" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">t = 0.025 s</text><text x="170" y="158" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">ground</text>
</svg>
<figcaption>What can the radius R depend on?</figcaption>
</figure>

Taylor's thought: in such a violent blast only three things can matter, the energy $E$, the time $t$ and the density of the air pushed aside, $\rho=1.25$ kg m⁻³.

(a) Write the dimensions of $R$, $E$, $t$ and $\rho$.

(b) Assume $R=k\,E^x\,t^y\,\rho^z$ and find $x$, $y$ and $z$.

(c) Solve for $E$. Take $k=1$ and put in the numbers.

(d) One thousand tons of TNT (1 kt) release $4.2\times10^{12}$ J. Give $E$ in kt.

(e) At $t=0.062$ s the radius was 185 m. Does the same formula give about the same energy? Why is this a good test?

<details><summary>Our worked solution</summary>

**(a)** R: L. E: M L² T⁻². t: T. ρ: M L⁻³.

**(b)** M: $0=x+z$. L: $1=2x-3z$. T: $0=-2x+y$.

From the first, $z=-x$, so $1=5x$.

$$x=\tfrac15,\quad y=\tfrac25,\quad z=-\tfrac15$$

**(c)** $R^5=\dfrac{E\,t^2}{\rho}$, so

$$E=\frac{\rho R^5}{t^2}$$

$$E=\frac{1.25\times130^5}{0.025^2}=7.4\times10^{13}\ \text{J}$$

**(d)** $7.4\times10^{13}\div4.2\times10^{12}$

$$\boxed{\text{about }18\ \text{kt}}$$

Taylor, who also worked out $k$, published 16.8 kt in 1950. The secret figure was about 20 kt.

**(e)** $1.25\times185^5\div0.062^2=7.0\times10^{13}$ J. Nearly the same, although the radius and the time are quite different. So the guess about what matters was right.

**Remember:** the skill is not the algebra. It is choosing what can matter.

</details>

## Famous problem: Four and a half times too weak

The *Mars Climate Orbiter* was launched in December 1998. On its way small thrusters fired many times, and each push was entered in a file. The program that wrote the file used **pound-force seconds**. The program that read it expected **newton seconds**. Nobody had written the unit beside the number.

<figure class="fig">
<svg viewBox="0 0 340 180" role="img" aria-label="Planned path high above Mars and the flown path that enters the air" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M340,30A150,150 0 0 0 214,176H340Z" stroke="none" fill="var(--surface, #fff)"/><path d="M340,30A150,150 0 0 0 214,176H340Z" class="uf" fill="currentColor" fill-opacity="0.25" stroke="currentColor" stroke-width="1.2"/><text x="300" y="130" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">Mars</text><path d="M20,40Q170,60 240,176" stroke="#E0B400" stroke-width="2.4"/><path d="M20,40Q190,20 300,8" stroke-width="1.4" stroke-dasharray="5 4"/><text x="62" y="96" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">flown: 57 km</text><text x="120" y="20" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">planned: 226 km</text>
</svg>
<figcaption>Planned and flown on 23 September 1999.</figcaption>
</figure>

One pound-force is the weight of 0.4536 kg where $g=9.81$ m s⁻².

(a) Find 1 pound-force in newton.

(b) A thruster gave a push of 100 pound-force seconds. The file said 100. What did the reading program believe, in N s, and what was true?

(c) By what factor was each push judged wrongly, and in which direction?

(d) The planned height was 226 km. The craft came in at about 57 km. It could survive down to about 80 km. By how much did it miss the planned height, and the safe one?

(e) Write one rule for your own notebook that would have saved it.

<details><summary>Our worked solution</summary>

**(a)** $0.4536\times9.81$

$$\boxed{4.45\ \text{N}}$$

**(b)** Believed: 100 N s. True: 445 N s.

**(c)** Each push was taken to be **4.45 times weaker** than it was. One push did little harm. Months of them, all wrong in the same way, added up: a systematic error.

**(d)** Planned: 169 km too low. Safe: 23 km too low.

**(e)** For example: *a number without its unit is not an answer.*

</details>

## Famous problem: The metre that nearly was

In 1790 France wanted a unit of length that belonged to no king. One plan: take a pendulum that needs exactly **one second** from side to side, and call its length one metre.

<figure class="fig">
<svg viewBox="0 0 340 172" role="img" aria-label="A pendulum that takes one second from side to side" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M170,16L170,130" stroke-width="1" stroke-dasharray="4 3"/><path d="M110,16L230,16" stroke-width="3" /><path d="M170,16L122,124" stroke-width="1.5" /><circle cx="122" cy="124" r="9" stroke="none" fill="var(--surface, #fff)"/><circle cx="122" cy="124" r="9" class="uf" fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="1.2"/><circle cx="218" cy="124" r="9" stroke="none" fill="var(--surface, #fff)"/><circle cx="218" cy="124" r="9" class="uf" fill="currentColor" fill-opacity="0.08" stroke="currentColor" stroke-width="0.8"/><path d="M136,136Q170,150 204,136" stroke-width="1.4" stroke="#E0B400"/><text x="134" y="66" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">l</text><text x="170" y="164" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">one way: 1 second</text>
</svg>
<figcaption>The seconds pendulum: 1 s across, 2 s for a full swing.</figcaption>
</figure>

(a) A full swing takes $T=2$ s. Use $T=2\pi\sqrt{l/g}$ and find $l$ for $g=9.81$ m s⁻².

(b) If this length had become the metre, what would the number for $g$ have been, everywhere the plan was used?

(c) $g$ is 9.780 m s⁻² at the equator and 9.832 m s⁻² at the poles. Find both lengths.

(d) So what is wrong with this standard? What did the French choose in 1791, and what is used today?

<details><summary>Our worked solution</summary>

**(a)** $l=\dfrac{gT^2}{4\pi^2}=\dfrac{g}{\pi^2}=\dfrac{9.81}{9.870}$

$$\boxed{l=0.994\ \text{m}}$$

Only 6 mm short of our metre.

**(b)** $l=1$ needs $g=\pi^2=9.87$ in the new unit. That is why $g$ and $\pi^2$ are so close.

**(c)** Equator: 0.9909 m. Pole: 0.9962 m.

**(d)** It changes from place to place by 5 mm, and it leans on a second standard, the second. In 1791 they chose one ten-millionth of the distance from the pole to the equator. Today the metre is fixed through the speed of light, the same everywhere.

</details>

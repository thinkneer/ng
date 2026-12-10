## Derivation sheet: Field on the axis of a dipole

*About 7 lines and one figure · 5 minutes · a 3-mark regular, part of 5-markers.*

**To prove:** at a distance $r$ from the centre of a dipole, on its axis,
$$E=\frac{1}{4\pi\varepsilon_0}\,\frac{2pr}{(r^2-a^2)^2}\approx\frac{1}{4\pi\varepsilon_0}\,\frac{2p}{r^3}\quad(r\gg a)$$

<figure class="fig">
<svg viewBox="0 0 320 110" role="img" aria-label="Dipole with −q at A and +q at B, centre O, and a point P on the axis to the right" fill="none" stroke="currentColor">
<line x1="20" y1="60" x2="300" y2="60" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="60" y1="60" x2="140" y2="60" stroke-width="2"/>
<path d="M232,60 L292,60 M286,56 L292,60 L286,64" stroke="#E0B400" stroke-width="2"/>
<path d="M232,60 L262,60" class="u" stroke-width="1"/>
<path d="M60,82 L140,82 M66,78 L60,82 L66,86 M134,78 L140,82 L134,86" stroke-width="1"/>
<path d="M100,98 L232,98 M106,94 L100,98 L106,102 M226,94 L232,98 L226,102" stroke-width="1"/>
<g fill="currentColor" stroke="none" font-size="11">
<circle cx="60" cy="60" r="7" class="uf"/><circle cx="140" cy="60" r="7" class="uf"/><circle cx="100" cy="60" r="2.5"/><circle cx="232" cy="60" r="2.5"/>
<text x="52" y="45">−q (A)</text><text x="128" y="45">+q (B)</text><text x="96" y="50">O</text><text x="228" y="50">P</text>
<text x="96" y="78">2a</text><text x="162" y="94">r</text><text x="262" y="50">E</text>
</g>
</svg>
<figcaption>P is on the axis, a distance $r$ from O; it is $r-a$ from +q and $r+a$ from −q.</figcaption>
</figure>

1. Field at P due to +q (away from B, along $\hat p$): $E_+=\dfrac{kq}{(r-a)^2}$.
2. Field at P due to −q (towards A, against $\hat p$): $E_-=\dfrac{kq}{(r+a)^2}$.
3. $E_+>E_-$, so the net field points along $\hat p$:
$$E=kq\left[\frac{1}{(r-a)^2}-\frac{1}{(r+a)^2}\right]$$
4. Combine the fractions: $(r+a)^2-(r-a)^2=4ar$.
$$E=\frac{4kqar}{(r^2-a^2)^2}=\frac{2kpr}{(r^2-a^2)^2}\qquad(p=2qa)$$
5. For a short dipole, $r\gg a$, so $(r^2-a^2)^2\approx r^4$:
$$\boxed{E=\frac{1}{4\pi\varepsilon_0}\,\frac{2p}{r^3},\ \text{along }\vec p}$$

**Marks examiners look for:** the figure with $r-a$ and $r+a$ · the two fields with directions · the subtraction worked out · $r\gg a$ stated · direction of $\vec E$ along $\vec p$.

## Derivation sheet: Field on the equatorial line of a dipole

*About 7 lines and one figure · 5 minutes · 3 marks.*

**To prove:** at a distance $r$ from the centre, on the perpendicular bisector,
$$E=\frac{1}{4\pi\varepsilon_0}\,\frac{p}{(r^2+a^2)^{3/2}}\approx\frac{1}{4\pi\varepsilon_0}\,\frac{p}{r^3},\ \text{opposite to }\vec p$$

<figure class="fig">
<svg viewBox="0 0 320 170" role="img" aria-label="Dipole with point P on its perpendicular bisector; the fields of +q and −q at P and their sum pointing opposite to p" fill="none" stroke="currentColor">
<line x1="80" y1="140" x2="240" y2="140" stroke-width="2"/>
<line x1="160" y1="150" x2="160" y2="40" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="80" y1="140" x2="160" y2="60" stroke-width="1" stroke-dasharray="2 2"/>
<line x1="240" y1="140" x2="160" y2="60" stroke-width="1" stroke-dasharray="2 2"/>
<path d="M160,60 L124,24 M125,32 L124,24 L132,25" class="u" stroke-width="1.6"/>
<path d="M160,60 L124,96 M125,88 L124,96 L132,95" class="u" stroke-width="1.6"/>
<path d="M160,60 L110,60 M116,56 L110,60 L116,64" stroke="#E0B400" stroke-width="2.2"/>
<g fill="currentColor" stroke="none" font-size="11">
<circle cx="80" cy="140" r="7" class="uf"/><circle cx="240" cy="140" r="7" class="uf"/><circle cx="160" cy="60" r="2.5"/>
<text x="62" y="162">−q (A)</text><text x="228" y="162">+q (B)</text><text x="166" y="72">P</text><text x="164" y="110">r</text>
<text x="104" y="22">E₊</text><text x="104" y="104">E₋</text><text x="62" y="64">E (net)</text>
<text x="204" y="108">√(r²+a²)</text>
</g>
</svg>
<figcaption>P is the same distance $\sqrt{r^2+a^2}$ from both charges. The components across the axis cancel; those along it add.</figcaption>
</figure>

1. Both charges are $\sqrt{r^2+a^2}$ from P, so $E_+=E_-=\dfrac{kq}{r^2+a^2}$.
2. Resolve each along and across the dipole axis. The components across the axis are equal and opposite: they cancel.
3. The components along the axis both point from +q towards −q, so they add. Each is $E_+\cos\theta$ with $\cos\theta=\dfrac{a}{\sqrt{r^2+a^2}}$.
4. Net field:
$$E=2\cdot\frac{kq}{r^2+a^2}\cdot\frac{a}{\sqrt{r^2+a^2}}=\frac{k(2qa)}{(r^2+a^2)^{3/2}}$$
5. With $p=2qa$ and $r\gg a$:
$$\boxed{E=\frac{1}{4\pi\varepsilon_0}\,\frac{p}{r^3},\ \text{opposite to }\vec p}$$

**Marks examiners look for:** equal distances $\sqrt{r^2+a^2}$ · which components cancel and which add · $\cos\theta$ written in terms of $a$ and $r$ · direction opposite to $\vec p$. Compare: the axial field is twice as strong at the same distance.

## Derivation sheet: Field of a long straight wire (Gauss's law)

*About 6 lines and one figure · 4 minutes · 3 marks.*

**To prove:** for an infinitely long wire with charge $\lambda$ per unit length,
$$E=\frac{\lambda}{2\pi\varepsilon_0 r}$$

<figure class="fig">
<svg viewBox="0 0 320 160" role="img" aria-label="Long charged wire through the axis of a cylindrical Gaussian surface of radius r and length l, with the field pointing radially outward" fill="none" stroke="currentColor">
<line x1="160" y1="5" x2="160" y2="155" stroke-width="2.4"/>
<ellipse cx="160" cy="35" rx="60" ry="12" class="u" stroke-width="1.4"/>
<ellipse cx="160" cy="125" rx="60" ry="12" class="u" stroke-width="1.4" stroke-dasharray="4 3"/>
<line x1="100" y1="35" x2="100" y2="125" class="u" stroke-width="1.4"/><line x1="220" y1="35" x2="220" y2="125" class="u" stroke-width="1.4"/>
<path d="M220,80 L262,80 M256,76 L262,80 L256,84" stroke="#E0B400" stroke-width="2"/>
<path d="M100,80 L58,80 M64,76 L58,80 L64,84" stroke="#E0B400" stroke-width="2"/>
<line x1="160" y1="80" x2="220" y2="80" stroke-width="1" stroke-dasharray="2 2"/>
<g fill="currentColor" stroke="none" font-size="11">
<text x="186" y="74">r</text><text x="264" y="76">E</text><text x="40" y="76">E</text>
<text x="228" y="40">end face</text><text x="230" y="108">curved surface</text><text x="166" y="152">λ</text>
<text x="80" y="104">l</text>
</g>
</svg>
<figcaption>Gaussian surface: a cylinder of radius $r$ and length $l$ with the wire along its axis.</figcaption>
</figure>

1. By symmetry $\vec E$ points radially outward and has the same size at every point of the curved surface.
2. End faces: $\vec E$ lies along the face, so $\vec E\perp d\vec S$ and their flux is zero.
3. Curved surface: $\vec E\parallel d\vec S$, so the flux is $E\cdot2\pi rl$.
4. Charge enclosed $=\lambda l$. Gauss's law, $\Phi=q_\text{enc}/\varepsilon_0$:
$$E\cdot2\pi rl=\frac{\lambda l}{\varepsilon_0}$$
$$\boxed{E=\frac{\lambda}{2\pi\varepsilon_0 r}}$$

**Marks examiners look for:** the cylinder drawn with the wire on its axis · zero flux through the ends, with the reason · enclosed charge $\lambda l$ · $E\propto1/r$.

## Derivation sheet: Field of an infinite plane sheet (Gauss's law)

*About 5 lines and one figure · 4 minutes · 2 or 3 marks.*

**To prove:** for a large sheet with charge $\sigma$ per unit area,
$$E=\frac{\sigma}{2\varepsilon_0}$$

<figure class="fig">
<svg viewBox="0 0 320 150" role="img" aria-label="Charged plane sheet seen edge-on, crossed by a short cylinder (pillbox) of face area A, with the field pointing away on both sides" fill="none" stroke="currentColor">
<path d="M140,10 L180,30 L180,145 L140,125 Z" stroke-width="1.6"/>
<rect x="95" y="58" width="130" height="44" class="u" stroke-width="1.4" rx="4"/>
<ellipse cx="95" cy="80" rx="8" ry="22" class="u" stroke-width="1.4"/><ellipse cx="225" cy="80" rx="8" ry="22" class="u" stroke-width="1.4"/>
<path d="M233,80 L282,80 M276,76 L282,80 L276,84" stroke="#E0B400" stroke-width="2"/>
<path d="M87,80 L38,80 M44,76 L38,80 L44,84" stroke="#E0B400" stroke-width="2"/>
<g fill="currentColor" stroke="none" font-size="11">
<text x="148" y="140">σ</text><text x="284" y="76">E</text><text x="24" y="76">E</text>
<text x="226" y="54">face A</text><text x="60" y="54">face A</text>
</g>
</svg>
<figcaption>A short cylinder (pillbox) crosses the sheet; each flat face has area $A$.</figcaption>
</figure>

1. By symmetry $\vec E$ is perpendicular to the sheet and points away from it on both sides (for $\sigma>0$).
2. Curved side of the cylinder: $\vec E$ runs along it, so its flux is zero.
3. Each flat face: flux $EA$. Total flux $=2EA$.
4. Charge enclosed $=\sigma A$. Gauss's law:
$$2EA=\frac{\sigma A}{\varepsilon_0}$$
$$\boxed{E=\frac{\sigma}{2\varepsilon_0}}$$

**Marks examiners look for:** the pillbox crossing the sheet · flux through **both** faces ($2EA$) · the field does not depend on distance.

## Famous problem: Feynman's one per cent

Richard Feynman began his lectures on electricity with a startling claim, here in our own words: if you stood at arm's length from a friend, and each of you had just one per cent more electrons than protons, the push between you would be enormous, comparable to the weight of the whole Earth. Check it with an estimate on paper.

*Take a person of mass 60 kg, roughly half of whose nucleons are protons; arm's length 0.6 m; $m_p\approx1.67\times10^{-27}$ kg; Earth's mass $6.0\times10^{24}$ kg.*

<details><summary>Our worked solution</summary>

**Given:** $m=60$ kg, $r=0.6$ m, 1 % extra electrons.<br>**To find:** the force between the two people, compared with the Earth's weight $M_Eg$.

**Number of protons in one person:**
$$N_\text{nucleons}=\frac{60}{1.67\times10^{-27}}\approx3.6\times10^{28}$$
$$N_p\approx\tfrac12N_\text{nucleons}\approx1.8\times10^{28}$$

**Extra charge (1 % of that, in electrons):**
$$q=0.01\times1.8\times10^{28}\times1.6\times10^{-19}\approx2.9\times10^{7}\ \text{C}$$

**Coulomb's law:**
$$F=\frac{9\times10^9\times(2.9\times10^7)^2}{(0.6)^2}$$
$$F\approx2\times10^{25}\ \text{N}$$

**The Earth's weight:**
$$M_Eg=6.0\times10^{24}\times9.8\approx6\times10^{25}\ \text{N}$$

$$\boxed{F\approx\tfrac13M_Eg:\ \text{the same order as the Earth's weight}}$$

**What it teaches:** electric forces are fantastically strong. We never notice them because matter is almost perfectly neutral; the + and − charges cancel to far better than one part in a hundred. Gravity wins on the scale of planets only because it never cancels.

</details>

## Famous problem: Why a charge cannot sit still in a field of charges alone

Can you arrange fixed charges so that a small positive charge placed at some empty point P stays put, and comes back if nudged in **any** direction? Use Gauss's law to decide. (This is Earnshaw's theorem, 1842.)

*Try it on paper first: if the charge is to come back from every side, which way must the field point all around P?*

<details><summary>Our worked solution</summary>

<figure class="fig">
<svg viewBox="0 0 320 150" role="img" aria-label="A small sphere around an empty point P with field arrows pointing inward from every side" fill="none" stroke="currentColor">
<circle cx="160" cy="75" r="45" class="u" stroke-width="1.4" stroke-dasharray="4 3"/>
<g stroke="#E0B400" stroke-width="1.8">
<path d="M160,8 L160,26 M156,20 L160,26 L164,20"/><path d="M160,142 L160,124 M156,130 L160,124 L164,130"/>
<path d="M93,75 L111,75 M105,71 L111,75 L105,79"/><path d="M227,75 L209,75 M215,71 L209,75 L215,79"/>
<path d="M113,28 L126,41 M119,40 L126,41 L125,34"/><path d="M207,122 L194,109 M201,110 L194,109 L195,116"/>
<path d="M207,28 L194,41 M195,34 L194,41 L201,40"/><path d="M113,122 L126,109 M125,116 L126,109 L119,110"/>
</g>
<g fill="currentColor" stroke="none" font-size="11"><circle cx="160" cy="75" r="2.5"/><text x="166" y="72">P</text><text x="214" y="40">small closed surface</text></g>
</svg>
<figcaption>For a stable rest at P, the field would have to point inward all round P.</figcaption>
</figure>

**Step 1 (what stability needs):** a small +q at P must be pushed back towards P whichever way it moves. So just around P the field must point **inward** from every side.

**Step 2 (flux):** draw a small closed surface round P. If $\vec E$ points inward everywhere on it, the total flux through it is negative:
$$\Phi=\oint\vec E\cdot d\vec S<0$$

**Step 3 (Gauss's law):** $\Phi=q_\text{enc}/\varepsilon_0$. A negative flux needs negative charge inside the surface. But P is an empty point: $q_\text{enc}=0$, so $\Phi=0$.

$$\boxed{\text{Contradiction: no stable rest at an empty point}}$$

**What it teaches:** a charge can be balanced (the net force can be zero, like at the neutral point between two like charges) but never stably held by electrostatic forces alone. Nudge it sideways from that neutral point and it drifts away. That is why ion traps use changing fields or magnetic fields as well.

</details>

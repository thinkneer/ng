## Derivation sheet: Displacement current and the field in the gap

*About 12 lines and one figure · 7 minutes · 3 or 5 marks.*

**To prove:** between circular plates of radius $R$, charged by a current $i$,
$$i_d=\varepsilon_0\frac{d\Phi_E}{dt}=i$$
$$B=\frac{\mu_0i\,r}{2\pi R^2}\quad(r<R)$$

<figure class="fig">
<svg viewBox="0 0 344 186" role="img" aria-label="Left: a round plate seen face on with circular magnetic field lines inside and outside its edge. Right: B rises in proportion to r up to the plate edge, then falls as 1 over r" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="84" cy="92" r="52" class="uf" fill-opacity="0.14" stroke-width="2"/><circle cx="84" cy="92" r="26" stroke="#E0B400" stroke-width="1.8" stroke-dasharray="5 4"/><path d="M110,89L113.4,97L106.6,97Z" fill="#E0B400" stroke="none"/><circle cx="84" cy="92" r="68" stroke="#E0B400" stroke-width="1.8" stroke-dasharray="5 4"/><path d="M152,89L155.4,97L148.6,97Z" fill="#E0B400" stroke="none"/><circle cx="84" cy="92" r="2" fill="currentColor"/><circle cx="66" cy="66" r="2" fill="currentColor"/><circle cx="102" cy="66" r="2" fill="currentColor"/><circle cx="66" cy="118" r="2" fill="currentColor"/><circle cx="102" cy="118" r="2" fill="currentColor"/><circle cx="48" cy="92" r="2" fill="currentColor"/><circle cx="120" cy="92" r="2" fill="currentColor"/><path d="M190,150L329.6,150"/><path d="M336,150L328,153.4L328,146.6Z" fill="currentColor" stroke="none"/><path d="M190,150L190,34.4"/><path d="M190,28L193.4,36L186.6,36Z" fill="currentColor" stroke="none"/><path d="M250,150L250,50" stroke-width="1" stroke-dasharray="3 3"/><path d="M190,150L250,56L250,56L252.5,59.8L255.1,63.3L257.6,66.6L260.1,69.6L262.7,72.4L265.2,75L267.7,77.4L270.3,79.7L272.8,81.9L275.3,83.9L277.9,85.8L280.4,87.6L282.9,89.3L285.5,90.9L288,92.4L290.5,93.9L293.1,95.3L295.6,96.6L298.1,97.8L300.7,99L303.2,100.2L305.7,101.3L308.3,102.3L310.8,103.3L313.3,104.3L315.9,105.2L318.4,106.1L320.9,106.9L323.5,107.7L326,108.5" stroke="#E0B400" stroke-width="2.4"/><g fill="currentColor" stroke="none"><text x="84" y="178" text-anchor="middle">plate, face on</text><text x="202" y="34" text-anchor="start">B</text><text x="334" y="168" text-anchor="middle">r</text><text x="250" y="168" text-anchor="middle">r = R</text><text x="214" y="92" text-anchor="end">∝ r</text><text x="300" y="76" text-anchor="middle">∝ 1/r</text></g></svg>
<figcaption>Left: circles of B in the gap. Right: B against distance from the axis.</figcaption>
</figure>

1. Charge $Q$ on plates of area $A=\pi R^2$ gives
$$E=\frac{Q}{\varepsilon_0A}$$
2. Flux of $E$ through the whole gap:
$$\Phi_E=EA=\frac{Q}{\varepsilon_0}$$
3. Differentiate:
$$i_d=\varepsilon_0\frac{d\Phi_E}{dt}=\frac{dQ}{dt}=i$$
4. For the field, draw a circle of radius $r<R$ about the axis. No charge crosses it, so $i_c=0$.
5. $E$ is uniform, so the circle encloses a share of $i_d$ equal to its share of the area:
$$i_\text{enc}=i\,\frac{\pi r^2}{\pi R^2}=i\,\frac{r^2}{R^2}$$
6. By symmetry $B$ is the same all round the circle. The Ampère–Maxwell law gives
$$B(2\pi r)=\mu_0i\,\frac{r^2}{R^2}$$
$$\boxed{B=\frac{\mu_0i\,r}{2\pi R^2}}$$
7. For $r>R$ the whole of $i_d$ is enclosed, so
$$B=\frac{\mu_0i}{2\pi r}$$
the field of a straight wire.

**Marks examiners look for:** $E=Q/\varepsilon_0A$ · the flux · the derivative named as $i_d$ · the share $r^2/R^2$ · the law with both terms written.

## Derivation sheet: Equal energy in E and B

*About 7 lines · 4 minutes · 2 or 3 marks.*

**To prove:** in an EM wave in vacuum the average energy densities of the two fields are equal.

1. For the electric field
$$u_E=\tfrac12\varepsilon_0E^2$$
2. For the magnetic field
$$u_B=\frac{B^2}{2\mu_0}$$
3. With $E=E_0\sin(kx-\omega t)$ and $B=B_0\sin(kx-\omega t)$, the average of $\sin^2$ is ½:
$$\overline{u_E}=\tfrac14\varepsilon_0E_0^2$$
$$\overline{u_B}=\frac{B_0^2}{4\mu_0}$$
4. Use $B_0=E_0/c$ and $c^2=1/\mu_0\varepsilon_0$:
$$\overline{u_B}=\frac{E_0^2}{4\mu_0c^2}=\tfrac14\varepsilon_0E_0^2$$
$$\boxed{\overline{u_B}=\overline{u_E}}$$

**Marks examiners look for:** both energy densities · the factor ½ from averaging · $E_0=cB_0$ · $c^2=1/\mu_0\varepsilon_0$.

## Famous problem: Measure the speed of light with a bar of chocolate

Take the turntable out of a microwave oven, lay a wide bar of chocolate on a plate, and run the oven for a few seconds, with an adult beside you. The bar does not melt evenly. It softens in spots. In one trial the centres of neighbouring spots are 6.1 cm apart, and the label on the back of the oven says 2450 MHz. How fast does light travel? And why spots at all?

**Try it on paper first:** think of the waves you met on a string fixed at both ends. How far apart are two places of strongest vibration?

<details><summary>Our worked solution</summary>

**Why spots.** The metal walls reflect the waves. Waves going one way add to waves coming back and make a **standing wave**. At some places the field swings strongly, at others hardly at all. The turntable is there to carry the food through both.

<figure class="fig">
<svg viewBox="0 0 340 166" role="img" aria-label="A standing wave in the oven: strong at four places, half a wavelength apart, where the chocolate melts" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="20" y="30" width="300" height="90" rx="4" stroke-width="1.8"/><path d="M20,75L23.3,70.5L26.7,66.2L30,62L33.3,58L36.7,54.4L40,51.2L43.3,48.5L46.7,46.2L50,44.6L53.3,43.5L56.7,43L60,43.2L63.3,44L66.7,45.3L70,47.3L73.3,49.8L76.7,52.8L80,56.2L83.3,60L86.7,64.1L90,68.3L93.3,72.8L96.7,77.2L100,81.7L103.3,85.9L106.7,90L110,93.8L113.3,97.2L116.7,100.2L120,102.7L123.3,104.7L126.7,106L130,106.8L133.3,107L136.7,106.5L140,105.4L143.3,103.8L146.7,101.5L150,98.8L153.3,95.6L156.7,92L160,88L163.3,83.8L166.7,79.5L170,75L173.3,70.5L176.7,66.2L180,62L183.3,58L186.7,54.4L190,51.2L193.3,48.5L196.7,46.2L200,44.6L203.3,43.5L206.7,43L210,43.2L213.3,44L216.7,45.3L220,47.3L223.3,49.8L226.7,52.8L230,56.2L233.3,60L236.7,64.1L240,68.3L243.3,72.8L246.7,77.2L250,81.7L253.3,85.9L256.7,90L260,93.8L263.3,97.2L266.7,100.2L270,102.7L273.3,104.7L276.7,106L280,106.8L283.3,107L286.7,106.5L290,105.4L293.3,103.8L296.7,101.5L300,98.8L303.3,95.6L306.7,92L310,88L313.3,83.8L316.7,79.5L320,75" class="u" stroke-width="2.2"/><path d="M20,75L23.3,79.5L26.7,83.8L30,88L33.3,92L36.7,95.6L40,98.8L43.3,101.5L46.7,103.8L50,105.4L53.3,106.5L56.7,107L60,106.8L63.3,106L66.7,104.7L70,102.7L73.3,100.2L76.7,97.2L80,93.8L83.3,90L86.7,85.9L90,81.7L93.3,77.2L96.7,72.8L100,68.3L103.3,64.1L106.7,60L110,56.2L113.3,52.8L116.7,49.8L120,47.3L123.3,45.3L126.7,44L130,43.2L133.3,43L136.7,43.5L140,44.6L143.3,46.2L146.7,48.5L150,51.2L153.3,54.4L156.7,58L160,62L163.3,66.2L166.7,70.5L170,75L173.3,79.5L176.7,83.8L180,88L183.3,92L186.7,95.6L190,98.8L193.3,101.5L196.7,103.8L200,105.4L203.3,106.5L206.7,107L210,106.8L213.3,106L216.7,104.7L220,102.7L223.3,100.2L226.7,97.2L230,93.8L233.3,90L236.7,85.9L240,81.7L243.3,77.2L246.7,72.8L250,68.3L253.3,64.1L256.7,60L260,56.2L263.3,52.8L266.7,49.8L270,47.3L273.3,45.3L276.7,44L280,43.2L283.3,43L286.7,43.5L290,44.6L293.3,46.2L296.7,48.5L300,51.2L303.3,54.4L306.7,58L310,62L313.3,66.2L316.7,70.5L320,75" class="u" stroke-width="1.4" stroke-dasharray="5 4"/><circle cx="57.5" cy="75" r="7" fill="#E0B400" fill-opacity="0.9" stroke-width="1"/><circle cx="132.5" cy="75" r="7" fill="#E0B400" fill-opacity="0.9" stroke-width="1"/><circle cx="207.5" cy="75" r="7" fill="#E0B400" fill-opacity="0.9" stroke-width="1"/><circle cx="282.5" cy="75" r="7" fill="#E0B400" fill-opacity="0.9" stroke-width="1"/><path d="M74,140L64.8,140"/><path d="M60,140L66,137.5L66,142.5Z" fill="currentColor" stroke="none"/><path d="M116,140L125.2,140"/><path d="M130,140L124,142.5L124,137.5Z" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none"><text x="95" y="144" text-anchor="middle">λ/2</text><text x="170" y="20" text-anchor="middle">metal wall to metal wall</text><text x="245" y="144" text-anchor="middle">gold: melted spots</text></g></svg>
<figcaption>Simplified to one direction. The strong places are half a wavelength apart.</figcaption>
</figure>

**The wavelength.** Neighbouring strong places are $\lambda/2$ apart:
$$\lambda=2\times6.1=12.2\ \text{cm}$$

**The speed.**
$$c=\nu\lambda=2.45\times10^9\times0.122$$
$$\boxed{c\approx2.99\times10^8\ \text{m s}^{-1}}$$

**How far to trust it.** Melted spots are blurred. If the distance is uncertain by half a centimetre in six, the answer is uncertain by about 8 %. Real ovens send waves in several directions, so the pattern is often untidy; measure several gaps and take the mean.

**What if?** Suppose you did the same with visible light of 600 nm. The bright places would be 300 nm apart, far too close for chocolate, or for the eye. Wave optics (Ch 10) is about the clever ways of making such small gaps visible.

</details>

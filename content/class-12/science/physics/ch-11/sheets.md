## Derivation sheet: Wavelength of an electron accelerated through V volts

*About 9 lines · 5 minutes · 2 or 3 marks.*

**To prove:** $\lambda=\dfrac{h}{\sqrt{2meV}}=\dfrac{1.227}{\sqrt V}$ nm.

1. An electron starts from rest and moves through a potential difference $V$. The work done on it becomes kinetic energy:
$$K=eV$$
2. Kinetic energy and momentum are related by $K=\dfrac{p^2}{2m}$, so
$$p=\sqrt{2mK}=\sqrt{2meV}$$
3. By the de Broglie relation
$$\lambda=\frac hp$$
$$\boxed{\lambda=\frac{h}{\sqrt{2meV}}}$$
4. Put in $h=6.63\times10^{-34}$ J s, $m=9.1\times10^{-31}$ kg, $e=1.6\times10^{-19}$ C. First the root:
$$\sqrt{2me}=5.4\times10^{-25}$$
5. Then
$$\lambda=\frac{6.63\times10^{-34}}{5.4\times10^{-25}\sqrt V}\ \text{m}$$
$$\boxed{\lambda\approx\frac{1.227}{\sqrt V}\ \text{nm}}$$
6. **Check:** $V=100$ V gives 0.123 nm, about the distance between atoms in a crystal.

**Where it stops working:** above about 10 kV the electron is fast enough for relativity to matter, and the true wavelength is a little shorter than this formula says.

**Marks examiners look for:** $K=eV$ · $p=\sqrt{2mK}$ · $\lambda=h/p$ · the final formula with its unit.

## Derivation sheet: Planck's constant from two colours

*About 8 lines · 5 minutes · 3 marks.*

**To prove:** if light of wavelengths $\lambda_1$ and $\lambda_2$ gives stopping potentials $V_1$ and $V_2$ on the **same** metal, then
$$h=\frac{e(V_1-V_2)}{c\left(\dfrac1{\lambda_1}-\dfrac1{\lambda_2}\right)}$$

1. Write Einstein's equation twice:
$$eV_1=\frac{hc}{\lambda_1}-\phi_0$$
$$eV_2=\frac{hc}{\lambda_2}-\phi_0$$
2. Subtract. The work function is the same, so it drops out:
$$e(V_1-V_2)=hc\left(\frac1{\lambda_1}-\frac1{\lambda_2}\right)$$
3. Make $h$ the subject:
$$\boxed{h=\frac{e(V_1-V_2)}{c\left(\dfrac1{\lambda_1}-\dfrac1{\lambda_2}\right)}}$$
4. Put $h$ back into either line of step 1 to get $\phi_0$.

This is the slope of the $V_0$–$\nu$ graph, found from two points. It needs no knowledge of the metal at all, and that is why it was such a strong test of the photon.

**Marks examiners look for:** the equation written for both colours · subtraction that removes $\phi_0$ · $1/\lambda_1-1/\lambda_2$, never $1/(\lambda_1-\lambda_2)$.

## Famous problem: How far away can you see a candle?

In 1942 Hecht, Shlaer and Pirenne sat in total darkness for over half an hour, then looked for flashes so faint that they saw them only about half the time. Such a flash sent only about **100 photons** to the eye. Most were lost on the way in; about ten were absorbed in the retina, each by a different rod. So a single rod can respond to a single photon.

Now use that number. On a perfectly dark, clear night, how far away could a candle be and still send enough photons into your eye?

**Try it on paper first.** A candle spreads its light in all directions. At distance $d$ metres the visible light falling on 1 m² is about
$$\frac{1}{683\,d^2}\ \text{W}$$
Your widest pupil is 7 mm across. Take 555 nm for the light, and let the eye add up photons for 0.1 s.

<details><summary>Our worked solution</summary>

**Energy of one photon**
$$E=\frac{hc}\lambda=\frac{6.63\times10^{-34}\times3\times10^8}{555\times10^{-9}}$$
$$E=3.6\times10^{-19}\ \text{J}$$

**Area of the pupil**
$$A=\pi(3.5\times10^{-3})^2=3.8\times10^{-5}\ \text{m}^2$$

**Try $d=10$ km**, so $d^2=10^8$ m². Power entering the eye:
$$P=\frac{3.8\times10^{-5}}{683\times10^8}=5.6\times10^{-16}\ \text{W}$$

**Photons**
$$N=\frac PE=\frac{5.6\times10^{-16}}{3.6\times10^{-19}}$$
$$N\approx1600\ \text{per second}$$
In 0.1 s that is about 160, a little above the 100 needed. Photons fall off as $1/d^2$, so 100 arrive in 0.1 s at
$$d\approx10\sqrt{\frac{160}{100}}$$
$$\boxed{d\approx12\ \text{km}}$$

**What happens in real life.** In 2015 two researchers in Texas compared a real candle flame with stars. At about 2.6 km it looks as bright as the faintest stars that most people can see. That is far less than 12 km. The laboratory limit was for a flash in total darkness, at the exact place where the observer was told to expect it. Outdoors the night sky itself sends photons, and the candle must stand out against them.

**What if?** Only a red traffic lamp is left on, sending the same power in light of 650 nm. Each photon has less energy, so **more** photons arrive. Yet you see it less far, because rods hardly respond to red. Counting photons is only half the story: each must also be able to do its job, exactly as at a metal surface.

</details>

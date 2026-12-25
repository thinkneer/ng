## Derivation sheet: Current and power in a pure inductor

*About 9 lines and one graph · 5 minutes · 3 marks.*

**To prove:** if $v=v_m\sin\omega t$ is applied to a pure inductor, then
$$i=i_m\sin\left(\omega t-\frac\pi2\right)$$
$$i_m=\frac{v_m}{\omega L},\quad P_\text{av}=0$$

<figure class="fig">
<svg viewBox="0 0 344 190" role="img" aria-label="Power drawn by a pure inductor over one cycle: two lobes below the axis and two equal lobes above it" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M30,92L33,98.8L36,105.5L39.1,111.9L42.1,118L45.1,123.7L48.1,128.8L51.1,133.3L54.2,137L57.2,140L60.2,142.2L63.2,143.6L66.2,144L69.3,143.6L72.3,142.2L75.3,140L78.3,137L81.4,133.3L84.4,128.8L87.4,123.7L90.4,118L93.4,111.9L96.5,105.5L99.5,98.8L102.5,92Z" class="uf" fill-opacity=".3" stroke="none"/><path d="M102.5,92L105.5,85.2L108.5,78.5L111.6,72.1L114.6,66L117.6,60.3L120.6,55.2L123.6,50.7L126.7,47L129.7,44L132.7,41.8L135.7,40.4L138.8,40L141.8,40.4L144.8,41.8L147.8,44L150.8,47L153.9,50.7L156.9,55.2L159.9,60.3L162.9,66L165.9,72.1L169,78.5L172,85.2L175,92Z" fill="#E0B400" fill-opacity=".5" stroke="none"/><path d="M175,92L178,98.8L181,105.5L184.1,111.9L187.1,118L190.1,123.7L193.1,128.8L196.1,133.3L199.2,137L202.2,140L205.2,142.2L208.2,143.6L211.2,144L214.3,143.6L217.3,142.2L220.3,140L223.3,137L226.4,133.3L229.4,128.8L232.4,123.7L235.4,118L238.4,111.9L241.5,105.5L244.5,98.8L247.5,92Z" class="uf" fill-opacity=".3" stroke="none"/><path d="M247.5,92L250.5,85.2L253.5,78.5L256.6,72.1L259.6,66L262.6,60.3L265.6,55.2L268.6,50.7L271.7,47L274.7,44L277.7,41.8L280.7,40.4L283.8,40L286.8,40.4L289.8,41.8L292.8,44L295.8,47L298.9,50.7L301.9,55.2L304.9,60.3L307.9,66L310.9,72.1L314,78.5L317,85.2L320,92Z" fill="#E0B400" fill-opacity=".5" stroke="none"/><path d="M30,92L328,92" stroke-width="1.6"/><path d="M336,92L328,95.4L328,88.6Z" fill="currentColor" stroke="none"/><path d="M30,24L30,160"/><path d="M30,92L32.4,97.4L34.8,102.8L37.2,108.1L39.7,113.2L42.1,118L44.5,122.6L46.9,126.8L49.3,130.6L51.8,134.1L54.2,137L56.6,139.5L59,141.5L61.4,142.9L63.8,143.7L66.2,144L68.7,143.7L71.1,142.9L73.5,141.5L75.9,139.5L78.3,137L80.8,134.1L83.2,130.6L85.6,126.8L88,122.6L90.4,118L92.8,113.2L95.2,108.1L97.7,102.8L100.1,97.4L102.5,92L104.9,86.6L107.3,81.2L109.8,75.9L112.2,70.8L114.6,66L117,61.4L119.4,57.2L121.8,53.4L124.2,49.9L126.7,47L129.1,44.5L131.5,42.5L133.9,41.1L136.3,40.3L138.8,40L141.2,40.3L143.6,41.1L146,42.5L148.4,44.5L150.8,47L153.2,49.9L155.7,53.4L158.1,57.2L160.5,61.4L162.9,66L165.3,70.8L167.8,75.9L170.2,81.2L172.6,86.6L175,92L177.4,97.4L179.8,102.8L182.2,108.1L184.7,113.2L187.1,118L189.5,122.6L191.9,126.8L194.3,130.6L196.8,134.1L199.2,137L201.6,139.5L204,141.5L206.4,142.9L208.8,143.7L211.2,144L213.7,143.7L216.1,142.9L218.5,141.5L220.9,139.5L223.3,137L225.8,134.1L228.2,130.6L230.6,126.8L233,122.6L235.4,118L237.8,113.2L240.2,108.1L242.7,102.8L245.1,97.4L247.5,92L249.9,86.6L252.3,81.2L254.8,75.9L257.2,70.8L259.6,66L262,61.4L264.4,57.2L266.8,53.4L269.2,49.9L271.7,47L274.1,44.5L276.5,42.5L278.9,41.1L281.3,40.3L283.8,40L286.2,40.3L288.6,41.1L291,42.5L293.4,44.5L295.8,47L298.2,49.9L300.7,53.4L303.1,57.2L305.5,61.4L307.9,66L310.3,70.8L312.8,75.9L315.2,81.2L317.6,86.6L320,92" stroke-width="2.4"/><path d="M30,92L33.2,89.6L36.4,87.3L39.7,84.9L42.9,82.6L46.1,80.4L49.3,78.2L52.6,76L55.8,74L59,72L62.2,70.1L65.4,68.4L68.7,66.7L71.9,65.2L75.1,63.8L78.3,62.6L81.6,61.4L84.8,60.5L88,59.7L91.2,59L94.4,58.5L97.7,58.2L100.9,58L104.1,58L107.3,58.2L110.6,58.5L113.8,59L117,59.7L120.2,60.5L123.4,61.4L126.7,62.6L129.9,63.8L133.1,65.2L136.3,66.7L139.6,68.4L142.8,70.1L146,72L149.2,74L152.4,76L155.7,78.2L158.9,80.4L162.1,82.6L165.3,84.9L168.6,87.3L171.8,89.6L175,92L178.2,94.4L181.4,96.7L184.7,99.1L187.9,101.4L191.1,103.6L194.3,105.8L197.6,108L200.8,110L204,112L207.2,113.9L210.4,115.6L213.7,117.3L216.9,118.8L220.1,120.2L223.3,121.4L226.6,122.6L229.8,123.5L233,124.3L236.2,125L239.4,125.5L242.7,125.8L245.9,126L249.1,126L252.3,125.8L255.6,125.5L258.8,125L262,124.3L265.2,123.5L268.4,122.6L271.7,121.4L274.9,120.2L278.1,118.8L281.3,117.3L284.6,115.6L287.8,113.9L291,112L294.2,110L297.4,108L300.7,105.8L303.9,103.6L307.1,101.4L310.3,99.1L313.6,96.7L316.8,94.4L320,92" class="u" stroke-width="1.5" stroke-dasharray="5 4"/><path d="M30,112L33.2,112L36.4,111.8L39.7,111.6L42.9,111.2L46.1,110.8L49.3,110.3L52.6,109.7L55.8,109L59,108.2L62.2,107.3L65.4,106.4L68.7,105.4L71.9,104.3L75.1,103.2L78.3,102L81.6,100.8L84.8,99.5L88,98.2L91.2,96.8L94.4,95.5L97.7,94.1L100.9,92.7L104.1,91.3L107.3,89.9L110.6,88.5L113.8,87.2L117,85.8L120.2,84.5L123.4,83.2L126.7,82L129.9,80.8L133.1,79.7L136.3,78.6L139.6,77.6L142.8,76.7L146,75.8L149.2,75L152.4,74.3L155.7,73.7L158.9,73.2L162.1,72.8L165.3,72.4L168.6,72.2L171.8,72L175,72L178.2,72L181.4,72.2L184.7,72.4L187.9,72.8L191.1,73.2L194.3,73.7L197.6,74.3L200.8,75L204,75.8L207.2,76.7L210.4,77.6L213.7,78.6L216.9,79.7L220.1,80.8L223.3,82L226.6,83.2L229.8,84.5L233,85.8L236.2,87.2L239.4,88.5L242.7,89.9L245.9,91.3L249.1,92.7L252.3,94.1L255.6,95.5L258.8,96.8L262,98.2L265.2,99.5L268.4,100.8L271.7,102L274.9,103.2L278.1,104.3L281.3,105.4L284.6,106.4L287.8,107.3L291,108.2L294.2,109L297.4,109.7L300.7,110.3L303.9,110.8L307.1,111.2L310.3,111.6L313.6,111.8L316.8,112L320,112" stroke="#E0B400" stroke-width="1.5" stroke-dasharray="5 4"/><g fill="currentColor" stroke="none"><text x="66.2" y="174" text-anchor="middle">gives back</text><text x="138.8" y="24" text-anchor="middle">takes</text><text x="211.2" y="174" text-anchor="middle">gives back</text><text x="283.8" y="24" text-anchor="middle">takes</text><text x="36" y="16" text-anchor="start">power</text><text x="338" y="108" text-anchor="end">t</text></g></svg>
<figcaption>Dashed: v (orange) and i (gold, a quarter cycle late). Solid: p = vi.</figcaption>
</figure>

1. There is no resistance, so the source voltage balances the back emf:
$$v=L\frac{di}{dt}$$
2. So
$$di=\frac{v_m}{L}\sin\omega t\,dt$$
3. Integrate. The constant is zero, because the current swings evenly about zero:
$$i=-\frac{v_m}{\omega L}\cos\omega t$$
4. Since $-\cos\omega t=\sin(\omega t-\pi/2)$,
$$\boxed{i=\frac{v_m}{\omega L}\sin\left(\omega t-\frac\pi2\right)}$$
5. Compare with $i_m=v_m/R$: the quantity $\omega L=X_L$ takes the place of resistance.
6. Power at an instant:
$$p=vi=-\frac{v_mi_m}{2}\sin2\omega t$$
7. The average of $\sin2\omega t$ over a cycle is zero, so $P_\text{av}=0$.

**Marks examiners look for:** $v=L\,di/dt$ · the integral and the reason the constant is zero · the change from $-\cos$ to $\sin$ with $-\pi/2$ · the words *current lags*.

## Derivation sheet: Average power is VI cos φ

*About 7 lines · 4 minutes · 2 or 3 marks.*

**To prove:** when $v=v_m\sin\omega t$ and $i=i_m\sin(\omega t-\phi)$, the average power over a cycle is
$$P=VI\cos\phi$$

1. Power at an instant:
$$p=v_mi_m\sin\omega t\,\sin(\omega t-\phi)$$
2. Use $2\sin A\sin B=\cos(A-B)-\cos(A+B)$:
$$p=\frac{v_mi_m}{2}\left[\cos\phi-\cos(2\omega t-\phi)\right]$$
3. The first term does not change with time. The second is as long positive as negative, so its average over a cycle is zero.
4. Therefore
$$P=\frac{v_mi_m}{2}\cos\phi=\frac{v_m}{\sqrt2}\cdot\frac{i_m}{\sqrt2}\cos\phi$$
$$\boxed{P=VI\cos\phi}$$
5. In a series circuit $V=IZ$ and $\cos\phi=R/Z$, so
$$P=I^2R$$
Only the resistance uses energy.

**Marks examiners look for:** the identity · the reason the second term vanishes · peak values turned into rms · $\cos\phi$ named the power factor.

## Famous problem: Run a 110 V lamp on 220 V without wasting a watt

A traveller has a lamp marked 110 V, 110 W and a room with a 220 V, 50 Hz socket. A resistor in series would work. A coil would work too, and it would cost less to run. How large a coil, and how can something drop 190 volts and stay cold?

**Try it on paper first:** find the lamp's current, draw the phasors of lamp and coil, and compare the power taken in the two cases.

<details><summary>Our worked solution</summary>

**The lamp** needs
$$I=\frac{110}{110}=1\ \text{A}$$

**With a resistor** the voltages are in phase and add as numbers. It must take $220-110=110$ V, so it is 110 Ω and burns
$$110\times1=110\ \text{W}$$
The room gets as much waste heat as lamp.

**With a coil** the two voltages are at right angles.

<figure class="fig">
<svg viewBox="0 0 300 190" role="img" aria-label="Lamp voltage along the current, choke voltage at right angles, supply voltage as the hypotenuse" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M60,164L132,164" class="u" stroke-width="3"/><path d="M140,164L132,167.4L132,160.6Z" class="uf" stroke="none"/><path d="M140,164L140,33" stroke="#E0B400" stroke-width="3"/><path d="M140,25L143.4,33L136.6,33Z" fill="#E0B400" stroke="none"/><path d="M60,164L136,31.9" stroke-width="2.6"/><path d="M140,25L138.9,33.6L133.1,30.3Z" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none"><text x="100" y="182" text-anchor="middle">lamp 110 V</text><text x="148" y="96" text-anchor="start">choke 190 V</text><text x="90" y="90" text-anchor="end">220 V</text><text x="76" y="158" text-anchor="start">60°</text></g></svg>
<figcaption>The coil's voltage stands at right angles to the lamp's.</figcaption>
</figure>

$$V_L=\sqrt{220^2-110^2}=190.5\ \text{V}$$
$$X_L=\frac{190.5}{1}=190.5\ \Omega$$
$$\boxed{L=\frac{190.5}{314}\approx0.61\ \text{H}}$$

**Power taken:** $\cos\phi=110/220=0.5$, so
$$P=220\times1\times0.5=110\ \text{W}$$
All of it goes to the lamp. The coil borrows energy for a quarter cycle and returns it in the next.

**What if?** Look at the triangle: 110 and 190 make 220 because they never peak together. A real coil has some resistance and does get a little warm. And the price of the trick is a power factor of 0.5: the cables carry 1 A where half an ampere, in phase, would bring the same power. A capacitor of the right size **in parallel** with the pair mends that.

Tube lights with the old heavy "choke" worked on exactly this idea.

</details>

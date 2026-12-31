# Ch 6 · System of Particles and Rotational Motion — sheets

## Derivation sheet: Only outside torques count

*Length: one page · 9 minutes*

**To prove:** for a system of particles $\dfrac{d\vec L}{dt}=\vec\tau_{\text{ext}}$, and so L is constant when the external torque is zero.

<figure class="fig">
<svg viewBox="0 0 340 150" role="img" aria-label="Two particles push each other along the line that joins them; both forces have the same arm from O and turn opposite ways" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M30,58L320,58" stroke-width="1" stroke-dasharray="5 4"/><circle cx="120" cy="58" r="11" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.6"/><circle cx="230" cy="58" r="11" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.6"/><path d="M133,58L156,58" stroke-width="2.6"/><path d="M164,58L156,61.6L156,54.4Z" stroke="none" fill="currentColor"/><path d="M217,58L194,58" stroke-width="2.6"/><path d="M186,58L194,54.4L194,61.6Z" stroke="none" fill="currentColor"/><circle cx="175" cy="126" r="4" fill="currentColor" stroke="none"/><path d="M175,126L175,60" stroke-width="4" stroke="#E0B400"/><text x="190" y="136" font-size="13.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">O</text><text x="142" y="44" font-size="13.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">F</text><text x="206" y="44" font-size="13.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−F</text><text x="262" y="104" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">same arm,</text><text x="262" y="120" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">opposite turn</text>
</svg>
<figcaption>Two particles of the system and their forces on each other.</figcaption>
</figure>

1. One particle: $\vec l=\vec r\times\vec p$. Product rule:

$$\frac{d\vec l}{dt}=\vec v\times m\vec v+\vec r\times\frac{d\vec p}{dt}$$

2. The first term is zero (parallel vectors). In the second dp/dt = F:

$$\frac{d\vec l}{dt}=\vec r\times\vec F=\vec\tau$$

3. Add up all particles, with $\vec L=\sum\vec l_i$:

$$\frac{d\vec L}{dt}=\vec\tau_{\text{ext}}+\vec\tau_{\text{int}}$$

4. Take any two particles 1 and 2. By the third law $\vec F_{21}=-\vec F_{12}$. Their torques add to

$$(\vec r_1-\vec r_2)\times\vec F_{12}$$

5. Both forces act along the joining line, so $\vec F_{12}$ is parallel to $\vec r_1-\vec r_2$, and the product is zero. All pairs cancel:

$$\boxed{\frac{d\vec L}{dt}=\vec\tau_{\text{ext}}}$$

6. If $\vec\tau_{\text{ext}}=0$, then $\vec L$ = constant.

**Marks examiners look for:** v × mv = 0 with its reason · external and internal torque split · “along the joining line” · the word external in the result.

**Test it:** a skater pulls in the arms. Strong forces, but all internal: L stays.

## Derivation sheet: Energy and law of a turning body

*Length: one page · 8 minutes*

**To prove:** $K=\tfrac12I\omega^2$ and $\tau=I\alpha$ for a rigid body on a fixed axis.

<figure class="fig">
<svg viewBox="0 0 340 170" role="img" aria-label="Two rods with the same two masses: near the axis easy to turn, far from it hard" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M4,90L156,90" stroke-width="3"/><circle cx="56" cy="90" r="12" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.7"/><circle cx="104" cy="90" r="12" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.7"/><path d="M80,90L92,90" stroke-width="4" stroke="#E0B400"/><circle cx="80" cy="90" r="4" fill="currentColor" stroke="none"/><path d="M105,46.7L97.1,43L88.7,40.8L80,40L71.3,40.8L62.9,43L55,46.7" stroke-width="1.8"/><path d="M49.6,49.2L53.3,43.1L56.7,50.3Z" stroke="none" fill="currentColor"/><path d="M174,90L326,90" stroke-width="3"/><circle cx="178" cy="90" r="12" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.7"/><circle cx="322" cy="90" r="12" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.7"/><path d="M250,90L310,90" stroke-width="4" stroke="#E0B400"/><circle cx="250" cy="90" r="4" fill="currentColor" stroke="none"/><path d="M275,46.7L267.1,43L258.7,40.8L250,40L241.3,40.8L232.9,43L225,46.7" stroke-width="1.8"/><path d="M219.6,49.2L223.3,43.1L226.7,50.3Z" stroke="none" fill="currentColor"/><text x="80" y="132" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">near: easy</text><text x="250" y="132" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">far: hard</text><text x="170" y="160" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">three times as far, nine times the inertia</text>
</svg>
<figcaption>The farther out, the more energy at the same ω.</figcaption>
</figure>

1. All particles share ω. One at the distance rᵢ has $v_i=\omega r_i$ and

$$K_i=\tfrac12m_ir_i^2\omega^2$$

2. Sum, with $I=\sum m_ir_i^2$:

$$\boxed{K=\tfrac12I\omega^2}$$

3. A force with torque τ turns the body by dθ. Its point moves r dθ along the circle, so

$$dW=\tau\,d\theta\;\Rightarrow\;P=\tau\omega$$

4. A rigid body stores no other energy, so the power is the rate of change of K:

$$\tau\omega=I\omega\frac{d\omega}{dt}$$

$$\boxed{\tau=I\alpha}$$

**Marks examiners look for:** “same ω for all” · I as a sum, defined · I constant when you differentiate · the two rates put equal.

**Test it:** wheel with I = 0.45 kg m², pull 18 N at 0.30 m, 2.5 m of cord: work 45 J, and ½Iω² = 45 J.

## Famous problem: How far can a stack lean out?

Four equal books lie on a table. You push them out over the edge, each a little farther than the one below. No glue. Can the top book lie **completely** beyond the edge?

<figure class="fig">
<svg viewBox="0 0 340 190" role="img" aria-label="Four books stacked on a table edge, each pushed out as far as possible; the top one lies wholly beyond the edge" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="10" y="150" width="140" height="14" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.5"/><rect x="45" y="128" width="120" height="20" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.25"/><rect x="65" y="106" width="120" height="20" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.35"/><rect x="95" y="84" width="120" height="20" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.45"/><rect x="155" y="62" width="120" height="20" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.55"/><path d="M150,40L150,176" stroke-width="1.2" stroke-dasharray="5 3"/><path d="M150,178L275,178" stroke-width="4" stroke="#E0B400"/><text x="212.5" y="172" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">1.04 L</text><text x="215" y="76" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">1</text><text x="70" y="180" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">table</text>
</svg>
<figcaption>Gold: how far the top book reaches beyond the edge.</figcaption>
</figure>

*Try it on paper first: start at the top. How far may the top book stick out over the one below?*

<details><summary>Our worked solution</summary>

Every time the same rule: the centre of mass of **all books above** must lie over the edge that carries them. Length of a book: L.

**Book 1** over book 2: half its length, L/2.

**Books 1 and 2** over book 3. Measure from the edge of book 2, where C of book 1 lies. C of book 2 is L/2 farther in. Together:

$$\frac{1\times0+1\times\frac L2}{2}=\frac L4$$

So the pair may stick out another L/4.

**Three books** over book 4: two have C at the edge, one L/2 in:

$$\frac{2\times0+1\times\frac L2}{3}=\frac L6$$

**Four books** over the table: L/8.

$$\frac L2+\frac L4+\frac L6+\frac L8=\frac{25}{24}L$$

$$\boxed{1.04\,L}$$

**Yes!** The top book lies just beyond the edge.

**And with more books?** The next steps are L/10, L/12 … They shrink, but their sum grows without any limit. With enough books you could reach across a street: a million books would lean out about 7 book lengths.

**The thought to keep:** ask for the centre of mass of everything **above** the edge, from the top downwards.

</details>

## Famous problem: Two balls that look the same

Two balls have the same mass, the same radius and the same paint. One is solid, one is a hollow shell. You may not cut them. How do you find the hollow one?

<figure class="fig">
<svg viewBox="0 0 340 170" role="img" aria-label="Two balls that look alike on vertical wires, one solid, one hollow, each turned by a cord" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M90,10L90,150" stroke-width="1.2" stroke-dasharray="6 3"/><circle cx="90" cy="80" r="42" stroke-width="1.4" class="uf" fill="currentColor" fill-opacity="0.45"/><path d="M132,80L132,124" stroke-width="2.4"/><path d="M132,132L128.4,124L135.6,124Z" stroke="none" fill="currentColor"/><path d="M250,10L250,150" stroke-width="1.2" stroke-dasharray="6 3"/><circle cx="250" cy="80" r="42" stroke-width="4"/><path d="M292,80L292,124" stroke-width="2.4"/><path d="M292,132L288.4,124L295.6,124Z" stroke="none" fill="currentColor"/><text x="90" y="166" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">solid: 2MR²/5</text><text x="250" y="166" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">hollow: 2MR²/3</text>
</svg>
<figcaption>Same mass, same radius, same pull.</figcaption>
</figure>

*Try it on paper first: which quantity differs though mass and size do not?*

<details><summary>Our worked solution</summary>

Weighing does not help, floating them does not help: same mass, same volume. But the mass sits at different **distances** from the axis. So turn them.

A cord round each ball, the same pull F, unwound by the same length s.

**Solid:** I = 2MR²/5. **Thin shell:** I = 2MR²/3 (all mass far out).

From τ = FR = Iα, and s/R = ½αt²:

$$t^2=\frac{2sI}{FR^2}$$

So the time goes with √I:

$$\frac{t_{\text{hollow}}}{t_{\text{solid}}}=\sqrt{\frac{2/3}{2/5}}=\sqrt{\frac53}$$

$$\boxed{\approx1.29}$$

**The hollow ball needs 29 % more time.** The work Fs is the same for both, so they end with the **same** kinetic energy, but the hollow one turns more slowly.

**In the kitchen:** spin a raw and a boiled egg. The boiled one turns as one body. In the raw one the inside stays behind. Stop both for a moment and let go: the raw egg starts to turn again, because its inside never stopped.

**The thought to keep:** M tells how much, I tells how far out.

</details>

## Famous problem: Faster than free fall

A stick is hinged at one end and held level. A coin lies on the free end. You let go. Does the coin stay on the stick?

<figure class="fig">
<svg viewBox="0 0 340 180" role="img" aria-label="A stick hinged at one end is let go from the level position with a coin on its free end; the stick end falls away from under the coin" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<circle cx="40" cy="50" r="5" fill="currentColor" stroke="none"/><rect x="40" y="46" width="250" height="8" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.35"/><path d="M40,50L268.4,151.7" stroke-width="6" class="u"/><path d="M165,54L165,80" stroke-width="2.4"/><path d="M165,88L161.4,80L168.6,80Z" stroke="none" fill="currentColor"/><text x="180" y="72" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">Mg</text><ellipse cx="280" cy="40" rx="10" ry="3.5" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.8"/><ellipse cx="280" cy="92" rx="10" ry="3.5" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.8"/><path d="M280,46L280,86" stroke-width="1.2" stroke-dasharray="2 4"/><text x="294" y="96" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">coin: g</text><text x="240" y="170" font-size="11.5" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">free end: 1.5 g</text><text x="40" y="34" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">hinge</text>
</svg>
<figcaption>The coin falls with g. The end of the stick does better.</figcaption>
</figure>

*Try it on paper first: find the acceleration of the free end. The moment of inertia of a stick about its end is needed. Can you get it from ML²/12 without any new formula?*

<details><summary>Our worked solution</summary>

**I about the end.** Think of a stick twice as long, 2L, with twice the mass, 2M, turning about its **middle**:

$$I=\frac{(2M)(2L)^2}{12}=\frac{2ML^2}{3}$$

It consists of two of our sticks, each turning about its end. So one has

$$I=\frac{ML^2}{3}$$

**Torque.** The weight acts at the middle, arm L/2:

$$Mg\frac L2=\frac{ML^2}{3}\alpha\;\Rightarrow\;\alpha=\frac{3g}{2L}$$

**The free end** has a = αL:

$$\boxed{a=1.5\,g}$$

The coin can fall only with g. **The stick runs away from under it.**

At the distance x from the hinge the stick starts with 1.5 g x/L. This is g at **x = ⅔L**. Coins nearer to the hinge stay on, those farther out are left behind.

**Does the stick break the law of falling?** No. Its centre falls with only 0.75 g: the hinge holds back a quarter of the weight. The end is fast because it is far out.

**The thought to keep:** one body, one α, but a = αr.

</details>

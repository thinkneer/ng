# Ch 4 · Laws of Motion — sheets

## Derivation sheet: Momentum is conserved

*Length: half a page · 6 minutes*

**To prove:** when two bodies collide and no external force acts, $\vec p_A+\vec p_B$ is the same before and after.

<figure class="fig">
<svg viewBox="0 0 340 170" role="img" aria-label="Before the hit A moves faster than B; during the hit equal and opposite forces; afterwards B is faster; the total momentum stays" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<text x="8" y="32" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">before</text><path d="M74,44L332,44" stroke-width="1.2"/><circle cx="120" cy="34" r="10" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M132,34L172.6,34" stroke-width="2.4"/><path d="M178,34L169,38L169,29.9Z" stroke="none" fill="currentColor"/><circle cx="220" cy="34" r="10" stroke-width="1.2"/><path d="M232,34L246.6,34" stroke-width="2.4"/><path d="M252,34L243,38L243,29.9Z" stroke="none" fill="currentColor"/><text x="8" y="84" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">touching</text><path d="M74,96L332,96" stroke-width="1.2"/><circle cx="190" cy="86" r="10" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><circle cx="210" cy="86" r="10" stroke-width="1.2"/><path d="M178,86L141.4,86" stroke-width="2.4" class="u"/><path d="M136,86L145,82L145,90Z" stroke="none" class="uf" fill="currentColor"/><path d="M222,86L258.6,86" stroke-width="2.4" class="u"/><path d="M264,86L255,90L255,82Z" stroke="none" class="uf" fill="currentColor"/><text x="120" y="80" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−F</text><text x="280" y="80" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+F</text><text x="8" y="136" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">after</text><path d="M74,148L332,148" stroke-width="1.2"/><circle cx="180" cy="138" r="10" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M192,138L206.6,138" stroke-width="2.4"/><path d="M212,138L203,142.1L203,133.9Z" stroke="none" fill="currentColor"/><circle cx="260" cy="138" r="10" stroke-width="1.2"/><path d="M272,138L312.6,138" stroke-width="2.4"/><path d="M318,138L309,142.1L309,133.9Z" stroke="none" fill="currentColor"/><text x="170" y="166" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">what A loses, B gains</text>
</svg>
<figcaption>Equal and opposite forces, for the same time.</figcaption>
</figure>

1. While they touch, for the time Δt, B pushes A with $\vec F_{AB}$ and A pushes B with $\vec F_{BA}$.
2. Second law for A: $\vec F_{AB}\,\Delta t=\vec p_A{}'-\vec p_A$
3. Second law for B: $\vec F_{BA}\,\Delta t=\vec p_B{}'-\vec p_B$
4. Third law: $\vec F_{AB}=-\vec F_{BA}$. The time is the same for both, so

$$\vec p_A{}'-\vec p_A=-(\vec p_B{}'-\vec p_B)$$

5. Bring what comes after to one side:

$$\boxed{\vec p_A{}'+\vec p_B{}'=\vec p_A+\vec p_B}$$

**Marks examiners look for:** the *same* Δt · the third law named · “isolated system” or “no external force” in the last line.

**Test it:** 2 kg at 6 m s⁻¹ hits 4 kg at 1 m s⁻¹. Total: 16 kg m s⁻¹. If the first goes on at 1 m s⁻¹, the second must have (16 − 2) ÷ 4 = 3.5 m s⁻¹.

## Derivation sheet: The car on a banked road

*Length: one page · 10 minutes*

**To prove:** $v_{\max}=\sqrt{Rg\,\dfrac{\mu_s+\tan\theta}{1-\mu_s\tan\theta}}$, and $v_0=\sqrt{Rg\tan\theta}$ without friction.

<figure class="fig">
<svg viewBox="0 0 340 200" role="img" aria-label="A fast car on a banked road: friction points down the slope and helps the normal force" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,184L300,184L300,70.9Z" stroke-width="1.6" class="uf" fill="currentColor" fill-opacity="0.08"/><g transform="rotate(-22 182.4 118.4)"><path d="M154.4,112.1L154.4,95.3L162.2,76.4L202.6,76.4L210.4,95.3L210.4,112.1Z" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.35"/><rect x="156.6" y="110.8" width="10.1" height="7.6" rx="1" stroke-width="1.2" fill="currentColor" fill-opacity="1"/><rect x="198.1" y="110.8" width="10.1" height="7.6" rx="1" stroke-width="1.2" fill="currentColor" fill-opacity="1"/></g><path d="M174.2,98L145.5,27" stroke-width="2.4" class="u"/><path d="M143.4,22L150.6,28.8L143.1,31.8Z" stroke="none" class="uf" fill="currentColor"/><path d="M174.2,98L174.2,168.6" stroke-width="2.4"/><path d="M174.2,174L170.1,165L178.2,165Z" stroke="none" fill="currentColor"/><path d="M154.9,125.2L111.7,142.6" stroke-width="2.4"/><path d="M106.7,144.6L113.6,137.5L116.6,145Z" stroke="none" fill="currentColor"/><circle cx="174.2" cy="98" r="3" fill="currentColor" stroke="none"/><path d="M64,184A44,44 0 0 0 60.8,167.5" stroke-width="1.2"/><text x="76" y="177" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">θ</text><text x="133.4" y="26" font-size="14" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">N</text><text x="186.2" y="162.2" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">mg</text><text x="104" y="130" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">f</text><path d="M56,40L26.2,40" stroke-width="1.6"/><path d="M22,40L29,36.9L29,43.1Z" stroke="none" fill="currentColor"/><text x="16" y="28" font-size="11.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">to the centre</text>
</svg>
<figcaption>At the largest speed the car is about to slide up, so f points down the slope.</figcaption>
</figure>

1. Three forces act on the car: weight mg, normal force N, friction f.
2. The car stays at one height, so up and down balance:

$$N\cos\theta=mg+f\sin\theta$$

3. The net force to the centre turns the car:

$$N\sin\theta+f\cos\theta=\frac{mv^2}{R}$$

4. At the limit f = μₛN. From step 2:

$$N(\cos\theta-\mu_s\sin\theta)=mg$$

5. From step 3:

$$N(\sin\theta+\mu_s\cos\theta)=\frac{mv_{\max}^2}{R}$$

6. Divide step 5 by step 4. N and m drop out:

$$\frac{v_{\max}^2}{Rg}=\frac{\sin\theta+\mu_s\cos\theta}{\cos\theta-\mu_s\sin\theta}$$

7. Divide top and bottom by cos θ:

$$\boxed{v_{\max}=\sqrt{Rg\,\frac{\mu_s+\tan\theta}{1-\mu_s\tan\theta}}}$$

8. Put μₛ = 0:

$$\boxed{v_0=\sqrt{Rg\tan\theta}}$$

**Marks examiners look for:** the direction of f · one equation for each axis · level and upright axes, not along the slope, because the acceleration is **level** · the special case.

**Test it:** R = 50 m, tan θ = 0.2, μₛ = 0.8, g = 10. v₀ = 10 m s⁻¹ and the limit is 24.4 m s⁻¹.

## Famous problem: The stuck car and the rope

Your car is stuck in the mud. You are alone, with a long strong rope and a tree 20 m ahead. Pulling with 300 N does nothing. How can you pull with more than **five times** as much?

<figure class="fig">
<svg viewBox="0 0 340 150" role="img" aria-label="A rope tied between a tree and a stuck car, pushed sideways in the middle" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="296" y="56" width="36" height="44" rx="4" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.2"/><text x="314" y="82" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">car</text><circle cx="24" cy="76" r="12" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><text x="24" y="50" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">tree</text><path d="M36,76L168,100" stroke-width="1.8"/><path d="M168,100L296,76" stroke-width="1.8"/><path d="M36,76L296,76" stroke-width="0.8" stroke-dasharray="3 4"/><path d="M168,30L168,88.6" stroke-width="2.4"/><path d="M168,94L163.9,85L172.1,85Z" stroke="none" fill="currentColor"/><text x="180" y="46" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">300 N</text><path d="M86,76Q88,81 85,85" stroke-width="1.2"/><text x="102" y="71" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">5°</text><path d="M168,100L115.3,90.5" stroke-width="2.4" class="u"/><path d="M110,89.5L119.6,87.1L118.1,95.1Z" stroke="none" class="uf" fill="currentColor"/><path d="M168,100L220.7,90.2" stroke-width="2.4" class="u"/><path d="M226,89.2L217.9,94.8L216.4,86.9Z" stroke="none" class="uf" fill="currentColor"/><text x="120" y="112" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">T</text><text x="216" y="112" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">T</text><text x="168" y="140" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">seen from above</text>
</svg>
<figcaption>Tie the rope tightly between car and tree, and push in the middle.</figcaption>
</figure>

*Try it on paper first: draw the free-body diagram of the middle of the rope when it is pushed out by 5°.*

<details><summary>Our worked solution</summary>

**The middle point** is at rest under three forces: your push of 300 N and two pulls T.

**Along your push:** 2T sin 5° = 300

$$T=\frac{300}{2\times0.0872}=1720\ \text{N}$$

The rope pulls the car with almost six times your force.

**Where is the catch?** The car moves only a little, the angle grows, and T falls. You tie the rope tight again and repeat. You win force and lose distance.

**The same sum** makes a washing line snap, and lets a small sideways push bring down a tightly guyed pole. A rope that is meant to carry a load needs some sag.

**The thought to keep:** a nearly straight string turns a small sideways force into a very large pull.

</details>

## Famous problem: The monkey and the bananas

A light rope runs over a smooth pulley. On one end hangs a bunch of bananas, on the other a monkey, exactly as heavy. Both are at rest. The hungry monkey starts to climb. What do the bananas do?

<figure class="fig">
<svg viewBox="0 0 340 190" role="img" aria-label="A monkey and a bunch of bananas of equal weight on the two ends of a rope over a pulley" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M120,18L220,18" stroke-width="1.6"/><path d="M122,18L128,12M134,18L140,12M146,18L152,12M158,18L164,12M170,18L176,12M182,18L188,12M194,18L200,12M206,18L212,12" stroke-width="0.7"/><path d="M170,18L170,42" stroke-width="1.2"/><circle cx="170" cy="58" r="18" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.15"/><circle cx="170" cy="58" r="2.5" fill="currentColor" stroke="none"/><path d="M152,58L152,176" stroke-width="1.6"/><path d="M188,58L188,124" stroke-width="1.6"/><circle cx="140" cy="104" r="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M142,112L140,138" stroke-width="2"/><path d="M142,118L152,104" stroke-width="2"/><path d="M142,120L152,124" stroke-width="2"/><path d="M140,138L152,146" stroke-width="2"/><path d="M140,138L134,154" stroke-width="2"/><path d="M138,138Q120,146 124,130" stroke-width="1.4"/><path d="M188,124q-14,8 -10,28M188,124q0,12 -2,30M188,124q12,8 10,28" stroke-width="5" class="u"/><text x="96" y="112" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">10 kg</text><text x="230" y="146" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">10 kg</text>
</svg>
<figcaption>Equal weights, one rope.</figcaption>
</figure>

*Try it on paper first: draw one free-body diagram for each. What do they have in common?*

<details><summary>Our worked solution</summary>

Both have the same weight mg downwards, and the **same tension** T upwards. So for both

$$T-mg=ma$$

Same m, same T: **the same acceleration**. Whatever the monkey does, the bananas do too.

If the monkey accelerates upwards at 1 m s⁻², T = 10 × 11 = 110 N, and the bananas rise at 1 m s⁻². If it lets itself slide, they sink together. If it lets go, both fall freely.

It climbs for ever and always sees the bananas at eye level.

**The thought to keep:** never guess who moves. Write the forces on each body; equal forces on equal masses give equal motions.

</details>

## Famous problem: The drone in the box

A closed box of 3 kg stands on a scale. On its floor sits a drone of 2 kg, and the scale shows 50 N. Now the drone takes off and **hovers** in the middle, touching nothing. What does the scale show?

<figure class="fig">
<svg viewBox="0 0 340 170" role="img" aria-label="A drone hovering inside a closed box on a scale: air is pushed down on the floor" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="90" y="20" width="160" height="112" rx="4" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.05"/><rect x="80" y="132" width="180" height="10" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.7"/><rect x="150" y="142" width="40" height="18" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.2"/><rect x="152" y="58" width="36" height="12" rx="3" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.5"/><path d="M140,52L162,52" stroke-width="2"/><path d="M178,52L200,52" stroke-width="2"/><path d="M151,52L156,58" stroke-width="1.2"/><path d="M189,52L184,58" stroke-width="1.2"/><path d="M151,76L151,111.8" stroke-width="1.6"/><path d="M151,116L147.8,109L154.2,109Z" stroke="none" fill="currentColor"/><path d="M170,80L170,111.8" stroke-width="1.6"/><path d="M170,116L166.8,109L173.2,109Z" stroke="none" fill="currentColor"/><path d="M189,76L189,111.8" stroke-width="1.6"/><path d="M189,116L185.8,109L192.2,109Z" stroke="none" fill="currentColor"/><text x="224" y="96" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">air</text><text x="170" y="156" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">?</text><text x="300" y="140" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">scale</text><text x="120" y="42" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">2 kg</text>
</svg>
<figcaption>Nothing touches the drone. Or does it?</figcaption>
</figure>

*Try it on paper first: which force holds up the drone, on it by what? What is its partner?*

<details><summary>Our worked solution</summary>

The drone is at rest in the air, so something pushes it up with 20 N: the **air**. By the third law the drone pushes the air down with 20 N.

The air in the box does not move away as a whole, so the floor must push it up with 20 N more than before. The air pushes the floor down with 20 N more.

$$\text{box }30+\text{air }20=50\ \text{N}$$

**The scale still shows 50 N.**

**Quick way:** take box, air and drone as one body. Its parts have no lasting acceleration, so the net external force is zero: the scale carries all the weight, 50 N.

**While it takes off** the drone accelerates upwards, and the scale shows **more** for a moment. If its motors stop and it falls, the scale shows less, until it hits the floor.

**An open cage** is different: part of the downward wind passes through the bars and pushes the table beside the scale.

**The thought to keep:** a force that seems to have vanished has only changed hands.

</details>

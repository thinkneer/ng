## Derivation sheet: The three equations of motion from one graph

*About 12 lines and one figure · 8 minutes · the classic 5-mark derivation.*

**To prove:** for an object moving in a straight line with constant acceleration $a$, from velocity $u$ at $t=0$ to $v$ at time $t$, covering displacement $s$:
$$v=u+at$$
$$s=ut+\tfrac12at^2$$
$$v^2=u^2+2as$$

<figure class="fig">
<svg viewBox="0 0 320 210" role="img" aria-label="Velocity-time graph: straight line from A at height u to B at height v at time t; C is below B at height u; D is on the time axis below B; O is the origin" fill="none" stroke="currentColor" stroke-width="1.5">
<path d="M40,180 V16 M40,180 H290"/>
<path d="M40,140 L240,40" class="u" stroke-width="2"/>
<path d="M40,140 H240 M240,40 V180" stroke-dasharray="4 3"/>
<path d="M40,40 H240" stroke-dasharray="2 4"/>
<g fill="currentColor" stroke="none" font-size="11">
<text x="44" y="14">velocity</text><text x="262" y="198">time</text>
<text x="26" y="196">O</text><text x="26" y="144">A</text><text x="246" y="36">B</text>
<text x="246" y="152">C</text><text x="236" y="196">D</text>
<text x="8" y="124">u</text><text x="8" y="44">v</text><text x="140" y="196">t</text>
</g>
</svg>
<figcaption>OA = u, BD = v, OD = AC = t, BC = v − u. The slope of AB is a; the area OABD is the displacement s.</figcaption>
</figure>

1. **Slope gives acceleration.** $a=\dfrac{BC}{AC}=\dfrac{v-u}{t}$, so
$$\boxed{v=u+at}$$
2. **Area gives displacement.** $s$ = area OABD = rectangle OACD + triangle ABC.
3. Rectangle $=OA\times OD=ut$; triangle $=\tfrac12\times AC\times BC=\tfrac12t(v-u)$.
4. From step 1, $v-u=at$. So $s=ut+\tfrac12t\times at$:
$$\boxed{s=ut+\tfrac12at^2}$$
5. **Area as a trapezium.** OABD has parallel sides $u$ and $v$ and width $t$:
$$s=\tfrac12(u+v)t$$
6. From step 1, $t=\dfrac{v-u}{a}$. Substitute:
$$s=\dfrac{(v+u)(v-u)}{2a}$$
$$s=\dfrac{v^2-u^2}{2a}$$
$$\boxed{v^2=u^2+2as}$$

**Marks examiners look for:** a labelled graph with u, v and t marked · "slope = acceleration" and "area = displacement" stated in words · each area written before substituting · the condition *constant acceleration* · all three boxed results.

## Famous problem: The fly between two cyclists

Two cyclists start 20 km apart on a straight road and ride towards each other, each at a steady 10 km h⁻¹. At the same moment a fly leaves the front wheel of one cyclist and flies at 15 km h⁻¹ to the other, turns at once, flies back, and keeps doing this until the two wheels meet. How far does the fly fly in total?

*Try it on paper first: do you really need to add up every trip of the fly?*

<details><summary>Our worked solution</summary>

**Given:** gap 20 km; each cyclist 10 km h⁻¹; fly 15 km h⁻¹.<br>**To find:** total distance flown by the fly.

**The trick: find the time, not the trips.** The cyclists close the gap at
$$10+10=20\ \text{km h}^{-1}$$
so they meet after
$$t=\dfrac{20}{20}=1\ \text{h}$$

**The fly flies the whole hour at 15 km h⁻¹:**
$$d=15\times1$$
$$\boxed{d=15\ \text{km}}$$

**Why it is famous:** adding up the fly's trips gives an endless list of shorter and shorter distances whose sum is also 15 km. A story told about the mathematician John von Neumann says he gave the answer at once; asked whether he knew the trick, he said he had simply added the series. For the rest of us, choosing what to calculate (time first) is the trick, the same thinking as the travellers' problems in the *Ganitakaumudi*.

**Sense check:** the fly's displacement is far smaller than 15 km, since it ends where the wheels meet, 10 km from its start. Distance and displacement again.

</details>

## Famous problem: Is the two-second rule enough?

Driving schools teach: let the car ahead pass a pole, then count "one thousand one, one thousand two". If you reach the pole before you finish, you are too close. Does a two-second gap really keep you safe at 72 km h⁻¹?

*Take: your reaction time 0.8 s; your brakes and the other car's both give 5 m s⁻². Try it on paper first: if both cars brake equally hard, what is the only extra distance you travel?*

<details><summary>Our worked solution</summary>

**Given:** $u=72\ \text{km h}^{-1}=20\ \text{m s}^{-1}$; $t_r=0.8$ s; $b=5\ \text{m s}^{-2}$ for both cars.<br>**To find:** whether a 2 s gap is enough.

**The gap:**
$$20\times2=40\ \text{m}$$

**Case 1: the car ahead brakes hard.** Both cars brake over the same distance, $\dfrac{u^2}{2b}=40$ m. You lose only your reaction distance:
$$20\times0.8=16\ \text{m}$$
16 m is less than 40 m, so you stop with 24 m to spare.

**Case 2: the car ahead hits something and stops almost at once.** Now you need your whole stopping distance:
$$16+\dfrac{20^2}{2\times5}=16+40=56\ \text{m}$$
56 m is more than 40 m: the two-second gap is **not** enough.

$$\boxed{\text{Enough if it brakes; not enough if it crashes}}$$

**What this teaches:** the gap in seconds grows with speed automatically (40 m at 72 km h⁻¹, 60 m at 108 km h⁻¹), which is why the rule is given in seconds and not metres. On wet roads, at night or when tired, make it three or four seconds.

</details>

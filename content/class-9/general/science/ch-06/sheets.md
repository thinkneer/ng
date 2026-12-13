## Derivation sheet: Joined objects move as one

*About 12 lines and one figure · 7 minutes · a 5-mark question on systems.*

**To prove:** (1) two objects of masses $m_1$ and $m_2$, joined by a light string on a smooth floor and pulled by a force $F$, have acceleration $a=\dfrac{F}{m_1+m_2}$, and the string's tension is $T=m_2a$; (2) if $F$ alone gives the objects accelerations $a_1$ and $a_2$, then together
$$\dfrac{1}{a}=\dfrac{1}{a_1}+\dfrac{1}{a_2}$$

<figure class="fig">
<svg viewBox="0 0 320 130" role="img" aria-label="Two boxes joined by a string; F pulls the front box to the right; T pulls the back box right and the front box left; a dashed outline marks the system" fill="none" stroke="currentColor" stroke-width="1.5">
<path d="M10,96 H310"/>
<rect x="30" y="56" width="70" height="40"/>
<rect x="160" y="56" width="70" height="40"/>
<path d="M100,76 H160"/>
<path d="M102,66 H126 M120,62 L126,66 L120,70" class="u"/>
<path d="M158,66 H134 M140,62 L134,66 L140,70" class="u"/>
<path d="M230,76 H296 M288,71 L296,76 L288,81" stroke="#E0B400" stroke-width="2.5"/>
<rect x="22" y="40" width="216" height="64" stroke-dasharray="5 4"/>
<g fill="currentColor" stroke="none" font-size="11">
<text x="56" y="80">m₂</text><text x="186" y="80">m₁</text>
<text x="124" y="54">T</text><text x="292" y="66">F</text>
<text x="40" y="122">system: m₁ + m₂</text>
</g>
</svg>
<figcaption>F is the only horizontal external force; the two tension forces are inside the system.</figcaption>
</figure>

1. **Choose the system:** both boxes and the string. The string pulls Box 2 forwards with $T$ and Box 1 backwards with $T$ (third law); these are internal and cancel.
2. **External horizontal force:** only $F$. Weights and the floor's normal forces balance.
3. **Second law for the system:**
$$a=\dfrac{F}{m_1+m_2}$$
4. **Second law for Box 2 alone:** the only horizontal force on it is $T$:
$$\boxed{T=m_2a=\dfrac{m_2F}{m_1+m_2}}$$
5. **Masses from the single runs:** $m_1=\dfrac{F}{a_1}$ and $m_2=\dfrac{F}{a_2}$.
6. **Together:**
$$\dfrac{1}{a}=\dfrac{m_1+m_2}{F}$$
$$\boxed{\dfrac{1}{a}=\dfrac{1}{a_1}+\dfrac{1}{a_2}}$$
7. **Check:** two equal boxes ($a_1=a_2$) give $a=\tfrac12a_1$: double the mass, half the acceleration.

**Marks examiners look for:** the system named and tension called internal · "only external forces" stated · $F=ma$ written for the system and for one box · masses written as $F/a$ · the boxed results · a sense check.

## Famous problem: The horse and the cart

A horse pulls a cart. By Newton's third law the cart pulls the horse backwards with exactly the same force. So the two pulls cancel and nothing should ever move. Yet carts move every day. Where is the mistake?

*Try it on paper first: list the forces on the cart only, then the forces on the horse only.*

<details><summary>Our worked solution</summary>

**The mistake:** the two pulls act on **different objects** (one on the cart, one on the horse), so they cannot cancel. To find how an object moves, add only the forces **on that object**.

**Numbers (our own):** horse 500 kg, cart 300 kg. The ground pushes the horse's hooves forwards with 1200 N (friction: the hooves push the ground back). Friction on the cart's wheels is 200 N.<br>**To find:** the acceleration and the pull in the harness.

**Whole system (horse + cart):** the harness pull is internal.
$$a=\dfrac{1200-200}{800}=1.25\ \text{m s}^{-2}$$

**Cart alone:** harness pull $T$ forwards, friction 200 N back.
$$T-200=300\times1.25$$
$$\boxed{T=575\ \text{N}}$$

**Horse alone (check):** ground 1200 N forwards, cart 575 N back.
$$1200-575=625=500\times1.25\ \checkmark$$

**What this teaches:** the horse moves because the **ground** pushes it forwards harder than the cart pulls it back. On ice, with no grip for the hooves, neither would move.

</details>

## Famous problem: Why do you bend your knees when you land?

Jump down from a wall 1 m high and land on stiff legs, and your body stops in about 1 cm. Land bending your knees and it stops over about 40 cm. How large is the push of the ground on a 50 kg student in each case?

*Take $g=9.8\ \text{m s}^{-2}$. Try it on paper first: find the landing speed, then the deceleration, then remember the ground must also hold up your weight.*

<details><summary>Our worked solution</summary>

**Given:** $m=50$ kg, drop 1.0 m, stops over 0.01 m and 0.40 m.<br>**To find:** the ground's push in each case.

**Landing speed** (from rest, $v^2=u^2+2gs$):
$$v^2=2\times9.8\times1.0=19.6$$
$$v\approx4.4\ \text{m s}^{-1}$$

**Stiff legs**, deceleration $b=\dfrac{v^2}{2s}$:
$$b=\dfrac{19.6}{0.02}=980\ \text{m s}^{-2}$$
The ground must stop you **and** hold up your weight (490 N):
$$F=50\times980+490\approx49\,000\ \text{N}$$

**Bent knees:**
$$b=\dfrac{19.6}{0.80}=24.5\ \text{m s}^{-2}$$
$$F=50\times24.5+490\approx1700\ \text{N}$$

$$\boxed{\text{about }49\,000\text{ N vs }1700\text{ N}}$$

**What this teaches:** the stiff landing pushes on you with about 100 times your weight; bending the knees cuts it to about 3.5 times. The same change of velocity spread over a longer distance and time needs a far smaller force, which is why athletes land on mats and why the knee's cartilage and muscles act as your own airbag.

</details>

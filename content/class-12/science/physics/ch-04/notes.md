# Ch 4 · Moving Charges and Magnetism

In 1820 Oersted noticed that a compass needle swung when a nearby wire carried current. That one observation joined electricity and magnetism: moving charges create [[magnetic fields|magnetic-field]], and magnetic fields push on moving charges. This chapter covers both directions. First, the force a magnetic field exerts on a moving charge and on a wire. Then, the field a current produces (Biot–Savart and Ampère). Finally, the torque on a current loop, which is how a galvanometer works.

:::tip You need from earlier
- **Cross product** (Class 11, System of Particles and Rotational Motion): $|\vec A\times\vec B|=AB\sin\theta$, right-hand rule.
- **Uniform circular motion** (Class 11, Motion in a Plane): centripetal force $mv^2/r$.
- **Torque** (Class 11, rotational motion): $\tau=rF\sin\theta$.
- **Current and drift** (Ch 3): $I=neAv_d$.
:::

## The magnetic force on a moving charge

*NCERT 4.1, 4.2.1, 4.2.2 · Figures 4.1, 4.2 · Example 4.2 · Points to Ponder 1, 3*

Just as charges at rest make an electric field, moving charges make a magnetic field $\vec B$ as well. It too is a vector at every point, and the fields of several sources add as vectors ([[superposition]]). A dot ⊙ is a field or current out of the page, a cross ⊗ one going in.

A charge at rest feels no magnetic force. A moving charge in a magnetic field $\vec B$ feels a force that depends on its speed and direction, and is always perpendicular to both $\vec v$ and $\vec B$.

:::formula Magnetic force on a moving charge
$\vec F=q(\vec v\times\vec B)$, magnitude $F=qvB\sin\theta$

Zero when $\vec v$ is parallel or antiparallel to $\vec B$; maximum $qvB$ when perpendicular.

Unit of $B$: tesla, 1 T = 1 N A⁻¹ m⁻¹ (1 gauss = $10^{-4}$ T)
:::

With an electric field present too, the total is the **[[Lorentz force|lorentz-force]]**, $\vec F=q(\vec E+\vec v\times\vec B)$.

Because the magnetic force is always perpendicular to the velocity, **it does no work**: it can change the direction of motion but never the speed or [[kinetic energy|kinetic-energy]].

The unit of field is the [[tesla]]. The direction comes from the cross product: point the fingers of your right hand along $\vec v$, curl them towards $\vec B$, and your thumb gives $\vec F$ for a positive charge. For an electron, reverse it.

```ng-figure
id: ch04-three-charges
title: Three particles enter the same field
svg:
<svg viewBox="0 0 340 215" role="img" aria-label="Positive, neutral and negative particles entering a field that points into the page" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M116.8,16.8L123.2,23.2M116.8,23.2L123.2,16.8" stroke-width="1"/><path d="M116.8,80.8L123.2,87.2M116.8,87.2L123.2,80.8" stroke-width="1"/><path d="M116.8,112.8L123.2,119.2M116.8,119.2L123.2,112.8" stroke-width="1"/><path d="M116.8,144.8L123.2,151.2M116.8,151.2L123.2,144.8" stroke-width="1"/><path d="M116.8,176.8L123.2,183.2M116.8,183.2L123.2,176.8" stroke-width="1"/><path d="M150.8,16.8L157.2,23.2M150.8,23.2L157.2,16.8" stroke-width="1"/><path d="M150.8,48.8L157.2,55.2M150.8,55.2L157.2,48.8" stroke-width="1"/><path d="M150.8,80.8L157.2,87.2M150.8,87.2L157.2,80.8" stroke-width="1"/><path d="M150.8,112.8L157.2,119.2M150.8,119.2L157.2,112.8" stroke-width="1"/><path d="M150.8,144.8L157.2,151.2M150.8,151.2L157.2,144.8" stroke-width="1"/><path d="M150.8,176.8L157.2,183.2M150.8,183.2L157.2,176.8" stroke-width="1"/><path d="M184.8,16.8L191.2,23.2M184.8,23.2L191.2,16.8" stroke-width="1"/><path d="M184.8,48.8L191.2,55.2M184.8,55.2L191.2,48.8" stroke-width="1"/><path d="M184.8,80.8L191.2,87.2M184.8,87.2L191.2,80.8" stroke-width="1"/><path d="M184.8,112.8L191.2,119.2M184.8,119.2L191.2,112.8" stroke-width="1"/><path d="M184.8,144.8L191.2,151.2M184.8,151.2L191.2,144.8" stroke-width="1"/><path d="M184.8,176.8L191.2,183.2M184.8,183.2L191.2,176.8" stroke-width="1"/><path d="M218.8,48.8L225.2,55.2M218.8,55.2L225.2,48.8" stroke-width="1"/><path d="M218.8,80.8L225.2,87.2M218.8,87.2L225.2,80.8" stroke-width="1"/><path d="M218.8,112.8L225.2,119.2M218.8,119.2L225.2,112.8" stroke-width="1"/><path d="M218.8,144.8L225.2,151.2M218.8,151.2L225.2,144.8" stroke-width="1"/><path d="M252.8,48.8L259.2,55.2M252.8,55.2L259.2,48.8" stroke-width="1"/><path d="M252.8,112.8L259.2,119.2M252.8,119.2L259.2,112.8" stroke-width="1"/><path d="M252.8,144.8L259.2,151.2M252.8,151.2L259.2,144.8" stroke-width="1"/><path d="M286.8,48.8L293.2,55.2M286.8,55.2L293.2,48.8" stroke-width="1"/><path d="M286.8,112.8L293.2,119.2M286.8,119.2L293.2,112.8" stroke-width="1"/><path d="M286.8,144.8L293.2,151.2M286.8,151.2L293.2,144.8" stroke-width="1"/><path d="M320.8,16.8L327.2,23.2M320.8,23.2L327.2,16.8" stroke-width="1"/><path d="M320.8,48.8L327.2,55.2M320.8,55.2L327.2,48.8" stroke-width="1"/><path d="M320.8,80.8L327.2,87.2M320.8,87.2L327.2,80.8" stroke-width="1"/><path d="M320.8,112.8L327.2,119.2M320.8,119.2L327.2,112.8" stroke-width="1"/><path d="M320.8,144.8L327.2,151.2M320.8,151.2L327.2,144.8" stroke-width="1"/><path d="M320.8,176.8L327.2,183.2M320.8,183.2L327.2,176.8" stroke-width="1"/><path d="M20,100L100,100" stroke-width="2"/><path d="M100,100L93,97.1L93,102.9Z" fill="currentColor" stroke="none"/><path class="u" d="M105,100L110.4,99.8L115.7,99.4L121,98.6L126.3,97.5L131.4,96L136.5,94.3L141.5,92.3L146.3,90L151,87.3L155.5,84.5L159.9,81.3L164,77.9L168,74.3L171.7,70.4L175.2,66.3L178.4,62L181.4,57.6L184.1,52.9L186.5,48.2L188.6,43.2L190.5,38.2L192,33L193.2,27.8L194.1,22.5" stroke-width="2.2"/><path class="uf" d="M194.1,22.5L189.5,29.8L196.1,31Z" stroke="none"/><path d="M105,100L110.4,100.2L115.7,100.6L121,101.4L126.3,102.5L131.4,104L136.5,105.7L141.5,107.7L146.3,110L151,112.7L155.5,115.5L159.9,118.7L164,122.1L168,125.7L171.7,129.6L175.2,133.7L178.4,138L181.4,142.4L184.1,147.1L186.5,151.8L188.6,156.8L190.5,161.8L192,167L193.2,172.2L194.1,177.5" stroke-width="2.2"/><path d="M194.1,177.5L196.1,169L189.5,170.2Z" fill="currentColor" stroke="none"/><path d="M105,100L325,100" stroke-width="1.4" stroke-dasharray="4 3"/><path d="M325,100L318,97.1L318,102.9Z" fill="currentColor" stroke="none"/><path d="M164,77.9L142.8,53.5" stroke="#E0B400" stroke-width="2.2"/><path d="M142.8,53.5L145.2,60.7L149.6,56.8Z" fill="#E0B400" stroke="none"/><circle class="u" cx="164" cy="77.9" r="6" stroke-width="2"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="58" y="90" font-style="italic">v</text><text class="uf" x="212" y="30" text-anchor="start">+ charge</text><text x="212" y="182" text-anchor="start">− charge</text><text x="262" y="90">no charge</text><text x="118" y="46" text-anchor="start" font-style="italic">F</text><text x="40" y="208">B into page</text></g></svg>
caption: The field points into the page and all three particles enter moving right. The positive one bends up, the negative one bends down, the neutral one goes straight.
part: 85, 100 | Velocity v | To the right, at right angles to the field.
part: 167, 80 | Positive charge | Force along v × B: upwards at the start, then always towards the centre.
part: 185, 142 | Negative charge | Same rule, opposite force.
part: 310, 100 | Neutral particle | q = 0, so no force at all.
```

Test yourself with axes: velocity along $+x$ and field along $+y$. Since $\hat i\times\hat j=\hat k$, a proton is pushed along $+z$ and an electron along $-z$.

```ng-mnemonic
id: fleming-left-hand
title: Direction of the force on a current
trick: **Fleming's left hand = "FBI"**: Thumb = **F**orce, First finger = **B** (field), middle finger = **I** (current)
meaning: Hold the three at right angles; the thumb gives the force on a current-carrying wire (or a positive charge's motion along I).
meaning: For an electron, the force is the other way.
prompt: Which rule gives the force on a current in a magnetic field, and what does each finger show?
```

```ng-numerical
id: force-on-proton
title: Force on a proton crossing a field at an angle
question: A proton moves at {{v}} × 10⁶ m/s at {{th}}° to a uniform field of {{B}} T. Find the magnetic force on it, in units of 10⁻¹⁴ N.
var: v | 1 | 5 | 1
var: th | 30 | 90 | 30
var: B | 0.1 | 1 | 0.1
answer: 1.6e-19*v*1e6*B*sin(th*pi/180)*1e14
unit: × 10⁻¹⁴ N
dp: 2
tol: 2
step: $F=qvB\sin\theta=1.6\times10^{-19}\times{{v}}\times10^6\times{{B}}\times\sin{{th}}^\circ$
step: $F=$ **{{1.6e-19*v*1e6*B*sin(th*pi/180)*1e14:2}} × 10⁻¹⁴ N**; $\theta$ is the angle between $\vec v$ and $\vec B$, not the angle to the page
```

**In one breath:** A magnetic field pushes a moving charge with $q\vec v\times\vec B$, perpendicular to both; it never changes the speed, only the direction.

## Motion of a charge in a uniform magnetic field

*NCERT 4.3 · Figure 4.5 · Example 4.3 · Exercise Q4.11, Q4.12*

If a charge enters a uniform field with $\vec v\perp\vec B$, the force $qvB$ always points at right angles to its motion, exactly like the string on a whirled stone. The charge moves in a circle, with the magnetic force supplying the [[centripetal force|centripetal-force]].

```ng-figure
id: ch04-circle
title: Charge circling in a magnetic field
svg:
<svg viewBox="0 0 310 200" role="img" aria-label="Positive charge moving in a circle in a magnetic field into the page" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M26.5,18.5L33.5,25.5" stroke-width="1"/><path d="M26.5,25.5L33.5,18.5" stroke-width="1"/><path d="M26.5,52.5L33.5,59.5" stroke-width="1"/><path d="M26.5,59.5L33.5,52.5" stroke-width="1"/><path d="M26.5,86.5L33.5,93.5" stroke-width="1"/><path d="M26.5,93.5L33.5,86.5" stroke-width="1"/><path d="M26.5,120.5L33.5,127.5" stroke-width="1"/><path d="M26.5,127.5L33.5,120.5" stroke-width="1"/><path d="M26.5,154.5L33.5,161.5" stroke-width="1"/><path d="M26.5,161.5L33.5,154.5" stroke-width="1"/><path d="M60.5,18.5L67.5,25.5" stroke-width="1"/><path d="M60.5,25.5L67.5,18.5" stroke-width="1"/><path d="M60.5,52.5L67.5,59.5" stroke-width="1"/><path d="M60.5,59.5L67.5,52.5" stroke-width="1"/><path d="M60.5,86.5L67.5,93.5" stroke-width="1"/><path d="M60.5,93.5L67.5,86.5" stroke-width="1"/><path d="M60.5,120.5L67.5,127.5" stroke-width="1"/><path d="M60.5,127.5L67.5,120.5" stroke-width="1"/><path d="M60.5,154.5L67.5,161.5" stroke-width="1"/><path d="M60.5,161.5L67.5,154.5" stroke-width="1"/><path d="M94.5,18.5L101.5,25.5" stroke-width="1"/><path d="M94.5,25.5L101.5,18.5" stroke-width="1"/><path d="M94.5,52.5L101.5,59.5" stroke-width="1"/><path d="M94.5,59.5L101.5,52.5" stroke-width="1"/><path d="M94.5,86.5L101.5,93.5" stroke-width="1"/><path d="M94.5,93.5L101.5,86.5" stroke-width="1"/><path d="M94.5,120.5L101.5,127.5" stroke-width="1"/><path d="M94.5,127.5L101.5,120.5" stroke-width="1"/><path d="M94.5,154.5L101.5,161.5" stroke-width="1"/><path d="M94.5,161.5L101.5,154.5" stroke-width="1"/><path d="M128.5,18.5L135.5,25.5" stroke-width="1"/><path d="M128.5,25.5L135.5,18.5" stroke-width="1"/><path d="M128.5,52.5L135.5,59.5" stroke-width="1"/><path d="M128.5,59.5L135.5,52.5" stroke-width="1"/><path d="M128.5,86.5L135.5,93.5" stroke-width="1"/><path d="M128.5,93.5L135.5,86.5" stroke-width="1"/><path d="M128.5,120.5L135.5,127.5" stroke-width="1"/><path d="M128.5,127.5L135.5,120.5" stroke-width="1"/><path d="M128.5,154.5L135.5,161.5" stroke-width="1"/><path d="M128.5,161.5L135.5,154.5" stroke-width="1"/><path d="M162.5,18.5L169.5,25.5" stroke-width="1"/><path d="M162.5,25.5L169.5,18.5" stroke-width="1"/><path d="M162.5,52.5L169.5,59.5" stroke-width="1"/><path d="M162.5,59.5L169.5,52.5" stroke-width="1"/><path d="M162.5,86.5L169.5,93.5" stroke-width="1"/><path d="M162.5,93.5L169.5,86.5" stroke-width="1"/><path d="M162.5,120.5L169.5,127.5" stroke-width="1"/><path d="M162.5,127.5L169.5,120.5" stroke-width="1"/><path d="M162.5,154.5L169.5,161.5" stroke-width="1"/><path d="M162.5,161.5L169.5,154.5" stroke-width="1"/><path d="M196.5,18.5L203.5,25.5" stroke-width="1"/><path d="M196.5,25.5L203.5,18.5" stroke-width="1"/><path d="M196.5,52.5L203.5,59.5" stroke-width="1"/><path d="M196.5,59.5L203.5,52.5" stroke-width="1"/><path d="M196.5,86.5L203.5,93.5" stroke-width="1"/><path d="M196.5,93.5L203.5,86.5" stroke-width="1"/><path d="M196.5,120.5L203.5,127.5" stroke-width="1"/><path d="M196.5,127.5L203.5,120.5" stroke-width="1"/><path d="M196.5,154.5L203.5,161.5" stroke-width="1"/><path d="M196.5,161.5L203.5,154.5" stroke-width="1"/><path d="M230.5,18.5L237.5,25.5" stroke-width="1"/><path d="M230.5,25.5L237.5,18.5" stroke-width="1"/><path d="M230.5,52.5L237.5,59.5" stroke-width="1"/><path d="M230.5,59.5L237.5,52.5" stroke-width="1"/><path d="M230.5,86.5L237.5,93.5" stroke-width="1"/><path d="M230.5,93.5L237.5,86.5" stroke-width="1"/><path d="M230.5,120.5L237.5,127.5" stroke-width="1"/><path d="M230.5,127.5L237.5,120.5" stroke-width="1"/><path d="M230.5,154.5L237.5,161.5" stroke-width="1"/><path d="M230.5,161.5L237.5,154.5" stroke-width="1"/><path d="M264.5,18.5L271.5,25.5" stroke-width="1"/><path d="M264.5,25.5L271.5,18.5" stroke-width="1"/><path d="M264.5,52.5L271.5,59.5" stroke-width="1"/><path d="M264.5,59.5L271.5,52.5" stroke-width="1"/><path d="M264.5,86.5L271.5,93.5" stroke-width="1"/><path d="M264.5,93.5L271.5,86.5" stroke-width="1"/><path d="M264.5,120.5L271.5,127.5" stroke-width="1"/><path d="M264.5,127.5L271.5,120.5" stroke-width="1"/><path d="M264.5,154.5L271.5,161.5" stroke-width="1"/><path d="M264.5,161.5L271.5,154.5" stroke-width="1"/><circle class="u" cx="165" cy="100" r="60" stroke-width="2"/><circle class="u" cx="165" cy="40" r="7"/><path class="u" d="M161,40L169,40"/><path class="u" d="M165,36L165,44"/><path d="M156,40L107,40" stroke="#E0B400" stroke-width="2"/><path d="M107,40L112.5,37.6L112.5,42.4Z" fill="#E0B400" stroke="none"/><path d="M165,49L165,82" stroke="#E0B400" stroke-width="2"/><path d="M165,82L162.6,76.5L167.4,76.5Z" fill="#E0B400" stroke="none"/><circle cx="165" cy="100" r="2.2" fill="currentColor"/><path d="M165,100L214.5,133.9" stroke-dasharray="4 3"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="105" y="32" text-anchor="end" font-style="italic">v</text><text x="183" y="74" text-anchor="start">F = qvB</text><text x="195" y="112" font-style="italic">r</text><text x="286" y="192" text-anchor="end" font-size="11">B into page</text></g></svg>
caption: B into the page (×): a positive charge goes round anticlockwise. The force qv×B is always perpendicular to v, so it bends the path into a circle without changing the speed.
part: 165, 40 | Positive charge | Moves anticlockwise when B is into the page.
part: 130, 40 | Velocity v | Always tangent to the circle.
part: 165, 72 | Force qvB | Always towards the centre; does no work.
part: 165, 100 | Centre of the circle | Radius r = mv/qB.
```

Setting $qvB=mv^2/r$ gives the radius. The time for one turn is $2\pi r/v$, and the $v$ cancels out. More [[momentum]] means a bigger circle; more charge or more field means a tighter one.

:::formula Circular motion in a magnetic field
$r=\dfrac{mv}{qB}=\dfrac{p}{qB}=\dfrac{\sqrt{2mK}}{qB}$

Period $T=\dfrac{2\pi m}{qB}$, frequency $\nu=\dfrac{qB}{2\pi m}$ (independent of speed and radius)
:::

When an electric field and a magnetic field are crossed (perpendicular to each other and to $\vec v$), the electric and magnetic forces can be opposite. They cancel when $qE=qvB$, so only particles with speed $v=E/B$ go through undeflected. This **[[velocity selector|velocity-selector]]** picks out one speed from a beam.

:::skeleton Worked example: radius of the path
*A proton ($m=1.67\times10^{-27}$ kg) moves at $2\times10^6$ m s⁻¹ perpendicular to a field of 0.5 T. Find the radius of its path.*

$r=\dfrac{mv}{qB}$ [½]

$=\dfrac{1.67\times10^{-27}\times2\times10^6}{1.6\times10^{-19}\times0.5}=$ **$4.2\times10^{-2}$ m (about 4.2 cm)** [½]
:::

:::tip The period does not depend on speed
A faster particle moves in a bigger circle, but it takes exactly the same time per turn. Questions that double $v$ and ask about $T$ expect "unchanged".
:::

<aside class="side-note"><b>Side note:</b> Many large hospitals run a small cyclotron of their own to make fluorine-18, a radioactive isotope with a half-life of about 110 minutes, used in PET scans. The trick that makes a cyclotron work is the one in the tip above: the turning frequency $qB/2\pi m$ does not depend on speed, so a fixed-frequency voltage keeps pushing the ions in step.</aside>

```ng-video
id: watch-cyclotron-energies
title: Cyclotron energies (& effect of electric & magnetic field) | Moving charges | Khan Academy
youtube: https://www.youtube.com/watch?v=-ywribjatOg
channel: Khan Academy India - English
audience: admin
note: The cyclotron is beyond the current syllabus; watch for the idea that the magnetic force does no work. Then derive $r=mv/qB$ on paper.
```

```ng-numerical
id: radius-in-field
title: Radius of a proton's circle
question: A proton moves at {{v}} × 10⁶ m/s perpendicular to a uniform field of {{B}} T. Find the radius of its path. ($m_p=1.67\times10^{-27}$ kg)
var: v | 1 | 5 | 0.5
var: B | 0.1 | 1 | 0.1
answer: 1.67e-27*v*1e6/(1.6e-19*B)*100
unit: cm
dp: 2
step: $r=\dfrac{mv}{qB}=\dfrac{1.67\times10^{-27}\times{{v}}\times10^6}{1.6\times10^{-19}\times{{B}} }$ m
step: $r=$ **{{1.67e-27*v*1e6/(1.6e-19*B)*100:2}} cm**; the period $2\pi m/qB$ would not change with $v$
```

**In one breath:** Perpendicular to $\vec B$ a charge circles with $r=mv/qB$ and period $2\pi m/qB$ independent of speed; crossed $E$ and $B$ pass only $v=E/B$.

## Helical paths and comparing particles

*NCERT 4.3 · Figure 4.6*

What if the charge enters at an angle $\theta$ to the field? Split its velocity in two. The part across the field, $v\sin\theta$, makes a circle. The part along the field, $v\cos\theta$, feels no force and carries the circle steadily forward. Circle plus steady advance is a **[[helix]]**, the shape of a spring.

```ng-figure
id: ch04-helix
title: A helix along the field
svg:
<svg viewBox="0 0 350 225" role="img" aria-label="A charge moving in a helix along the field, with its pitch marked" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20,90L330,90" stroke-width="1" stroke-dasharray="4 3"/><path d="M330,90L323,87.1L323,92.9Z" fill="currentColor" stroke="none"/><path class="u" d="M36,132L36.4,132" stroke-width="1.4" stroke-dasharray="4 3"/><path class="u" d="M36.4,132L37.4,131.3L38.5,130L39.7,127.9L40.9,125.1L42.1,121.7L43.4,117.7L44.8,113.2L46.3,108.3L47.9,103.1L49.5,97.6L51.3,92L53.2,86.4L55.2,80.8L57.3,75.4L59.5,70.3L61.8,65.5L64.2,61.2L66.7,57.3L69.3,54.1L71.9,51.5L74.5,49.6L77.2,48.4L79.8,48L80.7,48" stroke-width="2.4"/><path class="u" d="M80.7,48L83.4,48.6L86.1,49.9L88.7,52L91.3,54.7L93.8,58.1L96.3,62.1L98.7,66.5L100.9,71.4L103.1,76.6L105.2,82L107.2,87.6L109.1,93.3L110.8,98.8L112.5,104.3L114.1,109.4L115.5,114.2L116.9,118.6L118.2,122.5L119.4,125.7L120.6,128.4L121.7,130.3L122.8,131.5L123.9,132L124.2,132" stroke-width="1.4" stroke-dasharray="4 3"/><path class="u" d="M124.2,132L125.3,131.4L126.4,130.2L127.5,128.1L128.7,125.4L129.9,122.1L131.2,118.2L132.6,113.8L134.1,108.9L135.7,103.7L137.3,98.3L139.1,92.7L141,87.1L143,81.5L145.1,76.1L147.3,70.9L149.6,66L152,61.6L154.4,57.7L157,54.4L159.5,51.8L162.2,49.8L164.8,48.5L167.5,48L168.4,48" stroke-width="2.4"/><path class="u" d="M168.4,48L171.1,48.5L173.8,49.8L176.4,51.7L179,54.4L181.5,57.7L184,61.6L186.4,66L188.7,70.8L190.9,76L193,81.4L195,87L196.9,92.6L198.6,98.2L200.3,103.6L201.9,108.8L203.3,113.7L204.7,118.1L206,122L207.3,125.4L208.4,128.1L209.6,130.1L210.7,131.4L211.7,132L212.1,132" stroke-width="1.4" stroke-dasharray="4 3"/><path class="u" d="M212.1,132L213.2,131.5L214.3,130.3L215.4,128.4L216.6,125.8L217.8,122.5L219.1,118.7L220.5,114.3L221.9,109.5L223.5,104.4L225.1,98.9L226.9,93.4L228.8,87.7L230.7,82.1L232.8,76.7L235,71.5L237.3,66.6L239.7,62.1L242.1,58.2L244.7,54.8L247.2,52L249.9,50L252.5,48.6L255.2,48L256.1,48" stroke-width="2.4"/><path class="u" d="M256.1,48L258.8,48.4L261.5,49.6L264.1,51.5L266.7,54L269.2,57.3L271.7,61.1L274.1,65.4L276.4,70.2L278.6,75.3L280.7,80.7L282.7,86.3L284.6,91.9L286.4,97.5L288.1,103L289.7,108.2L291.2,113.1L291.7,114.7" stroke-width="1.4" stroke-dasharray="4 3"/><path class="uf" d="M291.7,114.7L292.6,105L285.4,107.2Z" stroke="none"/><path d="M80,46L80,24" stroke-width="1"/><path d="M168,46L168,24" stroke-width="1"/><path d="M80,29L168,29" stroke-width="1"/><path d="M168,29L163,26.9L163,31.1Z" fill="currentColor" stroke="none"/><path d="M80,29L85,31.1L85,26.9Z" fill="currentColor" stroke="none"/><circle class="uf" cx="36" cy="132" r="5" stroke-width="1"/><path d="M230,205L310,205" stroke-width="1.6"/><path d="M310,205L303,202.1L303,207.9Z" fill="currentColor" stroke="none"/><path d="M230,205L230,160" stroke-width="1.6"/><path d="M230,160L227.1,167L232.9,167Z" fill="currentColor" stroke="none"/><path d="M230,205L310,160" stroke="#E0B400" stroke-width="2.2"/><path d="M310,160L302.5,160.9L305.3,166Z" fill="#E0B400" stroke="none"/><path d="M310,205L310,160" stroke-width="1" stroke-dasharray="4 3"/><path d="M230,160L310,160" stroke-width="1" stroke-dasharray="4 3"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="124" y="20">pitch p</text><text x="336" y="82" font-weight="bold">B</text><text x="270" y="221">v cos θ</text><text x="222" y="180" text-anchor="end">v sin θ</text><text x="318" y="160" text-anchor="start" font-style="italic">v</text><text x="40" y="156">+q</text></g></svg>
caption: The solid part of the path is in front of the page's plane, the dashed part behind it. The charge moves forward by one pitch p in every turn.
part: 36, 132 | Positive charge | Enters at an angle θ to the field.
part: 234, 88 | Path | Radius mv sin θ/qB.
part: 182, 29 | Pitch p | Distance moved along B in one turn.
part: 310, 182 | Two parts of v | v cos θ goes along B, v sin θ goes round.
```

:::formula Helical path
Radius $r=\dfrac{mv\sin\theta}{qB}$

[[Pitch|pitch]] $p=v\cos\theta\times T=\dfrac{2\pi mv\cos\theta}{qB}$
:::

At $90^\circ$ the pitch is zero: a circle. At $0^\circ$ the radius is zero: a straight line.

**Comparing two particles** is a favourite question. First ask what is the same for both, then write $r$ in terms of it.

```ng-fill
id: same-what
title: Alpha particle against proton (4 times the mass, 2 times the charge)
cols: Same for both | $r$ varies as | $r_\alpha\div r_p$
row: speed | $\dfrac{m}{q}$ | [[2]]
row: momentum | $\dfrac1q$ | [[½]]
row: kinetic energy | $\dfrac{\sqrt m}{q}$ | [[1]]
row: accelerating voltage | $\sqrt{\dfrac mq}$ | [[√2]]
```

The last row uses $K=qV$ in $r=\dfrac{\sqrt{2mK}}{qB}$, which gives $r=\dfrac1B\sqrt{\dfrac{2mV}{q}}$.

<aside class="side-note"><b>Side note:</b> Fast electrons and protons from the Sun are caught by the Earth's field and spiral along its field lines towards the poles. There they strike the upper air and make it glow.</aside>

That glow is the [[aurora]].

```ng-video
id: watch-helix
title: Path of charged particle in magnetic field | Moving charges & magnetism | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=1kPLBKFVT5U
channel: Khan Academy India - English
note: Then draw the helix from memory, mark the pitch, and derive $p=2\pi mv\cos\theta/qB$ in three lines.
```

```ng-numerical
id: helix-pitch
title: Pitch of a proton's helix
question: A proton enters a field of {{B}} T at {{v}} × 10⁵ m/s, at {{th}}° to the field. Find the pitch of its helix. ($m_p=1.67\times10^{-27}$ kg)
var: B | 0.1 | 0.5 | 0.1
var: v | 1 | 8 | 1
var: th | 30 | 60 | 15
let: T = 2*pi*1.67e-27/(1.6e-19*B)
answer: v*1e5*cos(th*pi/180)*T*100
unit: cm
dp: 2
tol: 2
step: $T=\dfrac{2\pi m}{qB}=\dfrac{2\pi\times1.67\times10^{-27}}{1.6\times10^{-19}\times{{B}} }={{T}}$ s
step: Along the field the speed is $v\cos\theta={{v}}\times10^5\times\cos{{th}}^\circ$
step: $p=v\cos\theta\times T=$ **{{v*1e5*cos(th*pi/180)*T*100:2}} cm**
```

**In one breath:** The part of $\vec v$ across the field goes round, the part along it goes straight on: a helix of pitch $2\pi mv\cos\theta/qB$. To compare particles, write $r$ in terms of what they share.

## Force on a current-carrying conductor

*NCERT 4.2.3 · Figure 4.3 · Example 4.1 · Exercise Q4.5, Q4.6*

A current in a wire is a stream of [[drifting|drift-velocity]] charges, so a wire in a magnetic field feels the sum of the forces on them. Count them: a wire of length $l$ and cross-section $A$ holds $nAl$ carriers, each pushed by $q\vec v_d\times\vec B$. The total is $(nAl)\,q\vec v_d\times\vec B$, and $nqv_dA$ is just the current $I$ (Ch 3).

:::formula Force on a current-carrying wire
$\vec F=I\,\vec l\times\vec B$, magnitude $F=IlB\sin\theta$ ($\vec l$ along the current)
:::

Use [[Fleming's left-hand rule|flemings-left-hand-rule]] or the cross product for the direction. A wire along the field feels no force. Here $\vec B$ is the field of *other* magnets or currents, never the wire's own.

Can a magnetic force hold a wire up against its weight? Yes, if $IlB=mg$.

```ng-figure
id: ch04-lift
title: A wire floating in a field
svg:
<svg viewBox="0 0 340 190" role="img" aria-label="A horizontal wire held up by the magnetic force on it" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M36.8,20.8L43.2,27.2M36.8,27.2L43.2,20.8" stroke-width="1"/><path d="M36.8,52.8L43.2,59.2M36.8,59.2L43.2,52.8" stroke-width="1"/><path d="M36.8,120.8L43.2,127.2M36.8,127.2L43.2,120.8" stroke-width="1"/><path d="M36.8,152.8L43.2,159.2M36.8,159.2L43.2,152.8" stroke-width="1"/><path d="M72.8,20.8L79.2,27.2M72.8,27.2L79.2,20.8" stroke-width="1"/><path d="M72.8,52.8L79.2,59.2M72.8,59.2L79.2,52.8" stroke-width="1"/><path d="M72.8,120.8L79.2,127.2M72.8,127.2L79.2,120.8" stroke-width="1"/><path d="M72.8,152.8L79.2,159.2M72.8,159.2L79.2,152.8" stroke-width="1"/><path d="M108.8,20.8L115.2,27.2M108.8,27.2L115.2,20.8" stroke-width="1"/><path d="M108.8,52.8L115.2,59.2M108.8,59.2L115.2,52.8" stroke-width="1"/><path d="M108.8,120.8L115.2,127.2M108.8,127.2L115.2,120.8" stroke-width="1"/><path d="M108.8,152.8L115.2,159.2M108.8,159.2L115.2,152.8" stroke-width="1"/><path d="M144.8,20.8L151.2,27.2M144.8,27.2L151.2,20.8" stroke-width="1"/><path d="M144.8,52.8L151.2,59.2M144.8,59.2L151.2,52.8" stroke-width="1"/><path d="M144.8,120.8L151.2,127.2M144.8,127.2L151.2,120.8" stroke-width="1"/><path d="M144.8,152.8L151.2,159.2M144.8,159.2L151.2,152.8" stroke-width="1"/><path d="M180.8,20.8L187.2,27.2M180.8,27.2L187.2,20.8" stroke-width="1"/><path d="M180.8,52.8L187.2,59.2M180.8,59.2L187.2,52.8" stroke-width="1"/><path d="M180.8,120.8L187.2,127.2M180.8,127.2L187.2,120.8" stroke-width="1"/><path d="M180.8,152.8L187.2,159.2M180.8,159.2L187.2,152.8" stroke-width="1"/><path d="M216.8,20.8L223.2,27.2M216.8,27.2L223.2,20.8" stroke-width="1"/><path d="M216.8,52.8L223.2,59.2M216.8,59.2L223.2,52.8" stroke-width="1"/><path d="M216.8,120.8L223.2,127.2M216.8,127.2L223.2,120.8" stroke-width="1"/><path d="M216.8,152.8L223.2,159.2M216.8,159.2L223.2,152.8" stroke-width="1"/><path d="M252.8,20.8L259.2,27.2M252.8,27.2L259.2,20.8" stroke-width="1"/><path d="M252.8,52.8L259.2,59.2M252.8,59.2L259.2,52.8" stroke-width="1"/><path d="M252.8,120.8L259.2,127.2M252.8,127.2L259.2,120.8" stroke-width="1"/><path d="M252.8,152.8L259.2,159.2M252.8,159.2L259.2,152.8" stroke-width="1"/><path d="M288.8,20.8L295.2,27.2M288.8,27.2L295.2,20.8" stroke-width="1"/><path d="M288.8,52.8L295.2,59.2M288.8,59.2L295.2,52.8" stroke-width="1"/><path d="M288.8,120.8L295.2,127.2M288.8,127.2L295.2,120.8" stroke-width="1"/><path d="M288.8,152.8L295.2,159.2M288.8,159.2L295.2,152.8" stroke-width="1"/><path class="u" d="M50,90L290,90" stroke-width="5"/><path d="M170,86L170,36" stroke="#E0B400" stroke-width="2.2"/><path d="M170,36L167.1,43L172.9,43Z" fill="#E0B400" stroke="none"/><path d="M170,94L170,144" stroke-width="2"/><path d="M170,144L172.9,137L167.1,137Z" fill="currentColor" stroke="none"/><path d="M70,76L110,76" stroke-width="1.6"/><path d="M110,76L103,73.1L103,78.9Z" fill="currentColor" stroke="none"/><path d="M50,108L290,108" stroke-width="1"/><path d="M290,108L285,105.9L285,110.1Z" fill="currentColor" stroke="none"/><path d="M50,108L55,110.1L55,105.9Z" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="190" y="44" text-anchor="start">F = IlB</text><text x="190" y="143" text-anchor="start" font-style="italic">mg</text><text x="62" y="80" text-anchor="end" font-style="italic">I</text><text x="270" y="104" font-style="italic">l</text><text x="60" y="184">B into page</text></g></svg>
caption: Current to the right, field into the page: the force IlB is upwards. At the right current it balances the weight and the wire hangs in mid-air.
part: 80, 90 | Wire | Length l, mass m, current I to the right.
part: 170, 58 | Magnetic force IlB | Along l × B: upwards here.
part: 170, 126 | Weight mg | Balanced when I = mg/lB.
```

**A bent wire** is a chain of short straight pieces. In a uniform field their forces add up to $I\,\vec L\times\vec B$, where $\vec L$ is the straight arrow from the start of the wire to its end. For a **closed loop** the end meets the start, $\vec L=0$, and the net force is zero.

```ng-numerical
id: force-on-wire
title: Force on a straight wire in a field
question: A straight wire {{l}} cm long carries {{I}} A at {{th}}° to a uniform field of {{B}} T. Find the force on it.
var: l | 10 | 50 | 10
var: I | 1 | 10 | 1
var: th | 30 | 90 | 30
var: B | 0.1 | 0.5 | 0.1
answer: I*l/100*B*sin(th*pi/180)
unit: N
dp: 3
tol: 2
step: $F=IlB\sin\theta={{I}}\times{{l/100}}\times{{B}}\times\sin{{th}}^\circ$ (length in metres)
step: $F=$ **{{I*l/100*B*sin(th*pi/180):3}} N**, perpendicular to both the wire and $\vec B$
```

**In one breath:** A wire carrying current $I$ in a field feels $I\vec l\times\vec B$, the total of the forces on its drifting charges; in a uniform field a closed loop feels no net force.

## The Biot–Savart law

*NCERT 4.4 · Figures 4.7, 4.8 · Example 4.4*

Now the other direction: how does a current make a field? The **[[Biot–Savart law|biot-savart-law]]** answers it. Biot and Savart found that a small [[current element|current-element]] $I\,d\vec l$ of a wire produces at a point a distance $r$ away a field proportional to $I\,dl$, to $\sin\theta$ (the angle between $d\vec l$ and the line to the point), and to $1/r^2$.

:::formula Biot–Savart law
$d\vec B=\dfrac{\mu_0}{4\pi}\dfrac{I\,d\vec l\times\hat r}{r^2}$, magnitude $dB=\dfrac{\mu_0}{4\pi}\dfrac{I\,dl\sin\theta}{r^2}$

$\mu_0=4\pi\times10^{-7}$ T m A⁻¹ (permeability of free space)
:::

```ng-figure
id: ch04-element
title: One current element and its field
svg:
<svg viewBox="0 0 340 205" role="img" aria-label="A current element and the field it makes at a point P" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path class="u" d="M60,195C56,150 76,120 84,85S86,40 80,12" stroke-width="3"/><path class="uf" d="M80,12L77.6,21.5L85.1,20.3Z" stroke="none"/><path d="M76,112L85,78" stroke="#E0B400" stroke-width="5"/><path d="M86.5,72L79.2,81.5L88.2,83.8Z" fill="#E0B400" stroke="none"/><path d="M80,95L270,120" stroke-width="1.4"/><path d="M270,120L263.4,116.2L262.7,122Z" fill="currentColor" stroke="none"/><path d="M80,95L93,46" stroke-width="1" stroke-dasharray="4 3"/><path d="M88.8,62.2L92.2,63.3L95.4,64.7L98.5,66.5L101.4,68.6L104,71L106.4,73.6L108.5,76.5L110.3,79.6L111.7,82.8L112.8,86.2L113.6,89.7L114,93.2L114,96.8" stroke-width="1"/><circle class="u" cx="284" cy="122" r="9" stroke-width="1.8"/><path d="M278.4,116.4L289.6,127.6M278.4,127.6L289.6,116.4" stroke-width="1.4"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="56" y="98" text-anchor="end" font-style="italic">I dl</text><text x="180" y="98" font-style="italic">r</text><text x="128" y="72" text-anchor="start" font-style="italic">θ</text><text x="284" y="148">P</text><text x="284" y="104">dB</text><text x="68" y="20" text-anchor="end" font-style="italic">I</text><text x="284" y="166">(into page)</text></g></svg>
caption: With the current going up the page and P on the right, dl × r points into the page. The same rule on the left of the wire gives a field out of the page.
part: 78, 104 | Current element I dl | Along the current.
part: 220, 113 | Distance r | From the element to P; the field falls as 1/r².
part: 102, 69 | Angle θ | Between dl and r; no field where θ = 0.
part: 284, 122 | Field at P | Perpendicular to both dl and r: into the page here.
```

The constant $\mu_0$ is the [[permeability]] of free space. Compare the law with [[Coulomb's law|coulombs-law]]. Both fields fall as $1/r^2$ and both obey superposition. The differences are what examiners ask for.

```ng-compare
id: biot-vs-coulomb
title: Biot–Savart law and Coulomb's law
cols: Electric field (Coulomb) | Magnetic field (Biot–Savart)
row: Source | charge $q$, a scalar | current element $I\,d\vec l$, a vector
row: Direction | along the line to the point | perpendicular to $d\vec l$ and $\vec r$
row: Angle | same all round | varies as $\sin\theta$
```

The two constants are tied together by the speed of light: $\mu_0\varepsilon_0=\dfrac1{c^2}$. That is the first hint that light is electromagnetic (Ch 8).

<aside class="side-note"><b>Side note:</b> Every current makes a field, including the ion currents that spread through the heart muscle with each beat. At the chest their field is only tens of picotesla, about a millionth of the Earth's field, yet very sensitive detectors can map it (magnetocardiography) without touching the skin.</aside>

```ng-fill
id: biot-savart-changes
title: What happens to dB?
cols: Change | Effect on $dB$
row: Point on the line of $d\vec l$ ($\theta=0$) | [[zero]]
row: Point at right angles ($\theta=90^\circ$) | [[largest]]
row: Distance $r$ doubled | [[one quarter]]
row: Current reversed | [[same size, reversed]]
```

**In one breath:** Each current element gives $dB=\frac{\mu_0}{4\pi}\frac{I\,dl\sin\theta}{r^2}$, perpendicular to $d\vec l$ and $\hat r$; add up all the elements to get the field.

## Field on the axis of a circular loop

*NCERT 4.5 · Figures 4.9, 4.10 · Example 4.6 · Exercise Q4.1*

Take a circular loop of radius $R$ carrying current $I$, and a point P on its axis at distance $x$ from the centre. Every element $d\vec l$ is perpendicular to the line joining it to P, which has length $r=\sqrt{R^2+x^2}$, so each gives $dB=\frac{\mu_0}{4\pi}\frac{I\,dl}{R^2+x^2}$.

```ng-figure
id: ch04-loop
title: Field on the axis of a loop
svg:
<svg viewBox="0 0 400 176" role="img" aria-label="Field on the axis of a circular current loop" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><ellipse class="u" cx="80" cy="110" rx="16" ry="62" fill="none"/><path class="uf" d="M78,48L83.5,45.6L83.5,50.4Z" stroke="none"/><path d="M80,110L380,110" stroke-dasharray="4 3"/><circle cx="80" cy="110" r="2.2" fill="currentColor"/><path d="M80,48L230,110" stroke-dasharray="4 3"/><path d="M80,110L80,48" stroke-width="1"/><circle cx="230" cy="110" r="2.2" fill="currentColor"/><path d="M80,140L230,140"/><path d="M230,140L226.3,141.6L226.3,138.4Z" fill="currentColor" stroke="none"/><path d="M80,140L83.7,138.4L83.7,141.6Z" fill="currentColor" stroke="none"/><path d="M230,110L256.7,45.3" stroke="#E0B400" stroke-width="2"/><path d="M256.7,45.3L256.9,51.3L252.4,49.4Z" fill="#E0B400" stroke="none"/><path class="u" d="M230,110L256.7,110" stroke-width="2.4"/><path class="uf" d="M256.7,110L251.3,112.4L251.3,107.6Z" stroke="none"/><path d="M256.7,45.3L256.7,110" stroke-width="1" stroke-dasharray="4 3"/><path d="M230,110L230,45.3" stroke-width="1" stroke-dasharray="4 3"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="72" y="42" text-anchor="end" font-style="italic">I</text><text x="74" y="126" text-anchor="end">O</text><text x="150" y="66" font-style="italic">r</text><text x="86" y="80" text-anchor="start" font-style="italic">R</text><text x="230" y="128">P</text><text x="155" y="154" font-style="italic">x</text><text x="274" y="45.3" text-anchor="start">dB</text><text x="222" y="49.3" text-anchor="end" font-size="13">cancels</text><text class="uf" x="286" y="102" text-anchor="start" font-size="13">adds</text></g></svg>
caption: Each element dl gives a dB perpendicular to the line joining it to P. Round the loop the components perpendicular to the axis cancel; the axial components add.
part: 80, 48 | Current element dl | Perpendicular to the line joining it to P.
part: 80, 110 | Centre O | B = μ₀I/2R here, the largest value.
part: 230, 110 | Axial point P | At distance x from the centre.
part: 256, 45 | dB from one element | Perpendicular to r; tilted from the axis.
part: 269, 110 | Axial component | These add up round the loop.
```

The direction of each $d\vec B$ is perpendicular to that line, tilted at angle $\phi$ to the axis. Elements on opposite sides of the loop give components perpendicular to the axis that cancel in pairs. Only the components along the axis survive, each $dB\sin\phi$ with $\sin\phi=R/\sqrt{R^2+x^2}$. Adding them over the whole circumference ($\oint dl=2\pi R$):

$B=\dfrac{\mu_0I}{4\pi(R^2+x^2)}\cdot\dfrac{R}{\sqrt{R^2+x^2}}\cdot2\pi R$

:::formula Field of a circular loop
On the axis: $B=\dfrac{\mu_0IR^2}{2(R^2+x^2)^{3/2}}$ (for $N$ turns multiply by $N$)

At the centre ($x=0$): $B=\dfrac{\mu_0NI}{2R}$
:::

The direction along the axis follows the **[[right-hand thumb rule|right-hand-thumb-rule]]**: curl your fingers with the current, and your thumb points along $\vec B$. Seen from one side, an anticlockwise current makes that face a north pole.

:::skeleton Answer skeleton: field on the axis of a loop (3 marks)
Diagram: loop of radius $R$, element $d\vec l$, point P at distance $x$, $r=\sqrt{R^2+x^2}$ [½]

Biot–Savart: $dB=\dfrac{\mu_0}{4\pi}\dfrac{I\,dl}{R^2+x^2}$ (since $d\vec l\perp\hat r$) [½]

Perpendicular components cancel in pairs; axial components $dB\sin\phi$ add, $\sin\phi=\dfrac{R}{\sqrt{R^2+x^2}}$ [1]

$B=\dfrac{\mu_0IR}{4\pi(R^2+x^2)^{3/2}}\oint dl=$ **$\dfrac{\mu_0IR^2}{2(R^2+x^2)^{3/2}}$**, along the axis [1]
:::

```ng-graph
id: loop-axis-field
title: Field along the axis of a circular coil
x: x, distance from the centre (cm) | -30 | 30
y: B (µT) | 0 | 200
curve: B on the axis | 62.83*N*I*R^2/(R^2 + x^2)^1.5
slider: N | $N$ (turns) | 1 | 50 | 1 | 10
slider: I | $I$ (A) | 0.5 | 5 | 0.5 | 1
slider: R | $R$ (cm) | 2 | 20 | 1 | 10
note: The field is largest at the centre, $\mu_0NI/2R$, and falls away on both sides; with $N=10$, $I=1$ A, $R=10$ cm it is 62.8 µT.
```

```ng-derive
id: derive-loop-axis
title: Derive the field on the axis of a circular loop
prompt: Use the Biot–Savart law to find the magnetic field at a point on the axis of a circular loop of radius $R$ carrying current $I$, at distance $x$ from the centre.
time: 6
check: Diagram with $d\vec l$, P, $r=\sqrt{R^2+x^2}$; note $d\vec l\perp\hat r$ | 0.5
check: $dB=\dfrac{\mu_0}{4\pi}\dfrac{I\,dl}{R^2+x^2}$ | 0.5
check: Perpendicular components cancel; axial parts $dB\sin\phi$ add, $\sin\phi=R/\sqrt{R^2+x^2}$ | 1
check: $B=\dfrac{\mu_0IR^2}{2(R^2+x^2)^{3/2}}$ along the axis | 1
```

```ng-draw
id: draw-loop-axis
title: Draw the figure for the field on a loop's axis
svg: ref: notes#ch04-loop
time: 3
```

```ng-video
id: watch-loop-axis
title: Magnetic field on the axis of a circular loop | Moving charges & magnetism | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=5r-rxd3T2L4
channel: Khan Academy India - English
note: Then close the notes and derive $B=\dfrac{\mu_0IR^2}{2(R^2+x^2)^{3/2}}$ on paper, with the figure, and put $x=0$ to get the centre.
```

```ng-numerical
id: coil-centre-field
title: Field at the centre of a flat coil
question: A flat circular coil of {{N}} turns and radius {{R}} cm carries {{I}} A. Find the field at its centre, in µT.
var: N | 10 | 100 | 10
var: R | 5 | 20 | 5
var: I | 1 | 5 | 1
answer: 2*pi*1e-7*N*I/(R/100)*1e6
unit: µT
dp: 1
tol: 2
step: $B=\dfrac{\mu_0NI}{2R}=\dfrac{4\pi\times10^{-7}\times{{N}}\times{{I}} }{2\times{{R/100}} }$ T
step: $B=$ **{{2*pi*1e-7*N*I/(R/100)*1e6:1}} µT**; $R$ is the radius, not the diameter
```

**In one breath:** On the axis of a loop the sideways parts cancel and the axial parts add to $\mu_0IR^2/2(R^2+x^2)^{3/2}$, which is $\mu_0I/2R$ at the centre.

## Arcs and bent wires

*NCERT 4.5 · Figure 4.11 · Example 4.5*

At the centre of a circular arc every element is at the same distance $R$, at right angles to $\hat r$, and pushes the field the same way. So an arc gives the same fraction of $\mu_0I/2R$ as it is of a full circle.

:::formula Field at the centre of an arc
Semicircle: $B=\dfrac{\mu_0I}{4R}$

Arc of angle $\alpha$ (radians): $B=\dfrac{\mu_0I\alpha}{4\pi R}$
:::

A **straight piece whose line passes through the point** gives nothing, because there $d\vec l$ is along $\hat r$ and $\sin\theta=0$. These two facts settle most bent-wire figures.

```ng-figure
id: ch04-arcs
title: Two bent wires, one point
svg:
<svg viewBox="0 0 350 170" role="img" aria-label="A semicircular bend in a straight wire, and two semicircles joined by straight pieces" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path class="u" d="M15,120L45,120" stroke-width="2.4"/><path class="u" d="M125,120L155,120" stroke-width="2.4"/><path class="u" d="M45,120L45.3,114.8L46.4,109.6L48,104.7L50.4,100L53.3,95.6L56.7,91.7L60.6,88.3L65,85.4L69.7,83L74.6,81.4L79.8,80.3L85,80L90.2,80.3L95.4,81.4L100.3,83L105,85.4L109.4,88.3L113.3,91.7L116.7,95.6L119.6,100L122,104.7L123.6,109.6L124.7,114.8L125,120" stroke-width="2.4"/><path class="uf" d="M34,120L25,116.2L25,123.8Z" stroke="none"/><path class="uf" d="M90,80L81,76.2L81,83.8Z" stroke="none"/><circle cx="85" cy="120" r="2.2" stroke-width="1.4" fill="currentColor"/><path d="M85,120L113,92" stroke-width="1"/><circle class="u" cx="85" cy="135" r="5" stroke-width="1.8"/><path d="M81.9,131.9L88.1,138.1M81.9,138.1L88.1,131.9" stroke-width="1.4"/><path class="u" d="M188,120L188.6,110.6L190.5,101.4L193.5,92.4L197.6,84L202.9,76.2L209.1,69.1L216.2,62.9L224,57.6L232.4,53.5L241.4,50.5L250.6,48.6L260,48L269.4,48.6L278.6,50.5L287.6,53.5L296,57.6L303.8,62.9L310.9,69.1L317.1,76.2L322.4,84L326.5,92.4L329.5,101.4L331.4,110.6L332,120" stroke-width="2.4"/><path class="u" d="M228,120L228.3,115.8L229.1,111.7L230.4,107.8L232.3,104L234.6,100.5L237.4,97.4L240.5,94.6L244,92.3L247.8,90.4L251.7,89.1L255.8,88.3L260,88L264.2,88.3L268.3,89.1L272.2,90.4L276,92.3L279.5,94.6L282.6,97.4L285.4,100.5L287.7,104L289.6,107.8L290.9,111.7L291.7,115.8L292,120" stroke-width="2.4"/><path class="u" d="M188,120L228,120" stroke-width="2.4"/><path class="u" d="M292,120L332,120" stroke-width="2.4"/><path class="uf" d="M265,48L256,44.2L256,51.8Z" stroke="none"/><path class="uf" d="M255,88L264,91.8L264,84.2Z" stroke="none"/><circle cx="260" cy="120" r="2.2" stroke-width="1.4" fill="currentColor"/><circle class="u" cx="260" cy="135" r="5" stroke-width="1.8"/><circle class="u uf" cx="260" cy="135" r="1.8" stroke-width="1.4"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="96" y="103" text-anchor="end" font-style="italic">R</text><text x="26" y="110" font-style="italic">I</text><text x="85" y="162">B = μ₀I/4R</text><text x="260" y="40">R₂</text><text x="260" y="80">R₁</text><text x="260" y="162">difference</text></g></svg>
caption: Left: only the semicircle counts, and the field at the centre is into the page. Right: the arcs carry current in opposite senses, so their fields subtract; the nearer arc wins and the field is out of the page.
part: 145, 120 | Straight lead | Points at the centre: no field there.
part: 57, 92 | Semicircle | Half of a full loop's field: μ₀I/4R.
part: 310, 70 | Outer arc | Weaker, μ₀I/4R₂, into the page.
part: 310, 120 | Radial joint | Points at the centre: no field.
```

:::skeleton Worked example: two joined semicircles
*In the right-hand figure $I=5$ A, $R_1=5$ cm and $R_2=10$ cm. Find the field at the common centre.*

Straight pieces: zero, since $d\vec l\parallel\hat r$ [½]

Arcs have opposite senses: $B=\dfrac{\mu_0I}{4}\left(\dfrac1{R_1}-\dfrac1{R_2}\right)$ [½]

$=\pi\times10^{-7}\times5\times(20-10)$

$=$ **$1.57\times10^{-5}$ T**, out of the page (the inner arc wins) [1]
:::

```ng-numerical
id: semicircle-field
title: A semicircular bend
question: A long wire carrying {{I}} A has a semicircular bend of radius {{R}} cm, and its straight parts point at the centre of the bend. Find the field at the centre, in µT.
var: I | 2 | 20 | 2
var: R | 2 | 10 | 1
answer: pi*1e-7*I/(R/100)*1e6
unit: µT
dp: 1
tol: 2
step: The straight parts give zero, because $d\vec l\parallel\hat r$
step: $B=\dfrac{\mu_0I}{4R}=\dfrac{\pi\times10^{-7}\times{{I}} }{ {{R/100}} }$ T
step: $B=$ **{{pi*1e-7*I/(R/100)*1e6:1}} µT**, half of a full loop's field
```

**In one breath:** An arc gives its fraction of a full loop's field, a semicircle $\mu_0I/4R$; a straight piece pointing at the centre gives nothing; opposite senses subtract.

## Ampère's circuital law and a long straight wire

*NCERT 4.6 · Figures 4.1, 4.12 · Exercise Q4.2–Q4.4 · Points to Ponder 1, 4*

For symmetric currents there is a shortcut, [[Ampère's circuital law|amperes-circuital-law]], like Gauss's law for charges. Take any closed loop (an "Amperian loop") and add up $\vec B\cdot d\vec l$ all the way round.

:::formula Ampère's circuital law
$\displaystyle\oint\vec B\cdot d\vec l=\mu_0I_\text{enclosed}$
:::

**Signs:** curl the fingers of your right hand the way you go round the loop; currents along the thumb are positive, the others negative. The law follows from Biot–Savart, as Gauss's law follows from Coulomb's. It holds for *any* loop with steady currents, but it *gives you $B$* only when symmetry makes $B$ constant along the loop. So it cannot find the field at the centre of a circular coil.

For an infinitely long straight wire, symmetry says $\vec B$ circles the wire and has the same size at the same distance. Choose a circle of radius $r$ round the wire: $\vec B$ is along $d\vec l$ everywhere, so $\oint\vec B\cdot d\vec l=B\times2\pi r=\mu_0I$.

```ng-figure
id: ch04-ampere
title: Wire field and parallel currents
svg:
<svg viewBox="0 0 380 180" role="img" aria-label="Field lines round a straight wire, and two parallel currents attracting" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><circle class="u" cx="90" cy="90" r="7"/><circle class="u uf" cx="90" cy="90" r="1.8"/><circle class="u" cx="90" cy="90" r="25"/><path class="uf" d="M115,90L117,94.6L113,94.6Z" stroke="none"/><path class="uf" d="M65,90L63,85.4L67,85.4Z" stroke="none"/><circle class="u" cx="90" cy="90" r="45" stroke-dasharray="4 3"/><path class="uf" d="M135,90L137,94.6L133,94.6Z" stroke="none"/><path class="uf" d="M45,90L43,85.4L47,85.4Z" stroke="none"/><circle class="u" cx="90" cy="90" r="65"/><path class="uf" d="M155,90L157,94.6L153,94.6Z" stroke="none"/><path class="uf" d="M25,90L23,85.4L27,85.4Z" stroke="none"/><path d="M250,20L250,160" stroke-width="2.2"/><path d="M330,20L330,160" stroke-width="2.2"/><path d="M250,22L252.9,28.4L247.1,28.4Z" fill="currentColor" stroke="none"/><path d="M330,22L332.9,28.4L327.1,28.4Z" fill="currentColor" stroke="none"/><path d="M256,95L284,95" stroke="#E0B400" stroke-width="2"/><path d="M284,95L278.5,97.4L278.5,92.6Z" fill="#E0B400" stroke="none"/><path d="M324,95L296,95" stroke="#E0B400" stroke-width="2"/><path d="M296,95L301.5,92.6L301.5,97.4Z" fill="#E0B400" stroke="none"/><path d="M250,140L330,140"/><path d="M330,140L326.3,141.6L326.3,138.4Z" fill="currentColor" stroke="none"/><path d="M250,140L253.7,138.4L253.7,141.6Z" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="95" y="172" font-size="11">I out of page → B anticlockwise</text><text x="140" y="52" text-anchor="start" font-size="11">Amperian loop</text><text x="244" y="40" text-anchor="end">I₁</text><text x="336" y="40" text-anchor="start">I₂</text><text x="290" y="74" font-style="italic">F</text><text x="290" y="154" font-style="italic">d</text><text x="290" y="172" font-size="11">like currents attract</text></g></svg>
caption: Left: field lines round a long straight wire are circles (right-hand thumb rule); a circle of radius r is the Amperian loop. Right: parallel currents in the same direction attract.
part: 90, 90 | Current out of the page | Field lines are circles round it.
part: 135, 90 | Amperian loop | B × 2πr = μ₀I gives B = μ₀I/2πr.
part: 250, 90 | Wire 1, current I₁ | Makes field μ₀I₁/2πd at wire 2.
part: 290, 95 | Force between the wires | μ₀I₁I₂/2πd per metre; like currents attract.
```

:::formula Field of a long straight wire
$B=\dfrac{\mu_0I}{2\pi r}$, in circles round the wire (right-hand thumb rule)
:::

Like all magnetic field lines, these circles are closed: no beginning and no end. Electric field lines start and stop on charges.

:::tip Which way does B point?
For a power line, point your right thumb along the current. Current from west to east overhead: the fingers below the line point **north**. Directions like this carry ½ to 1 mark.
:::

```ng-graph
id: wire-field-graph
title: Field round a long straight wire
x: r (cm) | 1 | 20
y: B (µT) | 0 | 200
curve: B = μ₀I/2πr | 20*I/x
slider: I | $I$ (A) | 1 | 20 | 1 | 5
note: $B\propto1/r$: twice as far, half the field. 5 A at 1 cm gives 100 µT.
```

```ng-video
id: watch-ampere-law
title: Ampere's circuital law (with examples) | Moving charges & magnetism | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=yr0RkoUHgf0
channel: Khan Academy India - English
note: Then use a circular Amperian loop to derive $B=\mu_0 I/2\pi r$ for a long straight wire, with the loop drawn.
```

```ng-numerical
id: wire-equals-earth
title: When does a wire beat the Earth's field?
question: A long straight wire carries {{I}} A. At what distance is its field equal to the Earth's field of 50 µT, so that a compass there is badly disturbed?
var: I | 5 | 50 | 5
answer: 2e-7*I/50e-6*100
unit: cm
dp: 1
tol: 2
step: $B=\dfrac{\mu_0I}{2\pi r}\Rightarrow r=\dfrac{\mu_0I}{2\pi B}=\dfrac{2\times10^{-7}\times{{I}} }{50\times10^{-6}}$ m
step: $r=$ **{{2e-7*I/50e-6*100:1}} cm**; closer than this the wire's field wins
```

**In one breath:** Ampère's law $\oint\vec B\cdot d\vec l=\mu_0I$ is most useful when $B$ is constant along the loop; for a long wire it gives $\mu_0I/2\pi r$, in closed circles.

## Inside a thick wire

*NCERT 4.6 · Figures 4.13, 4.14 · Example 4.7*

A real wire has a radius $a$, with the current spread evenly over its cross-section. What is the field *inside* the metal? Ampère's law answers it in two lines, with one question: **how much current does my loop enclose?**

```ng-figure
id: ch04-thick
title: Two loops, one thick wire
svg:
<svg viewBox="0 0 360 185" role="img" aria-label="Cross-section of a thick wire with two Amperian loops, and the graph of B against r" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><circle class="u" cx="85" cy="90" r="45" stroke-width="2.2"/><circle class="uf" cx="55" cy="75" r="1.5" stroke-width="0.5"/><circle class="uf" cx="55" cy="90" r="1.5" stroke-width="0.5"/><circle class="uf" cx="55" cy="105" r="1.5" stroke-width="0.5"/><circle class="uf" cx="70" cy="60" r="1.5" stroke-width="0.5"/><circle class="uf" cx="70" cy="75" r="1.5" stroke-width="0.5"/><circle class="uf" cx="70" cy="90" r="1.5" stroke-width="0.5"/><circle class="uf" cx="70" cy="105" r="1.5" stroke-width="0.5"/><circle class="uf" cx="70" cy="120" r="1.5" stroke-width="0.5"/><circle class="uf" cx="85" cy="60" r="1.5" stroke-width="0.5"/><circle class="uf" cx="85" cy="75" r="1.5" stroke-width="0.5"/><circle class="uf" cx="85" cy="105" r="1.5" stroke-width="0.5"/><circle class="uf" cx="85" cy="120" r="1.5" stroke-width="0.5"/><circle class="uf" cx="100" cy="60" r="1.5" stroke-width="0.5"/><circle class="uf" cx="100" cy="75" r="1.5" stroke-width="0.5"/><circle class="uf" cx="100" cy="90" r="1.5" stroke-width="0.5"/><circle class="uf" cx="100" cy="105" r="1.5" stroke-width="0.5"/><circle class="uf" cx="100" cy="120" r="1.5" stroke-width="0.5"/><circle class="uf" cx="115" cy="75" r="1.5" stroke-width="0.5"/><circle class="uf" cx="115" cy="90" r="1.5" stroke-width="0.5"/><circle class="uf" cx="115" cy="105" r="1.5" stroke-width="0.5"/><circle cx="85" cy="90" r="26" stroke-width="1.4" stroke-dasharray="4 3"/><circle cx="85" cy="90" r="66" stroke-width="1.4" stroke-dasharray="4 3"/><circle cx="85" cy="90" r="2" stroke-width="1.4" fill="currentColor"/><path d="M200,150L340,150" stroke-width="1.2"/><path d="M340,150L333,147.1L333,152.9Z" fill="currentColor" stroke="none"/><path d="M200,150L200,28" stroke-width="1.2"/><path d="M200,28L197.1,35L202.9,35Z" fill="currentColor" stroke="none"/><path class="u" d="M200,150L234,55L237.4,63.6L244.2,76.9L251,86.7L257.8,94.1L264.6,100L271.4,104.8L278.2,108.7L285,112L291.8,114.8L298.6,117.2L305.4,119.4L312.2,121.2L319,122.9L325.8,124.3L332.6,125.6" stroke-width="2.4"/><path d="M234,55L234,150" stroke-width="1" stroke-dasharray="4 3"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="85" y="176">wire, radius a</text><text x="234" y="166" font-style="italic">a</text><text x="330" y="166" font-style="italic">r</text><text x="192" y="36" text-anchor="end" font-style="italic">B</text><text x="258" y="51" text-anchor="start">μ₀I/2πa</text><text x="288" y="98" text-anchor="start">B ∝ 1/r</text></g></svg>
caption: The inner loop encloses only part of the current, the outer loop all of it. The field rises in a straight line to the surface, then falls as 1/r.
part: 59, 90 | Inner loop, r < a | Encloses only Ir²/a².
part: 19, 90 | Outer loop, r > a | Encloses the whole current I.
part: 217, 102 | Inside the wire | B grows in proportion to r.
part: 234, 55 | Surface, r = a | The largest field, μ₀I/2πa.
part: 290, 116 | Outside | B falls as 1/r, as for a thin wire.
```

**Inside** ($r<a$) the loop holds the fraction $\dfrac{\pi r^2}{\pi a^2}$ of the current:

$$B\times2\pi r=\mu_0I\,\frac{r^2}{a^2}$$

:::formula Field of a thick wire
Inside: $B=\dfrac{\mu_0Ir}{2\pi a^2}$ (zero on the axis, $B\propto r$)

Outside: $B=\dfrac{\mu_0I}{2\pi r}$ ($B\propto\dfrac1r$)
:::

Both give $\mu_0I/2\pi a$ at the surface.

```ng-graph
id: thick-wire-graph
title: B inside and outside a thick wire
x: r (mm) | 0 | 10
y: B (mT) | 0 | 4
curve: B | 0.2*I*min(x/a^2, 1/max(x,0.01))
slider: I | $I$ (A) | 5 | 40 | 5 | 20
slider: a | $a$ (mm) | 1 | 5 | 0.5 | 2
preset: Thin wire | I=20, a=1
preset: Thick wire | I=20, a=4
note: Change only $a$: the curve outside the wire does not move at all. The peak is always at the surface.
```

```ng-video
id: watch-inside-wire
title: Field due to straight wire carrying current (inside) | Moving charges & magnetism | Khan Academy
youtube: https://www.youtube.com/watch?v=I809vLGN1B8
channel: Khan Academy India - English
note: Then draw the B against r graph from memory, with the surface value written on it.
```

```ng-explain
id: same-field-twice
prompt: At one point inside a thick wire, half way to the surface, the field has a certain value. Where outside the wire is the field the same, and why?
lines: 3
answer: At r = 2a. Inside, B grows as r, so at a/2 it is half the surface value. Outside it falls as 1/r, so it is again half the surface value at 2a.
```

**In one breath:** Inside a thick wire a loop encloses only $Ir^2/a^2$, so $B\propto r$; outside, $B\propto1/r$; the field is largest at the surface.

## The solenoid

*NCERT 4.7 · Figures 4.15, 4.16 · Example 4.8 · Exercise Q4.6, Q4.8*

A long **[[solenoid]]** (a closely wound coil much longer than its radius) has a strong, uniform field inside along its axis, and almost no field outside. Ampère's law gives $B=\mu_0nI$ inside, where $n$ is the number of turns per unit length. At the board you only need this result and the qualitative picture: the solenoid's field pattern looks like that of a bar magnet.

:::formula Field inside a long solenoid
$B=\mu_0nI$, $n$ = turns per unit length (uniform, along the axis); about half this at the ends
:::

```ng-figure
id: ch04-solenoid
title: A long solenoid cut open
svg:
<svg viewBox="0 0 360 180" role="img" aria-label="Section through a long solenoid with a rectangular Amperian loop" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><circle class="u" cx="60" cy="50" r="7" stroke-width="1.8"/><circle class="u uf" cx="60" cy="50" r="1.8" stroke-width="1.4"/><circle class="u" cx="80" cy="50" r="7" stroke-width="1.8"/><circle class="u uf" cx="80" cy="50" r="1.8" stroke-width="1.4"/><circle class="u" cx="100" cy="50" r="7" stroke-width="1.8"/><circle class="u uf" cx="100" cy="50" r="1.8" stroke-width="1.4"/><circle class="u" cx="120" cy="50" r="7" stroke-width="1.8"/><circle class="u uf" cx="120" cy="50" r="1.8" stroke-width="1.4"/><circle class="u" cx="140" cy="50" r="7" stroke-width="1.8"/><circle class="u uf" cx="140" cy="50" r="1.8" stroke-width="1.4"/><circle class="u" cx="160" cy="50" r="7" stroke-width="1.8"/><circle class="u uf" cx="160" cy="50" r="1.8" stroke-width="1.4"/><circle class="u" cx="180" cy="50" r="7" stroke-width="1.8"/><circle class="u uf" cx="180" cy="50" r="1.8" stroke-width="1.4"/><circle class="u" cx="200" cy="50" r="7" stroke-width="1.8"/><circle class="u uf" cx="200" cy="50" r="1.8" stroke-width="1.4"/><circle class="u" cx="220" cy="50" r="7" stroke-width="1.8"/><circle class="u uf" cx="220" cy="50" r="1.8" stroke-width="1.4"/><circle class="u" cx="240" cy="50" r="7" stroke-width="1.8"/><circle class="u uf" cx="240" cy="50" r="1.8" stroke-width="1.4"/><circle class="u" cx="260" cy="50" r="7" stroke-width="1.8"/><circle class="u uf" cx="260" cy="50" r="1.8" stroke-width="1.4"/><circle class="u" cx="280" cy="50" r="7" stroke-width="1.8"/><circle class="u uf" cx="280" cy="50" r="1.8" stroke-width="1.4"/><circle class="u" cx="60" cy="130" r="7" stroke-width="1.8"/><path d="M55.7,125.7L64.3,134.3M55.7,134.3L64.3,125.7" stroke-width="1.4"/><circle class="u" cx="80" cy="130" r="7" stroke-width="1.8"/><path d="M75.7,125.7L84.3,134.3M75.7,134.3L84.3,125.7" stroke-width="1.4"/><circle class="u" cx="100" cy="130" r="7" stroke-width="1.8"/><path d="M95.7,125.7L104.3,134.3M95.7,134.3L104.3,125.7" stroke-width="1.4"/><circle class="u" cx="120" cy="130" r="7" stroke-width="1.8"/><path d="M115.7,125.7L124.3,134.3M115.7,134.3L124.3,125.7" stroke-width="1.4"/><circle class="u" cx="140" cy="130" r="7" stroke-width="1.8"/><path d="M135.7,125.7L144.3,134.3M135.7,134.3L144.3,125.7" stroke-width="1.4"/><circle class="u" cx="160" cy="130" r="7" stroke-width="1.8"/><path d="M155.7,125.7L164.3,134.3M155.7,134.3L164.3,125.7" stroke-width="1.4"/><circle class="u" cx="180" cy="130" r="7" stroke-width="1.8"/><path d="M175.7,125.7L184.3,134.3M175.7,134.3L184.3,125.7" stroke-width="1.4"/><circle class="u" cx="200" cy="130" r="7" stroke-width="1.8"/><path d="M195.7,125.7L204.3,134.3M195.7,134.3L204.3,125.7" stroke-width="1.4"/><circle class="u" cx="220" cy="130" r="7" stroke-width="1.8"/><path d="M215.7,125.7L224.3,134.3M215.7,134.3L224.3,125.7" stroke-width="1.4"/><circle class="u" cx="240" cy="130" r="7" stroke-width="1.8"/><path d="M235.7,125.7L244.3,134.3M235.7,134.3L244.3,125.7" stroke-width="1.4"/><circle class="u" cx="260" cy="130" r="7" stroke-width="1.8"/><path d="M255.7,125.7L264.3,134.3M255.7,134.3L264.3,125.7" stroke-width="1.4"/><circle class="u" cx="280" cy="130" r="7" stroke-width="1.8"/><path d="M275.7,125.7L284.3,134.3M275.7,134.3L284.3,125.7" stroke-width="1.4"/><path d="M40,72L322,72" stroke-width="1.3"/><path d="M322,72L315,69.1L315,74.9Z" fill="currentColor" stroke="none"/><path class="u" d="M40,90L322,90" stroke-width="2"/><path class="uf" d="M322,90L315,87.1L315,92.9Z" stroke="none"/><path d="M40,108L322,108" stroke-width="1.3"/><path d="M322,108L315,105.1L315,110.9Z" fill="currentColor" stroke="none"/><path d="M128,90L212,90L212,24L128,24Z" stroke="#E0B400" stroke-width="2.4" stroke-dasharray="6 3"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="170" y="16" font-style="italic">h</text><text x="138" y="86">a</text><text x="202" y="86">b</text><text x="220" y="24" text-anchor="start">c</text><text x="120" y="24" text-anchor="end">d</text><text x="340" y="95" font-weight="bold">B</text><text x="180" y="162">dots: current out · crosses: current in</text></g></svg>
caption: Current comes out of the page in the top wires and goes in at the bottom. Between two neighbouring turns the fields cancel; inside, all the turns push the same way.
part: 70, 90 | Field inside | Uniform, along the axis: μ₀nI.
part: 170, 90 | Side ab of the loop | The only side that counts: B × h.
part: 150, 24 | Side cd, outside | The field there is almost zero.
part: 300, 50 | Turns | n per metre; the loop encloses nh of them.
```

Where does the formula come from? Take the rectangle $abcd$. Outside the field is almost zero, and the two short sides are at right angles to it, so only $ab$ counts: $Bh=\mu_0(nh)I$. The proof is not asked, but it shows why the **radius does not appear**.

:::tip Count every layer
If a solenoid has several layers of winding, they all push the same way: $n=\dfrac{\text{total turns, all layers}}{\text{length}}$. The length is that of the solenoid, not of the wire.
:::

<aside class="side-note"><b>Side note:</b> The main magnet of an MRI scanner is a large superconducting solenoid with 1.5 T or 3 T inside the bore, tens of thousands of times the Earth's field of about 50 µT. From $B=\mu_0nI$, 3 T needs $nI\approx2.4\times10^6$ ampere-turns per metre, a current that only superconducting wire can carry for years without heating. A steel object near the bore is pulled in hard, so every patient is checked for metal before a scan.</aside>

```ng-numerical
id: solenoid-layers
title: A solenoid with several layers
question: A solenoid {{l}} cm long has {{k}} layers of {{N}} turns each and carries {{I}} A. Find the field near its centre, in mT.
var: l | 40 | 100 | 10
var: k | 2 | 5 | 1
var: N | 200 | 500 | 50
var: I | 1 | 8 | 1
let: n = k*N/(l/100)
answer: 4*pi*1e-7*n*I*1000
unit: mT
dp: 2
tol: 2
step: $n=\dfrac{ {{k}}\times{{N}} }{ {{l/100}} }={{n:0}}$ turns per metre
step: $B=\mu_0nI=4\pi\times10^{-7}\times{{n:0}}\times{{I}}$ T
step: $B=$ **{{4*pi*1e-7*n*I*1000:2}} mT**; the diameter is not needed
```

**In one breath:** A long solenoid has a strong uniform field $\mu_0nI$ along its axis and almost none outside; $n$ counts the turns of all layers per metre, and the radius does not matter.

## Force between two parallel currents and the ampere

*NCERT 4.8 · Figure 4.17 · Example 4.9 · Exercise Q4.7 · Points to Ponder 2*

Two parallel wires a distance $d$ apart carry currents $I_1$ and $I_2$. Wire 1 makes a field $B_1=\mu_0I_1/2\pi d$ at wire 2, and a length $L$ of wire 2 feels a force $I_2LB_1$.

:::formula Force between parallel currents
$\dfrac{F}{L}=\dfrac{\mu_0I_1I_2}{2\pi d}$ (newtons per metre)

Currents in the same direction attract; in opposite directions they repel.
:::

Wire 1 pulls wire 2 exactly as hard as wire 2 pulls wire 1, even when the currents are different: Newton's third law.

NCERT uses this to define the [[ampere]]: one ampere is the current which, flowing in two infinitely long, straight, parallel wires of negligible cross-section one metre apart in vacuum, produces between them a force of $2\times10^{-7}$ N per metre of length.

<aside class="side-note"><b>Side note:</b> Since 2019 the SI fixes the ampere through the charge of the electron instead. In your answer give the definition above: it is the one in the NCERT book.</aside>

**A loop beside a wire.** Now put a square loop near the long wire. Take its sides one at a time.

```ng-figure
id: ch04-side
title: Net force on a loop beside a wire
svg:
<svg viewBox="0 0 330 190" role="img" aria-label="A square loop beside a long straight wire: near side attracted, far side repelled" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path class="u" d="M60,15L60,175" stroke-width="3"/><path class="uf" d="M60,15L55.8,25L64.2,25Z" stroke="none"/><path d="M130,55L230,55L230,145L130,145Z" stroke-width="2.2"/><path d="M130,92L126.2,101L133.8,101Z" fill="currentColor" stroke="none"/><path d="M230,108L233.8,99L226.2,99Z" fill="currentColor" stroke="none"/><path d="M186,55L177,51.2L177,58.8Z" fill="currentColor" stroke="none"/><path d="M174,145L183,148.8L183,141.2Z" fill="currentColor" stroke="none"/><path d="M126,75L84,75" stroke="#E0B400" stroke-width="2.2"/><path d="M84,75L91,77.9L91,72.1Z" fill="#E0B400" stroke="none"/><path d="M234,75L258,75" stroke="#E0B400" stroke-width="2.2"/><path d="M258,75L251,72.1L251,77.9Z" fill="#E0B400" stroke="none"/><path d="M180,50L180,28" stroke-width="1.2"/><path d="M180,28L177.1,35L182.9,35Z" fill="currentColor" stroke="none"/><path d="M180,150L180,172" stroke-width="1.2"/><path d="M180,172L182.9,165L177.1,165Z" fill="currentColor" stroke="none"/><path d="M60,125L130,125" stroke-width="1"/><path d="M130,125L125,122.9L125,127.1Z" fill="currentColor" stroke="none"/><path d="M60,125L65,127.1L65,122.9Z" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="48" y="30" text-anchor="end">I₁</text><text x="145" y="105" text-anchor="start">I₂</text><text x="104" y="66">large</text><text x="262" y="68" text-anchor="start">small</text><text x="95" y="142" font-style="italic">d</text><text x="188" y="32" text-anchor="start" font-size="12">cancel</text><text x="188" y="176" text-anchor="start" font-size="12">cancel</text></g></svg>
caption: The near side is attracted, the far side repelled. The near side is in a stronger field, so the loop is pulled towards the wire.
part: 60, 100 | Long wire, I₁ | Its field is weaker farther away.
part: 130, 120 | Near side | Current the same way as I₁: strongly attracted.
part: 230, 125 | Far side | Opposite current: weakly repelled.
part: 210, 55 | Top and bottom sides | Equal and opposite forces: they cancel.
```

For a square of side $L$ whose near side is at distance $d$:

:::formula Loop beside a long wire
$F=\dfrac{\mu_0I_1I_2L}{2\pi}\left(\dfrac1d-\dfrac1{d+L}\right)$
:::

This field is not uniform, so a closed loop *can* feel a net force here.

:::tip Like currents attract
For charges, like repels. For currents, like (parallel) currents **attract**. Students mix the two up under exam pressure.
:::

```ng-numerical
id: parallel-wire-force
title: Force between two parallel wires
question: Two long parallel wires {{d}} cm apart carry {{I1}} A and {{I2}} A in the same direction. Find the force per metre between them.
var: I1 | 1 | 10 | 1
var: I2 | 1 | 10 | 1
var: d | 2 | 20 | 2
answer: 2e-7*I1*I2/(d/100)
unit: N/m
step: $\dfrac FL=\dfrac{\mu_0I_1I_2}{2\pi d}=\dfrac{2\times10^{-7}\times{{I1}}\times{{I2}} }{ {{d/100}} }$
step: $\dfrac FL=$ **{{2e-7*I1*I2/(d/100)}} N/m**, attractive (same direction)
```

```ng-mnemonic
id: currents-are-friends
title: Do parallel currents attract or repel?
trick: **"Ek hi disha, pakke dost"** (same direction, close friends)
meaning: Currents in the **same** direction **attract**; opposite currents repel.
meaning: It is the reverse of charges, where like charges repel.
prompt: Do two parallel wires carrying current in the same direction attract or repel?
```

**In one breath:** Parallel wires exert $\mu_0I_1I_2/2\pi d$ per metre on each other; same-direction currents attract, and this force defines the ampere.

## Torque on a current loop: the magnetic dipole

*NCERT 4.9.1 · Figures 4.18, 4.19 · Examples 4.10, 4.11 · Exercise Q4.9, Q4.13*

Put a rectangular loop (sides $a$ and $b$, $N$ turns) carrying current $I$ in a uniform field $\vec B$. The forces on opposite sides are equal and opposite, so the **net force is zero**. But the two sides of length $b$, which stay perpendicular to the field, get forces $F=IbB$ along different lines, and these form a [[couple]].

```ng-figure
id: ch04-torque
title: The loop seen from its edge
svg:
<svg viewBox="0 0 340 225" role="img" aria-label="A current loop seen from its edge in a uniform field" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M123.7,46L206.3,164" stroke-width="2.6"/><path d="M20,30L320,30" stroke-width="1"/><path d="M320,30L314,27.5L314,32.5Z" fill="currentColor" stroke="none"/><path d="M20,180L320,180" stroke-width="1"/><path d="M320,180L314,177.5L314,182.5Z" fill="currentColor" stroke="none"/><circle class="u" cx="123.7" cy="46" r="8" stroke-width="1.8"/><circle class="u uf" cx="123.7" cy="46" r="1.8" stroke-width="1.4"/><circle class="u" cx="206.3" cy="164" r="8" stroke-width="1.8"/><path d="M201.3,159L211.3,168.9M201.3,168.9L211.3,159" stroke-width="1.4"/><path d="M123.7,37L123.7,4" stroke="#E0B400" stroke-width="2.2"/><path d="M123.7,4L120.8,11L126.6,11Z" fill="#E0B400" stroke="none"/><path d="M206.3,173L206.3,206" stroke="#E0B400" stroke-width="2.2"/><path d="M206.3,206L209.2,199L203.4,199Z" fill="#E0B400" stroke="none"/><path class="u" d="M165,105L237.1,54.5" stroke-width="2"/><path class="uf" d="M237.1,54.5L229.7,56.1L233,60.9Z" stroke="none"/><path d="M165,105L265,105" stroke-width="1" stroke-dasharray="4 3"/><path d="M201,105L200.9,101.9L200.5,98.7L199.8,95.7L198.8,92.7L197.6,89.8L196.2,87L194.5,84.4" stroke-width="1"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="332" y="34" font-weight="bold">B</text><text x="115.7" y="18" text-anchor="end" font-style="italic">F</text><text x="214.3" y="198" text-anchor="start" font-style="italic">F</text><text x="242" y="52.2" text-anchor="start" font-weight="bold">m</text><text x="209" y="96" text-anchor="start" font-style="italic">θ</text><text x="175" y="147" text-anchor="end" font-style="italic">a</text></g></svg>
caption: The two sides of length b are seen end-on. Their forces are equal and opposite but not in one line, so they turn the loop until m points along B.
part: 124, 46 | Side with current out | Force IbB upwards.
part: 206, 164 | Side with current in | Force IbB downwards.
part: 219, 67 | Magnetic moment m | Along the normal to the loop.
part: 188, 105 | Angle θ | Between B and the normal, not the plane.
```

Let $\theta$ be the angle between the field and the *normal* to the loop. The two forces are then $a\sin\theta$ apart, so the torque is $IbB\times a\sin\theta$. With $ab=A$ and $N$ turns, $\tau=NIAB\sin\theta$. It is largest when the plane of the loop lies along the field, and zero when the loop faces it.

This looks exactly like the electric dipole: define the loop's **[[magnetic dipole moment|magnetic-dipole-moment]]**, and the [[torque]] takes the same form $\vec m\times\vec B$.

:::formula Magnetic moment and torque of a loop
$\vec m=NI\vec A$ (direction by the right-hand thumb rule; unit A m²)

$\vec\tau=\vec m\times\vec B$, $\tau=NIAB\sin\theta$; potential energy $U=-\vec m\cdot\vec B$
:::

The formula has no shape in it. A flat coil of any outline with the same $N$, $I$ and $A$ feels the same torque. So with a **fixed length of wire** the best shape is the one with the largest area: a circle beats a square by the factor $\dfrac4\pi\approx1.27$.

```ng-derive
id: derive-torque
title: Derive the torque on a rectangular loop
prompt: A rectangular loop of sides $a$ and $b$ carries current $I$ in a uniform field $\vec B$. Derive the torque on it when its normal makes an angle $\theta$ with the field, and write it in vector form.
time: 6
check: Diagram of the loop with the forces on the two sides of length $b$ | 0.5
check: Forces on the other two sides are equal, opposite and along the axis, so they cancel | 0.5
check: $F_1=F_2=IbB$, a couple with arm $a\sin\theta$ | 1
check: $\tau=IabB\sin\theta=IAB\sin\theta$, so $\vec\tau=\vec m\times\vec B$ with $\vec m=I\vec A$ | 1
```

```ng-video
id: watch-torque
title: Torque acting on current loops | Moving charges & magnetism | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=hJxCLn4HNQ4
channel: Khan Academy India - English
note: Then draw the loop edge-on, mark the two forces and the arm $a\sin\theta$, and write the torque.
```

```ng-numerical
id: torque-on-coil
title: Torque on a square coil
question: A square coil of side {{a}} cm and {{N}} turns carries {{I}} A in a uniform field of {{B}} T. The normal to the coil makes {{th}}° with the field. Find the torque.
var: a | 2 | 6 | 1
var: N | 50 | 200 | 50
var: I | 0.1 | 1 | 0.1
var: B | 0.1 | 0.5 | 0.1
var: th | 30 | 90 | 30
let: A = (a/100)^2
answer: N*I*A*B*sin(th*pi/180)
unit: N m
tol: 2
step: $A=({{a/100}})^2={{A}}$ m²
step: $\tau=NIAB\sin\theta={{N}}\times{{I}}\times{{A}}\times{{B}}\times\sin{{th}}^\circ$
step: $\tau=$ **{{N*I*A*B*sin(th*pi/180)}} N m**; $\theta$ is measured from the normal, so a coil whose plane lies along $\vec B$ has $\theta=90^\circ$ and the largest torque
```

**In one breath:** In a uniform field a current loop feels no net force but a torque $\vec m\times\vec B$ with $m=NIA$; $\theta$ is measured from the normal, and only the area matters, not the shape.

## The current loop as a small magnet

*NCERT 4.9.2 · Figure 4.10 · Example 4.11*

```ng-figure
id: ch04-lines
title: Field lines of a current loop
svg:
<svg viewBox="0 0 340 220" role="img" aria-label="Computed field lines of a current loop seen from the side" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M170,101.6L177.6,101.4L185.2,100.6L192.6,99.4L200.1,97.7L207.4,95.7L214.6,93.4L221.8,90.7L228.8,87.9L235.7,84.8L242.6,81.5L249.3,78L256,74.3L262.5,70.5L269,66.5L275.4,62.3L281.6,58L287.8,53.6L293.9,49L299.9,44.3L305.8,39.5L311.5,34.6L317.2,29.6L322.8,24.4L328.3,19.2L333.7,13.8" stroke-width="1.3"/><path d="M170,101.6L162.4,101.4L154.8,100.6L147.4,99.4L139.9,97.7L132.6,95.7L125.4,93.4L118.2,90.7L111.2,87.9L104.3,84.8L97.4,81.5L90.7,78L84,74.3L77.5,70.5L71,66.5L64.6,62.3L58.4,58L52.2,53.6L46.1,49L40.1,44.3L34.2,39.5L28.5,34.6L22.8,29.6L17.2,24.4L11.7,19.2L6.3,13.8" stroke-width="1.3"/><path d="M170,118.4L177.6,118.6L185.2,119.4L192.6,120.6L200.1,122.3L207.4,124.3L214.6,126.6L221.8,129.3L228.8,132.1L235.7,135.2L242.6,138.5L249.3,142L256,145.7L262.5,149.5L269,153.5L275.4,157.7L281.6,162L287.8,166.4L293.9,171L299.9,175.7L305.8,180.5L311.5,185.4L317.2,190.4L322.8,195.6L328.3,200.8L333.7,206.2" stroke-width="1.3"/><path d="M170,118.4L162.4,118.6L154.8,119.4L147.4,120.6L139.9,122.3L132.6,124.3L125.4,126.6L118.2,129.3L111.2,132.1L104.3,135.2L97.4,138.5L90.7,142L84,145.7L77.5,149.5L71,153.5L64.6,157.7L58.4,162L52.2,166.4L46.1,171L40.1,175.7L34.2,180.5L28.5,185.4L22.8,190.4L17.2,195.6L11.7,200.8L6.3,206.2" stroke-width="1.3"/><path d="M170,92.9L177.6,92.2L184.9,90.3L191.9,87.4L198.4,83.5L204.4,78.8L209.9,73.6L214.9,67.8L219.3,61.7L223.2,55.2L226.6,48.3L229.4,41.3L231.6,34L233.2,26.6L234.2,19L234.7,11.5L234.5,3.9" stroke-width="1.3"/><path d="M170,92.9L162.4,92.2L155.1,90.3L148.1,87.4L141.6,83.5L135.6,78.8L130.1,73.6L125.1,67.8L120.7,61.7L116.8,55.2L113.4,48.3L110.6,41.3L108.4,34L106.8,26.6L105.8,19L105.3,11.5L105.5,3.9" stroke-width="1.3"/><path d="M170,127.1L177.6,127.8L184.9,129.7L191.9,132.6L198.4,136.5L204.4,141.2L209.9,146.4L214.9,152.2L219.3,158.3L223.2,164.8L226.6,171.7L229.4,178.7L231.6,186L233.2,193.4L234.2,201L234.7,208.5L234.5,216.1" stroke-width="1.3"/><path d="M170,127.1L162.4,127.8L155.1,129.7L148.1,132.6L141.6,136.5L135.6,141.2L130.1,146.4L125.1,152.2L120.7,158.3L116.8,164.8L113.4,171.7L110.6,178.7L108.4,186L106.8,193.4L105.8,201L105.3,208.5L105.5,216.1" stroke-width="1.3"/><path d="M170,84.2L176,83.2L181.4,80.4L185.8,76.2L188.9,71.1L190.8,65.3L191.3,59.3L190.5,53.3L188.2,47.6L184.6,42.7L179.9,39L174.2,36.8L169.7,36.3" stroke-width="1.3"/><path d="M170,84.2L164,83.2L158.6,80.4L154.2,76.2L151.1,71.1L149.2,65.3L148.7,59.3L149.5,53.3L151.8,47.6L155.4,42.7L160.1,39L165.8,36.8L170.3,36.3" stroke-width="1.3"/><path d="M170,135.8L176,136.8L181.4,139.6L185.8,143.8L188.9,148.9L190.8,154.7L191.3,160.7L190.5,166.7L188.2,172.4L184.6,177.3L179.9,181L174.2,183.2L169.7,183.7" stroke-width="1.3"/><path d="M170,135.8L164,136.8L158.6,139.6L154.2,143.8L151.1,148.9L149.2,154.7L148.7,160.7L149.5,166.7L151.8,172.4L155.4,177.3L160.1,181L165.8,183.2L170.3,183.7" stroke-width="1.3"/><path d="M258.6,72.8L250,73.9L253.4,79.7Z" fill="currentColor" stroke="none"/><path d="M84,74.3L78.8,67.4L75.4,73.2Z" fill="currentColor" stroke="none"/><path d="M258.6,147.2L253.4,140.3L250,146.1Z" fill="currentColor" stroke="none"/><path d="M84,145.7L75.4,146.8L78.8,152.6Z" fill="currentColor" stroke="none"/><path d="M224.6,52.5L218,58L223.9,61.1Z" fill="currentColor" stroke="none"/><path d="M116.8,55.2L116.1,46.5L110.1,49.6Z" fill="currentColor" stroke="none"/><path d="M224.6,167.5L223.9,158.9L218,162Z" fill="currentColor" stroke="none"/><path d="M116.8,164.8L110.1,170.4L116.1,173.5Z" fill="currentColor" stroke="none"/><path class="u" d="M30,110L318,110" stroke-width="2"/><path class="uf" d="M318,110L311,107.1L311,112.9Z" stroke="none"/><circle class="u" cx="170" cy="72" r="7" stroke-width="1.8"/><circle class="u uf" cx="170" cy="72" r="1.8" stroke-width="1.4"/><circle class="u" cx="170" cy="148" r="7" stroke-width="1.8"/><path d="M165.7,143.7L174.3,152.3M165.7,152.3L174.3,143.7" stroke-width="1.4"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="326" y="102" font-weight="bold">m</text><text x="250" y="100" font-weight="bold">N</text><text x="90" y="100" font-weight="bold">S</text></g></svg>
caption: The loop is cut by the page: current comes out at the top and goes in at the bottom. The lines leave on the right and return on the left, as for a short bar magnet.
part: 170, 72 | Current out of the page | The lines go anticlockwise round it.
part: 170, 148 | Current into the page | The lines go clockwise round it.
part: 285, 110 | North side | Lines leave here; m points this way.
part: 50, 110 | South side | Lines come back in here.
```

Go far along the axis, $x\gg R$. The $R^2$ in $(R^2+x^2)^{3/2}$ no longer matters, and with $m=I\pi R^2$ the field of the loop becomes simple:

:::formula Far field of a current loop
On the axis: $B=\dfrac{\mu_0}{4\pi}\dfrac{2m}{x^3}$

In the plane of the loop: $B=\dfrac{\mu_0}{4\pi}\dfrac{m}{x^3}$
:::

These are the [[electric dipole|electric-dipole]] formulas of Ch 1 with $p\to m$ and $\dfrac1{\varepsilon_0}\to\mu_0$. So from far away **a current loop is a magnetic dipole**. There is one deep difference: an electric dipole can be pulled apart into two charges, but a single magnetic pole has never been found.

**Which way does it settle?** The torque turns the loop until $\vec m$ points along $\vec B$. This is [[stable equilibrium|stable-equilibrium]], where $U=-mB$ is lowest. With $\vec m$ opposite to $\vec B$ the torque is also zero, but the smallest push turns it right round.

An electron going round a nucleus is a tiny current loop too. Its current is $e/T=ev/2\pi r$ and its area $\pi r^2$, so its magnetic moment is $\mu_l=evr/2$. Writing the [[angular momentum|angular-momentum]] as $l=m_evr$ gives $\mu_l=\frac{e}{2m_e}l$. With Bohr's $l=nh/2\pi$, the smallest value ($n=1$) is the **[[Bohr magneton|bohr-magneton]]**, $\mu_B=\frac{eh}{4\pi m_e}=9.27\times10^{-24}$ A m².

<aside class="side-note"><b>Side note:</b> The orbiting electron's moment is not in the current NCERT chapter. Older papers asked for the proof.</aside>

```ng-explain
id: loop-on-a-table
prompt: A coil carrying a current lies flat on a smooth table. Can any uniform magnetic field make it spin about the vertical axis like a top? Give the reason.
lines: 3
answer: No. The torque m × B is always at right angles to m, and m is vertical here. So the torque is always horizontal: it can tip the coil up, never spin it about the vertical.
```

**In one breath:** Far away a loop's field is $\frac{\mu_0}{4\pi}\frac{2m}{x^3}$ on the axis, just like a dipole; free to turn, it settles with $\vec m$ along $\vec B$; single magnetic poles have never been found.

## The moving coil galvanometer

*NCERT 4.10 · Figures 4.20–4.22 · Exercise Q4.10*

A [[galvanometer]] detects and measures small currents using that torque. A rectangular coil of $N$ turns, on a soft-iron core, can turn between concave pole pieces of a magnet. A spring (or suspension fibre) provides a restoring torque $k\phi$ when the coil turns through angle $\phi$.

```ng-figure
id: ch04-mcg
title: Moving coil galvanometer
svg:
<svg viewBox="0 0 340 195" role="img" aria-label="Moving coil galvanometer: concave pole pieces and soft iron core give a radial field" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path class="u" d="M40,40 L110,40 A60,60 0 0 0 110,160 L40,160 Z"/><path class="u" d="M300,40 L230,40 A60,60 0 0 1 230,160 L300,160 Z"/><circle cx="170" cy="100" r="34"/><path d="M121.9,64.2L141.1,78.5"/><path d="M141.1,78.5L137.2,77.6L139.2,75Z" fill="currentColor" stroke="none"/><path d="M198.9,78.5L218.1,64.2"/><path d="M218.1,64.2L216.2,67.7L214.2,65Z" fill="currentColor" stroke="none"/><path d="M113,81.1L135.8,88.7"/><path d="M135.8,88.7L131.8,89.1L132.9,86Z" fill="currentColor" stroke="none"/><path d="M204.2,88.7L227,81.1"/><path d="M227,81.1L224,83.8L223,80.7Z" fill="currentColor" stroke="none"/><path d="M110,100L134,100"/><path d="M134,100L130.3,101.6L130.3,98.4Z" fill="currentColor" stroke="none"/><path d="M206,100L230,100"/><path d="M230,100L226.3,101.6L226.3,98.4Z" fill="currentColor" stroke="none"/><path d="M113,118.9L135.8,111.3"/><path d="M135.8,111.3L132.9,114L131.8,110.9Z" fill="currentColor" stroke="none"/><path d="M204.2,111.3L227,118.9"/><path d="M227,118.9L223,119.3L224,116.2Z" fill="currentColor" stroke="none"/><path d="M121.9,135.8L141.1,121.5"/><path d="M141.1,121.5L139.2,125L137.2,122.4Z" fill="currentColor" stroke="none"/><path d="M198.9,121.5L218.1,135.8"/><path d="M218.1,135.8L214.2,135L216.2,132.3Z" fill="currentColor" stroke="none"/><path d="M122,70L122,130" stroke="#E0B400" stroke-width="3"/><path d="M218,70L218,130" stroke="#E0B400" stroke-width="3"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="70" y="104" font-weight="bold">N</text><text x="270" y="104" font-weight="bold">S</text><text x="170" y="116" font-size="11">soft iron</text><text x="122" y="62" font-size="11">coil</text><text x="170" y="188" font-size="11">radial field: B ∥ plane of coil in every position</text></g></svg>
caption: Concave pole pieces and a soft-iron core make the field radial, so the plane of the coil is always along B and the torque NIAB does not depend on the angle.
part: 70, 100 | Concave N pole | Shaped to make the field radial.
part: 270, 100 | Concave S pole | Radial field: coil plane always along B.
part: 170, 86 | Soft-iron core | Makes the field radial and stronger.
part: 122, 100 | Coil side | Deflecting torque NIAB, balanced by kφ.
```

The concave poles and the iron core make the field **radial**: whichever way the coil turns, its plane stays along the field lines, so $\sin\theta=1$ and the deflecting torque is simply $NIAB$. The [[soft-iron|soft-iron]] core also makes the field stronger. In equilibrium the deflecting torque equals the restoring torque.

:::formula Galvanometer
$NIAB=k\phi\Rightarrow\phi=\dfrac{NAB}{k}I$ (deflection proportional to current)

Current sensitivity $\dfrac{\phi}{I}=\dfrac{NAB}{k}$;   voltage sensitivity $\dfrac{\phi}{V}=\dfrac{NAB}{kG}$ ($G$ = coil resistance)
:::

Doubling the number of turns doubles the [[current sensitivity|current-sensitivity]], but it also doubles the coil's resistance, so the voltage sensitivity stays the same. A larger area, a stronger field or a softer spring (smaller $k$) raises both.

With its zero in mid-scale it also shows which way a current flows.

A galvanometer is converted into an **[[ammeter]]** by connecting a small resistance ([[shunt]]) in parallel, so most of the current bypasses the coil. It becomes a **[[voltmeter]]** with a large resistance in series, so it draws very little current.

:::formula Conversion to ammeter and voltmeter
Ammeter (range $I$): shunt $S=\dfrac{I_gG}{I-I_g}$ in parallel

Voltmeter (range $V$): series resistance $R=\dfrac{V}{I_g}-G$
:::

:::skeleton Worked example: making an ammeter
*A galvanometer of resistance 15 Ω gives full-scale deflection at 4 mA. What shunt converts it into an ammeter of range 6 A?*

$S=\dfrac{I_gG}{I-I_g}$ [½]

$=\dfrac{4\times10^{-3}\times15}{6-0.004}\approx$ **$1.0\times10^{-2}$ Ω, in parallel** [½]
:::

:::tip Ideal meters
An ideal ammeter has zero resistance and an ideal voltmeter infinite resistance, so neither disturbs the circuit. A shunt goes in parallel; a voltmeter resistance goes in series.
:::

```ng-steps
id: galvanometer-working
title: How a moving coil galvanometer measures current
step: Current $I$ flows through the coil of $N$ turns, area $A$, in the radial field $B$.
step: The two vertical sides feel equal and opposite forces: a **deflecting torque** $NIAB$ (the radial field keeps $\sin\theta=1$).
step: As the coil turns, the spring twists and gives a **restoring torque** $k\phi$.
step: The coil stops where they balance: $NIAB=k\phi$, so $\phi=\dfrac{NAB}{k}I$ and the pointer reading is proportional to the current.
```

```ng-video
id: watch-galvanometer
title: Moving coil galvanometer working | Moving charges & magnetism | Class 12 | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=EZ4qUCY0Tg4
channel: Khan Academy India - English
note: Then draw and label the galvanometer (coil, radial field, soft-iron core, spring, pointer) and write $NIAB=k\phi$.
```

```ng-numerical
id: shunt-resistance
title: Converting a galvanometer into an ammeter
question: A galvanometer of resistance {{G}} Ω gives full-scale deflection at {{Ig}} mA. What shunt converts it into an ammeter of range {{I}} A?
var: G | 10 | 100 | 10
var: Ig | 1 | 10 | 1
var: I | 1 | 10 | 1
answer: Ig*1e-3*G/(I - Ig*1e-3)
unit: Ω
step: $S=\dfrac{I_gG}{I-I_g}=\dfrac{ {{Ig}}\times10^{-3}\times{{G}} }{ {{I}}-{{Ig/1000}} }$
step: $S=$ **{{Ig*1e-3*G/(I - Ig*1e-3)}} Ω**, connected in parallel
```

```ng-compare
id: ammeter-vs-voltmeter
title: Ammeter vs voltmeter from a galvanometer
cols: Ammeter | Voltmeter
row: Extra resistance | small shunt $S=\dfrac{I_gG}{I-I_g}$ | large $R=\dfrac{V}{I_g}-G$
row: Connected to the galvanometer | in parallel | in series
row: Connected in the circuit | in series | in parallel
row: Ideal resistance | zero | infinite
```

```ng-mnemonic
id: ammeter-shunt
title: Where does the extra resistance go?
trick: **"Ammeter ko chhota shunt, Voltmeter ko bada resistor"**
meaning: Ammeter: a **small** resistance in **parallel** (shunt).
meaning: Voltmeter: a **large** resistance in **series**.
prompt: How is a galvanometer converted into an ammeter and into a voltmeter?
```

```ng-derive
id: derive-galvanometer
title: Theory of the moving coil galvanometer
prompt: Explain the principle of a moving coil galvanometer, why the field is made radial, and obtain its current sensitivity.
time: 6
check: Labelled diagram: coil, concave pole pieces, soft-iron core, spring | 1
check: Radial field keeps the coil's plane along B, so deflecting torque $=NIAB$ | 1
check: Balance with restoring torque: $NIAB=k\phi$ | 0.5
check: Current sensitivity $\dfrac{\phi}{I}=\dfrac{NAB}{k}$ | 0.5
```

```ng-draw
id: draw-galvanometer
title: Draw the moving coil galvanometer (top view)
svg: ref: notes#ch04-mcg
time: 3
```

**In one breath:** A radial field makes the galvanometer's deflection proportional to current ($NIAB=k\phi$); a small parallel shunt makes an ammeter, a large series resistance a voltmeter.

## Does the meter change the reading?

*NCERT 4.10 · Figures 4.21–4.23 · Example 4.12*

A meter becomes part of the circuit. A good one hardly disturbs it.

```ng-figure
id: ch04-meters
title: Two ways to change a galvanometer
svg:
<svg viewBox="0 0 345 150" role="img" aria-label="A galvanometer with a shunt in parallel, and with a large resistance in series" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M10,50L46,50" stroke-width="1.4"/><path d="M46,50L46,100" stroke-width="1.4"/><path d="M46,50L76,50" stroke-width="1.4"/><circle class="u" cx="90" cy="50" r="14" stroke-width="2"/><path d="M104,50L134,50" stroke-width="1.4"/><path d="M134,50L134,100" stroke-width="1.4"/><path d="M134,50L165,50" stroke-width="1.4"/><path d="M46,100L60,100" stroke-width="1.4"/><path d="M60,100L77,100L79.1,95L83.5,105L87.8,95L92.1,105L96.5,95L100.8,105L103,100L120,100" stroke-width="1.6"/><path d="M120,100L134,100" stroke-width="1.4"/><path d="M28,50L20,46.6L20,53.4Z" fill="currentColor" stroke="none"/><path d="M195,50L206,50" stroke-width="1.4"/><circle class="u" cx="220" cy="50" r="14" stroke-width="2"/><path d="M234,50L254,50" stroke-width="1.4"/><path d="M254,50L267,50L269.1,45L273.5,55L277.8,45L282.1,55L286.5,45L290.8,55L293,50L306,50" stroke-width="1.6"/><path d="M306,50L335,50" stroke-width="1.4"/><path d="M203,50L195,46.6L195,53.4Z" fill="currentColor" stroke="none"/><path d="M197,95L333,95" stroke-width="1"/><path d="M333,95L328,92.9L328,97.1Z" fill="currentColor" stroke="none"/><path d="M197,95L202,97.1L202,92.9Z" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="90" y="55">G</text><text x="220" y="55">G</text><text x="18" y="42" font-style="italic">I</text><text x="62" y="42" font-size="12">Ig</text><text x="98" y="122">small S</text><text x="294" y="38">large R</text><text x="265" y="88" font-style="italic">V</text><text x="90" y="143" font-weight="bold">ammeter</text><text x="265" y="143" font-weight="bold">voltmeter</text></g></svg>
caption: The shunt lets most of the current go round the coil. The series resistance keeps the current through the coil small.
part: 110, 50 | Coil branch | Carries only the small current Ig.
part: 60, 100 | Shunt S | Carries the rest, I − Ig.
part: 250, 50 | Series resistance R | V = Ig(R + G) at full scale.
```

**Ammeter.** A 6 V cell drives 1.00 A through a 6 Ω resistor. Try to measure it with three meters in series:

```ng-fill
id: three-ammeters
title: Which meter tells the truth?
cols: Meter | Its resistance | Reading
row: bare galvanometer | 54 Ω | [[0.10 A]]
row: with a 0.06 Ω shunt | [[about 0.06 Ω]] | 0.99 A
row: ideal ammeter | 0 | [[1.00 A]]
```

The bare galvanometer *changed* the current it was asked to measure.

**Voltmeter.** It goes in parallel and must draw very little current: its resistance should be at least about a hundred times that of the part it is placed across. After the conversion the scale is marked again ([[calibrated|calibrate]]) so that it reads amperes or volts directly.

:::tip Two resistances to keep apart
The resistance you *add* and the resistance of the *finished meter* are different. Ammeter: $\dfrac{GS}{G+S}$, slightly less than $S$. Voltmeter: $R+G$.
:::

```ng-numerical
id: voltmeter-loading
title: A voltmeter that reads too low
question: Two 1 kΩ resistors in series are joined across a 6 V battery, so each has 3 V. What does a voltmeter of resistance {{r}} kΩ read across one of them?
var: r | 1 | 50 | 1
let: p = r/(1+r)
answer: 6*p/(1+p)
unit: V
dp: 2
tol: 2
step: Voltmeter and resistor in parallel: $\dfrac{1\times{{r}} }{1+{{r}} }={{p:3}}$ kΩ
step: Reading $=6\times\dfrac{ {{p:3}} }{1+{{p:3}} }=$ **{{6*p/(1+p):2}} V** instead of 3 V
step: The larger the voltmeter's resistance, the closer it comes to 3 V
```

**In one breath:** An ammeter must have a very small resistance and a voltmeter a very large one, or the meter changes the very current or voltage it is meant to read.

# Ch 12 · Atoms

What does an atom look like inside? One experiment, Rutherford's [[alpha-particle|alpha-particle]] scattering, showed a tiny dense nucleus with almost nothing round it. By the laws of the day such an atom should collapse at once, giving out a smear of light. It does neither. Bohr's answer was that an atom may have only certain energies. That gives the picture to carry through the chapter: ***an energy ladder***. For almost any question, ask which rung the electron is on, and how big the jump is.

*Read beside the book:* [NCERT Physics Part II, Chapter 12](https://ncert.nic.in/textbook.php?leph2=4-6). The line in italics under each heading says where the idea sits in the book.

:::tip You need from earlier
- **Coulomb's law and potential energy of two charges** (Ch 1, 2): $U=\dfrac{1}{4\pi\varepsilon_0}\dfrac{q_1q_2}{r}$.
- **Circular motion and angular momentum** (Class 11): $mv^2/r$ and $L=mvr$.
- **Photon energy and de Broglie wavelength** (Ch 11): $E=h\nu$, $\lambda=h/mv$.
:::

## Two pictures of the atom

*NCERT 12.1 · Exercise Q12.1 · Point to Ponder 1*

By 1897 the [[electron]] was known, and it was the same in every element. Atoms are neutral, so somewhere inside there must be an equal positive charge. Where?

J. J. Thomson (1898) spread it out: a ball of positive charge with electrons sitting in it like seeds in a watermelon. Rutherford (1911) squeezed it into a point at the centre, the **[[nucleus]]**, and sent the electrons round it.

```ng-figure
id: ch12-models
title: Two pictures of the same atom
svg:
<svg viewBox="0 0 344 182" role="img" aria-label="Thomson atom: positive charge spread through a ball with electrons inside. Rutherford atom: tiny nucleus with electrons going round it" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="86" cy="86" r="58" class="uf" fill="currentColor" fill-opacity="0.16"/><circle cx="86" cy="86" r="58" /><circle cx="86" cy="86" r="4" fill="currentColor" stroke="none"/><circle cx="117.9" cy="74.4" r="4" fill="currentColor" stroke="none"/><circle cx="84.8" cy="52" r="4" fill="currentColor" stroke="none"/><circle cx="53.3" cy="76.6" r="4" fill="currentColor" stroke="none"/><circle cx="67" cy="114.2" r="4" fill="currentColor" stroke="none"/><circle cx="106.9" cy="112.8" r="4" fill="currentColor" stroke="none"/><circle cx="258" cy="86" r="58" stroke-dasharray="3 4" stroke-width="1"/><ellipse cx="258" cy="86" rx="54" ry="19" transform="rotate(20 258 86)" stroke-width="1"/><ellipse cx="258" cy="86" rx="54" ry="19" transform="rotate(80 258 86)" stroke-width="1"/><ellipse cx="258" cy="86" rx="54" ry="19" transform="rotate(140 258 86)" stroke-width="1"/><circle cx="258" cy="86" r="4.5" fill="#E0B400" stroke="none"/><circle cx="308.7" cy="104.5" r="4" fill="currentColor" stroke="none"/><circle cx="240.5" cy="41.6" r="4" fill="currentColor" stroke="none"/><circle cx="283.6" cy="87.8" r="4" fill="currentColor" stroke="none"/><text x="86" y="168" text-anchor="middle" fill="currentColor" stroke="none">Thomson, 1898</text><text x="258" y="168" text-anchor="middle" fill="currentColor" stroke="none">Rutherford, 1911</text></svg>
caption: Both atoms are the same size, about 10⁻¹⁰ m. The difference is where the positive charge and the mass are. The nucleus is drawn thousands of times too big.
part: 128, 112 | Positive charge spread out | It fills the whole ball, and so does the mass.
part: 86, 52 | Electrons at rest | Each sits where the forces on it balance.
part: 258, 86 | Nucleus | All the positive charge and nearly all the mass.
part: 309, 68 | Electrons in orbit | A net force always pulls them inwards.
```

Both atoms have the same size and the same charges. They fail in different ways. Thomson's electrons can rest in balance, but his atom cannot turn back an alpha particle. Rutherford's electrons are always being pulled inwards, so they must keep moving, and that turns out to be his problem.

```ng-fill
id: thomson-or-rutherford
title: Whose atom is it?
cols: Statement about the atom | Model
row: Electrons can sit in stable balance | [[Thomson]]
row: Mass spread almost evenly through the atom | [[Thomson]]
row: Electrons always feel a net force | [[Rutherford]]
row: Doomed to collapse by classical physics | [[Rutherford]]
row: About 10⁻¹⁰ m across | [[both]]
row: The positive part has most of the mass | [[both]]
```

**In one breath:** Thomson spread the positive charge through the atom; Rutherford put it, with nearly all the mass, in a tiny nucleus. The size of the atom is the same in both.

## Alpha-particle scattering and the nuclear atom

*NCERT 12.2 · Figures 12.1 to 12.3*

To see inside an atom, Rutherford suggested throwing something at it. Hans Geiger and the student Ernst Marsden did the work between 1909 and 1913. Their bullets were alpha particles (helium nuclei, charge $+2e$) of 5.5 [[MeV|electron-volt]] from a bismuth source.

```ng-figure
id: ch12-setup
title: The Geiger–Marsden experiment
svg:
<svg viewBox="0 0 344 162" role="img" aria-label="Alpha particles from a source in lead pass a slit and hit a thin gold foil; a screen and microscope swing round to count them at each angle" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="12" y="78" width="52" height="56" class="uf" fill="currentColor" fill-opacity="0.25"/><rect x="30" y="102" width="34" height="8" style="fill:var(--bg,#fff)" fill="none" stroke-width="1"/><circle cx="34" cy="106" r="4" fill="#E0B400" stroke="none"/><rect x="88" y="78" width="8" height="24" class="uf" fill="currentColor" fill-opacity="0.25"/><rect x="88" y="110" width="8" height="24" class="uf" fill="currentColor" fill-opacity="0.25"/><path stroke="#E0B400" stroke-width="2.2"  d="M66,106L169,106"/><path fill="#E0B400" stroke="none" d="M176,106L169,109.2L169,102.8Z"/><path stroke="#E0B400" stroke-width="3" d="M182,80L182,132"/><path stroke="#E0B400" stroke-width="1.8"  d="M186,106L311,106"/><path fill="#E0B400" stroke="none" d="M318,106L311,109.2L311,102.8Z"/><path stroke-dasharray="3 4" stroke-width="1" d="M273.8,154.8L277,148.3L279.7,141.6L282,134.7L283.7,127.6L285,120.5L285.7,113.3L286,106L285.7,98.7L285,91.5L283.7,84.4L282,77.3L279.7,70.4L277,63.7L273.8,57.2L270.2,50.9L266.1,44.9L261.7,39.2L256.8,33.8L251.6,28.7L246,24L240.2,19.8L234,15.9L227.6,12.5L221,9.6L214.1,7.1L207.2,5.1L200.1,3.6L192.9,2.6L185.6,2.1L178.4,2.1L171.1,2.6L163.9,3.6L156.8,5.1L149.9,7.1L143,9.6L136.4,12.5L130,15.9L123.8,19.8L118,24L112.4,28.7L107.2,33.8"/><path class="u" stroke-width="1.8"  d="M184.7,103L230.8,51.8"/><path class="uf" fill="currentColor" stroke="none" d="M235.5,46.5L233.2,53.9L228.5,49.6Z"/><path stroke-width="3.4" d="M249.2,50.8L229.9,33.4"/><path class="uf" fill="currentColor" fill-opacity="0.25" d="M248.8,42.3L270.2,18.5L259.8,9.2L238.4,32.9Z"/><path class="u" stroke-width="1.2"  d="M178,100L143.3,56.3"/><path class="uf" fill="currentColor" stroke="none" d="M138.9,50.8L145.8,54.3L140.7,58.3Z"/><path d="M216,106A34,34 0 0 0 204.8,80.7" stroke-width="1"/><text x="226" y="92" text-anchor="start" fill="currentColor" stroke="none" font-size="15">θ</text><text x="38" y="152" text-anchor="middle" fill="currentColor" stroke="none">source</text><text x="182" y="152" text-anchor="middle" fill="currentColor" stroke="none">gold foil</text><text x="262" y="122" text-anchor="middle" fill="currentColor" stroke="none">most</text></svg>
caption: Seen from above. The foil is only 2.1 × 10⁻⁷ m thick. The detector swings round it, and everything sits in a vacuum so that air does not stop the beam.
part: 24, 90 | Lead block | Lets alpha particles out in one direction only.
part: 92, 122 | Lead slit | Trims them to a narrow beam.
part: 182, 72 | Gold foil | So thin that each particle is scattered at most once.
part: 258, 24 | Screen and microscope | Zinc sulphide gives a tiny flash for each alpha particle.
part: 141, 56 | Scattered backwards | About 1 in 8000 come back by more than 90°.
```

Each alpha particle that reached the zinc sulphide screen made a faint flash, a **[[scintillation]]**, and somebody sat in the dark counting them. The results:

- Most went straight through, or turned by only a degree or so.
- Only about 0.14% turned by more than 1°.
- About 1 in 8000 turned by more than 90°, and a few came almost straight back.

```ng-figure
id: ch12-counts
title: How many come out at each angle
svg:
<svg viewBox="0 0 344 216" role="img" aria-label="Number of alpha particles against scattering angle on a scale of powers of ten: over one hundred thousand at 15 degrees, about thirty at 150 degrees, never zero" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path  stroke-width="1.6"  d="M52,172L327,172"/><path fill="currentColor" stroke="none" d="M334,172L327,175.2L327,168.8Z"/><path  stroke-width="1.6"  d="M52,172L52,21"/><path fill="currentColor" stroke="none" d="M52,14L55.2,21L48.8,21Z"/><path  d="M48,172L52,172"/><text x="44" y="176" text-anchor="end" fill="currentColor" stroke="none" font-size="11.5">10</text><path  d="M48,141L52,141"/><text x="44" y="145" text-anchor="end" fill="currentColor" stroke="none" font-size="11.5">100</text><path  d="M48,110L52,110"/><text x="44" y="114" text-anchor="end" fill="currentColor" stroke="none" font-size="11.5">1000</text><path  d="M48,79L52,79"/><text x="44" y="83" text-anchor="end" fill="currentColor" stroke="none" font-size="11.5">10 000</text><path  d="M48,48L52,48"/><text x="44" y="52" text-anchor="end" fill="currentColor" stroke="none" font-size="11.5">100 000</text><path  d="M52,172L52,176"/><text x="52" y="190" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">0°</text><path  d="M119.5,172L119.5,176"/><text x="119.5" y="190" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">45°</text><path  d="M187,172L187,176"/><text x="187" y="190" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">90°</text><path  d="M254.5,172L254.5,176"/><text x="254.5" y="190" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">135°</text><path  d="M322,172L322,176"/><text x="322" y="190" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">180°</text><path class="u" stroke-width="2.2" d="M73.6,45.9L78.1,56L82.6,64.5L87.1,71.8L91.6,78.2L96.1,83.9L100.6,89L105.1,93.6L109.6,97.9L114.1,101.8L118.6,105.3L123.1,108.7L127.6,111.8L132.1,114.7L136.6,117.4L141.1,119.9L145.6,122.3L150.1,124.6L154.6,126.7L159.1,128.8L163.6,130.7L168.1,132.5L172.6,134.2L177.1,135.8L181.6,137.3L186.1,138.8L190.6,140.2L195.1,141.5L199.6,142.8L204.1,144L208.6,145.1L213.1,146.1L217.6,147.1L222.1,148.1L226.6,149L231.1,149.8L235.6,150.6L240.1,151.4L244.6,152.1L249.1,152.8L253.6,153.4L258.1,153.9L262.6,154.5L267.1,155L271.6,155.4L276.1,155.8L280.6,156.2L285.1,156.5L289.6,156.8L294.1,157L298.6,157.3L303.1,157.4L307.6,157.6L312.1,157.7L316.6,157.7L321.1,157.8L322,157.8"/><circle cx="74.5" cy="44.3" r="3.6" fill="#E0B400" stroke="none"/><circle cx="85.8" cy="65.5" r="3.6" fill="#E0B400" stroke="none"/><circle cx="97" cy="82.3" r="3.6" fill="#E0B400" stroke="none"/><circle cx="108.2" cy="93.9" r="3.6" fill="#E0B400" stroke="none"/><circle cx="119.5" cy="105.1" r="3.6" fill="#E0B400" stroke="none"/><circle cx="142" cy="120" r="3.6" fill="#E0B400" stroke="none"/><circle cx="164.5" cy="130.9" r="3.6" fill="#E0B400" stroke="none"/><circle cx="209.5" cy="145.9" r="3.6" fill="#E0B400" stroke="none"/><circle cx="232" cy="149.8" r="3.6" fill="#E0B400" stroke="none"/><circle cx="254.5" cy="152.4" r="3.6" fill="#E0B400" stroke="none"/><circle cx="277" cy="155.9" r="3.6" fill="#E0B400" stroke="none"/><text x="150" y="26" text-anchor="start" fill="currentColor" stroke="none">number counted</text><text x="332" y="208" text-anchor="end" fill="currentColor" stroke="none">scattering angle θ</text><path stroke-width="0.8" stroke-dasharray="2 3" d="M146,22L58,22"/></svg>
caption: Each step up is ten times more. Dots: Geiger and Marsden’s counts for gold (published 1913). Curve: what a tiny nucleus should give.
part: 94, 56 | Small angles | Over 100 000 in the time that gives 33 at 150°.
part: 277, 140 | Large angles | Few, but never zero: only a nucleus can do this.
```

Rutherford said it was as if you had fired a shell at tissue paper and it came back and hit you. A charge spread through the whole atom has a weak field everywhere. To throw an alpha particle back, the field must be enormous, so the charge must be packed into a tiny space; and whatever holds it must be heavy, or it would be knocked away. Electrons are far too light to matter: an alpha particle is over 7000 times heavier.

```ng-video
id: watch-backstage-gold
title: Rutherford Gold Foil Experiment - Backstage Science
youtube: https://www.youtube.com/watch?v=XBqHkraf8iE
channel: BackstageScience
note: Then draw the apparatus from memory: source, slit, foil, detector, vacuum. Mark the scattering angle.
```

```ng-steps
id: alpha-scattering-steps
title: From observation to the nuclear atom
step: **Most** alpha particles pass straight through the gold foil → the atom is mostly **empty space**.
step: **A few** are deflected through large angles → there is a strong repelling charge somewhere in the atom.
step: About **1 in 8000** bounces back (beyond 90°) → that positive charge and nearly all the mass are packed into a tiny **nucleus**.
step: Only a particle aimed almost head-on (small impact parameter) gets close enough to be turned back.
```

```ng-fill
id: what-if-foil
title: What would you change your mind about?
cols: If the result had been… | It would mean…
row: no particle ever turned by more than 1° | [[the charge is spread out (Thomson)]]
row: half the particles bounced back | [[the nucleus fills much of the atom]]
row: a thicker foil | [[more are scattered, some of them twice]]
```

**In one breath:** Most alpha particles pass straight through gold foil and a very few bounce back, so the atom is mostly empty with a tiny, heavy, positive nucleus.

## The impact parameter decides the angle

*NCERT 12.2.1 · Figure 12.4*

All the particles in the beam have the same energy, yet they come out at every angle. What differs is their aim. The **[[impact parameter|impact-parameter]]** $b$ is the perpendicular distance from the nucleus to the line along which the particle first moves.

```ng-figure
id: ch12-scatter
title: Alpha-particle scattering paths
svg:
<svg viewBox="0 0 400 200" role="img" aria-label="Alpha particle trajectories near a nucleus for different impact parameters" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M15,30L15.2,30L17.2,30L19.2,30L21.2,30L23.2,30L25.2,30L27.2,30L29.2,30L31.2,30L33.2,30L35.2,30L37.2,30L39.1,30L41.1,30L43.1,30L45.1,29.9L47.1,29.9L49,29.9L51,29.9L53,29.9L55,29.9L56.9,29.9L58.9,29.9L60.9,29.9L62.8,29.8L64.8,29.8L66.7,29.8L68.7,29.8L70.7,29.8L72.6,29.8L74.6,29.8L76.5,29.7L78.5,29.7L80.4,29.7L82.3,29.7L84.3,29.6L86.2,29.6L88.2,29.6L90.1,29.6L92,29.5L94,29.5L95.9,29.5L97.8,29.4L99.7,29.4L101.6,29.4L103.6,29.3L105.5,29.3L107.4,29.3L109.3,29.2L111.2,29.2L113.1,29.1L115,29.1L116.9,29L118.8,29L120.7,28.9L122.5,28.9L124.4,28.8L126.3,28.7L128.2,28.7L130,28.6L131.9,28.6L133.8,28.5L135.6,28.4L137.5,28.3L139.3,28.3L141.2,28.2L143,28.1L144.9,28L146.7,27.9L148.5,27.8L150.3,27.7L152.2,27.6L154,27.5L155.8,27.4L157.6,27.3L159.4,27.1L161.2,27L163,26.9L164.8,26.7L166.6,26.6L168.4,26.5L170.1,26.3L171.9,26.1L173.7,26L175.4,25.8L177.2,25.6L178.9,25.4L180.7,25.3L182.4,25.1L184.2,24.9L185.9,24.6L187.6,24.4L189.4,24.2L191.1,24L192.8,23.7L194.5,23.5L196.2,23.2L197.9,22.9L199.6,22.6L201.3,22.4L203,22.1L204.7,21.8L206.4,21.4L208.1,21.1L209.7,20.8L211.4,20.4L213.1,20.1L214.8,19.7L216.4,19.3L218.1,18.9L219.8,18.5L221.5,18.1L223.1,17.7L224.8,17.3L226.5,16.9L228.1,16.4L229.8,16L231.4,15.5L233.1,15L234.8,14.5L236.4,14L238.1,13.5L239.8,13L241.4,12.5L243.1,12L244.8,11.4L246.5,10.9L248.1,10.3L249.8,9.8L251.5,9.2L253.2,8.6L254.8,8L256.5,7.4L258.2,6.8L259.9,6.2L261.6,5.6L263.3,5L263.5,4.9" stroke-width="1.5"/><path d="M90,30L85.4,32L85.4,28Z" fill="currentColor" stroke="none"/><path d="M15,60L15.2,60L17.2,60L19.2,60L21.2,60L23.2,60L25.2,60L27.2,60L29.2,60L31.2,60L33.2,60L35.2,60L37.2,60L39.1,60L41.1,60L43.1,60L45.1,60L47,60L49,60L51,59.9L53,59.9L54.9,59.9L56.9,59.9L58.9,59.9L60.8,59.9L62.8,59.9L64.7,59.9L66.7,59.9L68.6,59.9L70.6,59.9L72.5,59.9L74.5,59.8L76.4,59.8L78.4,59.8L80.3,59.8L82.2,59.8L84.2,59.8L86.1,59.7L88,59.7L89.9,59.7L91.8,59.7L93.8,59.7L95.7,59.7L97.6,59.6L99.5,59.6L101.4,59.6L103.3,59.6L105.2,59.5L107.1,59.5L109,59.5L110.9,59.4L112.7,59.4L114.6,59.4L116.5,59.3L118.3,59.3L120.2,59.3L122.1,59.2L123.9,59.2L125.8,59.1L127.6,59.1L129.4,59.1L131.3,59L133.1,59L134.9,58.9L136.7,58.8L138.5,58.8L140.3,58.7L142.1,58.7L143.9,58.6L145.7,58.5L147.5,58.4L149.3,58.4L151,58.3L152.8,58.2L154.5,58.1L156.3,58L158,57.9L159.7,57.8L161.4,57.7L163.1,57.6L164.8,57.5L166.5,57.3L168.2,57.2L169.9,57.1L171.5,56.9L173.2,56.8L174.8,56.6L176.4,56.4L178,56.2L179.6,56L181.2,55.8L182.8,55.6L184.4,55.4L185.9,55.2L187.5,54.9L189,54.7L190.5,54.4L192,54.1L193.5,53.8L195,53.5L196.5,53.2L197.9,52.8L199.4,52.5L200.8,52.1L202.2,51.7L203.7,51.2L205.1,50.8L206.5,50.3L207.8,49.9L209.2,49.4L210.6,48.8L211.9,48.3L213.3,47.7L214.6,47.1L216,46.5L217.3,45.9L218.6,45.2L219.9,44.6L221.3,43.9L222.6,43.2L223.9,42.4L225.2,41.7L226.5,40.9L227.8,40.1L229.1,39.3L230.4,38.5L231.7,37.6L233,36.7L234.3,35.8L235.6,34.9L236.9,34L238.3,33.1L239.6,32.2L240.9,31.2L242.2,30.2L243.5,29.2L244.8,28.2L246.2,27.2L247.5,26.2L248.8,25.1L250.2,24.1L251.5,23L252.8,22L254.2,20.9L255.5,19.8L256.9,18.7L258.2,17.6L259.6,16.5L260.9,15.4L262.3,14.2L263.6,13.1L265,11.9L266.4,10.8L267.7,9.6L269.1,8.5L270.5,7.3L271.9,6.1L273.2,4.9L273.2,4.9" stroke-width="1.5"/><path d="M90,60L85.4,62L85.4,58Z" fill="currentColor" stroke="none"/><path d="M15,82L15.2,82L17.2,82L19.2,82L21.2,82L23.2,82L25.2,82L27.2,82L29.2,82L31.2,82L33.2,82L35.2,82L37.2,82L39.1,82L41.1,82L43.1,82L45.1,82L47,82L49,82L51,82L52.9,82L54.9,82L56.9,82L58.8,82L60.8,82L62.7,82L64.7,81.9L66.7,81.9L68.6,81.9L70.5,81.9L72.5,81.9L74.4,81.9L76.4,81.9L78.3,81.9L80.2,81.9L82.2,81.9L84.1,81.9L86,81.9L87.9,81.9L89.9,81.9L91.8,81.9L93.7,81.8L95.6,81.8L97.5,81.8L99.4,81.8L101.3,81.8L103.2,81.8L105.1,81.8L106.9,81.8L108.8,81.7L110.7,81.7L112.6,81.7L114.4,81.7L116.3,81.7L118.1,81.7L120,81.6L121.8,81.6L123.7,81.6L125.5,81.6L127.3,81.6L129.2,81.5L131,81.5L132.8,81.5L134.6,81.5L136.4,81.4L138.2,81.4L139.9,81.4L141.7,81.3L143.5,81.3L145.2,81.3L147,81.2L148.7,81.2L150.4,81.1L152.1,81.1L153.9,81L155.6,81L157.2,80.9L158.9,80.9L160.6,80.8L162.2,80.8L163.9,80.7L165.5,80.6L167.1,80.6L168.7,80.5L170.2,80.4L171.8,80.3L173.4,80.2L174.9,80.1L176.4,80L177.9,79.9L179.3,79.7L180.8,79.6L182.2,79.5L183.6,79.3L185,79.2L186.3,79L187.7,78.8L189,78.6L190.2,78.4L191.5,78.2L192.7,77.9L193.9,77.6L195,77.3L196.1,77L197.2,76.7L198.2,76.4L199.3,76L200.2,75.6L201.2,75.1L202.1,74.7L203,74.2L203.8,73.6L204.6,73.1L205.4,72.5L206.1,71.8L206.8,71.1L207.5,70.4L208.1,69.7L208.7,68.9L209.3,68L209.9,67.2L210.4,66.2L210.9,65.3L211.4,64.3L211.9,63.3L212.3,62.2L212.8,61.1L213.2,60L213.6,58.8L214,57.6L214.4,56.4L214.8,55.1L215.1,53.8L215.5,52.5L215.8,51.2L216.2,49.8L216.5,48.4L216.8,47L217.1,45.6L217.5,44.1L217.8,42.6L218.1,41.1L218.4,39.6L218.7,38.1L219,36.5L219.3,34.9L219.6,33.4L219.9,31.8L220.1,30.2L220.4,28.5L220.7,26.9L221,25.2L221.3,23.6L221.6,21.9L221.8,20.2L222.1,18.5L222.4,16.8L222.7,15.1L222.9,13.4L223.2,11.6L223.5,9.9L223.8,8.2L224,6.4L224.3,4.8" stroke="#E0B400" stroke-width="1.5"/><path d="M90,82L85.4,84L85.4,80Z" fill="#E0B400" stroke="none"/><path d="M15,93L15.2,93L17.2,93L19.2,93L21.2,93L23.2,93L25.2,93L27.2,93L29.2,93L31.2,93L33.2,93L35.2,93L37.2,93L39.1,93L41.1,93L43.1,93L45.1,93L47,93L49,93L51,93L52.9,93L54.9,93L56.9,93L58.8,93L60.8,93L62.7,93L64.7,93L66.6,93L68.6,93L70.5,93L72.5,93L74.4,93L76.4,93L78.3,93L80.2,93L82.2,93L84.1,93L86,93L87.9,92.9L89.8,92.9L91.7,92.9L93.7,92.9L95.6,92.9L97.5,92.9L99.4,92.9L101.3,92.9L103.1,92.9L105,92.9L106.9,92.9L108.8,92.9L110.7,92.9L112.5,92.9L114.4,92.9L116.2,92.9L118.1,92.9L119.9,92.9L121.8,92.9L123.6,92.8L125.4,92.8L127.3,92.8L129.1,92.8L130.9,92.8L132.7,92.8L134.5,92.8L136.3,92.8L138.1,92.8L139.8,92.8L141.6,92.7L143.4,92.7L145.1,92.7L146.8,92.7L148.6,92.7L150.3,92.7L152,92.6L153.7,92.6L155.4,92.6L157,92.6L158.7,92.6L160.4,92.5L162,92.5L163.6,92.5L165.2,92.4L166.8,92.4L168.4,92.4L169.9,92.3L171.5,92.3L173,92.3L174.5,92.2L175.9,92.2L177.4,92.1L178.8,92.1L180.2,92L181.6,92L182.9,91.9L184.3,91.8L185.6,91.8L186.8,91.7L188,91.6L189.2,91.5L190.4,91.4L191.5,91.3L192.5,91.1L193.5,91L194.5,90.9L195.4,90.7L196.3,90.5L197.1,90.4L197.9,90.2L198.6,89.9L199.2,89.7L199.8,89.4L200.3,89.2L200.8,88.8L201.2,88.5L201.5,88.2L201.8,87.8L202,87.4L202.1,86.9L202.2,86.4L202.2,85.9L202.1,85.4L202,84.8L201.8,84.2L201.6,83.6L201.3,83L200.9,82.3L200.5,81.5L200.1,80.8L199.6,80L199.1,79.2L198.5,78.4L197.9,77.5L197.2,76.6L196.6,75.7L195.8,74.8L195.1,73.8L194.3,72.8L193.5,71.8L192.7,70.8L191.9,69.8L191,68.7L190.1,67.6L189.2,66.5L188.2,65.4L187.3,64.3L186.3,63.2L185.3,62L184.4,60.9L183.3,59.7L182.3,58.5L181.3,57.3L180.2,56.1L179.2,54.9L178.1,53.7L177,52.4L175.9,51.2L174.8,49.9L173.7,48.7L172.6,47.4L171.5,46.1L170.3,44.8L169.2,43.5L168,42.2L166.9,40.9L165.7,39.6L164.5,38.3L163.4,37L162.2,35.6L161,34.3L159.8,33L158.6,31.6L157.4,30.3L156.2,28.9L155,27.6L153.8,26.2L152.5,24.8L151.3,23.5L150.1,22.1L148.8,20.7L147.6,19.3L146.4,18L145.1,16.6L143.9,15.2L142.6,13.8L141.4,12.4L140.1,11L138.8,9.6L137.6,8.2L136.3,6.8L135,5.3L134.7,5" stroke="#E0B400" stroke-width="1.5"/><path d="M90,93L85.4,95L85.4,91Z" fill="#E0B400" stroke="none"/><path d="M15,100L194,100" stroke-width="1.5"/><path d="M120,100L115.4,102L115.4,98Z" fill="currentColor" stroke="none"/><path d="M194,104L40,104" stroke="#E0B400" stroke-width="1.5"/><path d="M60,104L64.6,102L64.6,106Z" fill="#E0B400" stroke="none"/><circle class="u uf" cx="230" cy="100" r="4.5"/><path d="M150,30L150,100"/><path d="M150,100L148.4,96.3L151.6,96.3Z" fill="currentColor" stroke="none"/><path d="M150,30L151.6,33.7L148.4,33.7Z" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text class="uf" x="238" y="118" text-anchor="start" font-size="12.5">nucleus</text><text x="145" y="70" text-anchor="end" font-style="italic">b</text></g></svg>
caption: Alpha particles passing far from the nucleus are hardly deflected; those aimed nearly head-on (small impact parameter b) are scattered through large angles, and a head-on one bounces straight back.
part: 258, 82 | Nucleus | Tiny, dense, positively charged.
part: 172, 46 | Impact parameter b | Large b: small deflection.
part: 100, 104 | Head-on particle | b = 0: bounces straight back (180°).
```

A large $b$ means a weak push and a small turn. A small $b$ means a strong push and a large turn. For $b=0$ (a head-on hit) the particle stops and returns: $\theta=180^\circ$. A beam cannot be aimed at one nucleus, so it contains every value of $b$, and the counts at each angle show how rarely a small $b$ happens.

```ng-draw
id: draw-scattering
title: Sketch alpha-particle paths near a nucleus
svg: ref: notes#ch12-scatter
time: 3
```

```ng-fill
id: aim-and-angle
title: Aim and angle
cols: Impact parameter | Scattering angle
row: Large (about the size of the atom) | [[nearly 0°]]
row: Smaller | [[larger]]
row: Zero | [[180°]]
row: Same small b, but a faster particle | [[smaller: it has less time near the nucleus]]
```

**In one breath:** The nearer the aim is to the nucleus, the larger the angle; head-on means 180°. Few come straight back because few are aimed that well.

## How empty is an atom?

*NCERT 12.2, 12.2.1 · Example 12.1 · Exercise Q12.2*

The nucleus is about $10^{-15}$ to $10^{-14}$ m across; the atom is about $10^{-10}$ m. So the atom is 10 000 to 100 000 times wider. The Solar System is crowded by comparison: the Earth's orbit is only about 200 times the radius of the Sun.

```ng-video
id: watch-rutherford
title: Rutherford scattering experiment | Middle school physics | Khan Academy
youtube: https://www.youtube.com/watch?v=CpF5evgsKYg
channel: Khan Academy India - English
note: Then draw the gold-foil set-up and three alpha paths (straight, slightly bent, bounced back) and write what each tells you.
```

```ng-fill
id: atom-scale-model
title: Take the atom to be 10⁵ times wider than its nucleus
cols: Make the nucleus as big as… | The atom is then
row: a mustard seed, 2 mm | [[200 m across]]
row: a cricket ball, 7 cm | [[7 km across]]
row: the Sun, radius 7 × 10⁸ m | [[radius 7 × 10¹³ m, over 400 times the Earth’s orbit]]
```

Now change the target. A gold nucleus is about 50 times heavier than an alpha particle and hardly moves. A hydrogen nucleus is four times *lighter*. A heavy ball that hits a light one cannot bounce back; it only pushes on.

```ng-explain
id: solid-hydrogen-target
prompt: Suppose the gold foil is replaced by a thin sheet of solid hydrogen. In three lines, say what would be seen and why.
lines: 3
answer: No alpha particle would bounce back. A hydrogen nucleus (a proton) is about four times lighter than an alpha particle, so even in a head-on collision the alpha particle keeps moving forward and the proton is knocked ahead. The nucleus also has a charge of only +e, so its push is much weaker than that of gold (+79e).
```

<aside class="side-note"><b>Side note:</b> An alpha particle is stopped by a sheet of paper or the dead outer layer of skin, so alpha sources outside the body do little harm. Breathed in (radon gas in badly ventilated rooms), an alpha emitter dumps all its energy into a few cells of lung tissue, which is why radon is a cause of lung cancer.</aside>

**In one breath:** An atom is up to a hundred thousand times wider than its nucleus. A target nucleus must be heavier than the alpha particle to throw it back.

## How close can an alpha particle get?

*NCERT 12.2.1 · Example 12.2*

Take a head-on particle and follow its energy. Far away it is all kinetic. As it climbs towards the positive nucleus it slows, and the [[potential energy|potential-energy]] grows. The particle stops where all of $K$ has become potential energy: the **distance of closest approach** $r_0$.

```ng-figure
id: ch12-approach
title: Kinetic energy turns into potential energy
svg:
<svg viewBox="0 0 344 196" role="img" aria-label="An alpha particle at three distances from a gold nucleus: its kinetic energy shrinks and the potential energy grows; at r0 it is all potential" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="300" cy="150" r="6" fill="#E0B400" stroke="none"/><path stroke-width="1" stroke-dasharray="4 4" d="M20,150L290,150"/><circle cx="53" cy="150" r="4.5" fill="currentColor" stroke="none"/><rect x="42" y="47" width="22" height="55.2" class="uf" fill="currentColor" fill-opacity="0.45" stroke-width="1"/><rect x="42" y="102.2" width="22" height="29.8" fill="#E0B400" fill-opacity="0.55" stroke-width="1"/><circle cx="127.1" cy="150" r="4.5" fill="currentColor" stroke="none"/><rect x="116.1" y="47" width="22" height="42.5" class="uf" fill="currentColor" fill-opacity="0.45" stroke-width="1"/><rect x="116.1" y="89.5" width="22" height="42.5" fill="#E0B400" fill-opacity="0.55" stroke-width="1"/><circle cx="213.6" cy="150" r="4.5" fill="currentColor" stroke="none"/><rect x="202.6" y="47" width="22" height="85" fill="#E0B400" fill-opacity="0.55" stroke-width="1"/><path  stroke-width="1.8"  d="M62,150L78,150"/><path fill="currentColor" stroke="none" d="M85,150L78,153.2L78,146.8Z"/><path  stroke-width="1.8"  d="M136.1,150L144.1,150"/><path fill="currentColor" stroke="none" d="M151.1,150L144.1,153.2L144.1,146.8Z"/><path stroke-width="1" d="M213.6,160L213.6,176"/><path stroke-width="1" d="M300,160L300,176"/><path stroke-width="1" d="M213.6,170L300,170"/><text x="256.8" y="186" text-anchor="middle" fill="currentColor" stroke="none" font-size="15">r₀</text><text x="300" y="136" text-anchor="middle" fill="currentColor" stroke="none">nucleus</text><text x="213.6" y="36" text-anchor="middle" fill="currentColor" stroke="none">stops</text><text x="20" y="186" text-anchor="start" fill="currentColor" stroke="none">5 MeV alpha</text></svg>
caption: The bar is always 5 MeV tall. At 91 fm half of it is potential energy; at 45.5 fm all of it is, and the particle stops and turns back.
part: 53, 66 | Kinetic energy | Large while the particle is far away.
part: 127, 110 | Potential energy | Grows as 1/r.
part: 213.6, 96 | All potential | No speed left: the distance of closest approach.
```

:::formula Distance of closest approach
$K=\dfrac{1}{4\pi\varepsilon_0}\dfrac{(2e)(Ze)}{r_0}$, so $r_0=\dfrac{1}{4\pi\varepsilon_0}\dfrac{2Ze^2}{K}$
:::

:::skeleton Worked example: closest approach
*An alpha particle of kinetic energy 5 MeV approaches a gold nucleus ($Z=79$) head-on. Find the distance of closest approach.*

$K=5\times1.6\times10^{-13}=8\times10^{-13}$ J [½]

$r_0=\dfrac{9\times10^9\times2\times79\times(1.6\times10^{-19})^2}{8\times10^{-13}}$ [1]

$r_0\approx$ **$4.5\times10^{-14}$ m** (about 45 fm) [½]
:::

The nucleus must be smaller than this, so $r_0$ is an **upper limit** on its size. The real radius of a gold nucleus is about 7 fm: the particle turned back long before touching it.

:::tip Halve the energy or halve the speed?
$r_0\propto1/K$ and $K\propto v^2$. Half the kinetic energy: $r_0$ doubles. Half the **speed**: a quarter of the energy, so $r_0$ becomes **four** times.
:::

```ng-graph
id: approach-energy-graph
title: Where does the particle stop?
x: distance from the nucleus (fm) | 15 | 120
y: energy (MeV) | 0 | 12
curve: potential energy | min(12, 2.88*Z/x)
curve: kinetic energy at the start | K
slider: Z | Z of the target | 13 | 92 | 1 | 79
slider: K | K (MeV) | 2 | 10 | 0.5 | 5
preset: Gold, 5 MeV | Z=79, K=5
preset: Copper, 5 MeV | Z=29, K=5
note: The particle comes from the right and stops where the two lines cross. Raise $K$ or lower $Z$ and it gets closer.
```

```ng-video
id: watch-closest-approach
title: Worked example: Distance of closest approach | Atoms | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=jhqWL93BIz4
channel: Khan Academy India - English
note: Pause after the question is read, solve it on paper, then compare your steps.
```

```ng-numerical
id: closest-approach
title: Distance of closest approach
question: An alpha particle of kinetic energy {{K}} MeV moves head-on towards a nucleus of atomic number {{Z}}. Find the distance of closest approach.
var: K | 2 | 10 | 1
var: Z | 20 | 90 | 10
answer: 9e9*2*Z*(1.6e-19)^2/(K*1.6e-13)
unit: m
step: $r_0=\dfrac{1}{4\pi\varepsilon_0}\dfrac{2Ze^2}{K}=\dfrac{9\times10^9\times2\times{{Z}}\times(1.6\times10^{-19})^2}{ {{K}}\times1.6\times10^{-13} }$
step: $r_0=$ **{{9e9*2*Z*(1.6e-19)^2/(K*1.6e-13)}} m**
```

**In one breath:** At the turning point all the kinetic energy has become potential energy, so $r_0=\dfrac{1}{4\pi\varepsilon_0}\dfrac{2Ze^2}{K}$, an upper limit on the size of the nucleus.

## The energy of an orbiting electron

*NCERT 12.2.2 · Equations 12.2 to 12.4 · Example 12.3 · Exercise Q12.4*

Now the electron's side of the atom. In hydrogen the Coulomb pull of the [[proton]] is the [[centripetal force|centripetal-force]]:

$$\frac{mv^2}{r}=\frac{1}{4\pi\varepsilon_0}\frac{e^2}{r^2}$$

Multiply by $r/2$ and you have the [[kinetic energy|kinetic-energy]]. Set it beside the potential energy:

$$K=\frac{e^2}{8\pi\varepsilon_0r}$$

$$U=-\frac{e^2}{4\pi\varepsilon_0r}$$

$$E=K+U=-\frac{e^2}{8\pi\varepsilon_0r}$$

So in **every** circular orbit K : U : E = 1 : −2 : −1. No quantum rule has been used yet.

```ng-graph
id: orbit-energies
title: The three energies in an orbit of radius r
x: radius r (Å) | 0.3 | 3
y: energy (eV) | -30 | 20
curve: kinetic K | min(20, 7.2/x)
curve: potential U | max(-30, -14.4/x)
curve: total E | -7.2/x
note: At r = 0.53 Å read K = 13.6, U = −27.2 and E = −13.6 eV. In a larger orbit the electron is slower, yet its total energy is higher.
```

The total is negative because the electron is **bound**: energy must be supplied to free it. Experiment says that takes 13.6 eV. Put $E=-13.6$ eV in and out come the size of the atom and the speed of its electron: $r=5.3\times10^{-11}$ m and $v=2.2\times10^6$ m s⁻¹.

```ng-mnemonic
id: u-do-guna
title: Kinetic, potential and total energy in an orbit
trick: **"K seedha, U do guna ulta"** (K straight, U twice and reversed)
meaning: $K=-E=+\dfrac{13.6}{n^2}$ eV; $U=2E=-\dfrac{27.2}{n^2}$ eV; $E=K+U$.
prompt: How are the kinetic and potential energies related to the total energy in a Bohr orbit?
```

```ng-fill
id: one-energy-gives-three
title: One energy gives the other two
cols: Known | The other two
row: E = −3.4 eV | [[K = 3.4 eV, U = −6.8 eV]]
row: U = −3.02 eV | [[K = 1.51 eV, E = −1.51 eV]]
row: K = 0.85 eV | [[U = −1.70 eV, E = −0.85 eV]]
```

**In one breath:** The Coulomb pull keeps the electron in orbit, and in any orbit $K=-E$ and $U=2E$; $E$ is negative because the electron is bound.

## Lines: the fingerprints of the elements

*NCERT 12.1, 12.3 · Figure 12.5*

The best clue to the inside of an atom was light. Hot solids and dense gases give a **[[continuous spectrum|continuous-spectrum]]**: their atoms are so close that they disturb one another. A thin gas, made to glow at low pressure, gives only a few sharp wavelengths, an **[[emission spectrum|emission-spectrum]]** of bright lines.

```ng-figure
id: ch12-spectra
title: Three kinds of spectrum
svg:
<svg viewBox="0 0 344 210" role="img" aria-label="A continuous band; four bright hydrogen lines on a dark background; the same four lines dark on a bright band" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><defs><linearGradient id="ch12g" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#E0B400" stop-opacity="0.45"/><stop offset="0.5" stop-color="#E0B400" stop-opacity="0.95"/><stop offset="1" stop-color="#E0B400" stop-opacity="0.6"/></linearGradient></defs><text x="30" y="18" text-anchor="start" fill="currentColor" stroke="none">Hot solid or dense gas: continuous</text><text x="30" y="76" text-anchor="start" fill="currentColor" stroke="none">Thin glowing hydrogen: emission</text><text x="30" y="134" text-anchor="start" fill="currentColor" stroke="none">White light through cooler gas: absorption</text><rect x="30" y="24" width="284" height="30" fill="#E0B400" fill-opacity="0.7" stroke-width="1"/><rect x="30" y="82" width="284" height="30" fill="#17171c" stroke-width="1"/><rect x="30" y="140" width="284" height="30" fill="#E0B400" fill-opacity="0.7" stroke-width="1"/><path stroke="#E0B400" stroke-width="2.6" d="M275.2,83.5L275.2,110.5"/><path stroke="#17171c" stroke-width="2.6" d="M275.2,141.5L275.2,168.5"/><path stroke-width="0.8" stroke-dasharray="1 2" d="M275.2,112L275.2,118"/><text x="275.2" y="186" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">656</text><path stroke="#E0B400" stroke-width="2.6" d="M124.2,83.5L124.2,110.5"/><path stroke="#17171c" stroke-width="2.6" d="M124.2,141.5L124.2,168.5"/><path stroke-width="0.8" stroke-dasharray="1 2" d="M124.2,112L124.2,118"/><text x="124.2" y="186" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">486</text><path stroke="#E0B400" stroke-width="2.6" d="M77.9,83.5L77.9,110.5"/><path stroke="#17171c" stroke-width="2.6" d="M77.9,141.5L77.9,168.5"/><path stroke-width="0.8" stroke-dasharray="1 2" d="M77.9,112L77.9,118"/><text x="77.9" y="186" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">434</text><path stroke="#E0B400" stroke-width="2.6" d="M56.8,83.5L56.8,110.5"/><path stroke="#17171c" stroke-width="2.6" d="M56.8,141.5L56.8,168.5"/><path stroke-width="0.8" stroke-dasharray="1 2" d="M56.8,112L56.8,118"/><text x="52.8" y="186" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">410</text><text x="172" y="202" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">wavelength (nm)</text></svg>
caption: Hydrogen’s four visible lines, in their true positions. The dark lines sit exactly where the bright ones were. To absorb these four, some atoms must already be in n = 2, as in the outer layers of a hot star.
part: 226, 39 | All wavelengths | Atoms packed together disturb one another.
part: 259.21624999999995, 97 | Red line, 656 nm | The first line of the Balmer series.
part: 172, 97 | Dark background | The gas gives nothing between its lines.
part: 142.16375000000002, 155 | Missing light | Taken out of the white light by the gas.
```

Send white light through cooler gas instead and the same wavelengths go missing: the **[[absorption spectrum|absorption-spectrum]]**. Every element has its own set of lines, the same in a laboratory or a star, so a [[line spectrum|line-spectrum]] identifies the gas like a fingerprint.

<aside class="side-note"><b>Side note:</b> Because each element absorbs only its own wavelengths, a hospital laboratory can measure the lead or calcium in a blood sample by shining light of that element's line through the vaporised sample (atomic absorption spectroscopy) and seeing how much is absorbed.</aside>

```ng-video
id: watch-spectrum-demo
title: Spectrum Demo: Continuous and Emission
youtube: https://www.youtube.com/watch?v=oae5fa-f0S0
channel: Physics Demos
note: Then sketch the two spectra one above the other and write which source gives each.
```

```ng-fill
id: which-spectrum
title: Which spectrum will you see?
cols: Light from… | Spectrum
row: the hot filament of a lamp | [[continuous]]
row: a neon sign | [[emission lines]]
row: a filament, seen through cool sodium vapour | [[dark lines on a continuous band]]
row: the Sun, seen carefully | [[dark lines on a continuous band]]
```

**In one breath:** Dense hot matter gives all wavelengths; a thin gas gives a few sharp lines, and it absorbs the very lines it can emit.

## Why Rutherford's model is not enough

*NCERT 12.4 · Figure 12.6 · Example 12.4*

The planetary atom looks like a small Solar System, but its planets are charged. A charge moving in a circle is accelerating, and by classical electromagnetism an accelerated charge radiates.

```ng-figure
id: ch12-spiral
title: What should happen to Rutherford’s atom
svg:
<svg viewBox="0 0 344 204" role="img" aria-label="An electron spirals into the nucleus while giving out light of changing frequency; predicted spectrum is a smooth band, observed spectrum is sharp lines" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path class="u" stroke-width="1.5" d="M166,96L165.9,95.7L165.8,95.1L165.7,94.2L165.6,93.2L165.5,92L165.3,90.7L165.1,89.2L164.9,87.6L164.6,85.9L164.2,84.1L163.8,82.2L163.3,80.2L162.7,78.1L162,75.9L161.2,73.6L160.3,71.3L159.4,69L158.2,66.6L157,64.1L155.6,61.6L154.1,59.2L152.5,56.7L150.7,54.2L148.7,51.7L146.6,49.3L144.4,46.9L142,44.6L139.4,42.3L136.6,40.1L133.7,38L130.7,36L127.5,34.2L124.1,32.5L120.6,30.9L116.9,29.5L113.2,28.3L109.3,27.3L105.3,26.5L101.1,26L97,25.6L92.7,25.5L88.4,25.7L84,26.2L79.6,26.9L75.3,27.9L70.9,29.2L66.6,30.9L62.4,32.8L58.2,35L54.2,37.5L50.3,40.3L46.6,43.4L43.1,46.8L39.8,50.5L36.7,54.5L33.9,58.7L31.4,63.1L29.2,67.8L27.3,72.6L25.8,77.6L24.7,82.8L24,88L23.6,93.4L23.7,98.8L24.3,104.3L25.3,109.7L26.7,115L28.6,120.3L30.9,125.4L33.6,130.4L36.8,135.1L40.4,139.6L44.4,143.8L48.8,147.6L53.5,151.1L58.5,154.2L63.8,156.8L69.4,159L75.2,160.7L81.1,161.8L87.2,162.5L93.3,162.5L99.4,162L105.5,160.9L111.5,159.3L117.4,157L123,154.3L128.4,150.9L133.5,147.1L138.2,142.7L142.5,137.9L146.3,132.7L149.5,127.1L152.2,121.2L154.4,115L155.9,108.5L156.7,102L156.9,95.3L156.3,88.7L155.1,82.1L153.2,75.6L150.7,69.4L147.4,63.4L143.6,57.7L139.1,52.5L134.1,47.8L128.6,43.7L122.7,40.1L116.4,37.2L109.7,35L102.9,33.5L95.9,32.8L88.8,32.9L81.8,33.7L74.9,35.4L68.2,37.8L61.8,41L55.7,44.9L50.2,49.5L45.2,54.7L40.8,60.5L37.1,66.8L34.2,73.4L32,80.4L30.7,87.7L30.3,95L30.7,102.4L32.1,109.7L34.3,116.7L37.3,123.5L41.2,129.9L45.8,135.8L51.1,141.1L57,145.7L63.5,149.5L70.5,152.5L77.7,154.7L85.2,155.9L92.8,156.1L100.4,155.4L107.9,153.7L115.1,151.1L121.9,147.6L128.2,143.2L133.9,138.1L138.9,132.2L143.1,125.7L146.5,118.7L148.8,111.3L150.2,103.6L150.6,95.8L149.9,88.1L148.2,80.4L145.5,73.1L141.8,66.2L137.2,59.8L131.8,54.1L125.7,49.2L118.9,45.1L111.6,42L103.9,40L96.1,39L88.1,39.1L80.3,40.4L72.7,42.7L65.5,46L58.8,50.4L52.8,55.6L47.6,61.7L43.3,68.4L40,75.7L37.7,83.4L36.6,91.4L36.7,99.4L37.9,107.3L40.3,115L43.7,122.3L48.2,129L53.6,134.9L59.9,140L66.8,144.2L74.3,147.2L82.1,149.2L90.1,149.9L98.2,149.4L106.1,147.7L113.7,144.8L120.7,140.9L127.1,135.9L132.6,130L137.2,123.3L140.7,116L143,108.3L144.1,100.3L144,92.2L142.6,84.2L140,76.5L136.3,69.4L131.4,62.9L125.6,57.3L119,52.6L111.8,49L104.1,46.7L96.1,45.5L88,45.7L80.1,47.2L72.5,49.9L65.4,53.8L59.1,58.7L53.7,64.6L49.3,71.3L46,78.7L44,86.4L43.2,94.4L43.8,102.4L45.7,110.1L48.8,117.5L53.1,124.2L58.5,130.1L64.7,135L71.7,138.8L79.1,141.4L87,142.8L94.9,142.7L102.6,141.4L110,138.8L116.9,134.9L123,130L128.1,124.1L132.2,117.4L135.1,110.2L136.6,102.5L136.9,94.8L135.8,87.1L133.4,79.8L129.8,73L125,66.9L119.3,61.8L112.8,57.8L105.8,55L98.3,53.4L90.8,53.2L83.3,54.4L76.2,56.8L69.6,60.4L63.8,65.1L59,70.8L55.3,77.2L52.8,84.1L51.5,91.4L51.6,98.7L53.1,105.8L55.7,112.6L59.5,118.7L64.4,124L70.1,128.3L76.5,131.5L83.3,133.4L90.3,134.1L97.2,133.4L103.9,131.5L110.1,128.5L115.6,124.3L120.1,119.2L123.7,113.5L126,107.2L127.2,100.6L127,94L125.7,87.5L123.2,81.5L119.6,76.2L115.1,71.6L109.8,68L104.1,65.6L98,64.2L91.9,64.1L85.9,65.2L80.3,67.3L75.3,70.5L71.1,74.5L67.7,79.2L65.5,84.4L64.2,89.9L64.2,95.3L65.1,100.6L67.1,105.5L70,109.8L73.6,113.4L77.8,116.1L82.3,117.7L86.9,118.4L91.5,118.1L95.6,116.8L99.3,114.7L102.2,111.9L104.2,108.6L105.1,105L104.8,101.4L102.8,98.2L92,96"/><circle cx="92" cy="96" r="5" fill="#E0B400" stroke="none"/><circle cx="166" cy="96" r="4.5" fill="currentColor" stroke="none"/><path stroke="#E0B400" stroke-width="1.6" d="M130,30L131,32.3L132,33.2L133,32L134,29L135,25.8L136,23.8L137,23.9L138,25.8L139,28.4L140,30L141,29.5L142,27.1L143,23.8L144,21.2L145,20.4L146,21.8L147,24.3L148,26.4L149,26.8L150,25L151,21.9L152,18.8L153,17.3L154,17.9L155,20.1L156,22.5L157,23.7L158,22.7L159,19.9L160,16.7L161,14.4L162,14.2L163,16"/><rect x="206" y="40" width="126" height="28" fill="#E0B400" fill-opacity="0.7" stroke-width="1"/><rect x="206" y="118" width="126" height="28" fill="#17171c" stroke-width="1"/><path stroke="#E0B400" stroke-width="2.4" d="M314.8,119.5L314.8,144.5"/><path stroke="#E0B400" stroke-width="2.4" d="M247.8,119.5L247.8,144.5"/><path stroke="#E0B400" stroke-width="2.4" d="M227.3,119.5L227.3,144.5"/><path stroke="#E0B400" stroke-width="2.4" d="M217.9,119.5L217.9,144.5"/><text x="269" y="32" text-anchor="middle" fill="currentColor" stroke="none">predicted</text><text x="269" y="110" text-anchor="middle" fill="currentColor" stroke="none">observed</text><text x="92" y="194" text-anchor="middle" fill="currentColor" stroke="none">collapses in about 10⁻¹¹ s</text></svg>
caption: Left: the spiral that classical physics predicts. Right: the smooth spectrum it would give, and the sharp lines hydrogen really gives.
part: 48, 155 | Shrinking orbit | Energy is leaving as light.
part: 92, 96 | Nucleus | Where the electron should end up.
part: 172, 20 | Light given out | Its frequency should rise steadily.
part: 222, 132 | Real hydrogen | Only certain frequencies.
```

Two things should follow:

- **No stability.** The electron loses energy, spirals in and hits the nucleus in about $10^{-11}$ s. Yet atoms last.
- **No lines.** The light should have the frequency of revolution. As the orbit shrinks, that frequency rises smoothly, giving a continuous spectrum. Yet hydrogen gives lines.

Even the starting frequency is wrong. At $r=5.3\times10^{-11}$ m:

$$\nu=\frac{v}{2\pi r}=\frac{2.2\times10^6}{2\pi\times5.3\times10^{-11}}$$

That is $6.6\times10^{15}$ Hz, far in the ultraviolet, and hydrogen has no line there.

```ng-explain
id: why-rutherford-fails
prompt: In three lines, explain the two ways Rutherford's planetary atom disagrees with what we observe.
lines: 3
```

**In one breath:** An orbiting electron should radiate, spiral in and give a continuous spectrum; real atoms are stable and give lines, so Rutherford's model is not enough.

## Bohr's model of the hydrogen atom

*NCERT 12.4 · Equations 12.5, 12.6 · Exercise Q12.3 · Point to Ponder 2*

In 1913 Bohr kept the nucleus and the orbits, and simply ruled that classical radiation does not apply inside an atom. His three [[postulates|postulate]]:

1. **[[Stationary orbits|stationary-orbit]].** An electron can move in certain stable orbits without radiating. Each has a definite total energy.
2. **Quantum condition.** The allowed orbits are those in which the [[angular momentum|angular-momentum]] is a whole-number multiple of $h/2\pi$: $L=mvr=\dfrac{nh}{2\pi}$, with $n=1,2,3,\dots$, the [[principal quantum number|principal-quantum-number]].
3. **Frequency condition.** Light is given out only when the electron drops from a higher allowed orbit to a lower one. One [[photon]] carries the difference: $h\nu=E_i-E_f$.

Why angular momentum? Planck's constant $h$ has exactly its units (J s), and it is the natural quantity for motion in a circle.

:::skeleton Worked example: from a gap to a frequency
*Two energy levels of an atom are 3.0 eV apart. Find the frequency of the light emitted in a jump between them.*

$h\nu=E_i-E_f=3.0\times1.6\times10^{-19}=4.8\times10^{-19}$ J [1]

$\nu=\dfrac{4.8\times10^{-19}}{6.63\times10^{-34}}=$ **$7.2\times10^{14}$ Hz** (violet) [1]
:::

```ng-fill
id: postulate-to-puzzle
title: Which postulate answers it?
cols: Puzzle | Bohr’s postulate
row: Why does the atom not collapse? | [[1: allowed orbits do not radiate]]
row: Why are only some orbits allowed? | [[2: L = nh/2π]]
row: Why does hydrogen give sharp lines? | [[3: hν is a difference of fixed energies]]
```

**In one breath:** Allowed orbits do not radiate; they are the ones with $L=nh/2\pi$; light comes only from jumps, and *hν* is the difference of the two energies.

## Radius, speed and energy of the nth orbit

*NCERT 12.4 · Equations 12.7 to 12.10 · Exercise Q12.7*

Two equations hold in every allowed orbit: the force balance and $mvr=nh/2\pi$. Eliminate $v$ to get the radius; put it back to get the speed and the energy.

:::formula Bohr orbits in hydrogen
Radius $r_n=\dfrac{n^2h^2\varepsilon_0}{\pi me^2}=n^2a_0$, with $a_0=0.529$ Å ([[Bohr radius|bohr-radius]])

Speed $v_n=\dfrac{e^2}{2\varepsilon_0nh}$ ($v_1\approx2.2\times10^6$ m s⁻¹)

Energy $E_n=-\dfrac{me^4}{8\varepsilon_0^2n^2h^2}=-\dfrac{13.6}{n^2}$ eV
:::

:::skeleton Answer skeleton: radius and energy of the nth orbit (5 marks)
Force balance: $\dfrac{mv^2}{r}=\dfrac{1}{4\pi\varepsilon_0}\dfrac{e^2}{r^2}$ [½]; Bohr's condition $mvr=\dfrac{nh}{2\pi}$ [½]

Eliminate $v$: **$r_n=\dfrac{n^2h^2\varepsilon_0}{\pi me^2}$**, so $r_n\propto n^2$ [1½]

$K=\tfrac12mv^2=\dfrac{e^2}{8\pi\varepsilon_0r}$, $U=-\dfrac{e^2}{4\pi\varepsilon_0r}$ [1]

$E=K+U=-\dfrac{e^2}{8\pi\varepsilon_0r_n}$

$E_n=$ **$-\dfrac{me^4}{8\varepsilon_0^2n^2h^2}=-\dfrac{13.6}{n^2}$ eV** [1½]
:::

:::tip Energy is negative
$E_n$ **increases** (towards zero) as $n$ increases. In a higher orbit the electron has more total energy, even though $|E_n|$ is smaller and it moves more slowly.
:::

```ng-graph
id: bohr-energy-curve
title: Energy of the hydrogen electron against n
x: n | 1 | 6
y: E (eV) | -14 | 0
curve: E = −13.6/n² | -13.6/x^2
note: Only whole-number values of $n$ are allowed: −13.6, −3.4, −1.51, −0.85 eV … crowding towards 0 (the free electron).
```

```ng-derive
id: derive-bohr
title: Bohr radius and energy of the nth orbit
prompt: Using Bohr's postulates, derive the radius of the $n$th orbit of the hydrogen atom and show that its energy is $E_n=-13.6/n^2$ eV.
time: 8
check: $\dfrac{mv^2}{r}=\dfrac{1}{4\pi\varepsilon_0}\dfrac{e^2}{r^2}$ and $mvr=\dfrac{nh}{2\pi}$ | 1
check: Eliminate $v$: $r_n=\dfrac{n^2h^2\varepsilon_0}{\pi me^2}$ | 1.5
check: $K=\dfrac{e^2}{8\pi\varepsilon_0r}$, $U=-\dfrac{e^2}{4\pi\varepsilon_0r}$ | 1
check: $E_n=-\dfrac{me^4}{8\varepsilon_0^2n^2h^2}=-\dfrac{13.6}{n^2}$ eV | 1.5
```

```ng-video
id: watch-bohr-energy
title: Bohr model energy levels (derivation using physics) | Grade 11 | Chemistry | Khan Academy(IN accent)
youtube: https://www.youtube.com/watch?v=Fvrf7W-8QzE
channel: Khan Academy India - English
note: Pause before the energy is added up, then finish the derivation of $E_n=-13.6/n^2$ eV on paper yourself and check it against the video.
```

```ng-numerical
id: bohr-orbit
title: Radius and energy of a Bohr orbit
question: For the orbit $n={{n}}$ of hydrogen, find the radius and the total energy.
var: n | 1 | 6 | 1
answer: -13.6/n^2
unit: eV
dp: 2
step: $r_n=0.529\,n^2$ Å $=0.529\times{{n}}^2={{0.529*n^2}}$ Å
step: $E_n=-\dfrac{13.6}{n^2}=$ **{{-13.6/n^2:2}} eV**; kinetic energy $={{13.6/n^2:2}}$ eV, potential energy $={{-27.2/n^2:2}}$ eV
```

**In one breath:** Force balance and Bohr's condition together give a radius of 0.529 n² Å, a speed that falls as 1/n and an energy of −13.6/n² eV.

## Everything scales with n

*NCERT 12.4 · Exercises Q12.6, Q12.7*

Most short questions need no constants at all, only how each quantity changes with $n$.

```ng-figure
id: ch12-orbits
title: The first four orbits, to scale
svg:
<svg viewBox="0 0 344 204" role="img" aria-label="Bohr orbits of radius 1, 4, 9 and 16 units, with speed arrows one half, one third and one quarter as long as in the first orbit" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="26" cy="176" r="5" fill="#E0B400" stroke="none"/><path stroke-width="1" d="M26,176L326,176"/><path stroke="#E0B400" stroke-width="1.8" d="M44.2,176L44.2,175.4L44.2,174.9L44.1,174.3L44.1,173.7L44,173.2L43.9,172.6L43.8,172L43.6,171.5L43.5,170.9L43.3,170.4L43.1,169.8L42.9,169.3L42.7,168.8L42.5,168.3L42.2,167.7L41.9,167.2L41.7,166.7L41.4,166.2L41.1,165.8L40.7,165.3L40.4,164.8L40,164.4L39.7,164L39.3,163.5L38.9,163.1L38.5,162.7L38,162.3L37.6,162L37.2,161.6L36.7,161.3L36.2,160.9L35.8,160.6L35.3,160.3L34.8,160.1L34.3,159.8L33.7,159.5L33.2,159.3L32.7,159.1L32.2,158.9L31.6,158.7L31.1,158.5L30.5,158.4L30,158.2L29.4,158.1L28.8,158L28.3,157.9L27.7,157.9L27.1,157.8L26.6,157.8L26,157.8"/><circle cx="44.2" cy="176" r="4" fill="currentColor" stroke="none"/><text x="47.2" y="194" text-anchor="middle" fill="currentColor" stroke="none">a₀</text><path class="u" stroke-width="1.8" d="M98.8,176L98.8,173.7L98.7,171.4L98.5,169.1L98.2,166.9L97.9,164.6L97.5,162.4L97,160.1L96.5,157.9L95.9,155.7L95.2,153.5L94.5,151.3L93.7,149.2L92.8,147.1L91.9,145L90.9,142.9L89.8,140.9L88.7,138.9L87.5,137L86.2,135.1L84.9,133.2L83.5,131.4L82.1,129.6L80.6,127.9L79.1,126.2L77.5,124.5L75.8,122.9L74.1,121.4L72.4,119.9L70.6,118.5L68.8,117.1L66.9,115.8L65,114.5L63.1,113.3L61.1,112.2L59.1,111.1L57,110.1L54.9,109.2L52.8,108.3L50.7,107.5L48.5,106.8L46.3,106.1L44.1,105.5L41.9,105L39.6,104.5L37.4,104.1L35.1,103.8L32.9,103.5L30.6,103.3L28.3,103.2L26,103.2"/><circle cx="98.8" cy="176" r="4" fill="currentColor" stroke="none"/><text x="98.8" y="194" text-anchor="middle" fill="currentColor" stroke="none">4a₀</text><path class="u" stroke-width="1.8" d="M189.8,176L189.7,170.9L189.5,165.7L189.1,160.6L188.5,155.5L187.8,150.4L186.9,145.3L185.9,140.3L184.7,135.3L183.3,130.3L181.8,125.4L180.1,120.5L178.3,115.7L176.3,110.9L174.2,106.3L171.9,101.6L169.5,97.1L167,92.6L164.3,88.2L161.5,83.9L158.5,79.7L155.4,75.6L152.2,71.6L148.9,67.7L145.4,63.9L141.8,60.2L138.1,56.6L134.3,53.1L130.4,49.8L126.4,46.6L122.3,43.5L118.1,40.5L113.8,37.7L109.4,35L104.9,32.5L100.4,30.1L95.7,27.8L91.1,25.7L86.3,23.7L81.5,21.9L76.6,20.2L71.7,18.7L66.7,17.3L61.7,16.1L56.7,15.1L51.6,14.2L46.5,13.5L41.4,12.9L36.3,12.5L31.1,12.3L26,12.2"/><circle cx="189.8" cy="176" r="4" fill="currentColor" stroke="none"/><text x="189.8" y="194" text-anchor="middle" fill="currentColor" stroke="none">9a₀</text><path class="u" stroke-width="1.8" d="M317.2,176L317.2,172.5L317.1,169L317,165.5L316.9,162.1L316.7,158.6L316.4,155.1L316.2,151.6L315.9,148.2L315.5,144.7L315.1,141.2L314.7,137.8L314.2,134.3L313.7,130.9L313.1,127.4L312.5,124L311.9,120.6L311.2,117.2L310.5,113.8L309.7,110.4L308.9,107L308.1,103.6L307.2,100.2L306.2,96.9L305.3,93.5L304.3,90.2L303.2,86.9L302.1,83.6L301,80.3L299.8,77L298.6,73.7L297.4,70.5L296.1,67.2L294.8,64L293.4,60.8L292,57.6L290.6,54.4L289.1,51.3L287.6,48.1L286.1,45L284.5,41.9L282.9,38.8L281.2,35.7L279.5,32.7L277.8,29.7L276,26.7L274.2,23.7L272.4,20.7L270.5,17.8L268.6,14.9L266.6,12"/><circle cx="317.2" cy="176" r="4" fill="currentColor" stroke="none"/><text x="317.2" y="194" text-anchor="middle" fill="currentColor" stroke="none">16a₀</text><path  stroke-width="1.8"  d="M72.8,120.2L52.9,103.5"/><path fill="currentColor" stroke="none" d="M47.5,99L54.9,101.1L50.8,106Z"/><circle cx="72.8" cy="120.2" r="3.4" fill="currentColor" stroke="none"/><path  stroke-width="1.8"  d="M131.3,50.5L119.8,40.9"/><path fill="currentColor" stroke="none" d="M114.4,36.4L121.9,38.4L117.7,43.3Z"/><circle cx="131.3" cy="50.5" r="3.4" fill="currentColor" stroke="none"/><path  stroke-width="1.8"  d="M287.7,48.3L283.6,39.8"/><path fill="currentColor" stroke="none" d="M280.5,33.5L286.5,38.4L280.7,41.2Z"/><circle cx="287.7" cy="48.3" r="3.4" fill="currentColor" stroke="none"/><text x="74" y="104" text-anchor="start" fill="currentColor" stroke="none" font-size="13">v/2</text><text x="146" y="48" text-anchor="start" fill="currentColor" stroke="none" font-size="13">v/3</text><text x="298" y="50" text-anchor="start" fill="currentColor" stroke="none" font-size="13">v/4</text></svg>
caption: Radii grow as n², so the orbits get further apart. Speeds fall as 1/n: arrows show v/2, v/3 and v/4, where v is the speed in the first orbit.
part: 14, 192 | Nucleus | Far too small to show at this scale.
part: 48, 142 | n = 1 | The smallest orbit allowed: 0.53 Å.
part: 168, 94 | n = 3 | Nine times the first radius, one third of the speed.
```

The period is the length of the orbit divided by the speed:

$$T=\frac{2\pi r}{v}\propto\frac{n^2}{1/n}=n^3$$

For $n=1$ it is $1.5\times10^{-16}$ s; for $n=3$ it is 27 times longer.

```ng-fill
id: scaling-with-n
title: From n = 1 to n = 3, how many times?
cols: Quantity | It becomes
row: Radius (∝ n²) | [[9 times]]
row: Speed (∝ 1/n) | [[1/3]]
row: Period (∝ n³) | [[27 times]]
row: Angular momentum (∝ n) | [[3 times]]
row: Kinetic energy (∝ 1/n²) | [[1/9]]
row: Total energy | [[−13.6 becomes −1.51 eV: higher]]
```

The same model fits any **hydrogen-like** ion, a nucleus of charge $+Ze$ with a single electron (He⁺, Li²⁺). The stronger pull gives $r_n\propto n^2/Z$ and $E_n\propto Z^2/n^2$.

**In one breath:** Radius grows as $n^2$, period as $n^3$, angular momentum as $n$; speed falls as 1/n and kinetic energy as 1/n².

## The energy ladder

*NCERT 12.4.1 · Figure 12.7*

Draw the allowed energies as rungs and the atom becomes a ladder with very uneven steps.

```ng-figure
id: ch12-ladder
title: Hydrogen’s energy ladder, to scale
svg:
<svg viewBox="0 0 344 238" role="img" aria-label="Energy levels of hydrogen drawn to scale with arrows from n = 1: 10.2 eV to n = 2, 12.09 eV to n = 3 and 13.6 eV to free the electron" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="52" y="6" width="196" height="20" class="uf" fill="currentColor" fill-opacity="0.14" stroke="none"/><path stroke-width="2.4" d="M52,224.6L248,224.6"/><path stroke-width="1.3" d="M52,75.6L248,75.6"/><path stroke-width="1.3" d="M52,48.1L248,48.1"/><path stroke-width="1.3" d="M52,38.4L248,38.4"/><path stroke-width="0.7" d="M52,33.9L248,33.9"/><path stroke-width="0.7" d="M52,31.5L248,31.5"/><path stroke-width="0.7" d="M52,30.1L248,30.1"/><path stroke-width="0.7" d="M52,29.1L248,29.1"/><path stroke-dasharray="4 3" d="M52,26L248,26"/><text x="262" y="20" text-anchor="start" fill="currentColor" stroke="none" font-size="12.5">0 eV, free</text><path stroke-width="0.7" d="M249,26L259,16"/><text x="262" y="35" text-anchor="start" fill="currentColor" stroke="none" font-size="12.5">−0.85</text><path stroke-width="0.7" d="M249,38.4L259,31"/><text x="262" y="51" text-anchor="start" fill="currentColor" stroke="none" font-size="12.5">−1.51</text><path stroke-width="0.7" d="M249,48.1L259,47"/><text x="262" y="79.6" text-anchor="start" fill="currentColor" stroke="none" font-size="12.5">−3.40</text><path stroke-width="0.7" d="M249,75.6L259,75.6"/><text x="262" y="228.6" text-anchor="start" fill="currentColor" stroke="none" font-size="12.5">−13.6 eV</text><path stroke-width="0.7" d="M249,224.6L259,224.6"/><text x="44" y="52" text-anchor="end" fill="currentColor" stroke="none" font-size="12.5">3</text><text x="44" y="79.6" text-anchor="end" fill="currentColor" stroke="none" font-size="12.5">2</text><text x="44" y="228.6" text-anchor="end" fill="currentColor" stroke="none" font-size="12.5">n = 1</text><path stroke="#E0B400" stroke-width="2.2"  d="M84,223.6L84,83.6"/><path fill="#E0B400" stroke="none" d="M84,76.6L87.2,83.6L80.8,83.6Z"/><text x="91" y="150" text-anchor="start" fill="currentColor" stroke="none" font-size="12.5">10.2</text><path stroke="#E0B400" stroke-width="2.2"  d="M146,223.6L146,56.1"/><path fill="#E0B400" stroke="none" d="M146,49.1L149.2,56.1L142.8,56.1Z"/><text x="153" y="150" text-anchor="start" fill="currentColor" stroke="none" font-size="12.5">12.09</text><path stroke="#E0B400" stroke-width="2.2"  d="M208,223.6L208,34"/><path fill="#E0B400" stroke="none" d="M208,27L211.2,34L204.8,34Z"/><text x="215" y="150" text-anchor="start" fill="currentColor" stroke="none" font-size="12.5">13.6</text></svg>
caption: Drawn to scale. The first step is three quarters of the whole climb; after that the levels crowd together below 0 eV.
part: 112, 224.5 | Ground state | Where the atom normally is.
part: 84, 112 | First excitation | 10.2 eV lifts it to n = 2.
part: 208, 112 | Ionisation | 13.6 eV frees the electron.
part: 112, 14 | Free electron | Above 0 eV any energy is allowed.
```

- **[[Ground state|ground-state]]:** the lowest rung, $n=1$, $-13.6$ eV. At room temperature almost every hydrogen atom is here.
- **[[Excited states|excited-state]]:** $n=2$ (the *first* excited state), $n=3$ (the second), and so on.
- **[[Excitation energy|excitation-energy]]:** the energy to climb. From the ground state, 10.2 eV to $n=2$ and 12.09 eV to $n=3$.
- **[[Ionisation energy|ionisation-energy]]:** the energy to free the electron. From the ground state, 13.6 eV. Bohr's value agrees very well with experiment.

Above 0 eV the electron is free and can have any energy: the ladder ends and a ramp begins.

:::tip First excited state is n = 2
"Second excited state" means $n=3$, not $n=2$. Write the value of $n$ first, then the energy.
:::

```ng-fill
id: climb-or-free
title: Energy needed by hydrogen
cols: Climb | Energy
row: Ground state to n = 4 | [[12.75 eV]]
row: n = 2 to n = 3 | [[1.89 eV]]
row: Free it from the first excited state | [[3.4 eV]]
row: Free it from the second excited state | [[1.51 eV]]
```

**In one breath:** The rungs at $-13.6/n^2$ eV crowd together towards 0; 10.2 eV reaches the first excited state and 13.6 eV frees the electron.

## What lifts the atom: a photon or a knock

*NCERT 12.4.1, 12.5 · Exercises Q12.5, Q12.8*

An atom climbs the ladder in two ways, and they follow different rules.

```ng-figure
id: ch12-knock
title: 12.5 eV offered in two ways
svg:
<svg viewBox="0 0 344 222" role="img" aria-label="A photon of 12.5 eV reaches between n = 3 and n = 4 and is not absorbed; an electron of 12.5 eV gives 12.09 eV to reach n = 3 and leaves with 0.41 eV" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path stroke-width="2.2" d="M14,191.4L158,191.4"/><path stroke-width="1.2" d="M14,62.8L158,62.8"/><path stroke-width="1.2" d="M14,39L158,39"/><path stroke-width="1.2" d="M14,30.7L158,30.7"/><path stroke-width="2.2" d="M186,191.4L330,191.4"/><path stroke-width="1.2" d="M186,62.8L330,62.8"/><path stroke-width="1.2" d="M186,39L330,39"/><path stroke-width="1.2" d="M186,30.7L330,30.7"/><path stroke="#E0B400" stroke-width="2.2"  d="M60,191.4L60,40.9"/><path fill="#E0B400" stroke="none" d="M60,33.9L63.2,40.9L56.8,40.9Z"/><path stroke="#E0B400" stroke-dasharray="3 3" stroke-width="1.4" d="M48,33.9L72,33.9"/><text x="70" y="128" text-anchor="start" fill="currentColor" stroke="none">12.5 eV</text><text x="86" y="212" text-anchor="middle" fill="currentColor" stroke="none" font-size="12.5">photon: no level there</text><path stroke="#E0B400" stroke-width="2.2"  d="M214,191.4L214,47"/><path fill="#E0B400" stroke="none" d="M214,40L217.2,47L210.8,47Z"/><text x="222" y="128" text-anchor="start" fill="currentColor" stroke="none">12.09 eV</text><path class="u" stroke-width="2"  d="M292,164L316,149.6"/><path class="uf" fill="currentColor" stroke="none" d="M322,146L317.7,152.4L314.3,146.8Z"/><circle cx="288" cy="166" r="4" fill="currentColor" stroke="none"/><text x="258" y="212" text-anchor="middle" fill="currentColor" stroke="none" font-size="12.5">electron: gives a part</text><text x="328" y="184" text-anchor="end" fill="currentColor" stroke="none" font-size="12.5">0.41 eV</text></svg>
caption: Levels to scale, n = 1 at the bottom, then 2, 3 and 4. A photon is all or nothing. A passing electron can pay exactly what a level costs and keep the change.
part: 60, 86 | 12.5 eV photon | Ends between n = 3 and n = 4, so it passes through.
part: 214, 86 | Raised to n = 3 | Costs 12.09 eV.
part: 266, 154 | Electron flies on | With the 0.41 eV left over.
```

- **A photon** is taken whole or not at all. Its energy must match a gap exactly (or be at least 13.6 eV, when the electron is freed and keeps the rest).
- **A passing electron** can hand over just the energy of a gap and fly on with what is left.

So a beam of 12.5 eV electrons lifts hydrogen to $n=3$ (12.09 eV) but not to $n=4$ (12.75 eV). The atoms then fall by every possible route: $3\to1$, $3\to2$ and $2\to1$, three lines in all.

:::tip How many lines?
Many atoms falling from level $n$ give up to $\dfrac{n(n-1)}{2}$ different lines. **One** atom gives at most $n-1$ photons on its way down.
:::

```ng-video
id: watch-absorb-emit
title: Absorption and emission | Grade 11 | Chemistry | NCERT | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=yzjVl_63e10
channel: Khan Academy India - English
note: Then draw a ladder of four rungs and mark all six downward jumps from the top one.
```

```ng-fill
id: will-it-absorb
title: Hydrogen in its ground state meets…
cols: Visitor | What happens
row: a photon of 10.2 eV | [[absorbed: goes to n = 2]]
row: a photon of 11 eV | [[not absorbed: no such gap]]
row: an electron of 11 eV | [[goes to n = 2; electron keeps 0.8 eV]]
row: a photon of 15 eV | [[ionised; electron leaves with 1.4 eV]]
```

**In one breath:** A photon must match a gap exactly; an electron need only have enough. Afterwards the atom falls by every route open to it.

## Energy levels and the hydrogen spectrum

*NCERT 12.5 · Equation 12.11*

Every drop from a level $n_i$ to a lower level $n_f$ gives one photon. The levels are fixed, so the photons can have only certain energies: that is why the spectrum is made of lines.

```ng-figure
id: ch12-levels
title: Hydrogen energy levels
svg:
<svg viewBox="0 0 432 204" role="img" aria-label="Energy level diagram of hydrogen with the Lyman, Balmer and Paschen series" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M60,178L350,178" stroke-width="1.6"/><path d="M60,92L350,92" stroke-width="1"/><path d="M60,60L350,60" stroke-width="1"/><path d="M60,40L350,40" stroke-width="1"/><path d="M60,18L350,18" stroke-dasharray="4 3"/><path class="u" d="M85,92L85,178"/><path class="uf" d="M85,178L83.4,174.3L86.6,174.3Z" stroke="none"/><path class="u" d="M101,60L101,178"/><path class="uf" d="M101,178L99.4,174.3L102.6,174.3Z" stroke="none"/><path class="u" d="M117,40L117,178"/><path class="uf" d="M117,178L115.4,174.3L118.6,174.3Z" stroke="none"/><path d="M190,60L190,92" stroke="#E0B400"/><path d="M190,92L188.4,88.3L191.6,88.3Z" fill="#E0B400" stroke="none"/><path d="M206,40L206,92" stroke="#E0B400"/><path d="M206,92L204.4,88.3L207.6,88.3Z" fill="#E0B400" stroke="none"/><path d="M295,40L295,60"/><path d="M295,60L293.4,56.3L296.6,56.3Z" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="55" y="182" text-anchor="end" font-size="13">n = 1</text><text x="355" y="182" text-anchor="start" font-size="13">-13.6 eV</text><text x="55" y="96" text-anchor="end" font-size="13">n = 2</text><text x="355" y="96" text-anchor="start" font-size="13">-3.4 eV</text><text x="55" y="64" text-anchor="end" font-size="13">n = 3</text><text x="355" y="64" text-anchor="start" font-size="13">-1.51 eV</text><text x="55" y="44" text-anchor="end" font-size="13">n = 4</text><text x="355" y="44" text-anchor="start" font-size="13">-0.85 eV</text><text x="55" y="22" text-anchor="end" font-size="13">n = ∞</text><text x="355" y="22" text-anchor="start" font-size="13">0 eV</text><text class="uf" x="101" y="198" font-size="13">Lyman (UV)</text><text x="198" y="108" font-size="13">Balmer (visible)</text><text x="300" y="76" font-size="13">Paschen (IR)</text></g></svg>
caption: Hydrogen energy levels (not to scale), $E_{n}$ = −13.6/n² eV. Jumps down to n = 1 give the Lyman series (UV), to n = 2 the Balmer series (visible), to n = 3 the Paschen series (infrared).
part: 250, 178 | n = 1, −13.6 eV | Ground state; ionisation energy 13.6 eV.
part: 318, 92 | n = 2, −3.4 eV | First excited state; 10.2 eV above n = 1.
part: 250, 18 | n = ∞, 0 eV | Electron just free.
part: 101, 135 | Lyman series | Jumps down to n = 1: ultraviolet.
part: 222, 72 | Balmer series | Jumps down to n = 2: visible.
```

:::formula Hydrogen spectrum
$\dfrac1\lambda=R\left(\dfrac{1}{n_f^2}-\dfrac{1}{n_i^2}\right)$, Rydberg constant $R=1.097\times10^7$ m⁻¹

$h\nu=E_{n_i}-E_{n_f}=13.6\left(\dfrac1{n_f^2}-\dfrac1{n_i^2}\right)$ eV
:::

Lines sharing the same lower level form a **series**, the [[Lyman|lyman-series]], [[Balmer|balmer-series]] and the rest; every line obeys one formula with the [[Rydberg constant|rydberg-constant]] $R$:

```ng-fill
id: hydrogen-series
title: Spectral series of hydrogen
cols: Series | Ends on $n_f$ | Region
row: Lyman | 1 | [[UV]]
row: Balmer | [[2]] | [[visible]]
row: Paschen | [[3]] | IR
row: Brackett | [[4]] | IR
row: Pfund | 5 | [[IR]]
```

```ng-mnemonic
id: lucknow-to-pune
title: Lower level of each hydrogen series
trick: **"Lucknow, Bareilly, Patna, Bhopal, Pune"** → Lyman 1, Balmer 2, Paschen 3, Brackett 4, Pfund 5
meaning: The order of the cities gives $n_f$ = 1, 2, 3, 4, 5.
meaning: Only Lyman is UV and only Balmer is visible; the rest are infrared.
prompt: Name the hydrogen series in order of their lower level $n_f$.
```

The longest wavelength in a series comes from the smallest jump ($n_i=n_f+1$), the shortest (the **series limit**) from $n_i=\infty$. The first Balmer line, red H$_\alpha$ at 656 nm, is the $3\to2$ jump.

<aside class="side-note"><b>Side note:</b> The present NCERT book explains the lines by jumps but leaves out the names of the series and the Rydberg formula. Recent board papers and the sample paper still ask about lines and series, so learn them.</aside>

:::skeleton Worked example: a spectral line
*Find the wavelength of the photon emitted when a hydrogen electron falls from $n=3$ to $n=2$. Which series does it belong to?*

$E=E_3-E_2=-1.51-(-3.4)=1.89$ eV [½]

$\lambda=\dfrac{1240}{1.89}\ \text{nm}\approx$ **656 nm** [1]

Ends on $n=2$: **Balmer series (visible, red)** [½]
:::

```ng-video
id: watch-hydrogen-spectrum
title: Emission spectrum of hydrogen | Grade 11 | Chemistry | NCERT | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=8LL8tioIIX8
channel: Khan Academy India - English
note: Then draw the energy-level diagram of hydrogen ($-13.6/n^2$ eV) and mark the Lyman and Balmer transitions.
```

```ng-numerical
id: hydrogen-line
title: Wavelength of a hydrogen line
question: A hydrogen electron falls from $n={{ni}}$ to $n=2$. Find the wavelength of the emitted photon. ($hc=1240$ eV nm)
var: ni | 3 | 7 | 1
let: dE = 13.6*(1/4 - 1/ni^2)
answer: 1240/dE
unit: nm
dp: 0
step: $\Delta E=13.6\left(\dfrac1{2^2}-\dfrac1{ {{ni}}^2 }\right)={{dE}}$ eV
step: $\lambda=\dfrac{1240}{\Delta E}=$ **{{1240/dE:0}} nm** (Balmer series)
```

```ng-draw
id: draw-energy-levels
title: Draw the hydrogen energy-level diagram with three series
svg: ref: notes#ch12-levels
time: 4
```

**In one breath:** Jumps down the ladder emit photons with $1/\lambda=R(1/n_f^2-1/n_i^2)$; ending on n = 1 gives Lyman (UV), on n = 2 Balmer (visible), on n = 3 Paschen (IR).

## De Broglie's explanation of Bohr's condition

*NCERT 12.6 · Equation 12.12 · Figure 12.8*

Why should angular momentum be [[quantised|quantisation]]? Bohr could not say. Ten years later de Broglie could. A plucked string keeps only the waves that fit between its ends. An electron in orbit is a wave with no ends, so it must fit onto itself: after one turn it has to meet its own start in step, a [[standing wave|standing-wave]].

```ng-figure
id: ch12-standing
title: An orbit must fit its own wave
svg:
<svg viewBox="0 0 344 180" role="img" aria-label="Left: exactly four wavelengths fit round the circle and the wave closes on itself. Right: 4.4 wavelengths do not close, and the second turn cancels the first" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="84" cy="82" r="50" stroke-dasharray="3 4" stroke-width="1"/><circle cx="84" cy="82" r="4.5" fill="#E0B400" stroke="none"/><path class="u" stroke-width="2.2" d="M134,82L137.2,78.3L139.8,74.2L141.6,69.8L142.4,65.2L142.1,60.9L140.6,56.8L138,53.3L134.4,50.5L130.2,48.5L125.4,47.2L120.6,46.7L115.8,46.7L111.3,47L107.3,47.5L103.8,47.7L100.8,47.5L98.2,46.8L95.9,45.3L93.7,43.1L91.3,40.4L88.7,37.1L85.7,33.7L82.2,30.4L78.3,27.4L74,25.2L69.5,23.8L65,23.6L60.8,24.5L57,26.6L53.8,29.7L51.4,33.6L49.7,38.2L48.9,43L48.6,47.8L48.8,52.5L49.3,56.8L49.6,60.5L49.7,63.7L49.2,66.5L48.1,68.9L46.3,71.2L43.8,73.5L40.8,75.9L37.4,78.7L34,82L30.8,85.7L28.2,89.8L26.4,94.2L25.6,98.8L25.9,103.1L27.4,107.2L30,110.7L33.6,113.5L37.8,115.5L42.6,116.8L47.4,117.3L52.2,117.3L56.7,117L60.7,116.5L64.2,116.3L67.2,116.5L69.8,117.2L72.1,118.7L74.3,120.9L76.7,123.6L79.3,126.9L82.3,130.3L85.8,133.6L89.7,136.6L94,138.8L98.5,140.2L103,140.4L107.2,139.5L111,137.4L114.2,134.3L116.6,130.4L118.3,125.8L119.1,121L119.4,116.2L119.2,111.5L118.7,107.2L118.4,103.5L118.3,100.3L118.8,97.5L119.9,95.1L121.7,92.8L124.2,90.5L127.2,88.1L130.6,85.3L134,82"/><text x="84" y="168" text-anchor="middle" fill="currentColor" stroke="none">fits: 4 waves</text><circle cx="258" cy="82" r="50" stroke-dasharray="3 4" stroke-width="1"/><circle cx="258" cy="82" r="4.5" fill="#E0B400" stroke="none"/><path class="u" stroke-width="2.2" d="M308,82L311.5,78.3L314.4,74.1L316.3,69.6L316.9,65.1L316.3,60.8L314.2,57L311,53.8L306.8,51.5L302,50L296.9,49.3L291.9,49.2L287.3,49.5L283.2,49.7L279.8,49.7L277,49L274.8,47.6L272.8,45.4L270.9,42.3L268.8,38.5L266.4,34.4L263.4,30.3L259.9,26.5L256,23.6L251.7,21.7L247.3,21.1L243,21.9L239.2,24.1L236,27.5L233.5,31.7L231.8,36.5L230.7,41.5L230.1,46.3L229.8,50.7L229.4,54.4L228.6,57.3L227.2,59.7L225.1,61.4L222.1,62.9L218.4,64.4L214.1,66L209.6,68.1L205.2,70.8L201.4,74L198.4,77.8L196.6,82L196.2,86.3L197.1,90.6L199.5,94.4L202.9,97.8L207.2,100.5L211.9,102.5L216.6,104L221.1,105.1L225,106L228.2,107L230.6,108.4L232.4,110.5L233.6,113.3L234.5,116.8L235.4,121.1L236.7,125.7L238.4,130.5L240.8,135.1L243.8,138.9L247.4,141.9L251.5,143.5L255.8,143.8L260.1,142.7L264.1,140.3L267.7,136.8L270.6,132.6L273,128.1L274.8,123.7L276.4,119.7L277.8,116.3L279.4,113.7L281.4,112L284.1,110.9L287.4,110.4L291.4,110.1L296,109.6L301,108.9L305.9,107.5L310.5,105.4L314.3,102.5L317.1,99L318.6,94.9L318.8,90.5L317.5,86.2L315.1,82"/><path stroke="#E0B400" stroke-width="1.6" d="M315.1,82L311.7,78.2L307.7,75L303.5,72.3L299.5,70.1L296.1,68.1L293.4,66.2L291.6,64.2L290.6,61.7L290.3,58.6L290.4,54.8L290.7,50.4L290.8,45.6L290.4,40.5L289.4,35.5L287.5,31L284.7,27.2L281.2,24.6L277.1,23.2L272.6,23.2L268.1,24.6L263.8,27L259.8,30.2L256.3,33.9L253.3,37.6L250.8,41L248.5,43.7L246.2,45.7L243.7,46.7L240.9,46.9L237.5,46.4L233.4,45.6L228.9,44.7L223.9,44.1L218.7,44.1L213.8,44.9L209.4,46.7L205.8,49.4L203.3,52.9L202,57.1L202.1,61.7L203.4,66.3L205.7,70.9L208.7,75.1L211.9,78.8L215.1,82L217.8,84.8L219.7,87.4L220.8,89.9L221,92.6L220.4,95.7L219.1,99.3L217.6,103.5L216.2,108.1L215.1,113.1L214.8,118.2L215.5,123.1L217.1,127.4L219.9,130.8L223.5,133.2L227.8,134.3L232.5,134.2L237.4,133L242.1,131L246.4,128.4L250.3,125.7L253.7,123.2L256.6,121.3L259.3,120.1L262,119.9L264.8,120.6L268,122.1L271.7,124.1L275.9,126.2L280.5,128.1L285.4,129.5L290.4,130.1L295.1,129.5L299.3,127.8L302.6,125L304.8,121.3L305.9,116.8L305.9,111.9L304.9,107L303.2,102.1L301.1,97.7L299,93.8L297.3,90.3L296.2,87.4L295.9,84.7L296.6,82"/><text x="258" y="168" text-anchor="middle" fill="currentColor" stroke="none">does not fit: 4.4 waves</text></svg>
caption: Left: after one turn the wave meets itself in step, so it lasts. Right: the second turn (gold) is out of step with the first, and turn after turn the wave cancels itself.
part: 84, 20 | One wavelength | Four of these make the circumference of n = 4.
part: 34, 82 | The orbit | Its length is 2πr.
part: 320, 82 | Ends do not meet | This orbit is not allowed.
```

So the circumference holds a whole number of wavelengths, $2\pi r_n=n\lambda$. With the [[de Broglie wavelength|de-broglie-wavelength]] $\lambda=\dfrac{h}{mv}$:

$$2\pi r_n=\frac{nh}{mv}$$

$$mv r_n=\frac{nh}{2\pi}$$

That is Bohr's second postulate, and $n$ now has a meaning you can see: the number of waves round the orbit.

```ng-numerical
id: orbit-wavelength
title: Electron wavelength in a Bohr orbit
question: Using $r_n=0.0529\,n^2$ nm and $2\pi r_n=n\lambda$, find the de Broglie wavelength of the electron in the $n={{n}}$ orbit of hydrogen.
var: n | 1 | 5 | 1
let: r = 0.0529*n^2
answer: 2*pi*r/n
unit: nm
dp: 3
tol: 2
step: $r_{ {{n}} }=0.0529\times{{n}}^2={{r:4}}$ nm
step: $\lambda=\dfrac{2\pi r_n}{n}=\dfrac{2\pi\times{{r:4}}}{ {{n}} }=$ **{{2*pi*r/n:3}} nm** (it grows as $n$: the orbit grows as $n^2$ but holds $n$ waves)
```

```ng-draw
id: draw-standing-wave
title: Draw the electron wave that fits the n = 4 orbit
svg: ref: notes#ch12-standing
time: 3
```

**In one breath:** An orbit is allowed only if a whole number of electron waves fits round it: $2\pi r=n\lambda$ gives $mvr=nh/2\pi$.

## How far Bohr's model goes

*NCERT 12.6 · Points to Ponder 3 to 7 · Exercise Q12.9*

With three postulates Bohr got the size of hydrogen, its ionisation energy and its whole spectrum. Then the model runs out:

- **Only one electron.** Even helium defeats it. Its two electrons repel each other about as strongly as the nucleus pulls them, and the model has no place for that force. (Planets hardly feel one another, so the Solar System copes.)
- **No brightness.** It gives the frequencies of the lines but not why some are strong and others weak.
- **No true path.** A sharp orbit would mean an exact position and momentum together, against the [[uncertainty principle|uncertainty-principle]]. In [[quantum mechanics|quantum-mechanics]] Bohr's orbits become regions where the electron is likely to be found.

One result shows how the new physics joins the old. Bohr's light does not have the frequency of the orbit, unless $n$ is very large.

```ng-fill
id: orbit-and-light
title: How does the light compare with the orbit?
cols: Jump | Light frequency ÷ orbit frequency
row: n = 2 to 1 | [[3.0]]
row: n = 10 to 9 | [[1.17]]
row: n = 100 to 99 | [[1.015]]
row: n very large | [[1: classical physics returns]]
```

The rule $L=nh/2\pi$ would even fit the Earth going round the Sun, with $n$ about $2.6\times10^{74}$. Next to that, one step up or down is far too small to notice. That is why nobody sees jumps in large things.

**In one breath:** Bohr's model works for one-electron atoms and gives frequencies, not brightness; for large $n$ it blends into classical physics, and quantum mechanics has replaced its orbits.

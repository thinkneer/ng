# Lecture 5 · Time and Distance

**Read the lecture:** [Feynman Lectures, Vol I, Lecture 5](https://www.feynmanlectures.caltech.edu/I_05.html), free on Caltech's site. Read it once straight through, then come back here to understand it, draw it and test yourself.

Before you can study motion you need two measurements: how long, and how far. They sound too obvious to need a lecture, but Feynman shows that measuring time and distance across the whole range of nature, from the flicker inside a nucleus to the age of the universe, from the size of a proton to the distance of a galaxy, takes a chain of clever tricks, each one calibrated against the last. This chapter walks that chain, puts numbers on every link and ends with a reminder that neither time nor distance is quite as simple as it looks.

:::tip You need from earlier
- Units, significant figures and powers of ten (Class 11 Physics, Units and Measurement)
- The simple pendulum and its period (Class 11 Physics, Oscillations)
- Radioactive decay and half-life (Class 12 Physics, Nuclei; Lecture 3)
- Wavelength of light, interference and diffraction (Class 12 Physics, Wave Optics)
:::

## 5-1 · Motion

Physics is largely the study of how things move, and to describe any motion you must be able to say *where* something is and *when*. So we need ways to measure both. Feynman's attitude is practical: a quantity like time is defined by how we measure it. We will not worry about what time "really is"; we will ask what we can count.

The big idea of the whole lecture is the **[[order of magnitude|order-of-magnitude]]**: the power of ten that tells you roughly how big something is. Times in nature run over about 40 powers of ten, and distances over about 40 more. No single instrument covers that range, so each new range is measured by a new method checked against the one before it.

```ng-explain
id: l05-define-by-measuring
prompt: In two lines, explain what it means to define time "by the way we measure it", and why physicists are happy with such a definition.
lines: 2
```

**In one breath:** describing motion needs measurements of time and distance. Each is defined by the way we measure it, and because nature spans so many powers of ten, a chain of methods is needed.

## 5-2 · Time

How do you measure time? You count something that repeats. A day, a heartbeat, the swing of a **[[pendulum]]**. The trick is to find a repeating event that is regular, so that each repeat takes the same time. Galileo is said to have timed a swinging lamp against his own pulse and found that the swings kept the same rhythm even as they died down. A pendulum's **[[period]]** depends on its length and on $g$, but hardly at all on how wide it swings, as long as the swing is small:

:::formula Period of a simple pendulum
$T = 2\pi\sqrt{\dfrac{L}{g}}$

$L$ = length to the centre of the bob (m), $g = 9.8$ m/s². Small swings only.
:::

Easy example: a 1 m pendulum on Earth has $T = 2\pi\sqrt{1/9.8} = 2.0$ s. A pendulum about 99 cm long ticks once each way every second, which is why old grandfather clocks are so tall.

```ng-figure
id: l05-pendulum
title: A simple pendulum
svg:
<svg viewBox="0 0 260 205" role="img" aria-label="A bob hangs on a string from a fixed pivot; it is drawn swung out to one side, with a dashed rest position and the arc of its swing" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M80,20 H180" stroke-width="4"/>
<path d="M90,20 l-8,-8 M110,20 l-8,-8 M130,20 l-8,-8 M150,20 l-8,-8 M170,20 l-8,-8" stroke-width="1"/>
<path d="M130,20 V160" stroke-dasharray="4 4" stroke-width="1"/>
<circle cx="130" cy="160" r="10" stroke-dasharray="3 3" stroke-width="1"/>
<path d="M71,147 A140,140 0 0 0 189,147" class="u" stroke-dasharray="5 4"/>
<path d="M130,20 L189,147" stroke-width="2"/>
<circle cx="189" cy="147" r="11" class="uf" stroke="none"/>
<g fill="currentColor" stroke="none">
<text x="176" y="76">length L</text>
<text x="206" y="182" text-anchor="middle">bob</text>
<text x="215" y="24">pivot</text>
<text x="130" y="198" text-anchor="middle">there and back: one period T</text>
</g>
</svg>
caption: Our sketch: the bob swings along an arc about the pivot; one full swing there and back takes one period T, nearly the same for small and slightly larger swings.
part: 130, 20 | Pivot | Fixed point the string hangs from.
part: 150, 63 | String of length L | Measured from the pivot to the centre of the bob.
part: 189, 147 | Bob | The weight; its mass does not change the period.
part: 100, 157 | Arc of the swing | Small swings keep almost the same period as they die down.
```

```ng-draw
id: l05-draw-pendulum
title: Draw a pendulum and mark L and one period
svg: ref: notes#l05-pendulum
time: 3
```

```ng-graph
id: l05-pendulum-graph
title: How the period grows with length
x: length L (m) | 0 | 4
y: period T (s) | 0 | 10
curve: T | 2*pi*sqrt(x/g)
slider: g | $g$ (m/s²) | 1 | 25 | 0.1 | 9.8
preset: Earth | g=9.8
preset: Moon | g=1.6
preset: Jupiter | g=24.8
note: Four times the length gives only twice the period. On the Moon, with weaker gravity, the same pendulum swings about 2.5 times slower.
```

```ng-numerical
id: l05-pendulum-period
title: Time a pendulum
question: A pendulum has length {{L}} m. What is its period for small swings on Earth? ($g = 9.8$ m/s²)
var: L | 0.25 | 3 | 0.25
answer: 2*pi*sqrt(L/9.8)
unit: s
dp: 2
tol: 2
step: $T = 2\pi\sqrt{L/g} = 2\pi\sqrt{ {{L}}/9.8 }$
step: $\sqrt{ {{L}}/9.8 } = {{sqrt(L/9.8):3}}$ s
step: $T =$ **{{2*pi*sqrt(L/9.8):2}} s**
```

How do we know a pendulum is regular? Only by comparing it with other clocks. If a pendulum, a quartz crystal and the turning Earth all keep step with one another, we trust all three. Time measurement is really this: agreement among many independent repeating things.

**In one breath:** we measure time by counting a regular repeating event. A pendulum's period, $2\pi\sqrt{L/g}$, depends on length and gravity but not on the size of a small swing; clocks are trusted because many of them agree.

## 5-3 · Short times

For times much shorter than a second we need faster repeating things. An electrical circuit can oscillate millions of times a second, and an **[[oscilloscope]]** draws a moving voltage as a line on a screen, so you can see and count oscillations a millionth of a second apart. Each faster method is checked against a slower one: a circuit oscillating at a known multiple of a slower one, and so on down.

A useful ruler for very short times is light itself. Light travels $3.0\times10^8$ m/s, so in one **[[nanosecond]]** ($10^{-9}$ s) it goes 30 cm. Measuring the distance a fast particle travels before it decays gives its lifetime even when that lifetime is far too short for any clock.

```ng-mnemonic
id: l05-nanosecond-foot
title: How far light goes in a nanosecond
trick: **One nanosecond, one ruler**
meaning: In $10^{-9}$ s light travels about **30 cm**, the length of a school ruler.
prompt: How far does light travel in one nanosecond?
```

The shortest times physics talks about come from the nucleus. The time for light to cross a nucleus, about $10^{-15}$ m, is

$$t = \frac{10^{-15}}{3\times10^8} \approx 3\times10^{-24}\ \text{s},$$

and the fastest nuclear processes take about that long. We cannot time them directly; we infer them from theory and from how sharply defined the energies involved are.

```ng-numerical
id: l05-light-time
title: How long does light take?
question: How long does light take to travel {{d}} m? Give the answer in nanoseconds. ($c = 3.00\times10^8$ m/s)
var: d | 0.3 | 30 | 0.3
answer: d/3e8*1e9
unit: ns
dp: 1
tol: 2
step: $t = \dfrac{d}{c} = \dfrac{ {{d}} }{3.00\times10^8}$ s
step: $t =$ **{{d/3e8*1e9:1}} ns**
```

**In one breath:** short times are measured with fast electrical oscillations and with light, which goes 30 cm in a nanosecond; the briefest nuclear events, near $10^{-24}$ s, are known only indirectly.

## 5-4 · Long times

For times longer than a human life we need slow clocks. Tree rings count years. For thousands to billions of years the best clocks are radioactive. A radioactive [[isotope]] decays at a fixed rate measured by its **[[half-life]]**, whatever the temperature or chemistry around it, so the fraction left is a clock that cannot be bribed. This is **[[radioactive dating]]**. Carbon-14 (half-life 5730 years) dates wood and bones up to about 50 000 years; uranium-238 (half-life 4.5 billion years) dates the oldest rocks.

:::formula Fraction left after time t
$\dfrac{N}{N_0} = \left(\tfrac12\right)^{t/T_{1/2}}$

After one half-life, half is left; after two, a quarter.
:::

```ng-numerical
id: l05-uranium-left
title: How much uranium is left?
question: Uranium-238 has a half-life of 4.5 billion years. What percentage of the uranium-238 in a rock is still there after {{t}} billion years?
var: t | 0.5 | 13.5 | 0.5
answer: 100*0.5^(t/4.5)
unit: %
dp: 1
tol: 2
step: $\dfrac{t}{T_{1/2}} = \dfrac{ {{t}} }{4.5} = {{t/4.5:3}}$ half-lives
step: $\dfrac{N}{N_0} = (0.5)^{ {{t/4.5:3}} }$
step: Left $=$ **{{100*0.5^(t/4.5):1}} %**
```

Using such clocks, the oldest rocks on Earth and meteorites give the age of the solar system, about 4.5 billion years. The universe itself is older, about 14 billion years, an age found from how fast the [[galaxies|galaxy]] are flying apart.

```ng-fill
id: l05-time-ladder
title: A ladder of times
cols: Event | Rough time
row: Light crosses a nucleus | [[$10^{-24}$ s]]
row: One vibration of visible light | [[$10^{-15}$ s]]
row: Light travels 30 cm | [[$10^{-9}$ s]]
row: One heartbeat | [[1 s]]
row: One year | [[$3\times10^7$ s]]
row: Age of the Earth | [[$4.5\times10^9$ years]]
row: Age of the universe | [[about $1.4\times10^{10}$ years]]
```

**In one breath:** long times are measured with radioactive clocks, whose half-lives never change; they give the Earth's age, about 4.5 billion years, while the expanding universe gives about 14 billion years.

## 5-5 · Units and standards of time

To compare measurements everywhere we need an agreed unit and a **standard**: one carefully kept thing that defines it. For centuries the standard of time was the turning Earth, and a second was $1/86\,400$ of a mean day. But the Earth is not a perfect clock: tides act as a brake, and days lengthen by a couple of milliseconds each century, with small irregular wobbles too.

Feynman pointed to a better standard: the vibration of atoms, which are all identical and never wear out. Since 1967 the second has been defined by an **[[atomic clock]]**: it is the time of exactly 9 192 631 770 vibrations of the radiation from caesium-133 atoms. The best atomic clocks today would drift by less than a second over the age of the universe.

:::formula How much a clock drifts
drift $=$ fractional error $\times$ time run

A clock good to 1 part in $10^9$ is off by 0.03 s in a year.
:::

```ng-numerical
id: l05-clock-drift
title: How far off will the clock be?
question: A clock keeps time to 1 part in $10^{ {{n}} }$. How many microseconds can it be off after one year ($3.15\times10^7$ s)?
var: n | 8 | 15 | 1
answer: 3.15e7*10^(-n)*1e6
unit: μs
dp: 3
tol: 2
step: Drift $= 3.15\times10^{7}\times10^{-{{n}} }$ s
step: $=$ **{{3.15e7*10^(-n)*1e6:3}} μs**
```

```ng-compare
id: l05-earth-vs-caesium
title: Two standards of time
cols: Turning Earth | Caesium atoms
row: Unit it gave | $1/86\,400$ of a mean day | 9 192 631 770 vibrations
row: Steady? | no: tides slow it, it wobbles | every caesium atom is identical
row: Can be copied? | only one Earth | any lab can build one
row: Used as the standard | until the 1960s | since 1967
```

**In one breath:** a unit needs a standard that everyone can reproduce. The spinning Earth is slowing and wobbling, so since 1967 the second has been fixed by caesium atoms, which are identical everywhere and never age.

## 5-6 · Large distances

Distances we can walk are measured with rulers. For anything we cannot reach we use **[[triangulation]]**: measure a baseline, measure the angles to a far object from each end, and the triangle fixes its distance. Surveyors map mountains this way. For the Moon and planets we now bounce radar or laser pulses and time the echo: a pulse to the Moon and back takes about 2.6 s, so the Moon is about $3.8\times10^8$ m away.

For stars the largest baseline we have is the Earth's orbit. Look at a nearby star in January and again in July: it shifts slightly against the far background stars. This shift is **[[parallax]]**. Hold a finger up and look at it with one eye, then the other: the finger jumps. The farther the finger, the smaller the jump.

```ng-figure
id: l05-parallax
title: Parallax of a nearby star
svg:
<svg viewBox="0 0 320 205" role="img" aria-label="The Earth on opposite sides of its orbit around the Sun in January and July; lines from both positions meet at a nearby star, which seems to shift against far background stars" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<g fill="currentColor" stroke="none"><circle cx="150" cy="12" r="1.6"/><circle cx="185" cy="18" r="1.6"/><circle cx="270" cy="10" r="1.6"/><circle cx="300" cy="22" r="1.6"/><circle cx="120" cy="24" r="1.6"/></g>
<ellipse cx="80" cy="160" rx="50" ry="14" stroke-dasharray="4 4" stroke-width="1"/>
<circle cx="80" cy="160" r="9" fill="#E0B400" stroke="none"/>
<circle cx="30" cy="160" r="6" class="uf" stroke="none"/>
<circle cx="130" cy="160" r="6" class="uf" stroke="none"/>
<path d="M30,160 L230,40 M130,160 L230,40" class="u"/>
<circle cx="230" cy="40" r="5" fill="currentColor" stroke="none"/>
<path d="M200,58 A35,35 0 0 1 208,67" stroke="#E0B400" stroke-width="2"/>
<g fill="currentColor" stroke="none">
<text x="200" y="12" text-anchor="middle">distant stars</text>
<text x="255" y="44">near star</text>
<text x="80" y="134" text-anchor="middle">Sun</text>
<text x="30" y="194" text-anchor="middle">January</text>
<text x="130" y="194" text-anchor="middle">July</text>
<text x="196" y="112">distance d</text>
<text x="178" y="72">2p</text>
</g>
</svg>
caption: Our sketch (angles hugely exaggerated): from opposite sides of its orbit, the Earth sees a nearby star in slightly different directions. Half that change, p, is the star's parallax.
part: 80, 160 | Sun | The baseline is the orbit: 1 AU from the Sun to each Earth position.
part: 30, 160 | Earth in January | One end of a 2 AU baseline.
part: 130, 160 | Earth in July | The other end; the star seems to shift against the background.
part: 230, 40 | Near star | The smaller its parallax p, the farther it is: d = 1/p parsecs.
```

```ng-draw
id: l05-draw-parallax
title: Draw parallax from the Earth's orbit
svg: ref: notes#l05-parallax
time: 3
```

For a small angle, distance = baseline ÷ angle (in radians). Astronomers define a convenient unit from this: the **[[parsec]]**, the distance at which a star has a parallax of one second of arc using the Sun–Earth distance, the **[[astronomical unit]]**, as baseline. One parsec is $3.09\times10^{16}$ m, or 3.26 **[[light-years|light-year]]**.

:::formula Distance from parallax
$d = \dfrac{1\ \text{AU}}{p\ (\text{rad})}$, so $d\ (\text{parsec}) = \dfrac{1}{p\ (\text{arcsec})}$

1 pc $= 3.09\times10^{16}$ m $= 3.26$ light-years.
:::

```ng-derive
id: l05-derive-parsec
title: How big is a parsec?
prompt: A star has a parallax of one second of arc, measured with a baseline of 1 AU $= 1.496\times10^{11}$ m. Using the small-angle rule, find its distance in metres and in light-years ($1$ ly $= 9.46\times10^{15}$ m).
time: 5
check: $1'' = \dfrac{1}{3600}\times\dfrac{\pi}{180} = 4.85\times10^{-6}$ rad | 1
check: Small angle: $d = \dfrac{\text{baseline}}{\theta}$ | 1
check: $d = \dfrac{1.496\times10^{11}}{4.85\times10^{-6}} = 3.09\times10^{16}$ m | 1
check: $d = 3.26$ light-years | 1
```

```ng-numerical
id: l05-parallax-distance
title: Distance of a star from its parallax
question: A star shows a parallax of {{p}} seconds of arc. How far away is it in light-years? (1 parsec = 3.26 light-years)
var: p | 0.05 | 0.8 | 0.05
answer: 3.26/p
unit: light-years
dp: 1
tol: 2
step: $d = \dfrac{1}{p} = \dfrac{1}{ {{p}} } = {{1/p:2}}$ pc
step: $d = {{1/p:2}}\times3.26 =$ **{{3.26/p:1}} light-years**
```

Parallax works out to a few thousand light-years with modern satellites. Beyond that, astronomers use brightness: if two stars of a known kind give out the same power, the fainter one is farther, with brightness falling as the square of the distance. With such "standard candles" the ladder reaches other galaxies, millions and billions of light-years away. Each rung is calibrated on the one below.

```ng-steps
id: l05-distance-ladder
title: Climbing the ladder of distances
step: **Rulers and surveying:** measure a baseline on the ground; triangulation gives mountains and the size of the Earth.
step: **Radar and laser echoes:** time a pulse there and back to find the Moon, the planets and the astronomical unit.
step: **Parallax:** use the Earth's orbit as a baseline to find nearby stars, up to thousands of light-years.
step: **Standard candles:** compare the brightness of stars of a known power to reach other galaxies.
step: **Each rung checks the next:** every method is calibrated on the one below it, so an error at the bottom spreads upwards.
```

```ng-mnemonic
id: l05-parsec-rule
title: The parallax rule
trick: **Small shift, far star: one over p**
meaning: Distance in **parsecs** is **1 ÷ parallax** in seconds of arc; 1 parsec ≈ **3.26** light-years.
prompt: How do you get a star's distance in parsecs from its parallax?
```

**In one breath:** far distances come from triangles and echoes. The Earth's orbit gives a 2 AU baseline, and a star's parallax $p$ in arcseconds gives its distance, $1/p$ parsecs; brightness of known stars carries the ladder out to galaxies.

## 5-7 · Short distances

Going down in size, a microscope can show things down to about the **[[wavelength]]** of light, roughly $5\times10^{-7}$ m. Smaller than that, light blurs everything. Atoms, about $10^{-10}$ m across, are measured indirectly: X-rays, whose wavelength is close to the spacing of atoms, are scattered by a crystal into a pattern from which the spacing can be worked out. This scattering is **[[diffraction]]**.

How do you measure the size of a nucleus, ten thousand times smaller than an atom? Fire particles at a thin sheet and count how many are knocked out of the beam. Each nucleus blocks an area, its **[[cross-section]]**, $\sigma = \pi r^2$. If the sheet has $n$ nuclei per cubic metre and thickness $x$, the fraction of the beam that hits a nucleus is about $n\sigma x$ (while that is small). Measure the fraction, and you have the size.

:::formula Fraction of a beam stopped by a thin sheet
fraction $\approx n\sigma x$, with $\sigma = \pi r^2$

$n$ = nuclei per m³, $x$ = thickness (m). Valid while the fraction is small.
:::

```ng-numerical
id: l05-cross-section
title: How much of the beam does lead stop?
question: Lead has about $3.3\times10^{28}$ nuclei per m³, each of radius about $7\times10^{-15}$ m. What percentage of a beam of neutrons is knocked out by a lead sheet {{x}} mm thick?
var: x | 1 | 20 | 1
let: s = pi*(7e-15)^2
answer: 100*3.3e28*s*x/1000
unit: %
dp: 2
tol: 2
step: $\sigma = \pi r^2 = \pi\times(7\times10^{-15})^2 = {{s*1e28:2}}\times10^{-28}$ m²
step: Fraction $= n\sigma x = 3.3\times10^{28}\times{{s*1e28:2}}\times10^{-28}\times{{x/1000}}$
step: $\approx$ **{{100*3.3e28*s*x/1000:2}} %**
```

The answer: nuclei have radii of a few times $10^{-15}$ m, a unit called the **[[femtometre]]** (or fermi). The lecture's ladder of distances thus runs from about $10^{-15}$ m to about $10^{26}$ m, the farthest galaxies we can see.

```ng-fill
id: l05-distance-ladder-sizes
title: A ladder of distances
cols: Object | Rough size or distance
row: A nucleus | [[$10^{-15}$ m]]
row: An atom | [[$10^{-10}$ m]]
row: Wavelength of visible light | [[$5\times10^{-7}$ m]]
row: Earth to Moon | [[$3.8\times10^8$ m]]
row: One light-year | [[$9.5\times10^{15}$ m]]
row: Farthest galaxies seen | [[about $10^{26}$ m]]
```

Feynman ends with two warnings. First, relativity mixes time and distance: observers moving relative to each other disagree about both, so they are better thought of together as space-time. Second, quantum mechanics sets a limit: you cannot know a particle's position and its momentum both exactly, the [[uncertainty principle]] of Lecture 2. Time and distance are where physics starts, but they are not as simple as they look.

How long is a human life in these units? A Feynman-style estimate.

:::skeleton Estimate: heartbeats in a lifetime
**Given:** about 70 beats a minute; a life of about 70 years.<br>
**To find:** the number of heartbeats $N$.

$$\text{min per year} = 60\times24\times365$$

$$\text{min per year} \approx 5.3\times10^5$$

$$N = 70\times5.3\times10^5\times70$$

$$\boxed{N \approx 2.6\times10^9}$$

A few billion beats: a lifetime is about $2\times10^9$ s, roughly one beat per second.
:::

:::tip Where Feynman goes next
Lecture 8 uses time and distance to define speed and acceleration; Lectures 15 to 17 show how relativity mixes them into space-time; Lecture 37 returns to the uncertainty principle; Lecture 6 explains the probability behind radioactive decay.
:::

**In one breath:** below the wavelength of light, sizes come from scattering: X-ray diffraction gives atoms ($10^{-10}$ m), and beam losses $n\sigma x$ give nuclei ($10^{-15}$ m). Relativity and the uncertainty principle warn that time and distance are not absolute.

## Explain it to a friend

Feynman's test of understanding: can you explain it simply to someone who has not studied it? Close the app and do this on paper first.

```ng-explain
id: l05-explain-to-a-friend
prompt: Explain to a friend in Class 9, in six lines and without formulas, (a) how we know how long a second is, (b) how astronomers find the distance to a nearby star, and (c) how a rock can be dated as billions of years old.
lines: 6
answer: (a) A second is defined by counting a fixed huge number of vibrations of caesium atoms, which are the same everywhere and never wear out. (b) Look at the star from opposite sides of the Earth's orbit, six months apart; it shifts slightly against far stars, and the smaller the shift, the farther the star, as with a finger seen with one eye and then the other. (c) Radioactive atoms in the rock decay at a fixed rate; measuring how much is left tells how long it has been decaying.
```

**In one breath:** time is measured by counting regular repeats, from caesium vibrations to radioactive half-lives, and distance by rulers, triangles, echoes, parallax, brightness and scattering, each method checked against the last across forty powers of ten.

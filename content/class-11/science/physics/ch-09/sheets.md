# Ch 9 · Mechanical Properties of Fluids — sheets

## Derivation sheet: Bernoulli’s equation

*Length: one page · 9 minutes*

**To prove:** $P+\tfrac12\rho v^2+\rho gh$ is constant along a streamline.

<figure class="fig">
<svg viewBox="0 0 340 196" role="img" aria-label="A pipe that rises and gets narrower; the same small volume enters below and leaves above" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,150H110C150,150 160,66 200,66H320V36H190C150,36 140,104 100,104H20Z" class="uf" fill="currentColor" fill-opacity="0.2" stroke="none"/><path d="M20,104H100C140,104 150,36 190,36H320M20,150H110C150,150 160,66 200,66H320" stroke-width="1.6"/><path d="M20,184L320,184" stroke-width="1.8"/><path d="M26,184L21,190" stroke-width="1"/><path d="M36,184L31,190" stroke-width="1"/><path d="M46,184L41,190" stroke-width="1"/><path d="M56,184L51,190" stroke-width="1"/><path d="M66,184L61,190" stroke-width="1"/><path d="M76,184L71,190" stroke-width="1"/><path d="M86,184L81,190" stroke-width="1"/><path d="M96,184L91,190" stroke-width="1"/><path d="M106,184L101,190" stroke-width="1"/><path d="M116,184L111,190" stroke-width="1"/><path d="M126,184L121,190" stroke-width="1"/><path d="M136,184L131,190" stroke-width="1"/><path d="M146,184L141,190" stroke-width="1"/><path d="M156,184L151,190" stroke-width="1"/><path d="M166,184L161,190" stroke-width="1"/><path d="M176,184L171,190" stroke-width="1"/><path d="M186,184L181,190" stroke-width="1"/><path d="M196,184L191,190" stroke-width="1"/><path d="M206,184L201,190" stroke-width="1"/><path d="M216,184L211,190" stroke-width="1"/><path d="M226,184L221,190" stroke-width="1"/><path d="M236,184L231,190" stroke-width="1"/><path d="M246,184L241,190" stroke-width="1"/><path d="M256,184L251,190" stroke-width="1"/><path d="M266,184L261,190" stroke-width="1"/><path d="M276,184L271,190" stroke-width="1"/><path d="M286,184L281,190" stroke-width="1"/><path d="M296,184L291,190" stroke-width="1"/><path d="M306,184L301,190" stroke-width="1"/><path d="M316,184L311,190" stroke-width="1"/><path d="M66,127L66,184" stroke-width="1" stroke-dasharray="3 3"/><text x="72" y="176" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">h<tspan dy="3" font-size="9">1</tspan></text><path d="M284,51L284,184" stroke-width="1" stroke-dasharray="3 3"/><text x="290" y="130" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">h<tspan dy="3" font-size="9">2</tspan></text><rect x="36" y="105" width="18" height="44" fill="#E0B400" stroke="none"/><rect x="36" y="105" width="18" height="44" stroke-width="1"/><rect x="270" y="37" width="28" height="28" fill="#E0B400" stroke="none"/><rect x="270" y="37" width="28" height="28" stroke-width="1"/><path d="M4,127L24,127" stroke-width="2.6" stroke="currentColor"/><path d="M32,127L24,130.6L24,123.4Z" stroke="none" fill="currentColor"/><text x="20" y="93" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">P<tspan dy="3" font-size="9">1</tspan>, v<tspan dy="3" font-size="9">1</tspan></text><path d="M336,51L312,51" stroke-width="2.6" stroke="currentColor"/><path d="M304,51L312,47.4L312,54.6Z" stroke="none" fill="currentColor"/><text x="262" y="25" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">P<tspan dy="3" font-size="9">2</tspan>, v<tspan dy="3" font-size="9">2</tspan></text>
</svg>
<figcaption>Equal volumes, in below and out above.</figcaption>
</figure>

1. An ideal liquid (incompressible, no viscosity) flows steadily. In a short time Δt it moves by $v_1\Delta t$ at the lower end and $v_2\Delta t$ at the upper end.

2. By continuity both volumes are equal:

$$A_1v_1\Delta t=A_2v_2\Delta t=\Delta V$$

3. Work done on the liquid from behind and from the front:

$$W=P_1\Delta V-P_2\Delta V$$

4. Between the two ends nothing has changed. It is as if a mass ρΔV had been taken from below and set down above:

$$\Delta K=\tfrac12\rho\Delta V(v_2^2-v_1^2)$$

$$\Delta U=\rho\Delta V\,g(h_2-h_1)$$

5. Work–energy theorem, divided by ΔV:

$$P_1-P_2=\tfrac12\rho(v_2^2-v_1^2)+\rho g(h_2-h_1)$$

6. Sort by ends:

$$\boxed{\begin{aligned}&P_1+\tfrac12\rho v_1^2+\rho gh_1\\&=P_2+\tfrac12\rho v_2^2+\rho gh_2\end{aligned}}$$

**Marks examiners look for:** equal volumes with a reason · the minus sign of the work at the upper end · the two conditions of step 1.

**Test it:** v₁ = v₂ = 0 gives back P₁ − P₂ = ρg(h₂ − h₁), the law of depth.

## Derivation sheet: How high does water climb?

*Length: one page · 7 minutes*

**To prove:** $h=\dfrac{2S\cos\theta}{a\rho g}$.

<figure class="fig">
<svg viewBox="0 0 340 198" role="img" aria-label="The curved surface in a narrow glass tube, with angle of contact and tube radius a" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M110,10V190M230,10V190" stroke-width="2.2"/><path d="M110,60Q170,136 230,60V190H110Z" class="uf" fill="currentColor" fill-opacity="0.3" stroke="none"/><path d="M110,60Q170,136 230,60" stroke-width="1.8"/><path d="M110,60L146,104" stroke-width="1.2" stroke-dasharray="4 3"/><path d="M110,88A28,28 0 0 0 127,82" stroke-width="2.4" stroke="#E0B400"/><text x="124" y="104" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">θ</text><text x="170" y="40" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">P<tspan dy="3" font-size="9">a</tspan><tspan dy="-3"> above</tspan></text><text x="170" y="130" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">lower just below</text><text x="170" y="146" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">by 2S/r</text><path d="M110,176L230,176" stroke-width="1.2"/><path d="M170,170L170,182" stroke-width="1.2"/><text x="200" y="170" font-size="13" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">a</text><path d="M98,64L98,38" stroke-width="2.4" stroke="currentColor"/><path d="M98,30L101.6,38L94.4,38Z" stroke="none" fill="currentColor"/><text x="92" y="46" font-size="13" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">S</text><path d="M242,64L242,38" stroke-width="2.4" stroke="currentColor"/><path d="M242,30L245.6,38L238.4,38Z" stroke="none" fill="currentColor"/><text x="248" y="46" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">S</text>
</svg>
<figcaption>The surface hangs on the wall all round.</figcaption>
</figure>

1. In a narrow tube of radius a the surface is part of a sphere of radius r. From the drawing

$$r=\frac a{\cos\theta}$$

2. On the inner side of a curved surface the pressure is higher by 2S/r. Here the air is on the inner side. So just below the surface the liquid has

$$P=P_a-\frac{2S}r=P_a-\frac{2S\cos\theta}a$$

3. Go down by h to the level of the liquid outside. There the pressure in the tube is

$$P_a-\frac{2S\cos\theta}a+h\rho g$$

4. Outside, at the same level, it is $P_a$. Same liquid, same level, same pressure:

$$h\rho g=\frac{2S\cos\theta}a$$

$$\boxed{h=\frac{2S\cos\theta}{a\rho g}}$$

**Marks examiners look for:** r = a/cos θ · “lower below a hollow surface” · equality at one level.

**Test it:** a = 0.5 mm, S = 0.073 N m⁻¹, cos θ = 1: 3.0 cm. A second way: the pull of the edge, 2πaS cos θ, carries the weight πa²hρg. The same result.

## Famous problem: A litre of water bursts a barrel

A closed barrel is full of water. A long thin tube stands upright in its lid. Someone climbs up and pours water into the tube, not even a litre. The barrel bursts. How can so little water do that?

<figure class="fig">
<svg viewBox="0 0 340 196" role="img" aria-label="A full barrel with a ten metre tube on its lid" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,186L320,186" stroke-width="1.8"/><path d="M26,186L21,192" stroke-width="1"/><path d="M36,186L31,192" stroke-width="1"/><path d="M46,186L41,192" stroke-width="1"/><path d="M56,186L51,192" stroke-width="1"/><path d="M66,186L61,192" stroke-width="1"/><path d="M76,186L71,192" stroke-width="1"/><path d="M86,186L81,192" stroke-width="1"/><path d="M96,186L91,192" stroke-width="1"/><path d="M106,186L101,192" stroke-width="1"/><path d="M116,186L111,192" stroke-width="1"/><path d="M126,186L121,192" stroke-width="1"/><path d="M136,186L131,192" stroke-width="1"/><path d="M146,186L141,192" stroke-width="1"/><path d="M156,186L151,192" stroke-width="1"/><path d="M166,186L161,192" stroke-width="1"/><path d="M176,186L171,192" stroke-width="1"/><path d="M186,186L181,192" stroke-width="1"/><path d="M196,186L191,192" stroke-width="1"/><path d="M206,186L201,192" stroke-width="1"/><path d="M216,186L211,192" stroke-width="1"/><path d="M226,186L221,192" stroke-width="1"/><path d="M236,186L231,192" stroke-width="1"/><path d="M246,186L241,192" stroke-width="1"/><path d="M256,186L251,192" stroke-width="1"/><path d="M266,186L261,192" stroke-width="1"/><path d="M276,186L271,192" stroke-width="1"/><path d="M286,186L281,192" stroke-width="1"/><path d="M296,186L291,192" stroke-width="1"/><path d="M306,186L301,192" stroke-width="1"/><path d="M316,186L311,192" stroke-width="1"/><path d="M60,100H150Q166,140 150,184H60Q44,140 60,100Z" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><path d="M60,100H150Q166,140 150,184H60Q44,140 60,100Z" stroke-width="2"/><path d="M52,122L158,122" stroke-width="2.4"/><path d="M52,162L158,162" stroke-width="2.4"/><rect x="102" y="16" width="6" height="84" class="uf" fill="currentColor" fill-opacity="0.6" stroke="none"/><path d="M101,12L101,100" stroke-width="1.4"/><path d="M109,12L109,100" stroke-width="1.4"/><path d="M126,16L126,100" stroke-width="3" stroke="#E0B400"/><path d="M121,16L131,16" stroke-width="1.2"/><path d="M121,100L131,100" stroke-width="1.2"/><text x="135" y="62" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">10 m</text><path d="M76,120L76,111" stroke-width="1.8" stroke="currentColor"/><path d="M76,104L79.2,111L72.8,111Z" stroke="none" fill="currentColor"/><path d="M92,120L92,111" stroke-width="1.8" stroke="currentColor"/><path d="M92,104L95.2,111L88.8,111Z" stroke="none" fill="currentColor"/><path d="M118,120L118,111" stroke-width="1.8" stroke="currentColor"/><path d="M118,104L121.2,111L114.8,111Z" stroke="none" fill="currentColor"/><path d="M134,120L134,111" stroke-width="1.8" stroke="currentColor"/><path d="M134,104L137.2,111L130.8,111Z" stroke="none" fill="currentColor"/><text x="236" y="60" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">300 cm³ in the tube</text><text x="236" y="120" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+ 1 atm everywhere</text><text x="236" y="136" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">in the barrel</text>
</svg>
<figcaption>A thin, high column. The gold height sets the pressure.</figcaption>
</figure>

*Try it on paper first: a tube 10 m high, 0.3 cm² in cross-section, a lid of 0.20 m². How much water is it, and what force lifts the lid?*

<details><summary>Our worked solution</summary>

**The water in the tube:**

$$0.3\ \text{cm}^2\times1000\ \text{cm}=300\ \text{cm}^3$$

About a glass and a half.

**The extra pressure**, everywhere in the barrel:

$$h\rho g=10\times1000\times9.8$$

$$=9.8\times10^4\ \text{Pa}$$

**The force on the lid:**

$$F=9.8\times10^4\times0.20$$

$$\boxed{F\approx2\times10^4\ \text{N}}$$

That is the weight of a two-tonne car, on the lid alone.

**Where does the force come from?** From the walls and hoops of the barrel, which hold against it. The water only passes the pressure on. No work is given away either: the lid moves by a hair, and the level in the tube sinks by metres.

The story is told of Pascal in 1646. Nobody has found a report of it from his time, but the demonstration works in every school laboratory.

**The thought to keep:** pressure asks how high, never how much.

</details>

## Famous problem: The stone in the boat

You sit in a boat on a small pond with a heavy stone. You drop the stone into the water. Does the level of the pond rise, fall or stay?

<figure class="fig">
<svg viewBox="0 0 340 170" role="img" aria-label="A boat with a stone on a pond, and the same boat after the stone lies on the bottom" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M14,60V160H156V60" stroke-width="2"/><rect x="15" y="78" width="140" height="82" class="uf" fill="currentColor" fill-opacity="0.3" stroke="none"/><path d="M14,78L156,78" stroke-width="1"/><path d="M50,76H120L108,98H62Z" stroke-width="1.6"/><path d="M50,76H120L108,98H62Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke="none"/><path d="M76,76L80,62L94,60L100,76Z" fill="currentColor" stroke="none"/><text x="85" y="24" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">before</text><path d="M184,60V160H326V60" stroke-width="2"/><rect x="185" y="86" width="140" height="74" class="uf" fill="currentColor" fill-opacity="0.3" stroke="none"/><path d="M184,86L326,86" stroke-width="1"/><path d="M220,74H290L278,96H232Z" stroke-width="1.6"/><path d="M220,74H290L278,96H232Z" class="uf" fill="currentColor" fill-opacity="0.75" stroke="none"/><path d="M243,159L247,145L261,143L267,159Z" fill="currentColor" stroke="none"/><text x="255" y="24" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">after</text><text x="255" y="52" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">level: ?</text>
</svg>
<figcaption>Before and after. Which way does the level go?</figcaption>
</figure>

*Try it on paper first: how much water does the stone push aside in the boat, and how much on the ground?*

<details><summary>Our worked solution</summary>

Let the stone have the volume V and a density 2.5 times that of water.

**In the boat** it is carried by upthrust. The boat must push aside water of the **same weight** as the stone:

$$V_1=2.5\,V$$

**On the bottom** it pushes aside only its **own volume**:

$$V_2=V$$

Less water is pushed aside, so

$$\boxed{\text{the level falls}}$$

**Check with an extreme case:** a pea made of matter as heavy as a mountain. In the boat it presses the boat deep into the water and the pond rises a lot. On the ground the pea is a pea.

**And a log that floats?** It pushes aside its own weight both times. The level stays.

**The thought to keep:** what floats counts by weight, what has sunk counts by volume.

</details>

## Famous problem: Where to drill the hole?

A tank is filled to the height H and stands on the ground. At which height must you drill a hole so that the jet lands as far away as possible? A deep hole gives a fast jet, a high hole gives a long fall.

<figure class="fig">
<svg viewBox="0 0 340 188" role="img" aria-label="Three jets from a tank: the hole at half height reaches farthest, the upper and the lower hole hit the same spot" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M36,16V176H110V16" stroke-width="2"/><rect x="37" y="26" width="72" height="149" class="uf" fill="currentColor" fill-opacity="0.25" stroke="none"/><path d="M36,26L110,26" stroke-width="1.4"/><path d="M20,178L330,178" stroke-width="1.8"/><path d="M26,178L21,184" stroke-width="1"/><path d="M36,178L31,184" stroke-width="1"/><path d="M46,178L41,184" stroke-width="1"/><path d="M56,178L51,184" stroke-width="1"/><path d="M66,178L61,184" stroke-width="1"/><path d="M76,178L71,184" stroke-width="1"/><path d="M86,178L81,184" stroke-width="1"/><path d="M96,178L91,184" stroke-width="1"/><path d="M106,178L101,184" stroke-width="1"/><path d="M116,178L111,184" stroke-width="1"/><path d="M126,178L121,184" stroke-width="1"/><path d="M136,178L131,184" stroke-width="1"/><path d="M146,178L141,184" stroke-width="1"/><path d="M156,178L151,184" stroke-width="1"/><path d="M166,178L161,184" stroke-width="1"/><path d="M176,178L171,184" stroke-width="1"/><path d="M186,178L181,184" stroke-width="1"/><path d="M196,178L191,184" stroke-width="1"/><path d="M206,178L201,184" stroke-width="1"/><path d="M216,178L211,184" stroke-width="1"/><path d="M226,178L221,184" stroke-width="1"/><path d="M236,178L231,184" stroke-width="1"/><path d="M246,178L241,184" stroke-width="1"/><path d="M256,178L251,184" stroke-width="1"/><path d="M266,178L261,184" stroke-width="1"/><path d="M276,178L271,184" stroke-width="1"/><path d="M286,178L281,184" stroke-width="1"/><path d="M296,178L291,184" stroke-width="1"/><path d="M306,178L301,184" stroke-width="1"/><path d="M316,178L311,184" stroke-width="1"/><path d="M326,178L321,184" stroke-width="1"/><path d="M111,56L113,56L115,56.1L117,56.3L119,56.5L121,56.8L123,57.2L125,57.6L127,58.1L129,58.7L131,59.3L133,60L135,60.8L137,61.6L139,62.5L141,63.5L143,64.5L145,65.6L147,66.8L149,68L151,69.3L153,70.7L155,72.1L157,73.6L159,75.2L161,76.8L163,78.5L165,80.3L167,82.1L169,84L171,86L173,88L175,90.1L177,92.3L179,94.5L181,96.8L183,99.2L185,101.6L187,104.1L189,106.7L191,109.3L193,112L195,114.8L197,117.6L199,120.5L201,123.5L203,126.5L205,129.6L207,132.8L209,136L211,139.3L213,142.7L215,146.1L217,149.6L219,153.2L221,156.8L223,160.5L225,164.3L227,168.1L229,172L231,176" stroke-width="1.8"/><circle cx="110" cy="56" r="3" fill="currentColor" stroke="none"/><path d="M111,101L113,101L115,101.1L117,101.1L119,101.2L121,101.3L123,101.5L125,101.7L127,101.9L129,102.1L131,102.3L133,102.6L135,102.9L137,103.3L139,103.6L141,104L143,104.4L145,104.9L147,105.3L149,105.8L151,106.3L153,106.9L155,107.5L157,108.1L159,108.7L161,109.3L163,110L165,110.7L167,111.5L169,112.2L171,113L173,113.8L175,114.7L177,115.5L179,116.4L181,117.3L183,118.3L185,119.3L187,120.3L189,121.3L191,122.3L193,123.4L195,124.5L197,125.7L199,126.8L201,128L203,129.2L205,130.5L207,131.7L209,133L211,134.3L213,135.7L215,137.1L217,138.5L219,139.9L221,141.3L223,142.8L225,144.3L227,145.9L229,147.4L231,149L233,150.6L235,152.3L237,153.9L239,155.6L241,157.3L243,159.1L245,160.9L247,162.7L249,164.5L251,166.3L253,168.2L255,170.1L257,172.1L259,174L261,176" stroke-width="3" stroke="#E0B400"/><circle cx="110" cy="101" r="3" fill="currentColor" stroke="none"/><path d="M111,146L113,146L115,146L117,146.1L119,146.1L121,146.2L123,146.3L125,146.4L127,146.5L129,146.7L131,146.8L133,147L135,147.2L137,147.4L139,147.6L141,147.9L143,148.1L145,148.4L147,148.7L149,149L151,149.3L153,149.7L155,150L157,150.4L159,150.8L161,151.2L163,151.6L165,152.1L167,152.5L169,153L171,153.5L173,154L175,154.5L177,155.1L179,155.6L181,156.2L183,156.8L185,157.4L187,158L189,158.7L191,159.3L193,160L195,160.7L197,161.4L199,162.1L201,162.9L203,163.6L205,164.4L207,165.2L209,166L211,166.8L213,167.7L215,168.5L217,169.4L219,170.3L221,171.2L223,172.1L225,173.1L227,174L229,175L231,176" stroke-width="1.8"/><circle cx="110" cy="146" r="3" fill="currentColor" stroke="none"/><text x="222" y="84" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">middle: farthest</text><path d="M20,26L20,176" stroke-width="3" stroke="#E0B400"/><path d="M15,26L25,26" stroke-width="1.2"/><path d="M15,176L25,176" stroke-width="1.2"/><text x="29" y="105" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none"></text><text x="52" y="104" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">H</text>
</svg>
<figcaption>Three holes. The gold jet leaves at half height.</figcaption>
</figure>

*Try it on paper first: write the range with h, the depth of the hole below the surface.*

<details><summary>Our worked solution</summary>

**Speed:**

$$v=\sqrt{2gh}$$

**Time to fall** through H − h:

$$t=\sqrt{\frac{2(H-h)}g}$$

**Range:** g cancels.

$$x=vt=2\sqrt{h(H-h)}$$

The two factors h and H − h have a fixed sum. Their product is largest when they are equal:

$$\boxed{h=\frac H2,\quad x=H}$$

Drill in the middle, and the jet lands as far away as the water is high.

**Look twice:** exchange h and H − h, and x stays. A hole 10 cm below the surface and one 10 cm above the ground hit the **same spot**, one slowly and late, the other fast and at once.

**The thought to keep:** g has gone. On the Moon the jet would look the same, only slower.

</details>

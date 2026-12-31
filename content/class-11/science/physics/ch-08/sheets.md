# Ch 8 · Mechanical Properties of Solids — sheets

## Derivation sheet: Energy in a stretched wire

*Length: one page · 8 minutes*

**To prove:** the energy per unit volume is $u=\tfrac12\times$ stress × strain.

<figure class="fig">
<svg viewBox="0 0 340 196" role="img" aria-label="Force against stretch is a straight line; the triangle under it is the work stored" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M60,160L260,160L260,40Z" stroke-width="0" class="uf" fill="currentColor" fill-opacity="0.3"/><path d="M60,160L60,22" stroke-width="1.4"/><path d="M60,14L63.6,22L56.4,22Z" stroke="none" fill="currentColor"/><path d="M60,160L318,160" stroke-width="1.4"/><path d="M326,160L318,163.6L318,156.4Z" stroke="none" fill="currentColor"/><path d="M60,160L260,40" stroke-width="2.8"/><path d="M260,40L260,160" stroke-width="1.2" stroke-dasharray="3 3"/><path d="M60,40L260,40" stroke-width="1.2" stroke-dasharray="3 3"/><text x="48" y="44" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">F</text><text x="260" y="178" font-size="15" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">l</text><path d="M60,160L260,160" stroke-width="4" stroke="#E0B400"/><text x="318" y="178" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">stretch</text><text x="66" y="20" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">force</text><text x="198" y="132" font-size="16" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">½ F l</text>
</svg>
<figcaption>The area under the line is the work that went in.</figcaption>
</figure>

1. A wire has length L, area A and Young’s modulus Y. At a stretch x, Hooke’s law gives the force

$$F=\frac{YA}{L}\,x$$

2. For a further small stretch dx the work is $dW=F\,dx$. The force changes, so add up:

$$W=\int_0^l\frac{YA}{L}\,x\,dx$$

3. The integral of x is x²/2:

$$W=\frac{YA\,l^2}{2L}$$

4. Write it with the strain l/L:

$$W=\tfrac12\,Y\left(\frac lL\right)^2AL$$

5. Y × strain is the stress, and AL is the volume. The work is stored, so

$$\boxed{u=\tfrac12\,\sigma\,\varepsilon}$$

6. With the last force F = YAl/L, step 3 is also

$$\boxed{U=\tfrac12\,F\,l}$$

**Marks examiners look for:** force written for a stretch x, not for the full l · limits 0 and l · volume AL named.

**Test it:** 100 N, 1 mm: 0.05 J. The same from ½ × 10⁸ Pa × 0.0005 × 2 × 10⁻⁶ m³.

## Derivation sheet: How dense is the deep sea?

*Length: half a page · 6 minutes*

**To prove:** $\rho\approx\rho_0\left(1+\dfrac pB\right)$.

<figure class="fig">
<svg viewBox="0 0 340 176" role="img" aria-label="A ball at the surface of the sea and the same ball deep down, pressed from all sides and a little smaller" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M10,34Q30,28 50,34T90,34T130,34T170,34T210,34T250,34T290,34T330,34" stroke-width="1.6"/><circle cx="70" cy="64" r="26" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.3"/><text x="70" y="108" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">V</text><circle cx="236" cy="104" r="30" stroke-width="1" stroke-dasharray="3 3"/><circle cx="236" cy="104" r="27" stroke="#E0B400" stroke-width="5"/><circle cx="236" cy="104" r="24" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.3"/><path d="M294,104L278,104" stroke-width="2"/><path d="M270,104L278,100.4L278,107.6Z" stroke="none" fill="currentColor"/><path d="M277,145L265.7,133.7" stroke-width="2"/><path d="M260,128L268.2,131.2L263.2,136.2Z" stroke="none" fill="currentColor"/><path d="M236,162L236,146" stroke-width="2"/><path d="M236,138L239.6,146L232.4,146Z" stroke="none" fill="currentColor"/><path d="M195,145L206.3,133.7" stroke-width="2"/><path d="M212,128L208.8,136.2L203.8,131.2Z" stroke="none" fill="currentColor"/><path d="M178,104L194,104" stroke-width="2"/><path d="M202,104L194,107.6L194,100.4Z" stroke="none" fill="currentColor"/><path d="M195,63L206.3,74.3" stroke-width="2"/><path d="M212,80L203.8,76.8L208.8,71.8Z" stroke="none" fill="currentColor"/><path d="M236,46L236,62" stroke-width="2"/><path d="M236,70L232.4,62L239.6,62Z" stroke="none" fill="currentColor"/><path d="M277,63L265.7,74.3" stroke-width="2"/><path d="M260,80L263.2,71.8L268.2,76.8Z" stroke="none" fill="currentColor"/><text x="312" y="64" font-size="15" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">p</text><text x="150" y="154" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">V − ΔV</text><text x="150" y="72" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">deeper</text><path d="M120,84L158.3,94" stroke-width="1.4"/><path d="M166,96L157.4,97.5L159.2,90.5Z" stroke="none" fill="currentColor"/>
</svg>
<figcaption>Pressed from all sides: smaller, but still a ball.</figcaption>
</figure>

1. A mass m of water has the volume V₀ at the surface: $\rho_0=m/V_0$.

2. The extra pressure p makes it smaller. From the definition of B:

$$V=V_0\left(1-\frac pB\right)$$

3. The mass is still m:

$$\rho=\frac mV=\frac{\rho_0}{1-p/B}$$

4. p/B is small, and for small z, 1/(1 − z) ≈ 1 + z:

$$\boxed{\rho\approx\rho_0\left(1+\frac pB\right)}$$

**Marks examiners look for:** mass constant · volume smaller, density larger · the reason for the last step.

**Test it:** p = 4 × 10⁷ Pa (4 km), B = 2.2 × 10⁹ Pa: 1.8 % denser. Even there water is nearly the same water.

## Famous problem: How long can a wire hang?

Let a steel wire down from a balloon, longer and longer, with no load at all. At which length does it break under its own weight? Does a thicker wire hang longer?

<figure class="fig">
<svg viewBox="0 0 340 170" role="img" aria-label="A long wire hanging under its own weight; a cut at the height x above the lower end carries the part below" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M110,16L190,16" stroke-width="1.8"/><path d="M113,16L118,10" stroke-width="1"/><path d="M121,16L126,10" stroke-width="1"/><path d="M129,16L134,10" stroke-width="1"/><path d="M137,16L142,10" stroke-width="1"/><path d="M145,16L150,10" stroke-width="1"/><path d="M153,16L158,10" stroke-width="1"/><path d="M161,16L166,10" stroke-width="1"/><path d="M169,16L174,10" stroke-width="1"/><path d="M177,16L182,10" stroke-width="1"/><path d="M185,16L190,10" stroke-width="1"/><path d="M150,16L150,140" stroke-width="3.4"/><path d="M126,84L174,84" stroke-width="1.2" stroke-dasharray="3 3"/><path d="M196,84L196,140" stroke-width="1"/><path d="M192,84L200,84" stroke-width="1"/><path d="M192,140L200,140" stroke-width="1"/><text x="212" y="116" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">x</text><path d="M150,84L150,60" stroke-width="2.6"/><path d="M150,52L153.6,60L146.4,60Z" stroke="none" fill="currentColor"/><text x="250" y="62" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">pull at the cut</text><text x="150" y="162" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">no load at all</text>
</svg>
<figcaption>Every cut carries the wire below it.</figcaption>
</figure>

*Try it on paper first: which part of the wire does the topmost cut have to hold?*

<details><summary>Our worked solution</summary>

A cut at the height x above the lower end carries the part below it. Its weight is

$$F=A\,x\,\rho\,g$$

$$\sigma=\frac FA=x\,\rho\,g$$

**The area drops out.** A thick wire is stronger, but heavier in the same measure.

The stress is largest at the top, x = L. It breaks when this reaches the ultimate strength:

$$L=\frac{\sigma_u}{\rho g}=\frac{4.0\times10^8}{7860\times9.8}$$

$$\boxed{L\approx5.2\ \text{km}}$$

**Look twice:** σ = hρg is also the formula for the foot of a mountain. The wire is a mountain hanging upside down, and it breaks at the same kind of height.

**The thought to keep:** strength divided by weight is a length, and it belongs to the material alone. For spider silk it is many times longer than for ordinary steel.

</details>

## Famous problem: Why an elephant is not a big mouse

Take an animal and make it ten times as long, as high and as wide, of the same flesh and bone. Can it stand?

<figure class="fig">
<svg viewBox="0 0 340 200" role="img" aria-label="A small animal and one ten times as large with the same shape: its bones have a hundred times the area but carry a thousand times the weight" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<ellipse cx="50" cy="124" rx="18.2" ry="9.1" stroke-width="1.3" class="uf" fill="currentColor" fill-opacity="0.3"/><path d="M38.1,131.7L38.1,147.8" stroke-width="1.6"/><path d="M43.7,131.7L43.7,147.8" stroke-width="1.6"/><path d="M56.3,131.7L56.3,147.8" stroke-width="1.6"/><path d="M61.9,131.7L61.9,147.8" stroke-width="1.6"/><circle cx="71" cy="118.4" r="4.9" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.3"/><ellipse cx="200" cy="72" rx="57.2" ry="28.6" stroke-width="1.3" class="uf" fill="currentColor" fill-opacity="0.3"/><path d="M162.6,96.2L162.6,146.8" stroke-width="5"/><path d="M180.2,96.2L180.2,146.8" stroke-width="5"/><path d="M219.8,96.2L219.8,146.8" stroke-width="5"/><path d="M237.4,96.2L237.4,146.8" stroke-width="5"/><circle cx="266" cy="54.4" r="15.4" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.3"/><path d="M14,148L330,148" stroke-width="1.8"/><path d="M20,148L15,154" stroke-width="1"/><path d="M28,148L23,154" stroke-width="1"/><path d="M36,148L31,154" stroke-width="1"/><path d="M44,148L39,154" stroke-width="1"/><path d="M52,148L47,154" stroke-width="1"/><path d="M60,148L55,154" stroke-width="1"/><path d="M68,148L63,154" stroke-width="1"/><path d="M76,148L71,154" stroke-width="1"/><path d="M84,148L79,154" stroke-width="1"/><path d="M92,148L87,154" stroke-width="1"/><path d="M100,148L95,154" stroke-width="1"/><path d="M108,148L103,154" stroke-width="1"/><path d="M116,148L111,154" stroke-width="1"/><path d="M124,148L119,154" stroke-width="1"/><path d="M132,148L127,154" stroke-width="1"/><path d="M140,148L135,154" stroke-width="1"/><path d="M148,148L143,154" stroke-width="1"/><path d="M156,148L151,154" stroke-width="1"/><path d="M164,148L159,154" stroke-width="1"/><path d="M172,148L167,154" stroke-width="1"/><path d="M180,148L175,154" stroke-width="1"/><path d="M188,148L183,154" stroke-width="1"/><path d="M196,148L191,154" stroke-width="1"/><path d="M204,148L199,154" stroke-width="1"/><path d="M212,148L207,154" stroke-width="1"/><path d="M220,148L215,154" stroke-width="1"/><path d="M228,148L223,154" stroke-width="1"/><path d="M236,148L231,154" stroke-width="1"/><path d="M244,148L239,154" stroke-width="1"/><path d="M252,148L247,154" stroke-width="1"/><path d="M260,148L255,154" stroke-width="1"/><path d="M268,148L263,154" stroke-width="1"/><path d="M276,148L271,154" stroke-width="1"/><path d="M284,148L279,154" stroke-width="1"/><path d="M292,148L287,154" stroke-width="1"/><path d="M300,148L295,154" stroke-width="1"/><path d="M308,148L303,154" stroke-width="1"/><path d="M316,148L311,154" stroke-width="1"/><path d="M324,148L319,154" stroke-width="1"/><text x="50" y="172" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">length 1</text><text x="210" y="172" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">length 10 (not to scale)</text><text x="170" y="192" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">weight × 1000, bone area × 100</text>
</svg>
<figcaption>The same shape, ten times as long.</figcaption>
</figure>

*Try it on paper first: how do the weight and the cross-section of a leg bone grow?*

<details><summary>Our worked solution</summary>

**Weight** goes with the volume: 10³ = 1000 times.

**Bone area** goes with the square: 10² = 100 times.

**Stress in the bone:**

$$\frac{1000}{100}=10\ \text{times}$$

The giant’s bones carry ten times the stress of the small one, just standing. A jump would break them.

To keep the old stress, the bone area must grow 1000 times. Then the diameter grows by

$$\sqrt{1000}$$

$$\boxed{\approx32\ \text{times, not }10}$$

So large animals need **thicker bones for their length**. Compare the leg of an elephant with that of a deer. Real animals also help themselves by standing with straight legs, so that the bones are pressed and not bent.

Galileo wrote this argument down in 1638 and drew the thick giant’s bone beside the thin one.

**The thought to keep:** when things grow, weight wins against strength. A model bridge that holds says nothing yet about the real one.

</details>

## Famous problem: A sheet of paper that carries a cup

Lay a sheet of paper across two books. It falls through. Fold it in a zigzag, like a fan, and it carries a cup. How many times stiffer has it become? The paper is 0.1 mm thick, the folds are 1 cm high.

<figure class="fig">
<svg viewBox="0 0 340 176" role="img" aria-label="A flat sheet of paper sags between two books; the same sheet folded in zigzag carries a cup" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="16" y="90" width="30" height="40" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><rect x="126" y="90" width="30" height="40" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M30,90Q86,150 142,90" stroke-width="2.4"/><rect x="184" y="90" width="30" height="40" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><rect x="294" y="90" width="30" height="40" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M194,90L202,76L210,90L218,76L226,90L234,76L242,90L250,76L258,90L266,76L274,90L282,76L290,90L298,76L306,90L314,76" stroke-width="2"/><path d="M240,74V46H268V74Z" stroke-width="1.4" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M268,52Q280,56 268,66" stroke-width="1.6"/><path d="M8,131L332,131" stroke-width="1.8"/><path d="M14,131L9,137" stroke-width="1"/><path d="M22,131L17,137" stroke-width="1"/><path d="M30,131L25,137" stroke-width="1"/><path d="M38,131L33,137" stroke-width="1"/><path d="M46,131L41,137" stroke-width="1"/><path d="M54,131L49,137" stroke-width="1"/><path d="M62,131L57,137" stroke-width="1"/><path d="M70,131L65,137" stroke-width="1"/><path d="M78,131L73,137" stroke-width="1"/><path d="M86,131L81,137" stroke-width="1"/><path d="M94,131L89,137" stroke-width="1"/><path d="M102,131L97,137" stroke-width="1"/><path d="M110,131L105,137" stroke-width="1"/><path d="M118,131L113,137" stroke-width="1"/><path d="M126,131L121,137" stroke-width="1"/><path d="M134,131L129,137" stroke-width="1"/><path d="M142,131L137,137" stroke-width="1"/><path d="M150,131L145,137" stroke-width="1"/><path d="M158,131L153,137" stroke-width="1"/><path d="M166,131L161,137" stroke-width="1"/><path d="M174,131L169,137" stroke-width="1"/><path d="M182,131L177,137" stroke-width="1"/><path d="M190,131L185,137" stroke-width="1"/><path d="M198,131L193,137" stroke-width="1"/><path d="M206,131L201,137" stroke-width="1"/><path d="M214,131L209,137" stroke-width="1"/><path d="M222,131L217,137" stroke-width="1"/><path d="M230,131L225,137" stroke-width="1"/><path d="M238,131L233,137" stroke-width="1"/><path d="M246,131L241,137" stroke-width="1"/><path d="M254,131L249,137" stroke-width="1"/><path d="M262,131L257,137" stroke-width="1"/><path d="M270,131L265,137" stroke-width="1"/><path d="M278,131L273,137" stroke-width="1"/><path d="M286,131L281,137" stroke-width="1"/><path d="M294,131L289,137" stroke-width="1"/><path d="M302,131L297,137" stroke-width="1"/><path d="M310,131L305,137" stroke-width="1"/><path d="M318,131L313,137" stroke-width="1"/><path d="M326,131L321,137" stroke-width="1"/><text x="86" y="164" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">flat: falls through</text><text x="254" y="164" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">folded: holds a cup</text>
</svg>
<figcaption>One sheet, two shapes.</figcaption>
</figure>

*Try it first with a real sheet. Then on paper: what plays the part of the depth d?*

<details><summary>Our worked solution</summary>

The sag goes as 1/bd³. Write it as

$$\frac1{b\,d\cdot d^2}$$

b·d is the **cross-section of the paper**. Folding does not change it: it is the same sheet.

But d², the depth squared, changes. Flat, the depth is the thickness, 0.1 mm. Folded, the paper stands up over a height of 10 mm:

$$\left(\frac{10}{0.1}\right)^2$$

$$\boxed{10^4\ \text{times stiffer}}$$

(The exact sum over a slanted strip gives the same: the d of the formula may be replaced by the height of the fold.)

It is an estimate for small loads. With a heavy cup the folds spread sideways and **buckle**, the old enemy of thin plates.

Corrugated cardboard, a tin roof and a palm leaf all use this trick.

**The thought to keep:** stiffness comes from shape as much as from stuff.

</details>

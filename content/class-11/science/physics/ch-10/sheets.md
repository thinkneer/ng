# Ch 10 · Thermal Properties of Matter — sheets

## Derivation sheet: One, two, three

*Length: one page · 7 minutes*

**To prove:** the coefficients of area and volume expansion are 2α<sub>l</sub> and 3α<sub>l</sub>.

<figure class="fig">
<svg viewBox="0 0 340 176" role="img" aria-label="A rectangle a by b grows by two strips and a tiny corner" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M70,36h150v92h-150Z" class="uf" fill="currentColor" fill-opacity="0.22" stroke="none"/><rect x="70" y="36" width="150" height="92" rx="0" stroke-width="1.6"/><path d="M220,36h26v92h-26Z" class="uf" fill="currentColor" fill-opacity="0.55" stroke="none"/><rect x="220" y="36" width="26" height="92" rx="0" stroke-width="1.4"/><path d="M70,128h150v20h-150Z" class="uf" fill="currentColor" fill-opacity="0.55" stroke="none"/><rect x="70" y="128" width="150" height="20" rx="0" stroke-width="1.4"/><path d="M220,128h26v20h-26Z" fill="currentColor" fill-opacity="0.35" stroke="none"/><rect x="220" y="128" width="26" height="20" rx="0" stroke-width="1.2"/><text x="145" y="86" font-size="14" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">ab</text><text x="145" y="30" font-size="13" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">a</text><text x="60" y="86" font-size="13" text-anchor="end" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">b</text><text x="233" y="30" font-size="11.5" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">Δa</text><text x="60" y="143" font-size="11.5" text-anchor="end" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">Δb</text><path d="M236,82L262,82" stroke-width="1" stroke-dasharray="2 3"/><text x="266" y="86" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">b Δa</text><text x="145" y="142" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">a Δb</text><path d="M240,140L262,150" stroke-width="1" stroke-dasharray="2 3"/><text x="266" y="156" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">Δa Δb ≈ 0</text>
</svg>
<figcaption>Two strips count. The corner is far too small to matter.</figcaption>
</figure>

1. A rectangle with sides a and b is heated by ΔT. Each side grows by the same share:

$$\Delta a=\alpha_la\,\Delta T\qquad\Delta b=\alpha_lb\,\Delta T$$

2. From the drawing, two strips and a corner are added:

$$\Delta A=a\,\Delta b+b\,\Delta a+\Delta a\,\Delta b$$

3. Put in step 1:

$$\Delta A=ab\,\alpha_l\Delta T\,(2+\alpha_l\Delta T)$$

4. For 100 K, α<sub>l</sub>ΔT is only about 0.001. Next to 2 it can be left out:

$$\boxed{\frac{\Delta A}A=2\alpha_l\,\Delta T}$$

5. A cube of edge l:

$$\Delta V=(l+\Delta l)^3-l^3$$

$$=3l^2\Delta l+3l(\Delta l)^2+(\Delta l)^3$$

6. Only the three large slabs count, 3l²Δl:

$$\boxed{\frac{\Delta V}V=3\,\frac{\Delta l}l=3\alpha_l\,\Delta T}$$

**Marks examiners look for:** drawing with strips · the reason for leaving terms out · comparison with ΔV = α<sub>V</sub>VΔT.

**Test it:** steel, 100 K. Exactly 1.0012³ = 1.003604. The formula gives 1.0036.

## Derivation sheet: The cooling curve

*Length: one page · 8 minutes*

**To prove:** $T=T_s+(T_0-T_s)e^{-kt}$.

<figure class="fig">
<svg viewBox="0 0 340 182" role="img" aria-label="Left: temperature excess against time, steep at first and then flat. Right: its logarithm against time, a straight falling line" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M34,150L157.5,150" stroke-width="1.3"/><path d="M164,150L157.5,152.9L157.5,147.1Z" stroke="none" fill="currentColor"/><path d="M34,150L34,20.5" stroke-width="1.3"/><path d="M34,14L36.9,20.5L31.1,20.5Z" stroke="none" fill="currentColor"/><path d="M34,30L37,36.7L39.9,43.1L42.9,49.1L45.9,54.8L48.9,60.1L51.8,65.1L54.8,69.9L57.8,74.4L60.7,78.6L63.7,82.6L66.7,86.4L69.6,90L72.6,93.4L75.6,96.5L78.6,99.5L81.5,102.4L84.5,105L87.5,107.6L90.4,109.9L93.4,112.2L96.4,114.3L99.3,116.3L102.3,118.2L105.3,120L108.2,121.7L111.2,123.3L114.2,124.8L117.2,126.2L120.1,127.5L123.1,128.8L126.1,130L129,131.1L132,132.2L135,133.2L137.9,134.1L140.9,135L143.9,135.8L146.9,136.6L149.8,137.4L152.8,138.1" stroke-width="2.4"/><text x="40" y="20" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">T − Tₛ</text><text x="158" y="168" font-size="12" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">t</text><text x="92" y="60" font-size="10.5" text-anchor="start" fill="currentColor" stroke="none">fast first,</text><text x="92" y="74" font-size="10.5" text-anchor="start" fill="currentColor" stroke="none">then slow</text><path d="M204,150L321.5,150" stroke-width="1.3"/><path d="M328,150L321.5,152.9L321.5,147.1Z" stroke="none" fill="currentColor"/><path d="M204,150L204,20.5" stroke-width="1.3"/><path d="M204,14L206.9,20.5L201.1,20.5Z" stroke="none" fill="currentColor"/><path d="M204,43.5L260.1,73.6L316.2,103.6" stroke-width="2.4"/><text x="210" y="20" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">ln (T − Tₛ)</text><text x="322" y="168" font-size="12" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">t</text><text x="278" y="64" font-size="10.5" text-anchor="start" fill="currentColor" stroke="none">slope −k</text>
</svg>
<figcaption>The same cooling, drawn twice.</figcaption>
</figure>

1. The body has mass m, specific heat capacity s and temperature T. In the time dt it cools by dT and loses the heat

$$dQ=-ms\,dT$$

2. For a small difference the loss goes with the difference to the surroundings:

$$\frac{dQ}{dt}=k'(T-T_s)$$

3. Put them together, with k = k′/(ms):

$$\frac{dT}{dt}=-k(T-T_s)$$

4. Bring T to one side and t to the other:

$$\frac{dT}{T-T_s}=-k\,dt$$

5. Integrate from the start (T₀ at t = 0):

$$\ln\frac{T-T_s}{T_0-T_s}=-kt$$

6. Take the exponential:

$$\boxed{T=T_s+(T_0-T_s)\,e^{-kt}}$$

**Marks examiners look for:** the condition “small difference” · the minus sign · the constant found from the start · both graphs.

**Test it:** t = 0 gives T₀. After a very long time T = T<sub>s</sub>: room temperature.

## Famous problem: Milk now or milk later?

Two people pour the same tea, 200 g at 85 °C. The room has 25 °C, the milk 5 °C. One adds 50 g of milk at once, the other after ten minutes. Then both drink. Whose tea is hotter?

<figure class="fig">
<svg viewBox="0 0 340 178" role="img" aria-label="Two cooling curves: milk at once gives a flatter curve that ends higher; milk after ten minutes drops below it" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M44,140L317.5,140" stroke-width="1.3"/><path d="M324,140L317.5,142.9L317.5,137.1Z" stroke="none" fill="currentColor"/><path d="M44,140L44,18.5" stroke-width="1.3"/><path d="M44,12L46.9,18.5L41.1,18.5Z" stroke="none" fill="currentColor"/><path d="M44,29.5V56.7L44,56.7L49.5,57.4L55,58.2L60.5,58.9L66,59.6L71.5,60.3L77,61.1L82.5,61.8L88,62.5L93.5,63.1L99,63.8L104.5,64.5L110,65.2L115.5,65.8L121,66.5L126.5,67.1L132,67.8L137.5,68.4L143,69L148.5,69.6L154,70.3L159.5,70.9L165,71.5L170.5,72.1L176,72.7L181.5,73.2L187,73.8L192.5,74.4L198,75L203.5,75.5L209,76.1L214.5,76.6L220,77.2L225.5,77.7L231,78.3L236.5,78.8L242,79.3L247.5,79.8L253,80.3L258.5,80.9L264,81.4" stroke-width="2.4"/><path d="M44,29.5L49.5,30.8L55,32L60.5,33.3L66,34.5L71.5,35.7L77,36.9L82.5,38L88,39.2L93.5,40.4L99,41.5L104.5,42.6L110,43.7L115.5,44.8L121,45.9L126.5,46.9L132,48L137.5,49L143,50.1L148.5,51.1L154,52.1L159.5,53L165,54L170.5,55L176,55.9L181.5,56.9L187,57.8L192.5,58.7L198,59.6L203.5,60.5L209,61.4L214.5,62.3L220,63.1L225.5,64L231,64.8L236.5,65.6L242,66.5L247.5,67.3L253,68.1L258.5,68.9L264,69.6L264,88.8" stroke-width="2.2" stroke-dasharray="6 4"/><circle cx="264" cy="81.4" r="3.5" fill="currentColor" fill-opacity="1" stroke="none"/><circle cx="264" cy="81.4" r="3.5" stroke-width="1.4"/><circle cx="264" cy="88.8" r="3.5" stroke-width="1.8"/><text x="38" y="33.5" font-size="10.5" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">85</text><text x="38" y="60.7" font-size="10.5" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">69</text><text x="272" y="82.4" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">54 °C</text><text x="272" y="100.8" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">50 °C</text><text x="154" y="158" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">5 min</text><text x="264" y="158" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">10 min</text><text x="150" y="34" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">without milk</text><text x="100" y="112" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">with milk</text>
</svg>
<figcaption>Full line: milk at once. Dashed: milk at the end.</figcaption>
</figure>

*Try it on paper first: k = 0.05 per minute for the 200 g of tea. For 250 g with the same surface, k is smaller. Milk counts like water.*

<details><summary>Our worked solution</summary>

**Milk at once.** Mix 200 g at 85 °C with 50 g at 5 °C:

$$T=\frac{200\times85+50\times5}{250}=69\ ^\circ\text{C}$$

Now ms is larger by 250/200, so k = 0.04 per minute. The excess over the room is 44 °C:

$$T=25+44\,e^{-0.4}=54.5\ ^\circ\text{C}$$

**Milk at the end.** The excess is 60 °C:

$$T=25+60\,e^{-0.5}=61.4\ ^\circ\text{C}$$

Then the milk:

$$T=\frac{200\times61.4+50\times5}{250}=50.1\ ^\circ\text{C}$$

$$\boxed{\text{milk at once: about }4\ ^\circ\text{C hotter}}$$

**Why?** The black tea is hotter all the time, so it loses more heat all the time. The mixed tea starts nearer to the room, and it has more mass to cool.

**The thought to keep:** what is hotter loses faster. If you want to keep heat, become cooler early.

</details>

## Famous problem: How fast does a lake freeze?

The air stays at −10 °C and the water below the ice at 0 °C. After one day the ice is about 10 cm thick. How thick is it after four days? Not 40 cm.

<figure class="fig">
<svg viewBox="0 0 340 168" role="img" aria-label="Ice of thickness x on a lake; heat passes up through it and a new thin layer dx freezes below" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<text x="60" y="20" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">air, −10 °C</text><path d="M30,34h280v50h-280Z" fill="currentColor" fill-opacity="0.1" stroke="none"/><rect x="30" y="34" width="280" height="50" rx="0" stroke-width="1.6"/><path d="M30,84h280v12h-280Z" class="uf" fill="currentColor" fill-opacity="0.6" stroke="none"/><rect x="30" y="84" width="280" height="12" rx="0" stroke-width="1.4"/><path d="M30,96H310V146H30Z" class="uf" fill="currentColor" fill-opacity="0.3" stroke="none"/><path d="M30,34V146M310,34V146" stroke-width="1.6"/><text x="60" y="64" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">ice</text><text x="76" y="126" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">water, 0 °C</text><path d="M170,92L170,27.6" stroke-width="4" stroke="#E0B400"/><path d="M170,18L174,27.6L166,27.6Z" stroke="none" fill="#E0B400"/><path d="M210,92L210,27.6" stroke-width="4" stroke="#E0B400"/><path d="M210,18L214,27.6L206,27.6Z" stroke="none" fill="#E0B400"/><path d="M286,54L286,42.5" stroke-width="1.2"/><path d="M286,36L288.9,42.5L283.1,42.5Z" stroke="none" fill="currentColor"/><path d="M286,66L286,76.5" stroke-width="1.2"/><path d="M286,83L283.1,76.5L288.9,76.5Z" stroke="none" fill="currentColor"/><text x="276" y="64" font-size="13" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">x</text><text x="264" y="112" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">new layer Δx</text>
</svg>
<figcaption>The thicker the ice, the slower the gold flow.</figcaption>
</figure>

*Try it on paper first: heat freed by a new layer Δx must pass through all the ice above it. K = 1.6 W m⁻¹ K⁻¹, L = 3.35 × 10⁵ J kg⁻¹, ρ = 920 kg m⁻³.*

<details><summary>Our worked solution</summary>

**The new layer** on an area A sets free

$$Q=\rho A\,\Delta x\,L$$

**The ice of thickness x** lets through in the time Δt

$$Q=\frac{KA\,\theta}{x}\,\Delta t\qquad\theta=10\ \text{K}$$

**Equal, and A drops out:**

$$x\,\Delta x=\frac{K\theta}{\rho L}\,\Delta t$$

Add up all the small steps. The left side gives ½x²:

$$\boxed{x=\sqrt{\frac{2K\theta\,t}{\rho L}}}$$

**One day,** t = 86 400 s:

$$x=\sqrt{\frac{2\times1.6\times10\times86400}{920\times3.35\times10^5}}$$

$$=0.095\ \text{m}$$

**Four days:** twice as thick, 19 cm, because √4 = 2.

**The check:** for a metre of ice you need over a hundred days of this frost. So deep lakes keep their water, and their fish, all winter.

**The thought to keep:** ice is its own blanket. The thicker it is, the slower it grows.

</details>

## Famous problem: How warm should the Earth be?

Sunlight brings 1361 W to each square metre held square to it. The Earth sends 30 % straight back. What temperature must the Earth have so that it radiates just as much as it takes in?

<figure class="fig">
<svg viewBox="0 0 340 150" role="img" aria-label="Sunlight falls on the disc of the Earth, the whole sphere radiates" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,44L111.5,44" stroke-width="2" stroke="#E0B400"/><path d="M118,44L111.5,46.9L111.5,41.1Z" stroke="none" fill="#E0B400"/><path d="M20,64L111.5,64" stroke-width="2" stroke="#E0B400"/><path d="M118,64L111.5,66.9L111.5,61.1Z" stroke="none" fill="#E0B400"/><path d="M20,84L111.5,84" stroke-width="2" stroke="#E0B400"/><path d="M118,84L111.5,86.9L111.5,81.1Z" stroke="none" fill="#E0B400"/><path d="M20,104L111.5,104" stroke-width="2" stroke="#E0B400"/><path d="M118,104L111.5,106.9L111.5,101.1Z" stroke="none" fill="#E0B400"/><text x="66" y="28" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">sunlight</text><circle cx="170" cy="74" r="42" class="uf" fill="currentColor" fill-opacity="0.35" stroke="none"/><circle cx="170" cy="74" r="42" stroke-width="1.8"/><path d="M170,32L170,116" stroke-width="1.2" stroke-dasharray="3 3"/><path d="M170,74L206,54" stroke-width="1.2"/><text x="192" y="76" font-size="12.5" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">R</text><path d="M191.8,116.8L190.2,119.5L191,121L194.2,121.2L197.2,121.6L197.8,123.2L196.1,126L194.7,128.6L195.8,129.9L199.1,130.2L201.9,130.6L201.9,132.5L200.8,135L201.8,136.4" stroke-width="1.6" stroke="#E0B400"/><path d="M205.4,143.5L198.5,138L205,134.8Z" stroke="none" fill="#E0B400"/><path d="M210.9,99.1L211,102.2L212.5,103L215.3,101.6L218.1,100.3L219.4,101.4L219.4,104.6L219.6,107.6L221.2,108.2L224.1,106.7L226.8,105.5L227.8,107.2L228.1,109.9L229.7,110.6" stroke-width="1.6" stroke="#E0B400"/><path d="M236.5,114.8L227.8,113.7L231.6,107.5Z" stroke="none" fill="#E0B400"/><path d="M218,74L219.7,76.6L221.4,76.5L223.1,73.9L224.8,71.3L226.5,71.5L228.2,74.3L229.8,76.8L231.5,76.4L233.2,73.6L234.9,71.2L236.6,72.1L238.3,74.2L240,74" stroke-width="1.6" stroke="#E0B400"/><path d="M248,74L240,77.6L240,70.4Z" stroke="none" fill="#E0B400"/><path d="M210.9,48.9L213.7,50.3L215.1,49.3L215.2,46.1L215.3,43.1L216.8,42.4L219.7,43.9L222.5,45.1L223.7,43.9L223.7,40.6L223.9,37.7L225.8,37.5L228.4,38.5L229.7,37.4" stroke-width="1.6" stroke="#E0B400"/><path d="M236.5,33.2L231.6,40.5L227.8,34.3Z" stroke="none" fill="#E0B400"/><path d="M191.8,31.2L194.9,30.9L195.6,29.4L193.9,26.6L192.4,24L193.4,22.6L196.6,22.3L199.6,21.9L200,20.2L198.3,17.5L196.9,14.9L198.5,13.8L201.2,13.2L201.8,11.6" stroke-width="1.6" stroke="#E0B400"/><path d="M205.4,4.5L205,13.2L198.5,10Z" stroke="none" fill="#E0B400"/><text x="286" y="28" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">infrared,</text><text x="286" y="42" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">all round</text>
</svg>
<figcaption>Caught on a disc πR², given back by a sphere 4πR².</figcaption>
</figure>

*Try it on paper first: on which area does the light fall, and which area radiates?*

<details><summary>Our worked solution</summary>

**Taken in,** on the shadow disc of radius R:

$$0.70\times1361\times\pi R^2$$

**Given out** by the whole sphere, as a black body in the infrared:

$$\sigma T^4\times4\pi R^2$$

**Steady state: equal.** πR² drops out, so the size of the planet does not matter:

$$T^4=\frac{0.70\times1361}{4\times5.67\times10^{-8}}$$

$$=4.20\times10^9\ \text{K}^4$$

$$\boxed{T\approx255\ \text{K}=-18\ ^\circ\text{C}}$$

The real average is about +15 °C. The missing **33 degrees** are the work of the greenhouse gases in the air.

**A second look:** without any reflection it would be 278 K, or 5 °C. Even a black Earth would be cooler than ours.

**The thought to keep:** a planet’s temperature is a balance of light in and infrared out.

</details>

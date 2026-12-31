# Ch 14 · Waves — sheets

## Derivation sheet: The equation of a progressive wave

*Length: one page · 9 minutes*

**To prove:** a sine wave of amplitude a that runs along +x is y = a sin (kx − ωt), and its speed is ω/k.

<figure class="fig">
<svg viewBox="0 0 340 132" role="img" aria-label="The shape of a wave at time zero and the same shape a distance v t farther to the right at time t" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,92L326,92" stroke-width="1.1"/><path d="M330,92L325,94.2L325,89.8Z" fill="currentColor" stroke="none"/><path d="M20,128L20,22" stroke-width="1.1"/><path d="M20,18L22.2,23L17.8,23Z" fill="currentColor" stroke="none"/><text x="330" y="106" font-size="11" text-anchor="end" fill="currentColor" stroke="none">x</text><text x="25" y="25" font-size="11" text-anchor="start" fill="currentColor" stroke="none">y</text><path d="M20,92C22.5,92 25,92 27.5,92C30,91.9 32.5,91.9 35,91.7C37.5,91.5 40,91.3 42.5,90.6C45,90 47.5,89 50,87.2C52.5,85.3 55,82.7 57.5,79C60,75.4 62.5,70.7 65,65.8C67.5,60.9 70,55.8 72.5,52C75,48.3 77.5,46 80,46C82.5,46 85,48.2 87.5,51.7C90,55.2 92.5,59.8 95,63.4C97.5,67 100,69.3 102.5,69.9C105,70.4 107.5,69.3 110,69C112.5,68.6 115,69.5 117.5,72C120,74.6 122.5,78.6 125,81.9C127.5,85.3 130,87.8 132.5,89.3C135,90.8 137.5,91.3 140,91.6C142.5,91.9 145,91.9 147.5,92C150,92 152.5,92 155,92C157.5,92 160,92 162.5,92C165,92 167.5,92 170,92C172.5,92 175,92 177.5,92C180,92 182.5,92 185,92C187.5,92 190,92 192.5,92C195,92 197.5,92 200,92C202.5,92 205,92 207.5,92C210,92 212.5,92 215,92C217.5,92 220,92 222.5,92C225,92 227.5,92 230,92C232.5,92 235,92 237.5,92C240,92 242.5,92 245,92C247.5,92 250,92 252.5,92C255,92 257.5,92 260,92C262.5,92 265,92 267.5,92C270,92 272.5,92 275,92C277.5,92 280,92 282.5,92C285,92 287.5,92 290,92C292.5,92 295,92 297.5,92C300,92 302.5,92 305,92C307.5,92 310,92 312.5,92C315,92 317.5,92 320,92" stroke-width="1.5" stroke-dasharray="4 3"/><path class="u" d="M20,92C22.5,92 25,92 27.5,92C30,92 32.5,92 35,92C37.5,92 40,92 42.5,92C45,92 47.5,92 50,92C52.5,92 55,92 57.5,92C60,92 62.5,92 65,92C67.5,92 70,92 72.5,92C75,92 77.5,92 80,92C82.5,92 85,92 87.5,92C90,92 92.5,92 95,92C97.5,92 100,92 102.5,92C105,92 107.5,92 110,92C112.5,92 115,92 117.5,92C120,92 122.5,92 125,92C127.5,92 130,92 132.5,92C135,92 137.5,92 140,92C142.5,92 145,92 147.5,92C150,91.9 152.5,91.9 155,91.7C157.5,91.5 160,91.3 162.5,90.6C165,90 167.5,89 170,87.2C172.5,85.3 175,82.7 177.5,79C180,75.4 182.5,70.7 185,65.8C187.5,60.9 190,55.8 192.5,52C195,48.3 197.5,46 200,46C202.5,46 205,48.2 207.5,51.7C210,55.2 212.5,59.8 215,63.4C217.5,67 220,69.3 222.5,69.9C225,70.4 227.5,69.3 230,69C232.5,68.6 235,69.5 237.5,72C240,74.6 242.5,78.6 245,81.9C247.5,85.3 250,87.8 252.5,89.3C255,90.8 257.5,91.3 260,91.6C262.5,91.9 265,91.9 267.5,92C270,92 272.5,92 275,92C277.5,92 280,92 282.5,92C285,92 287.5,92 290,92C292.5,92 295,92 297.5,92C300,92 302.5,92 305,92C307.5,92 310,92 312.5,92C315,92 317.5,92 320,92" stroke-width="2"/><circle cx="80" cy="46" r="3.6" fill="#E0B400" stroke="none"/><circle cx="200" cy="46" r="3.6" fill="#E0B400" stroke="none"/><path d="M84,34L191.2,34" stroke-width="1.6"/><path d="M196,34L190,36.7L190,31.3Z" fill="currentColor" stroke="none"/><text x="140" y="28" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">vt</text><text x="52" y="60" font-size="11" text-anchor="end" fill="currentColor" stroke="none">t = 0</text><text x="238" y="60" font-size="12" text-anchor="start" fill="currentColor" stroke="none">t</text><path d="M200,92L200,98" stroke-width="1.2"/><text x="200" y="110" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">x</text><path d="M80,92L80,98" stroke-width="1.2"/><text x="80" y="110" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">x − vt</text>
</svg>
<figcaption>The whole shape is moved by vt.</figcaption>
</figure>

1. At t = 0 the medium has the shape y = f(x). The wave runs with the speed v and keeps its shape. What is at x at the time t was at x − vt at the start:

$$y(x,t)=f(x-vt)$$

2. Let the shape be a sine that repeats after every λ:

$$f(x)=a\sin\frac{2\pi}\lambda x$$

3. Put step 1 into step 2:

$$y=a\sin\frac{2\pi}\lambda(x-vt)$$

4. In one period the wave goes on by one wavelength, v = λ/T. Write k = 2π/λ and ω = 2π/T:

$$\frac{2\pi}\lambda\,v=\frac{2\pi}T=\omega$$

$$\boxed{y=a\sin(kx-\omega t)}$$

5. Follow a point of fixed phase, kx − ωt = constant:

$$k\,\Delta x=\omega\,\Delta t$$

$$\boxed{v=\frac\omega k=\nu\lambda}$$

**Marks examiners look for:** the two shapes · x − vt with its reason · the meaning of k and ω · the sentence “the phase stays constant”.

**Test it:** a = 5 cm, λ = 2 m, ν = 5 Hz: k = 3.14 rad/m, ω = 31.4 rad/s, v = 10 m/s.

## Derivation sheet: Standing waves on a string

*Length: one page · 10 minutes*

**To prove:** a string of length L fixed at both ends can swing only with the frequencies ν = nv/2L.

<figure class="fig">
<svg viewBox="0 0 340 226" role="img" aria-label="The first four harmonics of a string fixed at both ends, with one to four loops" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M60,12L60,44" stroke-width="2"/><path d="M250,12L250,44" stroke-width="2"/><path class="u" d="M60,28C67.9,26 75.8,24.1 83.8,22.3C91.7,20.4 99.6,18.8 107.5,17.4C115.4,16 123.3,14.9 131.2,14.1C139.2,13.4 147.1,13 155,13C162.9,13 170.8,13.4 178.8,14.1C186.7,14.9 194.6,16 202.5,17.4C210.4,18.8 218.3,20.4 226.2,22.3C234.2,24.1 242.1,26 250,28" stroke-width="2"/><path class="u" d="M60,28C67.9,30 75.8,31.9 83.8,33.7C91.7,35.6 99.6,37.2 107.5,38.6C115.4,40 123.3,41.1 131.2,41.9C139.2,42.6 147.1,43 155,43C162.9,43 170.8,42.6 178.8,41.9C186.7,41.1 194.6,40 202.5,38.6C210.4,37.2 218.3,35.6 226.2,33.7C234.2,31.9 242.1,30 250,28" stroke-width="1.2" stroke-dasharray="5 3"/><circle cx="155" cy="13" r="3.4" fill="#E0B400" stroke="none"/><circle cx="60" cy="28" r="2.8" fill="currentColor" stroke="none"/><circle cx="250" cy="28" r="2.8" fill="currentColor" stroke="none"/><text x="50" y="32" font-size="11.5" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">n = 1</text><text x="262" y="32" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">λ = 2L</text><path d="M60,62L60,94" stroke-width="2"/><path d="M250,62L250,94" stroke-width="2"/><path class="u" d="M60,78C64,76 67.9,74.1 71.9,72.3C75.8,70.4 79.8,68.8 83.8,67.4C87.7,66 91.7,64.9 95.6,64.1C99.6,63.4 103.5,63 107.5,63C111.5,63 115.4,63.4 119.4,64.1C123.3,64.9 127.3,66 131.2,67.4C135.2,68.8 139.2,70.4 143.1,72.3C147.1,74.1 151,76 155,78C159,80 162.9,81.9 166.9,83.7C170.8,85.6 174.8,87.2 178.8,88.6C182.7,90 186.7,91.1 190.6,91.9C194.6,92.6 198.5,93 202.5,93C206.5,93 210.4,92.6 214.4,91.9C218.3,91.1 222.3,90 226.2,88.6C230.2,87.2 234.2,85.6 238.1,83.7C242.1,81.9 246,80 250,78" stroke-width="2"/><path class="u" d="M60,78C64,80 67.9,81.9 71.9,83.7C75.8,85.6 79.8,87.2 83.8,88.6C87.7,90 91.7,91.1 95.6,91.9C99.6,92.6 103.5,93 107.5,93C111.5,93 115.4,92.6 119.4,91.9C123.3,91.1 127.3,90 131.2,88.6C135.2,87.2 139.2,85.6 143.1,83.7C147.1,81.9 151,80 155,78C159,76 162.9,74.1 166.9,72.3C170.8,70.4 174.8,68.8 178.8,67.4C182.7,66 186.7,64.9 190.6,64.1C194.6,63.4 198.5,63 202.5,63C206.5,63 210.4,63.4 214.4,64.1C218.3,64.9 222.3,66 226.2,67.4C230.2,68.8 234.2,70.4 238.1,72.3C242.1,74.1 246,76 250,78" stroke-width="1.2" stroke-dasharray="5 3"/><circle cx="107.5" cy="63" r="3.4" fill="#E0B400" stroke="none"/><circle cx="202.5" cy="93" r="3.4" fill="#E0B400" stroke="none"/><circle cx="60" cy="78" r="2.8" fill="currentColor" stroke="none"/><circle cx="155" cy="78" r="2.8" fill="currentColor" stroke="none"/><circle cx="250" cy="78" r="2.8" fill="currentColor" stroke="none"/><text x="50" y="82" font-size="11.5" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">n = 2</text><text x="262" y="82" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">λ = L</text><path d="M60,112L60,144" stroke-width="2"/><path d="M250,112L250,144" stroke-width="2"/><path class="u" d="M60,128C63.5,125.4 67,122.8 70.6,120.5C74.1,118.2 77.6,116.3 81.1,115C84.6,113.7 88.1,113 91.7,113C95.2,113 98.7,113.7 102.2,115C105.7,116.3 109.3,118.2 112.8,120.5C116.3,122.8 119.8,125.4 123.3,128C126.9,130.6 130.4,133.2 133.9,135.5C137.4,137.8 140.9,139.7 144.4,141C148,142.3 151.5,143 155,143C158.5,143 162,142.3 165.6,141C169.1,139.7 172.6,137.8 176.1,135.5C179.6,133.2 183.1,130.6 186.7,128C190.2,125.4 193.7,122.8 197.2,120.5C200.7,118.2 204.3,116.3 207.8,115C211.3,113.7 214.8,113 218.3,113C221.9,113 225.4,113.7 228.9,115C232.4,116.3 235.9,118.2 239.4,120.5C243,122.8 246.5,125.4 250,128" stroke-width="2"/><path class="u" d="M60,128C63.5,130.6 67,133.2 70.6,135.5C74.1,137.8 77.6,139.7 81.1,141C84.6,142.3 88.1,143 91.7,143C95.2,143 98.7,142.3 102.2,141C105.7,139.7 109.3,137.8 112.8,135.5C116.3,133.2 119.8,130.6 123.3,128C126.9,125.4 130.4,122.8 133.9,120.5C137.4,118.2 140.9,116.3 144.4,115C148,113.7 151.5,113 155,113C158.5,113 162,113.7 165.6,115C169.1,116.3 172.6,118.2 176.1,120.5C179.6,122.8 183.1,125.4 186.7,128C190.2,130.6 193.7,133.2 197.2,135.5C200.7,137.8 204.3,139.7 207.8,141C211.3,142.3 214.8,143 218.3,143C221.9,143 225.4,142.3 228.9,141C232.4,139.7 235.9,137.8 239.4,135.5C243,133.2 246.5,130.6 250,128" stroke-width="1.2" stroke-dasharray="5 3"/><circle cx="91.7" cy="113" r="3.4" fill="#E0B400" stroke="none"/><circle cx="155" cy="143" r="3.4" fill="#E0B400" stroke="none"/><circle cx="218.3" cy="113" r="3.4" fill="#E0B400" stroke="none"/><circle cx="60" cy="128" r="2.8" fill="currentColor" stroke="none"/><circle cx="123.3" cy="128" r="2.8" fill="currentColor" stroke="none"/><circle cx="186.7" cy="128" r="2.8" fill="currentColor" stroke="none"/><circle cx="250" cy="128" r="2.8" fill="currentColor" stroke="none"/><text x="50" y="132" font-size="11.5" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">n = 3</text><text x="262" y="132" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">λ = 2L/3</text><path d="M60,162L60,194" stroke-width="2"/><path d="M250,162L250,194" stroke-width="2"/><path class="u" d="M60,178C62.6,175.4 65.3,172.8 67.9,170.5C70.6,168.2 73.2,166.3 75.8,165C78.5,163.7 81.1,163 83.8,163C86.4,163 89,163.7 91.7,165C94.3,166.3 96.9,168.2 99.6,170.5C102.2,172.8 104.9,175.4 107.5,178C110.1,180.6 112.8,183.2 115.4,185.5C118.1,187.8 120.7,189.7 123.3,191C126,192.3 128.6,193 131.2,193C133.9,193 136.5,192.3 139.2,191C141.8,189.7 144.4,187.8 147.1,185.5C149.7,183.2 152.4,180.6 155,178C157.6,175.4 160.3,172.8 162.9,170.5C165.6,168.2 168.2,166.3 170.8,165C173.5,163.7 176.1,163 178.8,163C181.4,163 184,163.7 186.7,165C189.3,166.3 191.9,168.2 194.6,170.5C197.2,172.8 199.9,175.4 202.5,178C205.1,180.6 207.8,183.2 210.4,185.5C213.1,187.8 215.7,189.7 218.3,191C221,192.3 223.6,193 226.2,193C228.9,193 231.5,192.3 234.2,191C236.8,189.7 239.4,187.8 242.1,185.5C244.7,183.2 247.4,180.6 250,178" stroke-width="2"/><path class="u" d="M60,178C62.6,180.6 65.3,183.2 67.9,185.5C70.6,187.8 73.2,189.7 75.8,191C78.5,192.3 81.1,193 83.8,193C86.4,193 89,192.3 91.7,191C94.3,189.7 96.9,187.8 99.6,185.5C102.2,183.2 104.9,180.6 107.5,178C110.1,175.4 112.8,172.8 115.4,170.5C118.1,168.2 120.7,166.3 123.3,165C126,163.7 128.6,163 131.2,163C133.9,163 136.5,163.7 139.2,165C141.8,166.3 144.4,168.2 147.1,170.5C149.7,172.8 152.4,175.4 155,178C157.6,180.6 160.3,183.2 162.9,185.5C165.6,187.8 168.2,189.7 170.8,191C173.5,192.3 176.1,193 178.8,193C181.4,193 184,192.3 186.7,191C189.3,189.7 191.9,187.8 194.6,185.5C197.2,183.2 199.9,180.6 202.5,178C205.1,175.4 207.8,172.8 210.4,170.5C213.1,168.2 215.7,166.3 218.3,165C221,163.7 223.6,163 226.2,163C228.9,163 231.5,163.7 234.2,165C236.8,166.3 239.4,168.2 242.1,170.5C244.7,172.8 247.4,175.4 250,178" stroke-width="1.2" stroke-dasharray="5 3"/><circle cx="83.8" cy="163" r="3.4" fill="#E0B400" stroke="none"/><circle cx="131.2" cy="193" r="3.4" fill="#E0B400" stroke="none"/><circle cx="178.8" cy="163" r="3.4" fill="#E0B400" stroke="none"/><circle cx="226.2" cy="193" r="3.4" fill="#E0B400" stroke="none"/><circle cx="60" cy="178" r="2.8" fill="currentColor" stroke="none"/><circle cx="107.5" cy="178" r="2.8" fill="currentColor" stroke="none"/><circle cx="155" cy="178" r="2.8" fill="currentColor" stroke="none"/><circle cx="202.5" cy="178" r="2.8" fill="currentColor" stroke="none"/><circle cx="250" cy="178" r="2.8" fill="currentColor" stroke="none"/><text x="50" y="182" font-size="11.5" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">n = 4</text><text x="262" y="182" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">λ = L/2</text><path d="M64.8,206L245.2,206" stroke-width="1.3"/><path d="M250,206L244,208.7L244,203.3Z" fill="currentColor" stroke="none"/><path d="M60,206L66,203.3L66,208.7Z" fill="currentColor" stroke="none"/><text x="155" y="221" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">L</text>
</svg>
<figcaption>One to four loops between two fixed ends.</figcaption>
</figure>

1. The wave and its reflection run in opposite directions:

$$y_1=a\sin(kx-\omega t)$$

$$y_2=a\sin(kx+\omega t)$$

2. Superposition, with sin (A + B) + sin (A − B) = 2 sin A cos B:

$$\boxed{y=2a\sin kx\,\cos\omega t}$$

3. The amplitude 2a sin kx depends on the place. It is zero (node) where

$$kx=n\pi,\quad x=\frac{n\lambda}2$$

4. The end x = 0 is a node by itself. The end x = L must be one too:

$$L=\frac{n\lambda}2,\quad\lambda_n=\frac{2L}n$$

5. With ν = v/λ and v = √(T/μ):

$$\boxed{\nu_n=\frac{nv}{2L}=\frac n{2L}\sqrt{\frac T\mu}}$$

**Marks examiners look for:** opposite directions · the sum · the condition at **both** ends · n = 1, 2, 3 with drawings.

**Test it:** L = 65 cm and v = 286 m/s give 220 Hz for n = 1, the note A one octave below a tuning fork of 440 Hz.

## Famous problem: How far away was the earthquake?

An earthquake sends out two kinds of wave at the same moment. The longitudinal ones run at about 8.0 km/s, the transverse ones at about 4.5 km/s. A station feels the first jolt, and 50 s later the second, stronger one.

**Try it on paper:** how far away did the earth break? And how could a city use this gap?

<details><summary>Our worked solution</summary>

**Both waves run the same distance d.** The slower one needs longer:

$$\frac d{4.5}-\frac d{8.0}=50\ \text{s}$$

$$d\,(0.222-0.125)=50$$

$$\boxed{d\approx510\ \text{km}}$$

One station gives a distance, so a circle on the map. Three stations give three circles, and these meet in one point.

**The gap is a warning.** The first wave does little harm; the second one shakes houses. Stations near the source feel the first wave and send a radio signal, which runs at the speed of light. A city 200 km away has about 200/4.5 = 44 s before the strong wave, less the time the station needs. That is enough to stop trains and to get under a table.

</details>

## Famous problem: Why the frets of a guitar crowd together

On a guitar, thin metal bars (frets) shorten the string. From one fret to the next the frequency always grows by the **same factor**, and after 12 frets it has doubled.

**Try it on paper:** the open string is 65 cm long. Where does the 1st fret belong, where the 12th, where the 24th? Why do they get closer and closer?

<details><summary>Our worked solution</summary>

**The factor.** Twelve equal steps make 2:

$$r^{12}=2,\quad r=1.0595$$

**The length.** v is the same for all, so ν = v/2L means that L goes down as ν goes up:

$$L_n=\frac{65}{r^n}\ \text{cm}$$

- 1st fret: 65/1.0595 = 61.35 cm are left. The fret sits **3.65 cm** from the end.
- 12th fret: 65/2 = 32.5 cm. It sits **exactly in the middle**.
- 24th fret: 65/4 = 16.25 cm. Three quarters of the string are cut off.

**Each step takes away the same share, 5.6 %, of what is left.** What is left gets shorter, so the steps get shorter too.

Equal steps for the ear are equal **factors**, not equal differences. The ear hears 220 → 440 Hz and 440 → 880 Hz as the same step.

</details>

## Famous problem: How deep is the well?

You drop a stone into a dark well and hear the splash after exactly 3.0 s.

**Try it on paper:** how deep is the water? First forget the time the sound needs. Then do it properly, with v = 340 m/s and g = 9.8 m s⁻². How large was the error?

<details><summary>Our worked solution</summary>

**Without the sound:**

$$d=\tfrac12\times9.8\times3.0^2=44.1\ \text{m}$$

**With the sound.** The stone falls for the time t, the sound comes up in 3.0 − t. Both run the depth d:

$$4.9\,t^2=340\,(3.0-t)$$

$$4.9\,t^2+340\,t-1020=0$$

$$t=\frac{-340+\sqrt{340^2+4\times4.9\times1020}}{9.8}$$

$$t=2.88\ \text{s}$$

The sound needs the last 0.12 s:

$$d=340\times0.119$$

$$\boxed{d\approx41\ \text{m}}$$

The quick answer was 9 % too deep. For a well of 5 m the error is only about 3 %, and nobody would notice it.

</details>

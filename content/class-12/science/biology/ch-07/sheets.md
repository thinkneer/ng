# Ch 7 · Human Health and Disease — sheets

## Derivation sheet: How many must be vaccinated to protect everyone?

*About 10 lines · 8 minutes · an extra beyond the textbook.*

**To prove:** if each case would infect $R_0$ people in a town with no immunity, an outbreak dies out once the immune share is more than $1-\tfrac{1}{R_0}$.

<figure class="fig" id="sheet-herd">
<svg viewBox="0 0 348 156" role="img" aria-label="One case meets four people; three are immune, one catches the disease" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<circle cx="34" cy="70" r="9" fill="#E0B400" fill-opacity="0.8" stroke-width="1.3"/><path d="M46,64.2L124,22M119,22L124,22L121.3,26.2" stroke-width="1.1"/><circle cx="136" cy="22" r="9" fill="#E0B400" fill-opacity="0.8" stroke-width="1.3"/><path d="M46,68.1L124,54M119.3,52.4L124,54L120.1,57.1" stroke-width="1.1"/><circle cx="136" cy="54" r="9" class="uf" fill-opacity="0.45" stroke-width="1.3"/><path d="M46,71.9L124,86M120.1,82.9L124,86L119.3,87.6" stroke-width="1.1"/><circle cx="136" cy="86" r="9" class="uf" fill-opacity="0.45" stroke-width="1.3"/><path d="M46,75.8L124,118M121.3,113.8L124,118L119,118" stroke-width="1.1"/><circle cx="136" cy="118" r="9" class="uf" fill-opacity="0.45" stroke-width="1.3"/><g fill="currentColor" stroke="none" font-size="11.5"><text x="34" y="96" text-anchor="middle" font-weight="700">1 case</text><text x="158" y="26" font-size="11">not immune: catches it</text><text x="158" y="90" font-size="11">immune: the</text><text x="158" y="104" font-size="11">chain stops</text><text x="174" y="148" text-anchor="middle" font-weight="700" font-size="11">R₀ = 4, three in four immune: 1 case makes 1</text></g>
</svg>
<figcaption>Gold: infected. Coloured: immune.</figcaption>
</figure>

1. One case meets enough people to infect $R_0$ of them, if none is immune.
2. Let a share $p$ be immune. Only $(1-p)$ of those contacts can catch it.
3. So one case now makes

$$R=R_0(1-p)$$

4. The outbreak shrinks if each case makes less than one new case:

$$R_0(1-p)<1$$

5. Rearrange:

$$\boxed{p>1-\frac1{R_0}}$$

| Disease (rough values) | $R_0$ | Immune share needed |
|---|---|---|
| Polio | 6 | 83% |
| Measles | 15 | 93% |

**Check:** if $R_0=1$, the share needed is 0. Such a disease dies out by itself.

**What it means:** a newborn too young for the vaccine is protected by everyone around. That is a justification to write under "vaccination is a must for a healthy society".

**Marks examiners look for:** meaning of $R_0$, the factor $(1-p)$, the condition $R<1$, the final share.

## Derivation sheet: How long does a borrowed antibody last?

*About 8 lines · 6 minutes · an extra beyond the textbook.*

**To prove:** if borrowed antibody halves every $T$ days, it protects for $t=T\log_2\dfrac{C_0}{C}$ days, where $C$ is the least level that protects.

<figure class="fig" id="sheet-halves">
<svg viewBox="0 0 348 156" role="img" aria-label="Bars that halve with each half-life until they fall below the level that protects" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M34,14L34,120L340,120" stroke-width="1.2"/><rect x="48" y="24" width="30" height="96" rx="2" class="uf" fill-opacity="0.35"/><rect x="96" y="72" width="30" height="48" rx="2" class="uf" fill-opacity="0.35"/><rect x="144" y="96" width="30" height="24" rx="2" class="uf" fill-opacity="0.35"/><rect x="192" y="108" width="30" height="12" rx="2" class="uf" fill-opacity="0.35"/><rect x="240" y="114" width="30" height="6" rx="2" class="uf" fill-opacity="0.35"/><rect x="288" y="117" width="30" height="3" rx="2" class="uf" fill-opacity="0.35"/><path d="M34,108L340,108" stroke="#E0B400" stroke-width="2" stroke-dasharray="5 3"/><g fill="currentColor" stroke="none" font-size="11.5"><text x="63" y="134" text-anchor="middle" font-size="10.5">0</text><text x="63" y="19" text-anchor="middle" font-size="10.5">C₀</text><text x="111" y="134" text-anchor="middle" font-size="10.5">1</text><text x="111" y="67" text-anchor="middle" font-size="10.5">½</text><text x="159" y="134" text-anchor="middle" font-size="10.5">2</text><text x="159" y="91" text-anchor="middle" font-size="10.5">¼</text><text x="207" y="134" text-anchor="middle" font-size="10.5">3</text><text x="207" y="102" text-anchor="middle" font-size="10.5">⅛</text><text x="255" y="134" text-anchor="middle" font-size="10.5">4</text><text x="255" y="102" text-anchor="middle" font-size="10.5">1/16</text><text x="303" y="134" text-anchor="middle" font-size="10.5">5</text><text x="303" y="102" text-anchor="middle" font-size="10.5">1/32</text><text x="338" y="84" text-anchor="end" font-size="10.5">least that protects</text><text x="186" y="150" text-anchor="middle" font-size="10.5">half-lives passed</text></g>
</svg>
<figcaption>Here the level falls below the gold line after three half-lives.</figcaption>
</figure>

1. After one half-life the level is $\tfrac12C_0$; after $n$ of them it is $C_0\left(\tfrac12\right)^n$.
2. In $t$ days there are $n=\tfrac tT$ half-lives.
3. Protection ends when the level reaches $C$:

$$C_0\left(\tfrac12\right)^{t/T}=C$$

4. So $2^{t/T}=\dfrac{C_0}{C}$, and taking logs to base 2

$$\boxed{t=T\log_2\frac{C_0}{C}}$$

5. Human IgG halves in about 3 weeks. If a dose starts at 8 times the level needed, $t=21\times3=63$ days.

**Check:** double the dose and you gain only **one** more half-life, 21 days. Borrowed protection cannot be made to last by giving more of it. Only memory lasts.

**Marks examiners look for:** halving in each half-life, $n=t/T$, the log step, the comment on dose.

## Famous problem: How can so few genes make a million antibodies?

A human has about 20,000 genes that code for proteins. Yet our B-cells can make millions of different antibodies, each with its own shape. One gene for each is impossible. How is it done?

*Try it first: how many different outfits come from 4 shirts, 3 trousers and 2 pairs of shoes?*

<details><summary>Our worked solution</summary>

Susumu Tonegawa found the answer in 1976 and received the Nobel Prize in 1987. A B-cell does not inherit a finished antibody gene. It inherits **pieces**, and cuts and joins one of each kind.

<figure class="fig" id="sheet-genes">
<svg viewBox="0 0 348 144" role="img" aria-label="Rows of gene pieces: one V, one D and one J are picked for the heavy chain, one V and one J for the light chain" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="62" y="15" width="9" height="14" rx="2" class="uf" fill-opacity="0.15" stroke-width="0.9"/><rect x="74" y="15" width="9" height="14" rx="2" class="uf" fill-opacity="0.15" stroke-width="0.9"/><rect x="86" y="15" width="9" height="14" rx="2" class="uf" fill-opacity="0.15" stroke-width="0.9"/><rect x="98" y="15" width="9" height="14" rx="2" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="110" y="15" width="9" height="14" rx="2" class="uf" fill-opacity="0.15" stroke-width="0.9"/><rect x="122" y="15" width="9" height="14" rx="2" class="uf" fill-opacity="0.15" stroke-width="0.9"/><rect x="134" y="15" width="9" height="14" rx="2" class="uf" fill-opacity="0.15" stroke-width="0.9"/><rect x="146" y="15" width="9" height="14" rx="2" class="uf" fill-opacity="0.15" stroke-width="0.9"/><rect x="158" y="15" width="9" height="14" rx="2" class="uf" fill-opacity="0.15" stroke-width="0.9"/><rect x="186" y="15" width="9" height="14" rx="2" class="uf" fill-opacity="0.15" stroke-width="0.9"/><rect x="198" y="15" width="9" height="14" rx="2" class="uf" fill-opacity="0.15" stroke-width="0.9"/><rect x="210" y="15" width="9" height="14" rx="2" class="uf" fill-opacity="0.15" stroke-width="0.9"/><rect x="222" y="15" width="9" height="14" rx="2" class="uf" fill-opacity="0.15" stroke-width="0.9"/><rect x="234" y="15" width="9" height="14" rx="2" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="246" y="15" width="9" height="14" rx="2" class="uf" fill-opacity="0.15" stroke-width="0.9"/><rect x="274" y="15" width="9" height="14" rx="2" class="uf" fill-opacity="0.15" stroke-width="0.9"/><rect x="286" y="15" width="9" height="14" rx="2" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="298" y="15" width="9" height="14" rx="2" class="uf" fill-opacity="0.15" stroke-width="0.9"/><rect x="310" y="15" width="9" height="14" rx="2" class="uf" fill-opacity="0.15" stroke-width="0.9"/><rect x="62" y="71" width="9" height="14" rx="2" class="uf" fill-opacity="0.15" stroke-width="0.9"/><rect x="74" y="71" width="9" height="14" rx="2" class="uf" fill-opacity="0.15" stroke-width="0.9"/><rect x="86" y="71" width="9" height="14" rx="2" class="uf" fill-opacity="0.15" stroke-width="0.9"/><rect x="98" y="71" width="9" height="14" rx="2" class="uf" fill-opacity="0.15" stroke-width="0.9"/><rect x="110" y="71" width="9" height="14" rx="2" class="uf" fill-opacity="0.15" stroke-width="0.9"/><rect x="122" y="71" width="9" height="14" rx="2" class="uf" fill-opacity="0.15" stroke-width="0.9"/><rect x="134" y="71" width="9" height="14" rx="2" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="146" y="71" width="9" height="14" rx="2" class="uf" fill-opacity="0.15" stroke-width="0.9"/><rect x="158" y="71" width="9" height="14" rx="2" class="uf" fill-opacity="0.15" stroke-width="0.9"/><rect x="186" y="71" width="9" height="14" rx="2" class="uf" fill-opacity="0.15" stroke-width="0.9"/><rect x="198" y="71" width="9" height="14" rx="2" class="uf" fill-opacity="0.15" stroke-width="0.9"/><rect x="210" y="71" width="9" height="14" rx="2" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="222" y="71" width="9" height="14" rx="2" class="uf" fill-opacity="0.15" stroke-width="0.9"/><g fill="currentColor" stroke="none" font-size="11.5"><text x="6" y="26" font-weight="700">heavy</text><text x="115" y="44" text-anchor="middle" font-size="10.5">40 V</text><text x="221" y="44" text-anchor="middle" font-size="10.5">25 D</text><text x="297" y="44" text-anchor="middle" font-size="10.5">6 J</text><text x="6" y="82" font-weight="700">light</text><text x="115" y="100" text-anchor="middle" font-size="10.5">40 V</text><text x="209" y="100" text-anchor="middle" font-size="10.5">5 J</text><text x="6" y="122" font-size="11">heavy: 1 V + 1 D + 1 J</text><text x="6" y="137" font-size="11">light: 1 V + 1 J (one of its two families)</text></g>
</svg>
<figcaption>Gold: the pieces this one B-cell has picked. Fewer boxes are drawn than there are. The counts are approximate.</figcaption>
</figure>

1. **Heavy chain:** one of 40 V, one of 25 D, one of 6 J pieces.

$$40\times25\times6=6000$$

2. **Light chain**, first family: $40\times5=200$. Second family: $30\times4=120$. Together 320.
3. Any heavy chain can go with any light chain:

$$6000\times320=\boxed{19.2\text{ lakh}}$$

4. That is about **2 million** antibodies from about **150** pieces ($71+45+34=150$).
5. The cell also adds and removes a few bases where the pieces join. This raises the number many times more.

So the body holds the lock before it has ever met the key.

</details>

## Famous problem: The cook nobody suspected

In 1906 a family in a rented summer house near New York fell ill with typhoid. George Soper, a sanitary engineer, checked the water, the milk and the drains, and found nothing. Then he traced the family's cook, Mary Mallon, back through her earlier jobs.

<figure class="fig" id="sheet-houses">
<svg viewBox="0 0 348 112" role="img" aria-label="Eight houses in a row, seven of them gold for typhoid" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M12,40L27,24L42,40V66H12Z" fill="#E0B400" fill-opacity="0.55"/><rect x="23" y="50" width="8" height="16" rx="1" stroke-width="1"/><path d="M54,40L69,24L84,40V66H54Z" fill="#E0B400" fill-opacity="0.55"/><rect x="65" y="50" width="8" height="16" rx="1" stroke-width="1"/><path d="M96,40L111,24L126,40V66H96Z" fill="#E0B400" fill-opacity="0.55"/><rect x="107" y="50" width="8" height="16" rx="1" stroke-width="1"/><path d="M138,40L153,24L168,40V66H138Z" fill="#E0B400" fill-opacity="0.55"/><rect x="149" y="50" width="8" height="16" rx="1" stroke-width="1"/><path d="M180,40L195,24L210,40V66H180Z"/><rect x="191" y="50" width="8" height="16" rx="1" stroke-width="1"/><path d="M222,40L237,24L252,40V66H222Z" fill="#E0B400" fill-opacity="0.55"/><rect x="233" y="50" width="8" height="16" rx="1" stroke-width="1"/><path d="M264,40L279,24L294,40V66H264Z" fill="#E0B400" fill-opacity="0.55"/><rect x="275" y="50" width="8" height="16" rx="1" stroke-width="1"/><path d="M306,40L321,24L336,40V66H306Z" fill="#E0B400" fill-opacity="0.55"/><rect x="317" y="50" width="8" height="16" rx="1" stroke-width="1"/><g fill="currentColor" stroke="none" font-size="11.5"><text x="27" y="82" text-anchor="middle" font-size="10.5">1</text><text x="69" y="82" text-anchor="middle" font-size="10.5">2</text><text x="111" y="82" text-anchor="middle" font-size="10.5">3</text><text x="153" y="82" text-anchor="middle" font-size="10.5">4</text><text x="195" y="82" text-anchor="middle" font-size="10.5">5</text><text x="237" y="82" text-anchor="middle" font-size="10.5">6</text><text x="279" y="82" text-anchor="middle" font-size="10.5">7</text><text x="321" y="82" text-anchor="middle" font-size="10.5">8</text><text x="174" y="104" text-anchor="middle" font-size="11">gold = typhoid in the family that hired her</text></g>
</svg>
<figcaption>Of the eight families she had worked for, seven had typhoid.</figcaption>
</figure>

She had never felt ill. Suppose that in those years 1 household in 50 had typhoid by ordinary bad luck. Could seven out of eight be chance?

*Try it first: what is the chance for just two particular houses?*

<details><summary>Our worked solution</summary>

1. For one house, by luck: $\tfrac1{50}=0.02$.
2. For seven particular houses: $0.02^7=1.28\times10^{-12}$.
3. The one lucky house can be any of the 8, and it stays well with chance 0.98:

$$8\times1.28\times10^{-12}\times0.98\approx\boxed{1\times10^{-11}}$$

4. That is one chance in a hundred thousand million. It was not luck. The houses had only the **cook** in common.
5. Numbers point; they do not prove. The proof came from the laboratory: her stool was full of *Salmonella typhi*.
6. She was the first healthy carrier of typhoid to be identified in the United States. She was kept in isolation for about 26 years in all, although others like her walked free. People still argue about whether that was fair.

The 1 in 50 is our own assumption. Try 1 in 10: the answer is still less than one in a million.

</details>

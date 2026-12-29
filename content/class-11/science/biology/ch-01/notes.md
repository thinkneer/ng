# Ch 1 · The Living World

A brinjal, a tiger and the bacteria in curd are all alive. Are they related? Biologists answer with a set of boxes, one inside another, and a rule for naming whatever sits in them. One question runs through this chapter: **how far up must two living things climb before they meet in one box?**

:::tip You need from earlier
- **Five kingdoms:** Monera, Protista, Fungi, Plantae, Animalia (Class 9 Science, Patterns in Life).
- **Cells with and without a true nucleus** (Class 9 Science, Cell).
- **Chromosomes in pairs, halved in egg and sperm** (Class 9 Science, Reproduction).
- **Powers of ten and logarithms** (Class 9 and 11 Maths).
:::

*Read alongside NCERT Biology, Chapter 1 ([ncert.nic.in/textbook/pdf/kebo101.pdf](https://ncert.nic.in/textbook/pdf/kebo101.pdf)). In most drawings here, gold marks the smallest box that two or more things share.*

## Seven tags, how many plants?

*Puts the chapter's question on one page*

Seven baskets in a market are covered with cloth. You can read only the tags.

<figure class="fig" id="seven-tags">
<svg viewBox="0 0 360 124" role="img" aria-label="Seven market tags: brinjal, baingan, aubergine, eggplant, potato, Shimla mirch, kali mirch" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,8H84V52H20L6,30Z" class="uf" fill-opacity="0.16"/><circle cx="19" cy="30" r="3"/><g fill="currentColor" stroke="none" font-size="11"><text x="53" y="26" text-anchor="middle" font-weight="bold">1</text><text x="53" y="41" text-anchor="middle">brinjal</text></g><path d="M109,8H173V52H109L95,30Z" class="uf" fill-opacity="0.16"/><circle cx="108" cy="30" r="3"/><g fill="currentColor" stroke="none" font-size="11"><text x="142" y="26" text-anchor="middle" font-weight="bold">2</text><text x="142" y="41" text-anchor="middle">baingan</text></g><path d="M198,8H262V52H198L184,30Z" class="uf" fill-opacity="0.16"/><circle cx="197" cy="30" r="3"/><g fill="currentColor" stroke="none" font-size="11"><text x="231" y="26" text-anchor="middle" font-weight="bold">3</text><text x="231" y="41" text-anchor="middle">aubergine</text></g><path d="M287,8H351V52H287L273,30Z" class="uf" fill-opacity="0.16"/><circle cx="286" cy="30" r="3"/><g fill="currentColor" stroke="none" font-size="11"><text x="320" y="26" text-anchor="middle" font-weight="bold">4</text><text x="320" y="41" text-anchor="middle">eggplant</text></g><path d="M64,68H128V112H64L50,90Z" class="uf" fill-opacity="0.16"/><circle cx="63" cy="90" r="3"/><g fill="currentColor" stroke="none" font-size="11"><text x="97" y="86" text-anchor="middle" font-weight="bold">5</text><text x="97" y="101" text-anchor="middle">potato</text></g><path d="M153,68H217V112H153L139,90Z" class="uf" fill-opacity="0.16"/><circle cx="152" cy="90" r="3"/><g fill="currentColor" stroke="none" font-size="11"><text x="186" y="86" text-anchor="middle" font-weight="bold">6</text><text x="186" y="101" text-anchor="middle" font-size="9.8">Shimla mirch</text></g><path d="M242,68H306V112H242L228,90Z" class="uf" fill-opacity="0.16"/><circle cx="241" cy="90" r="3"/><g fill="currentColor" stroke="none" font-size="11"><text x="275" y="86" text-anchor="middle" font-weight="bold">7</text><text x="275" y="101" text-anchor="middle">kali mirch</text></g>
</svg>
<figcaption>Seven names. Not seven plants.</figcaption>
</figure>

Write two guesses on paper before you read on. **How many different kinds of plant are here? Which two different kinds are the closest relatives?** One pair of tags shares a word, *mirch*. Does that make them family?

Keep the paper. The last page opens the baskets.

```ng-explain
id: tags-guess
prompt: Write the number of kinds you expect and the closest pair, with one reason each.
lines: 3
answer: Any honest guess is fine now. You will correct it yourself on the last page, using only the ranks of classification.
```

**In one breath:** Common names mislead in two ways: one plant can have many names, and one word can be shared by plants that are not close at all.

## Each different kind is a species

Look around, then look over a wider area. A dense forest shows more kinds of life than a garden, and a drop of pond water holds kinds you cannot see at all. Each different kind of plant, animal or other organism represents a **[[species]]**. The number and types of organisms on earth is its **[[biodiversity]]**.

Your book gives the number known and described: **1.7 to 1.8 million**, that is 17 to 18 lakh. New ones are added all the time, even from places already searched.

<aside class="side-note"><b>Side note:</b> Today's world lists have passed 2 million. In the exam, write the book's figure, 1.7–1.8 million.</aside>

```ng-numerical
id: reading-the-list
title: How long to read the list?
question: You read out {{r}} species names a minute, {{h}} hours a day. How many days do {{N}} lakh names take?
var: N | 17 | 18 | 0.5
var: r | 10 | 30 | 5
var: h | 4 | 8 | 1
answer: N*100000/(r*60*h)
unit: days
dp: 0
tol: 2
step: Names in a day $={{r}}\times60\times{{h}}={{r*60*h}}$
step: Days $=\dfrac{ {{N*100000}} }{ {{r*60*h}} }=$ **{{N*100000/(r*60*h):0}} days**
```

**In one breath:** Every different kind of organism is a species; 1.7–1.8 million are described, and the count still grows.

## One plant, many names

You know the plants and animals near you by **local names**. Those names change from place to place, even inside one country. *Aam*, *aamba* and *maa* are one tree. The opposite also happens. A starfish, a jellyfish and a silverfish share a word, and none of them is a fish.

So biologists standardise. One organism, one name, the same all over the world. [[Vernacular]] names stay useful at home. They only fail when two people from different places must be sure they mean the same thing.

```ng-fill
id: fish-that-are-not
title: Quick check: is it a fish?
cols: Name | What it is
row: starfish | [[a spiny-skinned sea animal]]
row: jellyfish | [[a soft, stinging sea animal]]
row: silverfish | [[an insect in old books]]
row: seahorse | [[a true fish]]
```

**In one breath:** Local names differ from place to place and can mislead, so each organism needs one name that is the same everywhere.

## Know it before you name it

A name is only useful if we know what it is tied to. So two jobs come in order.

- **Identification** is describing the organism correctly, so that we know which one it is.
- **[[Nomenclature]]** is giving it a standard name, the same all over the world.

Get the first wrong and the second does harm. The harmless rat snake (*Ptyas mucosa*) is often killed because people take it for a cobra (*Naja naja*). And the treatment for a bite depends on which snake it was: the common Indian antivenom is made against four species and may do little against a snake outside that list.

```ng-explain
id: identify-first
prompt: Why can nomenclature not come before identification? Two lines.
lines: 2
```

**In one breath:** Identification fixes which organism we mean; nomenclature then ties one standard name to it.

## One rule book for everyone

A name works only if all biologists follow the same rules. Two codes carry them.

- **Plants:** International Code of Botanical Nomenclature, **ICBN**.
- **Animals:** International Code of Zoological Nomenclature, **ICZN**.

The codes promise two things. Each organism has **only one name**, and that name has **not been used for any other organism**. A good description lets a person in any part of the world arrive at the same name.

<aside class="side-note"><b>Side note:</b> In 2011 the botanical code took a longer name that also covers algae and fungi, shortened to ICN. Bacteria have a code of their own. Your book, and the exam, still say ICBN.</aside>

```ng-fill
id: codes-check
title: Quick check: which code?
cols: Organism | Code
row: wheat | [[ICBN]]
row: housefly | [[ICZN]]
row: neem | [[ICBN]]
row: lion | [[ICZN]]
```

**In one breath:** ICBN rules plant names and ICZN animal names: one organism, one name, and no name used twice.

## Two words for every species

**Carolus Linnaeus** gave the system all biologists now use. Each name has two parts, so it is called **[[binomial nomenclature|binomial-nomenclature]]**.

```ng-figure
id: name-parts
title: Read a scientific name
svg:
<svg viewBox="0 0 360 124" role="img" aria-label="The scientific name Mangifera indica Linn. with its three parts marked" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<g fill="currentColor" stroke="none" font-size="11"><text x="104" y="64" text-anchor="middle" font-style="italic" font-size="27">Mangifera</text><text x="214" y="64" text-anchor="middle" font-style="italic" font-size="27">indica</text><text x="300" y="64" text-anchor="middle" font-size="22">Linn.</text></g><path d="M46,76V82H162V76M182,76V82H248V76M276,76V82H324V76"/><g fill="currentColor" stroke="none" font-size="11"><text x="104" y="100" text-anchor="middle" font-weight="bold">genus</text><text x="104" y="114" text-anchor="middle">capital first letter</text><text x="214" y="100" text-anchor="middle" font-weight="bold">specific epithet</text><text x="214" y="114" text-anchor="middle">all small letters</text><text x="306" y="100" text-anchor="middle" font-weight="bold">author</text><text x="306" y="114" text-anchor="middle">who described it</text></g>
</svg>
caption: Mango, in full.
part: 104, 20 | Genus | Mangifera. Other species may share this word.
part: 214, 20 | Specific epithet | indica. It means nothing alone; many plants are called indica.
part: 300, 24 | Author | Linn. says that Linnaeus first described this species. It comes last, shortened.
```

The first word is the **[[genus]]**. The second is the **[[specific epithet|specific-epithet]]**. It works like a surname and a given name: *Solanum tuberosum* is potato, and *Solanum melongena* sits beside it in the same genus.

```ng-draw
id: write-a-name
title: Write the mango's name and label its parts
svg: ref: notes#name-parts
time: 2
```

**In one breath:** A scientific name = genus + specific epithet, with the author's shortened name last; the system is Linnaeus's.

## Write it without losing the mark

The rules are short, and one of them is tested very often.

1. Names are generally in **Latin**, or are made to look Latin, whatever language they come from.
2. Genus first, epithet second.
3. **In print: italics. By hand: underline each word separately.** Both show the Latin origin.
4. The genus starts with a **capital** letter, the epithet with a **small** one.
5. The author's name comes last, shortened, and is not in italics.

<figure class="fig" id="right-wrong">
<svg viewBox="0 0 360 152" role="img" aria-label="Two right ways and two wrong ways to write Mangifera indica" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="6" y="6" width="168" height="140" rx="7" class="uf" fill-opacity="0.12" stroke-width="1.2"/><rect x="186" y="6" width="168" height="140" rx="7" fill="currentColor" fill-opacity="0.05" stroke-width="1.2"/><g fill="currentColor" stroke="none" font-size="11"><text x="90" y="24" text-anchor="middle" font-weight="bold">Right</text><text x="90" y="56" text-anchor="middle" font-style="italic" font-size="15">Mangifera indica</text><text x="90" y="72" text-anchor="middle">printed: italics</text><text x="63" y="106" text-anchor="middle" font-size="15">Mangifera</text><text x="127" y="106" text-anchor="middle" font-size="15">indica</text><text x="90" y="128" text-anchor="middle">by hand: two underlines</text><text x="270" y="24" text-anchor="middle" font-weight="bold">Wrong</text><text x="270" y="56" text-anchor="middle" font-style="italic" font-size="15">Mangifera Indica</text><text x="270" y="72" text-anchor="middle">capital I in the epithet</text><text x="270" y="106" text-anchor="middle" font-size="15">Mangifera indica</text><text x="270" y="128" text-anchor="middle">one line under both</text></g><path d="M30,111H96M108,111H147" class="u" stroke-width="2.6"/><path d="M212,111H328" stroke-width="1.6"/>
</svg>
<figcaption>The gap between the two underlines is worth a mark.</figcaption>
</figure>

```ng-fill
id: name-clinic
title: Find the slip
cols: Written in print | Verdict
row: *Homo Sapiens* | [[small s]]
row: *panthera leo* | [[capital P]]
row: Musca domestica | [[needs italics]]
row: *Triticum aestivum* | [[correct]]
```

```ng-mnemonic
id: caps-small
title: Which letter is capital?
trick: **G**enus is **G**rand, **s**pecies is **s**mall.
meaning: The **genus** takes a capital letter; the **specific epithet** takes a small one.
prompt: In a scientific name, which word starts with a capital letter?
```

**In one breath:** Latin, two words, capital then small, italic in print, two separate underlines by hand.

## Why put things in groups at all?

Nobody can study 17 lakh species one at a time. So we group them by **characters that are easy to observe**. This is **[[classification]]**.

A group does more than tidy a shelf. It lets you **predict**. Say *mammal*, and you already expect hair and external ears. Say *Alsatian*, and you know more still. Datura, brinjal and potato sit in one family, and that family is known for strong plant chemicals. So when a new wild member turns up, a chemist knows what to look for, and a careful person does not taste it.

```ng-explain
id: predict-from-group
prompt: Someone tells you only that an unseen animal is an insect. Write three things you can now expect.
lines: 3
answer: Three pairs of jointed legs, a body in three parts, a hard outer covering. (Usually wings and two feelers too.) The group told you all this before you saw the animal.
```

**In one breath:** Classification groups organisms by easily observable characters, so we can study many through a few and predict what we have not yet seen.

## A taxon is a group you can name

*Dogs*, *mammals*, *wheat*, *plants*: each is a convenient group. The scientific word is **[[taxon]]** (plural **taxa**). Taxa can sit at very different levels.

```ng-figure
id: taxa-levels
title: Three taxa, three levels
svg:
<svg viewBox="0 0 340 184" role="img" aria-label="Three taxa, one inside the other: animals hold mammals, mammals hold dogs" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<ellipse cx="170" cy="92" rx="164" ry="88" fill="currentColor" fill-opacity="0.05"/><ellipse cx="160" cy="104" rx="118" ry="64" class="uf" fill-opacity="0.14"/><ellipse cx="146" cy="120" rx="62" ry="38" fill="#E0B400" fill-opacity="0.35"/><g transform="translate(132 122) scale(0.95)"><path d="M-12,-4Q-12,-14 0,-14Q12,-14 12,-4Q12,12 0,14Q-12,12 -12,-4Z" fill="currentColor" fill-opacity="0.1"/><path d="M-10,-11Q-20,-10 -18,6Q-13,8 -12,-2M10,-11Q20,-10 18,6Q13,8 12,-2" fill="currentColor" fill-opacity="0.3"/><circle cx="-5" cy="-3" r="1.4" fill="currentColor"/><circle cx="5" cy="-3" r="1.4" fill="currentColor"/><path d="M-3,4H3L0,7ZM0,7V10"  fill="currentColor"/></g><g transform="translate(236 104) scale(0.85)"><circle cx="0" cy="-12" r="6" fill="currentColor" fill-opacity="0.15"/><path d="M-9,14V2Q-9,-5 0,-5Q9,-5 9,2V14" fill="currentColor" fill-opacity="0.15"/></g><g transform="translate(296 66) scale(0.8)"><path d="M0,-6V10" stroke-width="4"/><circle cx="0" cy="-10" r="3.4" fill="currentColor"/><path d="M-1,-4Q-16,-10 -15,2Q-10,6 -1,0M1,-4Q16,-10 15,2Q10,6 1,0" fill="currentColor" fill-opacity="0.12"/></g><g fill="currentColor" stroke="none" font-size="11"><text x="170" y="27" text-anchor="middle" font-weight="bold">animals</text><text x="160" y="62" text-anchor="middle" font-weight="bold">mammals</text><text x="178" y="126" text-anchor="middle" font-weight="bold">dogs</text></g>
</svg>
caption: Every dog is a mammal; every mammal is an animal.
part: 24, 92 | Animals | The widest of the three. A fly is in this box and in neither of the others.
part: 62, 104 | Mammals | Hair and external ears. You are here.
part: 150, 148 | Dogs | The smallest box, whose members share the most.
```

:::tip One taxon, two taxa
“Mammals are a taxa” is wrong. Write “mammals are a **taxon**; dogs and mammals are two **taxa**”.
:::

```ng-fill
id: taxa-order
title: Quick check: smaller to larger
cols: Three taxa | In order
row: plants, wheat, grasses | [[wheat, grasses, plants]]
row: birds, animals, crows | [[crows, birds, animals]]
```

**In one breath:** A taxon is a named group of organisms at any level, from wheat to all plants.

## Taxonomy: four jobs in a row

The process of classifying organisms into taxa is **[[taxonomy]]**. It rests on four basic processes.

```ng-steps
id: four-jobs
title: A flower nobody recognises
svg:
<svg viewBox="0 0 360 130" role="img" aria-label="An unknown flower is described, matched, named and placed" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<g data-step="1"><g transform="translate(44 48) scale(1.2)"><ellipse cx="0" cy="-10" rx="5" ry="8" transform="rotate(0)" class="uf" fill-opacity="0.35"/><ellipse cx="0" cy="-10" rx="5" ry="8" transform="rotate(72)" class="uf" fill-opacity="0.35"/><ellipse cx="0" cy="-10" rx="5" ry="8" transform="rotate(144)" class="uf" fill-opacity="0.35"/><ellipse cx="0" cy="-10" rx="5" ry="8" transform="rotate(216)" class="uf" fill-opacity="0.35"/><ellipse cx="0" cy="-10" rx="5" ry="8" transform="rotate(288)" class="uf" fill-opacity="0.35"/><circle r="4" fill="#E0B400"/></g><rect x="12" y="84" width="64" height="38" rx="7" class="uf" fill-opacity="0.1" stroke-width="1.2"/><g fill="currentColor" stroke="none" font-size="11"><text x="44" y="99" text-anchor="middle">5 petals</text><text x="44" y="113" text-anchor="middle">hairy leaf</text></g></g><g data-step="2"><path d="M82,48L100,48M93.9,44.6L100,48L93.9,51.4" stroke-width="1.3"/><rect x="106" y="18" width="64" height="60" rx="7" fill="currentColor" fill-opacity="0.05" stroke-width="1.2"/><g transform="translate(124 42) scale(0.6)"><ellipse cx="0" cy="-10" rx="5" ry="8" transform="rotate(0)" class="uf" fill-opacity="0.35"/><ellipse cx="0" cy="-10" rx="5" ry="8" transform="rotate(72)" class="uf" fill-opacity="0.35"/><ellipse cx="0" cy="-10" rx="5" ry="8" transform="rotate(144)" class="uf" fill-opacity="0.35"/><ellipse cx="0" cy="-10" rx="5" ry="8" transform="rotate(216)" class="uf" fill-opacity="0.35"/><ellipse cx="0" cy="-10" rx="5" ry="8" transform="rotate(288)" class="uf" fill-opacity="0.35"/><circle r="4" fill="#E0B400"/></g><g transform="translate(152 42) scale(0.6)"><ellipse cx="0" cy="-10" rx="5" ry="8" transform="rotate(0)" class="uf" fill-opacity="0.35"/><ellipse cx="0" cy="-10" rx="5" ry="8" transform="rotate(72)" class="uf" fill-opacity="0.35"/><ellipse cx="0" cy="-10" rx="5" ry="8" transform="rotate(144)" class="uf" fill-opacity="0.35"/><ellipse cx="0" cy="-10" rx="5" ry="8" transform="rotate(216)" class="uf" fill-opacity="0.35"/><ellipse cx="0" cy="-10" rx="5" ry="8" transform="rotate(288)" class="uf" fill-opacity="0.35"/><circle r="4" fill="#E0B400"/></g><g fill="currentColor" stroke="none" font-size="11"><text x="138" y="68" text-anchor="middle" font-weight="bold">same?</text><text x="138" y="99" text-anchor="middle">compare with</text><text x="138" y="113" text-anchor="middle">known plants</text></g></g><g data-step="3"><path d="M176,48L194,48M187.9,44.6L194,48L187.9,51.4" stroke-width="1.3"/><path d="M212,32H262V64H212L200,48Z" fill="#E0B400" fill-opacity="0.45"/><circle cx="211" cy="48" r="2.5"/><g fill="currentColor" stroke="none" font-size="11"><text x="238" y="52" text-anchor="middle" font-weight="bold">name</text><text x="231" y="99" text-anchor="middle">two words,</text><text x="231" y="113" text-anchor="middle">by the code</text></g></g><g data-step="4"><path d="M268,48L284,48M277.9,44.6L284,48L277.9,51.4" stroke-width="1.3"/><rect x="290" y="14" width="64" height="68" rx="7" class="uf" fill-opacity="0.08" stroke-width="1.2"/><rect x="297" y="28" width="50" height="48" rx="7" class="uf" fill-opacity="0.18" stroke-width="1.2"/><rect x="304" y="42" width="36" height="28" rx="7" fill="#E0B400" fill-opacity="0.5" stroke-width="1.2"/><g transform="translate(322 57) scale(0.5)"><ellipse cx="0" cy="-10" rx="5" ry="8" transform="rotate(0)" class="uf" fill-opacity="0.35"/><ellipse cx="0" cy="-10" rx="5" ry="8" transform="rotate(72)" class="uf" fill-opacity="0.35"/><ellipse cx="0" cy="-10" rx="5" ry="8" transform="rotate(144)" class="uf" fill-opacity="0.35"/><ellipse cx="0" cy="-10" rx="5" ry="8" transform="rotate(216)" class="uf" fill-opacity="0.35"/><ellipse cx="0" cy="-10" rx="5" ry="8" transform="rotate(288)" class="uf" fill-opacity="0.35"/><circle r="4" fill="#E0B400"/></g><g fill="currentColor" stroke="none" font-size="11"><text x="322" y="99" text-anchor="middle">its place in</text><text x="322" y="113" text-anchor="middle">the groups</text></g></g>
</svg>
step: **Characterisation.** Describe its characters: petals, leaves, seeds, cells.
step: **Identification.** Compare it with known organisms. Is it one of them, or new?
step: **Nomenclature.** Give it one correct name under the code.
step: **Classification.** Place it in its groups.
```

Modern taxonomy looks past the outside. It uses **external and internal structure, the structure of the cell, the development process and ecological information**.

```ng-mnemonic
id: chin-c
title: The four processes
trick: **C**lever **I**ndians **N**ame **C**arefully
meaning: **C**haracterisation, **I**dentification, **N**omenclature, **C**lassification.
prompt: Name the four processes basic to taxonomy, in order.
```

```ng-fill
id: which-job
title: Quick check: which job is it?
cols: What is being done | Process
row: counting the petals | [[characterisation]]
row: finding a match in a book of plants | [[identification]]
row: writing *Mangifera indica* | [[nomenclature]]
row: placing it in Anacardiaceae | [[classification]]
```

**In one breath:** Taxonomy = characterisation, identification, nomenclature, classification, using structure, cells, development and ecology.

## Systematics: who is related to whom?

The first classifications were about **use**. People needed food, clothing and shelter, so plants were sorted by what they gave.

Later came another question: how are these organisms **related**? That study is **[[systematics]]**, from the Latin *systema*, an orderly arrangement. Linnaeus called his book *Systema Naturae*. The field later grew to include identification, nomenclature and classification, and it takes **evolutionary relationships** into account.

```ng-compare
id: taxonomy-systematics
title: Taxonomy and systematics
cols: Taxo­nomy | Syste­matics
row: Asks | which group? what name? | who is related to whom?
row: Uses | characters | characters and evolution
row: Picture | labelled boxes | a branching tree
```

```ng-explain
id: use-or-kinship
prompt: A shop shelves turmeric, chilli and salt together. Is that taxonomy, systematics or neither? Why?
lines: 2
answer: Neither. It groups things by use, as the earliest classifications did. Salt is not even an organism.
```

**In one breath:** Systematics studies the diversity of organisms and their evolutionary relationships; taxonomy sorts and names them.

## Boxes inside boxes

Classification is not one step. It is a **[[hierarchy]]** of steps. Each step is a **rank** or **taxonomic category**, and all of them together make the **taxonomic hierarchy**. Each category is a unit of classification.

```ng-figure
id: hierarchy
title: The seven ranks, with you in them
svg:
<svg viewBox="0 0 340 226" role="img" aria-label="Seven ranks from kingdom at the top to species at the bottom, with the human example" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="7.0" y="6" width="326" height="26" rx="7" class="uf" fill-opacity="0.08" stroke-width="1.2"/><g fill="currentColor" stroke="none" font-size="11"><text x="170" y="23" text-anchor="middle"><tspan font-weight="bold">Kingdom</tspan> · Animalia</text></g><rect x="19.0" y="37" width="302" height="26" rx="7" class="uf" fill-opacity="0.115" stroke-width="1.2"/><g fill="currentColor" stroke="none" font-size="11"><text x="170" y="54" text-anchor="middle"><tspan font-weight="bold">Phylum</tspan> · Chordata</text></g><rect x="31.0" y="68" width="278" height="26" rx="7" class="uf" fill-opacity="0.15000000000000002" stroke-width="1.2"/><g fill="currentColor" stroke="none" font-size="11"><text x="170" y="85" text-anchor="middle"><tspan font-weight="bold">Class</tspan> · Mammalia</text></g><rect x="43.0" y="99" width="254" height="26" rx="7" class="uf" fill-opacity="0.185" stroke-width="1.2"/><g fill="currentColor" stroke="none" font-size="11"><text x="170" y="116" text-anchor="middle"><tspan font-weight="bold">Order</tspan> · Primata</text></g><rect x="54.0" y="130" width="232" height="26" rx="7" class="uf" fill-opacity="0.22000000000000003" stroke-width="1.2"/><g fill="currentColor" stroke="none" font-size="11"><text x="170" y="147" text-anchor="middle"><tspan font-weight="bold">Family</tspan> · Hominidae</text></g><rect x="64.0" y="161" width="212" height="26" rx="7" class="uf" fill-opacity="0.255" stroke-width="1.2"/><g fill="currentColor" stroke="none" font-size="11"><text x="170" y="178" text-anchor="middle"><tspan font-weight="bold">Genus</tspan> · <tspan font-style="italic">Homo</tspan></text></g><rect x="67.0" y="192" width="206" height="26" rx="7" fill="#E0B400" fill-opacity="0.55" stroke-width="1.2"/><g fill="currentColor" stroke="none" font-size="11"><text x="170" y="209" text-anchor="middle"><tspan font-weight="bold">Species</tspan> · <tspan font-style="italic">Homo sapiens</tspan></text></g>
</svg>
caption: Read upwards from species to kingdom: this is ascending order.
part: 320, 19 | Kingdom | The highest category. It holds the most kinds, and they share the least.
part: 296, 50 | Phylum | Called division in plants.
part: 284, 143 | Family | Related genera. Ours is Hominidae.
part: 262, 205 | Species | The lowest category for every organism, plant or animal.
```

```ng-draw
id: draw-hierarchy
title: Draw the taxonomic hierarchy
svg: ref: notes#hierarchy
time: 4
```

```ng-mnemonic
id: king-philip-11
title: Kingdom to species
trick: **K**ing **P**hilip **C**ame **O**ver **F**or **G**ood **S**oup
meaning: **K**ingdom, **P**hylum, **C**lass, **O**rder, **F**amily, **G**enus, **S**pecies.
prompt: Write the seven categories in descending order.
```

:::tip Category or taxon?
The **category** is the empty shelf: *family*. The **taxon** is the real group on it: *Felidae*.
:::

```ng-fill
id: category-taxon
title: Quick check: category or taxon?
cols: Word | It is a
row: order | [[category]]
row: Primata | [[taxon]]
row: genus | [[category]]
row: Mammalia | [[taxon]]
```

**In one breath:** Kingdom, phylum (division), class, order, family, genus, species: seven ranks, each box inside the one above.

## Species: the smallest box

Taxonomists treat a group of individuals with **fundamental similarities** as a species. You should be able to tell one species from its closest relatives by **distinct differences in form**.

In *Mangifera indica*, *Solanum tuberosum* (potato) and *Panthera leo* (lion), the epithets are *indica*, *tuberosum* and *leo*. A genus may hold one species or many. *Panthera* also has *tigris*. *Solanum* also has *nigrum* (black nightshade) and *melongena* (brinjal). You are *Homo sapiens*.

```ng-fill
id: species-parts
title: Quick check
cols: Organism | Genus | Epithet
row: potato | [[Solanum]] | [[tuberosum]]
row: tiger | [[Panthera]] | [[tigris]]
row: human | [[Homo]] | [[sapiens]]
```

**In one breath:** A species is a group of individuals with fundamental similarities, told apart from its relatives by clear differences in form.

## When looks are not enough

A Pomeranian and an Alsatian look very different, yet they are one species. A horse and a donkey look alike, yet they are two. So biologists added a test: members of a species can **breed with one another and produce fertile young**.

A mare and a male donkey can have a foal, the mule. Its cells show why it cannot have young of its own.

<figure class="fig" id="mule-count">
<svg viewBox="0 0 360 122" role="img" aria-label="Horse 64 chromosomes and donkey 62 give a mule with 63" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="6" y="10" width="90" height="46" rx="7" class="uf" fill-opacity="0.18" stroke-width="1.2"/><rect x="6" y="66" width="90" height="46" rx="7" class="uf" fill-opacity="0.18" stroke-width="1.2"/><rect x="140" y="10" width="78" height="46" rx="7" fill="currentColor" fill-opacity="0.06" stroke-width="1.2"/><rect x="140" y="66" width="78" height="46" rx="7" fill="currentColor" fill-opacity="0.06" stroke-width="1.2"/><rect x="262" y="30" width="92" height="62" rx="7" class="uf" fill-opacity="0.38" stroke-width="1.2"/><path d="M100,33L134,33M127.9,29.6L134,33L127.9,36.4" stroke-width="1.3"/><path d="M100,89L134,89M127.9,85.6L134,89L127.9,92.4" stroke-width="1.3"/><path d="M222,36L256,52M251.9,46.3L256,52L249.0,52.4" stroke-width="1.3"/><path d="M222,86L256,70M249.0,69.6L256,70L251.9,75.7" stroke-width="1.3"/><g fill="currentColor" stroke="none" font-size="11"><text x="51" y="30" text-anchor="middle" font-weight="bold">horse</text><text x="51" y="46" text-anchor="middle">64</text><text x="51" y="86" text-anchor="middle" font-weight="bold">donkey</text><text x="51" y="102" text-anchor="middle">62</text><text x="179" y="30" text-anchor="middle" font-weight="bold">egg</text><text x="179" y="46" text-anchor="middle">32</text><text x="179" y="86" text-anchor="middle" font-weight="bold">sperm</text><text x="179" y="102" text-anchor="middle">31</text><text x="308" y="52" text-anchor="middle" font-weight="bold">mule</text><text x="308" y="68" text-anchor="middle">63: one has</text><text x="308" y="82" text-anchor="middle">no partner</text></g>
</svg>
<figcaption>An odd number cannot form pairs, so normal eggs and sperm fail.</figcaption>
</figure>

```ng-numerical
id: hybrid-count
title: Count a hybrid's chromosomes
question: Two species have {{a}} and {{b}} chromosomes in their body cells. How many has their hybrid?
var: a | 44 | 64 | 2
var: b | 46 | 62 | 2
answer: a/2+b/2
unit: chromosomes
dp: 0
tol: 1
step: Egg and sperm carry half each: ${{a/2}}$ and ${{b/2}}$
step: Hybrid $={{a/2}}+{{b/2}}=$ **{{a/2+b/2}}**
```

The test has limits. Many **higher plants** cross with their relatives and give fertile young. **Bacteria** do not breed in pairs at all; they simply divide. So their species are judged by form, chemistry and genes.

```ng-video
id: video-species
title: Species
youtube: https://www.youtube.com/watch?v=Tmt4zrDK3dA
channel: Khan Academy
note: Pause before the answer on ligers and write whether lion and tiger are one species, with a reason.
```

```ng-explain
id: dog-breeds
prompt: Why are all dog breeds one species, although a wolf-sized dog and a lap dog look so different?
lines: 2
answer: They can interbreed and their young are fertile. Breeders chose for looks, so form changed without making a new species.
```

**In one breath:** Members of a species interbreed and give fertile young; the test works well for most animals, less for plants, and not for bacteria.

## Genus: close relatives together

A **genus** is a group of related species with more characters in common than species of other genera have. Potato and brinjal are two species of *Solanum*. Lion, leopard and tiger are species of *Panthera*. The cat belongs to another genus, *Felis*.

```ng-figure
id: cat-dog-boxes
title: Cats, dogs and their boxes
svg:
<svg viewBox="0 0 360 196" role="img" aria-label="Order Carnivora holds two families. Felidae holds the genus Panthera with lion, tiger and leopard, and the genus Felis with the cat. Canidae holds the genus Canis with the dog" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="4" y="4" width="352" height="188" rx="10" fill="currentColor" fill-opacity="0.04" stroke-width="1.2"/><rect x="12" y="30" width="248" height="154" rx="9" class="uf" fill-opacity="0.1" stroke-width="1.2"/><rect x="268" y="30" width="80" height="154" rx="9" class="uf" fill-opacity="0.1" stroke-width="1.2"/><rect x="20" y="58" width="158" height="118" rx="8" fill="#E0B400" fill-opacity="0.3" stroke-width="1.2"/><rect x="184" y="58" width="70" height="118" rx="8" class="uf" fill-opacity="0.2" stroke-width="1.2"/><rect x="274" y="58" width="68" height="118" rx="8" class="uf" fill-opacity="0.2" stroke-width="1.2"/><g transform="translate(48 112) scale(0.85)"><path d="M16.5,-1.0L19.3,4.2L14.3,7.2L14.1,13.1L8.3,13.3L5.2,18.3L0.0,15.5L-5.2,18.3L-8.2,13.3L-14.1,13.1L-14.3,7.2L-19.3,4.2L-16.5,-1.0L-19.3,-6.2L-14.3,-9.2L-14.1,-15.1L-8.3,-15.3L-5.2,-20.3L-0.0,-17.5L5.2,-20.3L8.3,-15.3L14.1,-15.1L14.3,-9.3L19.3,-6.2Z" fill="currentColor" fill-opacity="0.22"/><path d="M-12,-6L-11,-11L-4,-12Q0,-13 4,-12L11,-11L12,-6Q15,10 0,13Q-15,10 -12,-6Z" class="uf" fill-opacity="0.28"/><circle cx="-5" cy="-3" r="1.4" fill="currentColor"/><circle cx="5" cy="-3" r="1.4" fill="currentColor"/><path d="M-2.5,3H2.5L0,5.5Z" fill="currentColor"/><path d="M0,5.5V8M-6,5L-15,4M-6,7L-14,9M6,5L15,4M6,7L14,9" stroke-width="0.9"/></g><g fill="currentColor" stroke="none" font-size="11"><text x="48" y="139" text-anchor="middle">lion</text></g><g transform="translate(99 112) scale(0.95)"><path d="M-12,-6L-12,-17L-4,-12Q0,-13 4,-12L12,-17L12,-6Q15,10 0,13Q-15,10 -12,-6Z" class="uf" fill-opacity="0.28"/><path d="M0,-12V-7M-4,-11V-8M4,-11V-8M-13,-1H-9M13,-1H9M-12,3H-9M12,3H9" stroke-width="1.8"/><circle cx="-5" cy="-3" r="1.4" fill="currentColor"/><circle cx="5" cy="-3" r="1.4" fill="currentColor"/><path d="M-2.5,3H2.5L0,5.5Z" fill="currentColor"/><path d="M0,5.5V8M-6,5L-15,4M-6,7L-14,9M6,5L15,4M6,7L14,9" stroke-width="0.9"/></g><g fill="currentColor" stroke="none" font-size="11"><text x="99" y="139" text-anchor="middle">tiger</text></g><g transform="translate(150 112) scale(0.95)"><path d="M-12,-6L-12,-17L-4,-12Q0,-13 4,-12L12,-17L12,-6Q15,10 0,13Q-15,10 -12,-6Z" class="uf" fill-opacity="0.28"/><circle cx="-7" cy="-9" r="1.3" stroke-width="1"/><circle cx="0" cy="-9" r="1.3" stroke-width="1"/><circle cx="7" cy="-9" r="1.3" stroke-width="1"/><circle cx="-10" cy="2" r="1.3" stroke-width="1"/><circle cx="10" cy="2" r="1.3" stroke-width="1"/><circle cx="-4" cy="9.5" r="1.3" stroke-width="1"/><circle cx="4" cy="9.5" r="1.3" stroke-width="1"/><circle cx="-5" cy="-3" r="1.4" fill="currentColor"/><circle cx="5" cy="-3" r="1.4" fill="currentColor"/><path d="M-2.5,3H2.5L0,5.5Z" fill="currentColor"/><path d="M0,5.5V8M-6,5L-15,4M-6,7L-14,9M6,5L15,4M6,7L14,9" stroke-width="0.9"/></g><g fill="currentColor" stroke="none" font-size="11"><text x="150" y="139" text-anchor="middle">leopard</text></g><g transform="translate(219 112) scale(0.8)"><path d="M-12,-6L-12,-17L-4,-12Q0,-13 4,-12L12,-17L12,-6Q15,10 0,13Q-15,10 -12,-6Z" class="uf" fill-opacity="0.28"/><circle cx="-5" cy="-3" r="1.4" fill="currentColor"/><circle cx="5" cy="-3" r="1.4" fill="currentColor"/><path d="M-2.5,3H2.5L0,5.5Z" fill="currentColor"/><path d="M0,5.5V8M-6,5L-15,4M-6,7L-14,9M6,5L15,4M6,7L14,9" stroke-width="0.9"/></g><g fill="currentColor" stroke="none" font-size="11"><text x="219" y="139" text-anchor="middle">cat</text></g><g transform="translate(308 112) scale(0.95)"><path d="M-12,-4Q-12,-14 0,-14Q12,-14 12,-4Q12,12 0,14Q-12,12 -12,-4Z" fill="currentColor" fill-opacity="0.1"/><path d="M-10,-11Q-20,-10 -18,6Q-13,8 -12,-2M10,-11Q20,-10 18,6Q13,8 12,-2" fill="currentColor" fill-opacity="0.3"/><circle cx="-5" cy="-3" r="1.4" fill="currentColor"/><circle cx="5" cy="-3" r="1.4" fill="currentColor"/><path d="M-3,4H3L0,7ZM0,7V10"  fill="currentColor"/></g><g fill="currentColor" stroke="none" font-size="11"><text x="308" y="139" text-anchor="middle">dog</text></g><g fill="currentColor" stroke="none" font-size="11"><text x="14" y="21" font-weight="bold">order Carnivora</text><text x="20" y="49" font-weight="bold">family Felidae</text><text x="308" y="49" text-anchor="middle" font-weight="bold">Canidae</text><text x="28" y="77" font-weight="bold">genus Panthera</text><text x="219" y="77" text-anchor="middle" font-weight="bold">Felis</text><text x="308" y="77" text-anchor="middle" font-weight="bold">Canis</text><text x="48" y="156" text-anchor="middle" font-style="italic">P. leo</text><text x="99" y="156" text-anchor="middle" font-style="italic">P. tigris</text><text x="150" y="156" text-anchor="middle" font-style="italic">P. pardus</text></g>
</svg>
caption: Lion and cat meet at the family. Lion and dog meet one box further out.
part: 164, 71 | Genus Panthera | Lion, tiger and leopard: three epithets, one genus.
part: 238, 44 | Family Felidae | Holds two genera here, Panthera and Felis.
part: 338, 17 | Order Carnivora | The first box that holds both a cat and a dog.
```

```ng-draw
id: draw-cat-dog
title: Draw the boxes for lion, cat and dog
svg: ref: notes#cat-dog-boxes
time: 4
```

```ng-fill
id: genus-check
title: Quick check: same genus?
cols: Pair | Same genus?
row: *P. leo*, *P. pardus* | [[yes]]
row: tiger, cat | [[no]]
row: potato, brinjal | [[yes]]
```

**In one breath:** A genus is an aggregate of closely related species, such as *Panthera* with lion, leopard and tiger.

## Family: related genera

A **family** holds related genera, with fewer similarities than a genus or a species has. In plants it is recognised from **both vegetative and reproductive features**.

- **Solanaceae:** *Solanum*, *Petunia* and *Datura*.
- **Felidae:** *Panthera* and *Felis*.
- **Canidae:** the dog's family, kept apart from the cat's.

Plant families usually end in **-aceae**, animal families in **-idae**. That ending tells you the rank at a glance.

```ng-fill
id: family-ending
title: Quick check: plant or animal family?
cols: Family | Of
row: Hominidae | [[animals]]
row: Poaceae | [[plants]]
row: Muscidae | [[animals]]
row: Anacardiaceae | [[plants]]
```

**In one breath:** A family groups related genera; plant families end in -aceae and animal families in -idae.

## Order: families that share a little

From here up, groups rest on **aggregates of characters**, not on one close likeness. An **order** is an assemblage of families that share a few characters. Felidae and Canidae are both in **Carnivora**. Convolvulaceae and Solanaceae are both in **Polymoniales**, mainly because of their **floral characters**.

<aside class="side-note"><b>Side note:</b> Newer books call that plant order Solanales. The two families are still together in it. Write Polymoniales in the exam.</aside>

```ng-fill
id: order-check
title: Quick check: order of the family
cols: Family | Order
row: Felidae, Canidae | [[Carnivora]]
row: Solanaceae | [[Polymoniales]]
row: Hominidae | [[Primata]]
```

**In one breath:** An order gathers families that share a few characters: Felidae and Canidae make up part of Carnivora.

## Class: related orders

A **class** holds related orders. **Primata** (monkey, gorilla, gibbon) and **Carnivora** (tiger, cat, dog) are both in class **Mammalia**, with other orders too. This is where you and a tiger meet for the first time.

```ng-figure
id: human-tiger
title: Two ladders that meet
svg:
<svg viewBox="0 0 360 232" role="img" aria-label="Human and tiger ladders side by side: they share kingdom, phylum and class Mammalia, then part at the order" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="82" y="6" width="268" height="23" rx="5" class="uf" fill-opacity="0.12" stroke-width="1.2"/><g fill="currentColor" stroke="none" font-size="11"><text x="216" y="21" text-anchor="middle">Animalia</text></g><rect x="82" y="35" width="268" height="23" rx="5" class="uf" fill-opacity="0.12" stroke-width="1.2"/><g fill="currentColor" stroke="none" font-size="11"><text x="216" y="50" text-anchor="middle">Chordata</text></g><rect x="82" y="64" width="268" height="23" rx="5" fill="#E0B400" fill-opacity="0.6" stroke-width="1.2"/><g fill="currentColor" stroke="none" font-size="11"><text x="216" y="79" text-anchor="middle" font-weight="bold">Mammalia</text></g><rect x="82" y="93" width="130" height="23" rx="5" class="uf" fill-opacity="0.22" stroke-width="1.2"/><rect x="220" y="93" width="130" height="23" rx="5" fill="currentColor" fill-opacity="0.08" stroke-width="1.2"/><g fill="currentColor" stroke="none" font-size="11"><text x="147" y="108" text-anchor="middle">Primata</text><text x="285" y="108" text-anchor="middle">Carnivora</text></g><rect x="82" y="122" width="130" height="23" rx="5" class="uf" fill-opacity="0.22" stroke-width="1.2"/><rect x="220" y="122" width="130" height="23" rx="5" fill="currentColor" fill-opacity="0.08" stroke-width="1.2"/><g fill="currentColor" stroke="none" font-size="11"><text x="147" y="137" text-anchor="middle">Hominidae</text><text x="285" y="137" text-anchor="middle">Felidae</text></g><rect x="82" y="151" width="130" height="23" rx="5" class="uf" fill-opacity="0.22" stroke-width="1.2"/><rect x="220" y="151" width="130" height="23" rx="5" fill="currentColor" fill-opacity="0.08" stroke-width="1.2"/><g fill="currentColor" stroke="none" font-size="11"><text x="147" y="166" text-anchor="middle" font-style="italic">Homo</text><text x="285" y="166" text-anchor="middle" font-style="italic">Panthera</text></g><rect x="82" y="180" width="130" height="23" rx="5" class="uf" fill-opacity="0.22" stroke-width="1.2"/><rect x="220" y="180" width="130" height="23" rx="5" fill="currentColor" fill-opacity="0.08" stroke-width="1.2"/><g fill="currentColor" stroke="none" font-size="11"><text x="147" y="195" text-anchor="middle" font-style="italic">Homo sapiens</text><text x="285" y="195" text-anchor="middle" font-style="italic">Panthera tigris</text></g><g fill="currentColor" stroke="none" font-size="11"><text x="74" y="21" text-anchor="end" font-weight="bold">Kingdom</text><text x="74" y="50" text-anchor="end" font-weight="bold">Phylum</text><text x="74" y="79" text-anchor="end" font-weight="bold">Class</text><text x="74" y="108" text-anchor="end" font-weight="bold">Order</text><text x="74" y="137" text-anchor="end" font-weight="bold">Family</text><text x="74" y="166" text-anchor="end" font-weight="bold">Genus</text><text x="74" y="195" text-anchor="end" font-weight="bold">Species</text></g><g fill="currentColor" stroke="none" font-size="11"><text x="147" y="225" text-anchor="middle" font-weight="bold">human</text><text x="285" y="225" text-anchor="middle" font-weight="bold">tiger</text></g>
</svg>
caption: Climb both ladders from the bottom. The first shared rung is gold.
part: 332, 75 | They meet here | Class Mammalia: hair, and milk for the young.
part: 94, 105 | They part here | Primata for us, Carnivora for the tiger.
```

```ng-explain
id: meet-explain
prompt: Human and tiger share the class Mammalia. Must they also share the phylum? Must they share the order?
lines: 2
answer: Phylum, yes: a class lies wholly inside one phylum. Order, no: Mammalia holds many orders, and these two are in different ones.
```

**In one breath:** A class groups related orders; human (Primata) and tiger (Carnivora) first meet in class Mammalia.

## Phylum, or division in plants

Fishes, amphibians, reptiles, birds and mammals look like five different worlds. They share a **[[notochord]]** and a **dorsal hollow neural system**, so they stand in one **[[phylum]]**, **Chordata**. In plants, classes with a few similar characters go into a **division**.

Your own notochord is not lost. It formed before you were born and guided the building of your backbone; its remains are the soft centres of the discs between your vertebrae.

```ng-fill
id: phylum-check
title: Quick check
cols: Organism | Phylum or division
row: frog | [[Chordata]]
row: housefly | [[Arthropoda]]
row: mango | [[Angiospermae]]
```

**In one breath:** Related classes form a phylum, called a division in plants; fishes to mammals are all Chordata.

## Kingdom: the largest of the seven

All animals of every phylum belong to **Kingdom Animalia**. All plants of every division belong to **Kingdom Plantae**. A housefly and you first meet here, six ranks up from species.

These seven are the broad categories. Taxonomists also add **sub-categories** (sub-class, sub-family and others) where a group needs finer placing.

```ng-fill
id: kingdom-check
title: Quick check: where do they first meet?
cols: Pair | Rank
row: human and housefly | [[kingdom]]
row: human and frog | [[phylum]]
row: mango and wheat | [[division]]
```

**In one breath:** The kingdom is the highest of the seven categories: Animalia for all animals, Plantae for all plants.

## Above the kingdom: three domains

Climb your ladder and the mango's to the top. You never meet. Animalia and Plantae are different boxes. So where do they meet?

One rank higher, in the **domain**. The syllabus names it, though this chapter of the book does not. In 1977 Carl Woese and George Fox compared a molecule that every cell has, the RNA of its [[ribosomes|ribosome]]. The microbes without a true nucleus fell into **two** groups as different from each other as either is from us. That gives **three domains**.

```ng-figure
id: three-domains
title: Three domains of life
svg:
<svg viewBox="0 0 360 196" role="img" aria-label="Three domains: Bacteria branches off first; Archaea and Eukarya share a later meeting point" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M180,190V170M180,170Q70,160 62,92M180,170Q206,160 226,132M226,132Q184,118 180,92M226,132Q292,122 298,92" class="u" stroke-width="3"/><circle cx="226" cy="132" r="7" fill="#E0B400"/><circle cx="180" cy="170" r="5" fill="currentColor"/><rect x="6" y="8" width="112" height="82" rx="7" class="uf" fill-opacity="0.12" stroke-width="1.2"/><rect x="126" y="8" width="108" height="82" rx="7" class="uf" fill-opacity="0.12" stroke-width="1.2"/><rect x="242" y="8" width="112" height="82" rx="7" class="uf" fill-opacity="0.26" stroke-width="1.2"/><g fill="currentColor" stroke="none" font-size="11"><text x="62" y="25" text-anchor="middle" font-weight="bold">Bacteria</text><text x="62" y="42" text-anchor="middle">no true nucleus</text><text x="62" y="58" text-anchor="middle">gut bacteria,</text><text x="62" y="72" text-anchor="middle">curd makers</text><text x="180" y="25" text-anchor="middle" font-weight="bold">Archaea</text><text x="180" y="42" text-anchor="middle">no true nucleus</text><text x="180" y="58" text-anchor="middle">methane makers,</text><text x="180" y="72" text-anchor="middle">hot springs</text><text x="298" y="25" text-anchor="middle" font-weight="bold">Eukarya</text><text x="298" y="42" text-anchor="middle">true nucleus</text><text x="298" y="58" text-anchor="middle">protists, fungi,</text><text x="298" y="72" text-anchor="middle">plants, animals</text><text x="248" y="155">later meeting point</text></g>
</svg>
caption: The gold point is where Archaea and Eukarya meet. Bacteria branched off earlier.
part: 226, 132 | Later meeting point | Archaea are nearer to us than to bacteria.
part: 180, 170 | First fork | Bacteria on one side, the other two on the other.
```

- **Bacteria:** [[prokaryotes|prokaryote]]; the gut bacterium *Escherichia coli*, the curd maker *Lactobacillus*.
- **[[Archaea]]:** also prokaryotes; many live in salty, hot or airless places. Some make methane in the stomach of cattle.
- **Eukarya:** every [[eukaryote]]: Protista, Fungi, Plantae and Animalia.

```ng-draw
id: draw-domains
title: Draw the three domains as a tree
svg: ref: notes#three-domains
time: 4
```

```ng-video
id: video-tree
title: Taxonomy and the Tree of Life
youtube: https://www.youtube.com/watch?v=oHvLlS_Sc54
channel: Khan Academy
note: As the video climbs from human to domain, write each rank on paper before it is said.
```

```ng-fill
id: domain-check
title: Quick check: which domain?
cols: Organism | Domain
row: yeast | [[Eukarya]]
row: curd bacteria | [[Bacteria]]
row: methane maker | [[Archaea]]
row: wheat | [[Eukarya]]
```

**In one breath:** The three domains are Bacteria, Archaea and Eukarya; human and mango meet only here, in Eukarya.

## Each step up: more members, less in common

As we go from species to kingdom, **the number of common characteristics decreases**. Lower taxa share more. Higher up, it gets harder to see how one taxon is related to another at the same level, so classification becomes more complex.

The number of members does the opposite. Follow the tiger:

<figure class="fig" id="tiger-stairs">
<svg viewBox="0 0 360 206" role="img" aria-label="Number of species in each group the tiger belongs to: 1, 5, 41, about 300, 6,500, 70,000 and 15 lakh" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="112" y="174" width="6.0" height="20" rx="4" class="uf" fill-opacity="0.35" stroke-width="1.2"/><g fill="currentColor" stroke="none" font-size="11"><text x="106" y="188" text-anchor="end"><tspan font-weight="bold">Species</tspan> tiger</text><text x="124.0" y="188">1</text></g><rect x="112" y="146" width="27.7" height="20" rx="4" class="uf" fill-opacity="0.35" stroke-width="1.2"/><g fill="currentColor" stroke="none" font-size="11"><text x="106" y="160" text-anchor="end"><tspan font-weight="bold">Genus</tspan> Panthera</text><text x="145.7" y="160">5</text></g><rect x="112" y="118" width="56.0" height="20" rx="4" class="uf" fill-opacity="0.35" stroke-width="1.2"/><g fill="currentColor" stroke="none" font-size="11"><text x="106" y="132" text-anchor="end"><tspan font-weight="bold">Family</tspan> Felidae</text><text x="174.0" y="132">41</text></g><rect x="112" y="90" width="82.8" height="20" rx="4" class="uf" fill-opacity="0.35" stroke-width="1.2"/><g fill="currentColor" stroke="none" font-size="11"><text x="106" y="104" text-anchor="end"><tspan font-weight="bold">Order</tspan> Carnivora</text><text x="200.8" y="104">300</text></g><rect x="112" y="62" width="124.2" height="20" rx="4" class="uf" fill-opacity="0.35" stroke-width="1.2"/><g fill="currentColor" stroke="none" font-size="11"><text x="106" y="76" text-anchor="end"><tspan font-weight="bold">Class</tspan> Mammalia</text><text x="242.2" y="76">6,500</text></g><rect x="112" y="34" width="156.2" height="20" rx="4" class="uf" fill-opacity="0.35" stroke-width="1.2"/><g fill="currentColor" stroke="none" font-size="11"><text x="106" y="48" text-anchor="end"><tspan font-weight="bold">Phylum</tspan> Chordata</text><text x="274.2" y="48">70,000</text></g><rect x="112" y="6" width="197.5" height="20" rx="4" class="uf" fill-opacity="0.35" stroke-width="1.2"/><g fill="currentColor" stroke="none" font-size="11"><text x="106" y="20" text-anchor="end"><tspan font-weight="bold">Kingdom</tspan> Animalia</text><text x="315.5" y="20">15 lakh</text></g>
</svg>
<figcaption>Species in each box, rounded from today's lists. Every bar is a step on a scale of tens.</figcaption>
</figure>

```ng-graph
id: climb-graph
title: How fast does the box grow?
x: steps up from species | 0 | 6
y: log of the number of species | 0 | 8
curve: k times at every step | x*log(k)
curve: all animals (15 lakh) | 6.176
slider: k | $k$, growth per step | 2 | 20 | 0.5 | 4
preset: The tiger's average | k=10.5
note: Slide until the line reaches the flat one at step 6. The boxes grow about **ten times** at every step, on average.
```

```ng-explain
id: up-down
prompt: Which tells you more about an unknown animal: that it is in Felidae, or that it is in Chordata? Why?
lines: 2
```

**In one breath:** Going up from species to kingdom, members increase and shared characters decrease.

## Four living things on the ladder

Your book's Table 1.1 places four common organisms. Learn it by covering and tapping, one organism at a time.

```ng-fill
id: table-animals
title: Two animals
cols: Rank | Man | Housefly
row: Species | [[Homo sapiens]] | [[Musca domestica]]
row: Genus | [[Homo]] | [[Musca]]
row: Family | [[Hominidae]] | [[Muscidae]]
row: Order | [[Primata]] | [[Diptera]]
row: Class | [[Mammalia]] | [[Insecta]]
row: Phylum | [[Chordata]] | [[Arthropoda]]
```

```ng-fill
id: table-plants
title: Two plants
cols: Rank | Mango | Wheat
row: Species | [[Mangifera indica]] | [[Triticum aestivum]]
row: Genus | [[Mangifera]] | [[Triticum]]
row: Family | [[Anacardi­aceae]] | [[Poaceae]]
row: Order | [[Sapindales]] | [[Poales]]
row: Class | [[Dicotyle­donae]] | [[Monocotyle­donae]]
row: Division | [[Angiosper­mae]] | [[Angiosper­mae]]
```

**In one breath:** Man: Hominidae, Primata, Mammalia. Housefly: Muscidae, Diptera, Insecta. Mango: Anacardiaceae, Sapindales. Wheat: Poaceae, Poales.

## Why the groups keep changing

Bats were once placed with birds and whales with fishes. Bats fly and whales swim. But both have hair and feed their young on milk, so both are mammals. Grouping by **where an animal lives or what it does** had to give way to grouping by **structure**.

Classification changes for three reasons: **new organisms** are found; **new tools** (microscopes, then the study of cells, then of [[genes|gene]]) show characters nobody could see; and we want groups that follow **[[evolution]]**.

```ng-video
id: video-filing-system
title: Taxonomy: Life's Filing System - Crash Course Biology #19
youtube: https://www.youtube.com/watch?v=F38BmgPcZ_I
channel: CrashCourse
audience: admin
note: Goes beyond this chapter into the animal kingdom. On paper, list what changed when genes were compared.
```

```ng-explain
id: whale-case
prompt: Write two characters that move the whale out of the fishes and into Mammalia.
lines: 2
answer: Any two: it feeds its young on milk, breathes with lungs, has some hair, is warm-blooded.
```

**In one breath:** Classification systems change as new organisms, new characters and evolutionary relationships come to light.

## The tags, read again

Lift the cloths and climb.

```ng-figure
id: tags-solved
title: Seven tags, four plants
svg:
<svg viewBox="0 0 360 236" role="img" aria-label="Nested boxes: class Dicotyledonae holds the family Solanaceae and black pepper; Solanaceae holds the genus Solanum and Shimla mirch; Solanum holds potato and the brinjal species with its four names" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="4" y="4" width="352" height="228" rx="10" fill="currentColor" fill-opacity="0.04" stroke-width="1.2"/><rect x="14" y="30" width="254" height="194" rx="9" class="uf" fill-opacity="0.1" stroke-width="1.2"/><rect x="24" y="56" width="166" height="160" rx="8" class="uf" fill-opacity="0.18" stroke-width="1.2"/><rect x="34" y="82" width="146" height="74" rx="7" fill="#E0B400" fill-opacity="0.4" stroke-width="1.2"/><g transform="translate(58 124) scale(0.85)"><path d="M-14,8Q-16,-8 -2,-10Q12,-16 16,-6Q20,14 2,18Q-10,20 -14,8Z" class="uf" fill-opacity="0.45"/><path d="M14,-9Q8,-12 4,-9L8,-3L13,-4L17,0L18,-6Q22,-12 26,-13" /></g><g transform="translate(60 184) scale(0.8)"><path d="M-18,2Q-20,-12 -4,-12Q14,-16 19,-3Q20,13 3,13Q-14,15 -18,2Z" fill="currentColor" fill-opacity="0.14"/><path d="M-8,-4h3M4,-6h3M9,4h3M-5,6h3" stroke-width="1.6"/></g><g transform="translate(230 120) scale(0.95)"><path d="M-13,-8Q-19,-2 -14,12Q-9,20 -5,15Q0,21 5,15Q11,20 14,12Q19,-2 13,-8Q7,-13 0,-8Q-7,-13 -13,-8Z" class="uf" fill-opacity="0.25"/><path d="M0,-8Q-1,-15 5,-18M-5,-7Q-8,4 -5,15M5,-7Q8,4 5,15"/></g><g transform="translate(312 122) scale(0.95)"><circle cx="-12" cy="6" r="4.6" fill="currentColor" fill-opacity="0.65" stroke-width="1"/><circle cx="-2" cy="8" r="4.6" fill="currentColor" fill-opacity="0.65" stroke-width="1"/><circle cx="8" cy="6" r="4.6" fill="currentColor" fill-opacity="0.65" stroke-width="1"/><circle cx="-7" cy="-2" r="4.6" fill="currentColor" fill-opacity="0.65" stroke-width="1"/><circle cx="3" cy="-2" r="4.6" fill="currentColor" fill-opacity="0.65" stroke-width="1"/><circle cx="14" cy="-1" r="4.6" fill="currentColor" fill-opacity="0.65" stroke-width="1"/><circle cx="-1" cy="-11" r="4.6" fill="currentColor" fill-opacity="0.65" stroke-width="1"/></g><g fill="currentColor" stroke="none" font-size="11"><text x="14" y="21" font-weight="bold">class Dicotyledonae</text><text x="24" y="47" font-weight="bold">family Solanaceae</text><text x="34" y="73" font-weight="bold">genus Solanum</text><text x="42" y="97" font-weight="bold" font-style="italic">Solanum melongena</text><text x="84" y="114">brinjal, baingan,</text><text x="84" y="127">aubergine,</text><text x="84" y="140">eggplant</text><text x="84" y="180" font-weight="bold">potato</text><text x="84" y="194" font-style="italic">S. tuberosum</text><text x="230" y="156" text-anchor="middle" font-weight="bold">Shimla</text><text x="230" y="169" text-anchor="middle" font-weight="bold">mirch</text><text x="312" y="156" text-anchor="middle" font-weight="bold">kali mirch</text><text x="312" y="169" text-anchor="middle" font-style="italic">Piper nigrum</text></g>
</svg>
caption: The gold box is one species with four names.
part: 168, 144 | One species | Tags 1 to 4 meet at the lowest rank. They are the same plant.
part: 176, 66 | Genus Solanum | Potato joins brinjal here.
part: 250, 44 | Family Solanaceae | Shimla mirch (Capsicum annuum) joins one rank higher.
part: 338, 21 | Class Dicotyledonae | Kali mirch joins only here.
```

**Four plants, not seven.** The closest different kinds are **potato and brinjal**, one genus. The two *mirch* are far apart: one is a fruit of the potato's family, the other a dried berry from a vine of another family, Piperaceae. The hot green chilli, though, is the very same species as Shimla mirch, bred for a different taste.

The name on the tag did not tell you this. The boxes did.

```ng-explain
id: tags-final
prompt: Take out your first guesses. Write the right answers, and the rank at which each pair of tags meets: 1 and 4, 1 and 5, 5 and 6, 6 and 7.
lines: 4
answer: Four kinds. 1 and 4: species. 1 and 5: genus. 5 and 6: family. 6 and 7: class (Dicotyledonae).
```

**In one breath:** Seven tags are four species; brinjal and potato meet at the genus, Shimla mirch at the family and kali mirch only at the class.

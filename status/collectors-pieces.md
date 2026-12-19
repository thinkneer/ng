# Collector's pieces — 100 pieces read in one sitting

_Admin decisions, 17 Dec 2026: no full-text books (the admin reads those on Kindle); the Library's new focus is **short pieces from every field given in full** as collector's items. Top 100 approved the same evening (+ The Rime of the Ancient Mariner, admin request 17 Dec, first in the queue) ("Fit well, plan and execute in 3 weeks"): all 100 by **7 Jan 2027**. **Re-paced 17 Dec (admin approved the leaner launch plan): 50 polished pieces by 10 Jan 2027** (the first 50 rows below, marked `next`); the rest are `after launch` and wait. List and reasons: Claude Doc "Top 50 collector's pieces: list and 3-week plan". Pilot: The Bet (live 17 Dec, PR #91)._

## The format (every piece)
- **Shelf** `en-pieces` (*Read in one sitting*) or `hi-pieces` (*एक बैठक में*) in `data/library.json`; the work also keeps any other shelf it had. If the work already exists (a writer run added it), upgrade that entry: never a second id.
- **`content/library/<id>/fulltext.md`**: the whole piece. It opens with **one ink plate**: `<figure class="ink">` + an inline SVG we draw (fine line drawing; outlines `currentColor`, hatching `class="u"` = the deck colour, **one** gold `#E0B400` accent; hatching as generated lines clipped to their shape with `clipPath`, all inside the viewBox; 4–10 KB) + `<figcaption>` (scene · "Ink drawing for this edition."). One strong plate, never several weak ones. Then `##` parts (short pieces: `## I`, `## II`, or one `##` per scene/section; a poem: one `##` and the verse rules of §4f).
- **`breaths.json`**: `{ "notes": [{ "after": "<## heading text>", "text": "≤ 60 words, our own words" }], "paper": "one question for paper, ≤ 400 chars, no single right answer" }`; set `companion.breaths: true`. Hindi pieces: notes and question in Hindi.
- **Work entry**: `kind`, `year`, `by` (add the author with a 60–150-word bio if missing) or `by_name`; `note` (one line); `intro` (2–3 short paragraphs: the moment it was written, why it matters, how to read it); `lines` (2–4, copied from our fulltext.md, checked with grep); `read_on` (Standard Ebooks / Wikisource / Gutenberg / Hindwi); `text: true`; `full_text` (title, author, author_died, translator, published, relation "The whole …", source, source_url, licence, reason, form, about 1–2 paragraphs).
- **Free text (old work)**: free in India AND the US (§4f): writer and translator died before 1966, published (that translation) before 1931 (1931 works free from 1 Jan 2027). Copy faithfully from Standard Ebooks / Wikisource / Gutenberg / hi.wikisource; keep the edition's spelling. If a translation can't be cleared, translate it ourselves from the original (say so in `full_text`) or move the piece to "own words".
- **Own words** (thought experiments, true stories, retold tales, explainers): 600–1 500 words written fresh, set like a story (a scene, the question, the turn, what it changed), every date and claim checked against two reliable sources (no invented quotes; a real quote only if sourced and short). `rights: "own"`, `full_text.licence: "own"`, `source`/`source_url` = the best reference used, `reason` = "Written for this edition in our own words." `by` = the thinker behind it when they are a Library author, else `by_name` (e.g. "Galileo Galilei").
- **Picture prompt**: when no public-domain period picture fits the plate, add the admin-only *Picture prompt* box right after the plate (CLAUDE.md §4c, *Card and figure art*); pilot The Three Hermits (19 Dec).
- **Pictures**: optional; one public-domain portrait or picture (§4f rules) may follow the plate. Writer portraits when a PD one exists.
- Read as a page or as cards: Aa → *Pages* gives the one-screen-at-a-time run.

## How a run works (scheduled, 3 a day: 06:10, 14:10, 22:10 Asia/Dubai)
1. Read CLAUDE.md §4f–4g and this file. Take the **first `next` piece** in the queue below: **one piece a run, polished** (quality over count). Never touch `after launch` rows unless the admin says so.
2. Build each piece as above. `node scripts/build-index.mjs` (0 warnings); screenshot `#/library/read/<id>` at 390 px light + dark (`node scripts/serve.mjs 4173 --test`, `http://localhost:4173/ng/?autologin#/…`) and look at the plate; `node tests/smoke.mjs` if app code changed (it shouldn't).
3. One PR per run (`library: pieces <a>, <b>`), update from main, merge yourself when build + smoke are green (§6 step 6). Mark them **done <date>** here with anything left.
4. A piece that is blocked (text not clearable, source unreachable) → mark `blocked: why`, take the next one; never ship a doubtful text.
5. Finish the run with a 3-line summary. If the queue is empty, recheck every `read_on` link and famous line of the 100, then stop.

## Queue (mixed fields; one piece a run, 50 by 10 Jan)
| # | Piece | Field | Text | Status |
|---|---|---|---|---|
| 1 | The Bet (Chekhov, Garnett) | story | full | **done 17 Dec** |
| 101 | The Rime of the Ancient Mariner (Coleridge, 1798; text of 1834) | poem | full, all seven parts, with the 1817 margin glosses as side notes; plate = our ink drawing; 3–5 of Doré's 1876 engravings (PD, Commons) as pictures inside the parts, kept as images (shaded engravings go muddy when traced). Admin request 17 Dec | **done 18 Dec** (1834 text + 59 margin notes from E. H. Coleridge 1912, Gutenberg #29090; 1 of 4 chosen Doré plates in (Part II); Commons rate-limited the rest on 18 Dec. To add: Commons `Rime_of_the_Ancient_Mariner-Albatross-Dore.jpg` after the stanza "It ate the food" (Part I), `Dore-I_Watched_the_Water-Snakes.jpg` after "They coiled and swam" (Part IV), `Dore-So_lonely.jpg` after "Scarce seeméd there to be" (Part VII), each listed in full_text.images) |
| 11 | उसने कहा था (गुलेरी, 1915) | Hindi story | full (hi.wikisource) | **done 18 Dec** (hi.wikisource has no copy; text of the first printing, *सरस्वती* vol. 16, June 1915, from its archive.org scan, proofread word by word against two later printings (NBT *उसने कहा था और अन्य कहानियां*, anthology *कहानी-प्रवेश*, both archive.org OCR) and checked at doubtful spots against Hindwi; 1915 wording kept, incl. the Punjabi song and "आँख! मीन गौट्ट" that some later school editions cut. New writer: गुलेरी (no PD portrait found yet). Note for a Site chat: `.rd--text .prose p { hyphens: auto }` splits Hindi words with a hyphen at line ends ("सु-निए") in the reader) |
| 102 | The Three Hermits (Tolstoy, 1886; Louise and Aylmer Maude, *Twenty-three Tales*, 1906) | story | full; admin request 18 Dec | **done 18 Dec** (Standard Ebooks text, translator checked on Wikisource; three parts I–III added by us at the sea / island / sea breaks; ink plate = the stern at night, hermits hand in hand on the moon path) |
| 40 | Galileo's falling stones | physics | own words | next |
| 5 | The Gift of the Magi (O. Henry) | story | full | next |
| 45 | Ship of Theseus | philosophy | own words | next |
| 48 | The Monty Hall puzzle | probability | own words | next |
| 52 | Spyridon Louis, 1896 | sport | own words | next |
| 59 | Newton's letter to Hooke, 1675 | science | full | next |
| 90 | Gandhi's letter to Lord Irwin, 1930 | civil movements | full | next |
| 2 | How Much Land Does a Man Need? (Tolstoy, Maude) | story | full | next |
| 15 | शतरंज के खिलाड़ी (प्रेमचंद) | Hindi story | full | next |
| 70 | Ada Lovelace, Note G (1843) | technology | full | next |
| 80 | Archimedes and the crown (Vitruvius, Morgan 1914) | maths | full | next |
| 25 | Gettysburg Address | speech | full | next |
| 41 | Newton's cannonball | physics | own words | next |
| 6 | The Tell-Tale Heart (Poe) | story | full | next |
| 53 | Dhyan Chand, Berlin 1936 | sport | own words | next |
| 60 | Jenner and James Phipps (1798) | science | full | next |
| 91 | Tagore returns his knighthood (1919) | civil movements | full | next |
| 12 | पंच परमेश्वर (प्रेमचंद) | Hindi story | full | next |
| 47 | Achilles and the tortoise | maths | own words | next |
| 24 | Vivekananda, Chicago addresses (1893) | speech | full | next |
| 71 | Orville Wright, How We Made the First Flight (1913) | technology | full | next |
| 7 | The Monkey's Paw (Jacobs) | story | full | next |
| 85 | Ramanujan's letter to Hardy (1913) | maths | full | next |
| 19 | Of Studies (Bacon) | essay | full | next |
| 65 | Eratosthenes measures the Earth | science | own words | next |
| 92 | Sojourner Truth, Ain't I a Woman? (1851) | civil movements | full (check which version) | next |
| 30 | If— (Kipling) | poem | full | next |
| 13 | नमक का दारोगा (प्रेमचंद) | Hindi story | full | next |
| 57 | Roger Bannister, 1954 | sport | own words | next |
| 42 | Maxwell's demon | physics | own words | next |
| 8 | The Open Window (Saki) | story | full | next |
| 61 | Mendel, Experiments on Plant Hybridization (Bateson tr.) | science | full (sections) | next |
| 26 | Gandhi, Statement at the Great Trial (1922) | speech | full | next |
| 72 | Morse, 1844 | technology | own words | next |
| 33 | कबीर: 20 दोहे | Hindi poem | full | next |
| 81 | Euclid IX.20, primes never end (Heath) | maths | full | next |
| 93 | Douglass, What to the Slave Is the Fourth of July? | civil movements | full | next |
| 9 | The Happy Prince (Wilde) | story | full | next |
| 54 | Jesse Owens and Luz Long, 1936 | sport | own words | next |
| 43 | Einstein's lift | physics | own words | next |
| 16 | आकाशदीप (प्रसाद) | Hindi story | full | next |
| 66 | Rutherford's gold foil | science | own words | next |
| 31 | Ulysses (Tennyson) | poem | full | next |
| 73 | Bell's first telephone call, 1876 | technology | own words | next |
| 82 | Pythagoras: Euclid I.47 and Bhaskara's "Behold!" | maths | own words + Heath | next |
| 94 | Seneca Falls Declaration (1848) | civil movements | full | next |
| 20 | Self-Reliance (Emerson) | essay | full | next |
| 14 | बड़े घर की बेटी (प्रेमचंद) | Hindi story | full | after launch |
| 46 | Plato's cave | philosophy | own words | after launch |
| 55 | Ranjitsinhji, Jubilee Book of Cricket (1897), one chapter | sport | full | after launch |
| 67 | The Raman effect, 28 Feb 1928 | science | own words | after launch |
| 10 | The Country of the Blind (Wells) | story | full | after launch |
| 74 | AC against DC | technology | own words | after launch |
| 34 | रहीम: 20 दोहे | Hindi poem | full | after launch |
| 83 | Aryabhatiya, Ganitapada (Clark 1930) | maths | full | after launch |
| 95 | Pankhurst, Freedom or Death (1913) | civil movements | full | after launch |
| 21 | On a Piece of Chalk (Huxley) | essay | full | after launch |
| 44 | Schrödinger's cat | physics | own words | after launch |
| 56 | Milkha Singh, Rome 1960 | sport | own words | after launch |
| 17 | विक्रम-बेताल: five riddles | Hindi tale | own words | after launch |
| 63 | J. C. Bose, The Voice of Life (1917) | science | full | after launch |
| 3 | Kabuliwala (Tagore, English 1916) | story | full (check translator) | after launch |
| 75 | Babbage's engines | technology | own words | after launch |
| 84 | Brahmagupta's rules for zero | maths | own words | after launch |
| 96 | Chief Joseph's surrender (1877) | civil movements | full | after launch |
| 22 | Faraday, Observations on Mental Education (1854) | essay | full | after launch |
| 35 | मीरा: पाँच पद | Hindi poem | full | after launch |
| 49 | The bridges of Königsberg | maths | own words | after launch |
| 58 | Why a cricket ball swings | sport | own words | after launch |
| 64 | Semmelweis and handwashing | science | own words | after launch |
| 4 | The Necklace (Maupassant) | story | full (check translation) | after launch |
| 76 | Turing's imitation game | technology | own words | after launch |
| 27 | भारतवर्ष की उन्नति कैसे हो सकती है (भारतेन्दु, 1884) | Hindi speech | full | after launch |
| 97 | Savitribai Phule's poem on education (1854) | civil movements | our translation | after launch |
| 23 | Dream Children (Lamb) | essay | full | after launch |
| 86 | Young Gauss adds 1 to 100 | maths | own words | after launch |
| 50 | The trolley problem | ethics | own words | after launch |
| 68 | Rosalind Franklin's Photo 51 | science | own words | after launch |
| 36 | सूरदास: पाँच पद | Hindi poem | full | after launch |
| 51 | Coubertin, Ode to Sport (1912) | sport | our translation | after launch |
| 77 | How GPS knows where you are | technology | own words | after launch |
| 98 | Bhagat Singh, Why I Am an Atheist (1931) | civil movements | full from 1 Jan 2027 | after launch |
| 28 | Keats, letter on negative capability (1817) | letter | full | after launch |
| 87 | Fibonacci's rabbits | maths | own words | after launch |
| 18 | पंचतंत्र: five tales | Hindi tale | own words | after launch |
| 69 | Galileo sees Jupiter's moons (1610) | science | full (check translator) or own words | after launch |
| 78 | Shannon's bit | technology | own words | after launch |
| 99 | Rosa Parks, 1955 | civil movements | own words | after launch |
| 29 | Nehru, Letters from a Father to His Daughter (3 letters) | letter | full | after launch |
| 37 | जूही की कली (निराला) | Hindi poem | full | after launch |
| 88 | Hilbert's hotel | maths | own words | after launch |
| 62 | Marie Curie, The Discovery of Radium (1921) | science | full (check edition) | after launch |
| 79 | Thumba, 1963 | technology | own words | after launch |
| 100 | Raja Ram Mohan Roy and the end of sati, 1829 | civil movements | own words | after launch |
| 32 | Where the Mind Is Without Fear (Tagore) | poem | full | after launch |
| 38 | Meditations, Book II (Long) | philosophy | full | after launch |
| 39 | The death of Socrates (Phaedo, Jowett) | philosophy | full (the closing pages) | after launch |
| 89 | Euler's identity | maths | own words | after launch |

# Library — status, queue and the daily run

_The Library (`#/library`, CLAUDE.md §4g) is filled one writer a day by a scheduled run: **English on Mon · Tue · Thu · Sat, Hindi on Wed · Fri · Sun**, 05:23 Dubai time. Admin decision, 8 Dec 2026._

## What one run does
1. Read CLAUDE.md §4f–§4g, this file and `status/full-texts.md`. Pick today's language from the weekday (Asia/Dubai). Take the writer marked **in progress** in that language's queue; if none, the first **next** writer.
2. For that writer:
   - **Author entry** in `data/library.json`: check the dates; bio of 60–150 words in our own words (Hindi writers in Hindi), `line`, `colour`. Never copy a bio from Wikipedia or elsewhere.
   - **Portrait**: a public-domain portrait from Wikimedia Commons (licence must say public domain in the US and the source country, or CC0). Save about 600 px wide to `library/art/<author-id>.jpg` (≤ 150 KB, `convert -resize 600x -quality 82`), set `portrait`. Commons rate-limits hard: one request every 4–5 s, back off on 429. Skip the portrait rather than use a doubtful one.
   - **Must-reads**: list the writer's 4–8 most important works in `works` (titles, year, kind, shelf, our one-line note). For each one that is **free** (India: writer and translator died 60+ years ago; US: published before 1931 for 2026, before 1932 for 2027), add the full text from Project Gutenberg, Wikisource or Standard Ebooks to `content/library/<work-id>/fulltext.md` (format in §4f; keep the edition's spelling; convert `--` to —) with `full_text` on the work and `"text": true`. If the work is a syllabus chapter, put the text in that chapter instead (§4f). **Every full text is a collector's edition (CLAUDE.md §4f):** an opening plate (`full_text.plate`), 1–3 more public-domain paintings or period photos placed beside the stanzas they illustrate (`art/`, credited in `full_text.images` with width and height), `about` in our own words (Hindi works in Hindi), `form`, and `ornaments: true` for a short poem. If no suitable picture exists, say so in this file.
   - **Read on … card for every work** (admin decision, 9 Dec 2026; CLAUDE.md §4g): `read_on` to the best legitimate full reading (Hindi: Hindwi, then Kavita Kosh; English: Standard Ebooks, Wikisource, Gutenberg, Poetry Foundation). Find the page by search (`WebSearch` with `allowed_domains: ["hindwi.org"]` works; curl to hindwi/kavitakosh is blocked here, `WebFetch` reaches hindwi), open it, and keep only links that are the work itself (or the book's e-book page, with `what`).
   - **Famous lines** for every work: 2–5 of its best-known lines, Goodreads-quotes style, each with our own one-line `note`. Check every line word for word against the linked page or a reliable edition (for English, fetch the Standard Ebooks / Wikisource page and search it). Protected works: at most 3 lines, each ≤ 2 verse lines and 16 words; free works: up to 8.
   - **Protected works**: title, year, note, famous lines and the Read on link; never the text, not even with credit.
3. `node scripts/build-index.mjs` must pass with no warnings; look at the writer page, one book page and one full text on a 390 px screen (Playwright, `node scripts/serve.mjs 4173 --test`, `?autologin#/library/writer/<id>`).
4. Commit `library: <writer> (<what>)`, push to main. Update the queue below: **done** with what was added, or keep **in progress** with what is left. A writer stays in progress across runs until every must-read is listed and every free one has its text.
5. End with a short summary: writer, works added, full texts added, what is left.

## Queue: English (Mon · Tue · Thu · Sat)
| # | Writer | Status | Must-reads to add (free = full text) |
|---|---|---|---|
| 1 | John Keats | **done 10 Dec** | Bio, Severn portrait, *Endymion* (Class 12 chapter text) were already in. Added 10 Dec: 6 works with full texts, plates, About, Read on and checked famous lines (see Done). **Optional later:** a second picture inside *Nightingale* and *Grecian Urn* (plate only for now; the poems are short); *The Eve of St. Agnes*, *Ode to Psyche*, *Ode on Melancholy* (all free, Standard Ebooks) if a run has spare time. |
| 2 | William Shakespeare | **next run** | portrait (Droeshout / Chandos); *Sonnets* (all 154), *Macbeth*, *Hamlet*, *Julius Caesar*, *The Merchant of Venice* |
| 3 | William Wordsworth | next | *I Wandered Lonely as a Cloud*, *The Solitary Reaper*, *Composed upon Westminster Bridge*, *Tintern Abbey*, *Lucy Gray* |
| 4 | Rabindranath Tagore | next | *Gitanjali* (1912), *The Crescent Moon* (1913), *Stray Birds* (1916), *The Hungry Stones and Other Stories* (1916, with *Kabuliwala*) |
| 5 | Arthur Conan Doyle | next | *The Adventures of Sherlock Holmes* (1892), *The Hound of the Baskervilles* (1902), *The Adventure of the Three Garridebs* (1924) |
| 6 | Robert Frost | next | early poems now free in India (died 1963) and the US (before 1931): *The Road Not Taken*, *Stopping by Woods on a Snowy Evening*, *Mending Wall*, *Fire and Ice*; *A Roadside Stand* stays © until 2032 |
| 7 | O. Henry | next | *The Gift of the Magi*, *The Last Leaf*, *After Twenty Years*, *The Cop and the Anthem* |
| 8 | Rudyard Kipling | new writer | *If—*, *The Jungle Book*, *Kim*, *Just So Stories* |
| 9 | Oscar Wilde | new writer | *The Happy Prince*, *The Selfish Giant*, *The Importance of Being Earnest* |
| 10 | Leo Tolstoy (Maude translations) | new writer | *How Much Land Does a Man Need?*, *Where Love Is, God Is*, *The Death of Ivan Ilyich* (translators died 1938/1939) |
| 11 | Anton Chekhov (Garnett) | next | *The Lady with the Dog*, *The Bet*, *The Bishop*, *Gooseberries* |
| 12 | D. H. Lawrence | next | *The Rocking-Horse Winner*, *Snake*, *Odour of Chrysanthemums* |
| 13 | Sarojini Naidu | next | *In the Bazaars of Hyderabad*, *Palanquin Bearers*, *Indian Weavers*, *The Gift of India* |
| 14 | Toru Dutt | next | *Our Casuarina Tree*, *Lakshman*, *Sita* |
| 15 | Kahlil Gibran | new writer | *The Prophet* (1923; Gibran died 1931) |
| 16 | Robert Louis Stevenson | new writer | *Treasure Island*, *Strange Case of Dr Jekyll and Mr Hyde*, *A Child's Garden of Verses* |
| 17 | Charles Dickens | new writer | *A Christmas Carol*, *Great Expectations*, *Oliver Twist* |
| 18 | Jane Austen | new writer | *Pride and Prejudice*, *Emma* |
| 19 | Edgar Allan Poe | new writer | *The Raven*, *The Tell-Tale Heart*, *Annabel Lee* |
| 20 | Walt Whitman · Emily Dickinson | new writers | *O Captain! My Captain!*, *I Hear America Singing*; *Hope is the thing with feathers* |
| 21 | P. B. Shelley · Lord Byron · Alfred Tennyson · William Blake | new writers | *Ozymandias*, *Ode to the West Wind*; *She Walks in Beauty*; *Ulysses*, *Crossing the Bar*; *The Tyger* |
| 22 | Alphonse Daudet · Zitkála-Šá · Galsworthy · Thomas Hood | next | portraits; *Old Indian Legends*; *Quality*; *I Remember, I Remember*; Henner's *L'Alsace. Elle attend* for *The Last Lesson* |
| 23 | Selma Lagerlöf | next | portrait; *The Rattrap*: our own translation from the Swedish only if the admin agrees |

## Queue: Hindi (Wed · Fri · Sun)
| # | Writer | Status | Must-reads to add (free = full text) |
|---|---|---|---|
| 1 | सुभद्रा कुमारी चौहान | **blocked** (page images of the *मुकुल* scan are on `ia*.us.archive.org`, still blocked on 16 Dec; take कबीर until then) | **Done 9 Dec:** bio (dates checked); works *मुकुल* 1930, *वीरों का कैसा हो वसंत*, *यह कदंब का पेड़*, *मेरा नया बचपन*, *बिखरे मोती* 1932, *उन्मादिनी* 1934, *सीधे-सादे चित्र* 1947. **Full texts:** *झाँसी की रानी* and *मेरा नया बचपन*, transcribed from the OCR of the archive.org scan of *मुकुल* (3rd ed., Patna; `zQGk_mukul-by-subhadra-kumari-chauhan-1930-patna-m.-n.-varman-and-co`), gaps filled from the standard text. No PD portrait exists (only the 1976 stamp). **Left:** (1) proofread both against the page images (page images are served from `ia*.us.archive.org`, which the network blocks; only archive.org itself is allowed); (2) the whole *मुकुल* (about 40 poems, list on the scan's contents page) as `content/library/mukul/` once page images can be read, leaving out the publisher's शब्दार्थ और आलोचना at the end (not hers); (3) *वीरों का कैसा हो वसंत* and *यह कदंब का पेड़* are **not** in *मुकुल*: find their first collection (probably *त्रिधारा*) and year. *बिखरे मोती* is on hi.wikisource: text from 1 Jan 2028. |
| 2 | कबीर | **in progress** | **Done 16 Dec:** new bio (147 words), PD portrait (Jaipur 1825, `library/art/kabir.jpg`); works *कबीर के दोहे (साखी)*, new *कबीर के सबद (पद)*, *मोकों कहाँ ढूँढ़े बंदे*, *माया महा ठगनी हम जानी*, *बीजक* (Read on Hindwi / Internet Archive; lines checked on Hindwi and the 1918 edition). **Left:** the two full texts, the 174 साखियाँ and 17 सबद of the Kabir chapter of *कविता-कौमुदी* (ed. Ramnaresh Tripathi, 2nd ed. 1918; Hindi Wikisource; Tripathi d. 1962, so free in India and the US) as collector's editions. Drafts, pictures (V&A c.1790 loom drawing, Jaipur 1825, National Museum four-saints painting), corrections and generator are in the project folder `library/kabir-draft/` (README there). The Wikisource text has about one slip per doha, so read every scan page (Commons pages 85–106) before publishing; only साखी 1–21 are done. Commons blocked page images after six files for over an hour on 16 Dec: fetch one page every few minutes. |
| 3 | प्रेमचंद | next | 1930 तक की कहानियाँ: *पंच परमेश्वर* (1916), *बड़े घर की बेटी* (1910), *नमक का दारोगा*, *शतरंज के खिलाड़ी* (1924); *दो बैलों की कथा* 1 Jan 2027 से; *ईदगाह*, *गोदान* बाद में |
| 4 | तुलसीदास | next | *रामचरितमानस* (कांड-दर-कांड, कई दिन), *हनुमान चालीसा*, *विनय पत्रिका* के पद |
| 5 | सूरदास | next | *सूरसागर* के प्रसिद्ध पद (मैया मोहि दाऊ बहुत खिझायो …) |
| 6 | मीराबाई | next | प्रसिद्ध पद |
| 7 | रहीम | next | दोहे |
| 8 | रैदास | next | पद |
| 9 | भारतेंदु हरिश्चंद्र | next | *अंधेर नगरी* (1881), *भारत दुर्दशा* |
| 10 | मैथिलीशरण गुप्त | next | *भारत-भारती* (1912), *जयद्रथ वध* (1910); *साकेत* 2028 से |
| 11 | चंद्रधर शर्मा 'गुलेरी' | new writer | *उसने कहा था* (1915) |
| 12 | अयोध्या सिंह उपाध्याय 'हरिऔध' | new writer | *प्रियप्रवास* (1914), *एक बूँद* |
| 13 | जयशंकर प्रसाद | next | *आँसू* (1925), 1930 तक की कहानियाँ; *कामायनी* 2032 से |
| 14 | निराला | next | 1930 तक की कविताएँ (*परिमल*, 1929); *राम की शक्ति पूजा* 2032 से |
| 15 | बिहारी · रसखान · विद्यापति · अमीर ख़ुसरो | new writers | दोहे, सवैये, पद |
| 16 | आचार्य रामचंद्र शुक्ल · महावीर प्रसाद द्विवेदी | new writers | निबंध (1930 तक) |
| 17 | दिनकर · बच्चन · महादेवी · पंत · अज्ञेय · रेणु | listed only | परिचय और रचनाओं के नाम; कोई पाठ नहीं (कॉपीराइट) |

## Done
- **19 Dec 2026 — Alice's Adventures in Wonderland** (admin request, thread "Build Alice in Wonderland collector's book"): whole book (opening poem + 12 chapters) from Standard Ebooks (Gutenberg #11, checked by SE against Harper 1901); all 42 Tenniel pictures where SE/the first edition place them: 22 as SE's CC0 vector traces of the 1865 engravings (rendered to 800 px, 4-grey PNG), 20 in Tenniel's own 1890 colouring from *The Nursery "Alice"* (Gutenberg #55040), one opening each chapter (Ch X opens with its engraving; Ch XI with the coloured frontispiece). Plate: E. Gertrude Thomson's 1890 cover, detail (d. 1929). New writer Lewis Carroll (no portrait yet: Commons refused on 19 Dec; try `Lewis_Carroll_1863.jpg` or the Rejlander photo later). Listen: Kara Shallenberg's LibriVox solo reading (archive.org `alices_adventures_1003`), streamed per chapter. Open: Carroll portrait; check the stream on a real phone.
- **17 Dec 2026 (thread: collector's books): 16 books with collector's intros and Kindle links.** Niyaz first approved six full-text collector's books, then changed it (he reads books on Kindle): each book gets an `intro`, a writer bio and a Kindle link, no full text. New writers (no portraits yet): Michael Faraday, Charles Darwin, Euclid, Marcus Aurelius, Charles Dickens, Leo Tolstoy, Henry David Thoreau. New works: *The Chemical History of a Candle*, *On the Origin of Species*, *Elements* (Heath), *Meditations* (Long), *Great Expectations*, *Anna Karenina* (Garnett), *The Death of Ivan Ilyich*, *How Much Land Does a Man Need?*, *The Tempest*, *Walden*, *निर्मला*; intros added to *Gitanjali*, *गोदान*, *कामायनी*, *भारत-भारती*, *अंधेर नगरी*, *रश्मिरथी*, *कुरुक्षेत्र*. Every new English famous line checked word for word (Gutenberg, Standard Ebooks, Heath 1908 scan). **Left:** portraits for the seven new writers; better Kindle editions for निर्मला, कामायनी, अंधेर नगरी, रश्मिरथी (still Kindle Store searches: no trusted publisher found on 17 Dec).
- **16 Dec 2026 (Hindi run, weekly): कबीर started.** सुभद्रा कुमारी चौहान skipped: still blocked on the archive.org page images. Kabir: bio rewritten, public-domain portrait, 4 new works (*कबीर के सबद*, *मोकों कहाँ ढूँढ़े बंदे*, *माया महा ठगनी हम जानी*, *बीजक*) with Read on links and famous lines. Full texts of the साखी and सबद from *कविता-कौमुदी* (1918) drafted with three pictures but **held back** until proofread against the scan (Commons throttled the scan; see queue).
- **10 Dec 2026 (English run): John Keats done.** Full texts (collector's editions, one public-domain plate each) of *Ode to a Nightingale* (Severn, *Keats Listening to a Nightingale*, 1845), *Ode on a Grecian Urn* (Keats's own drawing of the Sosibios Vase), *To Autumn* (Constable, *The Wheat Field*, 1816), *La Belle Dame sans Merci* ("knight-at-arms" version, 1884 DeWolfe edition via Wikisource; Dicksee 1902), *Bright Star* (Friedrich, *Moonrise over the Sea*), *On First Looking into Chapman's Homer* (Hole's 1616 Chapman engraving). Texts from Standard Ebooks except *La Belle Dame*. Every work has About, Read on Standard Ebooks and 3–5 famous lines checked word for word against the text.
- **9 Dec 2026 (collector's editions):** the full-text reader is now a collector's edition (plate, writer's medallion, About, drop caps, fleurons, stanza ornaments, framed pictures with credits; prints cleanly). Pictures added: *Endymion* (Crane plate; Keats portrait by Severn), *The Last Lesson* (Anker plate, Henner *Elle attend*; Daudet by Nadar), Zitkála-Šá (Käsebier plate, Carlisle 1880 photo), *मेरा नया बचपन* (two Ravi Varma paintings), *झाँसी की रानी* (Wellcome gouache plate). **Left:** more Jhansi pictures (BL portrait added 9 Dec evening; still: equestrian portrait c. 1860, siege of Jhansi gouache; licences checked, Commons kept refusing downloads), Zitkála-Šá portrait for the Library (NPG Keiley 1898, CC0), a second *Endymion* picture (most Endymion paintings are nudes; keep to clothed ones such as Crane).
- **9 Dec 2026 (Read on cards):** every work can now carry `read_on` and `lines`. Filled: Dinkar (*रश्मिरथी*, *कुरुक्षेत्र* + new *आग की भीख*, *हिमालय*, *हुंकार*, *उर्वशी*, *परशुराम की प्रतीक्षा*), Kabir, Rahim, Surdas, Mira, Raidas, Tulsidas, Bharatendu, Premchand, Prasad, Nirala, Gupt, Subhadra, Bachchan, Mahadevi, Bhawaniprasad Mishra; Shakespeare, Wordsworth, Keats, Tagore, Conan Doyle, O. Henry, Chekhov, Toru Dutt, Thomas Hood, Daudet. **Left for the daily runs:** Read on + lines for the other works (Frost, Naidu, Galsworthy, Lawrence, Neruda, Kamala Das, García Márquez, Buck, the Class 9 and 12 chapter texts, *गोदान*, *हनुमान चालीसा*, *मधुशाला* link, *यह कदंब का पेड़*, *मेरा नया बचपन*, *रश्मिरथी* link once a legitimate one exists).
- **8 Dec 2026:** Library built: 10 shelves, 39 writers with bios (no portraits yet), 86 works. Full texts: *Endymion* (Class 12 poem-03), *The Last Lesson* (flamingo-01), Zitkála-Šá's three essays (vistas-06).
- **9 Dec 2026 (Hindi run):** सुभद्रा कुमारी चौहान: bio + 7 works; full texts of *झाँसी की रानी* and *मेरा नया बचपन* (from the *मुकुल* scan); whole *मुकुल* still to do (see queue).

## अंधेर नगरी: stored full text (19 Dec 2026)
- A one-day pilot streamed this play live from Wikisource (PR 130). Niyaz then decided (19 Dec) that public-domain books are **stored** as full texts instead: they always load, work offline, and we control the text and flow. Streaming code and its rule were removed; only audio stays streamed (Listen).
- Text: `content/library/andher-nagari/fulltext.md` from *भारतेंदु-नाटकावली* (Indian Press, 1935) on Hindi Wikisource, converted once and proofread: about 80 OCR slips fixed against the *भारतेन्दु समग्र* transcription (e.g. दॉत → दाँत, फॉसी → फाँसी, श्राबजोश → आबजोश), speaker names bold, stage directions centred, editor's footnotes dropped. Act 6 lost a passage in the नाटकावली transcription (the guru's entry up to "मुझको चढ़ने दे"); it is filled from *समग्र*.
- Still bare: no plate or pictures and no portrait of Bharatendu yet (a PD portrait on Commons would do).

## Admin requests, 20 Dec 2026 (short poems)
- Full on the one-sitting shelves: सदा न संग सहेलियाँ, If—, Invictus, The Road Not Taken (rows 104–106 and 30 in `status/collectors-pieces.md`).
- In copyright, listed with note and ≤ 3 lines only (Beyond school): कारवाँ गुज़र गया (नीरज, d. 2018; Read on Rekhta, lines checked there), जो पुल बनाएँगे (अज्ञेय, d. 1987; no legitimate reading online found, so no Read on; line checked against two copies). New writers: नीरज, अज्ञेय, Kipling, Henley (no portraits yet).
- Held: *मन ही मन को जानता…* (from a picture the admin sent): poet unknown, nothing older than social media found; waits for the admin to name the poet.


## Book summaries: Deep Work (admin request, 21 Dec 2026)
Niyaz: "write one book summary · book on Amazon Kindle, ideas in app", picked *Deep Work* (Cal Newport, 2016) as the benchmark of everything agreed on 21 Dec (calm as the reward, ink plates from a brief, cards, a paper task for every idea, a cover that holds the big idea in one image).
- **Shape** (use it for the next summary): `content/library/deep-work/` with `fulltext.md` = our own summary in the book's exact contents order (his Kindle contents: Introduction, Chapters 1–3, Rules #1–#4, Conclusion), `rights: "own"`, `full_text.licence: "own"`, no famous `lines` (the book could not be opened here to check quotes word for word, so none are given); each part = the idea in our words, an idea figure (our own SVG), a *Try this on paper* box (`<aside class="paperbox">`), honest side notes where later research questioned the book (ego depletion, memory training); `breaths.json` (one *In one breath* per part + one paper question); `cards.json` (14 cards, `companion.cards`); `read_on` = Kindle English (`B013UWFM52`) + Kindle Hindi (`B08GH67LVQ`), both found on amazon.in; new writer `cal-newport` (living).
- **Pictures**: opening plate = a Gulf pearl diver on the seabed, one line up to the dhow, the busy surface far above, gold on the one oyster (`scripts/art/deep-work.py`); second plate = Jung's tower at Bollingen (`--tower`). **Cover** `art/cover.jpg` (600×900): the same drawing in pale gold on a deep-sea cloth that darkens with depth, gold frame and title between rules (`--cover` gives the drawing; composed and rendered with Playwright).
- Labels: `full_text.form: "summary"` makes the shelf badge, book-page button and reader kicker say *Summary* (app fix, 21 Dec 2026).

### The Mountain Is You (admin request, 21 Dec 2026)
Niyaz is reading the paperback, so the book page links the **Kindle** (`B0CP3Y1NSQ`, Amaryllis/Manjul) and the Indian **paperback** (`9355434146`, Amaryllis/Manjul, ₹299), both opened on amazon.in. `content/library/the-mountain-is-you/`, same shape as Deep Work: Introduction + Chapters 1–7 in the book's order (contents checked against a library catalogue record), our own words, no quotes; one idea figure, side notes (self-handicapping, Hendricks's upper limit as a picture not a law, Kahneman–Klein on intuition, affect labelling, Bushman on venting, the 90-second claim, Pennebaker, Oettingen's mental contrasting, Lally's 66 days) and a *Try this on paper* box per part; a safety note in the Introduction (talk to someone; Tele-MANAS 14416). 14 cards, `breaths.json`, new writer `brianna-wiest` (born 1992 per public profiles).
- **Plate** (`scripts/art/mountain-is-you.py`): a mountain whose ridge is a person sitting with knees drawn up and head bowed; a small walker with a lantern starts up a switchback path on its back; gold = the path and the lantern. **Cover** `art/cover.jpg`: the same drawing in pale gold on dark spruce-green cloth (`--cover`), gold frame, title between rules, composed with Playwright like Deep Work.

### Ideas (admin request, 22 Dec 2026): an original book, not a summary
Niyaz: "in library a book called Ideas and one or 2 page each explanations" for twelve ideas, in his order: game theory, neuroplasticity, first principles, second-order thinking, systems thinking, cognitive biases, behavioural economics, metacognition, incentive structures, asymmetric risk, human nature, Stoicism. `content/library/ideas/`, `rights: "own"`, `full_text.form: "book"`, by "Written for ng".
- **Each idea** (about 550 words): a true story, the idea, one figure, a *Where it breaks* side note, *Try this on paper*, *In one breath*. Headings carry no "Chapter", so the book never locks and reads in any order.
- **Pictures** (`python3 scripts/art/ideas.py <outdir>`): twelve openers where the title's type does the idea (the Ponzo illusion set with the word BIAS, SYSTEMS as a mobile, the I's of STOICISM as columns), twelve figures (also the 12 cards), the plate and the cover drawing (a reader under a dandelion, twelve seeds, one gold), composed on plum cloth with Playwright.
- **Checked against sources**: Woollett & Maguire 2011; Wason 1960 (6 of 29); Tversky & Kahneman 1974 (25% / 45%); Karpicke & Roediger 2008; Thaler & Benartzi 2004 (78%, 3.5 → 13.6%); Gneezy & Rustichini 2000; Vann on Hanoi 1902 (the Delhi cobras are unproven, and the text says so); Frank et al. 2025 on the sparrows (19.6% of the crop loss, a working paper); Faraday's 1829 letter to Paris; Diogenes Laertius on Zeno. The tails/rats figure is labelled a sketch, not data.
- **More ideas** go at the end as a new `##` section with an opener, a figure, a card and a breath, only when Niyaz asks.

## Great Articles and कालजयी लेख: the articles notebooks (admin request, 22 Dec 2026)
Two notebooks to test the idea, three complete free articles each; both sit on *Read in one sitting* and *Beyond school*. More articles only when Niyaz asks.

| Notebook | Article | Text from | Checked against |
|---|---|---|---|
| `great-articles` | Of Studies, Bacon (1625) | Gutenberg 575 | same |
| | On the Rule of the Road, A. G. Gardiner (1918) | Gutenberg 37858 (one misprint fixed: Horne Tooke) | same |
| | On Running After One's Hat, Chesterton (1908) | Gutenberg 11505 | same |
| `kaaljayi-lekh` | आप, प्रतापनारायण मिश्र (early 1890s) | प्रताप पीयूष, 1933 (Wikisource) | ग्रंथावली, 1958 |
| | बातचीत, बालकृष्ण भट्ट (Aug 1891) | हिंदी निबंधमाला, 1930 (Wikisource) | भट्ट निबन्धावली, 1942 (one dropped sentence restored) |
| | धर्म की आड़, गणेशशंकर विद्यार्थी (*प्रताप*, 27 Oct 1924) | 1964 collection, two Internet Archive scans | Gadya Kosh, for torn lines |

- **Shape of an article:** `## title`, an italic byline, a `side-note` *Before you read* (who, when, hard words, any remark of its time that needs a word), the whole text, a `paperbox` task; then one line in `breaths.json` and its own drawn opener.
- **To add one:** check it is free in India and the US (§4f) and fit for a 14-year-old, put it at the **end** of `fulltext.md`, add its breath and opener (`openers.json`, `openers/<n>.svg`, drawn in `scripts/art/articles.py`), then update `year`, `died`, `reason`, `author` and `published` in `data/library.json`.
- **Left out:** Mishra's परीक्षा and दाँत (remarks unfit for school readers).

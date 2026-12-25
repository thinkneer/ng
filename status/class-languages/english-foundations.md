# Language Foundations · Foundations of English — status

_Second book of the Language Foundations class (admin request, 17 Dec 2026: "language fundamentals for English", within three weeks, by about 8 Jan 2027). Class `languages`, stream `general`, subject `english-foundations`, route `#/languages/english-foundations`. Not CBSE, no exam: **depth-first** like the Hindi book (CLAUDE.md §1e, §1f). Tone: mature and deep, for readers of any class who want to understand English, not just pass in it._

## Where it shows
- The Language Foundations class at the top of the Library (CLAUDE.md §1f; Home's old *Read for its own sake* row went in the 22 Dec trim).
- Library → English tab → card **First, the foundations** at the top, straight to the roadmap (the Hindi tab keeps its own card).
- The roadmap (`roadmap.json`, English words) shows where the reader has reached: a stage is done when every written chapter in it has its L tick.

## Rules for this book
- Written in English; the reader's Hindi is used as a second lens where it helps (Grimm's law with Sanskrit cognates, Hindi vargas beside English places of articulation, ghoṣ/aghoṣ beside voiced/voiceless). Never assume the reader is a weak speaker: differences are presented as varieties and choices.
- Sections end with **In one breath:**. Worked answers (depth-first, §1e): **Approach:** → working → `<mark>` key line → `:::tip A complete answer shows` → **Where people slip:** → **Going further:** on deep problems. No minutes, marks or exam talk; roadmap text must avoid the words mark(s), minute(s), exam, board (build-index warns).
- Questions: ids `ef-<NN>-qNN`, label `Usage-style`, 24 a chapter as a ladder (5 mcq + 1 A–R → 4 vsa2 → 4 sa3 → 6 la5 → 4 case). First-principles ones carry `"topic": "First principles: …"`. Generator scripts were throwaway; the JSON is the source.
- Figures: our own fine ink-line SVG (stroke 1–1.2, hatching as short pre-drawn strokes, never `<pattern>`), unit colour via `class="u"`/`"uf"`, one gold `#E0B400` accent per drawing. Cards: 12 a chapter, back ≤ about 110 characters (content-check wants ≤ 4 lines). ng-compare/ng-fill: at most 3 columns including the first, short cells (360 px).
- Examples are our own. Quotations only from works long out of copyright (Old English Lord's Prayer, Chaucer, Shakespeare, Keats…), short and credited; link Library works instead of quoting protected ones.
- Dictionary: ordinary English ids (`phoneme`, `schwa`), sense `subject: "english-foundations"`, `classes: ["languages"]`; a word another subject already has gets an added sense, not a new entry. The entry goes in the letter file of its **id**.
- Facts to recheck before editing: 449 (Bede's traditional date), 1066, Caxton 1476, Great Vowel Shift c. 1400–1700, Johnson 1755 (~42,000 entries), KJV 1611, Jones 1786, Rask 1818 / Grimm 1822, Macaulay 1835, Official Languages Act 1963, Hobson-Jobson 1886, Kachru's circles (1985). RP counts: 24 consonants, 12 pure vowels + 8 diphthongs.

## Book plan (18 chapters, 6 steps) and schedule
| Step | Ch | Title | Due | State |
|---|---|---|---|---|
| 1 Sounds and letters | 1 | Where English comes from | 20 Dec | ✓ 17 Dec |
| | 2 | The sounds of English | 20 Dec | ✓ 17 Dec |
| | 3 | Spelling, stress and rhythm | 20 Dec | ✓ 17 Dec |
| 2 Words | 4 | How words are built | 24 Dec | ✓ 18 Dec |
| | 5 | Where words come from | 24 Dec | ✓ 18 Dec |
| | 6 | Meaning, register and collocation | 24 Dec | ✓ 18 Dec |
| 3 Grammar | 7 | Nouns, pronouns, determiners and adjectives | 29 Dec | ✓ 18 Dec |
| | 8 | Verbs: tense and aspect | 29 Dec | ✓ 18 Dec |
| | 9 | Modals, voice and mood | 29 Dec | ✓ 18 Dec |
| | 10 | Adverbs, prepositions and conjunctions | 29 Dec | ✓ 18 Dec |
| 4 The sentence | 11 | The clause and its five patterns | 1 Jan | ✓ 18 Dec |
| | 12 | Joining clauses: relatives, reports and conditions | 1 Jan | ✓ 18 Dec |
| | 13 | Punctuation and correcting sentences | 1 Jan | ✓ 18 Dec |
| 5 Style | 14 | Idioms and phrasal verbs | 4 Jan | ✓ 18 Dec |
| | 15 | Figures of speech | 4 Jan | ✓ 18 Dec |
| | 16 | The paragraph and plain prose | 4 Jan | ✓ 18 Dec |
| 6 Poetic craft | 17 | Metre and rhythm | 7 Jan | ✓ 25 Dec |
| | 18 | Form, tone and imagery | 7 Jan | ✓ 25 Dec |
| | | Final read-through on a phone, links, roadmap | 8 Jan | ✓ 25 Dec |

## Pronunciation (admin decision, 18 Dec 2026: "phone voice plus real recordings")
- Every English Dictionary word has a speaker button (`app/speak.js`): the phone's own English voice (Web Speech API, en-GB first, then en-IN, then any English).
- `ng-say` block (keys id, title, word ★ = `text | /ipa/ | note | audio file`, note): a list of words to hear. A row with an audio file plays a real recording (shown **rec**); the others use the phone voice. Audio files live in the chapter's `audio/` folder as small mono MP3s (converted from Commons Ogg, silence trimmed); build-index checks they exist.
- Recordings must be free (PD or CC BY / BY-SA) and credited here. Commons file names to try: `En-uk-<word>.ogg`, then `En-us-<word>.ogg`; read the licence from `commons.wikimedia.org/w/index.php?title=File:…&action=raw`; download from `upload.wikimedia.org/wikipedia/commons/<a>/<ab>/<name>` slowly (429 for many minutes is normal; a browser-style User-Agent and 40 s waits helped).
- **Credits, ch-02** (Wikimedia Commons): *pin*, *bin*, *this* (En-us-*, public domain, by the uploader); *banana* (En-uk-banana.ogg, public domain, User:D3VIL); *think*, *vest*, *police*, *tin* (En-us-*, User:Dvortygirl, CC BY-SA 3.0 / GFDL). *thin*, *measure* (En-us-*, public domain, by the uploader; added 18 Dec). Still on the phone voice, to fetch when Commons allows: *west* (En-uk-west.ogg, Shtooka, CC BY 3.0 US). (En-uk-sing.ogg is PD-self if a later chapter needs it.)
- The mouth figure (ch-02, and the Hindi book's ch-02) was redrawn on 18 Dec 2026 at Niyaz's request as a head profile with labels outside and dotted leaders; each place lists English (IPA) and Hindi sounds. Palatal = hard palate; dental row त थ द ध न.

## Done
- 17 Dec 2026, batch 1: book shell (subject, roadmap in English, pattern, classes.json live, Library English card, Today line, smoke routes), Step 1 complete: ch-01–03, each with notes (own ink SVG figures, ng-figure with parts, ng-draw, ng-steps, two or more mnemonics, a quick check per section), Must know, Key rules, 24 problems and 12 cards; 52 new Dictionary entries plus English senses on arbitrary, aspiration and intonation. build-index 0 warnings; content-check 0 FAIL / 0 WARN.

- 18 Dec 2026, batch 2: Step 2 complete: ch-04 How words are built (word tree of *unbelievably*), ch-05 Where words come from (vocabulary as rock layers, Indian loanwords, four paths of meaning change), ch-06 Meaning, register and collocation (three kinds of opposite, register steps, make vs do); each with notes, Must know, Key rules, 24 problems and 12 cards; 39 new Dictionary entries plus English senses on prefix, suffix, assimilation, compound-word, etymology, synonym, collocation, register, ambiguous, phrasal-verb, metaphor. Fixed a card bug in ch-03 to ch-05: a second `fill` on `<text>` was ignored, so gold words showed white (card generator now drops the default fill). Recording of *tin* added to ch-02. build-index 0 warnings; content-check 0 FAIL / 0 WARN; smoke OK.
- 18 Dec 2026, batch 3: Step 3 complete (11 days early): ch-07 Nouns, pronouns, determiners and adjectives (article decision tree, countable vs mass, the drop test for I/me), ch-08 Verbs: tense and aspect (two tenses × three aspects timeline, stative verbs, past vs present perfect, futures), ch-09 Modals, voice and mood (certainty scale must → can't, mustn't vs don't have to, modal + have + participle, the passive and when to use it, subjunctive), ch-10 Adverbs, prepositions and conjunctions (flat adverbs, where *only* goes, at/on/in as point/surface/space, dependent prepositions and Indian English patterns, FANBOYS, never *although … but*); each with notes, Must know, Key rules, 24 problems and 12 cards; 51 new Dictionary entries plus English senses on 15 existing ones (clause, conjunction, adverb, the moods, voice…). build-index 0 warnings; content-check 0 FAIL / 0 WARN; smoke OK. Commons still 429 for *west, thin, measure*.

- 18 Dec 2026, batch 4: Step 4 complete (two weeks early): ch-11 The clause and its five patterns (slot-row figure SV → SVOC, objects vs complements, agreement with the real subject, simple/compound/complex, English SVO vs Hindi SOV), ch-12 Joining clauses (relative pronouns, defining vs non-defining and the comma-handles test, reported speech and backshift with the Hindi कि contrast, a time × reality chart of the four conditionals, mixed conditionals, unless / in case), ch-13 Punctuation and correcting sentences (five ways to join two main clauses with the comma splice in gold, comma jobs, semicolon, colon, dash, apostrophe and its/it's, hyphen, proofreading in five passes, dangling modifiers); each with notes, Must know, Key rules, 24 problems and 12 cards; 33 new Dictionary entries plus English senses on 8 existing ones. Recordings of *thin* and *measure* added to ch-02. build-index 0 warnings; content-check 0 FAIL / 0 WARN; smoke OK.

- 18 Dec 2026, batch 5: Step 5 complete (over two weeks early): ch-14 Idioms and phrasal verbs (literal to figurative, dead metaphors and clichés, mixed metaphors, separable vs inseparable phrasal verbs with the pronoun-between rule in a figure, register), ch-15 Figures of speech (tenor / vehicle / ground in a Venn figure, simile and metaphor, personification, antithesis, oxymoron vs paradox, three ironies, sound devices, hyperbole and litotes, metonymy and synecdoche, name → quote → unpack → effect, English names beside अलंकार), ch-16 The paragraph and plain prose (paragraph shape with the topic sentence in gold, unity, PEEL, cohesion vs coherence, linkers by job, nominalisation, end-focus, plain English that stays formal, revising in four rounds); each with notes, Must know, Key rules, 24 problems and 12 cards; 19 new Dictionary entries plus English senses on 11 existing ones. Gold labels in the ch-12 and ch-13 figures fixed (a duplicate fill showed them white). build-index 0 warnings; content-check 0 FAIL / 0 WARN (ch-12–16); smoke OK. Commons still 429 for *west*.

- 25 Dec 2026, batch 6 (book complete): ch-17 Metre and rhythm (English counts stresses, the दोहा counts मात्राएँ; the five feet in a figure; scansion in four steps on Gray's line; tetrameter and pentameter; metre against rhythm: the inverted first foot of *Richard III*, Hamlet's feminine ending, caesura, end-stopping and enjambment in *Endymion*; rhyme and its kinds, rhyme schemes, heroic couplets, blank and free verse) and ch-18 Form, tone and imagery (form as a promise and the free-verse line break; ballad, ode, elegy; Petrarchan and Shakespearean sonnets side by side with the turn in gold, Keats's Chapman's Homer and Sonnet 130; speaker, persona and *My Last Duchess*; tone and mood and how tone is made; imagery and symbol with *To Autumn* and *The Tyger*; reading a poem in seven moves). Each has notes, Must know, Key rules, 24 problems and 12 cards; 24 new Dictionary entries plus English senses on 8 existing ones. **Read-through (25 Dec):** every chapter's Read, Must know, Practice, Paper and Cards opened on a 390 px phone with no errors; all 513 in-app links from the book (Library works, Dictionary words, chapters) open; the 10 ch-02 recordings load; content-check 0 FAIL / 0 WARN on all 18 chapters. The roadmap's how-to line now says *I have read this* (the tick the steps flow uses) instead of the old L tick. Commons still 429 for *west* (phone voice reads it).

## What's next
- The book is complete (18 chapters, 6 steps) for the 11 Jan launch. Anything more only on Niyaz's request (§6a): e.g. the *west* recording when Commons allows.
- Words already in the Dictionary that later chapters can link: clause, subordinate-clause, conjunction, subordinating-conjunction, parallelism, subjunctive, hypothetical, passive-voice, agent, transitive-verb, suffix and prefix (English sense), compound-word, metaphor, simile, metre, rhythm, etymology, register.

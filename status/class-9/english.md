# Class 9 · English — status

_School annual exam (no board exam in Class 9): theory 80, 3 hours, set by the school on the CBSE syllabus; internal assessment 20. Syllabus 2026–27, English Language and Literature (184)._

## Syllabus and book
- **New NCERT book from 2026–27: *Kaveri*, Textbook of English for Grade 9** (NCF-SE 2023, first edition January 2026). It replaces *Beehive*, *Moments* and *Words and Expressions 1* (listed in `subject.json → not_in_syllabus`).
- 8 units, each one prose text + one poem on a theme. Our ids: `prose-01` … `prose-08`, `poem-01` … `poem-08`; units `u1` … `u8`, all in marks group `lit`. Chapter list checked against the book's contents page (7 Dec 2026):
  1. How I Taught My Grandmother to Read (Sudha Murty) · Bharat Our Land (Subramania Bharati)
  2. The Pot Maker (Temsula Ao) · Gifts of Grace: Honouring Our Vocations
  3. Winds of Change (article, Gaatha) · Canvas of Soil (Maya Anthony)
  4. Vitamin-M (Asha Nehemiah) · I Cannot Remember My Mother (Rabindranath Tagore)
  5. The World of Limitless Possibilities (interview with Dr Deepa Malik) · Nine Gold Medals (David Roth)
  6. Twin Melodies (play, Mitra Phukan) · A Friend Found in Music (Bryanna T. Perkins)
  7. Carrier of Words (documentary article) · Words (Charles Swain)
  8. Follow That Dream (letter, Irene Chua) · Believe in Yourself (Robert Langley)
- The "for self-reading" pieces at the end of units (The Lamplighter, Quality, The Lost Child, The Last Leaf, etc.) are not covered.
- **Marks are provisional.** Published summaries of the 2026-27 syllabus give Reading 20 · Writing Skills and Grammar 30 · Language through Literature 30 (+ internal 20). `data/patterns/class-9/english.json` uses that; recheck on cbseacademic.nic.in. English uses fixed papers in exam mode (none yet).
- Source PDFs: the admin's Google Drive, folder NCERT / Class 9 / English (`iebe101`–`iebe108` = units 1–8, prose then poem in each file; `iebe1ps` = prelims and contents; `iebe1a1` = appendix with listening transcripts). Source material only: never copy their text into the repo.

## Conventions used in this subject
- Every text gets all six files. Read notes 2 000–3 200 words: opening + `:::tip You need from earlier`, a plot/stanza `ng-steps`, one `##` per part of the text, characters (prose) or devices (poem), themes, a **Language corner** (the unit's vocabulary and grammar), a **Writing skill from this unit** section (the unit's writing task as a format), and **Before you write answers**. A quick check (`ng-fill` / `ng-explain`) before each *In one breath*; at least two `ng-mnemonic`.
- **Dictionary links** (§4e): 20–25 `[[word]]` links per text (hard words, literary terms, grammar terms, idioms). Every new word gets an entry in `data/dictionary/<letter>.json`; reuse existing entries (Unit 1 added 46; prose-02 added 23; poem-02 added 19; prose-03 added 20).
- **Great lines:** 1–3 per text as dictionary `quote` entries (CLAUDE.md §4e), linked where they occur in the notes. Kaveri texts still in copyright (Sudha Murty, Temsula Ao, Asha Nehemiah, Mitra Phukan, the article and interview, the modern poems, translations): key phrases of at most 8 words. Out of copyright (e.g. Charles Swain's *Words*, 19th century): a full line is fine (`full_line: true`).
- Questions: ids `eng9-p<NN>-qNN` (prose) and `eng9-po<NN>-qNN` (poem); label `NCERT-based`. **25 per text**: 10 MCQ (facts → vocabulary → inference), 3 extract-based `case` of 5 × 1 mark (the extract is **described in our words**, never quoted), 4 `vsa2` (30–40 words), 5 `sa3` (40–60 words), 3 `la5` (100–120 words; one creative: diary / letter / paragraph). Answer-script style with the length line, `:::tip Your answer must contain`, **Marks are lost for**.
- Quote at most a few words of a text at a time (refrains, key phrases); never a full line of a poem or a sentence of prose.
- Cards: 7–9 per text (plot/stanzas, 3–4 key events as abstract poster-style drawings, a characters or devices card, 1–2 mnemonic cards).

## Done
- **Setup (7 Dec 2026):** English marked live in `data/classes.json` (code 184); `subject.json` with all 16 texts; provisional pattern.
- **Great lines (7 Dec 2026):** `kind: "quote"` entries with by / from / use; Unit 1 has 3 (no age bar, I want to be independent, she's peerless) plus Keats for Class 12.
- **Dictionary (7 Dec 2026):** schema, build-index checks, `data/dictionary-index.json`, tap-to-define in notes and the Dictionary pages (`#/dictionary`). See CLAUDE.md §4e.
- **prose-01 How I Taught My Grandmother to Read:** all six files. 9 sections; plot steps, story-within-story and role-reversal figures, 3 fills, 3 explains, 3 mnemonics (Avva DIGs in, LAMP themes, HAD = happened ahead), letter-to-the-editor format. 9 cards. 25 questions. 22 dictionary words.
- **poem-01 Bharat Our Land:** all six files. Stanza steps, stanza-1 pattern figure, devices fill, 4 fills, 2 explains, 2 mnemonics (PRAISE, He Gave Us Sunshine), suffixes, descriptive paragraph. 7 cards. 25 questions. 24 dictionary words.
- **prose-02 The Pot Maker (Temsula Ao):** all six files. 12 sections (Part I, the craft process, the council, a year of failure, Onula, the last day, the ending, characters, themes, language corner, reflective writing, before you write); plot and pot-making steps, two-rows figure, 3 compares (pot vs weave, characters, noun vs relative clause), 6 fills, 4 explains, 4 mnemonics (Did Sentila Pound? She Did, Finally!; WOMan; POTS themes; A Dog Pats Nine Idle Ducks for determiners). 9 cards. 25 questions. 25 dictionary words linked (23 new entries, 2 reused: narrator, rhetorical question) + 2 great lines (A new pot maker was born; it simply came to me). Reading taken: the open ending is taught as open (Arenla may have left Sentila alone on purpose; the text never says).
- **poem-02 Gifts of Grace: Honouring Our Vocations (anonymous):** all six files. 12 sections (part by part, the frame, art and colour, skill and service, sea and road, everyday makers and the closing line, speaker/form/structure, devices, tone/mood/themes, language corner, poster, before you write); five-movement steps, poster-layout figure, compare with *Bharat Our Land*, 7 fills, 4 explains, 2 mnemonics (A PRISM devices; Clever Artists Can Easily Build Some Cosy Dream Mansions for the nine workers). 8 cards. 25 questions (one creative diary). 25 dictionary words linked (19 new entries, 6 reused: personification, refrain, metaphor, imagery, tone, mood) + 3 great lines (I hear Bharat celebrating; what belongs to them and to none else; the voice of their identity), all key phrases of ≤ 8 words since the poem's copyright status is unknown. Readings taken: the closing line changes *vocations* to *voices*, so it is taught as "almost the same line" (the book's question calls it the same); *delicious singing* is taught as a metaphor, as the book expects, with synaesthesia mentioned as an aside; the echo of Whitman's *I Hear America Singing* (1860) is noted as background only. The Lamplighter (self-reading) and the listening tasks are not covered.
- **prose-03 Winds of Change (informative article, credited to Gaatha):** all six files. 12 sections (at a glance, reading an article: fact vs opinion, the word pankh/pankha/pankhi, trade routes and variety, Rajasthan and Gujarat, east/north/tribes, the threat, keeping the craft alive, title and themes, language corner, factual description, before you write); six-moves steps, regional fan figure, 2 compares (fact vs opinion, then vs now), 7 fills, 3 explains, 4 mnemonics (All Zebras Trot Proudly for Rajasthan's fans; Celebrate, Showcase, Workshop; FANS themes; PP = Past action, Present effect). 8 cards. 25 questions (one creative diary; one cross-text answer with *The Pot Maker*). 23 dictionary words linked (20 new entries, 3 reused: antiquity, idiom, binomial) + 3 great lines (reflects the cultural core of the region; runs the risk of slowly losing its presence; to preserve the essence of the craft), key phrases of ≤ 8 words. Readings taken: the article is credited to Gaatha, as recorded from the contents page, so the great lines give "by": "Gaatha"; the fixed-expression rule is taught as "often the shorter word comes first" (the book says the shortest comes first, which does not hold for every pair); the collocation item *take/have a seat* is left out because both are correct. The Last Leaf (self-reading), the listening task and the speaking activity beyond a short note are not covered.
- `node scripts/build-index.mjs` passes with no warnings; `node scripts/content-check.mjs english` 0 FAIL, 0 WARN.

## Claimed
- poem-03 · 2026-12-08 01:11 UTC

## Corrections
- none yet

## What's next (in this order)
1. poem-03 Canvas of Soil (prose-03 done)
2. prose-04 Vitamin-M · poem-04 I Cannot Remember My Mother
3. prose-05 The World of Limitless Possibilities · poem-05 Nine Gold Medals
4. prose-06 Twin Melodies · poem-06 A Friend Found in Music
5. prose-07 Carrier of Words · poem-07 Words
6. prose-08 Follow That Dream · poem-08 Believe in Yourself
7. Then (after admin OK): Reading Skills and Writing & Grammar chapters (new units A and B), and 2 fixed mock papers.

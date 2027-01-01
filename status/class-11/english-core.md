# Class 11 Science · English Core — status

_School annual exam (no board exam in Class 11): theory 80, 3 hours, set by the school on the CBSE syllabus (code 301); internal assessment 20._

## Book and syllabus (checked 1 Jan 2027)
- NCERT *Hornbill* (kehb101 to kehb112) and *Snapshots* (kesp101 to kesp105), Reprint 2026-27. One Hornbill PDF can hold a prose text and a poem: 101 Portrait + A Photograph, 103 Tut + The Laburnum Top + The Voice of the Rain, 104 The Ailing Planet + Childhood, 106 Silk Road + Father to Son. 107 to 112 are the Writing Skills units. On Drive; ncert.nic.in refused the connection on 1 Jan.
- **Not in CBSE's list though still printed:** The Ailing Planet. Older texts are named in `subject.json → not_in_syllabus`.
- Marks: Reading 26 (unseen 10, case-based 8, note-making 5, summary 3) · Grammar and Creative Writing 23 (grammar 7, classified ad 3, poster 3, speech 5, debate 5) · Literature 31 (extracts 3 + 3 + 4, short answers 3 × 3, long answers 2 × 6). Internal 20: listening 5, speaking 5, project 10. Read from CBSE's 2025–26 PDF; published copies of the 2026–27 syllabus agree. Recheck when CBSE's own 2026–27 PDF opens.
- Pattern: `data/patterns/class-11/english-core.json`, provisional.

## Conventions (binding)
- Ids: `hornbill-NN` prose, `poem-NN`, `snapshots-NN`, skills by name (see `subject.json`). Question ids `eng11-<chapter>-qNN`; label `NCERT-based`, never PYQ. About 25 a text: MCQ, A–R, extract cases in the paper's shape (3 marks Hornbill, 4 marks Snapshots), `sa3` of 40–50 words, `la5` of 120–150 words.
- **Long literature answers are 6 marks** (type `la5`; pattern section E sets it): content 4, organisation 1, expression 1. Short answers are 3 marks (`sa3`). Count the words of every model answer by script, body only.
- **Open for the speech and debate chapters:** those tasks carry 5 marks, but build-index now expects 6 for `la5` in this subject. Set them as a `case` with one 5-mark part, or settle the rule in a Site chat first.
- Texts are in copyright: notes, short phrases of up to 8 words, and links only; no `fulltext.md`. Only Whitman (*The Voice of the Rain*) is long out of copyright and can have a full text: check the edition (CLAUDE.md §4f).
- The book's picture: **4-3-3** from *About the book*. Nest = care through a narrow gap (Portrait, Not Afraid, Laburnum, Father to Son); casque = looks solid, look inside (Tut, Adventure, Childhood); seed = carried far (Silk Road, Rain, Photograph). Each text's notes name its line once. It is our own grouping and the notes say so.
- The speaker of *Childhood* is not named as a boy or a girl: write "the speaker".
- Dictionary: subject `english-core`, classes `["11"]`; look for the Class 12 entry first and add the class.
- Every text adds 1–4 events to `timeline.json`, one event a line.

## Done
- **Setup (1 Jan 2027):** English Core live in the Science stream; `subject.json` with the chapters of the syllabus; provisional pattern; `timeline.json` started (5 events, 1 picture).
- **about-hornbill About the book: Hornbill (1 Jan 2027):** the walled nest, the seed, the word (horn + bill), why the name suits the book, the ten texts as a 4-3-3; gold = what is passed on. Own drawings from `scripts/art/hornbill-about.py`, Mansur's hornbill (CC0, The Met) as the discovery card; 2 pinned figures, 1 `ng-steps`, 1 `ng-draw`; 8 cards; 10 questions (3 MCQ, 1 A–R, 4 × 3, 2 × 6).
- **hornbill-01 The Portrait of a Lady (1 Jan 2027):** 16 sections in the book's order, then hands, beads, the book's questions, words, past perfect, own portrait, partners. Question: *what are her hands doing?* Drawings from `scripts/art/portrait-lady.py` (gold = the bread she gives away): one outline twice, three phases, six objects, ten beads, the last evening. 25 questions (6 MCQ, 2 A–R, 5 extracts × 3, 8 × 3, 4 × 6), 12 cards, recipe + box map. Wording to keep: no tears at the station; the sparrows' silence *suggests* grief; first printing not found, so no year is given.
- **poem-01 A Photograph (1 Jan 2027):** 12 sections. Question: *who is looking at the picture now?* (uncle, mother, poet). Drawings from `scripts/art/a-photograph.py` (gold = the mother): the mounted picture with pins, three lookers, sea and feet, line of years, the nineteen lines as bars (9, 6, 4). Mnemonics C-L-S and TOAD. 25 questions (7 MCQ, 2 A–R, 5 extracts × 3, 7 × 3, 4 × 6), 11 cards, 2 videos, 3 timeline events (no picture found), recipe + box map. Wording to keep: cousins, not sisters; dead *nearly twelve years*; the sea *appears* to have changed *less*; "both" and "its silence" allow two readings. First printing of the poem not found, so no year is given.
- **hornbill-02 We're Not Afraid to Die… (1 Jan 2027):** 16 sections in story order, then reactions, the daughter's later book, narration, ship words, partners. Question: *what is holding them together?* Drawings from `scripts/art/not-afraid.py` (gold = whatever keeps them alive): boat and wave to scale, route map, running and heaving-to from above, the search square, a ten-point line of hope, the yacht's eight parts, the island. Mnemonics J-R-L-D-L-O and C-H-P. 25 questions (7 MCQ, 2 A–R, 5 extracts × 3, 7 × 3, 4 × 6), 11 cards, 2 videos, 4 timeline events (Wikimedia refused the 1776 Cook portrait, `Captainjamescookportrait.jpg`, public domain: try again), recipe + box map. Wording to keep: text says 65 km and "150,000 kilometres"; the real island is about 10 km long, and the area is in square km; Suzanne Heywood's facts come from her own site.

## Next
- hornbill-03 Discovering Tut (kehb103), then the order in `status/ncert-queue.md`.

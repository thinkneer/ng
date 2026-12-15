# Class 9 · Social Science — status

_School annual exam (no board exam in Class 9): theory 80, 3 hours, set by the school on the CBSE syllabus; internal assessment 20. Syllabus 2026–27._

## Syllabus and book
- **New NCERT book from 2026–27: *Understanding Society: India and Beyond*** (NCF-SE 2023). It replaces the four old books (India and the Contemporary World – I, Contemporary India – I, Democratic Politics – I, Economics); those chapters are listed in `subject.json → not_in_syllabus`.
- Part 1 (9 chapters) = our ch-01 … ch-09. Part 2 (released 29–30 Sep 2026, 6 chapters) = our ch-10 … ch-15 (book numbers 1–6). Chapter titles **verified 8 Dec 2026 against both books' contents pages** (PDFs in the admin's Drive, folder NCERT / Class 9 / SST 1 = iest101–109 and SST 2 = iest201–206): all 15 match. Part 2 replaced a planned chapter 'Authority' with 'Governance and Public Policy' and moved 'India and the World Part 1' to Grade 10.
- Units are by discipline: Foundations (ch-01), Geography (ch-02, 03, 10, 11), History (ch-04, 05, 12), Political Science (ch-06, 07, 13), Economics (ch-08, 09, 14, 15).
- **Marks are placeholders.** CBSE had not published theme-wise weightage or a question paper design for the new book (15 Nov 2026). `subject.json` uses 20 per discipline, 0 for Foundations (so ch-01 questions appear in chapter practice but not in numbered papers). `data/patterns/class-9/social-science.json` is a provisional 80-mark layout (20 × 1, 4 × 2, 5 × 3, 5 × 5, 3 × 4 case). Replace both when CBSE publishes.

## Conventions used in this subject
- **Read the chapter from the book first** (Drive: SST 1 / SST 2, see the roadmap) and cover every section at the book's depth; summaries in our own words, our own maps and drawings.
- Dictionary links (§4e): 15–25 per chapter, terms with sense `subject: "social-science"`, `classes: ["9"]`.
- Question ids `sst9-<chapter number>-qNN`; labels `NCERT-based` (new book, no past papers). Stars = our estimate of likelihood in school papers; the Must-know legend says so.
- Block ids `ch<NN>-<name>`.
- `formulas.md` holds titled `:::formula` fact boxes plus one summary table (Drill formulas uses the boxes).
- No `ng-graph` / `ng-numerical` / `ng-derive` in Ch 1–2 (no formulas or numericals). Economics chapters (ch-08, 09, 14) should get `ng-graph` (demand/supply curves) and `ng-numerical` (opportunity cost, budgets, simple interest) where the book has them.

## Done
- **Setup (15 Nov 2026):** Class 9 and Social Science marked live in `data/classes.json`; `subject.json` with all 15 chapters; provisional pattern.
- **ch-01 Understanding Social Science:** all six files. Read: 6 sections, figure "one drought, four lenses", sources figure, roti-journey steps, compare, fill, explain, 3 mnemonics. 11 cards. 17 questions (8 MCQ/A–R, 3 × 2, 3 × 3, 2 × 5, 1 case).
- **ch-02 Shaping of the Earth's Surface:** all six files. Read: 9 sections; Earth's interior figure + draw, convection steps, plate-boundary figure, oxbow-lake steps, cave→arch→stack steps, karst cave figure, GLOF steps, 2 compares, 2 fills, explain, 3 mnemonics. 13 cards. 20 questions (10 MCQ/A–R, 3 × 2, 3 × 3, 2 × 5, 2 case).
- **ch-03 Atmosphere and Climate (15 Dec 2026, NCERT run, iest103 from ncert.nic.in: the PDF is over Drive's 10 MB limit):** all six files + `sheets.md` + `book.json`. Read: 15 sections following the book (composition, layers, pressure, weather vs climate, temperature zones, humidity and precipitation, wind, breezes, seasons incl. the six ṛtus, the monsoon (two sections), climate change and carbon footprint, the Punjab floods 2025 case, and the book's climate-graph exercise taught with a made-up station). `You need from earlier` tip; a quick check before every *In one breath*. Own figures with pins: air pie, layers ladder, temperature zones, sea/land breeze, climate graph (4 `ng-draw`); `ng-steps` for wind and the south-west monsoon; 4 `ng-numerical` (oxygen in a classroom, cooling with height, air on your palm, CO₂ from a fan left on); living graph of temperature vs height with a ground-temperature slider (innovation); 3 compares; 5 mnemonics; discovery cards Teisserenc de Bort 1902, Torricelli 1643, Beaufort 1805, Halley 1686; side notes (aurora, Arthaśāstra rain measurement, old forecasts). Sheets: famous problems *How heavy is the sky?* and *Why Torricelli used mercury*. 26 questions (8 MCQ, 3 A–R, 5 × 2, 5 × 3, 3 × 5, 2 case), 14 cards, 27 dictionary links (20 new entries, 7 new social-science senses), 3 timeline events. content-check 0 FAIL / 0 WARN.
- **ch-04 Early Humans and Beginning of Civilisation (15 Dec 2026, NCERT run, iest104 from ncert.nic.in, 34 pages):** all six files + `sheets.md` + `book.json`. Read: 18 sections following the book (before/after writing, a history-clock section, out of Africa, ancestors, ages named after tools, Palaeolithic India, Mesolithic, Neolithic Revolution, Mehrgarh, Early Harappan, four river civilisations, Sumer, cuneiform and Akkad, Assyria/Babylon/Hammurabi, Egypt (two sections), China, shared features). Own figures with pins: ancestors time bars, periods ladder (+ `ng-draw`), ziggurat, Meluhha–Mesopotamia sea-route sketch (+ `ng-draw`), Egypt's social pyramid (+ `ng-draw`); `ng-steps` for the Neolithic Revolution and mastaba → step pyramid; 3 `ng-numerical` (history clock, Harappan doubling weights, Egyptian calendar slip); 4 mnemonics; discovery cards Foote 1863, Wakankar/Bhimbetka 1957, Rosetta Stone 1799/1822; side notes (Mehrgarh dentistry, base 60, Papyrus Ebers, daily life, Zhou rulers). Book claims checked: Papyrus Ebers is named after its buyer (not discoverer); dates for *Homo habilis* given as rough. Sheets: famous problems *The Harappan weight box* (binary, Bachet's 1612 two-pan version) and *Cracking a script from two royal names* (Champollion's method with a made-up script). 28 questions (9 MCQ, 3 A–R, 5 × 2, 6 × 3, 3 × 5, 2 case), 14 cards, 21 dictionary links (20 new entries + 1 social-science sense for fossil), 3 timeline events (cuneiform c. 3200 BCE, Hammurabi 1792 BCE, Champollion 1822). content-check 0 FAIL / 0 WARN.
- `node scripts/build-index.mjs` passes with no warnings; `node scripts/content-check.mjs social-science` 0 FAIL, 0 WARN.

## Corrections
- none yet

## What's next (in this order)
1. ~~ch-03~~ done 15 Dec 2026.
2. ~~ch-04~~ done 15 Dec 2026 · ch-05 State and Society up to 1000 CE (next).
3. ch-06 Democracy · ch-07 Elections.
4. ch-08 Building Blocks in Economics: The Problem of Choice · ch-09 The Price Puzzle: What Drives the Market (demand/supply graphs).
5. Part 2: ch-10 Oceans and Life · ch-11 Life on Earth · ch-12 Resistance and Resilience: 1000–1700 CE · ch-13 Governance and Public Policy · ch-14 Managing Your Personal Finances · ch-15 From Ideas to Startups.
6. **Quality pass on ch-01 and ch-02** (scheduled after ch-15; roadmap 8 Dec 2026): 15–25 dictionary links each (§4e; none yet, they predate the Dictionary), questions up to about 25 each (now 17 and 20; add at the end, ids unchanged), the §4d checklist (a `:::tip You need from earlier` box, a quick check in every `##` section), ch-01 notes are short (≈1 300 words): deepen to ~2 000.
7. Map work (outline maps of India and the world) once the book's map list is confirmed.
- Bank target for numbered papers: 16 MCQ + 4 A–R + 4 × 2 + 5 × 3 + 5 × 5 + 3 case per paper, spread over the four disciplines.

## Site-chat notes (not done here: app/tooling code)
- Fixed 15 Nov 2026: `scripts/bank-check.mjs` now covers every live class (`node scripts/bank-check.mjs social-science`, or `--class 9` if another class gets the same subject); exam mode no longer crashes when the bank is too thin to fill a paper (it shows "short in the bank" notes instead). Current bank: 0 fresh papers; add MCQ +51, 5-mark +36, 3-mark +22, 2-mark +18, A–R +11, case +9 as chapters are written.
- With two classes live, Join now shows a class picker; existing Class 12 members are unaffected (each member's class comes from their profile).

- **Big ideas timeline** (13 Dec 2026, admin request): `timeline.json` has 31 events, each linked to its chapter, with public-domain pictures; every chapter written or upgraded from now on adds 1–4 events (CLAUDE.md §4h).

- **Videos** (15 Dec 2026, admin request): 2 `ng-video` tiles for everyone, checked with YouTube oEmbed: ch 2 *Plate tectonics* (National Geographic, Continental Drift 101), ch 3 *Sea breeze and land breeze* (EarthPen animation). Ch 1 has nothing a video teaches better.

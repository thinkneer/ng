# Class 12 History (Humanities) — status

Subject set up 17 Dec 2026 as a **pilot** of the card and picture rules (CLAUDE.md §4c *Card and figure art*, PR #94–95) on one history chapter. Board paper 27 Mar 2027 (CBSE date sheet of 6 Nov 2026).

## Syllabus and pattern (checked 17 Dec 2026)
- CBSE 2026-27: Parts I, II, III = 4 + 4 + 4 themes (ch-01 … ch-12 here, numbered as in the syllabus and the rationalised NCERT books); 25 marks a part, map 5, project 20.
- Removed: Kings and Chronicles (Part II), Colonial Cities and Understanding Partition (Part III) → `subject.json → not_in_syllabus`.
- SQP 2026-27: 21 MCQ (1) · 6 short (3, 60–80 words) · 3 long (8, 300–350 words) · 3 source-based (4 = 1+1+2) · map (5). Pattern: `data/patterns/class-12/history.json`.
- 8-mark long answers are `la5` with `marks: 8`; build-index now takes a type's marks from the subject's pattern (no warning).
- Map question: `case` with 5 one-mark parts. Section E is not a count × marks grid, so numbered exam papers are not built yet.

## Done
- **ch-10 Rebels and the Raj** (NCERT Part III, Theme 10, file lehs302): notes (9 sections, In one breath each, quick checks, 3 mnemonics, steps, compares, fills), mustknow, formulas, 31 questions (15 MCQ, 3 A–R, 6 × 3, 3 × 8, 3 source-based, 1 map), 13 cards, 18 new Dictionary words + history senses for proclamation, legitimacy, allegory.
- Subject timeline (`timeline.json`): 13 events, 3 pictures; events for other chapters show as *soon*.

## Pictures (all checked on Commons 17 Dec 2026)
Read (`ch-10/art/`, 1000 px):
- bahadur-shah-1858.jpg — Robert Tytler and Charles Shepherd, May 1858, PD-old-100 — File:Bahadur_Shah_Zafar.jpg
- sepoys-rifle-practice.jpg — after G. F. Atkinson, *The Campaign in India 1857–58* (1859), National Army Museum, PD-Art (PD-old-100-expired); cropped to the oval vignette — File:Plate_No._1._Sepoys_at_Rifle_Practice_-_NAM_173401.jpg
- residency-redan-beato.jpg — Felice Beato, 1858, Cleveland Museum of Art, CC0 — File:Felice_A._Beato_(British,_1830-1906)_-_The_Residency,_Taken_from_the_Redan_Battery_-_2019.170.18_-_Cleveland_Museum_of_Art.jpg
- secundra-bagh-beato.jpg — Felice Beato, 1858, Cleveland Museum of Art, CC0 — File:Felice_A._Beato_(British,_1830-1906)_-_Interior_of_the_Secundra_Bagh_after_the_Slaughter_of_2,000_Rebels_by_the_93rd_Highlanders_and_4th_Punjab_Regiment_-_2019.170.3_-_Cleveland_Museum_of_Art.jpg
- relief-of-lucknow-barker.jpg — Thomas Jones Barker, 1859, NPG London, PD-Art — File:The_Relief_of_Lucknow,_1857_by_Thomas_Jones_Barker.jpg
- punch-lion-tiger.jpg — John Tenniel, *Punch* 22 Aug 1857, PD-old (Tenniel d. 1914) — File:The_British_Lion's_Vengeance_on_the_Bengal_Tiger.jpg
Timeline (`art/tl-*.jpg`, 400 px): the Tytler photo, Barker and Tenniel.

Cards and figures are our own drawings (generated SVG, deck colour + one gold accent): Meerut-to-Delhi in a raised three-quarter view of the Red Fort's Lahori Gate; the cartridge cut-away; chapatis receding village to village; Awadh 1856 map; 67 → 38 village grids; village and sepoy lines; Azamgarh scroll; counter-attack map with the Red Fort and the Victoria Memorial as memory anchors (the card's back says the Memorial was built 1906–21); mutiny vs revolt; two ways of picturing 1857; a composition sketch of Barker's painting (not a copy). Maps use Natural Earth coastlines and rivers (public domain); no modern borders drawn.

## Open
- **App (Site chat):** the Practice list labels `la5` as "5 marks" (`TYPE_LABEL` in `app/views/quiz.js`, line text in `app/views/chapter.js`); History's long answers are 8 marks. Label should come from the questions' marks. Numbered papers also need a map type or a grid for Section E.
- Waiting for Niyaz's verdict on the pilot before writing the other 11 chapters.

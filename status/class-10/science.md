# Class 10 · Science — status

_Started 2 Jan 2027 by the hourly NCERT run (queue: `status/ncert-queue.md` → Class 10). Board paper: **22 Feb 2027** (Science 086, 10:30–1:30; date sheet of 6 Nov 2026 as reported by two news sites, read 2 Jan 2027; recheck on cbse.gov.in)._

## Book, syllabus and pattern (checked 2 Jan 2027)
- **Book:** NCERT *Science, Textbook for Class X*, **reprint 2026-27** (every page of the PDF carries the line), 13 chapters, file codes `jesc101` … `jesc113`. The new NCF books have not reached Class 10 yet.
- **Units and marks** (CBSE 2026–27, from a published copy of the syllabus): I Chemical Substances 25 (ch 1–4) · II World of Living 25 (ch 5–8) · III Natural Phenomena 12 (ch 9–10) · IV Effects of Current 13 (ch 11–12) · V Natural Resources 5 (ch 13) = 80. Internal 20 (periodic 5 + 5, practical work 5, portfolio 5); 14 listed experiments.
- **Not assessed in the year-end paper:** information in the textbook's boxes; Management of Natural Resources. Dropped from the book: periodic table chapter, evolution, motor and generator, sources of energy.
- **Pattern** `data/patterns/class-10/science.json`: from the official **2026–27 sample paper** (39 questions): Section A Biology Q1–16, B Chemistry Q17–29, C Physics Q30–39. By type 20 × 1 (16 MCQ + 4 A–R), 6 × 2, 7 × 3, 3 × 4 (case), 3 × 5. Our exam mode groups by type; the source line and notes say so. The 3- and 4-mark counts were worked out from the total of 80.

## Conventions
- Question ids `sci10-<chapter>-qNN`; labels `PYQ-style` (a pattern boards ask) or `NCERT-based`; about 25 a chapter (10 MCQ, 3 A–R, 5 × 2, 5 × 3, 3 × 5, 2 case of 1 + 1 + 2 with an OR in the last part).
- **One question through the whole chapter**, and gold in every drawing is its answer (ch-01: which atoms changed partners?).
- Body and health facts sit at the exact concept as a sentence or a side note, never as a section (barium meal, kidney stones, X-ray film, vitamin E in ch-01).
- Each chapter: an *In the lab* section where CBSE lists an experiment; `sheets.md` with one or two famous problems; the book's box facts kept short, because they are not assessed.
- Chemistry: equations as `\ce{…}`, stacked with `aligned` after the arrow when longer than about 30 characters; every equation checked for atoms by script. Fill tables: the short hidden answer first, the reaction second.
- Dictionary: science sense with `"classes": ["10"]`, in simpler words than the Class 11–12 sense.
- `timeline.json` has at least one event for most chapters already; each chapter's run adds its own and checks the ones there.

## Done
- **Setup (2 Jan 2027):** classes.json live (086), subject.json with all 13 chapters, pattern, exam date, timeline (14 events, 4 pictures reused from other subjects).
- **ch-01 Chemical Reactions and Equations (2 Jan 2027):** 19 sections (the ash that weighs more; four signs; words to symbols; why balance; balancing as a ledger; state symbols; combination and the lime cycle; heat out and in; decomposition by heat, electricity and light; displacement; double displacement; naming the type; redox by oxygen, by hydrogen; corrosion; rancidity; four reactions in the lab). 14 own figures (3 pinned, 1 stepped), 1 living graph (ash against oxygen supplied), 3 numericals, 1 derivation, 2 draw pads, 3 mnemonics, 28 questions, 14 cards, 2 famous problems (where your food goes; balancing by algebra), 3 videos for everyone + 1 for the admin, 16 new dictionary words + 14 science senses, recipe `book.json` (17 of 19 sections linked).
- **ch-02 Acids, Bases and Salts (2 Jan 2027):** 24 sections on one question (which is winning, H⁺ or OH⁻?): indicators by colour and smell; acids with metals, carbonates, bases and oxides; what acids and bases share; why water matters; diluting; the pH scale; strong against concentrated; pH in the body, teeth, rain, soil and stings; families and pH of salts; chlor-alkali, bleaching powder, baking soda, washing soda; water of crystallisation; plaster of Paris; two listed practicals. 15 own figures (3 pinned, 1 stepped), 1 living graph, 4 numericals, 1 derivation (five chemicals from salt), 2 draw pads, 28 questions, 15 cards, 2 famous problems, 3 videos, 21 new dictionary words + 7 science senses, 4 timeline events, recipe `book.json` (23 of 24 sections). Logarithms are not used (CBSE leaves them out); the factor of ten is taught in words.
- **ch-03 Metals and Non-metals (2 Jan 2027):** 24 sections on one question (how easily does this atom let go of its outer electrons?): what metals feel like and the exceptions; oxides and amphoteric oxides; metals with oxygen, water, steam, acids and each other; the reactivity series and how to solve a puzzle table; ionic bonding, electron dots, properties of ionic compounds; ores, heat alone, roasting, calcination, carbon, thermit, electrolysis, refining; rusting, galvanising, alloys; the listed practical (four metals, four solutions). 17 own figures (4 pinned, 1 stepped), 1 living graph, 4 numericals, 1 derivation (Na₂O and MgO), 4 draw pads, 3 mnemonics, 28 questions, 15 cards, 2 famous problems (the king's crown, mending a rail), 4 videos, 14 new dictionary words + 6 science senses, 5 timeline events, recipe `book.json` (23 of 24 sections). Boxes of the book (anodising, aqua regia, carats, the iron pillar) are side notes only, because they are not assessed.

- **ch-04 Carbon and its Compounds (2 Jan 2027):** 24 sections on one question (where do carbon's four hands go?): why carbon shares; one, two and three pairs; methane, water, ammonia, CO₂; low boiling points; diamond, graphite, C₆₀; catenation and tetravalency; drawing a molecule in three moves; isomers; rings; the three families; functional groups; homologous series; naming; burning, flames, oxidation, addition and substitution; ethanol; ethanoic acid; esters and saponification; soap; hard water; two listed practicals and the ester. 22 own figures (3 pinned, 1 stepped), 1 living graph (every family climbs by 14 u), 3 numericals, 1 derivation (why 2n + 2), 3 draw pads, 4 mnemonics, 28 questions, 15 cards, 2 famous problems (one gas cylinder; benzene's ring), 3 videos, 16 new dictionary words + 18 science senses, 4 timeline events. **No recipe yet.** The book's boxes (alcohol and the body, micelles, fuels) are side notes or one line.

## Corrections
- none yet

## What's next
1. ch-05 Life Processes (`jesc105`), then in book order to ch-13.
1. Recipe `book.json` for ch-04: fetch `jesc104` from ncert.nic.in when it answers (Drive's copy is over the 10 MB limit).
2. `bank-check science --class 10` once Units I–V each have chapters.
3. Layout maps: the book sets its activities beside the text, so recipes only for now.

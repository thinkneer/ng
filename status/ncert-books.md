# NCERT books inside ng: recipes

My books (CLAUDE.md §9) reads the student's **own** NCERT PDF on their phone. Without a recipe it shows the whole PDF
cleaned up as well as a machine can (margin glossaries, footers and watermarks dropped). With a recipe it shows only the
chapter's own text (the story or the poem), split into **our** notes sections, with *In one breath* after each.

## How to write a recipe (content chat, about 10 minutes a chapter)
1. Niyaz attaches the NCERT PDF (file name like `iebe102.pdf`: class letter i=9 j=10 k=11 l=12, e=English medium, subject, unit/chapter).
2. Read it page by page (pdftotext with `-layout`, or the page images). Find: the first and last page of the text; the
   label line just before it starts (e.g. *Reading for Meaning*); the line it ends on (e.g. *(An abridged version…*,
   the poet's name); boxes inside it (*Check Your Understanding* … up to the next part number).
3. Write `content/<class>/<stream>/<subject>/<chapter>/book.json` (schema `schemas/book.schema.json`). Every anchor is
   the **first words of a line, at most 6 words** (build-index refuses longer). Never paste more of the text.
4. `sections`: for each notes `##` that follows the text (Part I, a scene, a stanza group), the first words where it starts
   in the book (may be inside a paragraph) and the start of the notes heading. Skip notes sections that are not part of
   the text (characters, themes, language corner).
5. Poems: `"stanzas": true` when stanzas are set as wrapped lines (Kaveri), `"verse": true` when each printed line is a verse line.
6. Plays: `"play": true`. Speaker names in the left margin ("Peter:", or a label on the same line as the speech) become a bold name before the speech, and "ACT II" / "SCENE 1" lines become headings. Anchors are also tested on margin lines, so `skip` and `end_before` can use "ACT II" or "Check Your Understanding". A label counts as a speaker when it appears at least twice in the recipe's pages (a margin glossary word ending ':' appears once); list them with `"speakers": ["Peter", "Iqbal"]` to be exact. A `sections` anchor is the first words of the speech, not the speaker's name. Skip the cast list with `start_at` (e.g. the first ACT line) or a `skip` box.
   Two-column text (some Science/Social Science books): `"columns": true`. Without it a recipe reads every page top to bottom, so a page that mixes the story with an exercise table keeps its order.
7. Check it: `node scripts/build-index.mjs`, then add the PDF in the app (`node scripts/serve.mjs 4173 --test`, open
   `#/<class>/…/<chapter>/book`) and read it on a 390 px screen. Set `checked` to today.

## Recipes
| Chapter | NCERT file | Pages | Checked |
|---|---|---|---|
| Class 9 English · prose-02 The Pot Maker | iebe102 | 2–9 | 2026-12-09 |
| Class 9 English · poem-02 Gifts of Grace | iebe102 | 26–27 | 2026-12-09 |
| Class 9 English · prose-01 How I Taught My Grandmother to Read | iebe101 | 2–9 | 2026-12-09 |
| Class 9 English · poem-01 Bharat Our Land | iebe101 | 24–25 | 2026-12-09 |
| Class 9 English · prose-03 Winds of Change | iebe103 | 2–5 | 2026-12-09 |
| Class 9 English · poem-03 Canvas of Soil | iebe103 | 19 | 2026-12-09 |
| Class 9 English · prose-04 Vitamin-M | iebe104 | 2–13 | 2026-12-09 |
| Class 9 English · poem-04 I Cannot Remember My Mother | iebe104 | 31 | 2026-12-09 |
| Class 9 English · prose-05 The World of Limitless Possibilities | iebe105 | 2–7 | 2026-12-09 |
| Class 9 English · poem-05 Nine Gold Medals | iebe105 | 20–22 | 2026-12-09 |
| Class 9 English · poem-06 A Friend Found in Music | iebe106 | 26 | 2026-12-09 |
| Class 9 English · prose-06 Twin Melodies (play mode) | iebe106 | 2–13 | 2026-12-09 |
| Class 9 English · prose-07 Carrier of Words | iebe107 | 2–8 | 2026-12-09 |
| Class 9 English · poem-08 Believe in Yourself (`verse`; tested with the real `reflow()` via `scripts/bookmap.mjs --review`: 4/4 stanzas; bookmap.json written, page pictures not yet checked by eye) | iebe108 | 16 | 2026-12-12 |
| Class 12 Physics · ch-01 Electric Charges and Fields (`maths`) | leph101 | 1–37 | 2026-12-10 |
| Class 9 Science · ch-10 Sound Waves (`maths`; anchors from the Drive text only, reflow() not yet run: PDF over the 10 MB download limit) | iesc110 | 1–24 (estimate) | 2026-12-10 |
| Class 9 Science · ch-12 Patterns in Life (`maths`, skip Table 12.3, drop table ticks "X"; tested with the real `reflow()` on the NCERT PDF: all 17 sections matched) | iesc112 | 1–24 (printed pp. 228–251) | 2026-12-10 |
| Class 9 Science · ch-13 Earth as a System (`maths`, skip Activity 13.2 and Table 13.2, drop running heads incl. the letter-spaced one and the "y" bullet glyph; tested with the real `reflow()` on the NCERT PDF: all 15 sections matched; one-letter figure-label pieces still show as *Equation*) | iesc113 | 1–17 (printed pp. 252–268) | 2026-12-10 |
| Class 9 Science · ch-02 Cell (`maths`, skip the Fig. 2.6 labels and Tables 2.1–2.2, drop running heads and the "y" bullet glyph; tested with the real `reflow()` on the NCERT PDF: all 16 sections matched; margin panels merge into the text; about 17 figure-label pieces still show as *Equation*) | iesc102 | 1–20 (printed pp. 8–27) | 2026-12-12 |
| Class 9 Science · ch-03 Tissues in Action (`maths`, skip Tables 3.1–3.6, drop running heads, the "y" bullet and the Fig. 3.19 label pieces; tested with the real `reflow()` via `scripts/bookmap.mjs --review`: all 18 sections matched; margin panels (Meet a Scientist, Ready to Go Beyond, Pause and Ponder) merge into the text; two "plant" / "soil" label pieces of Fig. 3.19 stay; no `bookmap.json`) | iesc103 | 1–20 (printed pp. 28–47) | 2026-12-12 |
| Class 9 Science · ch-04 Describing Motion Around Us (`maths`, skip Tables 4.1–4.4, drop running heads, the "y" bullet and the Grade 6/7/8 and Chapter 5/7/8 cross-reference tags; tested with the real `reflow()` via `scripts/bookmap.mjs --review`: all 12 sections matched; margin panels merge into the text; Tables 4.5–4.6 sit beside the text and stay; graph axis numbers show as *Equation*; no `bookmap.json`) | iesc104 | 1–24 (printed pp. 48–71) | 2026-12-12 |
| Class 9 Science · ch-05 Exploring Mixtures and their Separation (`maths`, skip Table 5.1, drop running heads, the "y" bullet and the Grade 6/8 and Chapter 6/9 cross-reference tags; tested with the real `reflow()` via `scripts/bookmap.mjs --review`: all 17 sections matched; margin panels (Think It Over, Meet a Scientist, Threads of Curiosity) merge into the text; the percentage examples show as *Equation*; no `bookmap.json`) | iesc105 | 1–22 (printed pp. 72–93) | 2026-12-12 |
| Class 9 Science · ch-06 How Forces Affect Motion (`maths`, no skips, drop running heads, the "y" bullet and the Grade 6/8 and Chapter 4/5 cross-reference tags; sections listed in book order, so the lab section points at Activity 6.2; tested with the real `reflow()` via `scripts/bookmap.mjs --review`: all 13 sections matched; margin panels (Think It Over, Note, Threads of Curiosity, Meet a Scientist) merge into the text; graph axes and labels show as *Equation*; no `bookmap.json`) | iesc106 | 1–22 (printed pp. 94–115) | 2026-12-12 |
| Class 9 Science · ch-01 Exploration (`maths`, drop running heads and the "y" bullet glyph; tested with the real `reflow()` on the NCERT PDF: 9 of 10 sections matched; the margin panels on pp. 2 and 4 are read into the main text line by line, so *Mathematics* is not found; no layout map yet for the same reason) | iesc101 | 1–7 (printed pp. 1–7) | 2026-12-10 |
| Class 9 Maths · ch-01 Orienting Yourself: The Use of Coordinates (`maths`, start at "1.1 Introduction", end before "Chapter Summary", drop the two running heads; tested with the real `reflow()` via `scripts/bookmap.mjs --review`: 12/12 sections; no bookmap.json, the map check reads 40 blocks back differently) | iemh101 | 1–15 | 2026-12-13 |
| Class 9 Maths · ch-02 Introduction to Linear Polynomials (`maths`, start at "2.1 Introduction", end before "Chapter summary" (lower-case s), drop the two running heads, 4 skips for graph tick-number blocks (Figs 2.6, 2.9–2.11); tested with the real `reflow()` via `scripts/bookmap.mjs --review`: 12/12 sections; no bookmap.json, graph pages read back differently) | iemh102 | 1–25 | 2026-12-13 |
| Class 9 Maths · ch-03 The World of Numbers (`maths`, start at "3.1. The Dawn of Mathematics" (extra full stop), end before "Chapter Summary" (capital S), drop the two running heads, no skips; tested with the real `reflow()` via `scripts/bookmap.mjs --review`: 13/13 sections; no bookmap.json) | iemh103 | 1–27 | 2026-12-14 |
| Class 9 Maths · ch-04 Exploring Algebraic Identities (`maths`, start at "4.1 Introduction", end before "Chapter summary" (small s again), drop the two running heads, no skips; section "4.4. More Identities" has an extra full stop; tested with the real `reflow()` via `scripts/bookmap.mjs --review`: 8/8 sections; no bookmap.json) | iemh104 | 1–24 | 2026-12-14 |
| Class 9 Maths · ch-05 I'm Up and Down, and Round and Round (`maths`, starts at the opening paragraph (no N.1 Introduction), end before "Chapter Summary", drop "Ganita Manjari |Grade 9|" and the title head; 14/14 sections; row added by the ch-06 run) | iemh105 | 1–26 | 2026-12-14 |
| Class 9 Maths · ch-06 Measuring Space: Perimeter and Area (`maths`, start at "In Fig. 6.1, you see" (no N.1 Introduction; the opening sits beside the photo), end before "Chapter Summary", drop "Ganita Manjari |Grade 9|" and "Measuring Space: Perimeter and Area", no skips; unnumbered headings "C/D’s Adventurous Journey", "A Closer Look at a 400" and "Brahmagupta’s Formula for the Area" anchor sections; tested with the real `reflow()` via `scripts/bookmap.mjs --review`: 15/15 sections; no bookmap.json) | iemh106 | 1–36 | 2026-12-14 |
| Class 9 Maths · ch-07 The Mathematics of Maybe: Introduction to Probability (`maths`, start at "7.1 What is Probability?", end before "Chapter Summary", drop "Ganita Manjari | Grade 9" and "The Mathematics of Maybe: Introduction to", no skips; the boxes "GAMBLER’S FALLACY" and "Summarising, experimental probability is" anchor sections; tested with the real `reflow()` via `scripts/bookmap.mjs --review`: 12/12 sections; no bookmap.json) | iemh107 | 1–19 | 2026-12-14 |
| Class 9 Maths · ch-08 Predicting What Comes Next: Exploring Sequences and Progressions (`maths`, start at "8.1 Introduction to Sequences", end before "Chapter Summary", drop "Ganita Manjari | Grade 9" and "Predicting What Comes Next: Exploring", no skips; the box "Virahānka–Fibonacci sequence" and the paragraphs "As you already know, in the" and "The first known written mention" anchor sections; tested with the real `reflow()` via `scripts/bookmap.mjs --review`: 12/12 sections; no bookmap.json) | iemh108 | 1–23 | 2026-12-14 |
| Class 9 Maths · ch-09 Propositions and their Converses (Part II; `maths`, start at "Consider the following statement:" (no "9.1" heading: the chapter is one unnumbered run plus Exercise Set 9.1), end before "Chapter Summary", drop "Ganita Manjari | Grade 9" and "Propositions and their Converses", no skips; sections anchor on "Example 2:" … "Example 5:", "A Note" and "Exercise Set 9.1"; the Fig. label "X" of the second triangle reads as a lone heading; tested with the real `reflow()` via `scripts/bookmap.mjs --review`: 10/10 sections; no bookmap.json) | iemh201 | 1–7 | 2026-12-14 |
| Class 9 Maths · ch-10 How Quantities Combine: Understanding Data (Part II; `maths`, start at "10.1 Combining Things", end before "Chapter Summary", drop "Ganita Manjari | Grade 9" and "How Quantities Combine: Understanding Data", no skips; sections anchor on "10.1.1 Average of Averages", "Suppose we have two collections", "10.1.2 Mixtures", "Example 5:", "More generally, if n things", "10.1.3 Custom Weights", "10.2 Visualising and Interpreting Data", "Such a graph/chart is called", "10.2.2 An Alternative to Pie Chart", "What Can We Infer?"; chart tick labels and legends come through as short paragraphs (see the printed page for charts); tested with the real `reflow()` via `scripts/bookmap.mjs --review`: 10/10 sections; no bookmap.json) | iemh202 | 1–29 | 2026-12-14 |
| Class 9 Maths · ch-11 The World of Algorithms (Part II; `maths`, start at "These days the word", end before "Chapter Summary", drop "Ganita Manjari", "The World of Algorithms" and "The W orld of Algorithms" (pages 12–13 carry a later print run whose running heads extract with odd spacing), no skips; sections anchor on "11.1 Adding Numbers", "There is also an important", "The main advantage of this", "11.2 Greatest Common Divisor", "11.2.2 Finding the Greatest", "11.3 Data Structures", "11.3.1 Improving the Algorithm", "11.3.2 Analysing these Algorithms", "11.3.3 Euclid", "11.3.4", "The above modified algorithm", "A Pinch of History", "End - of" (small-caps heading); the 11.3.1 side example interleaves with the body line by line; tested with the real `reflow()` via `scripts/bookmap.mjs --review`: 13/13 sections; no bookmap.json) | iemh203 | 1–14 | 2026-12-15 |
| Class 9 Maths · ch-12 Quadrilaterals (Part II; `maths`, start at "Quadrilaterals, which we also", end before "Chapter Summary", drop "Ganita Manjari" (the "Quadrilaterals" running head is already removed by the reader, so it is not dropped: it would also eat the first sentence), no skips; sections anchor on "Imagine that tiling with", "12.1 What Exactly", "Convex Quadrilaterals", "12.2 Parallelograms", "We will now deduce", "Theorem 3 (converse", "Theorem 4 (converse", "Exercise Set 12.2", "12.3 Applications of", "12.3.1 An Important", "Read the statement of", "12.3.2 A Surprising", "We started this section", "12.4 Tiling the Plane", "End - of"; tested with the real `reflow()` via `scripts/bookmap.mjs --review`: 15/15 sections; no bookmap.json) | iemh204 | 1–34 | 2026-12-15 |
| Class 9 Maths · ch-13 Two Variables, One Line (Part II; `maths`, start at "In Chapter 2 of Ganita", end before "Chapter Summary", drop "Ganita Manjari" and "Two Variables, One Line", no skips; sections anchor on "13.1.1 Standard Form of", "13.2 Solution of Linear", "13.2.2 Geometric Visualisation of", "Exercise Set 13.2", "13.3 Slope-intercept form", "13.3.2 Slope-Intercept Form", "Let us further explore", "13.4. Pair of Linear", "13.5 Finding Solutions to", "Elimination Method", "Consider the linear equations", "13.6 Graphical Method for", "End - of" (small-caps heading) and "At a certain time, Jacob"; graph tick labels come through as short paragraphs and equations; tested with the real `reflow()` via `scripts/bookmap.mjs --review`: 15/15 sections; no bookmap.json) | iemh205 | 1–38 | 2026-12-15 |
| Class 9 Maths · ch-14 Math of Space: Surface Area and Volume (Part II; `maths`, pages 1–26 (pages 27–42 are graph paper and nets), start at "In the previous grade we", end before "Chapter Summary", drop "Ganita Manjari" and "Math of Space", no skips; sections anchor on "14.1 Cuboids and Cubes", "Volume measures the amount of", "Exercise Set 14.1", "Suppose a swimming pool is", "14.2 Right Circular Cylinder", "Exercise Set 14.2", "14.3 Cones", "What is the volume of", "14.4 Pyramidal Shapes", "14.5 Spheres and Hemispheres", "14.5.2 Hemisphere", "Exercise Set 14.4", "14.6.1 Guesstimates", "End - of" and "*13. Given a cube with"; tested with the real `reflow()` via `scripts/bookmap.mjs --review`: 16/16 sections; no bookmap.json) | iemh206 | 1–26 | 2026-12-15 |

Notes from the Kaveri run (9 Dec 2026, real PDFs from Niyaz's Drive, tested with the real `reflow()` and in the app at 390 px):
- A text with several *Check Your Understanding* boxes lists one skip per box, in order (Vitamin-M: to `II`, then to `III`).
- Interviews and plays: `"play": true` keeps speaker labels; a section anchor is then the first words of the speech, not the name.
- Units hold more than our chapters: *The Last Leaf* (iebe103), *Words* (iebe107) and all of iebe108 have no notes chapter yet, so no recipe.
- Still open (reader, not recipes): on a page where a recipe keeps under 300 characters the body size is not recomputed,
  so a few Twin Melodies speeches (p2, p6) show as headings; a picture that narrows the text (iebe104 p3) breaks paragraphs.

Next: notes chapters (and then recipes) for The Last Leaf, Words and Unit 8, if Niyaz wants them; then Class 12 subjects.

## Layout maps (bookmap.json, 10 Dec 2026)
A recipe says *where* the chapter is; a layout map says *what every box on the page is*. It is made once, here, from the
NCERT PDF and checked by eye, then the phone applies it to the student's own copy of the same file (same SHA-256):
Textbook and Mixed open at once, with NCERT's pictures, equations as crops of the page, and each heading tied to our
notes section. No NCERT text goes in the map (positions, kinds and our own headings only). Without a map, or for a
different printing of the PDF, the phone falls back to the recipe and its own guesses.
1. Write or check the recipe first (`book.json`, above). For a science or maths chapter add `"maths": true`.
2. `node scripts/bookmap.mjs /tmp/<code>.pdf content/class-<N>/<stream>/<subject>/<chapter> --review`
   prints a summary and draws every page with numbered boxes into `/tmp/bookmap/<code>/` (blue text, green picture,
   orange equation, purple table) plus `items.txt` (item, page, kind, first words; never committed).
3. Look at every page picture. Fix what is wrong, then run again with `--write`:
   - wrong notes section on a heading → add or fix a `sections` entry in the recipe (the map follows the recipe);
   - text read as paragraphs that is really a table, a margin panel or a labelled diagram → after `--write`, edit
     `bookmap.json`: replace those items with one `[page, x0, y0, x1, y1, "tab"]` or `"pic"` box (coordinates are the
     page in PDF points, y down; read them off the picture: pixels ÷ 1.6);
   - items in the wrong reading order → move them in `items`.
4. Set `"checked"` to today once you have looked at every page. The script never overwrites a checked map
   (`--force` to replace it). `build-index` validates the map and that every `notes` entry is a `##` heading.
5. Look at it on the phone: test server, add the PDF on the chapter's NCERT book button, open Textbook and Mixed.
Maps so far: Class 9 English prose-02, poem-02 (iebe102), prose-04, poem-04 (iebe104); made by the script, read back
exactly, pictures checked; not yet hand-checked. Science ch-07 (iesc107) was tried and needs a recipe with sections
and a hand check first (auto-matched sections were wrong; margin panels of Fig 7.10 split into icons).

## Reader changes
_The NCERT task (`status/ncert-queue.md`, step 6) may improve `reflow()` in `app/books.js` when a book's layout cannot be expressed in a recipe. One line per change: date · book family · what changed · how earlier recipes were checked._
- 2026-12-10 · Class 12 Physics (leph1xx; any maths/science book) · new recipe flag `"maths": true`: pieces of a printed equation ("4π", "q1 q2", "(1.3)") collapse into one *Equation (1.3)* line that opens the printed page; a page full of worked examples set smaller keeps the chapter's body size (body lines were becoming headings); a line with no word (∑, "E r( ) =") is never a heading; the symbol-font bullet ∑ becomes •. Every change is behind the flag, so earlier recipes (Kaveri) cannot change. Recipes for these books also `drop` the running heads ("Physics", "Electric Charges", "and Fields"), which sit just below the 10 % page edge. Known limits: Greek letters set in a symbol font (ε, π in some places) and exponents come out flat ("10–12"), so equations are best seen on the printed page. smoke: 111 pages, no errors.

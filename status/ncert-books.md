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

Next: the other Class 9 Kaveri units (iebe101, iebe103 … iebe108) once Niyaz attaches the PDFs; then Class 12 subjects.

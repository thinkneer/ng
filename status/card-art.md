# Card and figure art restyle (admin request, 17 Dec 2026)

Rules: CLAUDE.md §4c → *Card and figure art*.

## Scope
275 decks, about 3,000 cards. Formula cards (~780) stay `tex`. About 1,800 picture cards: ~1,150 own SVG, ~650 `ref: notes#…` (fixing the notes figure fixes the card too).

## Order (leaner plan, admin OK 17 Dec 2026)
1. Style agreed (17 Dec): pilot Class 12 English Elective story-01 (ring, caramel, double dream). Samples: animal cell plate, Pythagoras, Bastille (project files `scene-pictures/`).
2. Class 12 Physics, Chemistry, Biology, Maths (boards Feb), ~56 decks, done by 31 Dec: ready for the student test on 1 Jan 2027. The only deck redraw before the 10 Jan launch.
3. After launch (deferred 17 Dec): literature decks (English 9 and 12, Hindi 9, English Elective, ~56 decks).
4. After 10 Jan: Class 9–10 Science, Maths, Social Science; then HVAC, Feynman, AI, IELTS, Hindi Foundations.

## Per deck
- Look at every picture card on a 390 px phone (dark and light). Redo any that is a cartoon/icon, shows no idea, or ignores the deck colours. Keep ids.
- Pick the best viewing angle first (one frame that holds the whole idea); add a memory anchor where it helps, with a one-line note on the back if it is from a later time.
- A `ref:` card: improve the notes figure itself (pins of its `ng-figure` stay ≥ 20 units clear of labels).
- build-index 0 warnings, content-check 0 FAIL / WARN on the chapter; merge.

## Done
- english-elective story-01: serpent-ring, caramel, double-dream (PR #84–86).

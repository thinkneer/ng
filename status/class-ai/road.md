# The AI road: rules, recipe and progress

_Admin decisions, 22 Dec 2026 (Niyaz): "Having chapters for AI is quite silly. It must be a big road map and chapters and exercises and videos, like walking on a very long highway, milestone after milestone." · "Second mile not visible until first mile is done and next is requested." · "Start with set-up and all, no second milestone added now."_

Route `#/ai` (Career → AI), for every member. App: `app/road.js` (state, tested by `tests/road.mjs`), `app/views/road.js`. Picture and dive: `app/views/dive.js`, `content/class-ai/road/art/door.webp`.

## Rules
- **One milestone at a time, only on request.** `road.json` lists what is built and nothing else. Never name, count or hint at a coming milestone on any page, in a milestone's text or in search.
- A reader sees milestone n+1 only after passing n **and** tapping *Ask for the next milestone*. If it is not built, the admin's tap makes a request (class `ai`, subject `road`, chapter `mile-<n>`) for the requests run; members read that the road stops here for now.
- No percentages, streaks or points. A passed milestone says only what the reader can now do (`can`, starting with "I").
- The books `pursuit-ai` and `ng-llm` are hidden from the AI page, never removed. Reuse what they already teach.
- Visible to every member: nothing about the admin, his job or his files (CLAUDE.md §1h).

## Recipe for a milestone
1. **One idea**, small enough for one or two sittings, resting only on the milestones before it. Backbone: 1D (lines of numbers) → 2D (tables, a tiny GPT) → 3D (stacks, training) → agents and research.
2. `mile-<n>/mile.md` with exactly these headings (`###` inside them):
   - `## Watch`: one `ng-video`, clipped to about 3–8 minutes, plus one thing to write down while watching. Check title and channel with YouTube's oEmbed (WebFetch reaches it when the shell cannot).
   - `## Read`: one or two pages, the why before the what, one own SVG figure, ends with **In one breath:**.
   - `## On paper`: the idea worked by hand (trace, compute, predict what the code will do), with checks to tap.
   - `## Build`: Windows first, small parts, each with **It works when**. Code lines at most 33 characters so a 360 px phone shows them whole. Run every program before commit. Fold-outs for *When it goes wrong* and *On a Mac instead?*. Recheck install steps on the official sites.
   - `## Gate`: at least 3 lines `- [ ] …`, each something the reader did without the page; the last one is explained by hand on paper. All ticked = passed.
3. Every 5 or 6 milestones a bigger stop: something real is built.
4. Nothing to draw: **one picture serves every milestone** (Niyaz, 26 Dec 2026: "This looks great and simple but matrix live codes in present page is great so that would be integrated … like Mandelbrot zoom and different levels may show different colors"). `app/views/dive.js` recolours it, one colour per step: Watch green, Read teal, On paper blue, Build violet, Gate gold. A tap or a pinch flies through the door into the next step; a new milestone adds its five levels after the last gate by itself. The dive ends at the last level the reader has and never hints at what comes after. The code falls only where the picture is dark, settles after 40 seconds, and readers who ask for reduced motion get a plain change of colour. A night scene in both light and dark mode; no film picture, name, logo or lettering, and no film character named in the app.
5. `node scripts/build-index.mjs`, `node tests/road.mjs`, phone pictures of the five steps in light and dark, `CACHE_VERSION` only when app files change.

## Done
- **22 Dec 2026 · Milestone 1 · Set up your workshop**: Python, VS Code, git; first line, first test (`count`), first commit. Drawn from Lecture 1 of `ng-llm`, with today's Python install manager (python.org made it the main Windows download; Lecture 1 still describes the older installer). The tokenizer of Lecture 1 is not in it.
- **24 Dec 2026 · The road redrawn**: falling code, the room, the traveller, the far city and its door of light replace the village scenery; the AI pages turn green.

- **26 Dec 2026 · The picture and the dive**: the admin's own picture (a glass path to a door of light) replaces the drawn road, which he found not futuristic; the falling code is live inside it, and the reader flies through the door, one colour per step.

## Next
**Order approved by the admin, 24 Dec 2026** (one milestone a week, nine before late February). Still built one at a time, only when the admin has passed the last one and asks (`mile-<n>`). This list stays here: never show, name or count it in the app.

| Milestone | Idea | Gate |
| --- | --- | --- |
| 2 | Text as a line of numbers: the Python basics it needs, and a tokenizer (reuse `ng-llm` Lecture 1) | Any text goes to numbers and back unchanged |
| 3 | Counting what comes next: probability, Bayes, a bigram model | The counting model writes its first gibberish |
| 4 | Vectors and matrices: dot product, rank, SVD | Multiply, project and find rank by hand, then check in NumPy |
| 5 | Learning by going downhill: slopes, gradient descent | The fitted line matches the exact answer |
| 6 | Yes or no: logistic regression, softmax, precision and recall | Explain a confusion matrix on paper |
| 7 | Finding groups: K-means, PCA, regularisation | Plot the groups and defend the number chosen |
| 8 | A neural network by hand: backpropagation | Hand-worked gradients match the code |
| 9 | The same network in PyTorch | Accuracy and loss curves saved, each bend explained |

Milestones 2 and 3 are the lightest and assume no Python. Maths and code grow from the milestone before, never from an outside course. After 9, the order follows the admin's live study and is added here when it is known.

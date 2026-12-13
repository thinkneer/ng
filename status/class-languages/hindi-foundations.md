# Language Foundations · हिन्दी भाषा की नींव — status

_A class for any reader (admin request, 12 Dec 2026: "in language first and foremost shall be grammar and language introduction … a timeline/road map would be great help to understand where I have reached"). Class id `languages`, name "Language Foundations", stream `general`, subject `hindi-foundations`, route `#/languages/hindi-foundations`. Not CBSE, no exam: **depth-first** like HVAC and Feynman (CLAUDE.md §1e, §1f). English (`english-foundations`) comes later and is listed as coming soon._

## Where it shows
- Home → *Read for its own sake* → **Language Foundations** (not in the *After Class 12* grid: it is for every class).
- Library → हिन्दी tab → card **पहले भाषा की नींव** at the top, straight to the roadmap.
- The roadmap (`roadmap.json`, `"lang": "hi"`) shows **where you have reached**: a stage is done when every written chapter in it has its L tick (Must know / Problems tab → Progress); the first unfinished stage says *आप यहाँ हैं*, with a bar at the top. Every stage links to Hindi Library works that show the idea in use.

## Rules for this book
- Everything a reader sees is in Hindi; code ids, keys, file names and the six Must-know headings stay in English (the site parses them).
- Sections end with `**एक साँस में:**` (the app reads it like *In one breath*).
- Worked answers (depth-first, in Hindi): `**तरीका:**` → working → `<mark>` key line → `:::tip पूरे उत्तर में ये बातें हों` → `**यहाँ चूक होती है:**` → `**आगे सोचिए:**` on deep problems. No minutes, marks or exam talk. content-check accepts these Hindi labels.
- Questions: ids `hf-<NN>-qNN`, label `Usage-style`, 24 a chapter as a ladder (6 checks → 8 reason-it-out → 6 la5 + 4 case). First-principles ones carry `"topic": "First principles: …"`.
- Our own examples and our own lines only. Lines of poetry: our own, or a short line from a poet long out of copyright (Kabir, Tulsi, Sur, Rahim…), credited. Never a protected poem's lines (Dinkar, Bachchan, Mahadevi…): link the Library work instead.
- Facts to recheck before editing: spelling rules follow the Central Hindi Directorate's standard (हिंदी preferred to हिन्दी; both shown); Article 343, 14 Sept 1949, Eighth Schedule = 22 languages; Census 2011 ≈ 52.8 crore Hindi mother-tongue speakers.
- Dictionary: Latin ids, Devanagari `word`, sense `subject: "hindi-foundations"`, `classes: ["languages"]`; link as `[[शब्द|latin-id]]`.

## Book plan (17 chapters, 6 steps)
| Step | Ch | Title | State |
|---|---|---|---|
| 1 वर्ण और ध्वनि | 1 | भाषा, बोली और लिपि | ✓ 12 Dec |
| | 2 | वर्णमाला: स्वर और व्यंजन | ✓ 12 Dec |
| | 3 | मात्रा, संयुक्ताक्षर और उच्चारण | ✓ 12 Dec |
| 2 शब्द | 4 | संधि | ✓ 12 Dec |
| | 5 | समास | ✓ 12 Dec |
| | 6 | उपसर्ग और प्रत्यय | ✓ 12 Dec |
| | 7 | शब्द-भंडार: स्रोत और अर्थ (तत्सम, तद्भव, पर्यायवाची, विलोम) | ✓ 12 Dec |
| 3 व्याकरण के नियम | 8 | संज्ञा, सर्वनाम और विशेषण | next |
| | 9 | लिंग, वचन और कारक | |
| | 10 | क्रिया, काल और वाच्य | |
| | 11 | अव्यय | |
| 4 वाक्य | 12 | वाक्य: अंग और भेद | |
| | 13 | विराम चिह्न और वाक्य-शुद्धि | |
| 5 शैली | 14 | मुहावरे और लोकोक्तियाँ | |
| | 15 | अलंकार | |
| 6 काव्य-शिल्प | 16 | छंद | |
| | 17 | रस (वीर, शृंगार, करुण… with Library examples) | |

## Done
- 12 Dec 2026, batch 1: class and app support (router, auth, data, schemas, migration `013_languages_class.sql`, smoke routes), Hindi roadmap with "where you have reached", Library and Home entry points; Step 1 complete: ch-01–03 with notes (≈1 750–1 850 words each), Must know, नियम-सार, 24 problems and 10–12 cards each; 35 Dictionary entries. build-index 0 warnings; content-check 0 FAIL / 0 WARN.
- 12 Dec 2026, batch 2: Step 2 complete: ch-04 संधि, ch-05 समास, ch-06 उपसर्ग और प्रत्यय, ch-07 शब्द-भंडार, each with notes, Must know, नियम-सार, 24 problems and 11–12 cards; 62 more Dictionary entries (संधि and समास types, उपसर्ग, प्रत्यय, धातु, तत्सम, तद्भव, पर्यायवाची…). Some already link ahead (संज्ञा, क्रिया, विशेषण, अव्यय): ch-08 and ch-11 can reuse them. Quoted lines: Kabir, Rahim, Tulsi only. build-index 0 warnings; content-check 0 FAIL / 0 WARN.

## What's next
- Step 3 (ch-08 संज्ञा-सर्वनाम-विशेषण, ch-09 लिंग-वचन-कारक, ch-10 क्रिया-काल-वाच्य, ch-11 अव्यय), then steps 4–6 in order, one step a batch.
- When ch-15 अलंकार and ch-16–17 छंद/रस are written, add `lines` notes in `data/library.json` that point back to them where a Library line shows the device.
- English foundations: same plan, after the Hindi book is through step 3 or when the admin asks.

# Class 9 · Hindi — status

_School annual exam (no board exam in Class 9), set by the school on the CBSE syllabus; internal assessment 20. Syllabus 2026–27. Live since 15 Dec 2026 (setup + ch-01 by the hourly NCERT run)._

## Book (contents checked 8 Dec 2026 against the PDF)
**New NCERT book from 2026–27: *गंगा*, कक्षा 9 के लिए हिंदी की पाठ्यपुस्तक** (first edition March 2026). 12 lessons: गद्य खंड (7) and काव्य खंड (5). The two "साथ-साथ पढ़ें" pieces (extra reading) and the "भाषा संगम" page are not covered. It replaces the old Class 9 Hindi books (क्षितिज, कृतिका, स्पर्श, संचयन); list them in `subject.json → not_in_syllabus`.

| Our id | पाठ | विधा · रचनाकार | Drive file |
|---|---|---|---|
| ch-01 | दो बैलों की कथा | कहानी · प्रेमचंद | ihga101 |
| ch-02 | क्या लिखूँ? | निबंध · पदुमलाल पुन्नालाल बख्शी | ihga102 |
| ch-03 | संवादहीन | कहानी · शेखर जोशी | ihga103 |
| ch-04 | ऐसी भी बातें होती हैं (लता मंगेशकर से साक्षात्कार) | साक्षात्कार · यतींद्र मिश्र | ihga104 |
| ch-05 | आखिरी चट्टान तक | यात्रा-वृत्तांत · मोहन राकेश | ihga105 |
| ch-06 | रीढ़ की हड्डी | एकांकी · जगदीशचंद्र माथुर | ihga106 |
| ch-07 | मैं और मेरा देश | निबंध · कन्हैयालाल मिश्र 'प्रभाकर' | ihga107 |
| ch-08 | पद | रैदास | ihga108 |
| ch-09 | राम-लक्ष्मण-परशुराम संवाद | तुलसीदास | ihga109 |
| ch-10 | भारति, जय, विजयकरे! | सूर्यकांत त्रिपाठी 'निराला' | ihga110 |
| ch-11 | झाँसी की रानी | सुभद्रा कुमारी चौहान | ihga111 |
| ch-12 | घर की याद | भवानीप्रसाद मिश्र | ihga112 |

(Titles transcribed from the PDF's contents page, whose Hindi text layer is partly garbled: confirm spellings against the chapter files in the first run.)

## Setup (done 15 Dec 2026)
- `data/classes.json`: Class 9 `hindi` → `live`. **Course:** published 2026-27 summaries call the Class 9 Hindi courses **R1 and R2** (no longer A/B) and give no code; both use *गंगा*. No `code` in `subject.json` until cbseacademic.nic.in is checked (the curriculum PDF was not reached from the run).
- `subject.json`: units `gadya` गद्य खंड (ch-01–07) and `kavya` काव्य खंड (ch-08–12), both in marks group `lit` (30); `not_in_syllabus` lists the old books and the self-reading pieces. Later व्याकरण and लेखन units only when the admin asks.
- `data/patterns/class-9/hindi.json`: provisional, 80 marks = अपठित बोध 14 · व्यावहारिक व्याकरण 16 · पाठ्यपुस्तक 30 · रचनात्मक लेखन 20 (+ internal 20), from published summaries (one summary gives R1 reading as 10: recheck). No count × marks grid, so exam mode uses fixed papers only (none yet), like English.
- `timeline.json` started (5 events for ch-01). **Needs one public-domain picture** (build-index warns): Wikimedia answered 429 all run; the chosen file is *Bullock cart – Page 148 – History of India Vol 1 (1906).jpg* (PD-old-70-1923) on Commons: fetch a standard thumbnail size (500px) next run.

## Conventions
- **Everything a student reads is in Hindi** (CLAUDE.md §2: language subjects are written in that language): notes, Must know, questions, model answers, cards. Code ids, keys and file names stay in English.
- Follow the English Kaveri model (`content/class-9/general/english/prose-01`, `poem-01`) adapted to Hindi exams: पाठ का सार, लेखक/कवि परिचय (two or three lines), भाग-वार व्याख्या, पात्र-चित्रण, विधा की विशेषताएँ (कहानी, निबंध, साक्षात्कार, यात्रा-वृत्तांत, एकांकी), poems: भावार्थ in our own words, काव्य-सौंदर्य (अलंकार, रस, छंद, भाषा), "भाषा से संवाद" (the lesson's grammar: उपसर्ग, प्रत्यय, समास, विशेषण, क्रिया…) and one लेखन skill per lesson.
- Notes headings and labels in Hindi: section summary **एक साँस में:** (the app reads it like *In one breath*), opening box `:::tip पहले से क्या जानना ज़रूरी है`, quick checks titled "जल्दी जाँचिए: …". `mustknow.md` keeps the six **English** headings (the site parses them); lines and boxes in Hindi. Model answers: `*कितना लिखें: 40–60 शब्द · 4 मिनट*`, `:::tip उत्तर में ये बातें ज़रूर हों`, `**अंक कटते हैं जब** …` (content-check accepts these since 15 Dec 2026).
- Questions: ids `hin9-<chapter>-qNN`, label `NCERT-based`, 25 per lesson like English (10 MCQ, 3 गद्यांश/काव्यांश-based `case` of 5 × 1 described in our words, 4 × 2, 5 × 3, 3 × 5) with Hindi answer-script model answers (शब्द-सीमा line, `:::tip उत्तर में ये बातें ज़रूर हों`, **अंक कटते हैं जब** …).
- **Copyright:** Premchand (d. 1936), Raidas, Tulsidas, Nirala (d. 1961) and Subhadra Kumari Chauhan (d. 1948) are out of copyright in India: a famous line or doha may be quoted as a great line (`full_line: true`). Bakhshi, Shekhar Joshi, Yatindra Mishra, Mohan Rakesh, Jagdishchandra Mathur, Prabhakar and Bhawaniprasad Mishra are still in copyright: key phrases of at most 8 words only. Never reproduce a whole pad, chaupai block or stanza.
- **Dictionary links in Hindi:** entry ids must be lower-case Latin, so always write `[[हिंदी शब्द|latin-id]]` (e.g. `[[उपसर्ग|upsarg]]`); a link without the `|id` part breaks the build. The entry's `word` is in Devanagari, the meaning and example in Hindi, sense `subject: "hindi"`, `classes: ["9"]`, file by the id's first letter.

## Done
- **Setup (15 Dec 2026):** see above.
- **ch-01 दो बैलों की कथा (प्रेमचंद), 15 Dec 2026:** all six files, written in Hindi. 15 sections (कहानी एक नज़र में; लेखक परिचय; भाग 1–5 one per part of the story as the book numbers them; हीरा और मोती; स्वतंत्रता आंदोलन; कहानी की कला; पशुओं के लिए कानून; मुहावरे; डायरी और समाचार; उत्तर लिखने से पहले). Every exercise heading of the book is covered by a section, quick check or question in our own words: मेरे उत्तर मेरे तर्क (MCQs), मेरी समझ मेरे विचार (sa3/vsa2), मेरी कल्पना (गधे, लड़की), कहानी की पड़ताल, कहानी का सौंदर्य (chitratmakta, samvad, virodhabhas, vyangya, atishayokti fill), कहानी का समय और समाज (symbol fill with our own sentences), पशुओं के लिए कानून (+ thanadhyaksh letter as la5), हमारी धरोहर (नीति के कथन), अलग-अलग और साथ-साथ (Hira vs Moti compare), मार्ग खोजेंगे कैसे (not covered beyond a line), लेखन (डायरी as la5, समाचार format), मुहावरे (10 with meanings and our sentences). Blocks: ng-steps (five parts, our own strip), our own साँड़-योजना figure, ng-compare, 6 ng-fill, 4 ng-explain, 3 ng-mnemonic (भागे-बँधे-भटके-बंद-बिके; हीरा = होश, मोती = जोश; five themes), ng-steps for diary/news formats, 2 videos. **Innovation:** a "law behind the story" section (Cattle Trespass Act 1871 → काँजीहौस and नीलामी; Prevention of Cruelty to Animals Act 1960) and the subject's big-ideas timeline (5 events). 25 questions (10 mcq, 3 case 5 × 1 described in our words, 4 vsa2, 5 sa3, 3 la5: character comparison, diary as Hira, complaint letter), 9 cards, 19 dictionary entries (17 words/terms with `subject: hindi` + 2 great lines as full lines: गिरे हुए बैरी पर…, जोर तो मारता ही जाऊँगा…), 21 links. **Videos:** 2 for everyone, both NCERT OFFICIAL and printed in the book's own link list (*Do Bailon Ki Katha*, *Premchand Ka Bachpan…*); the book's third link (*कथा सम्राट प्रेमचंद*) has a misprinted id and was left out. **X:** none (search found no credible post). **Recipe:** `book.json` ihga101, pages 4–15, running heads dropped; no sections (see `status/ncert-books.md`: pdf.js garbles this book's Devanagari font). Readings taken: the दढ़ियल's purpose is taught as "the story hints, never says"; the girl's shout is taught as cleverness to avoid suspicion; the story's date is given as c. 1931 (first printing not confirmed by a source). **Full text:** not yet: the story is free in India (Premchand d. 1936) but was published c. 1931, so it is free in the US only from 1 January 2027 (the Library already says so); a run after that date can add `fulltext.md` (§4f collector's edition).

## Corrections
- none yet

## What's next (in this order)
1. ch-02 क्या लिखूँ? (Bakhshi, in copyright: key phrases only), then ch-03 … ch-12 in book order, one per run.
2. Timeline picture (see Setup) and, after 1 Jan 2027, the ch-01 full text.

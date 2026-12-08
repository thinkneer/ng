# Class 9 · Hindi — status

_School annual exam (no board exam in Class 9), set by the school on the CBSE syllabus; internal assessment 20. Syllabus 2026–27. Not started yet: the scheduled Class 9 run sets the subject up and writes ch-01 after Social Science (see `status/class-9/roadmap.md`)._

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

## Setup to do in the first run
- `data/classes.json`: Class 9 `hindi` → `live`; check on cbseacademic.nic.in which Hindi course and code use *गंगा* in 2026–27 (Hindi A 002 / Hindi B 085, or a new single course) and note it here.
- `subject.json`: units गद्य खंड (ch-01–07) and काव्य खंड (ch-08–12), plus later व्याकरण and लेखन units when the admin asks; marks provisional.
- `data/patterns/class-9/hindi.json`: provisional (अपठित गद्यांश/काव्यांश, व्याकरण, पाठ्यपुस्तक, लेखन), source marked provisional; Hindi uses fixed papers in exam mode, like English.

## Conventions
- **Everything a student reads is in Hindi** (CLAUDE.md §2: language subjects are written in that language): notes, Must know, questions, model answers, cards. Code ids, keys and file names stay in English.
- Follow the English Kaveri model (`content/class-9/general/english/prose-01`, `poem-01`) adapted to Hindi exams: पाठ का सार, लेखक/कवि परिचय (two or three lines), भाग-वार व्याख्या, पात्र-चित्रण, विधा की विशेषताएँ (कहानी, निबंध, साक्षात्कार, यात्रा-वृत्तांत, एकांकी), poems: भावार्थ in our own words, काव्य-सौंदर्य (अलंकार, रस, छंद, भाषा), "भाषा से संवाद" (the lesson's grammar: उपसर्ग, प्रत्यय, समास, विशेषण, क्रिया…) and one लेखन skill per lesson.
- Questions: ids `hin9-<chapter>-qNN`, label `NCERT-based`, 25 per lesson like English (10 MCQ, 3 गद्यांश/काव्यांश-based `case` of 5 × 1 described in our words, 4 × 2, 5 × 3, 3 × 5) with Hindi answer-script model answers (शब्द-सीमा line, `:::tip उत्तर में ये बातें ज़रूर हों`, **अंक कटते हैं जब** …).
- **Copyright:** Premchand (d. 1936), Raidas, Tulsidas, Nirala (d. 1961) and Subhadra Kumari Chauhan (d. 1948) are out of copyright in India: a famous line or doha may be quoted as a great line (`full_line: true`). Bakhshi, Shekhar Joshi, Yatindra Mishra, Mohan Rakesh, Jagdishchandra Mathur, Prabhakar and Bhawaniprasad Mishra are still in copyright: key phrases of at most 8 words only. Never reproduce a whole pad, chaupai block or stanza.
- **Dictionary links in Hindi:** entry ids must be lower-case Latin, so always write `[[हिंदी शब्द|latin-id]]` (e.g. `[[उपसर्ग|upsarg]]`); a link without the `|id` part breaks the build. The entry's `word` is in Devanagari, the meaning and example in Hindi, sense `subject: "hindi"`, `classes: ["9"]`, file by the id's first letter.

## Done
- nothing yet

## Corrections
- none yet

## What's next (in this order)
1. Setup + ch-01 दो बैलों की कथा
2. ch-02 … ch-12 in book order, one per run.

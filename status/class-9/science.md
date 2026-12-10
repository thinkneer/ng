# Class 9 · Science — status

_School annual exam (no board exam in Class 9): theory 80, 3 hours, set by the school on the CBSE syllabus; internal assessment 20 (practicals and lab work, as the school sets). Syllabus 2026–27. Moved to the front of the queue on 10 Dec 2026 (school exam 11 Dec covers ch-07 to ch-13): setup + ch-07 first (see `status/class-9/roadmap.md`)._

## Book (contents checked 8 Dec 2026 against the PDF)
**New NCERT book from 2026–27: *Exploration*, Textbook of Science for Grade 9** (first edition April 2026), 13 chapters integrating physics, chemistry, biology and earth science. It replaces the old Class 9 *Science* book; put the old book in `subject.json → not_in_syllabus`.

| Our id | Chapter | Strand | Drive file |
|---|---|---|---|
| ch-01 | Exploration: Entering the World of Secondary Science | Nature of science | iesc101 |
| ch-02 | Cell: The Building Block of Life | Biology | iesc102 |
| ch-03 | Tissues in Action | Biology | iesc103 |
| ch-04 | Describing Motion Around Us | Physics | iesc104 |
| ch-05 | Exploring Mixtures and their Separation | Chemistry | iesc105 |
| ch-06 | How Forces Affect Motion | Physics | iesc106 |
| ch-07 | Work, Energy, and Simple Machines | Physics | iesc107 |
| ch-08 | Journey Inside the Atom | Chemistry | iesc108 |
| ch-09 | Atomic Foundations of Matter | Chemistry | iesc109 |
| ch-10 | Sound Waves: Characteristics and Applications | Physics | iesc110 |
| ch-11 | Reproduction: How Life Continues | Biology | iesc111 |
| ch-12 | Patterns in Life: Diversity and Classification | Biology | iesc112 |
| ch-13 | Earth as a System: Energy, Matter, and Life | Earth science | iesc113 |

The science PDFs are large (6–15 MB) and figure-heavy: read the text with `read_file_content`; if it comes back thin, `download_file_content` and `pdftotext`. Draw every diagram ourselves.

## Setup to do in the first run
- `data/classes.json`: Class 9 `science` → `live`, code `086`.
- `subject.json` (stream `general`, theory 80, internal 20, 180 min), units by strand: Nature of science (ch-01), Biology (ch-02, 03, 11, 12), Physics (ch-04, 06, 07, 10), Chemistry (ch-05, 08, 09), Earth science (ch-13). Marks provisional (CBSE weightage for the new book not published when written; check cbseacademic.nic.in). `internal_note`: practical work and lab record, the book's activities done as experiments.
- `data/patterns/class-9/science.json`: provisional 80-mark school pattern (MCQ incl. A–R, 2-, 3-, 5-mark, case studies), source marked provisional.

## Conventions
- Question ids `sci9-<chapter>-qNN`; label `NCERT-based`; about 25 per chapter, warm-up → exam level → harder, every type in the pattern; compute every number with a script first.
- Adapt per strand (CLAUDE.md §2): physics chapters numerical (`ng-numerical`, `ng-graph` for motion graphs and sound waves, `ng-derive` for the equations of motion); chemistry diagram-and-memory plus numericals where the book has them (atomic structure, mole ideas if present); biology diagram-and-memory (labelled cell and tissue figures as `ng-figure` + `ng-draw`, processes as `ng-steps`).
- Each chapter: one **"In the lab"** section for the book's key activity done as an experiment (aim, materials, method, observation table, result, precautions) for internal marks and practical questions.
- Dictionary links (§4e): 20–25 science terms per chapter (`kind: "term"`, sense `subject: "science"`, `classes: ["9"]`). Reuse and extend Class 12 entries where they exist (add a Class 9 sense in simpler words rather than a new entry).
- `:::tip You need from earlier` names Grade 6–8 *Curiosity* ideas (the book itself points to them).

## Done
- **Setup (10 Dec 2026):** `data/classes.json` Science live (code 086); `subject.json` with all 13 chapters in strand units (Nature of science 0, Biology 24, Physics 24, Chemistry 20, Earth science 12: placeholders); provisional 80-mark pattern `data/patterns/class-9/science.json` (A 20×1 incl. 4 A–R, B 6×2, C 7×3, D 3×5, E 3×4 case).
- **ch-07 Work, Energy, and Simple Machines (10 Dec 2026):** 13 sections in book order (work by a constant force + area under F–s graph; zero/positive/negative work; energy and the work-energy theorem; forms of energy; kinetic energy with derivation; potential energy incl. elastic and system PE, mgh; conservation of mechanical energy with free fall, pendulum, slide and escape ramp; power, watt, hp; simple machines, MA, pulley; inclined plane; lever, law of the lever, three classes; In the lab: law of the lever (beam balance); machines do not make energy, gharat, perpetual motion). Blocks: 7 ng-numerical, ng-graph (KE vs v), ng-derive (KE), 2 ng-figure (pendulum, lever) + 2 ng-draw, ng-steps (gharat), ng-compare, 5 ng-fill, 2 ng-explain, 2 ng-mnemonic; 2 plain figures + F–s graph figure. 26 questions (9 MCQ, 3 A–R, 5 vsa2, 5 sa3, 2 la5, 2 case), 11 cards, 20 new dictionary terms + a science sense on perpetual-motion-machine. Book enrichment boxes (Ready to Go Beyond) are covered briefly where they help (movable pulleys, energy transfer by heat/radiation).
- **ch-09 Atomic Foundations of Matter (10 Dec 2026):** 11 sections in book order (mass in physical and chemical changes; law of conservation of mass; law of constant proportions incl. cinnabar; Dalton's atomic theory; how atoms combine; covalent bonds H₂, Cl₂, O₂, HCl, H₂O and naming with prefixes; ionic bonds, ions, NaCl crystal, naming, ion table; writing formulae by criss-cross; ionic vs covalent properties; In the lab: conservation of mass in a closed flask; molecular and formula unit mass + nuclear energy note). Blocks: 2 ng-numerical, ng-figure (water dot-and-cross) + ng-draw, 3 ng-steps (Dalton, NaCl with drawing, criss-cross), ng-compare, 7 ng-fill, 3 ng-explain, 3 ng-mnemonic; 3 plain figures (open vs closed flask, NaCl lattice, criss-cross). 26 questions (9 MCQ, 3 A–R, 5 vsa2, 5 sa3, 2 la5, 2 case), 10 cards, 16 new dictionary terms + links to atom, molecule, ion, precipitate and a science sense on crystal-lattice.
- **ch-11 Reproduction: How Life Continues (10 Dec 2026):** 14 sections in book order (vegetative propagation; cutting, grafting, layering, tissue culture; budding and spores, mitosis, clones; meiosis, chromosomes, variation; the flower; pollination, pollinators, pollen-to-seed data; fertilisation, seed and fruit, plant breeding; animals: external/internal fertilisation, yolk, larva, metamorphosis; human reproductive systems; ovulation, menstrual cycle, hygiene, XX/XY; pregnancy, birth, care, IVF; growing up responsibly: STIs, contraception, law on prenatal sex determination; In the lab: is pollination needed for fruit? (pea bagging)). Blocks: 2 ng-numerical, 2 ng-figure (flower LS, female system) + ng-draw, 3 ng-steps (fertilisation with drawing, sperm path, trimesters), 6 ng-compare, 10 ng-fill, 3 ng-explain, 3 ng-mnemonic; 1 plain figure (budding). Male system described in words and as steps (no drawing yet: add one in a later pass). 26 questions (9 MCQ, 3 A–R, 5 vsa2, 5 sa3, 2 la5, 2 case), 11 cards, 24 new dictionary terms.
- **ch-08 Journey Inside the Atom (10 Dec 2026):** 13 sections in book order (roots: Kanada, Democritus, Dalton; electron and Thomson's model; gold foil and Rutherford's nucleus; limits of Rutherford, the proton; Bohr's model; the neutron; symbols of elements; atomic number and mass number; filling shells, 2n²; valency; isotopes, uses, average atomic mass; isobars, Bhabha; In the lab: building Bohr models). Blocks: 4 ng-numerical, 1 ng-figure (Bohr model of sodium) + ng-draw, 1 ng-steps (gold foil), 2 ng-compare, 7 ng-fill, 2 ng-explain, 2 ng-mnemonic; 1 plain figure (Thomson). 28 questions (12 MCQ, 3 A–R, 5 vsa2, 4 sa3, 2 la5, 2 case), 12 cards, 10 new dictionary terms plus a science sense on nucleus.
- **ch-10 Sound Waves: Characteristics and Applications (10 Dec 2026, NCERT task lane B):** 13 sections in book order (production: vibrations, sources, vocal cords, tuning fork; medium and the vacuum bell jar; compressions and rarefactions with the slinky and piston, longitudinal and mechanical waves, spherical waves, transverse waves and sonic boom; sound carries energy, microphone and speaker; density–distance graph; wavelength, frequency, time period, ν = 1/T, Sa–Re–Ga activity; amplitude and intensity; speed of sound, v = λν, media and temperature; pitch, loudness, decibels, noise, audible range, timbre, octave, C. V. Raman, the ear; reflection and echo, 17 m; reverberation, hall design, Gol Gumbaz; infrasound and ultrasound uses, echolocation, sonar; In the lab: speed of sound outdoors by the balloon-burst method). **Innovation:** a living graph (`ng-graph` wave-live: drag frequency, amplitude and air speed and watch the wavelength change at fixed speed) plus a 4-step piston animation (`ng-steps`) where one yellow particle only jiggles while C and R travel. Blocks: 5 ng-numerical, ng-graph, ng-steps, 2 ng-figure (bell jar, density graph) + 2 ng-draw, 2 ng-compare, 6 ng-fill, 3 ng-explain, 3 ng-mnemonic; 1 plain figure (sonar); 4 side notes (lightning 3 s/km rule, sonic boom, the ear, sound as a research tool). 26 questions (9 MCQ, 3 A–R, 5 vsa2, 5 sa3, 2 la5, 2 case; numbers changed from the book's exercises), 12 cards, 20 new dictionary terms + Class 9 science senses on frequency and wavelength (22 linked in notes; sonic-boom sits in a side note, so it is in the Dictionary but not linked). Recipe `book.json` (iesc110, `maths`): the PDF is over the Drive connector's 10 MB download limit, so anchors were checked against the Drive text extract only, not run through `reflow()`; page range 1–24 is an estimate (printed pp. 185–207). Recheck with the real PDF in the app when a student or Niyaz adds it.

## Corrections
- none yet

## Claimed

## What's next (in this order)
Unit Test 2 chapters (ch-07, 09, 11) are done.
1. ch-12, ch-13, one per run (ch-10 done 10 Dec)
2. ch-01 … ch-06 in book order.
3. Later pass: a drawn male reproductive system figure for ch-11.
4. ch-10 recipe: run `reflow()` on the real iesc110 PDF and fix the page range and anchors.

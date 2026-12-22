# ng — free CBSE study app, Classes 9–12

**Live:** https://thinkneer.github.io/ng

A free study app for CBSE school and board exams, Classes 9–12, any stream and subject, for members the admin approves. The idea: **learn on the phone, practise on paper.** The app teaches, tests and plans; students draw, derive, solve and write answers by hand, the way exams are marked.

What is live is in `data/classes.json`; other classes and subjects show as "Coming soon". New chapters are written on request.

Home shows **one next task** and three doors:
- **School**: Classes 9–12, subject by subject.
- **Library**: stories, poems, whole books and big ideas in English and Hindi, a Dictionary, and *Language Foundations*.
- **Career**: books for what comes after school (AI, Economics, the Feynman Lectures, IELTS), read in depth.

A chapter opens one step at a time, and nothing in Classes 9–12 is locked (*Show everything* shows it all at once):
1. **Read**: the chapter explained, with diagrams to label, graphs to move, and a short video only where moving pictures teach better.
2. **Cards**: its pictures, formulas and must-know lines, one at a time.
3. **Paper**: up to six tasks with a pen (draw, derive, solve, write), each with a hint and a model answer to check against; prints as an A4 worksheet.

Then the chapter is done and its extras open: true stories, big ideas, sheets to print. A few of its lines come back each day in **one small pile**, at most 20, which ends with *Done for today*.

Also there when wanted: formula sheets, more practice by question type, a timetable that plans the week, timed 3-hour papers on the CBSE pattern (questions on the phone, answers on paper), days left to each paper, and a distraction-free reader with text size and paper colours. No feeds, points, badges or streaks.

Install it on your phone (Share → Add to Home Screen on iPhone; "Install app" on Android/Chrome). It works offline once opened.

## Honest notes
- **Stars are estimates**, not counts. "PYQ (year)" is used only when verified; otherwise "PYQ-style".
- **Syllabus:** the current rationalised CBSE syllabus for each class and year. Deleted topics are left out or marked "not in boards" / "not in syllabus". School-year (Class 9, 11) paper patterns are provisional until CBSE publishes one. Always confirm with cbseacademic.nic.in.
- **Dates:** board dates come from the CBSE date sheet (`data/exams/class-<N>-<year>.json`, with the date they were last checked). Recheck on cbse.gov.in.
- **No copyrighted text here.** No NCERT paragraphs, poems, prose, sample papers or marking schemes. We link to ncert.nic.in and cbseacademic.nic.in; everything here is our own notes, summaries and original questions.

## Membership and privacy (please read)
- The app is **members-only**: join with a nickname, an email and a password; the admin approves each member by hand.
- **What is stored where:**
  - Sign-in email and password: only in Supabase Auth (the sign-in service). The app never shows the email; the admin can see it in Supabase only to help with sign-in.
  - Nickname, role, class and approval status: in the Supabase database (`profiles`). Other members see nickname and role only.
  - Study data (highlights, notes, recall schedule, practice, mistakes, chapters done, papers, marks): on the device. Export from Progress to move devices.
  - A progress summary (papers and marks, timetable sessions, chapters read and done, lines learnt, mistakes, study minutes): in the database, seen only by the member, their teachers and the admin. Never highlights or notes.
- We never ask for real names, phone numbers, schools, cities or photos. Use a nickname, not your real name. Don't reuse a password from anywhere else. Photos of answer sheets sent for marking are used only to mark them and are never saved.
- The study content is public in this repo, so sign-in controls who uses the app; it is not a vault. The site asks search engines not to index it.

## Requests
Members ask for a topic, a chapter or report a mistake by messaging the admin. Students never need a GitHub account.

## For contributors / maintainers
- Content is Markdown + JSON under `content/`; the app is a fixed shell. Adding content never means editing app code. See `CLAUDE.md`.
- `node scripts/build-index.mjs` validates every JSON file against `schemas/` and writes `data/index.json`. It runs in CI on every push.
- `node tests/steps.mjs` (the chapter steps) and `node tests/smoke.mjs` (every screen on a phone, against `node scripts/serve.mjs 4173 --test`) run in CI.
- Status per subject: `status/class-<N>/<subject>.md`.

## Tech
Plain HTML/CSS/JS (ES modules), hash routing, no build step to view. Vendored, pinned libraries: marked, KaTeX (+ mhchem), DOMPurify — no CDN, works offline. PWA with a service worker. GitHub Pages for the site, Supabase (free tier) for sign-in, roles and progress summaries.

## Licence
Site code: MIT. Content (notes and questions): CC BY-NC-SA 4.0. NCERT and CBSE materials belong to their owners and are linked, not copied.

# Site trim: chapters that open step by step

_Admin decisions, 22 Dec 2026 (Niyaz): "Make a plan and scheduler (stop everything else by then). From Wednesday 11pm implement it, run every hour until done." · "We will use hide and show tactic, doesn't remove anything. Hide things for all users, open when new chapter is clicked, and mark it done once user has done all exercises." · "Adding data and notes is admin part. Reading and reaching next milestone must be easy for readers." · "Yes good to go with both" (hide but never lock school chapters; Done = the core exercises, not every question). This work was marked "after student testing"; he brought it forward, so it is exempt from the scope freeze._

Starts **now, Tue 22 Dec 2026, 11 AM Dubai, a run every 30 minutes** (Niyaz, 22 Dec: "start scheduler now, every 30 mins runs, next run doesn't run if previous is working"; this replaces the Wednesday 11 PM hourly start). One block per run, in this order. No other scheduled run works until the last block is ticked.

## What a reader sees when it is finished
1. **Chapter list:** the chapter's name and one mark: new, in progress, done. Done chapters fold into one line that opens on a tap.
2. **Open a chapter:** only **Read**, and one line saying what comes next.
3. **Finish reading → Cards appears. Finish the cards → Paper appears.** Always one clear button to the next milestone.
4. **Finish the core paper set → Done.** The extras then open: true story, Big ideas, sheets, links. Videos stay in Read, beside the idea they explain (Niyaz, 22 Dec 2026).
5. The next chapter is suggested in one quiet line. No points, badges, confetti or streaks.

## Rules for every block
- **Hide, never remove.** No content file, route, saved progress or id is deleted or renamed. Every old link still opens its page directly, also when that step is still hidden on the chapter page.
- **Never a lock.** Every chapter page has a small **Show everything** link that shows all parts at once (remembered for that chapter on the phone), and More has *Always show everything*. NCERT chapters stay open to all at all times. The reading locks of `app/locks.js` (books after Class 12 and whole Library books) keep their present rules and nothing more is locked.
- **Nobody loses progress.** Old ticks count: `L` or a reading position ≥ 95 % = read; `R2` or `E` = done; existing paper ticks count for the core set. Once done, a chapter stays done even if its content changes later.
- **Same for everyone.** Admin and teachers see the reader's view too. Admin tools (request next chapter, ask for an upgrade, X links) sit together in one folded *Admin* line at the end of the page, seen by the admin only. A reader never sees a control for adding or managing content. A reader's own highlights and notes stay.
- **HVAC stays hidden** from everyone except the admin, in every new list, shelf and search.
- **The site is whole after every block:** each PR can go live alone and leaves no half-built screen. A step a chapter cannot offer (no cards, no paper work, a verbatim book) is skipped, never shown empty.
- Calm wording, Hindi wording for Hindi books, no typing of answers on the phone, works offline, light and dark, 360 px phone.
- App code only (`app/`, `styles/`, `sw.js`, `index.html`, `tests/`, docs). No content edits, no Supabase SQL.

## The blocks
Tick a block in the PR that finishes it and add one line to the log.

- [ ] **1. Steps engine (nothing visible changes).** New `app/steps.js`, pure and used by every later block: `chapterSteps(sub, ch)` (which of read / cards / paper this chapter has), `coreSet(ch, src, questions)`, `state(sub, ch)` → `{ read, cards, paper, done, next }`, `mark(sub, ch, step)`, `showAll(key)`. State lives in `progress.tracker[key]` beside the old ticks (`cards`, `paper`, `done` = dates). **Core set**, the same on every phone and at most 6 tasks: up to 2 drawings (`ng-draw` first, then `ng-figure`), 1 derivation, up to 2 numericals, then written questions from `questions.json` (short, long, case) to reach 5; `ng-explain` where there is nothing else. Unit tests in `tests/steps.mjs` (old progress, missing layers, verbatim books, done stays done), run in CI beside the smoke test.
- [ ] **2. Paper page.** `…/paper` opens on the core set ("5 tasks for paper"), each with its own *Done on paper* tick; written questions show the question, a hint, then the model answer to check against. Everything else on today's page and in Practice sits under *More practice*. Printing gives the core set, with a choice to print all. The last tick marks the chapter Done, with one calm line and the next chapter.
- [ ] **3. Cards page.** The picture deck ends with *Done with the cards · go to Paper*. Must-know lines join it as *Quick lines* (optional here, they come back in the daily pile). The Must know page, formulas and traps stay one tap away from the deck. Old `…/mustknow` and `…/recall` links still open.
- [ ] **4. Chapter page.** The tabs and tiles give way to the steps: Read open, then Cards, then Paper, a milestone line, and *Show everything*. The end of Read (page and full-screen reader) has one button: *I have read this · go to Cards*. Admin tools in one fold.
- [ ] **5. Extras.** True stories, Big ideas, sheets, links, full text of a chapter and Share move to *Extras* at the end of the chapter and open when it is Done (or with *Show everything*). **Videos stay in Read** (Niyaz's choice, 22 Dec). In Read, a hidden story leaves no gap and no broken reference; a full text of a poem or story the chapter is about stays reachable from Read, because it is the reading itself.
- [ ] **6. Lists and Home.** Chapter rows on the subject page show only the name and one mark, with done chapters folded. Exam mode, Exam eve, Formula sheet, Big ideas and True stories move below the chapter list. Home's next task, Continue reading, the timetable's next chapter, My progress and the teacher summary all read the steps engine (summary keys unchanged, no SQL).
- [ ] **7. One daily pile.** Recall lines and Cards for today become one pile on Home and School: at most 20 a day, ending with *Done for today*. A chapter's lines join it after its Cards step, a few a day. Existing schedules carry over; the old routes open the pile.
- [ ] **8. Three doors: School, Library, Career** (Niyaz, 22 Dec 2026: "Higher studies must go as a subject, as that is a stream in itself. So School, Library, Career; language foundations go to Library"). A new page `#/career` with its own door on Home, beside School and Library, and in the side panel. It takes the whole *After Class 12* group out of School: AI, Economics, HVAC, Feynman Lectures, IELTS. **Language Foundations** (Hindi and English) goes to the Library as *Language Foundations*. School shows Classes 9–12 only. HVAC shows on Career for the admin only, and no reader sees a gap, count or heading that hints at it. Three small groups on Career (Niyaz agreed, 22 Dec): *Fields* (AI, Economics, HVAC), *Deep study* (Feynman Lectures), *Study abroad* (IELTS). Each opens with one honest line on where it leads, e.g. "Economics: for banking, policy and business". No exam layout there, as §1e already says; IELTS keeps its timed test (§1d). All routes, progress, search and reading locks stay; back links lead to Career or the Library. A member whose own class is a Career one (Niyaz's is HVAC) finds *Your class* and its tools at the top of Career, and School simply lists Classes 9–12.
- [ ] **9. Wording and tidying.** How to study, first-open welcome, More, sign-in lines, empty states and Hindi labels describe the new flow; one place for *Always show everything*; unused styles removed; `CLAUDE.md` (§4, §8, §9) and `README.md` match the app. Add the rule for the creative bar: a true story or one drawn picture per chapter, only when Niyaz requests it.
- [ ] **10. Final check.** Walk one chapter from new to Done as a Class 9, 10, 11 and 12 student, in a Hindi book, an AI chapter, a Library book and as admin; full smoke test; Lighthouse; new screenshots in `docs/screenshots/`. Fix what is found. Then finish (below).

## How a run works
1. If another *ng: site trim* thread is still working, change nothing and end: that run has the block, and the next slot tries again.
2. No 20-minute gap between trim runs, and nothing else to wait for: every other scheduled run is on hold.
3. Read `CLAUDE.md` (§4c, §6, §9) and this file on the latest `main`. Check open PRs: an unfinished trim PR from an earlier run is finished first.
4. Do the first unticked block, and only that one. If it is too big for one run, split it here into a and b, ship a.
5. Test: `node scripts/build-index.mjs` (no warnings), `node tests/steps.mjs`, `node tests/smoke.mjs`, and phone pictures (390 px, light and dark) of each changed screen, looked at. Bump `CACHE_VERSION` in `sw.js`. Never skip or weaken a test.
6. PR `site: trim <n>, <what>`, checks green, merge it, confirm the Pages deploy succeeded.
7. **A doubt:** choose the option closest to the decisions above, build it, and ask Niyaz on one decision card. Stop and wait only for something that cannot be undone, changes who can see something, or needs SQL. If a block cannot be finished, write why in the log; if the same block fails twice, ask Niyaz.
8. After block 10: switch off the site trim task, switch the requests run back on, tell Niyaz it is done and what to test. The tasks paused for DCS stay off until he says "resume".

## Log
- 22 Dec: simpler Home, School and Library doors, streaks and points off the screen (PR 170). Plan written (PR 171). Niyaz chose to keep teaching videos in Read, then replaced the two shelves with three doors: School, Library, Career.

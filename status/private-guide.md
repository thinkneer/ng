# The private guide (`#/guide`, the admin and those the admin picks)

_Admin request, 26 Dec 2026. This file says how it works, never what it is about: the repo is public._

| Piece | Where |
|---|---|
| Table (admin-only rows) and run functions | `supabase/migrations/018_private_notes.sql` (needs 015; Niyaz runs the setup file from the project's private folder once) |
| Who else may read the pages (the admin picks them in the guide; the database sends them pages only) | `supabase/migrations/019_private_readers.sql` |
| The days, the plans, and the daily helper | `supabase/migrations/020_private_helper.sql` |
| Data and page | `app/guide.js`, `app/views/guide.js`; door on Home under the Goal grid |
| The run's door | `scripts/requests.mjs private` · `private-answer` · `private-page` · `private-plan` · `private-start` |

## Rules
- No subject, title, question, answer or detail in the repo, a branch, a commit, a PR, a test, a screenshot, a project file or project memory. Drafts stay in `/tmp` and are deleted after saving.
- Readers see the pages, so a page never repeats what the admin asked or told, and never a detail that points to a person: that belongs in the answer. Never name a reader anywhere, and never add one without the admin.
- Videos: an `ng-video` block (CLAUDE.md §4c) in a page or an answer, at most one or two a page; reputable makers only, checked with oEmbed. A link the admin sends is checked the same way first.
- A run's summary says only how many questions were answered.

## Today, and the nightly plan (Niyaz, 26 Dec 2026)
"by default show what to do today and ask for daily feedback and notes and accordingly next days are planned"; "it must run each night once (2am)"; "take feedback whether our routine is bringing improvements or not and replan accordingly". The shape is his gym app's: it opens on Today, one step at a time, a tap when it is done.

The front page opens on **things to do** for the admin and the helper (Niyaz, 29 Dec 2026: "opening starts tasks", like the gym app): today's activities with one *Start* button, a small button for each group of notes, then Monday to Sunday. Never a box to fill in there. The rest have pages of their own: `day-<date>` (one day's plan), `log` (the day's notes: groups, a line, how each went, days before, and once a week a short check against the first answers), `notes` (the first questions), `pages` (the pages and the admin's questions; the front page of a plain reader). All are rows of `private_notes` (`020_private_helper.sql`): `start`, `day:<date>`, `week:<date>` (open until read) and `plan:<date>`, written only by the nightly run. The app shows the newest plan dated that day or before, so nothing changes in the middle of a day (a day ends at 4 AM).

**Who sees them:** the admin and the one the admin marks *Daily helper* in the guide. So a plan never repeats or hints at what the admin asked in *Ask, or tell*.

### The nightly run (the task "Nightly plan", 2:04 AM Dubai time; not the requests run)
It changes only Supabase: no branch, commit, PR, file or status line, so it does not take turns with the other runs. Its summary is one line without any detail.
1. `requests.mjs private`: read the start, every day and week, the plans so far and the guide's pages. **Plans are written up to seven days ahead**, one for each date, so every day brings something a little different. No row of `start`, `day:` or `week:` is open → end, unless something was noted in the last seven days and today has no plan of its own: then write the next three days, mixing the activities loved most. Something is open → write today and the next two days anew, and read the later ones again: change what no longer fits.
2. **Look:** what was loved, okay, too hard, not done; what repeats on the good and the hard days. One day is an event: call it a pattern from three times on. Compare a weekly check with the start and the checks before. Never invent a cause.
3. **Decide:** goals and home exercises given by the professionals who know them come first, and win over our own ideas; name whose they are. Then keep what is loved; make a "too hard" one easier or rest it; swap one that was "not today" three times; at most **one** new thing at a time, from the guide's pages or a reputable source. Do not turn the plan round on one bad day or one "same" week. If nothing has helped for about three weeks, say so plainly, change the approach, and suggest taking the notes to the professional who knows them.
4. **First, always:** lost words or skills, pain, an injury, possible fits, or a helper at the end of their strength: the first line says whom to see and how soon, before any activity. Not a diagnosis, never a promise.
5. Write `/tmp/plan.md`, in simple words: at most 60 words of introduction (what seems to help, what does not, what changes and why; after a weekly check, that comparison), then the activities (how many and in what order: the page `rules`). The first line of a plan is `# <the day's name>`. Each activity starts `### Name` (at most 30 characters, no colon; the **same name** as before when it is the same activity, so the taps add up), then lines `time: <minutes>` and `for: <what it helps>`, three or four numbered steps, a line `**Say:** हिंदी · English` (parts said one by one are split by `...` or ` / `), when one fits a line `play: <toy>` right under the name, and one-line extras `**Why:**`, `**<Together>:**` (how to be with each other; use the name in the plans so far), `**Easier:**`, `**Harder:**`: while playing they stay behind a tap. Two to five minutes each, only things found at home. No scores, streaks, percentages, or blame for a missed day.
   **Groups:** when the page `day` has `## Name` groups, end the plan with the same `## Name` headings and a few words under each: they show at the top of that group's card on Today. The page `rules` says what goes there and its limits: follow it, it wins over your own ideas. An activity never has the same name as a row of `day`.
6. `requests.mjs private-plan <date> /tmp/plan.md`, one for each date (dates in Dubai), read it back with `private`, then delete the draft. It also closes the rows read.

The guide's own title is the `section` of its page `home`. The words of the front page are pages too, changed with `private-page`, not in code: `today` (the plan before the first one), `day` and `week` (rows of taps, `Label: one | two`; in `day` also `Label: time` and `Label: words`, groups under `## Name`, and a mark in front that adds a row to *The last seven days*: `* ` as words, `o ` as a dot; two times in a group draw the bar), `rules` (for this run), `start` (the first questions, `Label: question`). First notes that Niyaz sends in a chat go in with `private-start <notes.md>`.

**Groups on Today** (Niyaz, 27 Dec 2026): each group is a card that opens on a tap: its words from the plan, then its rows; everything saves by itself in the same `day:` row. *The last seven days* shows them side by side, with no totals and no score. Adding or changing a group is data only (`day`, `today`, `rules`), no code and no database step.

**How to do it, and the door** (Niyaz, 29 Dec 2026: a video and a line diagram at the bottom of each activity; a large picture on Home). Both live in Supabase as pages, never in the repo (no drawing, file name or video id here):
- `how-<activity name in lower case, words joined by hyphens>`: `art:` = our own line drawing (one `<svg …>` on one line, two panels, on its own light card so it reads in the dark too), the body = one `ng-video` block or nothing. It shows under that activity wherever it is planned, so a plan never repeats it. A run that brings in a **new** activity adds this page too: a drawing if it can be drawn clearly, a video only from a hospital, health service, therapist or well-known early-years channel, on exactly this activity, checked with YouTube's oEmbed; no video is better than a poor one.
- `tile`: `art:` = the door's picture (6 by 5, words sit on its lower left), `line:` = the words under the title.

**The game** (`#/guide/play`, Niyaz, 28 Dec 2026: "make it fun per day basis app like"; `app/toys.js`, `app/views/guide-play.js`): the day's activities full screen, one at a time. A picture to touch says the word at each touch and falls asleep after eight turns; then *Now play it for real*, away from the phone, and the tap for how it went; at the end the friend sleeps under one star for each game played. With `time:`, a quiet clock: the friend crosses the sky and goes down behind a hill. No score, streak or sound but the words. Toys: `bubbles` · `box` · `go` (three parts: ready, steady, go) · `peek` · `balloon` (up) · `train` (two parts: go, stop). An activity without one goes straight to the real thing. A new toy is app code.

## Answering (other rows with `"kind": "private"` in `requests.mjs open`)
1. `NODE_USE_ENV_PROXY=1 node --no-warnings scripts/requests.mjs private`: read the guide's pages and everything asked or told before. An answer fits what is already known and never contradicts it silently.
2. Research from current, reputable sources (health bodies, professional associations, good reviews); open each page linked. What is contested is called contested. Never a diagnosis, a promise of a result, a dose or a cure; say plainly when a professional should be seen, and put that first when it is urgent.
3. Write `/tmp/<id>.md`, 150–400 words, plain and warm: the answer in the first two lines, why, `:::tip Try this today` with one or two small things, what to watch for, one question back when the answer depends on it, then `**Sources:**` with links. If the row only tells something, say what it may mean and how to use it.
4. `private-answer <id> /tmp/<id>.md`, then delete the draft. If the same subject keeps coming back, improve or add a page with `private-page <page.md>` (front matter `slug`, `section`, `sort`, `title`, `line`).

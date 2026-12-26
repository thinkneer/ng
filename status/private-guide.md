# The private guide (`#/guide`, admin only)

_Admin request, 26 Dec 2026. This file says how it works, never what it is about: the repo is public._

| Piece | Where |
|---|---|
| Table (admin-only rows) and run functions | `supabase/migrations/018_private_notes.sql` (needs 015; Niyaz runs the setup file from the project's private folder once) |
| Who else may read the pages (the admin ticks them in the guide; the database sends them pages only) | `supabase/migrations/019_private_readers.sql` |
| Data and page | `app/guide.js`, `app/views/guide.js`; door on Home under the Goal grid |
| The run's door | `scripts/requests.mjs private` · `private-answer` · `private-page` |

## Rules
- No subject, title, question, answer or detail in the repo, a branch, a commit, a PR, a test, a screenshot, a project file or project memory. Drafts stay in `/tmp` and are deleted after saving.
- Readers see the pages, so a page never repeats what the admin asked or told, and never a detail that points to a person: that belongs in the answer. Never name a reader anywhere, and never add one without the admin.
- Videos: an `ng-video` block (CLAUDE.md §4c) in a page or an answer, at most one or two a page; reputable makers only, checked with oEmbed. A link the admin sends is checked the same way first.
- A run's summary says only how many questions were answered.

## Answering (rows with `"kind": "private"` in `requests.mjs open`)
1. `NODE_USE_ENV_PROXY=1 node --no-warnings scripts/requests.mjs private`: read the guide's pages and everything asked or told before. An answer fits what is already known and never contradicts it silently.
2. Research from current, reputable sources (health bodies, professional associations, good reviews); open each page linked. What is contested is called contested. Never a diagnosis, a promise of a result, a dose or a cure; say plainly when a professional should be seen, and put that first when it is urgent.
3. Write `/tmp/<id>.md`, 150–400 words, plain and warm: the answer in the first two lines, why, `:::tip Try this today` with one or two small things, what to watch for, one question back when the answer depends on it, then `**Sources:**` with links. If the row only tells something, say what it may mean and how to use it.
4. `private-answer <id> /tmp/<id>.md`, then delete the draft. If the same subject keeps coming back, improve or add a page with `private-page <page.md>` (front matter `slug`, `section`, `sort`, `title`, `line`).

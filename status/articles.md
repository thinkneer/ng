# My articles: paste a link, read it here, notes on the next run

_Admin request, 22 Dec 2026 (Niyaz): "a book for article collection where I can create a new article and paste link and on run you can check added ones and rewrite them, full notes" · "a map where I click link and it streams it into our reader" · "Yes only to admin"._

## Pieces
| Piece | Where |
|---|---|
| Table (admin-only rows), run functions, live fetch | `supabase/migrations/016_articles.sql` (needs 015; Niyaz runs it in the SQL editor) |
| Data, paste reading | `app/articles.js` |
| Page and both readers | `app/views/articles.js`: `#/articles`, `#/articles/<id>` (our notes), `#/articles/<id>/live` (the original) |
| Picks the text out of a news page | `app/article-live.js` (rebuilt from plain text; no scripts, pictures or tracking) |
| The run's door | `scripts/requests.mjs open` (rows with `"kind": "article"`), `article`, `article-fail` |

## Rules
- **Private, and the repo is public:** no link, title, topic or notes text of an article goes into the repo, a commit, a PR, a branch name, a test or a screenshot. Drafts stay in `/tmp`; the notes live only in Supabase.
- **Never store or republish the article.** Notes are in our own words; a quoted phrase at most 8 words, credited. The live view passes the page to the admin's phone once per tap and keeps nothing.
- **No way around a paywall or a block.** Live reading asks as an ordinary visitor with an honest name. If the site refuses (some use a "checking your browser" page) or marks the article as paid, the page offers *Open the website*. Do not disguise the request as a browser.
- **Never write from a headline.** If the article cannot be read in full, use `article-fail` with the reason.

## Answering a link in the 4-hourly run
Articles need no branch, no PR and no build: nothing changes in the repo.
1. Open the link (WebFetch; follow the redirect of a share link). Get the whole argument, not a summary of the headline. Not readable, or only the free part of a paid article → `article-fail <id> "<why, in plain words>"`.
2. Check the main facts against at least two other sources, and find the strongest opposing view.
3. Write `/tmp/<id>.md`: front matter `title`, `site`, `author`, `published` (YYYY-MM-DD, or a year), then 700–1 200 words in this order:
   - **What this is:** report, opinion, interview or study, in one line.
   - `## The argument in one minute` (a report: `## The story in one minute`)
   - `## How … builds its case` (a report: what happened, in order)
   - `## The background it assumes`
   - `## The other side`
   - `## Read it like an editor`: fact or opinion, what is missing
   - `## Words worth keeping`: 4–6 terms
   - `:::tip Try this on paper` with one task
   - `## Sources`: the original first, then every page used
   `**In one breath:**` closes the main sections. The admin's `note` on the link comes first: do what it asks. Hindi article → notes in Hindi.
   Plain Markdown only: no `[[…]]` links, no `ng-` blocks, no pictures from the site.
4. Politics and other disputes: neutral words, every claim given to whoever made it, disputed facts shown as disputed, both sides at their strongest. No verdict of ours.
5. `NODE_USE_ENV_PROXY=1 node --no-warnings scripts/requests.mjs article <id> /tmp/<id>.md`. At most three articles a run, after the oldest request.
6. The run's summary says only how many articles got notes, not their titles.

## Not yet checked
Live fetching through Supabase's `http` extension has been tested here only with a stand-in for that extension. Check it on the real project once 016 has been run.

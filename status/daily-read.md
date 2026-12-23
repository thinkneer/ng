# Daily read: one article a day on Home, all articles by topic

_Niyaz, 23 Dec 2026: "articles can live here as daily read, no need to segregate Hindi English, it must be as per topic · on each schedule check and move them whether they are in correct topic" · "my articles too shall appear in this only as its daily reads, and the articles which are shareable can be for all and these link articles only for me" · "make it Daily read as not all students might know Hindi"._

## Pieces
| Piece | Where |
|---|---|
| Topics, and which free article sits where | `data/daily-read.json` (build-index checks it) |
| Today's pick, the joined list | `app/daily.js` |
| The card under the three doors | `dailyCard()` in `app/views/home.js` |
| `#/topics`: every article by topic, Hindi and English together | `app/views/topics.js` |
| The admin's pasted links in the same topics | `app/articles.js`; topic column in `supabase/migrations/017_article_topics.sql` |
| The topic check | `scripts/topic-check.mjs` |

## Rules
- **One article a day**, going round the topics, the same all day. Never a list, a feed, a count or a streak on Home.
- The card is headed *Daily read* and offers **English articles** (not every student reads Hindi). Hindi articles are on `#/topics` beside the English ones, each with its name in English (`en`).
- **Free articles are for every member. Pasted links are the admin's alone:** their titles, topics and text stay in Supabase and on the admin's own device; never in a file, a commit, a PR, a test, a screenshot or a run summary.
- The paste box sits at the top of `#/topics`, for the admin only (Niyaz, 23 Dec 2026: "paste a link at top to create article"); a new link shows right under it, in *Not sorted yet*, until it has a topic.
- One main topic for each article. A topic the admin chose is never changed: `"fixed": true` on a piece; for a pasted link, the topic box in My articles sets it.
- A new topic opens only when three articles need it. Topic ids are never renamed.
- No new articles are written for this: more come only when Niyaz asks.

## The topic check (a few minutes, at the start of every scheduled run that builds)
1. `NODE_USE_ENV_PROXY=1 node --no-warnings scripts/topic-check.mjs`. It lists every free article under its topic, the ones to read again (`NO TOPIC YET`, `READ AGAIN`), then the admin's pasted links (`LINK`).
2. Read what is new or changed, and look over the rest. Move an article only when it clearly belongs elsewhere: edit `topic` in `data/daily-read.json`; for a link, `… topic-check.mjs link <id> <topic>` (no commit).
3. Free articles changed → `node scripts/topic-check.mjs ok`, then commit `data/daily-read.json` with the run's own work.
4. Run summary: name the free articles moved and where to; for pasted links say only how many. Nothing moved → say nothing.
5. The script cannot reach Supabase, or 017 has not been run → skip the links and go on. The check never holds up the run's main item.

A new article in one of the notebooks needs its line in `data/daily-read.json` (build-index fails without it).

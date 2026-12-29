# Scheduled runs: one at a time, 20 minutes apart

_Admin decision, 18 Dec 2026 (Niyaz): "ensure no two runs overlap … delay next run until current run is completed and 20 mins are done, even if it means delaying the 10th deadline". Lean plan of 17 Dec: NCERT (student content) hourly; the admin-only books one chapter a day each._

_23 Dec 2026 (Niyaz): the NCERT run is on, **every 2 hours**, and beside it, until its list is finished, "ng: Likely board questions, Class 12" at 0:07, 6:07, 12:07 and 18:07 Dubai time (longest wait 45 min; `status/class-12/likely-2027/`); the requests run (app requests, notes on pasted links) is on again since that evening, at 4:04, 8:04, 10:04, 14:04, 16:04, 20:04 and 22:04 Dubai time; the daily and weekly runs below stay off. The slots table is from 18 Dec, for when they return._

_29 Dec 2026 (Niyaz: "Push ncert every hour finish at earliest"): the NCERT run is **hourly**, at :21. The rule below is unchanged. NCERT runs take 13–21 minutes, so the 20-minute gap is over by about :02 and the likely-questions run (:07) and the requests run (:04) start without waiting; the NCERT run after them starts a few to 20 minutes late and catches up within the next hour or two. When a requests run builds something long, one NCERT hour may be skipped._

## The rule (step 0 of every scheduled task's prompt)
Scheduled runs cannot share a lock on GitHub (the session proxy refuses API writes and pushes to shared branches), so they take turns through the project's thread list:
1. Read your own thread id (`read_thread` with no id), then `list_threads`. A **scheduled run** is a thread whose title starts with `ng:`, `ng `, `Feynman`, `ASHRAE notes`, `HVAC Mastery`, `Chiller book`, `FCU book`, `Library` or `AI mentor`. Ignore your own thread and any thread idle for more than 120 minutes (a run that died).
2. **Wait** while another scheduled run is `working` or `blocked` and was created before yours (running, or queued ahead: first come, first served), or while the newest `last_activity_at` of the scheduled runs that have stopped is less than 20 minutes ago.
3. While waiting: `sleep 280`, then check again. Each task has a longest wait (below); past it the run does no work and ends with "Skipped: waited N min for <title>". The next firing tries again.
4. Once it is your turn, finish in one go: merge your PR, post the summary, end the session. No PR subscriptions and no waiting for replies, so the next run is not held up.
5. A run that renames its thread keeps one of the prefixes above.

**Outside the rule:** the task "Nightly plan" (2:04 AM Dubai time; `status/private-guide.md`) writes only to Supabase and never touches this repo, so it neither waits nor is waited for. Its thread keeps a title without the prefixes above.

## How long runs took (thread start → last activity, 14–17 Dec 2026)
| Task | Runs seen | Time |
|---|---|---|
| NCERT notes (hourly) | ~40 | 4–11 min, usually 6–8 |
| ASHRAE companion (one chapter) | 6 | 14–17 min |
| Feynman (2 lectures) | 1 | 23 min |
| AI mentor (on hold) | 2 | ~17 min |
| Library writer of the week | 1 | 63 min |
| HVAC books, Library pieces | none yet | assume 25–60 min |

## Slots (Dubai time)
NCERT fires at :21 every hour and usually ends by :30, so the free time starts about :50. The daily runs fire at :52 in hours spread across the day, so each one normally waits for nothing and the NCERT run after it waits about 20–40 minutes:
| Task | Fires | Longest wait |
|---|---|---|
| NCERT notes | every hour at :21 (since 29 Dec 2026) | 45 min |
| Requests run | 4:04, 8:04, 10:04, 14:04, 16:04, 20:04 and 22:04 | 2 h |
| Likely board questions, Class 12 | 0:07, 6:07, 12:07, 18:07 | 45 min |
| HVAC product books (chiller → FCU) | 0:52 | 4 h |
| HVAC Mastery | 4:52 | 4 h |
| ASHRAE companion | 8:52 | 4 h |
| Feynman Vol I | 12:52 | 4 h |
| Library collector's pieces | 6:10, 14:10, 22:10 | 2 h |
| Library writers (English Mon, Hindi Wed) | 5:23 | 4 h |
Cost: the NCERT queue loses roughly the hours a long run holds, so its finish date slips a few days. Accepted by the admin.

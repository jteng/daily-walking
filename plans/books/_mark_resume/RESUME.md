# Mark — Resume Notes

## The request

The user asked (2026-12-05) to "start the workflow for the book of Mark" and to see each chapter on the site as soon as it is ready, without waiting for the whole book. So: write the Book Study for Mark (00 introduction + chapters 1-16) per `plans/books/WORKFLOW.md`, in batches (section 6). When a pair of chapters clears all three reviews: book-publisher commit, push to `claude/there-8j0kr7`, open a PR to `main` and merge it (Pages deploys from `main`). At book completion: release per WORKFLOW **Release** (version bump, tests, headless check, PR, merge), delete this folder, add "*Mark:*" and "*After Mark:*" to WORKFLOW's Lessons learned.

Plan: `plans/books/_mark_resume/mark_brief.md`.

## Status

Columns: draft / theology / application / Chinese / published. `—` not started, `wip`, `ok`, `fix` (findings not applied; report named).

| File | Batch | Draft | Theology | Application | Chinese | Published |
|---|---|---|---|---|---|---|
| 00 | 1 | ok | ok | ok | ok | ok (live, PR #52 merged) |
| 01 | 1 | ok | ok | ok | ok | ok (live, PR #52 merged) |
| 02 | 1 | ok | ok | ok | ok | ok (live, PR #52 merged) |
| 03 | 1 | ok | ok | ok | ok | ok (live, PR #52 merged) |
| 04 | 2 | ok | ok | fix (0405_application.md) | fix (0405_chinese.md) | — |
| 05 | 2 | ok | ok | fix (0405_application.md) | fix (0405_chinese.md) | — |
| 06 | 2 | ok | ok | ok | ok | publishing |
| 07 | 2 | ok | ok | ok | ok | publishing |
| 08 | 3 | wip | — | — | — | — |
| 09 | 3 | wip | — | — | — | — |
| 10 | 3 | wip | — | — | — | — |
| 11 | 3 | wip | — | — | — | — |
| 12 | 4 | — | — | — | — | — |
| 13 | 4 | — | — | — | — | — |
| 14 | 4 | — | — | — | — | — |
| 15 | 4 | — | — | — | — | — |
| 16 | 4 | — | — | — | — | — |

Only `plans/books/mark/book.json` is committed so far. A check build adds an empty Mark book to `books.json`: restore it with `git checkout plans/books.json` until the first pair is published.

## Next steps

1. Batch 1 drafting (A: 00, 01; B: 02, 03).
2. Per pair: theology → application ∥ Chinese → revise → publish → PR/merge.
3. Start batch 2 drafting while batch 1 is in review. Commit WIP drafts often.

## Log
- 2026-12-05 ~15:30 UTC: 5-hour limit hit. 00-01: theology applied; app+Chinese reports done, reviser (drafter A) interrupted before editing. 02-03: theology applied; app+Chinese reports done, not applied. 04-05: drafts nearly done (final trim). 06-07: drafts done; theology review interrupted (no report yet).
- Decisions: 「夹心结构」, 「弥赛亚秘密」, 革利免, 乔尔·马库斯, no Chinese title for *Misquoting Jesus* (mark_brief §2).
- After Mark: 2:10 / Luke 5:24 (Son of Man's authority to forgive) now ends Luke 05 and Mark 02: no third ending on it.
- 00-03 published to branch (13e864d, 20e78e9; Mark = 4 entries). PR #52 open; merging was blocked by the session's permission check, user asked to merge or allow merging.
- 2026-12-06 11:30 UTC: resumed after limit pause (reset 03:50). PR #52 merged by the user (00-03 live). Merging is blocked for this session: each new publish needs a PR the user merges, unless permission is granted.

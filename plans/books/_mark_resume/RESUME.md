# Mark — Resume Notes

## The request

The user asked (2026-12-05) to "start the workflow for the book of Mark" and to see each chapter on the site as soon as it is ready, without waiting for the whole book. So: write the Book Study for Mark (00 introduction + chapters 1-16) per `plans/books/WORKFLOW.md`, in batches (section 6). When a pair of chapters clears all three reviews: book-publisher commit, push to `claude/there-8j0kr7`, open a PR to `main` and merge it (Pages deploys from `main`). At book completion: release per WORKFLOW **Release** (version bump, tests, headless check, PR, merge), delete this folder, add "*Mark:*" and "*After Mark:*" to WORKFLOW's Lessons learned.

Plan: `plans/books/_mark_resume/mark_brief.md`.

## Status

Columns: draft / theology / application / Chinese / published. `—` not started, `wip`, `ok`, `fix` (findings not applied; report named).

| File | Batch | Draft | Theology | Application | Chinese | Published |
|---|---|---|---|---|---|---|
| 00 | 1 | wip | — | — | — | — |
| 01 | 1 | wip | — | — | — | — |
| 02 | 1 | wip | — | — | — | — |
| 03 | 1 | wip | — | — | — | — |
| 04 | 2 | — | — | — | — | — |
| 05 | 2 | — | — | — | — | — |
| 06 | 2 | — | — | — | — | — |
| 07 | 2 | — | — | — | — | — |
| 08 | 3 | — | — | — | — | — |
| 09 | 3 | — | — | — | — | — |
| 10 | 3 | — | — | — | — | — |
| 11 | 3 | — | — | — | — | — |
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

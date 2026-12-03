# Luke — Resume Notes

## The request

The user asked to "work on Luke using the workflow": write the Book Study for the Gospel of Luke (00 introduction + chapters 1-24) following `plans/books/WORKFLOW.md`, in batches per section 6 (about four chapters, two Opus drafters per batch, review of one batch overlapping the drafting of the next, publish each batch when it clears all three reviews). When the whole book is complete, release and merge per the WORKFLOW **Release** rule: bump the version (`index.html` `#app-version` and `APP_SW_VERSION`, `sw.js` `CACHE_NAME`), run the tests and a headless check, push, open the PR to `main` and merge it without asking once every chapter has passed all three reviews, the build and tests pass and the push succeeded (if a check fails or the merge is blocked, stop and report). Delete this folder before the release commit, and add a "*Luke:*" meditation list and an "*After Luke:*" note to WORKFLOW's Lessons learned.

Plan: `plans/books/_luke_resume/luke_brief.md` (framework, debated points, meditation assignments, names list, batches).

## Status

Columns: draft / theology / application / Chinese / published. Mark each cell `—` (not started), `wip`, `ok`, or `fix` (findings not yet applied; report file named).

| File | Batch | Draft | Theology | Application | Chinese | Published |
|---|---|---|---|---|---|---|
| 00 | 1 | — | — | — | — | — |
| 01 | 1 | — | — | — | — | — |
| 02 | 1 | — | — | — | — | — |
| 03 | 1 | — | — | — | — | — |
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
| 16 | 5 | — | — | — | — | — |
| 17 | 5 | — | — | — | — | — |
| 18 | 5 | — | — | — | — | — |
| 19 | 5 | — | — | — | — | — |
| 20 | 6 | — | — | — | — | — |
| 21 | 6 | — | — | — | — | — |
| 22 | 6 | — | — | — | — | — |
| 23 | 6 | — | — | — | — | — |
| 24 | 6 | — | — | — | — | — |

Only `plans/books/luke/book.json` exists so far. The build already runs with it (it adds an empty Luke book to `books.json`; tests pass); restore `plans/books.json` with `git checkout` after any check build until batch 1 is published.

## Next steps

1. User reviews the 25 meditation assignments in the brief (section 4) and the names list (section 5).
2. Batch 1 (00-03): two Opus drafters (A: 00, 01; B: 02, 03), each told to read WORKFLOW, the brief and the files in its section 0.
3. On each draft: `theology-reviewer`, then `application-reviewer` and `chinese-reviewer` in parallel; reports to this folder; revise; log rows.
4. Start batch 2 drafting while batch 1 is in review; drafters read batch 1's finished meditations first.
5. Publish each batch through `book-publisher` (worktree build without unreviewed drafts), update this table, and commit work in progress often.
6. After batch 6: release per the rule above.
- Names renamed before drafting: 08 小秦 (was 小蒋), 10 小褚 (was 小卢), 24 罗弟兄 (was 江弟兄), to avoid sound-alikes 姜/蒋/江 and 陆/卢.
- Walvoord: Luke uses 约翰·华尔伏 (as Revelation); 1 Thess 04 and 2 Thess 02 use 约翰·沃尔沃德 (not changed).

## Status 2026-11-29 11:50 UTC (after usage-limit pause)
- 00-01: theology applied; app+Chinese reviser interrupted mid-edit (resume it).
- 02-03: theology applied; app + Chinese reviews interrupted (resume).
- 04-05: theology review interrupted (rev0405_theology.md partial?) (resume).
- 06-07: theology report done; reviser interrupted (resume).
- 08-09: drafting interrupted (resume). 10-11 not started.
- For 07's revision: drop 「被列在罪人中间，直到十字架」 ending phrase (rev0203_application.md cross-chapter notes); vary the church-reading device in 06 and 07; vary 06's step formula.

## Status 2026-11-29 (later)
- Batch 1 (00-03): COMPLETE and published (8b815e1, build with only 00-03).
- 04-05: theology applied; app + Chinese running. 06-07: app + Chinese reviser running. 08-09, 10-11: drafting.
- Publishing later batches: same worktree method (keep unreviewed drafts out of the build).
- Batch 2 (04-07): COMPLETE and published (224cc95, Luke = 8 entries). 08-09 in theology review; 10-11, 12-13 drafting.
- 2026-11-29 19:20 UTC: limit pause; resumed 08-09 reviser and 10-11, 12-13, 14-15 drafters.
- 2026-11-30 10:40 UTC: limit pause; resumed 14-15 theology review, 10-11 Chinese review, 16-17 drafter. 10-11 application report done.
- Batches 3+4a (08-13): COMPLETE and published (f05b702, Luke = 14 entries). 14-15 in app+Chinese review; 16-17 drafting; 18-24 not started.
- 14-15: three reviews complete (recheck clean).

## Status 2026-12-03 (new container after weekly-limit pause)
- Published: 00-13 (f05b702). Complete, unpublished: 14-15.
- 16-17: drafted; theology review restarting.
- 18-19, 20-21: drafts lost with the old container (never committed); redrafting from scratch.
- 22-24: not started.
- 16-17: three reviews complete (Chinese recheck applied by coordinator). 14-17 ready to publish.
- 14-17: COMPLETE and published (5274787, Luke = 18 entries).
- 2026-12-03 11:55 UTC: limit pause; resumed 18-19 and 20-21 app+Chinese reviews and 22-24 drafter (22 partially drafted).
- 20-21: three reviews complete.
- 18-19: three reviews complete. Publishing 18-21.
- 24: three reviews complete (Chinese recheck clean).
- 22-24: three reviews complete. ALL LUKE CHAPTERS COMPLETE. Next: publish 22-24, release, PR.

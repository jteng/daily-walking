#!/bin/bash
# verify.sh A B : independent check of the publisher's commit
S=/tmp/claude-0/-home-user-daily-walking/38093b44-4b56-5411-91f8-c4acda45b760/scratchpad; cd /home/user/daily-walking
cp plans/books.json $S/books.json.chk; python3 scripts/build_book_plan.py | tail -1; cmp plans/books.json $S/books.json.chk && echo SAME
for c in "$@"; do cmp plans/books/deuteronomy/$c.md $S/deuteronomy/$c.md && echo CH-OK; done
git status --short; python3 -m pytest tests/ -q | tail -1; git show --stat --format=%B HEAD | tail -18; tail -9 plans/books/REVIEW_LOG.md | cut -c1-90

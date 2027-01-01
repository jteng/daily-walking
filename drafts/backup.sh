#!/bin/bash
# backup.sh [MSG] : copy unfinished work into drafts/ on the working branch and push it. Removed again before a publication PR (unbackup.sh).
S=/tmp/claude-0/-home-user-daily-walking/38093b44-4b56-5411-91f8-c4acda45b760/scratchpad; cd /home/user/daily-walking || exit 1
[ "$(git branch --show-current)" = claude/there-8j0kr7 ] || { echo WRONG BRANCH; exit 1; }
mkdir -p drafts/numbers drafts/genesis-trims
cp $S/numbers/*.{md,py,sh,json,txt} drafts/numbers/ 2>/dev/null
[ -f $S/gentrim/DONE ] || cp $S/gentrim/*.{md,py} drafts/genesis-trims/ 2>/dev/null
[ -f $S/gentrim/DONE ] && rm -rf drafts/genesis-trims
cp $S/backup.sh drafts/
git add drafts; git diff --cached --quiet -- drafts && { echo nothing new; exit 0; }
git commit -q -m "Back up unfinished drafts: ${1:-work in progress}

Not for publication; removed before the next pull request.

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01JMsBGhTqFCVvL2SXcvXJZ8" -- drafts && git push -q origin claude/there-8j0kr7 && git log --oneline -1

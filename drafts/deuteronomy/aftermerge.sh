# aftermerge.sh CH... : reset branch to main, mark finals, back up
S=/tmp/claude-0/-home-user-daily-walking/38093b44-4b56-5411-91f8-c4acda45b760/scratchpad; cd /home/user/daily-walking
git fetch -q origin main && git merge-base --is-ancestor HEAD origin/main && git checkout -q -B claude/there-8j0kr7 origin/main && git push -q origin claude/there-8j0kr7 || exit 1
for n in "$@"; do cp $S/deuteronomy/$n.md $S/deuteronomy/$n.final.md; done; bash $S/backup.sh "Deuteronomy $* merged"

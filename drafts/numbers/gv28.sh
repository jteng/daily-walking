cd /home/user/daily-walking/plans/books
for p in "$@"; do echo "== $p: $(grep -rlE "$p" . $N/[0-2][0-9].md | sed 's|^\./||;s|.*/numbers/|N|;s|\.md||' | tr '\n' ' ')"; done

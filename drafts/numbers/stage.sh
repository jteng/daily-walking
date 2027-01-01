#!/bin/bash
# stage.sh AGENT A B : apply recheck report to A and B, copy to repo, check
cd /tmp/claude-0/-home-user-daily-walking/38093b44-4b56-5411-91f8-c4acda45b760/scratchpad/numbers; S=$PWD
python3 getrep.py $1 re.md
python3 - $2 $3 <<'P'
import sys
a,b=sys.argv[1:]; s=open("re.md",encoding="utf8").read(); import re; i=re.search(r"\n# (B\b|"+b+")",s).start()
open(a+".re.md","w",encoding="utf8").write(s[:i]); open(b+".re.md","w",encoding="utf8").write(s[i:])
P
for c in $2 $3; do grep -q "^### [0-9]" $c.re.md && python3 applysec.py $c.md $c.re.md; done
cd /home/user/daily-walking
for c in $2 $3; do cp $S/$c.md plans/books/numbers/$c.md; python3 scripts/check_cuv_quotes.py $S/$c.md; sed -n 2,4p $S/$c.md; sed '1,/^::en/d' $S/$c.md | grep -oE "\b[Ff]avor\w*|\b[Hh]onor(ed|s|ing)?\b|\b[Ss]avior\b|[Bb]ehavior|\b[Cc]enter\b|\b[Ll]abor\w*" | sort | uniq -c; done
git fetch -q origin main; git status -sb; git log --oneline HEAD..origin/main

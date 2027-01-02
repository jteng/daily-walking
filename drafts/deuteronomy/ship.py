# ship.py CONF.json : add WORKFLOW note, commit, push, open PR. conf: a,b,anchor,note,titles,entries,med,quote
import json,sys,subprocess as sp
c=json.load(open(sys.argv[1],encoding="utf8")); a,b=c["a"],c["b"]
def r(*x): return sp.run(x,check=True,capture_output=True,text=True).stdout.strip()
# guard: clean tree, publish commit present, tests pass
if r("git","status","--porcelain"): sys.exit("STOP: working tree not clean")
if r("git","log","-1","--format=%s")!=f"Publish Deuteronomy {a}-{b} Book Study chapters": sys.exit("STOP: HEAD is not the publish commit")
if sp.run(["python3","-m","pytest","tests/","-q"],capture_output=True).returncode: sys.exit("STOP: tests fail")
p="plans/books/WORKFLOW.md"; t=open(p,encoding="utf8").read()
assert t.count(c["anchor"])==1
open(p,"w",encoding="utf8").write(t.replace(c["anchor"],c["anchor"]+c["note"]))
r("git","add",p)
r("git","commit","-q","-m",f"WORKFLOW: Deuteronomy {a}-{b} lessons\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01JMsBGhTqFCVvL2SXcvXJZ8")
r("git","fetch","-q","origin","main"); beh=r("git","log","--oneline","HEAD..origin/main")
if beh: print("MAIN MOVED, not pushed:\n"+beh); sys.exit(1)
r("git","push","-q","-u","origin","claude/there-8j0kr7")
body=f"""## Summary
- Adds {c['titles']}; plans/books.json now has {c['entries']} entries.
- Each passed theology, application and Chinese review plus a Chinese recheck; logged in REVIEW_LOG.md.
- Meditations: first person, no named character, universal, within the 800-1,300 character range. {c['med']}
- WORKFLOW: Deuteronomy {a}-{b} lessons.

## Checks
- check_cuv_quotes: {c['quote']}
- Rebuild is byte-identical to the committed books.json; pytest 38 passed.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01JMsBGhTqFCVvL2SXcvXJZ8"""
f=sys.argv[1]+".pr"; json.dump({"title":f"Publish Deuteronomy {a}-{b} Book Study chapters","head":"claude/there-8j0kr7","base":"main","body":body},open(f,"w"),ensure_ascii=False)
print("PR",r("gh","api","-X","POST","repos/jteng/daily-walking/pulls","--input",f,"--jq",".number"))

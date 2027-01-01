# setanchor.py CONF PREV : anchor = whole WORKFLOW line of "*Deuteronomy PREV:*"
import json,sys
c=json.load(open(sys.argv[1])); l=[x for x in open('/home/user/daily-walking/plans/books/WORKFLOW.md').read().splitlines(True) if x.startswith(f"- *Deuteronomy {sys.argv[2]}:*")]
assert len(l)==1 and l[0].endswith("\n"); c["anchor"]=l[0]; json.dump(c,open(sys.argv[1],"w"),ensure_ascii=False); print("anchor ok",c["a"],c["b"],c["entries"])

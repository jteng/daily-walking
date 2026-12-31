# ed.py FILE PAIRS.json-ish python list on stdin
import sys
f=sys.argv[1]; t=open(f,encoding="utf8").read()
for a,b in eval(sys.stdin.read()):
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
open(f,"w",encoding="utf8").write(t); print("ok")

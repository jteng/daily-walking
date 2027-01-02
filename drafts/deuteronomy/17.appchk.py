import re
t=open("17.v2.md",encoding="utf8").read(); o=t; r=open("17.app.draft.md",encoding="utf8").read()
p=re.findall(r"- (?:zh|en) old: `(.*)`\n- (?:zh|en) new: `(.*)`",r)
sp=[]
for a,b in p:
    if o.count(a)!=1: print("COUNT",o.count(a),a[:40])
    i=o.find(a); sp.append((i,i+len(a))); t=t.replace(a,b)
sp.sort(); print(len(p),"overlap",[x for x,y in zip(sp,sp[1:]) if x[1]>y[0]])
open("17.apptest.md","w",encoding="utf8").write(t)

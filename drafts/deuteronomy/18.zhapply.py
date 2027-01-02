import re
t=open("18.v2.md",encoding="utf8").read(); o=t; spans=[]
r=open("18.zhrep.md",encoding="utf8").read()
pairs=re.findall(r"- (zh|en) old: `(.*)`\n- \1 new: `(.*)`",r)
print(len(pairs), r.count(" old: "))
for l,a,b in pairs:
    if o.count(a)!=1: print("COUNT",o.count(a),a)
    i=o.find(a); spans.append((i,i+len(a))); t=t.replace(a,b)
spans.sort()
for x,y in zip(spans,spans[1:]):
    if y[0]<x[1]: print("OVERLAP",o[y[0]:y[1]])
open("18.zhtest.md","w",encoding="utf8").write(t)

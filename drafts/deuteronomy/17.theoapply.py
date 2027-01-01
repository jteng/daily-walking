import re
s=open('17.draft1.md').read();r=open('17.theo.md').read()
P=re.findall(r'- (zh|en) old: `(.*)`\n- \1 new: `(.*)`',r);print(len(P))
sp=[]
for l,o,n in P:
  assert s.count(o)==1,(s.count(o),o); i=s.index(o);sp.append((i,i+len(o)))
sp.sort();assert all(a[1]<=b[0] for a,b in zip(sp,sp[1:]))
for l,o,n in P: s=s.replace(o,n)
open('17.theotest.md','w').write(s)

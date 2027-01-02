import re
t=open('16.draft1.md',encoding='utf8').read();o=t
r=open('16.rep.txt',encoding='utf8').read()
L=re.findall(r'^- (zh|en) (old|new): `(.*)`$',r,re.M)
for i in range(0,len(L),2):
    a,b=L[i],L[i+1];assert a[0]==b[0] and a[1]=='old' and b[1]=='new'
    if o.count(a[2])!=1 or t.count(a[2])!=1: print('BAD',o.count(a[2]),a[2])
    t=t.replace(a[2],b[2])
open('16.theotest.md','w',encoding='utf8').write(t)

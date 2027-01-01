import re
t=open('15.v2.md',encoding='utf8').read();o=t
L=open('15.zhitems.txt',encoding='utf8').read().split('\n')
for i,l in enumerate(L):
    m=re.match(r'- (zh|en) old: `(.*)`$',l)
    if m:
        n=re.match(r'- '+m[1]+' new: `(.*)`$',L[i+1])[1]
        if o.count(m[2])!=1 or t.count(m[2])!=1: print('BAD',o.count(m[2]),t.count(m[2]),m[2])
        t=t.replace(m[2],n)
open('15.zhtest.md','w',encoding='utf8').write(t)

import re
t=open('20.v2.md',encoding='utf8').read(); s=open('20.zhitems.txt',encoding='utf8').read()
o=None;n=0;sp=[]
for k,v in re.findall(r'^- (?:zh|en) (old|new): `(.*)`$',s,re.M):
    if k=='old':
        o=v
        if t.count(o)!=1: print('BAD',t.count(o),o)
        i=t.find(o); sp.append((i,i+len(o),v))
    else: n+=1
sp.sort()
for a,b in zip(sp,sp[1:]):
    if a[1]>b[0]: print('OVERLAP',a,b)
for k,v in re.findall(r'^- (?:zh|en) (old|new): `(.*)`$',s,re.M):
    if k=='old': o=v
    else: t=t.replace(o,v)
open('20.zhtest.md','w',encoding='utf8').write(t); print(n)

import re
t=open('20.v2.md',encoding='utf8').read();r=open('r20zh.txt',encoding='utf8').read()
n=t;sp=[]
for l,o,w in re.findall(r'- (zh|en) old: `(.*)`\n- \1 new: `(.*)`',r):
    c=t.count(o)
    if c!=1: print(c,o)
    p=t.find(o);sp.append((p,p+len(o)));n=n.replace(o,w)
sp.sort();print(len(sp),[a for a,b in zip(sp,sp[1:]) if a[1]>b[0]])
open('/tmp/claude-0/20t.md','w',encoding='utf8').write(n)
m=re.findall(r'(?:## 默想|## Meditation).*?(?=\n::en|\Z)',n,re.S)
print(len(n.encode())-sum(len(x.encode()) for x in m), len(re.findall('[\u4e00-\u9fff]',m[0])))

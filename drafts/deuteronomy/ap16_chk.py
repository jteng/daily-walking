import re
s=o=open('16.v2.md').read();t=open('16.zhrev.tmp').read()
for l in ('zh','en'):
  a=re.findall(r'^- %s old: `(.*)`$'%l,t,re.M);b=re.findall(r'^- %s new: `(.*)`$'%l,t,re.M)
  assert len(a)==len(b);print(l,len(a))
  for x,y in zip(a,b):
    if o.count(x)!=1 or s.count(x)!=1:print('BAD',o.count(x),s.count(x),x)
    s=s.replace(x,y)
open('16.zhrev.applied.tmp','w').write(s)
def sz(s):
  z,e=s.split('::en');zm=z[z.rindex('## 默想'):];em=e[e.rindex('## Meditation'):]
  return len(s.encode())-len(zm.encode())-len(em.encode()),len(re.findall('[\u4e00-\u9fff]',zm))
print(sz(o),sz(s))

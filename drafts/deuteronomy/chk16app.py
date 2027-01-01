import re
t=open('16.v2.md').read(); r=open('16appr.txt').read(); sp=[];o=t
for it in re.split(r'(?m)^### ',r)[1:]:
  for l in('zh','en'):
    a=re.search(rf'- {l} old: `(.*)`',it);b=re.search(rf'- {l} new: `(.*)`',it)
    a,b=[x[1].replace('⏎⏎','\n\n') for x in(a,b)]
    if t.count(a)!=1 or o.count(a)!=1: print('BAD',it[:30],l,t.count(a),o.count(a))
    i=t.find(a); sp.append((i,i+len(a),it[:4])); o=o.replace(a,b,1)
sp.sort()
for x,y in zip(sp,sp[1:]):
  if x[1]>y[0]: print('overlap',x,y)
R=r'(?ms)^## (?:默想|Meditation)\n(.*?)(?=^::en|\Z)'
for m in re.findall(R,o): print(len(m.strip().split('\n\n')),len(re.findall('[\u4e00-\u9fff]',m)),len(m.split()))
print(len(re.sub(R,'',o).encode())); open('16apptest.md','w').write(o)

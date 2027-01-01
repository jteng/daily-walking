import re
t=open('14.v2.md',encoding='utf8').read();o=t;r=open('14.zh.md',encoding='utf8').read()
p=re.findall(r'- (zh|en) old: `(.*)`\n- \1 new: `(.*)`',r);s=[]
assert len(p)==len(re.findall(' old: ',r))
for l,a,b in p:
    if o.count(a)!=1: print('COUNT',o.count(a),a)
    i=o.find(a);s.append((i,i+len(a)));t=t.replace(a,b)
s.sort();print('overlap',[x for x,y in zip(s,s[1:]) if x[1]>y[0]],len(p))
open('14.zhtest.md','w',encoding='utf8').write(t)

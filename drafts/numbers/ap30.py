import re
t=open('30.v2.md').read();r=open('r30zh.md').read()
for l in ('zh','en'):
  for o,n in re.findall(rf'- {l} old: `(.*)`\n- {l} new: `(.*)`',r):
    o,n=[x.replace('⏎','\n') for x in(o,n)]
    if t.count(o)!=1: print('BAD',t.count(o),o[:40])
    t=t.replace(o,n)
open('30.zhtest.md','w').write(t)

import re
t=open('31.draft1.md').read();r=open('theo31rep.md').read()
for lang in('zh','en'):
  for o,n in re.findall(rf'- {lang} old: `(.*)`\n- {lang} new: `(.*)`',r):
    if t.count(o)!=1: print('BAD',t.count(o),o)
    t=t.replace(o,n)
open('theo31tmp.md','w').write(t)

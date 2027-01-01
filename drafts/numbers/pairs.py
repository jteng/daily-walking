# pairs.py FILE REPORT [skip item numbers]: applies every sequential old/new pair (several per item allowed)
import re,sys
f,rep=sys.argv[1:3]; skip=set(sys.argv[3:]); s=open(f).read(); item=None; old={}; n=0
for L in open(rep):
    m=re.match(r'\s*### (\d+)\.',L)
    if m: item=m.group(1); old={}; continue
    m=re.match(r'\s*- (zh|en) (old|new): `(.*)`\s*$',L)
    if not m: continue
    l,k,t=m.groups()
    if k=='old': old[l]=t; continue
    if item in skip or l not in old: continue
    o=old.pop(l)
    if s.count(o)!=1: print('FAIL',item,l,s.count(o),o[:70]); continue
    s=s.replace(o,t); n+=1
open(f,'w').write(s); print('applied',n)

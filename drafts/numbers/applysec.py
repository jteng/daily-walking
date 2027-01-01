import re,sys
f,rep=sys.argv[1],sys.argv[2]; skip=set(sys.argv[3:])
t=open(f).read(); secs=re.split(r'\n(?=###\s)',open(rep).read()); fails=[]; n=0
for s in secs:
    h=s.splitlines()[0]
    m=re.match(r'###\s*(\w+)',h); num=m.group(1).rstrip('.') if m else ''
    if num in skip: continue
    pairs=[]; old=None
    for line in s.splitlines():
        m=re.match(r'\s*-\s*(?:zh|en)\s+old:\s*(?:`(.+)`|(.+?))\s*$',line)
        if m: old=m.group(1) if m.group(1) is not None else m.group(2); continue
        m=re.match(r'\s*-\s*(?:zh|en)\s+new:\s*(?:`(.*)`|(.*?))\s*$',line)
        if m and old is not None: pairs.append((old,m.group(1) if m.group(1) is not None else m.group(2))); old=None
    if not pairs: continue
    if all(t.count(a)==1 for a,b in pairs):
        for a,b in pairs: t=t.replace(a,b); n+=1
    else: fails.append(h[:80])
open(f,'w').write(t); print('applied',n,'FAILED:',fails)

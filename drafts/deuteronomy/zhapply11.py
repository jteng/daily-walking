import re,sys
D=sys.argv[1];t=open(D+'/11.v2.md').read();r=open(D+'/11.zhrep.md').read();n=t
for k in('zh','en'):
  for o,w in re.findall(r'- %s old: `(.*)`\n- %s new: `(.*)`'%(k,k),r):
    if t.count(o)!=1 or n.count(o)!=1: print('BAD',t.count(o),n.count(o),o)
    n=n.replace(o,w)
open(D+'/11.zhtest.md','w').write(n)
def study(s):
  z,e=s.split('::en');return len((z.split('## 默想')[0]+'::en'+e.split('## Meditation')[0]).encode())
print(study(t),study(n),len(n.split('::en')[0].split('## 默想')[1]))

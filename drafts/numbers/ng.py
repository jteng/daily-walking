import re
def med(f):
    t=open(f,encoding='utf8').read().split('::en')[0]; return t[t.index('## 默想'):]
m=med('/tmp/claude-0/20t.md')
fs={('%02d'%i):med('%02d.%s.md'%(i,'v3' if i==19 else 'final')) for i in range(20)}
seen=set();i=0
while i<len(m):
    best=0
    for L in range(40,6,-1):
        s=m[i:i+L]
        if len(s)==L and '\n' not in s:
            h=[k for k,v in fs.items() if s in v]
            if h: print(s,h); best=L;break
    i+=best or 1
print(len(re.findall('[\u4e00-\u9fff]',m)))

import re
def med(f):
    t=open(f,encoding='utf8').read().split('::en')[0]; return t[t.index('## 默想'):]
m=med('28.v2.md'); fs={}
for i in range(28):
    fs['%02d'%i]=med('%02d.%s.md'%(i,'final' if i<=20 else 'v3' if i in(21,22,23,24,26) else 'v2' if i==25 else 'draft1'))
i=0
while i<len(m):
    b=0
    for L in range(40,5,-1):
        s=m[i:i+L]
        if len(s)==L and '\n' not in s:
            h=[k for k,v in fs.items() if s in v]
            if h: print(s,h); b=L;break
    i+=b or 1
print(len(re.findall('[\u4e00-\u9fff]',m)))

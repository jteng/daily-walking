import re
t=open('36.md').read()
for h,e in (("## 默想","::en"),("## Meditation",None)):
    a=t.index(h); m=t[a:t.index(e)] if e else t[a:]
    print(h,len([p for p in m.split("\n\n") if p.strip()])-1)
print(re.findall(r'.{6}但\d.{4}',t), t.count('不是'))

import re
def med(f):
    s=open(f).read();s=s[:s.index('::en')];return s[s.rindex('## 默想'):]
t=med('16.v2.md')
for f in ['09.final','10.final','11.final','12.final','13.v3','14.v3','15.v2']:
    o=med(f+'.md');i=0;r=[]
    while i<len(t):
        n=0
        while i+n<len(t) and t[i:i+n+1] in o:n+=1
        if n>=6:r.append(t[i:i+n].replace('\n','/'))
        i+=max(n,1)
    print(f,r)

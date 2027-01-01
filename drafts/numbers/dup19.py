import re,glob
def med(f):
    t=open(f).read().split('::en')[0]; return t[t.index('**默想：**'):]
m=med('19.v2.md'); 
fs=[f'{i:02d}.final.md' for i in range(17)]+['17.v3.md','18.v3.md','20.draft1.md']
for f in fs:
    o=med(f); i=0
    while i<len(m):
        n=0
        while i+n<len(m) and m[i:i+n+1] in o: n+=1
        if n>=7: print(f,repr(m[i:i+n])); i+=n
        else: i+=1

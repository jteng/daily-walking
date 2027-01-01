def med(f):
    t=open(f).read().split('::en')[0]; return t[t.index('**默想：**'):]
m=med('30.v2.md'); o={}
fs=[f'{i:02d}.final.md' for i in range(25)]+[f'{i}.v3.md' for i in range(25,29)]+['29.v2.md','31.draft1.md','32.draft1.md']
for f in fs:
    try:o=med(f)
    except Exception as e: print(f,e);continue
    i=0
    while i<len(m):
        n=0
        while i+n<len(m) and m[i:i+n+1] in o: n+=1
        if n>=6: print(f,repr(m[i:i+n])); i+=n
        else: i+=1

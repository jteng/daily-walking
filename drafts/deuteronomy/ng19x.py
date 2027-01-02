import re
def med(f):
    t=open(f).read(); z=t.split('::zh')[1].split('\n::en')[0]
    return re.sub(r'「[^」]*」(?=（)','',z.split('## 默想')[1])
a=med('19.v2.md');n=6
for c,f in [(i,f'{i}.final.md') for i in range(11,17)]+[(17,'17.v3.md'),(18,'18.v3.md')]:
    b=med(f);i=0;o=[]
    while i<len(a):
        k=0
        while i+k<len(a) and a[i:i+k+1] in b:k+=1
        if k>=n:o.append(a[i:i+k].strip());i+=k
        else:i+=1
    print(c,o)
print(len(re.findall(r'[\u4e00-\u9fff]',a)))

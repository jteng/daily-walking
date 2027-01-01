import re,glob
def med(f):
    t=open(f).read().split('\n::en')[0]
    return t.split('## 默想',1)[1]
m=med('24.v2.md'); c=re.sub(r'[^\u4e00-\u9fff]','|',m)
print('chars',len(re.findall(r'[\u4e00-\u9fff]',m)))
fs=sorted(glob.glob('[01]?.final.md'))+['20.final.md','21.v2.md','22.v3.md','23.v2.md','26.draft1.md']
for f in fs:
    o=re.sub(r'[^\u4e00-\u9fff]','|',med(f)); i=0;r=[]
    while i<len(c):
        n=0
        while i+n<len(c) and c[i+n]!='|' and c[i:i+n+1] in o:n+=1
        if n>=5:r.append(c[i:i+n]);i+=n
        else:i+=1
    print(f,r)

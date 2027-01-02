import re
t=open('12.v2.md',encoding='utf8').read(); o=t
L=open('12.zhitems.txt',encoding='utf8').read().split('\n'); ol=None;n=0
spans=[]
for l in L:
    m=re.match(r'- (zh|en) (old|new): `(.*)`$',l)
    if not m:
        if l.startswith('- '):print('BAD',l)
        continue
    if m[2]=='old':
        ol=m[3]
        if o.count(ol)!=1:print('COUNT',o.count(ol),ol)
        i=o.find(ol);spans.append((i,i+len(ol)))
    else: t=t.replace(ol,m[3],1);n+=1
spans.sort()
for a,b in zip(spans,spans[1:]):
    if a[1]>b[0]:print('OVERLAP',o[b[0]:b[1]])
print(n);open('12.zhtest.md','w',encoding='utf8').write(t)
import glob
T=''.join(open(f,encoding='utf8').read() for f in glob.glob('/home/user/daily-walking/plans/books/*/*.md'))
print('玛',T.count('撒玛利亚'),'马',T.count('撒马利亚'))

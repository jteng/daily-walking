import re,glob
def med(f):
    t=open(f).read().split('::en')[0]
    return t.split('## 默想')[-1]
def cl(s): return re.sub(r'[^\u4e00-\u9fff]','',s)
m=cl(med('34.v2.md'))
fs=sorted(glob.glob('[012]?.final.md'))
fs=[f for f in fs if int(f[:2])<25]+[f'{i}.v3.md' for i in range(25,33)]+['33.v2.md']
L=7
for f in fs:
    o=cl(med(f)); i=0;h=[]
    while i<len(m)-L:
        if m[i:i+L] in o:
            j=L
            while i+j<=len(m) and m[i:i+j] in o: j+=1
            h.append(m[i:i+j-1]); i+=j
        else: i+=1
    if h: print(f,h)
for k in ['扶着墙','点点头','点了点头','泳','心脏','医生','陪他','绳','发抖','我不知道','停住了','趁着今天','一句话','轻看','死后都要见神','到今天也仍旧','仍旧是神','父爱我们','没有人逼','坐在父右边','喘','收起来']:
    print(k,[(f[:2],med(f).count(k)) for f in fs if k in med(f)])

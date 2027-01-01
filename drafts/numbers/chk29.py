import re,sys,subprocess
sys.path.insert(0,'/home/user/daily-walking'); sys.path.insert(0,'/home/user/daily-walking/scripts')
t=open(__file__.replace('chk29.py','29.md')).read(); zh,en=t.split('::en')
from verse_refs import add_book_to_refs as f
for p,b,l in((zh,'民数记','zh'),(en,'Numbers','en')):
    for x in p.split('\n'):
        y=f(x,b,l)
        s=set(re.findall(r'[\u4e00-\u9fffA-Za-z0-9 一]{1,8}\d+:\d+[^\s，。）);；]*',y))
        if s: print(l,s)
print([len(re.findall('按数照例',zh))])
# ESV quotes
qs=re.findall('"([^"]{6,})"',en)
V=subprocess.run(['python3','scripts/bible_lookup.py']+['4:29:%d'%i for i in range(1,41)]+'4:10:5 4:16:48 4:23:21 23:58:3 5:16:15 15:3:4 11:8:66 58:10:1 58:10:2 58:10:4 58:10:11 58:10:12 58:10:14 58:7:25 62:1:9 43:7:2 51:2:16 51:2:17 40:24:36 58:13:8'.split(),capture_output=True,text=True,cwd='/home/user/daily-walking').stdout
V=' '.join(V.split())
n=lambda s:re.sub(r'[^a-z ]','',re.sub(r'\d+:\d+:\d+ [^|]*\|','',s).lower())
V=' '.join(n(V).split())
for q in qs:
    if ' '.join(n(q).split()) not in V: print('NOT',q)
m=zh[zh.index('## 默想'):]; print('paras',len([p for p in m.split('\n') if p.strip()])-1)
al=7*0
b=365*2+104+12*7+49+7+7+7+98+7; print('bulls',24+14+2+1+1+70+1,'lambs',b)

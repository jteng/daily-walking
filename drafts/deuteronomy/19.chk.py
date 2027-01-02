import re,subprocess,sys
sys.path.insert(0,'/home/user/daily-walking/scripts'); sys.path.insert(0,'/home/user/daily-walking')
t=open(sys.argv[1],encoding='utf8').read()
z,e=t.split('::en')
def paras(s): return len([x for x in s.strip().split('\n\n')])-1
print('paras',paras(z[z.index('## 默想'):]),paras(e[e.index('## Meditation'):]))
from verse_refs import add_book_to_refs
for s,b,l in((z,'申命记','zh'),(e,'Deuteronomy','en')):
    for line in s.split('\n'):
        o=add_book_to_refs(line,b,l)
        if o!=line: print(re.findall(r'(?:[\u4e00-\u9fff]{1,2}|[1-3]? ?[A-Z][a-z]+) ?\d+:\d+[^）)，。,;；]*',str(o)))
norm=lambda s:re.sub(r'[^a-z]','',s.lower().replace('neighbour','neighbor'))
out=subprocess.run(['python3','/home/user/daily-walking/scripts/bible_lookup.py']+[l for l in open('19.refs').read().split()],capture_output=True,text=True,cwd='/home/user/daily-walking').stdout
B=norm(' '.join(x.split('|')[-1] for x in out.split('\n')))
for q in re.findall(r'"([^"]+)"',e):
    if norm(q) not in B: print('EN?',q)

import re,sys
sys.path.insert(0,'/home/user/daily-walking')
import xml.etree.ElementTree as ET
R='/home/user/daily-walking/'
n=lambda s:re.sub(r'[^a-z]+',' ',s.lower()).strip()
all_=n(' '.join((v.text or '') for v in ET.parse(R+'EnglishESVBible.xml').getroot().iter('verse')))
t=open(R and '/tmp/claude-0/-home-user-daily-walking/38093b44-4b56-5411-91f8-c4acda45b760/scratchpad/numbers/35.md').read()
en=t[t.index('::en'):]
for q in re.findall(r'"([^"]+)"',en):
    if not all(n(p) in all_ for p in q.split('. . .')): print('NOT ESV:',q[:120])
from scripts.verse_refs import add_book_to_refs
zh=t[:t.index('::en')]
for L,b,l in((zh,'民数记','zh'),(en,'Numbers','en')):
    for line in L.splitlines():
        o=add_book_to_refs(line,b,l)
        if o!=line:
            s=set(re.findall(r'(?:民数记|Numbers|Num|民)\s?\d+:\d+',o)); print(sorted(s))
m=t[t.index('## 默想'):t.index('::en')];print('paras zh',len([x for x in m.split('\n\n')[1:] if x.strip()]))
m=en[en.index('## Meditation'):];print('paras en',len([x for x in m.split('\n\n')[1:] if x.strip()]))

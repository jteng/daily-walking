import re,sys
sys.path.insert(0,'/home/user/daily-walking')
import xml.etree.ElementTree as ET
t=open('27.md').read();i=t.index('\n::en')
def load(f):
    r=ET.parse('/home/user/daily-walking/'+f).getroot()
    return [ (v.text or '') for v in r.iter('verse')]
e=' '.join(load('EnglishESVBible.xml'));n=lambda s:re.sub(r'[^a-z ]','',re.sub(r'\s+',' ',s.replace('’',"'")).lower()).strip()
E=re.sub(' +',' ',n(e))
for q in re.findall(r'"([^"]+)"',t[i:]):
    if re.sub(' +',' ',n(q)) not in E: print('NOT ESV:',q)
m=t[t.index('## 默想'):i];print('zh paras',len([p for p in m.split('\n')[1:] if p.strip()]))
m=t[t.index('## Meditation'):];print('en paras',len([p for p in m.split('\n')[1:] if p.strip()]))
from scripts.verse_refs import add_book_to_refs
for l in t[:i].split('\n'):
    r=add_book_to_refs(l,'民数记','zh')
    for a in re.findall(r'.{0,3}\d+:\d+[-\d、]*',r): print(a,end=' | ')
print()
for l in t[i:].split('\n'):
    r=add_book_to_refs(l,'Numbers','en')
    for a in re.findall(r'\S* ?\d+:\d+[-–\d, ]*',r): print(a,end=' | ')

import sys,re
sys.path.insert(0,'/home/user/daily-walking');sys.path.insert(0,'/home/user/daily-walking/scripts')
from scripts.verse_refs import add_book_to_refs as f
t=open('/tmp/claude-0/-home-user-daily-walking/38093b44-4b56-5411-91f8-c4acda45b760/scratchpad/deuteronomy/08.md',encoding='utf8').read()
z,e=t.split('::en')
for s,b,l in((z,'申命记','zh'),(e,'Deuteronomy','en')):
    for line in s.split('\n'):
        o=f(line,b,l)
        o=o if isinstance(o,str) else str(o)
        for m in re.finditer(r'.{0,24}\d+:\d+[–\-0-9、, ]*',o): 
            print(l,m.group()[-60:])
# English quotes vs ESV
import xml.etree.ElementTree as ET
txt=re.sub(r'<[^>]+>',' ',open('/home/user/daily-walking/EnglishESVBible.xml',encoding='utf8').read())
n=lambda s:re.sub(r'[^a-z ]','',re.sub(r'\s+',' ',s.lower().replace('-',' '))).strip()
T=re.sub(' +',' ',n(txt))
for q in re.findall(r'"([^"]+)"',e):
    if re.sub(' +',' ',n(q)) not in T: print('ESV?',q)

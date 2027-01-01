import sys,re; sys.path[:0]=['/home/user/daily-walking/scripts','/home/user/daily-walking']
from verse_refs import add_book_to_refs as f
s=open('07.md').read(); z,e=s.split('\n::en\n')
for t,b,l in((z,'申命记','zh'),(e,'Deuteronomy','en')):
    for L in t.split('\n')[6 if l=='zh' else 0:]:
        r=f(L,b,l)
        print(l,re.findall(r'(?:[\u4e00-\u9fff]{1,6}|[1-3]? ?[A-Z][a-z]+\.?) ?\d+:\d+[–\-、,; \d:]*',r)) if re.search(r'\d:\d',L) else 0
# ESV fragments
import xml.etree.ElementTree as ET
raw=re.sub(r'<[^>]+>','',open('/home/user/daily-walking/EnglishESVBible.xml',encoding='utf8').read()); n=lambda x:re.sub(r'[^a-z ]','',re.sub(r'\s+',' ',x.replace('-',' ')).lower()).strip()
R=n(raw)
for q in re.findall(r'"([^"]+)"',e):
    for p in q.split('...'):
        if n(p) not in R: print('ESV?',p)

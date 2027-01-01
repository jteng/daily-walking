import re,sys,html
sys.path.insert(0,'/home/user/daily-walking/scripts')
x=open('/home/user/daily-walking/EnglishESVBible.xml').read()
n=lambda s:re.sub(r'[^a-z ]','',re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',html.unescape(s)).replace('\u2014',' ').replace('-',' ')).lower()).strip()
X=re.sub(' +',' ',n(x))
e=open('09.md').read().split('::en')[1]
for q in re.findall(r'"([^"]+)"',e):
  for s in q.split('...'):
    k=re.sub(' +',' ',n(s))
    if k and k not in X: print('NOT ESV:',q)
from verse_refs import add_book_to_refs
z,e=open('09.md').read().split('::en')
for t,b,l in((z,'申命记','zh'),(e,'Deuteronomy','en')):
  out='\n'.join(add_book_to_refs(s,b,l) for s in t.split('\n'))
  print(sorted(set(re.findall(r'(?:[\u4e00-\u9fff]{1,5}|[1-3]? ?[A-Z][a-z]+) ?\d+:\d+',out))))
print(re.findall(r'[但拿]\d+:',z), re.findall(r'\b(?:color|honor|favor|savior|neighbor|recogniz\w+)\b',e,re.I))

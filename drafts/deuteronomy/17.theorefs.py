import sys,re
sys.path.insert(0,'/home/user/daily-walking/scripts')
from verse_refs import add_book_to_refs as f
z,e=open(sys.argv[1]).read().split('::en')
for t,b,l in((z,'申命记','zh'),(e,'Deuteronomy','en')):
  for p in t.split('\n'):
    q=f(p,b,l)
    if q!=p: print(re.findall(r'[^（(，；;。 ]{0,12}\d+:\d+[^）)]{0,8}',q if isinstance(q,str) else str(q)))

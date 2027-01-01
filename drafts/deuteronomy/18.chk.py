import sys,re
sys.path.insert(0,'/home/user/daily-walking/scripts'); sys.path.insert(0,'/home/user/daily-walking')
from verse_refs import add_book_to_refs
import subprocess
t=open('/tmp/claude-0/-home-user-daily-walking/38093b44-4b56-5411-91f8-c4acda45b760/scratchpad/deuteronomy/18.md',encoding='utf8').read()
z,e=t.split('::en')
for s,b,l in((z,'申命记','zh'),(e,'Deuteronomy','en')):
    for L in s.split('\n'):
        o=add_book_to_refs(L,b,l)
        print(l,re.findall(r'[^\s（(；，、。:]{0,8} ?\d+:\d+[–\-\d]*',o)) if re.search(r'\d:\d',o) else 0
# ESV quote check
v={}
for q in re.findall(r'"([^"]{12,})"',e): print('Q',q)

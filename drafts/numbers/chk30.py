import sys,re
sys.path.insert(0,'/home/user/daily-walking/scripts')
from verse_refs import add_book_to_refs as a
t=open('30.md',encoding='utf8').read();z,e=t.split('::en')
for s,b,l in((z,'民数记','zh'),(e,'Numbers','en')):
    for ln in s.splitlines():
        o=a(ln,b,l)
        if o!=ln: print(re.findall(r'[^\s（(；;，,、]{0,12}\d+:\d+[^\s）)]{0,6}',o))

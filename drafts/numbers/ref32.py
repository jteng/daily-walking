import sys,re; sys.path.insert(0,"/home/user/daily-walking/scripts"); sys.path.insert(0,"/home/user/daily-walking")
from verse_refs import add_book_to_refs as f
t=open("32.md",encoding="utf8").read(); z,e=t.split("::en")
for s,b,l in((z,"民数记","zh"),(e,"Numbers","en")):
    for line in s.splitlines():
        o=f(line,b,l)
        if o!=line: print(l, re.findall(r"[^\s（(「]{0,14}\d+:\d+[^\s）)]*",str(o)))

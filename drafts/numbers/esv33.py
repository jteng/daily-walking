import re,subprocess,sys
W="/tmp/claude-0/-home-user-daily-walking/38093b44-4b56-5411-91f8-c4acda45b760/scratchpad/numbers/33.md"
sys.path.insert(0,"scripts")
t=open(W,encoding="utf8").read(); en=t[t.index("::en"):]
refs=[f"4:33:{i}" for i in range(1,57)]+"4:9:18 5:8:2 19:56:8 5:20:16 5:9:5 43:18:36 7:3:6 51:3:5 12:25:21 46:10:11 58:11:13 58:11:16 58:4:15 42:9:51 42:9:31 46:5:7 43:14:6 43:19:17 43:16:28 60:2:11 6:23:13 2:12:13".split()
b=subprocess.run(["python3","scripts/bible_lookup.py"]+refs,capture_output=True,text=True).stdout
n=lambda s:re.sub(r"[^a-z0-9 ]","",s.lower().replace("-"," ")).strip()
B=re.sub(r" +"," ",n(b))
for q in re.findall(r'"([^"]+)"',en):
    if re.sub(r" +"," ",n(q)) not in B: print("CHECK:",q)
from verse_refs import add_book_to_refs as a
for l,bk in (("zh","民数记"),("en","Numbers")):
    s=t[:t.index("::en")] if l=="zh" else en
    for line in s.splitlines():
        r=a(line,bk,l)
        if r!=line: print(l,re.findall(r"[^\s（(；;，,]{0,10}\d+:\d+[^）);；，。]*",str(r))[:12])

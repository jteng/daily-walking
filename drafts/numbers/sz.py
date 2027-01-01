import sys
for f in sys.argv[1:]:
    t=open(f+".md",encoding="utf8").read()
    a=t.index("## 默想"); b=t.index("::en"); c=t.index("## Meditation"); n=lambda s:len(s.encode())
    print(f,"study",n(t[:a]+t[b:c]),"zh",n(t[a:b]),"en",n(t[c:]))

import re,sys
for f in sys.argv[1:]:
    t=open(f+".md",encoding="utf8").read(); m=t[t.index("## 默想"):t.index("::en")]; print(f,"meditation Han",len(re.findall(r"[\u4e00-\u9fff]",m)))

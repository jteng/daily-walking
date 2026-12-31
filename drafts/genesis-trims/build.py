# build.py NN... : put NN.med.md into orig/NN.md -> NN.md ; report counts
import re,sys
for n in sys.argv[1:]:
    o=open(f"orig/{n}.md",encoding="utf8").read(); m=open(f"{n}.med.md",encoding="utf8").read()
    zh,en=[x.strip() for x in m.split("::zh\n",1)[1].split("::en\n",1)]
    a,b=o.split("\n::en",1)
    i=a.index("\n## 默想\n"); j=b.index("\n## Meditation\n")
    r=a[:i]+"\n## 默想\n\n"+zh+"\n\n::en"+b[:j]+"\n## Meditation\n\n"+en+"\n"
    open(f"{n}.md","w",encoding="utf8").write(r)
    print(n,"han",len(re.findall(r"[\u4e00-\u9fff]",zh)),"en words",len(re.findall(r"[A-Za-z][A-Za-z'’]*",en)),"paras",zh.count("\n\n")+1,en.count("\n\n")+1)

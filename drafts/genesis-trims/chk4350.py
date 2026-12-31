import re,subprocess
def med(s):
    a,b=s.split("\n::en",1); return a.split("\n## 默想\n")[1],b.split("\n## Meditation\n")[1]
for n in range(43,51):
    o=open(f"orig/{n}.md").read(); m=open(f"{n}.md").read()
    oz,oe=med(o); mz,me=med(m)
    print("==",n,"old",len(re.findall(r"[\u4e00-\u9fff]",oz)),len(re.findall(r"[A-Za-z][A-Za-z'’]*",oe)),"new",len(re.findall(r"[\u4e00-\u9fff]",mz)),len(re.findall(r"[A-Za-z][A-Za-z'’]*",me)))
    for q in re.findall(r'"[^"]+"',me):
        if q.strip('".,') not in oe: print("  EN q not orig:",q)
    for q in re.findall(r'「[^」]+」',mz):
        if q not in oz: print("  ZH q not orig:",q)
    for lab,x,y in(("zh",mz,oz),("en",me,oe)):
        for s in re.findall(r'[^。？！\n]+[。？！]?' if lab=="zh" else r'[^.?!\n]+[.?!]?',x):
            if s.strip() and s.strip() not in y: print("  NEW",lab,s.strip())
    r=[subprocess.run(["python3","/home/user/daily-walking/scripts/check_cuv_quotes.py",f],capture_output=True,text=True).stdout for f in(f"orig/{n}.md",f"{n}.md")]
    f=[{l.strip() for l in x.replace("orig/","").split("\n")} for x in r]
    print("  flags lines",len(f[0]),len(f[1])); [print("  +",re.sub(r'\s+',' ',l)) for l in f[1]-f[0]]

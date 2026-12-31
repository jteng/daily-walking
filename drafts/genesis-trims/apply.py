# apply.py REPORT CH... [-s skip items] : split at "# NN", apply pairs to NN.med.md
import re,sys
a=sys.argv[1:]; skip=set()
if "-s" in a: i=a.index("-s"); skip=set(a[i+1:]); a=a[:i]
t=open(a[0],encoding="utf8").read()
sec=re.split(r"^# (\d\d)\b.*$",t,flags=re.M)
for n,body in zip(sec[1::2],sec[2::2]):
    if len(a)>1 and n not in a[1:]: continue
    p=n+".med.md"; s=open(p,encoding="utf8").read(); ok=0
    for it in re.split(r"^### ",body,flags=re.M)[1:]:
        num=re.match(r"\d+",it).group()
        if num in skip: continue
        for lang in("zh","en"):
            o=re.findall(rf"^\s*- {lang} old: `(.*)`\s*$",it,re.M); w=re.findall(rf"^\s*- {lang} new: `(.*)`\s*$",it,re.M)
            if len(o)!=len(w): print("PAIRS?",n,num,lang,len(o),len(w))
            for x,y in zip(o,w):
                if s.count(x)==1: s=s.replace(x,y); ok+=1
                else: print("FAIL",n,num,lang,s.count(x),x)
    open(p,"w",encoding="utf8").write(s); print(n,"applied",ok)

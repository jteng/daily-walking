t=open("07.v2.md",encoding="utf8").read(); o=t; out=[];n=0;spans=[]
p=None
def rep(a,b):
    global t
    assert o.count(a)==1,(o.count(a),a); assert t.count(a)==1,a
    s=o.index(a); spans.append((s,s+len(a))); t=t.replace(a,b)
for l in open("07.zhwork.txt",encoding="utf8").read().split("\n"):
    if not l: continue
    k,r=l.split("|",1)
    if k in"SC":
        n+=1; h,w=r.split("|",1); out.append(f"\n### {n}. {'should-fix' if k=='S' else 'consider'}: {h}\n{w}")
    elif k in "ZE": p=r; out.append(f"- {'zh' if k=='Z' else 'en'} old: `{r}`")
    else: rep(p,r); out.append(f"- {'zh' if k=='z' else 'en'} new: `{r}`")
spans.sort(); assert all(a[1]<=b[0] for a,b in zip(spans,spans[1:]))
open("07.zhtest.md","w",encoding="utf8").write(t); print("\n".join(out))

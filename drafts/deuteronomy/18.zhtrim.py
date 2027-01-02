import re
r=open("18.zhrep.md",encoding="utf8").read()
def s(a,b):
    global r
    assert r.count(a)==1,(r.count(a),a); r=r.replace(a,b)
s("究竟是哪一种，我们不能断定，意思却清楚：","我们不能断定是哪一种，意思却清楚：")
s("「讨」在这里是追究的意思。前面说「过阴的」直译是求问死人，那个「求问」，原文也是这个动词，意思却不同。","「讨」在这里是追究的意思。原文同前面「求问死人的」是一个动词，意思却不同。")
s("- zh new: `。灾没有降下来，并不是神的话落了空。`","- zh new: `，神的话并没有落空。`")
s("- zh new: `17:12-13说有人「擅敢」不听审判，与这里的","- zh new: `17:12-13的「擅敢」，与这里的")
s("基督却站在罪人的地位上，替他们受了这追讨，死在十字架上。`","基督却站在罪人的地位上受了这追讨，死在十字架上。`")
s("讲的正是看得见的事：","讲的正是眼睛看见的事：")
items=re.split(r"(?m)^(?=### )",r)[1:]
drop={3,11,22,25}
out=[];n=0
for it in items:
    k=int(re.match(r"### (\d+)",it)[1])
    if k in drop: continue
    n+=1; it=re.sub(r"^### \d+",f"### {n}",it)
    if k==23: it=it.replace("consider: 同上","consider: 「他的福分」会听成他自己所享的福\n照徒3:25改作「因他得福」。")
    out.append(it)
open("18.zhrep.md","w",encoding="utf8").write("".join(out))

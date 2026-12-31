# getrep.py AGENTID OUT : save an agent's last hand-back report
import json,sys
p=f"/tmp/claude-0/-home-user-daily-walking/38093b44-4b56-5411-91f8-c4acda45b760/tasks/{sys.argv[1]}.output"
best=""
for l in open(p,encoding="utf8"):
    try:o=json.loads(l)
    except: continue
    c=(o.get("message") or {}).get("content")
    if o.get("type")!="assistant" or not isinstance(c,list): continue
    for b in c:
        for s in ([b.get("text","")] if b.get("type")=="text" else [v for v in b.get("input",{}).values() if isinstance(v,str)] if b.get("name")=="SubagentHandback" else []):
            if "### 1." in s: best=s
open(sys.argv[2],"w",encoding="utf8").write(best); print(len(best), best.count("\n### "))

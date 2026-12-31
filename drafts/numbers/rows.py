# rows.py OUT DATE CH... : review-log rows from NN.theo/app/zh.md ("Verdict" and "Review log" lines)
import re,sys
out,date,*chs=sys.argv[1:]; L=[]
for n in chs:
    lab=("Numbers "+str(int(n))) if n!="00" else "Numbers Introduction"
    for k,name in (("theo","theology (Carson/Packer)"),("app","application (Keller/Piper)"),("zh","Chinese (Stephen Tong lens)")):
        t=open(f"{n}.{k}.md",encoding="utf8").read()
        g=re.findall(r"(?:Review log|Summary for the review log|English summary sentence for the review log|English summary for the review log)[^:：]*[:：]\**\s*(.+)",t)
        v="修改后可用" if k=="zh" and "修改后可用" in t else (re.findall(r"\*\*(?:Verdict|结论)[:：]\s*\**\s*([^(.;,*]+)",t) or [None])[-1]
        if not g or not v: print("MISSING",n,k,bool(g),v); continue
        L.append(f"| {lab} | {date} | {name} | {v.strip()}, applied | {g[-1].strip().replace('|','/')} |")
open(out,"w",encoding="utf8").write("\n".join(L)+"\n"); print(len(L),"rows")

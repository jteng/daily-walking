# mkconf.py A B ENTRIES : reads noteA_B.json {note, med, quote}, writes cAB.json
import json,re,sys
a,b,e=sys.argv[1],sys.argv[2],int(sys.argv[3]); d=json.load(open(f'n{a}{b}.json',encoding='utf8'))
def T(n):
    t=open(n+'.md',encoding='utf8').read(); return re.search(r'title: (.*)',t)[1]+" / "+re.search(r'title_en: (.*)',t)[1]
d.update(a=a,b=b,anchor="@@",entries=e,titles="Deuteronomy %d (%s) and Deuteronomy %d (%s)"%(int(a),T(a),int(b),T(b)))
d.setdefault("quote","only dialogue, prayer and marked literal renderings are flagged.")
json.dump(d,open(f'c{a}{b}.json','w',encoding='utf8'),ensure_ascii=False); print(d['titles'])

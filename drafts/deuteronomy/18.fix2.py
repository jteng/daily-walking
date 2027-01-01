p='18.md'; t=open(p,encoding='utf8').read()
R=[
("约拿并不因此成了假先知。",""),(" That did not make Jonah a false prophet.",""),
("（民18:20），那一章已经讲过。申命记","（民18:20）。申命记"),(" (Num 18:20), and we have looked at that chapter already. Deut"," (Num 18:20). Deut"),
("原文是同一个词根，意思是狂妄。","原文是同一个词根。"),(" They describe arrogance.",""),
("He had told his disciples long before that people","He had already told his disciples that people"),
]
for a,b in R:
    assert t.count(a)==1,(t.count(a),a[:50]); t=t.replace(a,b)
open(p,'w',encoding='utf8').write(t)

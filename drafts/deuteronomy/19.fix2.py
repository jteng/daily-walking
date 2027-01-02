p='19.md'; t=open(p,encoding='utf8').read()
R=[
('a charge "stands" on the word','a charge is to stand on the word'),
("（27:17），那一段里有好几样，都是背着人作的事。","（27:17）。"),
(" (27:17), in a list that includes several other things done where no one sees."," (27:17)."),
("神若照他起的誓扩张境界，就要在这三座之外，再添三座。地大了，路又远了，逃命的人仍要赶得到。","神若照他起的誓扩张境界，就要再添三座：地大了，路远了，逃命的人仍要赶得到。"),
("同一把斧头，同一个结果，在人看来也许都一样；神却要人问明白，他素来恨不恨这个人。","人只看见死了一个人；神却要人问明白，他素来恨不恨这个邻舍。"),
("The same axe and the same death might look alike to us in either case. God has people ask whether this man had hated the other.","All that people see at first is that someone is dead. God has them ask whether this man had hated his neighbour."),
("神给全民定了境界，也给每一家定了地界。地是他所赐的产业，一家人靠它吃饭。挪移地界，","神给全民定了境界，也给每一家分了产业，一家人靠它吃饭。挪移地界，"),
("God gave the nation its borders, and he gave each family its own. The land was an inheritance from him, and a household lived on it.","God gave the nation its borders, and he gave each family its inheritance, and a household lived on it."),
]
for a,b in R:
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
open(p,'w',encoding='utf8').write(t)

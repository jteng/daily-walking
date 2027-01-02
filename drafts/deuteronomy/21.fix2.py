t=open('21.md',encoding='utf8').read()
R=[
("「惩治」和第8章神「管教」百姓，原文是同一个动词（申8:5）。",""),
(" The verb is the one used in chapter 8 when God \"disciplines\" his people (Deut 8:5).",""),
("第19章讲过误杀和谋杀，那里都知道凶手是谁。这里人倒在田野，没有见证，也没有线索。","第19章讲杀人的事，凶手是谁，都知道。这里有人倒在田野，却没有见证。"),
("Chapter 19 spoke of accidental killing and of murder, and in both the killer was known. Here someone lies dead in the open country, with no witness and no clue.","In chapter 19 it was known who had killed. Here someone lies dead in the open country, and there is no witness."),
("前两种同21:8-9最相合","前两种同申21:8-9最相合"),
("The first two fit 21:8–9 best","The first two fit Deut 21:8–9 best"),
("（撒下21:9-10）","（撒下21:8-10）"),("(2 Sam 21:9–10)","(2 Sam 21:8–10)"),
("说同样的话",""),
]
for a,b in R[:-1]:
    assert t.count(a)==1,(t.count(a),a)
    t=t.replace(a,b)
open('21.md','w',encoding='utf8').write(t)

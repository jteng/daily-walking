p="15.md";t=open(p,encoding="utf8").read()
R=[
("这个名词，在摩西五经里只有申命记用过。第31章说","第31章说"),
(" Within the five books of Moses the noun is found only in Deuteronomy. Chapter 31 adds"," Chapter 31 adds"),
("经文没有写得更细。头一种同15:9更合得来。无论是哪一种，这一年债主都不可上门去逼弟兄。","头一种同15:9更合得来。无论是哪一种，这一年债主都不可去逼弟兄。"),
("The text gives no further detail. The first view fits 15:9 better. On either view, no creditor might go to his brother's door that year and press him.","The first view fits 15:9 better. On either view, no creditor might press his brother that year."),
("这比喻讲的是神和罪人。我们欠神的","我们欠神的"),
(" The parable is about God and sinners. What we owe God"," What we owe God"),
("头生的公牛有力气，头生的公羊有毛。主人也许会想","主人也许会想"),
("A firstborn bull is strong, and a firstborn ram has wool. An owner might think of using it","An owner might think of using the animal"),
("那些信徒里面，就有很穷的人。","那些信徒里就有很穷的人。"),
("原文直译是，他服事你，是「雇工工价的加倍」。","原文直译是，他服事你，是雇工工价的加倍。"),
]
for a,b in R:
    assert t.count(a)==1,(t.count(a),a[:40]); t=t.replace(a,b)
open(p,"w",encoding="utf8").write(t)

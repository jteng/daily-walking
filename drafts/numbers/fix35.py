p='35.md';t=open(p).read()
R=[("也许有人无意中害死过人。","也许有人无意中使人丧了命。"),
("求你赦免我。那棵树，我也带来了。我不知道拿它怎么办。求你安慰他的母亲和妹妹。求你收留我。","求你饶恕我。那棵树，我也带来了。我不知道拿它怎么办。求你安慰我那位工友的母亲和妹妹。求你收留我。"),
("Comfort his mother and his sister. Take me in.","Comfort the mother and sister of the man who died. Take me in."),
("他就是为存心犯罪的人死的。","存心犯罪的人，他也替他们死了；凡这样投靠他的，神都赦免。"),
("It was for people who sin on purpose that he died.","He died even for people who have sinned on purpose, and God forgives all who flee to him like this."),
("想过拿自己的命去抵，求你听见这一句。","想过结束自己的生命，拿命去抵，求你听见这一句。"),
("只是那位大祭司，他再也见不着了。","只是那位大祭司，已经不在了。"),
("But that high priest he would never see again.","But that high priest was gone."),
("经文说了三次，误杀人的要住到那时候（35:25、28、32），却没有说缘故。","有三节经文说，误杀人的要住到那时候（35:25、28、32），却都没有说缘故。"),
("Three times we are told that the manslayer must stay until then (35:25, 28, 32), and the reason is not given.","Three verses say that the manslayer must stay until then (35:25, 28, 32), and none of them gives the reason."),
("触死了人，主人就有死罪（出21:29）；","触死了人，主人就有死罪，或是罚他出赎命的价银（出21:29-30）；"),
("the owner was liable to death (Exod 21:29).","the owner was liable to death, or to a ransom if one was imposed (Exod 21:29–30)."),
]
for a,b in R:
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
open(p,'w').write(t)

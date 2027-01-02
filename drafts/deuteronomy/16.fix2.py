p='16.md'; t=open(p).read()
R=[
("这是给以色列人在那地上的应许，不是保证今天信主的人生意兴旺，也不能说收成不好的人就是神不喜悦的。","这是给以色列人在那地上的应许，不是保证今天信主的人生意兴旺。"),
("It is no guarantee that the business of believers today will flourish, and no proof that someone whose harvest fails has displeased God.","It is no guarantee that the business of believers today will flourish."),
("神赐的东西会少，赐东西的神仍可以叫人欢喜。",""),
(" God's gifts may be few, and we can still find joy in the God who gives them.",""),
("所以谁也不可用「不可空手」这句话，去逼一个付不起房租的人奉献，或是叫他觉得没有脸进教会。礼物也买不到","所以谁也不可用「不可空手」这句话，去逼一个付不起房租的人奉献。礼物也买不到"),
("from someone who cannot pay the rent, or to make them ashamed to come to church. Nor","from someone who cannot pay the rent. Nor"),
("收割以后，照神","照神"),
("**16:9–12, the Feast of Weeks:** after the reaping they bring a gift, as God has blessed them, and rejoice together with everyone.","**16:9–12, the Feast of Weeks:** they bring a gift, as God has blessed them, and rejoice together with everyone."),
("末了总说，一年三次，不可空手朝见。","末了总说，不可空手朝见。"),
("In summary, three times a year they appear before God, and not empty-handed.","In summary, no one is to come empty-handed."),
("圣经把他的哀歌也收在神百姓的诗歌里。你若","你若"),
(" Scripture has kept his lament too among the songs of God's people. If you"," If you"),
("他们怎样断案","他们怎样断案") if False else ("有的犹太信徒仍旧守着，感谢神为他们列祖所行的事，也在其中记念基督；","有的犹太信徒仍旧守着，也在其中记念基督；"),
("Some Jewish believers still keep them, thanking God for what he did for their fathers and remembering Christ as they do so.","Some Jewish believers still keep them, and remember Christ as they do so."),
("这饼年年回到桌上，父母吃，没有在埃及住过的儿女也吃。摩西对他们说的是：「你从埃及地出来的日子」，好像他们个个都在场。","听摩西说话的人，许多没有在埃及住过，他仍旧对他们说「你从埃及地出来的日子」，好像他们个个都在场。"),
("Year after year this bread comes back to the table. The parents eat it, and so do children who never lived in Egypt. Moses speaks to them all of","Many of those listening to Moses had never lived in Egypt. Yet he speaks to them all of"),
("讲完断案，又讲到祭坛。",""),
("From the courts Moses turns to the altar. ",""),
]
for a,b in R:
    assert t.count(a)==1,(t.count(a),a[:50]); t=t.replace(a,b)
open(p,'w').write(t)

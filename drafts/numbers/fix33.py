p="33.md";t=open(p,encoding="utf8").read()
R=[("百姓在那里得罪了神，许多人死了，就埋在那里。这样的地方，换作我，就空过去了。可是它明明白白地写着","百姓在那里得罪了神，死了的人就埋在那里。这样的地方，我是会留一道空的。可是它明明白白地写着"),
("The people sinned against God there, and many died and were buried.","The people sinned against God there, and those who died were buried."),
("我愿意人家，也愿意神，看我是一个不太费恩典的人。","我愿意人家，也愿意神，看我是一个用不着多少恩典的人。"),
("神要向我那三年追讨的，都向他追讨了；连我后来怎样遮掩，也在里面。他替我死了，葬了。","为我那三年，神公义的审判本该临到我，却临到了他；连我后来怎样遮掩，也在里面。他替我死了，葬了。"),
("All that God had against me for those three years he required of him, and my covering it up afterwards was part of it.","For those three years God's righteous judgment should have come on me, and it came on him, and it was for my covering up afterwards too."),
# merge paragraphs
("第四行和第五行中间，有一道窄窄的空。\n\n那里少了","第四行和第五行中间，有一道窄窄的空。那里少了"),
("there was a narrow gap.\n\nA seaport","there was a narrow gap. A seaport"),
("有些人的空，不是这样来的。那几年是别人害了你，那不是你的罪。你不必对谁都讲；","也许你也有这样一道空，却是别人害了你，才留下来的。那不是你的罪，你也不必对谁都讲；"),
("Some people's gaps did not come about like this. In those years someone else harmed you, and that was not your sin. You need not tell everyone.","Perhaps you have a gap like this too, but it is there because someone harmed you. That was not your sin, and you need not tell everyone."),
("好像我没有欠你那么多。我欠","好像我没有欠你那么多。两样都是我的罪。我欠"),
("as if I did not owe you so much. I owe","as if I did not owe you so much. Both are my sin. I owe"),
("你若也有一处，讲到那里就绕过去，对人","你的路上若有一处，是你自己走错的，一讲到那里就绕过去，对人"),
("If you too have a place that you walk round whenever your story comes to it, you","If there is a place on your road where you yourself went wrong, and you walk round it whenever your story comes there, you"),
]
for a,b in R:
    assert t.count(a)==1,a; t=t.replace(a,b)
open(p,"w",encoding="utf8").write(t)
for h,e in (("## 默想\n","::en"),("## Meditation\n",None)):
    s=t[t.index(h)+len(h):]; s=s[:s.index(e)] if e else s
    print(len([x for x in s.split("\n\n") if x.strip()])-1)

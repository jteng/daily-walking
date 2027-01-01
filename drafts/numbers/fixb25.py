p='/tmp/claude-0/-home-user-daily-walking/38093b44-4b56-5411-91f8-c4acda45b760/scratchpad/numbers/25.md'
t=open(p,encoding='utf8').read()
R=[
('**6. 身体和敬拜。** 许多人认为，身体的事同信仰不相干。这一章却把它们连在一起。神把','**6. 身体也属神。** 神把'),
('**6. The body and worship.** Many people think that what we do with our bodies has nothing to do with faith. This chapter joins the two. God','**6. The body belongs to God too.** God'),
('警戒是真的，出路也是真的。',''),(' The warning is real, and so is the way out.',''),
('地位高的人犯罪，牵动的人更多。',''),(' When people of high rank sin, more people are drawn in.',''),
('奉神的名向人动武，或反对不同民族的人结婚。','奉神的名向人动武。'),
(" in order to use force against people in God's name, or to oppose marriage between people of different nations."," in order to use force against people in God's name."),
('Down below, someone asked them nicely, and they left him.','Down below, a friendly invitation came, and they left him.'),
("and the side he pierced was the Lord Jesus'. He had","and the side he pierced was that of the Lord Jesus. He had"),
]
for a,b in R:
    assert t.count(a)==1,(a,t.count(a)); t=t.replace(a,b)
open(p,'w',encoding='utf8').write(t)

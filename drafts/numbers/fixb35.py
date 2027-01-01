p='35.md';t=open(p).read()
R=[("希伯来书说，主耶稣是「在城门外受苦」的（来13:12）。","希伯来书称主耶稣为我们的大祭司，又说他「在城门外受苦」（来13:12）。"),
('Hebrews says that the Lord Jesus "suffered outside the gate" (Heb 13:12).','Hebrews calls the Lord Jesus our high priest, and says that he "suffered outside the gate" (Heb 13:12).'),
("无意的，不要再一个人担着。","无意的，不要再一个人担着，带到主耶稣这里来。"),
("认你的罪，离开它，逃到主耶稣那里去，信靠他。","认你的罪，离开它，逃到他那里去，信靠他。"),
("do not carry it alone any longer.","do not carry it alone any longer. Bring it to the Lord Jesus."),
("flee to the Lord Jesus, and trust him. He died","flee to him, and trust him. He died"),
]
for a,b in R:
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
open(p,'w').write(t)

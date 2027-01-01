p='16.md'; t=open(p).read()
R=[
("**2. 他也年年上去。**","**2. 他也上去守节。**"),
("主耶稣也年年上去守节。末了那一个逾越节","主耶稣也上去守过节。末了那一个逾越节"),
("神却把他们的名分写进了节期：","神却把他们写进了节期："),
("信他的人来到的，是「天上的耶路撒冷」（来12:22）。",""),
(" Those who believe in him have come to \"the heavenly Jerusalem\" (Heb 12:22).",""),
("不可为了保住名声就压下去；那是看人的外貌。","不可为了保住名声就压下去，该报警就要报警。"),
("it must not be hushed up to save the church's name. That is showing partiality.","it must not be hushed up to save the church's name, and where a crime may have been committed the police should be told."),
("从前雅各立过石柱（创28:18），摩西在西奈山下也立过十二根（出24:4）；到了迦南，","从前雅各和摩西都立过石柱（创28:18；出24:4）；到了迦南，"),
("Jacob had once set up a stone pillar (Gen 28:18), and Moses set up twelve at the foot of Sinai (Exod 24:4).","Jacob and Moses had once set up stone pillars (Gen 28:18; Exod 24:4)."),
("他看各人有多少，不拿别人的尺来量你。","他看的是各人所有的，不拿你去同别人比。"),
]
for a,b in R:
    assert t.count(a)==1,(t.count(a),a[:50]); t=t.replace(a,b)
open(p,'w').write(t)

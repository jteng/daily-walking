s=open('10.md',encoding='utf8').read()
R=[
("人配得灭绝，神不肯灭。","人本该灭绝，神不肯灭。"),
("后面又写着，这是「为要叫你得福」。","后面又写着，「为要叫你得福」。"),
("耶稣基督就是神；他和父不是两位神。","耶稣基督就是神；父与子有分别，却不是两位神。"),
("Jesus Christ is God, and he and the Father are not two gods.","Jesus Christ is God. The Father and the Son are distinct, and yet they are not two gods."),
("别的支派要分到成片的田地，他们没有，「耶和华是他的产业」；这话在民数记第18章讲过。神也没有因此就不管他们吃什么：申命记一再吩咐百姓，不可丢下城里的利未人（12:12、19）。",
 "别的支派要分到成片的田地，他们没有，「耶和华是他的产业」；这话在民数记第18章讲过。神也吩咐百姓，不可丢下城里的利未人（12:12、19）。"),
(" Nor did God leave them with nothing to eat. Deuteronomy tells the people again and again not to neglect the Levites in their towns (12:12, 19)."," God also told the people not to neglect the Levites in their towns (12:12, 19)."),
("听见这话，人也许会心里一紧，以为神要算账了。读的时候请留意，这个问题前面写了什么，后面又写了什么。","听见这话，人也许会心里一紧，以为神要算账了。请留意，这个问题前后都写了什么。"),
("As you read, notice what is written before the question, and what is written after it.","Notice what is written before the question, and what is written after it."),
("地名同民数记不完全一样（那里说亚伦死在何珥山），民数记第33章已经列过几种解释。","地名同民数记不完全一样（那里说亚伦死在何珥山），读民数记第33章的时候，已经列过几种解释。"),
("「不以貌取人」，原文是「不抬举人的脸」，就是断案的时候不看来的是谁。","「不以貌取人」，就是断案的时候不看来的是谁。"),
("\"Is not partial\" is literally \"does not lift up faces\": when he judges a case, he does not look to see who has come in.","When he judges a case, he does not look to see who has come in."),
("人总想拿一样东西交给神，神要的是人自己。","人总想拿一样东西交给神，神要的却是人自己。"),
]
for o,n in R:
    if s.count(o)!=1: print(s.count(o),o[:80])
    s=s.replace(o,n)
open('10.md','w',encoding='utf8').write(s)

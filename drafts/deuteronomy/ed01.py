p='01.md';t=open(p,encoding='utf8').read()
def r(a,b,c=1):
    global t
    assert t.count(a)==1,(t.count(a),a)
    t=t.replace(a,b)
def para(start,new):
    global t
    L=t.split('\n'); k=[i for i,l in enumerate(L) if l.startswith(start)]
    assert len(k)==1,(len(k),start); L[k[0]]=new; t='\n'.join(L)
# sec 1
r('这四十年也不全是耽误，他们在西奈山下住了将近一年，领受律法，建造会幕。可是经文把两个数目并排放着，没有解释，读的人自然要问：那么近的地方，怎么走了这么久？这一章就是回答。','四十年里，有将近一年是在西奈山下领受律法，建造会幕，那不是耽误。可是经文把两个数目并排放着，读的人自然要问：那么近的地方，怎么走了这么久？这一章就是回答。')
r("Not all of the forty years were delay: they spent nearly a year at Sinai, receiving the law and building the tabernacle. But the text sets the two numbers side by side without comment, and the reader is bound to ask how so short a road took so long. This chapter is the answer.","Nearly a year had been spent at Sinai, receiving the law and building the tabernacle, and that was not delay. But with the two numbers side by side, the reader is bound to ask how so short a road took so long. This chapter is the answer.")
r('摩西五经里只用过两次，另一次是把律法「明明地」写在石头上（27:8）；哈巴谷书里，神叫先知把默示「明明地」写在版上，也是这个词（哈2:2）。','摩西五经里只用过两次，另一次是把律法「明明地」写在石头上（27:8）。')
r('The books of Moses use it only twice. The other place is the command to write the law on stones "very plainly" (27:8), and in Habakkuk God tells the prophet to write the vision and "make it plain" (Hab 2:2).','The books of Moses use it only twice; the other place is the command to write the law on stones "very plainly" (27:8).')
r('神救他们，给他们律法，是要领他们往前走，到他应许的地方去过他百姓的日子。','神救他们，给他们律法，是要领他们往前走，到他应许的地方去。')
r("God had rescued them and given them his law in order to lead them on, to live as his people in the place he had promised.","God had rescued them and given them his law in order to lead them on to the place he had promised.")
r('当年二十岁以上、被数点的人，除了迦勒和约书亚，都倒在旷野了。眼前这些人，那时多半还小，或是还没有出生。','当年被数点的那一代，除了迦勒和约书亚，都倒在旷野了。眼前这些人，那时多半还小，或是还没有出生。')
r("Of those who had been counted then, from twenty years old and upward, all but Caleb and Joshua had fallen in the wilderness. Most of the people now in front of Moses had been young at the time, or not yet born.","Of the generation counted then, all but Caleb and Joshua had fallen in the wilderness. Most of those now in front of Moses had been young at the time, or not yet born.")
# sec 2
para('**2. 同出埃及记第18章对照。**','**2. 同出埃及记第18章对照。** 那里说，主意是摩西的岳父叶忒罗出的；这里没有提他，却说出另一面：人选由各支派推举，百姓也说这样好（1:13-14），然后摩西立他们。两处讲的应当是同一件事，各取一面。「独自担当不起」的话，民数记也记过（民11:14），不过那一次选的是七十个长老，是另一件事。')
para('**2. Beside Exodus 18.**',"**2. Beside Exodus 18.** There the advice came from Moses' father-in-law Jethro. Here he is not mentioned, but we are shown another side: the tribes chose the men, and the people agreed that it was good (1:13–14), and then Moses appointed them. These are most likely two accounts of the same event, each giving one side. Moses says something very like \"I am not able to bear you\" in Numbers too (Num 11:14), but there seventy elders were chosen, and that was another occasion.")
a=t.index('**3. 怎样审判（1:16-17）。**');b=t.index('**4. 理由只有一个。**')
t=t[:a]+'**3. 怎样审判（1:16-17）。** 本国人彼此争讼，或是与「同居的外人」争讼，都要按公义判断。「不可看人的外貌」，原文是「不可认脸」：不看来的是谁。小的和大的，都要听他说话。有势力的人，也不可怕他。太难的案件，就呈上来，不可勉强断定。\n\n'+t[b:]
a=t.index('**3. How to judge (1:16–17).**');b=t.index('**4. One reason.**')
t=t[:a]+'**3. How to judge (1:16–17).** Whether the case is between brothers or with "the alien who is with him", it must be judged righteously. "You shall not be partial" is in Hebrew "you shall not recognise faces": it must not matter who has come. "The small and the great alike" are to be heard, and the powerful are not to be feared. A case that is too hard is to be brought to Moses, and no verdict forced.\n\n'+t[b:]
r('审判官坐在那里，权柄是借来的，断案也要照着神的公义；神自己就「不以貌取人，也不受贿赂」（10:17）。后来新约也吩咐教会，不可按着外貌待人（雅2:1），行事不可有偏心（提前5:21）。','审判官的权柄是借来的，断案要照着神的公义；神自己就「不以貌取人，也不受贿赂」（10:17）。新约也吩咐教会，不可按着外貌待人（雅2:1）。')
r('Later the New Testament tells the church to "show no partiality" (Jas 2:1), and to do "nothing from partiality" (1 Tim 5:21).','The New Testament tells the church too to "show no partiality" (Jas 2:1).')
# sec 3
para('**2. 探子是谁要差的？**','**2. 探子是谁要差的？** 这里说，是百姓来求，摩西也「以为美」（1:22-23）；民数记说，是神吩咐的（民13:1-2）。那一章已经谈过：很可能是百姓先提出来，神准了，就吩咐摩西去办。摩西没有把自己从这件事里摘出去。')
para('**2. Whose idea were the spies?**','**2. Whose idea were the spies?** Here the people ask, and "the thing seemed good" to Moses (1:22–23). In Numbers it is God who commands it (Num 13:1–2). As we saw there, very likely the people raised it first, and God allowed it and told Moses to see to it. Moses does not leave himself out of the story.')
r('这是全章最叫人吃惊的话。出埃及，是神为他们做过的最大的一件事：他听见他们的哀声，降灾，分开海，救他们脱离为奴之家。他们没有忘记这件事，却把它的意思整个反过来了：他救我们，原来是为了害我们。','这是全章最叫人吃惊的话。出埃及，是神为他们做过的最大的一件事。他们没有忘记，却把它的意思整个反过来了：他救我们，原来是为了害我们。')
r('The exodus was the greatest thing God had ever done for them. He heard their groaning, sent the plagues, divided the sea and brought them out of the house of slavery. They had not forgotten it. They had turned its meaning upside down','The exodus was the greatest thing God had ever done for them. They had not forgotten it, but they had turned its meaning upside down')
r('就都成了他存心不良的证据，再好的恩典也没有用了。','就都成了他存心不良的证据。')
r("becomes evidence of his ill will, and no kindness, however great, can reach them.","becomes evidence of his ill will.")
# sec 4
r('民数记第14章已经讲过，神赦免了百姓，没有立刻除灭他们，后果却留下了；这也不是判定其中每一个人永远的结局。','民数记第14章已经讲过：赦免是真的，后果也真的留下；这也不是判定其中每一个人永远的结局。')
r("As we saw in Numbers 14, God pardoned the people and did not destroy them at once, yet the consequences remained; nor is this a verdict on where each of them will be for ever.","As we saw in Numbers 14, the pardon was real and the consequences remained; nor is this a verdict on where each of them will be for ever.")
r('「今日不知善恶」，是说年纪还小，还不能分辨善恶、自己作这样的决定；以赛亚书第7章说一个孩子「还不晓得弃恶择善」，也是这个意思（赛7:16）。','「今日不知善恶」，是说他们年纪还小，还不能自己分辨、作这样的决定（参赛7:16）。')
r('means that they were still too young to tell good from evil and make such a decision for themselves. Isaiah speaks in much the same way of a boy who does not yet know "how to refuse the evil and choose the good" (Isa 7:16).','means that they were still too young to weigh such a decision for themselves (cf. Isa 7:16).')
r('听摩西说这话的，就是那些孩子，现在都长大了。他们能站在这里，本身就见证神没有食言。','听摩西说这话的人里，就有那些孩子，现在都长大了。他们能站在这里，就见证神没有食言。')
r("The people listening to Moses were those children, now grown. That they stood there at all was evidence that God had kept his word.","Among the people listening to Moses were those children, now grown. That they stood there at all was evidence that God had kept his word.")
r('有人认为，这里只说那次事情的起因；也有人认为，摩西作首领，也同百姓一起承受了那一代的结局。无论怎样看，摩西自己的罪没有被抹去，百姓带累了他，也是真的。','有人认为，摩西在这里只说起因；也有人认为，他作首领，也同百姓一起承受了那一代的结局。无论怎样看，百姓带累了他是真的，他自己的罪也没有被抹去。')
r("Some think that Moses is naming only the occasion of it here. Others think that, as their leader, he also shared in what came upon that generation. On either view, Moses' own sin is not wiped off the record, and it is also true that the people brought trouble on him.","Some think that Moses is naming only the occasion of it here; others that, as their leader, he also shared in what came upon that generation. On either view the people did bring trouble on him, and his own sin is not wiped off the record.")
r('头一次是往应许之地去，第二次是背着它走。话差不多，方向却反过来了。','话差不多，方向却反过来了。')
r('The first time they led towards the promised land, and the second time away from it: nearly the same words, and the opposite direction.','They are nearly the same words, and the opposite direction.')
r('旧的一代还没有转身，神已经预备了下一代的带领人。','这一代还没有转身，神已经预备了下一代的带领人。')
r('他们被敌人追赶，「如蜂拥一般」。民数记说，敌人是亚玛力人和迦南人（民14:45），这里统称亚摩利人，多半是泛指那山地的居民。','民数记说，杀退他们的是亚玛力人和迦南人（民14:45）；这里统称亚摩利人，多半是泛指那山地的居民。')
r('Their enemies chased them "as bees do". Numbers calls these enemies Amalekites','Numbers calls the enemies who beat them back Amalekites')
r('神不是嫌人哭。诗篇里流着泪的祷告很多，神都收在圣经里；主耶稣在拉撒路的坟前，自己也哭了。你若为死去的人、为失去的一切哭泣，不要拿这一节来定自己的罪。','神不是嫌人哭，主耶稣在拉撒路的坟前，自己也哭了。你若为死去的人、为失去的一切哭泣，不要拿这一节来定自己的罪。')
r("God is not impatient with tears. Many of the prayers in the Psalms were prayed in tears, and God has kept them in his book; the Lord Jesus himself wept at the tomb of Lazarus.","God is not impatient with tears; the Lord Jesus himself wept at the tomb of Lazarus.")
r('末了一节很安静：「于是你们在加低斯住了许多日子。」（申1:46）何烈山住够了，神叫他们起行；到了加低斯，他们又停了下来。\n\n','')
r('The last verse is very quiet: "So you remained at Kadesh many days" (Deut 1:46). They had stayed long enough at Horeb, and God had told them to set out. At Kadesh they came to a halt again.\n\n','')
# sec 5
r('"lifted them up and carried them"; "lifted up" is another Hebrew verb, and "carried" is one with much the same sense. The next line is','"lifted them up and carried them", where "carried" is *nasa* again. The next line is')
r('神从永远就是他的父，他也从来没有辜负父的爱。以色列跌倒的地方，他站住了。我们信靠他，就因着他作神的儿女。','神从永远就是他的父。以色列跌倒的地方，他站住了。我们信靠他，就因着他作神的儿女。')
r("God has been his Father from all eternity, and he never once wronged his Father's love. Where","God has been his Father from all eternity. Where")
r('。那四十年的容忍和看顾，一直通到这位救主。','。')
r(" God's patience and care through those forty years lead all the way to this Saviour.","")
r('The people said, "God hates us." When','The people said that God hated them. When')
r('他们听过好消息，看过果子，也被神抱着走了一路，仍旧可以不信。听见福音多年的人，也要留心听这话。怕自己信得太软弱的人，不要因此逃开：叫人得救的不是信心有多强，是他所信靠的基督。到他这里来。','他们听过好消息，也被神抱着走了一路，还是没有信。听福音多年的人，要留心这话。你若怕自己信得太软弱，不要因此逃开：救你的是你所信靠的基督，不是信心有多强。')
r("They had heard good news, had seen the fruit and had been carried by God all the way, and it was still possible not to believe. Anyone who has listened to the gospel for years should take this to heart. But if you fear that your faith is too weak, do not let this drive you away. It is not the strength of faith that saves, but the Christ in whom it trusts. Come to him.","They had heard good news, and God had carried them all the way, and still they did not believe. Anyone who has listened to the gospel for years should take this to heart. But if you fear that your faith is too weak, do not let this drive you away. What saves you is the Christ you trust, not the strength of your faith.")
open(p,'w',encoding='utf8').write(t)

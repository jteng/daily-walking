p='19.md'; t=open(p,encoding='utf8').read()
R=[
("神叫平安的人在太平的日子，先替将来逃命的人把路修好。","神叫平安度日的人，先替将来逃命的人把路修好。"),
("God tells people who are safe, in quiet days, to make the road ready for someone who will one day have to run.","God tells people who are living in safety to make the road ready for someone who will one day have to run."),
("北边、中部、南边各有一座","北边、中间、南边各有一座"),
("地界、见证、无辜的血，这一章讲的三样，在一天里全犯了，出面的正是本城的长老。","地界、见证、无辜的血，这一章讲的三样，一件案子里全犯了，出面的正是他本城的长老。"),
("末后有两个人前来，数目够了，话却仍旧「各不相合」（可14:59）。","末后有两个人前来（太26:60），数目够了，马可却说，他们的见证仍旧「各不相合」（可14:59）。"),
("At last two came forward. The number was right, but \"their testimony did not agree\" (Mark 14:59).","At last two came forward (Matt 26:60). The number was right, but Mark tells us that even so \"their testimony did not agree\" (Mark 14:59)."),
("神恨恶假见证，因为那要害的，是一个弟兄。","神恨恶假见证，因为它要害的，是一个弟兄。"),
("伤痕、信息、别的受害人，都可以作证据。","伤痕、往来的信息、别的受害人的话，都可以作证据。"),
("Injuries, messages and other victims can all be evidence.","Injuries, messages and what other victims say can all be evidence."),
# trims
("长老多半认识他，也许还是看着他长大的，却不可因为是自己人就护着他。","长老多半认识他，却不可因为是自己人就护着他。"),
("They probably know him, and may have watched him grow up. They must not shield him because he is one of their own.","They probably know him, but they must not shield him because he is one of their own."),
("明明能防的事，不可等到死了人才说可惜。","能防的事，不可等到死了人才说可惜。"),
("他可以为受屈的人开口（箴31:8），可以说「我不知道」，可以把听来的话停在自己这里。自己受了诬告，可以讲明实情，也可以求助；讲明以后别人还是不信，仍有一位按公义审判的，知道全部的事。","他可以为受屈的人开口（箴31:8），也可以把听来的话停在自己这里。自己受了诬告，可以讲明实情，也可以求助；别人若还是不信，仍有一位按公义审判的，知道全部的事。"),
("They can speak up for the wronged (Prov 31:8). They can say, \"I don't know.\" They can let a rumour stop with them.","They can speak up for the wronged (Prov 31:8), and let a rumour stop with them."),
("好律法在坏人手里，也会变成杀人的刀。我们需要的，不只是一条好律法。","律法本是好的，坏人却拿它来杀人。我们需要的，不只是一条好律法。"),
# meditation
("他真的死了，埋葬了，三日之内又活着出来。这位活着的主，我投靠了他。六年的恨，神一笔一笔都赦免了。","他真的死了，埋葬了，三日之内又活了，从坟墓里出来。我投靠了这位活着的主。六年的恨，神都赦免了，一次也没有漏掉。"),
("He did die, and was buried, and within three days he came out alive.","He did die, and was buried, and within three days he was alive again and had left the tomb."),
("Six years of hatred, and God forgave every bit of it.","God has forgiven me those six years of hatred, and has not left out a single time."),
("我想要待她的那些恶，神本该照样追讨在我身上，却叫他的儿子在十字架上替我受了；主耶稣也愿意。","我想要待她的那些恶，神本该审判我，照样追讨在我身上，却让他的儿子在十字架上替我受了；主耶稣也愿意。"),
("All the evil that I had meant for her God ought to have brought back on me, and instead he had his own Son bear it for me on the cross, and the Lord Jesus was willing.","For all the evil that I had meant for her God had every right to judge me, and to bring it back on my own head. Instead his own Son bore that judgment for me on the cross, and the Lord Jesus was willing."),
("我心里一热：原来神是看重这件事的。\n\n下面一句是，","我心里一热：原来神是看重这件事的。\n\n接下去一句是，"),
("我说：对，就该这样。\n\n正好那几天","我说：对，就该这样。\n\n正好那几天"),
("大概还有人以为我偷过肉。袋子我还是用透明的，用惯了。\n\n启示录里","大概还有人以为我偷过肉。袋子我还是用透明的，用惯了。\n\n启示录里"),
("恐怕有许多是真的。\n\n「我们弟兄」，这几个字我看了很久。我盼望有一天，那里面有她。","恐怕有许多是真的。\n\n「我们弟兄」，我盼望有一天，那里面也有她。"),
("\"Our brothers.\" I looked at those words for a long time. I hope that one day they will include her.\n\nHow did","\"Our brothers.\" I hope that one day those words will include her too. How did"),
("那里面也有她。\n\n弟兄怎样","那里面也有她。弟兄怎样"),
("那个被人诬告的，神称他作「弟兄」。我心里一热：原来神是看重这件事的。\n\n接下去一句是，「你们就要待他如同他想要待的弟兄」。我说：对，就该这样。","那个被人诬告的，神称他作「弟兄」。我心里一热：原来神是看重这件事的。接下去一句是，「你们就要待他如同他想要待的弟兄」。我说：对，就该这样。"),
("So this did matter to God.\n\nThe next words are,","So this did matter to God. The next words are,"),
]
for a,b in R:
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
open(p,'w',encoding='utf8').write(t)

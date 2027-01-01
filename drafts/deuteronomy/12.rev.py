t=open("12.md",encoding="utf8").read()
R=[
("列国拜神的地方都要毁坏","列国拜别神的地方都要毁坏"),
("都有人拜神的地方。人看中了哪里","都有人拜偶像的地方。人看中了哪里"),
("神的百姓也在他面前哭（诗42:3-4）；你可以带着眼泪来。","哈拿到了示罗，在神面前痛痛哭泣，神听了她（撒上1:10、19）。你也可以带着眼泪来。"),
("God's people weep before him too (Ps 42:3–4), and you may come with your tears.","At Shiloh Hannah wept bitterly before God, and he heard her (1 Sam 1:10, 19). You too may come with your tears."),
("当作神藉着摩西所赐的话来引用。","当作神藉着摩西所赐的话来引用（参徒3:22）。"),
("as God's word given through Moses. Kings","as God's word given through Moses (cf. Acts 3:22). Kings"),
("列王纪说约西亚的人是找到了律法书，不是写了一卷（王下22:8）","列王纪说，约西亚的时候，是有人找到了律法书，不是写了一卷（王下22:8）"),
("有的教会认为，公开的敬拜里，只可以有圣经所吩咐的；有的教会认为，圣经没有禁止的，只要合宜，能造就人，也可以用。","有的教会认为，公开的敬拜里，只可以有圣经所吩咐的，许多改革宗教会这样主张；有的教会认为，圣经没有禁止的，只要合宜，能造就人，也可以用，路德宗和圣公会多是这样。"),
("may contain only what Scripture commands. Others hold that what Scripture does not forbid may also be used, if it is fitting and builds people up.","may contain only what Scripture commands, as many Reformed churches do. Others hold that what Scripture does not forbid may also be used, if it is fitting and builds people up, as Lutherans and Anglicans generally do."),
("你可以离开，去找一处忠心的教会。","你可以离开，去找一处忠心的教会；有人受了侵害，也可以报警。"),
("you may leave it and look for a faithful one.\n","you may leave it and look for a faithful one; and anyone who has been harmed may go to the police.\n"),
("\n> 要点：神所选择的地方，指向他的儿子主耶稣。","\n**5. 那城里没有殿。** 约翰看见新耶路撒冷，说：「我未见城内有殿，因主神－全能者和羔羊为城的殿」（启21:22）。到那日，神的百姓不用再上路去寻求他所选择的地方；他们与神和羔羊同住，欢乐也没有尽头。\n\n> 要点：神所选择的地方，指向他的儿子主耶稣。"),
("\n> The point: the place that God chose points","\n**5. No temple in the city.** When John saw the new Jerusalem he wrote, \"I saw no temple in the city, for its temple is the Lord God the Almighty and the Lamb\" (Rev 21:22). On that day God's people will no longer have to set out for the place he has chosen. They will live with God and the Lamb, and their joy will have no end.\n\n> The point: the place that God chose points"),
("神所选择的地方，到末了，叫我们看见的是一位。主耶稣站在殿里说","神从前选择一个地方，是要把我们领到一位面前。主耶稣站在殿里说"),
("In the end, the place that God chose turns out to be a person. The Lord Jesus","When God chose a place long ago, he meant to bring us to a person. The Lord Jesus"),
("我来了，神没有把我关在外面。","我信靠他，来了，神没有把我关在外面。"),
("I came, and God did not shut me out.","I trusted him and came, and God did not shut me out."),
("我们三个人笑了一下午。湖边什么也没有。","我们三个人笑了一下午。湖边再好看，也没有这个。"),
("There had been nothing at the lake.","The lake was lovely, but it had had nothing like this."),
("我就想起灰墙底下那顿饭。","我如今信这话了，又想起灰墙底下那顿饭。"),
("It makes me think of that meal","I believe it now, and it makes me think of that meal"),
]
for a,b in R:
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
open("12.md","w",encoding="utf8").write(t)

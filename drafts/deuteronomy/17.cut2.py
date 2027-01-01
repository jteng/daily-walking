p='17.md'; t=open(p,encoding='utf8').read()
R=[
("\n古时别国的王，常说自己受了神明的托付，为百姓立法。这里的王不颁布律法，他是抄的人，读的人，守的人。\n",""),
("\nAncient kings often claimed that a god had commissioned them to give their people laws. This king does not issue the law. He copies it, reads it and keeps it.\n",""),
("就是神自己所摆列的（4:19）。","（参4:19）。"),("or the sun, the moon and the stars, which God himself set in their places (4:19).","or the sun, the moon and the stars (cf. 4:19)."),
("去拜别神，或拜日头、月亮、天象，（参4:19）。","去拜别神，或拜日头、月亮、天象（参4:19）。"),
("这人是故意杀的，还是误杀的？谁有理，谁没有理？",""),("Was this killing murder or an accident? Which of the two is in the right? ",""),
("教会有人带领、有人劝戒，是神所赐的好处，我们应当存敬重的心听他们。可是不许人问","教会有人带领、有人劝戒，是神所赐的好处，我们应当敬重。可是不许人问"),
("and we should listen to them with respect. But where","and we should respect them. But where"),
("古时有些犹太教师看作命令；许多解经的人看作准许：你们可以立，只是要照我说的立。从上下文看，准许更合适，因为重点都在后面的限制上。","有人看作命令；许多解经的人看作准许：你们可以立，只是要照我说的立。准许更合乎上下文，因为重点都在后面的限制上。"),
("Some ancient Jewish teachers took it as a command. Many interpreters take it as permission: you may have a king, but on my terms. Permission","Some take it as a command. Many interpreters take it as permission: you may have a king, but on my terms. Permission"),
("他们要一个看得见的王走在前头，替他们争战（撒上8:20）。",""),("They wanted a king they could see, to go out before them and fight their battles (1 Sam 8:20). ",""),
("可是多马、多妻、多金，是古时的王常有的样子，摩西的时候也看得见；先有警戒，后来有人偏偏犯了，这样解释也说得通（作者的问题，见导论）。","可是古时的王常有这三样，摩西的时候也看得见；先有警戒，后来有人偏偏犯了，也说得通（作者的问题，见导论）。"),
("But many horses, wives and treasures were common among ancient kings, and could be seen in Moses' day too. That the warning came first, and that someone then did the very thing, explains the likeness just as well (on authorship, see the Introduction).","But ancient kings often had all three, and this could be seen in Moses' day too. The warning may well have come first, and someone then did the very thing (on authorship, see the Introduction)."),
("他的富足原是神赐的（王上3:13），后来他的心却偏离了赐福的神。","他的富足原是神赐的（王上3:13）。"),
("His riches had been God's gift (1 Kgs 3:13), but later his heart turned from the God who gave them.","His riches had been God's gift (1 Kgs 3:13)."),
("抄的是整卷申命记，还是其中的律法，看法不一。底本在祭司那里，王不可自己改动。（申命记的希腊文书名与这一节有关，见导论。）","抄的是整卷申命记，还是其中的律法，看法不一。底本在祭司那里，王不可自己改动。（这一节与书名的关系，见导论。）"),
("(The book's Greek title is connected with this verse: see the Introduction.)","(On this verse and the book's title, see the Introduction.)"),
("神没有只叫他提醒自己要谦卑，神叫他天天读这本书。","神给他的办法，是天天读这本书。"),
("God does not only tell him to remind himself to be humble. God tells him to read this book every day.","God's remedy is that he should read this book every day."),
("神看重怎样敬拜他，也看重怎样定人的罪。不可把最差的给他，也不可凭风声、凭一张嘴叫人死。","不可把最差的给神，也不可凭风声、凭一张嘴叫人死。"),
("God cares how he is worshipped, and he cares how people are condemned. We may not give him our worst, and no one may die on a rumour or on one person's word.","we may not give God our worst, and no one may be put to death on a rumour or on one person's word."),
("权柄交到一个人手里，不是为叫他替自己多积，他和弟兄同在一位神以下。","他和弟兄同在一位神以下，权柄不是给他替自己多积的。"),
("Power is not put into a person's hands so that he can gather more for himself. He and his brothers are under the same God.","He and his brothers are under the same God, and his power is not given him to gather more for himself."),
("以赛亚责备的就是「仗赖马匹」的人（赛31:1）。","后来以赛亚责备「仗赖马匹」的人（赛31:1）。"),
("Isaiah rebukes those","Isaiah later rebukes those"),
("「不可再回那条路去」，前面没有一模一样的话，最接近的是红海边上所说的：那些埃及人，你们「永远不再看见了」（出14:13）。第28章的咒诅里，又说到坐船回埃及去（申28:68）。","「不可再回那条路去」，前面没有一模一样的话，最接近的是出14:13。第28章的咒诅里，又说到坐船回埃及去（申28:68）。"),
("The nearest is what was said beside the Red Sea about those Egyptians: \"you shall never see again\" (Exod 14:13).","The nearest is Exod 14:13."),
]
for a,b in R:
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
open(p,'w',encoding='utf8').write(t)

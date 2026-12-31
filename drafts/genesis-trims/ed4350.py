E={47:[("我不能回到那天晚上，","我不能回到那些晚上，"),("I cannot go back to that evening and","I cannot go back to those evenings and"),
("叫人得救的，从来不是剩下的那些日子。","有人剩下的日子已经不多，怕来不及补救。叫人得救的，从来不是剩下的那些日子。"),
("It was never the remaining days that saved anyone.","Some people have few days left, and are afraid that there is no time to put things right. But it was never the remaining days that saved anyone.")],
48:[("不是你走错了路。\n","不是你走错了路；你哭着问神为什么，也不是我刚才认的那种罪。\n"),
("was not a wrong turning of yours.","was not a wrong turning of yours; and to ask God in tears why it happened is not the sin I have just confessed."),
("她为什么死，雅各没有说，那座坟也还是苦的。许多世代以后，神的儿子主耶稣，就生在那座小城。","许多世代以后，神的儿子主耶稣，就生在那座小城。这没有说明拉结为什么死，那座坟也还是苦的。"),
("Why she died Jacob does not say, and that grave is no less bitter. Many generations later the Lord Jesus, the Son of God, was born in that little town.","Many generations later the Lord Jesus, the Son of God, was born in that little town. This does not tell us why Rachel died, and it does not make that grave any less bitter.")],
49:[('the truth: "I saw that figure last time beforehand, and','the truth about last time: "I saw that figure beforehand, and')],
50:[("你若刚刚失去亲人，约瑟","你若刚刚失去亲人，可以先哭，约瑟"),("If you have just lost someone, Joseph too wept over his father first.","If you have just lost someone, you may weep first. Joseph too wept over his father first.".replace("weep first. Joseph too wept over his father first","simply weep. Joseph too wept over his father first"))]}
for n,l in E.items():
    s=open(f"{n}.med.md").read()
    for a,b in l:
        assert s.count(a)==1,(n,a); s=s.replace(a,b)
    open(f"{n}.med.md","w").write(s)

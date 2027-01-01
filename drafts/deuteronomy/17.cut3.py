p='17.md'; t=open(p,encoding='utf8').read()
R=[
("摩西快要死了，他没有指给他们另一个摩西，只指给他们一个地方，就是神所选择的地方。","摩西快要死了，他就告诉百姓，以后要到神所选择的地方去求问。"),
("Moses is about to die, and he does not point them to another Moses. He points them to a place, the place that God will choose. ","Moses is about to die, and he tells them that in future they are to go and ask at the place that God will choose. "),
("魔鬼把万国给他看，他三次用申命记的话回答","魔鬼试探他，他三次用申命记的话回答"),
("第13章查一座城，要求是一样的（13:14）。",""),("Chapter 13 asked the same when a whole city was accused (13:14). ",""),
("雅各说「圭必不离犹大」（创49:10）；巴兰也望见「有杖要兴于以色列」（民24:17）。","雅各和巴兰也都预先说到王（创49:10；民24:17）。"),
("Jacob said, \"The scepter shall not depart from Judah\" (Gen 49:10), and Balaam saw that \"a scepter shall rise out of Israel\" (Num 24:17).","Jacob and Balaam had spoken of a king as well (Gen 49:10; Num 24:17)."),
("你受的羞辱，不说明你低他一等。","你受了羞辱，不等于你低他一等。"),
("信他的人得了赦免，也甘心归他管。","信他的人得了赦免，也乐意归他管。"),
("怕抄错，就从这段话的头上看起。","怕抄错，就从这一段的开头看起。"),
("头上说的是王。他登了国位","开头说的是王。他登了国位"),
("看着我在门外站够。他下来，把我那一张认在自己名下","等我在门外站够了时候。他下来，把我那一张认在自己名下"),
("早上要拿钥匙，就先看见它。有时候看了脸红，有时候看了，心里很安稳。","早上要拿钥匙，就先看见它。有时候看了脸红，有时候看了，心里很安稳。那天晚上的事，我也向那个姑娘认了错。"),
("Some mornings it makes me blush, and some mornings it leaves me quietly at peace.","Some mornings it makes me blush, and some mornings it leaves me quietly at peace. I have told the girl, too, that I was wrong that night."),
("and I guessed that it was she.","and I guessed who it was."),
]
for a,b in R:
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
open(p,'w',encoding='utf8').write(t)

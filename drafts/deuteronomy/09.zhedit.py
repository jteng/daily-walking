p='09.zhwork.txt';t=open(p,encoding='utf8').read()
for a,b in [
('这里说要使那地的人「速速灭亡」，第7章却说要「渐渐赶出」','这里说「速速灭亡」，第7章却说「渐渐赶出」'),
('他虽然害怕，却没有','他害怕，却没有'),
('原来的「样」已经删去，更没有着落。','删去前一句以后更显得没有着落。'),
('也要想一想。\nz摩西带了','也要想一想。上半句重引小标题里的9:24，可以省去，用来抵补别处加的字。\nz9:7说，「自从你出了埃及地的那日」；9:24又说，「自从我认识你们以来」。摩西带了'),
('Z摩西带了他们四十年，也为他们求过四十昼夜。他们是怎样的人，他看得很清楚，却仍旧爱他们。','Z9:7已经说过，「自从你出了埃及地的那日」。摩西带了他们四十年，也为他们求过四十昼夜。他们是怎样的人，他看得很清楚，却仍旧爱他们。\neVerse 7 says, "From the day you came out of the land of Egypt", and verse 24, "from the day that I knew you".\nEVerse 7 has already said, "From the day you came out of the land of Egypt".'),
('Z保罗在前面刚说过','Z保罗刚刚说过'),
('默想：握手与「不见了」','默想：握手一句'),
('「还不上，就不见了」也要点明是人不见了。本条改后一处，下一条改前一处。',''),
('她只求神可怜我的孩子一回，我就','她求神可怜我的孩子，只一回，我就'),
('EIs there someone whom you have only to think of, and you feel that you are not so bad?','EIs there someone who, whenever you think of them, makes you feel that you are not so bad?'),
('三个故事，个个都讲到','三个故事，都讲到'),
('EThis may well be the water they drank, so the two do not conflict.','EThis may be the water they drank, and the two do not conflict.'),
('拗口，而且「约版」「法版」混用。','拗口；「法版」也改作「石版」，与9:9和第10章一致。'),
('都是第二次，祷告和重新领受约版','都是第二次，祷告和重新领受石版'),
]:
    assert t.count(a)==1,a
    t=t.replace(a,b)
open(p,'w',encoding='utf8').write(t)

import json
I=[
("must","5.1",
"在他们看来，他正是申命记第13章说的那种人。圣经没有明说他们引了这一章，可是把两处放在一起，就看得出那控告有多重。",
"圣经没有说他们引了申命记第13章；公会定他的罪，用的是「僭妄」的罪名（可14:64）。可是把这几处放在一起看，人控告他的，很像这一章说的那种罪：引人走迷。",
"In their eyes he was just the kind of man that Deuteronomy 13 describes. Scripture does not say that they quoted this chapter, but when we put the two side by side we see how grave the charge was.",
"Scripture does not say that they quoted Deuteronomy 13, and the council condemned him for blasphemy (Mark 14:64). But when we put these passages side by side, what people said against him is very like the sin in this chapter: leading others astray."),
("must","4.2",
"你可以离开，可以报警，可以去找信得过的人。",
"你可以离开，可以去找信得过的人，也可以报警；若在你那里，离开宗教会被当作犯法，就先问一个可靠的人，到哪里求助才安全。你离开的若是基督，我们盼望你回来，可是谁也不可逼你。",
"You may leave, you may go to the police, and you may look for someone you can trust.",
"You may leave, you may look for someone you can trust, and you may go to the police. If leaving a religion is a crime where you live, first ask someone reliable where it is safe to seek help. If it is Christ you have left, we long for you to come back, but no one may force you."),
("must","3.5 treaties",
"古代的大王同属国立约，也吩咐人告发劝人背叛的，连弟兄、儿女、说预言的都在内；亚述有一份这样的条约，同这一章很相近，更早的赫梯条约也有类似的要求。所以单凭这一点，不能断定这一章写在什么时候。",
"古代的大王立约，也吩咐人告发劝人背叛的。主前七世纪，亚述有一份条约把弟兄、儿女、说预言的都列在内，同这一章很相近，有人就说这一章是那时写的；可是更早的赫梯条约也有类似的要求，单凭相近，不能断定年代。",
"Great kings of the ancient world also bound their subjects by treaty to report anyone who urged revolt, including brothers, children and those who prophesied. One Assyrian treaty is very close to this chapter, and there are similar demands in older Hittite treaties, so this likeness alone cannot settle when the chapter was written.",
"Ancient kings also bound their subjects by treaty to report anyone who urged revolt. One Assyrian treaty of the seventh century BC lists brothers, children and those who prophesy, and is very close to this chapter, so some date the chapter to that time. But older Hittite treaties make similar demands, and likeness alone cannot settle the date."),
("must","med John 14:31",
"如今他活着，领信他的人到父面前，这一句「我们」里面也有我。",
"那晚他说的「我们」，是他和身边的门徒。如今他活着，凡信他的人，他都领到父面前，我也在里面。",
"Now he lives, and he brings those who trust him to the Father. When he says \"us\", I am included.",
"That night his \"us\" meant himself and the disciples beside him. Now he lives, and he brings everyone who trusts him to the Father, and I am one of them."),
("should","2.4",
"多数译本照希伯来文，译作「总要杀他」。",
"多数译本照希伯来文，译作「总要杀他」。也有人认为，这几节原是说当场处死；可是第17章的规矩，神也同样给了以色列人。",
"Most versions follow the Hebrew, \"you shall kill him\".",
"Most versions follow the Hebrew, \"you shall kill him\". Some think these verses mean killing on the spot, but God gave Israel the rules of chapter 17 as well."),
("should","4.1",
"教会不是这样的国。",
"教会不是这样的国，是神从各国召来的人。今天，没有哪个国家、教会、家庭或个人领受了这条命令。",
"The church is not that kind of nation.",
"The church is not that kind of nation, but people whom God calls out of every nation. No state, church, family or person has been given this command today."),
("should","4.1 history",
"历史上，教会也曾靠着官府烧死、杀害信仰不同的人，那是罪。",
"历史上，教会也曾靠着官府烧死、杀害信仰不同的人，还有人拿这一章来辩护，那是罪。",
"In the past the church too has used rulers to burn and kill people whose faith was different. That was sin.",
"In the past the church too has used rulers to burn and kill people whose faith was different, and some defended it from this chapter. That was sin."),
("should","3.5",
"神吩咐除掉恶，是要保住这百姓，叫他们活在他的怜悯里。",
"这应许同「你要听从」连在一起，可见神的怜悯不是纵容罪。他吩咐除掉恶，是要保住这百姓。",
"God commands them to put away evil so that this people may be kept, and live in his compassion.",
"The promise is joined to \"if you obey\" (13:18), so his mercy is no indulgence of sin. He commands them to put away evil so that this people may be kept."),
("should","4.4",
"为罪人死了，又复活了（约一4:2-3；林前15:3-4）。",
"为罪人死了，又复活了（约一4:2-3；林前15:3-4）；是不是说，人只因信他称义，不靠行为（加2:16）。",
"who died for sinners and rose again (1 John 4:2–3; 1 Cor 15:3–4)?",
"who died for sinners and rose again (1 John 4:2–3; 1 Cor 15:3–4), and that we are justified by faith in him alone and not by works (Gal 2:16)?"),
("should","5.4",
"所以这样爱他，就是爱神。",
"所以这样爱他，就是爱神。除了他，谁也不可以这样要求你。",
"To love him like this is to love God.",
"To love him like this is to love God. No one else may ask this of you."),
("should","med Peter",
"这话是心疼他才说的。主耶稣却没有听，还重重地责备了他，因为父的意思不是这样。",
"这话听起来全是心疼。主耶稣却没有听，还重重地责备他，说他「不体贴神的意思」（太16:23）。",
"He said it because he could not bear to see him hurt. But the Lord Jesus did not listen. He rebuked him sharply, because this was not what the Father willed.",
"It sounds like nothing but tenderness. But the Lord Jesus did not listen. He rebuked him sharply: \"You are not setting your mind on the things of God\" (Matt 16:23)."),
("consider","5.2",
"魔鬼叫他敬拜别的，他用",
"魔鬼要他俯伏下拜，他用",None,None),
("consider","cut 3.2",
"受的审判同迦南人一样。神没有因为他们是以色列人，就换一把尺。","受的审判同迦南人一样。",
"it falls under the same judgment as the Canaanites. God does not change the measure because they are Israel.","it falls under the same judgment as the Canaanites."),
("consider","cut 30:4",
"（13:5、10、12）。到第30章，被「赶散」的人，神要「招聚回来」，用的还是它（30:4）。","（13:5、10、12）。",
"(13:5, 10, 13). In chapter 30 God promises to gather his \"outcasts\", those who have been driven away, and it is the same verb (30:4).","(13:5, 10, 13)."),
("consider","3.1",
"今天我们听见别人的坏话，也当先停一停。",
"今天我们听见别人的坏话，也不要急着去传。",
"When we hear evil of others today, we too should first stop.",
"When we hear evil of others today, we too should not hurry to pass it on."),
("consider","med",
"摩西没有说这样的朋友不可爱，他说，要听从耶和华的话。",
"摩西没有说，不可以爱这样的朋友；他说，要听从耶和华的话。",None,None),
]
s=open('13.draft1.md',encoding='utf8').read()
d=0
for k,l,a,b,c,e in I:
  x=0
  for o,n in((a,b),(c,e)):
    if o is None: continue
    assert s.count(o)==1,(l,o,s.count(o)); x+=len(n.encode())-len(o.encode())
  print(l,x)
  if not l.startswith('med'): d+=x
  for o,n in((a,b),(c,e)):
    if o: s=s.replace(o,n)
print('study delta',d,29852+d)
open('13.theotest.md','w',encoding='utf8').write(s)
import re
m=s.split('## 默想')[1].split('::en')[0];print('med chars',len(re.findall('[\u4e00-\u9fff]',m)))
import sys
if len(sys.argv)>1:
  for n,(k,l,a,b,c,e) in enumerate(I,1):
    print(n,k,l);print(f'- zh old: `{a}`\n- zh new: `{b}`')
    if c: print(f'- en old: `{c}`\n- en new: `{e}`')

p='34.md';t=open(p,encoding='utf8').read()
R=[
("我才看见，他的嘴唇是青的。","我才看见，他扶着墙的那只手在发抖。"),
("Only then did I see that his lips were blue.","Only then did I see that the hand on the wall was trembling."),
("神的儿子成了人，却没有到了晚上就收回去。他死过，活了，升到父那里；他是神，到今天也仍旧是人。","神的儿子成了人，这件事却从来没有收回。他死过，活了，升到父那里；他是神，到今天也仍旧是人。"),
("When the Son of God became man, it was not something to be taken back at the end of the day.","But the Son of God became man, and he has never taken that back."),
("成了真正的人：在这一处，就不在那一处；路走远了，会累，要坐在井边向人讨水喝。","仍旧是神，也成了真正的人：身子在这一处，就不在那一处；路走远了，会累，要坐在井边向人讨水喝。"),
("and yet he came and became truly human. If he was in one place, he was not in another.","and yet he came. He was still God, and he became truly human. When his body was in one place, it was not in another."),
("他担当过的审判，不会再落到你头上。","你信靠他，他担当过的审判，就不会再落到你头上。"),
("The judgment that he has borne will not fall on you again.","If you trust him, the judgment that he has borne will not fall on you."),
("神已经告诉摩西，他不得过约旦河（27:12-14）；","神已经告诉摩西，他不得过约旦河（27:12-14），缘故第20章讲过；"),
("God had already told Moses that he would not cross the Jordan (27:12–14).","God had already told Moses that he would not cross the Jordan (27:12–14), for the reason we read in chapter 20."),
("神就叫他站在以利亚撒面前求问。","神就叫他站在以利亚撒面前，由祭司替他求问。"),
("先是犹大、西缅、便雅悯、但，中间","先是犹大、西缅、便雅悯和但支派，中间"),
]
for a,b in R:
    assert t.count(a)==1,a
    t=t.replace(a,b)
open(p,'w',encoding='utf8').write(t)
import re
z=t[t.index('## 默想'):t.index('::en')]; e=t[t.index('## Meditation'):]
print([len([x for x in s.split('\n\n') if x.strip()])-1 for s in (z,e)])
import sys; sys.path.insert(0,'/home/user/daily-walking/scripts'); from verse_refs import add_book_to_refs as f
a,b=t.split('::en')
for s,n,l in((a,'民数记','zh'),(b,'Numbers','en')):
    o='\n'.join(f(x,n,l) for x in s.split('\n'))
    print(re.findall(r'(?:民数记|但以理书|但)\s*\d+:[\d\-–、,]+|(?:Numbers|Dan\w*) \d+:[\d–,]+',o))
# CUV / ESV quotation check by reference

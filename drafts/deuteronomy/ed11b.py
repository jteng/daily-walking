t=open('11.md',encoding='utf8').read()
E='''所以，要仰望天，不是神亏待他们。那地的缺乏，正是他们学习倚靠神的地方。有了那条河，人容易只看着河。
>>>所以，要仰望天，不是神亏待他们。那地缺少的，正好叫他们学习倚靠神。
###
What the land lacks is the very place where they are to learn to rely on him. People who have that river can easily look no further than the river.
>>>What the land lacks is there to teach them to rely on him.
###
人喜欢留一个位置，不反对神，也不跟从他。摩西没有摆出这样一个位置。28节说
>>>人喜欢留一个位置，不反对神，也不跟从他；摩西没有摆出这个位置。28节说
###
We spoke there about
>>>We spoke there about
###
 But Rahab in Jericho had also heard about the Red Sea, and she too was afraid. Yet she confessed
>>> Rahab in Jericho had also heard about the Red Sea, and was afraid, but she confessed
###
In the verses that follow Moses gives that name back
>>>Moses now gives that name back
###
 It was hard work, but it was dependable, for the river was close at hand.
>>> It was hard work but dependable, for the river was close at hand.
###
到他那里去的人，他一个也不会丢下。
>>>凡到他那里去的，他都收留。'''
for p in E.split('\n###\n'):
    a,b=p.split('\n>>>')
    if a==b: continue
    assert t.count(a)==1,(t.count(a),a[:60]); t=t.replace(a,b)
open('11.md','w',encoding='utf8').write(t)
import sys; sys.path.insert(0,'/home/user/daily-walking/scripts'); sys.dont_write_bytecode=True
from verse_refs import add_book_to_refs as f
import re
z,e=t.split('::en')
for part,b,l in((z,'申命记','zh'),(e,'Deuteronomy','en')):
    o=[]
    for line in part.split('\n'): o+=re.findall(r'(?:[1-3] ?)?[A-Za-z\u4e00-\u9fff]{1,6} ?\d+:\d+(?:[-–、,]\s?\d+)*',str(f(line,b,l)))
    print(' | '.join(o))
# ESV check
import xml.etree.ElementTree as ET,glob
src=re.sub(r'\s+',' ',' '.join(x.strip() for x in ET.parse('/home/user/daily-walking/EnglishESVBible.xml').getroot().itertext())).replace('“','"').replace('”','"').replace('’',"'").lower()
for q in re.findall(r'"([^"]+)"',e):
    for s in q.split('...'):
        s=s.strip().strip('.,?!;').lower()
        if s and s not in src: print('ESV?',q)
p=[x for x in z[z.index('## 默想'):].split('\n\n') if x.strip()]; print('paras',len(p)-1)

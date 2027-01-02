p='15.zhitems.txt';t=open(p,encoding='utf8').read()
def r(a,b):
    global t
    assert t.count(a)==1,a
    t=t.replace(a,b)
r('也不可拿来编造闲话，毁谤犹太人贪财。','也不可拿来编造犹太人和钱财的闲话。')
r('- en old: `and it must not be used for slander about Jews and money.`\n- en new: `and it must not be used to slander Jews as greedy for money.`\n','')
r('可是人来要的，若是会害了他自己的东西，照样给就不是爱他。','可是来求的人，要的若是害他自己的东西，照样给就不是爱他。')
t=t.rstrip()+'''

### 36. consider: 删一句，抵去上面加的字
前面已经并列了两种看法，不必再说不能断定。
- zh old: `两处怎样配合，我们不能断定；这里的话却很清楚，女人第七年也得自由。`
- zh new: `无论怎样，这里的话很清楚，女人第七年也得自由。`
- en old: `We cannot be certain how the two fit together. But the words here are plain: a woman too goes free in the seventh year.`
- en new: `Either way the words here are plain: a woman too goes free in the seventh year.`

### 37. consider: 再删一句
三种看法并列，已经说明经文没有定论。
- zh old: `也有人认为，申命记重新作了安排。经文没有说明。`
- zh new: `也有人认为，申命记重新作了安排。`
- en old: `Others think that Deuteronomy makes a new arrangement. The text does not explain.`
- en new: `Others think that Deuteronomy makes a new arrangement.`
'''
open(p,'w',encoding='utf8').write(t)

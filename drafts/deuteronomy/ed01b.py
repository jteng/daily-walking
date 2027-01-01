p='01.md';t=open(p,encoding='utf8').read()
def r(a,b,c=1):
    global t
    assert t.count(a)==1,(t.count(a),a)
    t=t.replace(a,b)
def para(start,new):
    global t
    L=t.split('\n'); k=[i for i,l in enumerate(L) if l.startswith(start)]
    assert len(k)==1,(len(k),start); L[k[0]]=new; t='\n'.join(L)

L=t.split('\n')
def drop(start):
    k=[i for i,l in enumerate(L) if l.startswith(start)]; assert len(k)==1,start
    del L[k[0]:k[0]+2]
drop('**5. 一位不必说'); drop('**5. A mediator who')
drop('**1. 已经到了。**'); drop('**1. They had arrived.**')
t='\n'.join(L)
r('**6. 今天也有人站在边上。**','**5. 今天也有人站在边上。**')
r('**6. People still stand at the edge.**','**5. People still stand at the edge.**')
def renum(a,b):
    global t
    i=t.index(a);j=t.index(b,i);s=t[i:j]
    for n in range(2,8): s=s.replace('**%d. '%n,'**%d. '%(n-1))
    t=t[:i]+s+t[j:]
renum('## 深读 1:19-33','## 深读 1:34-46'); renum('## Going Deeper: 1:19','## Going Deeper: 1:34')
r('**1. 探子是谁要差的？** 这里说，','**1. 探子是谁要差的？** 他们走过「那大而可怕的旷野」，到了加低斯，摩西说，地就在面前，「不要惧怕」（1:19-21）。这时百姓提出要先差人去看。这里说，')
r("**1. Whose idea were the spies?** Here the people ask,",'**1. Whose idea were the spies?** They had crossed "all that great and terrifying wilderness" to Kadesh, and Moses told them that the land was before them: "Do not fear" (1:19–21). Then came the plan to send men ahead. Here the people ask,')
r('这时百姓提出要先差人去看。这里说，是百姓来求，','接着就有了差探子的事。这里说，是百姓来求，')
r('「够了」这个说法，下面还要听见两次：一次是绕山绕得够了（2:3），一次是对摩西说「罢了」（3:26）。','')
r(' We shall hear "enough" twice more: once of going round the mountains (2:3), and once when God says to Moses, "Enough from you" (3:26).','')
r('百姓要先差人去看，其实神一直走在前头，替他们看好了每一站。不信并不是因为凭据不够，是心里已经另有定论。','百姓要先差人去看，其实神一直走在前头，替他们看好了每一站。凭据并不少，是他们心里已经另有定论。')
r("Their unbelief did not come from too little evidence. Their hearts had already reached a different verdict.","There was no lack of evidence. Their hearts had already reached a different verdict.")
r('好消息，他们听见了；高大的人、坚固的城，他们也听见了。末了决定他们脚步的，是后一样。','好消息和坏消息，他们都听见了；决定他们脚步的，是坏消息。')
r('They had heard the good news, and they had heard about tall people and strong cities. It was the second report that decided where their feet went.','They had heard the good news and the bad, and it was the bad that decided where their feet went.')
r('她','她') if False else None

open(p,'w',encoding='utf8').write(t)

t=open('20.md',encoding='utf8').read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
def drop(s):
    global t
    assert t.count(s)==1; i=t.index(s); j=t.index('\n\n',i)+2; t=t[:i]+t[j:]
drop('葡萄园要等好几年。'); drop('A vineyard takes years.')
r('不是因为心里怕，是因为不肯信神，「却不肯上去」（1:26）。','不是因为心里怕，是因为他们不信神，不肯上去（1:26、32）。')
r('They would not trust God, and "would not go up" (1:26).','They did not believe God, and "would not go up" (1:26, 32).')
r('第5章刚刚叫他们','第5章叫他们')
open('20.md','w',encoding='utf8').write(t)

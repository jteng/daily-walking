t=open('13.md',encoding='utf8').read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
r("主耶稣却没有听，因为父的意思不是这样。","主耶稣却没有听，还重重地责备了他，因为父的意思不是这样。")
r("But the Lord Jesus did not listen, because this was not what the Father willed.","But the Lord Jesus did not listen. He rebuked him sharply, because this was not what the Father willed.")
r("也不再瞒着她，是谁救了我的命。","也不再瞒着她，告诉了她是谁救了我的命。")
r("and I no longer hide from her who it was that saved my life.","and I no longer hide it from her: I have told her who saved my life.")
r("神知道这人的难处。我没有这样的难处，没有人逼过我。","神知道这人的苦。我却不是给谁逼的。")
r("God knows how hard it is for them. It was not hard for me like that. No one ever forced me.","God knows what they suffer. But no one had forced me.")
r("这章的刑罚，今天不归任何人执行；这章的呼召，今天仍旧临到我们","这一章的刑罚，今天不归任何人执行；这一章的呼召，今天仍旧临到我们")
open('13.md','w',encoding='utf8').write(t)

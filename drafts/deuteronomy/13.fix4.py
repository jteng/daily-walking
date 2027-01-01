t=open('13.md',encoding='utf8').read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
r("我却不是给谁逼的。","可是并没有人逼过我。")
r("也不再瞒着她，告诉了她是谁救了我的命。","也不再瞒着她：我这条命是谁救的，我告诉她了。")
r("「但要叫世人知道我爱父","「要叫世人知道我爱父")
i=t.index("门徒起身，跟着他出去了"); j=t.index("::en")
t=t[:i]+'''同样是「我们」，去的地方却不一样。跟着她那一句，我离开了神。主耶稣这一句，是从「我爱父」说起的，要往父那里去。当中隔着我的罪，隔着十字架，那一段只有他能走，他替我走完了。如今他活着，领信他的人到父面前，这一句「我们」里面也有我。

'''+t[j:]
i=t.index("They got up and went out with him.")
t=t[:i]+'''Both of them said "us", but the two roads lead to different places. When I went along with hers, I left God. The Lord Jesus began his with "I love the Father", and it leads to the Father. My sin lay between, and so did the cross. Only he could go that part of the way, and he went all of it for me. Now he lives, and he brings those who trust him to the Father. When he says "us", I am included.
'''
open('13.md','w',encoding='utf8').write(t)

t=open('13.md',encoding='utf8').read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
r("他没有顺着彼得，却为彼得死了。那一天他若听了，彼得就没有救主，我也没有。像我这样","他没有顺着彼得，却为彼得死了，也为我死了。像我这样")
r("He did not give way to Peter, and he died for Peter. If he had listened that day, Peter would have had no Saviour, and neither would I. Someone","He did not give way to Peter, and he died for Peter, and for me. Someone")
i=t.index("有一回，许多门徒都退去了"); j=t.index("::en")
t=t[:i]+'''主耶稣也说过一句「我们」。那天晚上，他知道前面就是十字架，对门徒说：「但要叫世人知道我爱父，并且父怎样吩咐我，我就怎样行。起来，我们走吧！」（约14:31）

门徒起身，跟着他出去了。没有多久，他们都逃走，剩下他一个人往前去。那条路上，只有他能替我们死。

他走完了，又活着回来。这一句「我们」，是领人到父那里去的，我也在里面。

'''+t[j:]
i=t.index("There was a day when many of his disciples")
t=t[:i]+'''The Lord Jesus once said "us" too. That night he knew that the cross lay ahead, and he told his disciples, "I do as the Father has commanded me, so that the world may know that I love the Father. Rise, let us go from here" (John 14:31).

They got up and went out with him. Before long they had all fled, and he went on alone. On that road only he could die for us.

He went to the end of it, and came back alive. This "us" leads to the Father, and I am included in it.
'''
open('13.md','w',encoding='utf8').write(t)

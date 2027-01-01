t=open("07.zhwork.txt",encoding="utf8").read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
def drop(s):
    L=t.split("\n"); i=[k for k,l in enumerate(L) if l.startswith("E|"+s)]; assert len(i)==1,s
    del L[i[0]:i[0]+2]; return "\n".join(L)
t=drop("If there are times"); t=drop("because we have come"); t=drop("were worse sinners"); t=drop("He did not tell them")
r("古人讲打仗，说一个也没有留下，有时意思","古人说一个也没有留下，有时意思")
r("信徒若要结婚，也当找","信徒若要结婚，要找")
r("Today a believer who marries is to marry","Today a believer is to marry")
r("z|神爱以色列人，也要守自己","z|神爱他们，也要守自己")
r("神的爱里没有这个；","神的爱里没有私欲；")
r("两个「他」挨在一起，听不出谁是谁。","先说出「神」，就听得出谁是谁。")
r("稍不顺|","之前：「因为」接不上|")
r("C|「一样一样收着，好像收据」之前：「因为」接不上|","C|三个「因为」接不上前面|")
r("是英文句式|「这位","不像中文的说法|「这位")
r("让主自己说，引文也完整。","让主自己说，引文也完整。英文意思相同，不必改。")
r("把这句引完整就好。","把这句引完整就好。英文可不动。")
t=t.rstrip("\n")+"\nC|「渐渐」重复（顺便省字）|小标题已经是「渐渐」，紧接着不必再说一遍。\nZ|「渐渐」，原文是把「少」字说了两遍，一点一点地；\nz|原文是把「少」字说了两遍，一点一点地；\n"
open("07.zhwork.txt","w",encoding="utf8").write(t)

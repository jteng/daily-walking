import re
t=open('20.md',encoding='utf8').read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
def drop(start):
    global t
    i=t.index(start); assert t.count(start)==1; j=t.index('\n\n',i)+2; t=t[:i]+t[j:]
drop('**7. 「我有事，不能去」。**'); drop('**7. "I cannot come."**')
r('这些话是神对古时的以色列人说的，那几场仗也是他亲自吩咐的。今天','这些话，是神对古时与他立约的以色列人说的。今天')
r('God spoke these words to Israel long ago, about wars that he himself commanded. No nation','God spoke these words to Israel long ago, the nation that he had bound to himself by covenant. No nation')
r('第17章刚刚说过这话。敌人有马有车，以色列人没有，神却不叫他们去买，要他们靠他。','第17章刚刚说过这话。敌人有马有车，神却不叫以色列人也去积攒，要他们靠他。')
r('Chapter 17 has only just said so. The enemy have horses and chariots and Israel has none, but God does not tell them to go and buy some. They are to rely on him.','Chapter 17 has only just said so. The enemy have horses and chariots, but God does not tell Israel to gather as many. They are to rely on him.')
r('以色列人自己作主出去的时候，神并没有同去：头一次要上山，神说，「我不在你们中间」（1:42），他们就败了。','神不许以色列人上山地去，他们偏要去，神就说，「我不在你们中间」（1:42），他们果然败了。')
r('When Israel set out on their own authority, God did not go with them. The first time they wanted to go up into the hill country he said, "I am not in your midst" (1:42), and they were beaten.','When Israel insisted on going up into the hill country against his word, he said, "I am not in your midst" (1:42), and they were beaten.')
r('「竟不肯上去」（1:26）','「却不肯上去」（1:26）')
r('后来基甸照这话宣告，「凡惧怕胆怯的，可以离开基列山回去」，一下子走了二万二千人，只剩一万（士7:3）。神还说人太多，免得以色列人夸口说：「是我们自己的手救了我们」（士7:2）。得胜既在乎神','后来神嫌基甸的人太多，恐怕以色列人夸口说：「是我们自己的手救了我们」（士7:2）。基甸就照这一章宣告，「凡惧怕胆怯的」可以回去，一下子走了二万二千人，只剩一万（士7:3）。得胜既在乎神')
r('Later Gideon made this proclamation, "Whoever is fearful and trembling, let him return home", and twenty-two thousand left at once. Ten thousand remained (Judg 7:3). God still said that there were too many, in case Israel should boast, "My own hand has saved me" (Judg 7:2).','Later God told Gideon that he had too many men, and that Israel might boast, "My own hand has saved me" (Judg 7:2). So Gideon made the proclamation of this chapter, "Whoever is fearful and trembling, let him return home", and twenty-two thousand left. Ten thousand remained (Judg 7:3).')
r('古时的人，多半不会在大敌当前的时候这样放人回家。','')
r(' In the ancient world it can hardly have been usual to send men home like this with an enemy in sight.','')
r('有人认为，以利沙只是预先说出他们要做的事，没有吩咐他们做；有人认为，那是神为那一仗特别吩咐的；也有人认为，这里讲的是以色列人要取来居住的城，与摩押不同。列王纪没有解释。','有人认为，以利沙只是预先说出他们要做的事；也有人认为，那是神为那一仗特别吩咐的。列王纪没有解释。')
r('Some think that he was only foretelling what they would do, and not commanding it. Some think that it was a special command for that one war. Others think that our law is about cities that Israel would take to live in, which Moab was not. Kings does not explain.','Some think that he was only foretelling what they would do, and others that it was a special command for that one war. Kings does not explain.')
r('他受死的前夜，「惊恐起来','在客西马尼园里，主耶稣「惊恐起来')
r('On the night before he died he "began','In the garden of Gethsemane the Lord Jesus "began')
r('其实没有人比主耶稣更清楚','其实没有人比他更清楚')
r('But nobody knew better than the Lord Jesus what','But nobody knew better than he did what')
r('就像又挨了一次说','就像又受了一次责备')
r('又等着挨说','又等着受责备')
r('他接下去说的却是','主耶稣接下去说的却是')
r('we sinned','we sinned') if 0 else None
r('这是好的推论。神起初','神起初')
r(' That is a good inference. In the beginning',' In the beginning')
r('，有人还在伤害你','，有人还在伤害你') if 0 else None
open('20.md','w',encoding='utf8').write(t)

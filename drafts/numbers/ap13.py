import re
s=open('13.v2.md').read()
I=[
("t1 care",[("那都不是我那天晚上做的事。⏎⏎主耶稣也对跟从他的人讲过前面的路。","那都不是我那天晚上做的事。⏎⏎我还站在孩子们门外，小声说：「神啊，我害怕，没有告诉你，倒把我怕的事当作真事，说给孩子听。求你为主耶稣的缘故赦免我。」⏎⏎主耶稣也对跟从他的人讲过前面的路。"),
("That is not what I did that evening.⏎⏎The Lord Jesus also told those who followed him about the road ahead.","That is not what I did that evening.⏎⏎Still standing outside the children's door, I said under my breath, \"O God, I was afraid, and I did not tell you. I told the children what I feared as if it were true. For the Lord Jesus' sake, forgive me.\"⏎⏎The Lord Jesus also told those who followed him about the road ahead.")]),
("2",[("再也不死。⏎⏎我站在孩子们门外，小声说：「神啊，我害怕，没有告诉你，倒把我怕的事当作真事，说给孩子听。求你为主耶稣的缘故赦免我。」","再也不死。"),
("never to die again.⏎⏎I stood outside the children's door and said under my breath, \"O God, I was afraid, and I did not tell you. I told the children what I feared as if it were true. For the Lord Jesus' sake, forgive me.\"","never to die again.")]),
("3",[("他替我受了，死在十字架上。","他替我受了，死在十字架上。我在门外求的，神因着他赦免了我。"),
("He bore it in my place, and died on the cross.","He bore it in my place, and died on the cross. What I confessed outside that door, God has forgiven because of him.")]),
("4",[("说完了，他还是往那里去。","那十个人看过了，说：「我们不能上去。」主耶稣比谁都清楚前面有什么，还是往那里去。"),
("When he had said it, he still went there.","The ten had looked, and said, \"We are not able to go up.\" The Lord Jesus knew better than anyone what lay ahead, and still he went there.")]),
("5",[("有人是真看见了危险，要提醒别人。","有人是真看见了危险，或是真受过人的轻看，照实说出来。"),
("Some have seen a real danger and need to warn others.","Some have seen a real danger, or have really been looked down on, and they say so truthfully.")]),
("6",[("我说：「还不知道。我们一起去求主耶稣。」","我说：「还不知道。可是到了那边，主耶稣也听我们祷告。我们现在就告诉他。」"),
("I said, \"I don't know yet. Let's ask the Lord Jesus together.\"","I said, \"I don't know yet. But the Lord Jesus will hear us there too. Let's tell him now.\"")]),
("7",[("上耶路撒冷的那条路，马可也照实写了，他写跟从的人害怕。可是在同一节里，他先写的是：「耶稣在前头走」（可10:32）。","上耶路撒冷的那条路，马可也照实写了（可10:32）。他写跟从的人害怕。可是在同一节里，他先写的是：「耶稣在前头走」。"),
("Mark was truthful about that road up to Jerusalem too. He wrote that those who followed were afraid. But in the same verse, before that, he wrote, \"Jesus was walking ahead of them\" (Mark 10:32).","Mark was truthful about that road up to Jerusalem too (Mark 10:32). He wrote that those who followed were afraid. But in the same verse, before that, he wrote, \"Jesus was walking ahead of them.\"")]),
("8",[("医生看出危险，就应当照实说出来，这也是爱人。","医生看出危险，或是有人在教会里看见恶事，都应当照实说出来，这也是爱人。"),
("When a doctor sees danger, the truth ought to be told, and that too is love.","When a doctor sees danger, or someone sees evil done in the church, the truth ought to be told, and that too is love.")]),
("9",[("迦勒说「我们足能」，别人说「我们不能」。惧怕没有把神算进去，话就越说越大，人就越看越小。","迦勒说「我们足能」，因为赐地的神与他们同去。别人没有把神算进去，话就越说越大，人就越看越小。"),
("Caleb said \"we are well able\" and the others said \"we are not able\". When fear leaves God out, its words grow larger and larger, and we look smaller and smaller to ourselves.","Caleb said \"we are well able\", because the God who gave the land was going with them. The others left God out, and their words grew larger and larger while they looked smaller and smaller to themselves.")]),
("10",[("故事要到第14章才讲完。这一章停在探子的话上，","故事要到第14章才讲完：百姓不肯上去，神却没有收回给列祖的应许。这一章停在探子的话上，"),
("The story is not finished until chapter 14. This chapter stops","The story is not finished until chapter 14: the people will refuse to go up, yet God does not take back his promise to their fathers. This chapter stops")]),
("11",[("先对神说，也找一个","主耶稣已经为我们进到神面前，你可以先对神说，也找一个"),
("Tell God first, and tell someone who will look to him together with you.","The Lord Jesus has gone in to God for us, so you can tell God first, and then someone who will look to him together with you.")]),
("12",[("这十二个人都是有名望的，不过不是第1章帮助数点的那一班首领，名字都不同。犹大支派","这十二个人都是有名望的。犹大支派"),
("All twelve were men of standing, though they were not the chiefs who helped with the count in chapter 1; the names are all different. Judah","All twelve were men of standing. Judah")]),
("13",[("在这里提了一次。四十五年以后，迦勒已经八十五岁，","在这里提了一次。迦勒八十五岁的时候，"),
("Forty-five years later, when Caleb was eighty-five, the place he asked","When Caleb was eighty-five, the place he asked")]),
]
o=s
for n,ps in I:
  for a,b in ps:
    a=a.replace('⏎⏎','\n\n');b=b.replace('⏎⏎','\n\n')
    c=o.count(a)
    if c!=1: print('BAD',n,c,a[:40])
    s2=s.replace(a,b,1)
    if s2==s: print("NOAPP",n)
    s=s2
open('13.apptest.md','w').write(s)
def sz(t):
  m=re.sub(r'(?ms)^## (默想|Meditation)\n.*?(?=^::en|\Z)','',t); return len(m.encode())
print(sz(o),sz(s))
for t in(o,s):
  m=re.search(r'(?ms)^## 默想\n(.*?)^::en',t).group(1); print(len(re.findall('[\u4e00-\u9fff]',m)))

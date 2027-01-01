import re
p='04.md'; s=open(p,encoding='utf8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('听摩西讲话的人里，四十岁以上的，小时候到过何烈山','听摩西讲话的人里，四五十岁的，小时候到过何烈山')
r('许多改革宗信徒认为，第二诫也包括这一样。基督是神，人画得出来的只是一张人脸。','威斯敏斯德大要理问答就是这样讲的，许多改革宗信徒也这样相信。基督是神，人画得出来的只是一张人脸。')
r('有人认为，主说这话，想到的正是何烈山。','有人认为，主耶稣这样说，想到的正是何烈山。')
r('有三个词，前面说过人，这里又用来说神，不过都加上了「不」，或是反过来用：','前面说人会怎样，这一节就说神不是这样：')
r('- **紧紧连着：** 百姓曾经「专靠」神（4:4），也会松手；神「总不撇下你」，这个动词的意思，正是不松手。','- **松手：** 百姓「专靠」神（4:4），却也有松开的时候；神「总不撇下你」，「撇下」原文的意思就是松手。')
r('## 深读 申4:32-49','## 深读 4:32-49')
for v in ['4:3-4','4:6','4:11-12','4:15-18','4:19','4:20-22','4:29','4:31','4:39-40']:
    s=s.replace('（申'+v+'）。**','（'+v+'）。**')
r('三个字都没有说完，我就知道了。就是这个声音。','话还没有说完，我就知道了。就是这个声音。')
r('工钱多算了一点，他大概不会介意。有人等我一句实话','话说重了一点，他大概不会介意。有人等我一句实话')
r('人人都在等，他来了，站在他们中间，许多人看了一眼，说，这不是那木匠吗？','人人都在等，他来了，站在他们中间。他的同乡看了看，说，这不是那木匠吗？')
pr='主耶稣，我猜了你这么多年。你说过的话就在那里，我没有去听。求你饶恕我。你是怎样的，请你自己告诉我。\n\n'
r(pr,'')
r('可是我画的那一位，没有为我流过一滴血。',pr+'我画的那一位，没有为我流过一滴血。')
r('凡这样到他这里来的，他都饶恕，连认错了他许多年的人，也是一样。','他饶恕了我。认错了他许多年的人，到他这里来，他没有推开。')
r('两个人面对面站着，他还在问，神的儿子是谁。','那一位就在他面前了，他还在问，神的儿子是谁。')
s=s[:s.index('::en')]+'''::en
## The Shape of the Chapter

For three chapters Moses has told the story of the road so far. Now he turns to appeal to the people: "And now, O Israel, listen".
- **4:1–8, hear and do:** what other nation has a god so near to it? What other nation has laws so righteous?
- **4:9–24, do not forget Horeb:** that day they heard only a voice and saw no form, and so they must not make a carved image.
- **4:25–31, if they do forget:** they will be scattered, but if they seek God there they will find him.
- **4:32–40, go and ask:** from the beginning until now, has any other god done such things?
- **4:41–49, three cities, and the heading of the next address.**

Two sentences in this chapter begin in almost the same way. One says that "the LORD your God is a consuming fire"; the other says that "the LORD your God is a merciful God". The people heard a voice from this God, and they were still alive. Who is he, and how are they to listen to him? With his own death so near, this is what Moses cannot leave unsaid.

## Going Deeper: 4:1–8 A God So Near, a Law So Righteous

**1. "And now."** There have been few commands in the first three chapters. They told how God carried his people, and how the people would not believe him. Only after that does Moses say, "And now". What God has done comes first, and the words they are to keep come after. If they keep them they will "live", and go in and possess the land. This is about Israel's life under the covenant in that land. It does not say that anyone earns eternal life by keeping the law.

**2. "You shall not add ... nor take from it" (4:2).** This does not mean that God would never again give any other word. This very book promises that he will raise up a prophet and put his words in his mouth (18:18). What Moses forbids is that people should alter God's words for themselves, taking a little away when they find them too heavy, or adding rules of their own and calling those God's command as well. Chapter 12 says it again (12:32), and there are similar warnings in Proverbs and Revelation (Prov 30:6; Rev 22:18–19).

**3. Two groups of people (4:3–4).** Not long before, at Baal-peor, some had gone to worship another god, and they had died (Num 25). "But you who held fast to the LORD your God are all alive today." The word for "held fast" means to be joined closely. It has the same root as the word Genesis uses of a man who shall "hold fast to his wife" (Gen 2:24). These people were not without sin, but they had not left God to follow Baal. This is said about that one event. It cannot be used to claim that those who die young have been unfaithful.

**4. The nations are watching (4:6).** When other peoples hear these statutes they will say, "Surely this great nation is a wise and understanding people." Israel was not large, and was not famous for learning. The wisdom that outsiders would see was a people living by God's word: how they judged a case, how they treated the poor, how they paid a worker. If they did not keep it, what outsiders heard would be very different (29:24–28).

**5. Near, and righteous (4:7–8).** Moses asks two questions, one after the other. What great nation has a god so near, "whenever we call upon him"? What great nation has statutes so righteous? The two belong together. If God were near but not righteous, we could only be afraid when he came. If his law were righteous but he himself were far away, we should hear it and not know where to call for help. Israel's God is both. He is righteous, and when they call on him he is close by.

> The point: God first rescued them and came near to them, and then put his righteous words into their hands. When we listen to his word, we are listening to a God who can be called upon.

## Going Deeper: 4:9–24 "You ... Saw No Form"

**1. Three times, "take care".** The same Hebrew verb comes in 4:9, 15 and 23. Take care, lest you forget what you saw. Take care, for you saw no form. Take care, lest you forget the covenant. What Moses fears is first forgetting and then idols. When people forget what God has said, they make a god of their own to put in his place.

**2. To children and children's children (4:9–10).** Among those listening to Moses, people in their forties and fifties had been at Horeb as children. Younger ones could only hear of it from others. In a few more decades there would be no one left who had seen it, and so it had to be told. People without children have a part in this too. It was the whole people that God gathered that day, and the psalm says, "One generation shall commend your works to another" (Ps 145:4). Some have told their children for many years, and their children still do not believe. The telling God has given to us. To bring someone to faith is his own work.

**3. A voice in the fire (4:11–12).** The mountain burned up to the sky, with cloud and gloom around it. The people saw the fire, but they did not see God's form: "there was only a voice". The elders later went up and "saw the God of Israel", yet the text describes only what was under his feet (Exod 24:10). God said that Moses "beholds the form of the LORD", and this was what set Moses apart from others (Num 12:8). What the whole people received at the foot of the mountain was words: the Ten Commandments, written on two tablets of stone.

**4. No likeness of any kind (4:15–18).** The Hebrew word for "form" comes five times in this chapter (4:12, 15, 16, 23, 25). Moses goes from man and woman to animals, birds, creeping things and fish, which is roughly the order of creation in Genesis 1 turned round; and "male or female" uses the two words of "male and female he created them" (Gen 1:27). God made all these. To use them to represent the one who made them is to turn things upside down. Nor did God ask anyone to draw him. How we are to know him is for him to tell us.

People who make an image may not think that they are changing gods. When the golden calf was set up, Aaron called it "a feast to the LORD" (Exod 32:5). But an image does not speak, and wherever you put it, there it stays.

**5. Sun, moon and stars (4:19).** God has "allotted" them "to all the peoples". Some think that this means he gave the lights of the sky to all nations, so that everyone may have their light. Others think that it means he left the nations to worship them, as Stephen says that God "gave them over to worship the host of heaven" (Acts 7:42). Neither reading says that the nations were right to worship in this way. To Israel God's word is plain: you must not.

**6. May we make pictures of Jesus?** Christians do not agree:
- **No:** this is the teaching of the Westminster Larger Catechism, and many Reformed believers hold it. Christ is God, and all that we can draw is a human face.
- **Yes, but not to worship them:** many other Protestants think that, since the Son of God really became man and was really seen, pictures may be used to tell his story.
- **Images may be venerated:** the Orthodox and Roman Catholic churches do so, and explain that they are not worshipping the image itself. Protestants generally do not accept this.

We shall not settle it here. The first two groups have this in common: they do not bow down to a picture, and they do not let one take the place of what he has said.

**7. The iron furnace, and the man who cannot cross (4:20–22).** An iron furnace is for smelting iron, and that is what Egypt had been. God brought them out of it "to be a people of his own inheritance". They were going to inherit a land, and God says that they are his inheritance. Then Moses mentions once more that he must die on this side of the river. He will not have that good land himself, and still he pleads with others not to lose it.

**8. "A consuming fire, a jealous God" (4:24).** We spoke of God's jealousy when we read the commandment in Exodus 20 (Exod 20:5). He has made a covenant with his people, and he will not let other gods take them from him. If someone said that he loved you, and did not mind at all when you went after another, what sort of love would that be? God is jealous because he loves them, and because they are his.

But no one may use this to defend human jealousy. Some husbands or wives search a phone, forbid visits to family, or hit, and then say, "It's because I love you." That is control, and not the jealousy of God. God is holy. He never accuses anyone falsely, and he does not keep people by hurting them. If someone is controlling you in this way, you may tell a person you can rely on, you may go to the police, and you may go somewhere safe.

> The point: that day the people saw fire and heard words, and saw no form. What God is like is for him to tell us. When we forget what he has said, we make a god to suit ourselves.

## Going Deeper: 4:25–31 From There You Will Find Him

**1. "Grown old in the land" (4:25).** Moses is not speaking of the time when they have just gone in, but of the time when they have children and grandchildren. Nothing dramatic has happened. Life has settled down, the old story has grown stale, and an idol gets made.

**2. Heaven and earth as witnesses (4:26–28).** Moses calls heaven and earth to witness. If they do this they will perish from the land and be scattered among the peoples, and only a few of them will be left. Later the northern kingdom and then Judah did fall, and the reason that Kings gives is this, that they forsook God and worshipped idols (2 Kgs 17:7–18; 24:20). This was a warning within the covenant, and the prophets and Kings tell us that it came true. Outside the Bible's own story, the Jewish people have suffered many persecutions through the centuries. No one may use these verses to explain them, still less as a reason to hate Jews. And if you are a refugee, far from your own country, do not conclude from this passage that God is punishing you.

**3. They wanted images, and they get them (4:28).** There they will serve gods of wood and stone "that neither see, nor hear, nor eat, nor smell". At Horeb God did not let himself be seen, but he saw them and heard them and spoke to them. The gods that people make are the other way round: we can see them, and they cannot see us. The psalm adds, "Those who make them become like them" (Ps 115:8).

**4. "From there" (4:29).** "But from there you will seek the LORD your God and you will find him, if you search after him with all your heart and with all your soul." There is no sanctuary there and no altar. It is the place to which their sin has driven them. Moses does not say that they must first find a way back to Canaan and then seek God. They can seek him from there. Jeremiah later wrote the same thing to the exiles in Babylon: "You will seek me and find me, when you seek me with all your heart" (Jer 29:13).

"With all your heart" does not mean that we must first produce a heart without one stray thought before God will see us. It means really turning to him, and no longer holding on to the idol with one hand. And chapter 30 will say that even such a heart is God's gift (Deut 30:6).

**5. "In the latter days" (4:30).** The Hebrew can also mean simply "in days to come". Some think that it refers only to the years of exile, and was fulfilled in the return from Babylon. Others think that it also looks on to the coming of the Messiah. Others connect it with what Paul says about the salvation of Israel, and think that it is still future (Rom 11:25–29). The text does not give us a timetable. What it does make clear is that when they return, God will be there.

**6. People forget, and God does not (4:31).** Why will they find him? Every reason that Moses gives lies in God: "For the LORD your God is a merciful God." Earlier the chapter has said what people do, and now it says that God is not like that:
- **Forgetting:** twice Moses fears that the people will "forget" (4:9, 23). God will not "forget" the covenant that he swore.
- **Ruin:** by carving idols the people "act corruptly" and ruin themselves (4:16, 25). God will not "destroy" them, and the Hebrew verb is the same.
- **Letting go:** the people "held fast" to God (4:4), and yet there are times when they let go. God "will not leave you", and the Hebrew for "leave" means to let go.

Verse 26 says "utterly destroyed", and this verse says that he will not destroy. The rebellious generation really would be cut off from the land, but God would not let this people come to an end. Their hope does not rest on how well they seek, but on what God has sworn. "Merciful" is also the word that God used when he proclaimed his name to Moses after the golden calf (Exod 34:6).

> The point: those whose own sin has taken them far away can still seek God from there. He will be found, because he is merciful and does not forget his covenant.

## Going Deeper: 4:32–49 There Is No Other

**1. Go and ask (4:32–34).** Moses tells them to ask from the day God made man, and from one end of heaven to the other. Has any other people heard the voice of a god speaking out of fire, and lived? Has any other god gone to take one nation out of another to be his own? (The Chinese Union Version puts verse 33 into verse 32, so its verse 33 is blank.) Moses does not offer an argument to prove that God exists. He invites them to look into what God has done.

**2. "To you it was shown" (4:35).** Earlier he said that they saw no form, and now he says that something was shown to them. What God let them see was what he did, and what he let them hear was his words. Having seen and heard, they were to know "that the LORD is God". This gives no ground for pride. Israel knew God only because he had first made himself known to them. A believer today who uses these words to look down on other peoples has misused them.

**3. "Because he loved your fathers" (4:37).** Reading from Genesis, this is the first time that the verb "love" is used of God's love for people. He had loved them before, of course, but here Moses says it openly. Why did God choose them and bring them out? Because he loved. "With his own presence" is literally "with his face", the same expression as in God's promise to Moses, "My presence will go with you" (Exod 33:14). They had not seen God's form, and yet God himself had been with them all the way.

**4. "Lay it to your heart" (4:39–40).** Verse 35 spoke of knowing, and now Moses says that what they know must be taken to heart. So he comes back at last to keeping God's commands, "that it may go well with you and with your children after you". This is about Israel's days in that land. It does not promise believers today that if they obey they will have money and never be ill.

**5. Three cities (4:41–43).** Numbers 35 has told us about the cities of refuge. Here we read only that the three east of the Jordan were set apart. Moses could not cross the river himself, but of what God had commanded he did beforehand the part that he could. The chapter began by telling them to listen, "that you may live". Here even someone who has killed without meaning to has a place to run to, to "save his life"; the Hebrew is simply "and live".

**6. "The valley opposite Beth-peor" (4:44–49).** These verses are the heading of the next address, and give its time, its place and its hearers. Beth-peor has the same name in it, Peor, as the Baal-peor of 4:3. There the people had fallen not long before, and many had died. Opposite that very place God has his words spoken once more to those who are alive.

> The point: God brought them out and spoke to them because he loved. There is only one such God.

## Going Deeper: From Horeb to Christ

**1. How Hebrews reads this chapter.** "You have not come to what may be touched, a blazing fire and darkness and gloom and a tempest" (Heb 12:18). These words are close to the Greek translation of Deuteronomy 4:11. Those who believe in Christ have come to Mount Zion, and to Jesus, the mediator of a new covenant (Heb 12:22–24). Has the fire gone out, then? No. The writer goes straight on, "do not refuse him who is speaking", and ends by quoting Deuteronomy: "our God is a consuming fire" (Heb 12:25, 29). The mountain is a different one, but the God who speaks is the same.

**2. God himself has given his image.** People may not make an image of God, but God has sent his Son. "He is the image of the invisible God" (Col 1:15), "the exact imprint of his nature" (Heb 1:3). Jesus said to Philip, "Whoever has seen me has seen the Father" (John 14:9). John says, "No one has ever seen God; the only God, who is at the Father's side, he has made him known" (John 1:18). This does not overturn Deuteronomy. At Horeb God would not have people draw him. When the time came, he came himself.

**3. We are still to listen.** On the mountain the Lord Jesus was transfigured, and the disciples saw his face shine. Then a cloud came, and "a voice from the cloud said ... 'listen to him'" (Matt 17:5). We do not see his face today, but we have his words in Scripture. Jesus also rebuked people who knew the Scriptures well. He told them that they had never heard the Father's voice, and "his form you have never seen", because they did not believe the one whom he had sent (John 5:37–38). Some think that when the Lord Jesus said this he had Horeb in mind. Whoever will not listen to the Son of God has not yet heard God.

**4. Fire and mercy.** Deuteronomy puts the two sentences in one chapter and does not explain how they come together. Reading the whole Bible, we see it at the cross. God did not pretend not to see the idols, and he did not lay his mercy aside. The Father sent his Son, and Christ willingly bore God's judgment in the place of sinners, and died, so that God "might be just and the justifier of the one who has faith in Jesus" (Rom 3:25–26). On the third day he rose from the dead.

**5. "All people everywhere to repent."** In Athens, a city full of idols, Paul said that we must not think of God as "an image formed by the art and imagination of man". Once the nations did not know, but now God "commands all people everywhere to repent", because the day of judgment is fixed, and the one who will judge has been raised from the dead (Acts 17:29–31). Moses said that those who seek God from there will find him. What the Lord Jesus says is more wonderful still: he himself came "to seek and to save the lost" (Luke 19:10). Wherever you are, you can leave the god you have made today, turn to the true God, and trust in his Son.

> The point: at Horeb God let them hear only a voice. Now he has spoken by his Son. This Son is his image, who died for sinners and rose again. Listen to him.

## Meditation

**Reflect:** "You heard the sound of words, but saw no form; there was only a voice." (4:12)

I stood at the door for ten minutes, waiting for someone.

We had known each other for seven years, but only on the telephone. I order paper for a small printing works, and she takes the calls in another city. We spoke every Tuesday morning. When we had finished with the paper we would talk a little about the weather, or about her cat. Now she was passing through, and had said that she would like to come and see me.

I had long known what she looked like: tall, thin, with short hair and round glasses. I looked at the people coming and going, one after another, and none of them was her. Someone was standing beside me, waiting too, and I moved over a little to make room.

Then she turned and said, "Excuse me..."

She had not finished, and I knew. It was that voice.

We both laughed. She isn't tall, and she doesn't wear glasses. I had put those glasses on her. She had worn them for seven years and never known.

I was still smiling on the way home when some words from Deuteronomy came to me: "You heard the sound of words, but saw no form."

I have drawn a face for God too.

In my picture he is getting on in years, very kind and very busy, and he doesn't much notice me. I can't say where I got that face. It was not from anything he has said. When I have something to decide I glance at it, and then I tell myself, "God probably won't mind." I spoke a little too harshly; he probably won't mind. Someone is waiting for me to tell the truth, and I keep putting it off; he probably won't mind that either. I have said "probably" for years, and I have seldom opened the Bible to see what he has actually said.

It is not a sin when a picture passes through the mind. And if someone has hurt you in God's name, and you see that person's face whenever you think of God, that is not your sin either. Someone else painted that over him.

My sin is that God has spoken plainly, and instead of listening I guess. To listen I must wait for him to speak, and he may say what I don't want to hear. Guessing is much easier. I drew the face, and I do its thinking for it.

Later God did give us a face. His Son came, "the image of the invisible God". But Isaiah had said long before, "he had no form or majesty that we should look at him, and no beauty that we should desire him" (Isa 53:2). Everyone was waiting, and he came and stood among them. The people of his own town looked at him and said, isn't this the carpenter?

If I had been there, I am afraid that I too would have moved over a little, and gone on waiting for the one I had drawn.

Lord Jesus, all these years I have been guessing about you. What you have said was there, and I did not go and listen. Forgive me. What you are like, please tell me yourself.

The one I drew never shed a drop of blood for me. The one who died for me is this one, whom I did not recognise. They struck his face, and they nailed him to the cross. I had put my own imagination in the place of the true God, and the judgment that this sin deserves the Lord Jesus bore for me. The Father gave him to us, and he himself was willing. On the third day God raised him from the dead.

He has forgiven me. I had taken him for someone else for so many years, and when I came to him he did not turn me away. If the one you have in mind is your own drawing too, leave the picture where it is. It cannot save you. Turn round and trust in the Lord Jesus, and let him tell you himself.

There is a man in John's Gospel who was blind from birth. The Lord Jesus put mud on his eyes and told him to go and wash. He washed, and came back seeing, but he did not know what the one who had given him his sight looked like. He had heard the voice. He had never seen the face.

Later he told the truth about Jesus, and was thrown out for it. The Lord Jesus heard of it, and went and found him. There he was in front of him, and the man was still asking who the Son of God was.

The Lord Jesus did not leave him to guess.

"You have seen him, and it is he who is speaking to you." (John 9:37)
'''
open(p,'w',encoding='utf8').write(s)

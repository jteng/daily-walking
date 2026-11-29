# Theology review: Luke 12 and 13 (theology-reviewer, pass 1)

Files: `plans/books/luke/12.md` (36,131 bytes), `plans/books/luke/13.md` (32,955 bytes).
Checks run: `scripts/check_cuv_quotes.py` on both files (the only items it flags are the meditation dialogue lines, which are correct as written); an ESV substring check on every double-quoted ::en string; `scripts/bible_lookup.py` on every cited reference in both files (about 110 verses).

## Verdicts

- **12.md: ready after must-fix items** (2 must-fix, 2 should-fix, 6 consider)
- **13.md: ready after must-fix items** (1 must-fix, 4 should-fix, 5 consider)

---

## Luke 12

### Must-fix

**12-M1. ESV misquote of Luke 1:53.**
Location: 深读 12:13-21, point 4. In ::en: "From the start Luke has said that God "has sent the rich empty away" (Luke 1:53)."
Problem: The ESV reads "and the rich he has sent empty away." The quoted words are not ESV.
Fix: either delete the sentence in both languages (one of the recommended cuts, see 12-S2), or
- en: `From the start Luke has said, "the rich he has sent empty away" (Luke 1:53).`
- zh: no change (「叫富足的空手回去」 is verbatim CUV).

**12-M2. Augustine and Calvin are given as one view on 12:10, but Calvin disagrees with Augustine in the very section cited.**
Location: 深读 12:1-12, point 4, first bullet. zh: 「奥古斯丁在一篇讲道（第71篇）里说，这罪就是到死不肯悔改；加尔文（《基督教要义》3.3.22）说，人明明被真理的光照着……却存着恶意抗拒。改革宗和福音派的释经者大多这样理解。」 en: "Augustine, in one of his sermons (Sermon 71), says this sin is impenitence to the end; Calvin (*Institutes* 3.3.22) describes …"
Verification: Both attributions are accurate in themselves. Sermon 71 (on Matt 12:31-32) identifies the sin as impenitence (the *cor impoenitens*) persisting to the end of life. *Institutes* 3.3.22 defines it as deliberate, malicious resistance to truth by people so struck by its light that they cannot plead ignorance. But in the same section Calvin cites Augustine's definition ("obstinate perverseness, persisting to death, with distrust of pardon") and says it does not fit Christ's words that it will not be forgiven "in this age." The bullet heading 「到底拒绝」 / "Final rejection" fits Augustine, not Calvin. As written, the draft puts a view Calvin explicitly rejected under his name.
Fix (replace the first bullet):
- zh: `- **拒绝圣灵为基督所作的见证：** 奥古斯丁在一篇讲道（第71篇）里说，这罪就是到死不肯悔改；加尔文（《基督教要义》3.3.22）认为这个定义还不够贴近经文，他强调的是：人明明被真理的光照着，无法推说不知道，却故意、存着恶意抗拒。两人侧重不同，却都认为这不是一句无心的话，而是对圣灵所指明之真理的顽梗拒绝。改革宗和福音派的释经者大多在这两点之间理解这罪。`
- en: `- **Rejecting the Spirit's witness to Christ:** Augustine, in one of his sermons (Sermon 71), says this sin is impenitence persisting to the end; Calvin (*Institutes* 3.3.22), who thought that definition did not fit Jesus' words closely enough, stresses deliberate, malicious resistance by people so struck by the light of the truth that they cannot plead ignorance. They differ in emphasis, but both see not a careless word but a hardened refusal of the truth the Spirit makes plain. Most Reformed and evangelical interpreters read the sin somewhere between these two.`
Then adjust the bridging sentence slightly so it covers both accents. zh: 「两种理解可以一起看：这罪不是一句说漏了嘴的话，也不是信徒一时的跌倒，而是一颗明知而故意、到底拒绝圣灵所指明的基督的心。」 en: "…but a heart that knowingly and finally refuses the Christ to whom the Spirit points."

### Should-fix

**12-S1. The "fifth sparrow thrown in" is hedged in the body but stated as fact in the 要点 / The point line.**
Location: 深读 12:1-12, 要点: 「连一只搭着送的麻雀也不忘记」; en "does not forget even a sparrow thrown in for nothing."
Problem: The inference is a common and fair one (Matt 10:29 gives two for one assarion, so two assaria should buy four, and Luke has five), but it depends on fixed market prices, and the body rightly says 「有人指出」 / "some point out." The summary line drops the hedge. Also, the body never gives the arithmetic, so a reader cannot see where the idea comes from.
Fix:
- Body, zh: after 「（太10:29）」 insert 「一分买两只，两分该是四只；」 so it reads 「……（太10:29）；一分买两只，两分该是四只；有人因此指出，照路加的说法，第五只是搭着送的……」. en: "…(Matt 10:29). If one penny buys two, two pennies should buy four; so some point out that on Luke's figures the fifth is thrown in…"
- 要点, zh: 「可是这位当怕的神，连五个卖二分银子的麻雀，一个也不忘记。」 en: "Yet the God we are to fear does not forget even one of five sparrows sold for two pennies."

**12-S2. Length: 36.1 KB against the ~35 KB target. Recommended cuts, about 1.1-1.2 KB in total, with no loss of argument:**
1. 12:13-21 point 4: delete the Luke 1:53 sentence in both languages (this also clears 12-M1). About 145 B.
2. 12:13-21 point 3: delete the Ps 14:1 sentence (zh 「诗篇说，『愚顽人心里说：没有神』（诗14:1）；这个财主……也没有别人。」; en "'The fool says in his heart…' … and no one else either."). The Bailey point already makes the "no one else" observation. About 290 B. If you would rather keep the "fool" link, shorten it to zh 「神称他为『无知的人』：他的计划里没有神，也没有别人。」 / en "God calls him a fool: there was no God in his plans, and no one else either."
3. 12:22-34 point 1: delete the two sentences 「耶稣称门徒为『小信的人』……也不要挂心」（12:29）」 / "Jesus calls the disciples 'you of little faith'… nor be worried' (12:29)." About 300 B. They are not needed for the point that follows.
4. Meditation paragraph 4: delete 「苏弟兄的父母省吃俭用一辈子，留下这套房子，自己却什么也没有带走。」 / "Brother Su's parents scrimped all their lives to leave this flat, and took none of it with them." About 215 B.
5. Meditation last paragraph: delete 「一个家分家业的时候，每个人都在等别人先承认自己，先让一步。」 / "When a family divides an estate, everyone is waiting for someone else to acknowledge them first, to give way first." About 210 B.
Do not cut the safeguarding and legal sentences in meditation paragraph 5 or the pastoral line on 12:10.

### Consider

**12-C1. Pastoral line on 12:10 (asked to check): it is sound and well hedged (「往往」 / "usually"). One addition would make the gospel ground explicit.** Problem: as written, the comfort rests on the reader's own fear as evidence. Packer's emphasis would add why the sin is unforgivable (it refuses the only remedy, not because Christ's blood falls short) and the open invitation. Add at the end of the paragraph:
- zh: 「这罪不得赦免，不是因为基督的血不够，而是因为人拒绝了唯一的赦免；凡到他那里去的，他「总不丢弃」（约6:37）。」
- en: "It is unforgivable not because Christ's blood falls short, but because it refuses the only forgiveness there is; and whoever comes to him he "will never cast out" (John 6:37)."
(Both quotations verified: CUV 约6:37 「我总不丢弃他」; ESV "I will never cast out".) If you want this without adding length, take it from cut 3 above.

**12-C2. Second bullet on 12:10: Acts 4:8 is a weak support.** It shows Peter filled with the Spirit but says nothing about witness that is rejected. Use Acts 5:32 and 7:51 instead: zh 「（徒5:32；7:51）」, en "(Acts 5:32; 7:51)". The verses read: "we are witnesses… and so is the Holy Spirit"; "you always resist the Holy Spirit."

**12-C3. 12:49 CUV question vs ESV wish (asked to check): the description is accurate and neither version is called wrong.** If you want one line of grammar: the Greek τί θέλω εἰ ἤδη ἀνήφθη can be read as an exclamation, "how I wish it were already kindled!" (taking τί as "how" and εἰ as "that"; ESV, most moderns), or as a question, "what do I wish, if it is already kindled?" (KJV; CUV). zh: 「原文可以读成感叹（『我何等愿意它已经着起来』），也可以读成问句；」 en: "The Greek can be read as an exclamation or as a question;". Optional.

**12-C4. Exod 2:14 echo.** Luke himself quotes Exod 2:14 twice in Stephen's speech (Acts 7:27, 35, "Who made you a ruler and a judge?"), so the echo is stronger than 「令人想起」 suggests. Optional: add 「（参徒7:27、35）」 / "(see Acts 7:27, 35)". Same author, and in Acts 7:35 the rejected one is the one God sent as ruler and redeemer, which fits well.

**12-C5. Meditation paragraph 3: 「耶稣没有说他错了」 / "Jesus does not say he is wrong."** Jesus' 「你这个人！」 and the warning against covetousness are at least an implied rebuke. 深读 point 1 words it better (「没有说他的要求不合理」). Suggest zh: 「耶稣没有判定兄弟俩谁对谁错，也没有替哥哥说话」 / en "Jesus does not rule on which brother is right, nor does he take the elder brother's side".

**12-C6. Bailey attribution: verified in substance.** In *Through Peasant Eyes* (1980), and again in *Jesus Through Middle Eastern Eyes* (2008), Bailey says the rich man has no one to talk to but himself, where a village would normally decide such things in community. The sentence is safe as written. A book title is optional.

---

## Luke 13

### Must-fix

**13-M1. ESV misquote: 13:31 is "at that very hour", not "time".**
Location: ::en, The Shape of the Chapter: "The chapter's opening and its last section both begin "at that very time" (13:1, 31)."
Problem: ESV 13:1 reads "at that very time" but 13:31 reads "At that very hour" (Greek καιρῷ vs ὥρᾳ). CUV has 「正当那时」 in both verses, so the zh is correct.
Fix (en only): `The chapter's opening and its last section both begin with the same phrase, "at that very time" and "at that very hour" (13:1, 31).`

### Should-fix

**13-S1. The Mishnah and 4 Ezra are presented as the debate "of the time", and the Mishnah line is cut off before its exceptions.**
Location: 深读 13:22-30, point 1. zh 「一个当时常讨论的问题……《密西拿·公会篇》10.1说，全以色列在来世都有份；《以斯拉四书》8.3却说，被造的人多，得救的人少。」
Verification: Both citations are correct. m. Sanh. 10.1 opens "All Israel has a share in the world to come" (quoting Isa 60:21). 4 Ezra 8:3 reads "Many have been created, but few shall be saved." But 4 Ezra dates from about AD 100 and the Mishnah was compiled about AD 200, and m. Sanh. 10.1 goes straight on to list those who have no share (for example, those who deny the resurrection). As written, the two look like a simple contemporary yes/no.
Fix:
- zh: `**1. 一个常被讨论的问题。** 「主啊，得救的人少吗？」（13:23）稍后的犹太文献可以看出不同的回答：《密西拿·公会篇》10.1（约主后200年编成）说「全以色列在来世都有份」，接着却列出一些没有份的人；《以斯拉四书》8.3（约主后100年）说，被造的人多，得救的人少。耶稣没有给他一个数字。`
- en: `**1. A question often debated.** "Lord, will those who are saved be few?" (13:23). Slightly later Jewish writings show different answers: the Mishnah (*Sanhedrin* 10.1, compiled about AD 200) says "All Israel has a share in the world to come," then lists those who have none; *4 Ezra* 8.3 (about AD 100) says that many have been created but few will be saved. Jesus gives no number.`
(Brief name form: keep 《密西拿·公会篇》.)

**13-S2. The two views on the unevangelized are not defined symmetrically.**
Location: 深读 13:22-30, point 5, second bullet. zh 「救恩不只是因基督的工作，也要藉着明确信靠基督才能得着」; en "salvation is not only through Christ's work but is received through explicit faith in Christ".
Problem: "Not only … but also" reads as if exclusivists add something to Christ's work, which they deny. The inclusivist bullet begins with the same ground clause, so the exclusivist bullet should too. Then the difference is only about how salvation is received.
Fix:
- zh: `- **排他论：** 救恩只因基督的工作，而且人要藉着听见福音、明确信靠基督才能得着（徒4:12；约14:6；罗10:13-14）。罗纳德·纳什（《耶稣是唯一的救主吗？》，1994）、卡森（《神不沉默》，1996）持这种看法。`
- en: `- **Exclusivism:** salvation is only through Christ's work, and it is received by hearing the gospel and putting explicit faith in Christ (Acts 4:12; John 14:6; Rom 10:13–14). Ronald Nash (*Is Jesus the Only Savior?*, 1994) and D. A. Carson (*The Gagging of God*, 1996) hold this view.`
(Attributions verified: Pinnock, *A Wideness in God's Mercy*, Zondervan 1992; Nash, *Is Jesus the Only Savior?*, Zondervan 1994; Carson, *The Gagging of God*, Zondervan 1996, which argues against Pinnock's and Sanders' inclusivism. Check the Chinese title of the Carson book against any existing Chinese edition before using it; if none can be confirmed, write 《神不沉默》（*The Gagging of God*） or give the English title only.)

**13-S3. The paraphrase of *Lumen Gentium* 16 leaves out its grace clause.**
LG 16 says those who through no fault of their own do not know the Gospel, "yet sincerely seek God and, moved by grace, strive by their deeds to do his will as it is known to them through the dictates of conscience," can attain salvation. As written, the draft can read as if sincere seeking alone saves, which LG 16 does not say.
- zh: `……梵蒂冈第二次大公会议的《教会宪章》第16节也说，非因自己的过错而不认识福音、却真诚寻求神，并在恩典推动下按良心所知努力遵行神旨意的人，可以得救。`
- en: `…the Second Vatican Council's *Lumen Gentium* 16 also says that those who through no fault of their own do not know the gospel, yet sincerely seek God and, moved by grace, strive to do his will as their conscience knows it, can attain salvation.`

**13-S4. Parity: ::en gives book titles and years for Pinnock, Nash and Carson, ::zh gives none.**
Fix: add them to the zh as in 13-S2, and for Pinnock: 「克拉克·平诺克（《神宽广的怜悯》，1992）持这种看法」, or the English title in parentheses if no Chinese title is established. Or remove all titles from both languages. Either way the two bodies should match, and the two views should carry equal citation weight.

### Consider

**13-C1. One line each side would make the 13:23-30 discussion fully even-handed (optional; watch length).** Exclusivists note that Cornelius (Acts 10:34-35, an inclusivist text) was still sent Peter to hear "a message by which you will be saved" (Acts 11:14). Inclusivists reply that God's acceptance of him (10:35) came before he heard the message. If added, add both sentences, not one. Many on both sides also treat those incapable of hearing (infants, the severely disabled) as a separate case (WCF 10.3); one clause would answer a question readers often ask.

**13-C2. 13:10-17 point 3: 「一个在会堂里被人忽略了十八年的女人」 / "A woman overlooked in the synagogue for eighteen years."** The text does not say she was overlooked, only that she was bound for eighteen years and was present in the synagogue. Suggest zh 「一个被捆绑了十八年的女人」, en "A woman bound for eighteen years".

**13-C3. 13:31-35 point 1: 「想把他赶出加利利」 / "push him out of Galilee."** Where this happens is unclear: Antipas ruled Galilee and Perea, and Jesus is already on the journey. Suggest 「想把他赶出希律的辖区」 / "to push him out of Herod's territory."

**13-C4. 13:35 「在主后70年应验」 / "was fulfilled in AD 70".** This is widely held, but the present tense ἀφίεται ("is left/forsaken") lets many see the forsaking begin now, with AD 70 as its outworking. Suggest zh 「在主后70年圣殿被毁时显明出来（参21:20）」, en "came to its full outworking in AD 70 (see 21:20)".

**13-C5. Meditation (asked to check): sound. Keep the substance.** It neither invents hope nor pronounces judgment:
- The eyelid movement is left unexplained (「他到今天也不知道」).
- He is told not to make up a deathbed conversion and not to pass sentence in God's place.
- "Everyone will be saved" and "an honest man is safe" are both explicitly refused, and Jesus' "many will not be able" is kept.
- Acts 4:12 is kept.

Gen 18:25 is used soundly. It is Abraham's appeal to the Judge's justice, used here to entrust the case, not to predict an outcome. Note that in Gen 18-19 the Judge's justice both spared the righteous and judged Sodom, and the draft rightly draws no leniency from the verse. John 5:22 is used soundly too: it identifies the Judge with the Son. That lets the prayer move rightly from 「审判全地的主啊」 to 「那张开翅膀……的，就是你」, so the Judge is the one who longed to gather and went to the cross. The substitution line 「在十字架上替我们挡住了审判」 is plain and correct. The uncle's answer turns the question back to the hearer, as 13:24 does, and Rom 9:2 legitimizes grief.

One small option: 「得救只有藉着耶稣（徒4:12）；爷爷不是没有听过。」 is honest, but a grieving reader may hear it as a half-verdict. Placing it straight after 「可是爷爷最后那几个月心里发生了什么，熊弟兄不知道」 would keep both truths together. zh: 「得救只有藉着耶稣（徒4:12），爷爷也不是没有听过；可是他最后那几个月心里发生了什么，熊弟兄不知道。」 en: "There is salvation in no one else (Acts 4:12), and his grandfather had heard; but what passed in the old man's heart in those last months, Brother Xiong does not know." This only merges two adjacent sentences, so the length change is negligible.

---

## Items verified and sound (keep)

- **Josephus, *Ant.* 18.3.2:** correct. This is the aqueduct built with temple funds and the clubbing of protesters (also *J.W.* 2.9.4). The draft rightly says the 13:1 massacre and the Siloam tower are attested only in Luke and does not identify them with any known event. This follows the brief's "do not invent."
- **"Fifth sparrow":** a legitimate, hedged inference in the body (see 12-S1 for the summary line).
- **Greek claims checked:** δεῖ in 13:14 and ἔδει in 13:16 (the "must/ought" wordplay), with λύει/λυθῆναι (untie/loosed) in 13:15-16; πνεῦμα ἀσθενείας (a spirit of weakness); "daughter of Abraham" unique in the NT (it occurs in 4 Maccabees, not in the NT); ἀποθήκη linking 12:18 and 12:24; συνέχομαι with Phil 1:23; ἀγωνίζεσθε; Gen 18:6 "three seahs." All accurate.
- **12:10 context:** Mark's context and Luke's (witness before synagogues) are set out correctly. The pastoral line is present, hedged and gospel-shaped.
- **12:8-9 with Peter's restoration (22:32, 61-62):** a good canonical guard against despair.
- **12:37:** the master who serves, read with 17:8 and 22:27, and the meditation's ending, are exegetically grounded and Christ-centered. The 12:50 baptism is taken as his death, and "before the fire falls, he himself must go under the flood" is a strong salvation-historical point.
- **Legal and safeguarding lines in the 12 meditation:** going to court can be right (Rom 13:4), the wronged sibling may claim a lawful share, and coercion of the elderly is reported. Balanced.
- **13:32 "third day":** both readings are given, and the combination is fairly offered. The irony of 13:33 is handled correctly (John died outside Jerusalem). The several visits recorded in John are a good harmonizing note on "how often."
- **13:22-30:** "strive" is guarded against merit, and the warning "many will not be able" is kept. Gen 18:25 is used for entrusting, not speculation.
- **Quotations:** every CUV 「」 quotation in both files checks verbatim. Every ESV quotation checks except the two listed (12-M1, 13-M1).

## Applied (reviser)

- 12-M1: applied by deleting the Luke 1:53 sentence in both languages (cut 1).
- 12-M2: applied; bullet replaced as given in zh/en, bridging sentence adjusted ("明知而故意" / "knowingly and finally").
- 12-S1: applied; arithmetic added to the body, 要点 / The point reworded as given.
- 12-S2: cuts 1, 3, 4, 5 applied; cut 2 applied in the shortened "God calls him a fool" form. Also cut the Mark 8:15 comparison and the "wealth and poverty" Introduction line to offset additions (12.md now 35.6 KB).
- 12-C1: applied (John 6:37 sentence, zh/en).
- 12-C2: applied (Acts 5:32; 7:51 for Acts 4:8).
- 12-C3: not applied, optional and length is already over target.
- 12-C4: applied (参徒7:27、35 / see Acts 7:27, 35).
- 12-C5: applied in zh; en already read "nor does he take the elder brother's side", first clause changed to "does not rule on which brother is right".
- 12-C6: no change needed (verified).
- 13-M1: applied (en only).
- 13-S1: applied as given, zh/en.
- 13-S2: applied as given; Carson cited by English title only in zh, since no Chinese edition of *The Gagging of God* could be confirmed.
- 13-S3: applied, zh/en.
- 13-S4: applied; zh now gives Pinnock and Nash with translated title plus English title and year, Carson with English title and year, matching ::en.
- 13-C1: applied, both sides plus the WCF 10.3 clause (13.md had room: now 34.3 KB).
- 13-C2, 13-C3, 13-C4: applied, zh/en.
- 13-C5: applied (zh sentences merged; en already in merged form).
- Checks: check_cuv_quotes flags only meditation dialogue; build OK; 37 tests passed; books.json restored.

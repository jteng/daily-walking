# Theology review: Luke 22 and 23 (first pass)

Reviewer: theology-reviewer (Carson/Packer-style; independent of the drafter). No chapter file edited.

## Verdicts

- **22.md:** ready after must-fix items (must-fix 1, should-fix 5, consider 8)
- **23.md:** ready after must-fix items (must-fix 1, should-fix 4, consider 9)

Doctrine is sound in both files. Christ's deity and humanity are held together: the true man who asks in 22:42, the obedient Son who goes willingly, and the King who saves others by not saving himself. The cup is God's wrath drunk "on behalf of sinners". Both meditations state substitution plainly. The fixes are about accuracy, plus one place in 23 where the cross sections should say substitution outright.

## Checks run

- `scripts/check_cuv_quotes.py`: 22.md flags 「在我磨炼之中，常和我同在的」, a real misquote of 22:28 (22 must-fix 1). The other flags in both files are meditation dialogue, the proverb 家丑不可外扬 / 父债子还, and the Apostles' Creed wording, so they are fine.
- `scripts/bible_lookup.py` on every quoted or cited verse: Luke 2:11, 25, 38; 3:21; 4:13, 21; 6:12, 16, 27-28; 9:3, 9, 18, 22, 23, 28, 51; 10:4; 14:27; 18:13; 19:9, 41; 20:25; 21:37; 22:3-7, 15, 17, 19-22, 24-25, 27-28, 31-32, 35-39, 41-45, 47-53, 56, 60-62, 66, 69-70; 23:2, 4, 8-9, 12, 14-19, 22-23, 25-31, 34-48, 50-51, 53, 55-56. Also Exod 12:6, 14; 24:8; Ps 31:5; 55:12-14; 110:1; Prov 27:6; Isa 51:17; Jer 31:34; Dan 7:13; Hos 10:8; Amos 8:9; Matt 5:41; 27:15, 46; Mark 14:30; 15:21, 39; Acts 2:10; 3:14, 17; 4:27; 7:52, 60; 23:29; 25:25; 26:31; Rom 13:4; 16:13; 1 Cor 6:7; 11:23-25; Phil 1:23; Heb 5:7; 10:19-20; 1 Pet 3:18; Rev 2:7. Apart from 22:28, every CUV quotation is verbatim and every ESV quotation matches the ESV XML. Every reference points where it claims.
- CUV and ESV both lack 23:17 (`bible_lookup` shows "—" / "***"), as 23.md says.
- CUV 23:45 reads 「日头变黑了」, which follows the reading *eskotisthē ho hēlios*. The ESV's "the sun's light failed" follows *tou hēliou eklipontos*. The zh note in 23 does not fit the CUV wording (23 should-fix 1).
- Cross-references exist: `john/18.md` section 2 (Passover chronology, Carson named), `1corinthians/10.md` (views of the Supper), `luke/16.md` (intermediate state, WCF 32.1, soul sleep), `1peter/03.md` (3:19 and the descent clause, including the note that many Chinese versions of the Creed omit it).
- Story chronology holds: 22 (8 years; partner left at year end; clients called 3 weeks later). 23 (7 years; 800k → 230k; first payment to the old man 3 years ago; baptized a year later). One slip in 22's prayer (22 consider 5).

## Attribution and manuscript checks (as the coordinator asked)

- **22:19b-20.** Correct as drafted. The shorter text (19a only) is in D and Old Latin a, d, ff2, i, l. Old Latin b, e and the Old Syriac (Curetonian, Sinaitic) rearrange the verses. Metzger's *Textual Commentary* says the longer text is read by all Greek witnesses except D, so "every surviving Greek manuscript except Codex Bezae" is right. To be safe, add "(so Metzger)" (22 consider 4). Westcott-Hort called it a "Western non-interpolation", and the RSV (1946/52) and NEB followed the shorter text. NA26-28 and UBS print the longer text without brackets. One correction to the brief: Bart Ehrman (*Orthodox Corruption of Scripture*) argues for the shorter text, so "most scholars", not "all", is the right wording, and the draft already says "most".
- **22:43-44.** Correct. Omitted by P75 (also P69vid), ℵ¹ (the first corrector), A, B, T, W, syr-s, cop-sa and part of bo. Present in ℵ* and ℵ² (a later corrector restored them), D, L, Θ, Ψ, f1, the majority text, it, vg, syr-c, p, h. Family 13 moves them to after Matt 26:39. NA27/28 print them in double brackets. UBS judges them not original but kept for their "evident antiquity". "The original scribe of Sinaiticus wrote them" is correct.
- **Justin, *Dialogue with Trypho* 103:** correct (103.8): in the "memoirs" of the apostles, his sweat fell "like drops" while he prayed. **Irenaeus, *Against Heresies* 3.22.2:** correct ("nor would he have sweated great drops of blood"). Keep both.
- **Brown / Bock / Nolland on 22:43-44.** Raymond Brown (*The Death of the Messiah*, 1994) leans slightly toward Luke's authorship, and Bock (BECNT) judges the verses probably original. Both are safe as "lean toward Luke". **I cannot confirm Nolland's (WBC 35C) verdict.** Name him only if the drafter checks the page; otherwise use "other commentators" (22 should-fix 4). Ehrman's anti-docetic interpolation thesis (with Plunkett, *CBQ* 1983, and in *Orthodox Corruption*) is correctly stated. The motive for omission is attested early: Epiphanius (*Ancoratus* 31) says some orthodox removed the verses out of fear. This is optional.
- **23:34a.** Correct. Omitted by P75, ℵ¹, B, D*, W, Θ, 070, it-a, d, syr-s, cop-sa, bo-pt. Present in ℵ*, ℵ², A, C, D², L, Ψ, f1, f13, the majority text, most Latin, syr-c, p, h; Irenaeus (Latin) and Origen (Latin) know it. NA28 prints it in double brackets. The draft paraphrases Metzger well: "though probably not a part of the original Gospel of Luke, bears self-evident tokens of its dominical origin". Raymond Brown argues that it is original, so he can be named on that side (23 should-fix 3).
- **23:17.** Correct. Omitted by P75, A, B, K, L, T, Π, it-a, cop-sa. Present in ℵ, W, Θ, Ψ, f1, f13 and the majority text. D and some versions put it *after* v. 19, and that shifting position is the usual sign of an insertion (23 consider 2).
- **Marshall / Bock on the swords (22:36-38).** Both read the saying figuratively, as preparation for the hostility to come. Both hear *hikanon estin* as a weary dismissal ("Enough of this!"), not "two will do". Safe as drafted.
- ***Unam Sanctam* (Boniface VIII, 18 November 1302):** correct. It reads the "two swords" of 22:38 as the spiritual and temporal powers, both "in the power of the Church". Bernard of Clairvaux had earlier used the image. However, it is filed under the wrong reading (22 should-fix 2).
- **Josephus, *Ant.* 4.219:** this is in 24.md, not 22 or 23. Checked anyway: "let not the testimony of women be admitted" (4.8.15). 24.md states it correctly.
- **Rufus (Mark 15:21; Rom 16:13):** hedged properly ("only possible"). Optional extra (23 consider 3).
- **23:43 "today".** The NWT (2013) reads "Truly I tell you today, you will be with me in Paradise". Seventh-day Adventists read it the same way. One supporting claim in the draft is false as worded (23 must-fix 1). For Paradise: the LXX uses *paradeisos* for Eden (Gen 2:8), which is correct. 2 Cor 12:4 is the other NT use (23 consider 4).
- **Descent clause.** Calvin, *Institutes* 2.16.8-12: correct. Heidelberg Q44: correct ("during all his sufferings, but especially on the cross"). WLC Q50: correct ("continuing in the state of the dead, and under the power of death till the third day; which hath been otherwise expressed... He descended into hell"). Formula of Concord IX: correct ("the entire person, God and man, after the burial descended into hell, conquered the devil"; not to be probed with "lofty and acute thoughts"). Catechism 632-635: right range. Its wording on "opened heaven's gates to the just" is in 637, and "to free the just" in 633 (23 consider 1).
- **PRC Civil Code Art. 1161:** stated correctly. Heirs answer for the deceased's taxes and debts only up to the actual value of the estate; voluntary repayment beyond that is allowed; an heir who renounces the inheritance is not liable. There is one nuance the meditation should not contradict (23 consider 6).

---

## 22.md

### Must-fix

**22-M1. Misquote of 22:28.**
- Location: 深读 22:24-38, point 2. zh: 「主却称他们为「在我磨炼之中，常和我同在的」」.
- Problem: The CUV reads 「我在磨炼之中，常和我同在的就是你们」. The draft puts 我 in the wrong place and drops the end of the verse. The check script flags it.
- Fix (zh): 「这些刚刚还在争大的门徒，主却对他们说：「我在磨炼之中，常和我同在的就是你们」，又把国赐给他们（22:28-30）。」 The en ("those who have stayed with me in my trials") matches the ESV and needs no change.

### Should-fix

**22-S1. 1 Corinthians 6 is softened to "trivial matters".**
- Location: 默想, paragraph 5. zh: 「石弟兄可以请律师追讨，必要时向法院起诉。保罗不愿意信徒为小事彼此告状（林前6:1-7），他可以先请教会里可靠的长老调解；调解不成再走法律程序，本身不是不饶恕（罗13:4）。」 en: "Brother Shi may hire a lawyer and, if necessary, go to court. Paul did not want believers suing one another over trivial matters (1 Cor 6:1–7), so he can first ask trustworthy elders to mediate…"
- Problem: Paul's point is stronger than "over trivial matters". He calls lawsuits between believers before unbelieving courts "already a defeat" and asks, "Why not rather suffer wrong?" (6:7). That verse is the one the reader will meet, so the meditation should face it. The order should also be Matt 18:15-17 first and lawyer second, not the reverse. Recourse to law after the church's process has failed, especially where third parties (laid-off staff) are harmed, is a common evangelical judgment, and the text can present it as one. Giving up the claim should remain open as an option.
- Fix (zh), replacing both sentences: 「拷走客户资料、违反合伙协议，如果触犯了合同或法律，石弟兄可以先请律师弄清自己的权利。保罗责备哥林多信徒在不信的人面前彼此告状：「你们彼此告状，这已经是你们的大错了」（林前6:7）。所以他该先私下去找对方，再请教会里可靠的长老调解（太18:15-17）。对方若拒绝教会的劝解，这事又牵连到员工的生计，许多福音派牧者认为，按法律程序处理本身不是不饶恕（罗13:4）；他也可以甘心放下，不再追讨。」
- Fix (en): "If copying the client files and breaking the partnership agreement violated the contract or the law, Brother Shi may first consult a lawyer about his rights. Paul rebuked the Corinthians for taking one another to court before unbelievers: 'To have lawsuits at all with one another is already a defeat for you' (1 Cor 6:7). So he should first go to the man privately, then ask trustworthy elders to mediate (Matt 18:15–17). If the man refuses the church's counsel and the matter affects the livelihoods of his staff, many evangelical pastors judge that going through the courts is not in itself unforgiveness (Rom 13:4); he is also free to let the claim go."
- Note: the 22:22 "woe" sentence before this can stay. Keep the 家丑不可外扬 line as it is; it is right.

**22-S2. *Unam Sanctam* is filed under the "literal reading".**
- Location: 深读 22:24-38, point 3, first bullet.
- Problem: The medieval two-swords reading is allegory, the opposite of a literal reading. Placing it here makes the self-defense reading look guilty by association.
- Fix (zh) first bullet: 「**字面的读法：** 耶稣准许门徒带刀自卫；有人据此为正当防卫辩护。」 After the three bullets, add a short sentence or simply drop it (it also helps the length): 「（中世纪还有人把「两把刀」寓意化为教会的属灵权柄和世俗权柄，如教宗卜尼法斯八世1302年的通谕《一圣》；这已离开了经文的原意。）」
- Fix (en) first bullet: "**A literal reading:** Jesus permits the disciples to carry swords for self-defense; some use the verse to defend legitimate self-defense." Optional sentence after the list: "(In the Middle Ages the 'two swords' were also allegorized as the church's spiritual and temporal powers, as in Pope Boniface VIII's bull *Unam Sanctam*, 1302; that leaves the text behind.)"

**22-S3. Only one way of fitting 22:66-71 with Mark is given.**
- Location: 深读 22:47-71, point 4. zh: 「路加只写天亮时的这一场，可能是把两次合在一起叙述。」 en: "Luke gives only the hearing at daybreak, perhaps combining the two in one account."
- Problem: Many harmonizers (Bock among them) take Luke 22:66-71 as the formal morning session that Mark 15:1 only mentions in passing. On that view Luke leaves out the night hearing (apart from the mocking, 22:63-65). Both options should be shown.
- Fix (zh): 「路加只写天亮时的这一场：可能是把两次合在一起叙述，也可能这正是可15:1提到的清早会议，路加略去了夜间的审问。」
- Fix (en): "Luke gives only the hearing at daybreak: either he combines the two in one account, or this is the formal morning session that Mark 15:1 mentions, with the night hearing left out."

**22-S4. Nolland's view on 22:43-44 is not confirmed.**
- Location: 深读 22:39-46, point 3, second bullet. zh: 「雷蒙德·布朗、达雷尔·博克、约翰·诺兰等人认为证据两边都有分量，或倾向认为是路加原有的」.
- Problem: Brown and Bock both lean toward Luke's authorship and are safe to name. I cannot confirm Nolland's verdict in WBC 35C. Do not name a scholar for a view that has not been checked.
- Fix (zh): 「**原文或难以断定：** 雷蒙德·布朗、达雷尔·博克等人倾向认为这两节是路加原有的；也有释经者认为证据两边都有分量，难以断定。删去的原因，可能是有人觉得这样的软弱与耶稣的神性不相称。」
- Fix (en): "**Original, or undecided:** Raymond Brown and Darrell Bock lean toward their being Luke's own; other commentators judge the evidence finely balanced. The verses may have been dropped by someone who felt such weakness did not fit Jesus' divinity."
- Keep Nolland only if the drafter checks his page in WBC 35C and he holds this view.

**22-S5. The ending is too close to chapter 12's ending (cross-chapter).**
- Location: 默想, last two sentences of the prayer. zh: 「第二天，你把身体舍了，把血流了，服事到底。主啊，我也坐在你的桌子旁边，心里满是怨恨；你还是在我们中间，如同服事人的。」 en: "…serving to the end. Lord, I too sit at your table with a heart full of resentment; and you are still among us as the one who serves."
- Problem: Chapter 12 ends "That master will have him sit down, dress himself for service, and come and serve him". Its 深读 also quotes 22:27. Both chapters would close on the Lord serving the reader at table, with the same cadence. 22:27 is the assigned ending, so keep it. But land on what is particular to this chapter: "among you" included the betrayer, and so it includes me in my resentment. Do not end on the word "serve" or on picture of table service (girding, being seated), which belong to 12.
- Fix (zh), replacing the last two sentences: 「那一晚，你说「在你们中间」，那「你们」里面也有犹大。第二天，你把身体舍了，把血流了。主啊，今天坐在你桌边、心里满是怨恨的，是我；你没有把我请出去，那饼仍是为我擘开的。」
- Fix (en): "That night, when you said 'among you,' Judas was among the 'you.' The next day you gave your body and poured out your blood. Lord, the one sitting at your table today with a heart full of resentment is me; you have not sent me away, and the bread is still broken for me."
- This also cuts about 150 bytes. The sentence before it ("那一晚，你服事了桌边的每一个人……") can then be trimmed to 「那一晚，争大的、要不认你的、要出卖你的，你都服事了。」 / "That night you served them all: those who argued for rank, the one who would deny you, and the one who would betray you."

### Consider

**22-C1. "Now he returns" (22:3).** zh 「现在它回来了」, en "now he returns". This echoes Conzelmann's "Satan-free period", but Luke shows Satan active between 4:13 and 22:3 (10:18; 11:18; 13:16). Fix: zh 「到了这里，魔鬼又亲自出手了」. en "now he strikes again in person".

**22-C2. Two wills at 22:42.** The draft guards the Trinity well with 「子与父同一个心意」. With 「不要成就我的意思」 in view, one clause would close off any idea of two divine wills. zh: 「（教会认信基督有神、人两个意志，他人性的意志甘心顺服神的旨意，第三次君士坦丁堡会议，681年。）」 en: "(The church confesses that Christ has a divine and a human will, his human will freely yielding to God's will; Third Council of Constantinople, 681.)" Skip it if length is tight.

**22-C3. Name the edition at 22:43-44.** zh 「现代希腊文新约」 and en "the standard Greek New Testament" differ slightly. Use 「现代通行的希腊文新约（NA28）」 / "the standard Greek New Testament (Nestle-Aland 28)". Optional: "a corrector of Sinaiticus later marked them for deletion" / 「后来有校正者把它们标为删除」.

**22-C4. 22:19b-20 attribution.** Add "(so Metzger)" after "every surviving Greek manuscript except Codex Bezae", and in zh 「（麦慈格语）」 or 「据布鲁斯·麦慈格」. Optional: "a few modern scholars (e.g. Bart Ehrman) still prefer the shorter text" / 「今天仍有少数学者（如巴特·埃尔曼）主张较短的经文」. This keeps "most scholars" honest.

**22-C5. The prayer reverses who gave the farewell.** zh 「最后用一杯酒送我走」 and en "sent me off with a toast". In the story Shi gave the dinner and the partner left. Fix: zh 「最后在我给他办的送别饭上举杯，说最感谢的就是我」. en "and at the farewell dinner I gave him he raised his glass and said I was the one he was most grateful for".

**22-C6. The word to the betrayer-reader.** zh 「这张桌子上，也有为你预备的饼和杯」 and en "There is bread and a cup on this table for you too". This can read as an invitation to the Supper before repentance (1 Cor 11:27-28). Point to the body given instead. zh 「那「为你们舍的」身体，也是为你舍的」. en "The body 'given for you' was given for you too". Then keep the sentence on confession and restitution.

**22-C7. 22:32.** zh 「主却单单为将要跌倒最重的彼得祷告」 and en "the one about to fall hardest". The text gives its own reason: Peter is to "strengthen your brothers" (22:32b). Add zh 「又要他回头以后坚固他的弟兄」. en "and charges him, when he has turned again, to strengthen his brothers".

**22-C8. 22:53 gloss.** zh 『这个时候』 is not CUV wording (CUV: 「你们的时候」), and en "this hour" differs from the ESV's "your hour". Fix: zh 「黑暗可以掌权，却只能在「你们的时候」掌权」. en "Darkness may rule, but only for 'your hour.'"

### Length (22: 36,753 bytes → about 35,000)

The fixes above add about 500 bytes, so cut about 2,200:
1. 深读 22:1-23, point 5 (zh 473 + en 540 bytes): cut it to two sentences. zh: 「「记念」不只是想起往事，而是像以色列人守逾越节那样，在神面前领受那一次的拯救（出12:14）。基督怎样临在于圣餐中，各传统理解不同（见本研读哥林多前书第10章），却都承认：主的桌子是为他舍身流血所救的罪人预备的。」 en to match. Saves about 450.
2. Drop the *Unam Sanctam* sentence (22-S2). Saves about 250.
3. 深读 22:39-46, point 4 (296 + 352): keep "a comparison", drop the hematidrosis sentence, or cut it to 「不必把比方当作医学报告」. Saves about 250.
4. 本章脉络, the 「本章讨论」 paragraph (182 + 215): cut it to the two text-critical items and the swords. Saves about 150.
5. 默想, paragraph 3: quote only Ps 55:12a, 13 (「原来不是仇敌辱骂我……不料是你；你原与我平等，是我的同伴，是我知己的朋友！」) and drop v. 14. Saves about 250.
6. The prayer: apply 22-S5. Then drop 「我撕了那张照片」 / "I tore up that photo", since the story already told it. Saves about 300.
7. 深读 22:47-71, point 2: drop the last sentence (「黑暗可以掌权……」) if you do not apply 22-C8. Saves about 150.
8. 深读 22:24-38, point 1: drop 「「恩主」在当时是君王和施主常用的尊号」 / "'Benefactor' was a common title…" (the point stands without it). Saves about 200.

---

## 23.md

### Must-fix

**23-M1. 23:43: "never elsewhere followed by 'today'" is false as worded.**
- Location: 深读 23:32-43, point 4. zh: 「「我实在告诉你」是耶稣常用的开头，别处从不加「今日」」. en: "'Truly, I say to you' is Jesus' usual opening, never elsewhere followed by 'today'".
- Problem: Mark 14:30 reads *amēn legō soi hoti sy sēmeron tautē tē nykti…* ("Truly, I tell you, this very night", where *sēmeron* means "today"). So "today" *does* follow the formula, but it belongs to the clause that follows. The accurate claim is that the formula is never qualified by "today". Correctly stated, Mark 14:30 actually supports the majority reading. Watch the build: a bare Luke reference must not come straight after a Mark reference.
- Fix (zh), reordered so the Luke references come first: 「几乎所有释经者和译本都把「今日」连在后面：「今日」是路加爱用的词（2:11；4:21；19:9）；「我实在告诉你」是耶稣常用的开头，福音书里从没有用「今日」来修饰「告诉」，像可14:30「我实在告诉你，就在今天夜里……」，「今天」也属于后面那句话。保罗也说「情愿离世与基督同在」（腓1:23）。」
- Fix (en): "Nearly all interpreters and translations join 'today' to what follows: 'today' is one of Luke's favorite words (2:11; 4:21; 19:9); and 'Truly, I say to you' is Jesus' usual opening, which nowhere in the Gospels takes 'today' as a modifier. In Mark 14:30, 'Truly, I tell you, this very night…', the Greek word for 'today' likewise belongs to what follows. Paul too speaks of his 'desire to depart and be with Christ' (Phil 1:23)."
- Optional, same point: 「原文没有标点」 / "The Greek has no punctuation". Better: 「最早的抄本几乎没有标点」 / "The earliest manuscripts have little or no punctuation".

### Should-fix

**23-S1. 23:45: the zh note does not fit the CUV's wording.**
- Location: 深读 23:44-56, point 1. zh: 「「变黑了」原文可以指日食」. en: "The Greek for 'failed' can mean an eclipse".
- Problem: CUV 「日头变黑了」 translates the reading *kai eskotisthē ho hēlios* (A, D, W, Θ, the majority text), which has nothing to do with an eclipse. The verb that can mean eclipse is *eklipontos*, found in P75, ℵ*, B and C*, and the ESV follows it. The en is accurate for the ESV. The zh tells the Chinese reader that a word in their own Bible means something it does not.
- Fix (zh): 「和合本「日头变黑了」是照亚历山大抄本、伯撒抄本和多数抄本译的；较早的P75、西奈抄本和梵蒂冈抄本作「日头失去光」，这个动词常用来指日食（英文标准版照这个读法）。可是逾越节在月圆的时候，不可能有日食，所以多数释经者认为路加只是描写日光消失，没有解释它的原因。」
- Fix (en): "The Chinese Union Version's 'the sun was darkened' follows Alexandrinus, Bezae and most manuscripts; the earlier P75, Sinaiticus and Vaticanus read 'the sun failing', a verb often used of eclipses, which the ESV follows. But Passover falls at full moon, when a solar eclipse is impossible, so most interpreters think Luke simply describes the sunlight failing without explaining how."

**23-S2. Say substitution outright in the cross sections.**
- Location: 深读 23:1-25, the 要点 line. zh: 「路加要我们知道，耶稣不是为自己的罪而死。」 en: "Luke wants us to know that Jesus did not die for his own sin."
- Problem: The 深读 sections of the cross chapter say only what Jesus did *not* die for. The Barabbas sentence is careful and good, but it is explicitly "not itself the doctrine". Some readers think Luke has no atonement theology. Luke's own link to Isa 53:12 (22:37) answers them and states the positive in a few words. The meditation already says it well.
- Fix (zh): 「路加要我们知道，耶稣不是为自己的罪而死；他「被列在罪犯之中」（22:37），是替罪人死的。」
- Fix (en): "Luke wants us to know that Jesus did not die for his own sin; 'numbered with the transgressors' (22:37), he died in the place of sinners."

**23-S3. 23:34a: name a representative for the "original to Luke" side.**
- Location: 深读 23:32-43, point 1, first bullet.
- Problem: The second view names Metzger and the committee, but the first names no one, so the two sides are not presented symmetrically (WORKFLOW, theology lessons).
- Fix (zh): 「**原属路加：** 雷蒙德·布朗等学者认为，抄写者可能因为耶路撒冷在主后70年被毁，觉得神没有赦免这城，就删去了；……」
- Fix (en): "**Original to Luke:** Raymond Brown (*The Death of the Messiah*) and others argue that scribes may have dropped it after Jerusalem fell in AD 70…"

**23-S4. The closing line can be read as Christ paying the money debt.**
- Location: 默想, last paragraph. zh: 「他什么都不欠，却背起了不属于他的一切：父亲的债，儿子的恨，也有我的。」 en: "…the father's debt, the son's hatred, and mine."
- Problem: The meditation has spent many paragraphs on a 230,000-yuan debt. "The father's debt" in the final line will be heard as that debt, which blurs the careful distinction made in the paragraph before: the money Shao can repay, the debt before God he cannot. Say "sin".
- Fix (zh): 「父亲的罪，儿子的恨，也有我的。」 Fix (en): "the father's sin, the son's hatred, and mine."

### Consider

**23-C1. The descent clause: tighten and link to the text.**
(a) As in 1 Peter 03, note that many Chinese versions of the Creed in common use omit the line. zh 「（许多华人教会通用的译本没有这一句）」. en "(a line many Chinese versions omit)".
(b) Say why it belongs here. "Today… in Paradise" (23:43) and "into your hands I commit my spirit" (23:46) are the texts Reformed writers cite against a descent to a place of torment between death and resurrection. zh 「改革宗常引23:43、46说明：基督死后，他的灵魂是在父的手中、在乐园里。」 en "Reformed writers often cite 23:43, 46: after death his spirit was in the Father's hands, in Paradise."
(c) Catechism wording: "freed the just who had gone before him" (633) or cite 632-637.
To save space, cut each tradition to one clause and point to 1 Peter 3 for the detail.

**23-C2. 23:17.** Add the strongest argument: zh 「伯撒抄本把它放在第19节以后，位置不定，也显出是后来补的」. en "Codex Bezae places it after verse 19, and such shifting placement is a sign of an insertion."

**23-C3. Rufus.** Optional: "Mark was probably written for Rome, where Romans 16 sends its greetings, though Rufus was a common name" / 「马可福音很可能是为罗马的教会写的，罗马书第16章也是寄到罗马；不过鲁孚是常见的名字」. The current hedge is already sufficient.

**23-C4. Paradise.** Add 2 Cor 12:4 ("caught up into paradise") next to Rev 2:7. zh 「（参林后12:4；启2:7）」. Put the Luke-related references first.

**23-C5. "Entrust his father into God's hands" at the grave.** zh 「去那里把父亲交在神的手中」 and en "to entrust his father there into God's hands". The father's faith is unknown, so this should not read as prayer for the dead. Fix: zh 「把父亲交给那位公义又怜悯的审判者（创18:25）」. en "to leave his father with the Judge of all the earth, who does right (Gen 18:25)". Gen 18:25 is chapter 13's frame, but a passing mention is fine. Otherwise simply 「把父亲交给神」.

**23-C6. Legal nuance: the mother.** Article 1161 frees Shao beyond the estate. But debts from a family-run restaurant may count as joint marital debts for which his mother is personally liable (Civil Code Art. 1064). Without overloading the paragraph, 「请教律师」 could become 「请教律师（也替母亲问清楚她的责任）」 / "consult a lawyer (including about his mother's position)". This keeps the meditation from implying that no one in the family is liable.

**23-C7. "The real cross".** zh 「真正的十字架……西门一步也没有替他背」 and en "The real cross… Simon did not carry a single step". The wooden cross *was* the real cross. Fix: zh 「十字架真正的重量，就是罪和神的忿怒」. en "The real weight of the cross, sin and God's wrath…". Do the same in the final line: 「背着十字架真正重担的，只有这一位义人」 / "the one who bore the cross's real weight was this Righteous One alone".

**23-C8. The curtain.** The *katapetasma* is probably the inner curtain, but some take it as the outer one. zh 「多数人认为这是隔开圣所和至圣所的幔子」. en "Most take it as the curtain that separated…"

**23-C9. Parity.** en "he descended into hell (or 'to the dead')". The zh has no equivalent, and adding 23-C1(a) covers it.

### Length (23: 38,045 bytes → about 35,000)

The fixes add about 900 bytes, so cut about 3,900:
1. Descent section (zh lines 57-62 and en lines 147-152, about 1,880 bytes): cut it to one sentence per tradition plus 23-C1(b), and point to 1 Peter 3. Saves about 900.
2. 深读 23:1-25, point 4, verse 17 (286 + 335): cut it to one sentence plus 23-C2. Saves about 250.
3. 深读 23:44-56, point 5, Joseph (541 + 600): drop the Simeon and Anna comparison and the spices sentence (23:56 is picked up in 24). Saves about 450.
4. 深读 23:26-31, point 1: drop the crossbeam and Matt 5:41 sentences. Saves about 300.
5. 深读 23:1-25, point 2: quote only 23:4 and 23:22, and summarize 23:14-15 as "and again after Herod" / 「希律那里回来以后又说了一次」. Saves about 350.
6. 默想, paragraph 2 (921 + 1,168): drop the sister, the scooter and 「教会里的人都说他孝顺、有担当」. Saves about 450.
7. 默想, 「可是路加说」 paragraph (1,116 + 1,194): 9:23 is already in the 深读 and Pilate's three verdicts are in 23:1-25. Cut those two sentences. Saves about 500.
8. 本章脉络, the 「本章讨论」 paragraph (188 + 189): cut it to the four topics without detail. Saves about 150.
9. 深读 23:26-31, point 3: drop the Hos 10:8 quotation clause and keep the reference. Saves about 150.

---

## Sound, keep

- 22: the 22:19-20 "for you" twice, with Exod 24:8 and Jer 31:34. The singular/plural "you" in 22:31-32. The cup of wrath (Isa 51:17), with "true man's request / obedient Son" and the Trinity guard. "Like great drops" as a simile, not a medical report. Jesus' answer in 22:70 read as an affirmation. The Lord's Supper views labelled symmetrically. Just war and pacifism given without a verdict. The meditation is strong: Ps 55:12-14, Jesus naming the deed without cursing, forgiveness distinguished from restored trust, the line against 家丑不可外扬, Shi's own sin of slander, and a word to the reader who is the betrayer.
- 23: the three political charges, the three verdicts of innocence and the Acts parallels. The Barabbas "picture, not doctrine" caution. The three cries of "save yourself" linked to 4:3, 9. "They know not" not meaning innocence (Acts 3:17). The 23:43 discussion with Phil 1:23 and the pointer to chapter 16. *Dikaios* given as both "righteous" and "innocent". The Gospels' choices of last words shown as complementary. In the meditation, Article 1161 is accurate, the money is separated from the debt owed to God, the abuse and police lines are present, and it ends on the Righteous One.

Verdict: 22 ready after must-fix items; 23 ready after must-fix items.

## Applied (reviser)

22.md (36,753 → 35,634 bytes):
- 22-M1: applied (22:28 now verbatim CUV; en unchanged).
- 22-S1: applied zh/en as given (1 Cor 6:7 quoted verbatim, Matt 18:15-17 first, lawyer for rights, freedom to let the claim go).
- 22-S2: applied; literal bullet reworded and the *Unam Sanctam* clause dropped entirely (length cut 2), not moved.
- 22-S3: applied (both harmonizations, Mark 15:1).
- 22-S4: applied; Nolland removed (not checked), Brown and Bock kept as "lean toward Luke", "other commentators" for the balanced view.
- 22-S5: applied, with the preceding sentence trimmed as suggested; second 那一晚 dropped to avoid repetition.
- 22-C1: applied ("strikes again in person").
- 22-C2: not applied; added then removed for length, as the report allows.
- 22-C3: applied (NA28 / Nestle-Aland 28); optional corrector note not added (length).
- 22-C4: "(so Metzger)" / 据布鲁斯·麦慈格说 applied; optional Ehrman sentence not added (length).
- 22-C5, C6, C7, C8: applied.
- Length: cuts 1-6 and 8 applied (7 superseded by C8); also dropped the Exod 12:6 sentence, the two-cups scribal explanation, Prov 27:6, the Heb 5:7 line and the "farewell words at table" sentence.

23.md (38,045 → 36,189 bytes):
- 23-M1: applied (Luke refs first, Mark 14:30 explained; "earliest manuscripts have little or no punctuation").
- 23-S1: applied; zh gives the P75/ℵ/B reading without quote marks (not CUV wording).
- 23-S2, S3, S4: applied.
- 23-C1: applied (a) Chinese Creed versions omit the line, (b) 23:43, 46 cited by Reformed writers (zh 本章43节和46节), (c) Catechism 632-637 "freed the just"; each tradition cut to one clause, 1 Peter 3 pointer.
- 23-C2: applied (Bezae after v. 19).
- 23-C3: not applied (current hedge sufficient; length); Rufus point shortened instead.
- 23-C4: applied (林后12:4 / 2 Cor 12:3-4, since ESV has "paradise" in 12:3; Rev 2:7 quote dropped).
- 23-C5: applied in the simple form 「把父亲交给神」 / "leave his father with God" (avoids reusing chapter 13's Gen 18:25 frame).
- 23-C6, C7 (both places), C8: applied.
- 23-C9: covered by C1(a).
- Length: cuts 1-9 applied; also dropped the 23:25 and Acts 3:14 quotes in the Barabbas point, the 23:38 inscription sentence, Libya, "still thinking of others", the outline's save-yourself clause and spices, and shortened the Heb 10:19-20 quote. Still about 1 KB over 35 KB; further cuts would reach material the report lists as "sound, keep".
- Checks: check_cuv_quotes flags only dialogue, proverbs and Creed wording; build and pytest (37 passed) clean; books.json restored.

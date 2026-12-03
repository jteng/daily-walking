# Theology review: Luke 16 and 17 (first pass)

Reviewer: theology-reviewer (Carson/Packer-style; independent of the drafter). No chapter file edited.

## Verdicts

- **16.md:** ready after must-fix items (must-fix 1, should-fix 3, consider 7)
- **17.md:** ready after must-fix items (must-fix 3, should-fix 2, consider 5)

## Checks run

- `scripts/check_cuv_quotes.py` on both files: the only non-CUV 「」 strings are meditation dialogue and the proverb 家丑不可外扬. All Scripture in 「」 is verbatim CUV.
- `scripts/bible_lookup.py` on every quoted or cited verse (Luke 1:53; 3:19-20; 4:27; 5:13; 6:24; 7:22, 29, 50; 8:48; 9:22, 24; 10:29; 11:20; 12:33, 37, 42; 13:22; 14:14; 15:1, 13; 16:1-31; 17:1-37; 18:6, 9, 42; 22:27; 23:35, 43; 24:44-45; Gen 4:24; 19:26; Lev 13:45-46; 14:2; 19:17; Deut 15:11; 2 Kgs 5:14-15; Matt 6:24; 11:12; 18:6, 22; 19:9; 23:26; 24:39-40; John 12:10; 13:23; 14:3; Acts 17:32; Rom 10:17; 1 Cor 7:15; 2 Cor 5:8; Phil 1:23; Heb 9:27; Rev 20:13-14). ESV quotations match the ESV XML (including "seventy times seven" in Matt 18:22, as the XML has it). All references point where claimed.
- 17:36: the CUV XML has an empty v. 36 and the ESV XML has "***". The claim "neither the CUV nor the ESV includes it" is correct.
- Cross-references exist: `revelation/14.md` uses 「有条件不朽论（又称灭绝论）」 / "Conditional immortality (annihilationism)" (16 matches it); `1thessalonians/04.md` (rapture views) and `revelation/00.md` exist.

## Attribution checks (as the coordinator asked)

**16:1-13.** The drafter's attributions are right and the brief (section 3, "16") is wrong. Fix the brief, not the chapter:
- *Derrett* (NTS 1961; *Law in the New Testament*, 1970): the **hidden-interest / usury** reading. The draft is correct.
- *Fitzmyer* (Theological Studies 1964; Anchor Bible): the manager struck off **his own commission**. The draft is correct.
- *Bailey* (*Poet and Peasant*, 1976): the manager stays dishonest, the reductions are unauthorized, and he **gambles on the master's generosity and honor** in the village. The draft is correct.
- *Snodgrass* (*Stories with Intent*, 2008): rejects the commission and interest reconstructions as unsupported, and reads the reductions as further dishonesty praised only for shrewdness. The draft is correct.
- *Marshall* (NIGTC) and *Bock* (BECNT): both set out the reconstruction views with real sympathy and do not plainly stand with "fraud only". Do **not** add them to the fraud reading as the brief has it. Leaving them out, as the draft does, is the safe course.
- *Jeremias* (*The Parables of Jesus*): takes ὁ κύριος in 16:8a as Jesus, so the parable ends at 16:7, and compares 18:6. The draft is correct.

**17:34-35.** Walvoord (*Matthew: Thy Kingdom Come*, 1974, on Matt 24:40-41) reads those "taken" as **taken in judgment**, as in the flood, and those left as entering the kingdom. He explicitly says the passage is not the rapture, which he places before the tribulation. The brief's "rapture readings (Walvoord)" is wrong, and so is the draft's "Many dispensational readers... read this as the rapture" (see 17 must-fix 1). The rapture reading is mainly popular teaching, not the view of dispensational scholars.

**Other items.**
- *Tertullian, On the Soul:* ch. 7 uses the rich man and Lazarus to argue that the soul is corporeal (finger, tongue, capacity to suffer), and the later chapters (55-58) argue that souls are held in Hades before the resurrection. He treats its details as describing the real condition of souls. I could not confirm that he explicitly calls it a non-parable "actual account". Hedge (16 must-fix 1).
- *Origen* reads 17:21 inwardly in *On Prayer* 25.1. Correct; cite it if you like.
- *C. H. Roberts*, "The Kingdom of Heaven (Lk. XVII.21)", *HTR* 41 (1948): argued from the papyri for "within your reach / in your power". Correct. The ::zh form 科林·罗伯茨 is fine (Colin = 科林); add 「蒲草纸学者」 if you like.
- *Calvin, Psychopannychia:* preface written in 1534 (Orléans), first printed in 1542 (Strasbourg), revised 1545. "Published 1542" is correct; "written 1534, published 1542" is more precise (consider).
- *Mishnah Gittin 9.10:* correct. It is the House of Hillel ("even if she spoiled his dish"); Akiba goes further.
- *ἀλλογενής* (17:18, its only NT use): the same word as on the temple-barrier warning inscription (μηθένα ἀλλογενῆ εἰσπορεύεσθαι…). Correct.
- *ἐκμυκτηρίζω* in 16:14 and 23:35 (its only two NT uses) and *διασκορπίζω* in 16:1 and 15:13: both correct.
- *WCF 32.1* is cited correctly. *WCF 24.5-6* and *CCC 2382-2386* point to the right places.
- 17:21 does not call the CUV wrong. 16:19-31 does not map hell from the parable's scenery, and it separates Hades from the lake of fire (Rev 20:13-14). Both are handled well.

---

## 16.md

### Must-fix

**M16-1. Tertullian placed under "actual account" without hedging**
- *Location:* 深读 16:19-31, point 3, second bullet / Going Deeper 16:19-31, point 3.
- *Text:* 「古代的特土良在《论灵魂》中用这段经文论证灵魂死后有知觉」 / "in the ancient church Tertullian, in *On the Soul*, used this passage to argue that souls are conscious after death".
- *Problem:* Tertullian's use is real, but its point is the soul's corporeality and its state in Hades. Putting him under "actual account" claims more than can be verified.
- *Fix (zh):* 「古代的特土良在《论灵魂》（第7章）中用这段经文论证灵魂有形体、死后在阴间有知觉，把其中的细节当作灵魂真实的境况；今天一些时代论和通俗的作者也把它当作一件实事。」
- *Fix (en):* "in the ancient church Tertullian (*On the Soul* 7) used this passage to argue that the soul has bodily form and is conscious in Hades after death, treating its details as the real condition of souls; some dispensational and popular writers today treat it as an actual event."

### Should-fix

**S16-1. One reading of the manager declared the plainest**
- *Location:* 深读 16:1-9, paragraph after the four readings.
- *Text:* 「前三种读法都要补上经文没有说的背景，第四种最贴近字面。」 / "The first three readings must supply background the text does not state; the fourth is closest to the plain words."
- *Problem:* This settles a disputed point. The fraud bullet rests on the label "dishonest manager" (16:8), but Derrett and Fitzmyer answer that the label refers to the earlier wasting (16:1), so the label does not decide the case.
- *Fix (zh):* 「前三种读法都要补上经文没有说的背景；第四种需要补的最少，可是持前两种看法的人回答说，「不义」可能是指他先前浪费主人的财物（16:1）。」
- *Fix (en):* "The first three readings supply background the text does not state; the fourth needs the least, though holders of the first two reply that 'dishonest' may refer to his earlier wasting of the goods (16:1)."
- Also soften the fraud bullet's 「经文自己称他为「不义的管家」」 / "the text calls him..." so it is a point supporters make, not proof. Add 「他们指出」 / "they point out that".

**S16-2. 16:18 offered as a plain case of the Law not failing**
- *Location:* 深读 16:14-18, point 3.
- *Text:* 「这正是律法「一点一画」不落空的例子。」 / "This is an example of the Law not losing one dot."
- *Problem:* Moses allowed divorce (Deut 24:1-4). Jesus' saying goes back to the Creator's intent (Gen 2:24; Matt 19:4-8) rather than repeating a statute. Calling it a straightforward example is too flat and leaves the obvious objection unanswered.
- *Fix (zh):* 「许多释经者认为，这是一个例子：律法的心意不但没有落空，反而被耶稣带回到起初造人的心意（创2:24；太19:4-8）。」
- *Fix (en):* "Many take it as an example: the Law's intent does not fail, and Jesus takes it back to the Creator's purpose from the beginning (Gen 2:24; Matt 19:4–8)."

**S16-3. Length (36.2 KB against a ~35 KB target): recommended cuts**
Cut about 1.5-2 KB, in both languages:
1. 16:18 paragraph: merge the Catholic and Westminster sentences into one clause: 「天主教认为有效的婚姻不能解除；改革宗信条承认淫乱和恶意离弃可以是离婚的理由（《威斯敏斯德信条》24.5-6）。」 / "Catholic teaching holds that a valid marriage cannot be dissolved; Reformed confessions allow adultery and willful desertion as grounds (WCF 24.5–6)." The CCC citation can go.
2. 16:19-31 point 3, final sentence (Hades and Rev 20:13-14): keep it, but move it to the top of point 4 and drop 「还要注意」 / "Note too", which removes the overlap.
3. Meditation, paragraph 2: drop the healing-crusade sentences (「这次回来以前……「那都是托儿。」」 / "Before this trip home… all plants.'"). The father's challenge carries the scene without them.
4. Meditation, paragraph 6 (「如果这十二年……」): cut 「他不必等神迹来替他开口，也不必把父亲得救的重担扛在自己肩上。」 because the prayer says the same thing.

### Consider

- **C16-1.** 「这正应验了马利亚的歌（1:53）」 / "This fulfills Mary's song". 1:53 is a hymn about God's way, not a prediction of this parable. Use 「这正呼应马利亚的歌」 / "This echoes Mary's song".
- **C16-2.** 「拉撒路的名字和亚伯拉罕的怀里，表示他是倚靠神的人」 / "show that he trusted in God". This overreads the name. Use 「暗示」 / "suggest".
- **C16-3.** Point 3, "Both agree…": also say what is taught positively, so that "not mapping the scenery" is not heard as doubting real judgment. Add 「……不能再改变（16:26），那里有真实的安慰和真实的痛苦（16:25）」 / "…cannot be changed (16:26), with real comfort and real anguish (16:25)".
- **C16-4.** 16:16 passive reading: name a representative if you can confirm one (Fitzmyer translates "everyone is pressed to enter it"). Otherwise leave 「也有学者」.
- **C16-5.** 「同一个「嗤笑」」: the ::en quotes "ridiculed" (ESV 16:14) and then says "the same verb, 'scoffed'". Add "(the Greek verb translated 'ridiculed' here and 'scoffed' at 23:35)" so English readers are not confused.
- **C16-6.** 「这个词在12:42形容」 / "The same word describes": 16:8 has the adverb φρονίμως and 12:42 the adjective φρόνιμος. Say 「同一个字根」 / "the same word family".
- **C16-7.** Calvin: 「（*Psychopannychia*，1534年写成，1542年出版）」 / "(*Psychopannychia*, written 1534, published 1542)". Mishnah: 「希列学派有的连饭做坏了也算理由」 / "the school of Hillel allowed it even if she spoiled a dish". Optional precision.

---

## 17.md

### Must-fix

**M17-1. The rapture reading attributed to "many dispensational readers"; options not named fairly**
- *Location:* 深读 17:20-37, point 4, both bullets / Going Deeper 17:20-37, point 4.
- *Text:* 「许多时代论的读者，以及华人教会常见的讲法，把这里读作信徒被提」 / "Many dispensational readers, and much common teaching in Chinese churches, read this as the rapture of believers".
- *Problem:* Leading dispensational scholars read "taken" here as **judgment**. Walvoord (*Matthew: Thy Kingdom Come*, on Matt 24:40-41) says so explicitly, because he places the rapture before the tribulation and this passage at the second coming. The rapture reading is mainly popular teaching. The bullets also leave out a third, common view: "taken" means gathered to salvation at Christ's coming, as in Matt 24:31, without a separate rapture.
- *Fix (zh), replace the two bullets with three:*
  - 「**被取去受审判：** 上下文的比方是洪水「把他们全都冲去」（太24:39）、火「把他们全都灭了」（本章29节）；门徒问「在哪里」，耶稣回答「尸首在哪里，鹰也必聚在那里」（17:37）。持这种看法的人认为，被取去的是受审判的人，被撇下的是蒙保守的人。时代论的学者约翰·华尔伏（他的马太福音注释）也这样读，他认为这里讲的是主降临，不是被提。」
  - 「**被取去得拯救：** 「取去」原文这个词通常是带到自己身边的意思，耶稣说「接你们到我那里去」（约14:3）用的也是这个词；在马太福音的平行经文里，人子要差遣使者「将他的选民……都招聚了来」（太24:31）。所以也有释经者认为，被取去的是蒙招聚的人，被撇下的是留下受审判的人。（马太福音24:39的「冲去」是另一个词。）」
  - 「**被提：** 华人教会常见的通俗讲法把这里读作信徒被提（参帖前4:16-17）。」
- *Fix (en):*
  - "**Taken in judgment:** the comparisons in context are the flood that 'swept them all away' (Matt 24:39) and the fire that 'destroyed them all' (Luke 17:29); asked 'Where?', Jesus answers, 'Where the corpse is, there the vultures will gather' (17:37). On this view those taken are judged and those left are preserved. The dispensational scholar John Walvoord (in his Matthew commentary) reads it this way, since he takes the passage to be about Christ's coming, not the rapture."
  - "**Taken to salvation:** the verb usually means to take someone to oneself; it is the word in 'I will… take you to myself' (John 14:3), and in Matthew's parallel the Son of Man sends his angels to 'gather his elect' (Matt 24:31). So other interpreters take those taken as gathered to Christ and those left as left for judgment. ('Swept away' in Matt 24:39 is a different verb.)"
  - "**Rapture:** much popular teaching, including in Chinese churches, reads this as the rapture of believers (see 1 Thess 4:16–17)."
- Keep the following paragraph ("Both readings agree…"), changing it to 「几种读法都同意」 / "All these readings agree". Use 约翰·华尔伏 as in Revelation 00 and the brief table (1 Thessalonians 04 has 约翰·沃尔沃德; flag that to the Chinese reviewer for book-wide consistency).

**M17-2. "The nine did nothing wrong" contradicts Jesus' rebuke**
- *Location:* 深读 17:11-19, point 3.
- *Text:* 「那九个人没有做错什么，他们照吩咐去见祭司了」 / "The nine did nothing wrong; they went to the priests as told."
- *Problem:* Jesus' question (17:17-18, "Was no one found to return and give praise to God…?") charges the nine with failing to give God glory. The point is that obeying the instruction was not the whole of what was owed.
- *Fix (zh):* 「那九个人照吩咐去见祭司了，这本身没有错；可是耶稣的问话说明，他们缺了一件事：没有回来归荣耀与神。他们去的是制度，没有回到那个人面前。」
- *Fix (en):* "The nine went to the priests as told, and that was not wrong in itself; yet Jesus' question shows that something was missing: they did not return to give glory to God. They went to the system, not back to the person."
- The meditation (「没有一个是悖逆的」 / "not one was disobedient") is fine as it stands.

**M17-3. Temple barrier attributed to "the Law"**
- *Location:* 默想 / Meditation, last paragraph.
- *Text:* 「他按律法不能进圣殿的内院」 / "Under the Law he could not enter the temple's inner courts".
- *Problem:* The barrier and its inscription were a Second Temple regulation, not a Mosaic statute. "The Law" here is inaccurate, and it also blurs the Law's own welcome to the sojourner.
- *Fix (zh):* 「按当时圣殿的规定，他不能进圣殿的内院」
- *Fix (en):* "By the temple's rules of the day he could not enter its inner courts"

### Should-fix

**S17-1. 17:36 manuscript description**
- *Location:* 深读 17:20-37, paragraph after point 4.
- *Text:* 「只见于一些较晚的抄本」 / "appears only in some later manuscripts".
- *Problem:* The verse is in Codex Bezae (D, 5th c.) and some Old Latin and Syriac witnesses. "Later" does not describe it accurately. Its absence from the earliest and most manuscripts is the real point (Metzger: probably assimilated from Matt 24:40).
- *Fix (zh):* 「最早的和大多数抄本（包括P75、西奈抄本、梵蒂冈抄本）都没有这一节，只有伯撒抄本和一些古译本有，可能是从马太福音24:40抄过来的；和合本和英文标准版的正文都没有这一节。」
- *Fix (en):* "Verse 36 … is absent from the earliest and most manuscripts (including P75, Sinaiticus and Vaticanus) and found in Codex Bezae and some early versions; it was probably copied from Matthew 24:40. Neither the Chinese Union Version nor the ESV includes it in the text."

**S17-2. Noah/Lot analogy cuts both ways (judgment reading)**
- *Location:* the same bullet, 「像挪亚和罗得一样」 / "like Noah and Lot".
- *Problem:* Lot was taken *out* (17:29, "went out from Sodom"). Supporters of the salvation reading use the same analogy. The M17-1 replacement already drops the clause; if M17-1 is applied some other way, still drop 「像挪亚和罗得一样」 / "like Noah and Lot" or note that the analogy is used on both sides.

### Consider

- **C17-1.** Origen: add the source, 「俄利根（《论祷告》25.1）等古代教父」 / "Origen (*On Prayer* 25.1) and other early fathers".
- **C17-2.** 「我们不能向神邀功，神却甘心服事我们」 / "yet God freely serves us". Make it Christological so God is not heard as being at our disposal: 「主耶稣却甘心来服事我们（22:27）」 / "yet the Lord Jesus freely came to serve us (22:27)".
- **C17-3.** 「这十个人都有信心，也都顺服了」 / "All ten believed": with 17:19 singling out one man's faith, say 「这十个人都信了他的话，动身去了」 / "All ten trusted his word enough to set out", so that "your faith has made you well" keeps its weight.
- **C17-4.** Parity: 「耶稣用了全本福音书里最重的一个画面」 reads as "the heaviest image", while the ::en says "one of the heaviest". Use 「最重的画面之一」.
- **C17-5.** 「路加第三次提醒我们」 / "for the third time": true of the main journey notices (9:51; 13:22; 17:11), but Jerusalem also comes up at 9:53 and 13:33. Use 「再一次」 / "again", or add "in the main travel notices". Optional.

---

## Sound and to keep

- 16: the four readings of the manager with correct names, and the plain statement that the master praises shrewdness, not dishonesty. 16:9 "heaven cannot be bought" with 12:33. Mammon as a rival master. The 16:16 options. The safeguarding line on divorce and violence. The rich man's sin set out without saying wealth damns or poverty saves. The intermediate-state options, stated symmetrically, with WCF 32.1 and the same conditionalist label as Revelation 14. No hell mapped from the parable's scenery. Hades distinguished from the lake of fire. 16:31 read toward the resurrection and 24:44-45. A meditation grounded in the Word, with the cross named.
- 17: the forgiveness and safeguarding section (repentance, no limit, no cover-up, offender's access). Faith's power in its object. ἀχρεῖοι rightly glossed and set against 12:37 and 22:27. The ἀλλογενής and temple-inscription point. The 17:21 options, which honor the CUV without calling it wrong and give the Pharisee-audience argument. Inaugurated eschatology (kingdom present in Jesus, the day still ahead, the cross first). The meditation separates thanksgiving from repaying a favor and ends at the feet of the Christ who suffered for our uncleanness.

## Note for the coordinator

Correct `luke_brief.md` section 3 ("16" and "17") so later reviewers are not misled. Derrett holds the interest reading, Fitzmyer the commission reading, Bailey the generosity gamble; Marshall and Bock should not be listed under fraud. Walvoord reads "taken" in Matt 24:40-41 as judgment, not rapture.

## Applied (reviser)

**16.md** (36.2 → 35.6 KB)
- M16-1 applied as given (Tertullian, *On the Soul* 7, corporeality and Hades), zh and en.
- S16-1 applied: "fourth needs the least" + Derrett/Fitzmyer reply on 16:1; fraud bullet now 「他们指出」 / "They point out that".
- S16-2 applied as given (Gen 2:24; Matt 19:4-8), zh and en.
- S16-3 cuts 1-4 applied (CCC dropped, WCF 24.5-6 short form; Hades/Rev 20:13-14 moved to head of point 4 without 「还要注意」; healing-crusade sentences and the "need not wait for a miracle" sentence cut).
- Extra cuts to reach ~35 KB: 3:19-20 Herod sentence, "24:44 fulfilled" sentence in 16:16 (24:44 stays in point 5), dogs sentence, John 12:10 sentence in meditation, shorter "this chapter discusses" line.
- C16-1 applied (呼应 / "echoes"). C16-2 applied (暗示 / "suggest"). C16-3 applied (16:25 real comfort and anguish). C16-5 applied (en: "ridiculed" here, "scoffed" at 23:35). C16-6 applied (同一个字根 / "word family"). C16-7 applied (Calvin written 1534, published 1542; school of Hillel in both languages).
- C16-4 not applied: could not verify Fitzmyer's translation with the tools at hand; kept 「也有学者」.

**17.md** (35.3 → 35.8 KB)
- M17-1 applied: three bullets (judgment with Walvoord as 约翰·华尔伏; salvation with John 14:3, Matt 24:31, different verb in Matt 24:39; popular rapture), 「几种读法都同意」 / "All these readings agree". Walvoord sentence lightly smoothed in zh (no parenthesis). Name-form clash with 1thessalonians/04 (约翰·沃尔沃德) left for the Chinese reviewer.
- M17-2 applied as given. M17-3 applied as given.
- S17-1 applied (P75, Sinaiticus, Vaticanus; Bezae; Metzger's assimilation). S17-2 covered by M17-1 ("like Noah and Lot" dropped).
- Cuts to offset additions: double blank line, shorter "this chapter discusses" line, mustard-tree and mustard-seed restatement sentences, helpers sentence in meditation shortened, "He was a foreigner…" sentence (made in deep reading) cut.
- C17-1 applied (*On Prayer* 25.1). C17-2 applied (主耶稣却甘心来服事我们 / "the Lord Jesus freely came to serve us"; 22:27 not repeated since cited in the previous sentence). C17-3 applied. C17-4 applied (最重的画面之一). C17-5 applied (再一次 / "again").

Checks: check_cuv_quotes on both files flags only meditation dialogue and 家丑不可外扬; build ok; pytest 37 passed; plans/books.json restored.

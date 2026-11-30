# Theology review: Luke 14 and 15 (theology-reviewer, pass 1)

Files: `plans/books/luke/14.md` (36,198 bytes), `plans/books/luke/15.md` (35,851 bytes).
Checks run: `scripts/check_cuv_quotes.py` on both files (only the meditation dialogue lines are flagged, which is correct); an ESV substring check on every double-quoted ::en string (all Scripture quotations match; the only unmatched strings are dialogue, the English gloss of the CUV at 14:26, and "eat with them" at 15:1, which is a fair adaptation of "eats with them"); `scripts/bible_lookup.py` on every cited reference (about 110 verses, including Prov 25:6-7, Lev 21:17-18, Isa 25:6, Phil 2:6-7, 2 Sam 9:13, Matt 22:9-10, Gen 29:30-31, Matt 10:37, 1 Tim 5:8, Luke 9:23, 54-55, 7:22, 2:7, 22:19, 13:15, 29, 33, John 9:3, Ezek 34:16, Matt 20:2, Luke 24:46-47, Zeph 3:17, Heb 12:2). All references point where they claim.

## Verdicts

- **14.md: ready after must-fix items** (2 must-fix, 3 should-fix, 7 consider)
- **15.md: ready after must-fix items** (2 must-fix, 2 should-fix, 5 consider)

## Verification of the points you asked about

- **14:5 "son" / "donkey".** Accurate. "Son" (huios): P45, P75, Vaticanus, also Alexandrinus, W and the majority of later (Byzantine) manuscripts. "Donkey" (onos): Sinaiticus, L, Psi, f1, 33, most Latin witnesses; Bezae (D) reads "sheep" (cf. Matt 12:11). The KJV follows the Textus Receptus ("an ass"). Metzger's *Textual Commentary* records the UBS committee's judgment that the oddness of "son" led copyists to change it to "donkey" (cf. 13:15) or "sheep" (cf. Matt 12:11). Strictly, this is the committee's view that Metzger reports; see 14-C1.
- **Augustine, Letters 93 and 185.** Accurate. Ep. 93 to Vincentius (Rogatist bishop of Cartenna), usually dated 407/408, cites *compelle intrare* and says that his first opinion was that no one should be coerced (93.5.17). Ep. 185 to Boniface (*De correctione Donatistarum*), c. 417, uses the verse again (185.6.24). The draft does not reject Augustine's own use clearly enough; see 14-M2. Augustine opposed the death penalty for Donatists; adding this is optional.
- **Bock, two occasions.** To my knowledge, Bock (BECNT, *Luke 9:51-24:53*, 1996, on 14:15-24) takes Luke 14 and Matt 22 as distinct parables from different settings. Keep "Darrell Bock and others". Have the drafter confirm the page before publishing. Fitzmyer (AB 28A) treats them as one parable, variously redacted. "Many two-source scholars" is a fair label.
- **Ambrose.** Accurate. *Expositio Evangelii secundum Lucam* 7.208 asks who the father, shepherd and woman are, and answers God the Father, Christ, the church. But the draft labels this a Trinitarian assignment; see 15-M1.
- **Bailey.** All four claims are fairly attributed. (1) The excuses as insults: *Through Peasant Eyes* (1980). (2) The outsider's polite refusal and being taken by the arm ("compel"): same work. (3) The request read as wishing the father dead: *Poet and Peasant* (1976), from years of asking villagers. (4) Repentance as accepting being found: *Finding the Lost* (1992). The draft hedges (2) less than the others; see 14-S3.
- **Sirach 33.** Accurate in substance. The verses are 33:19-23 (NRSV; 33:20-24 in some English editions; Rahlfs places them at 30:28-32). Protestant readers should be told the book is apocryphal; see 15-S2.
- **Harnack.** Accurate. *Das Wesen des Christentums* (lectures 1899-1900, published 1900). The Saunders translation reads: "The Gospel, as Jesus proclaimed it, has to do with the Father only and not with the Son." The draft's wording matches.
- **Keller, *The Prodigal God* (2008).** Fairly summarized: the younger son's restoration comes out of the elder brother's remaining share; a true elder brother would have gone after him at his own cost; Jesus is our true elder brother. But the 要点 line built on it is ambiguous; see 15-M2.
- **15:21 variant.** The claim is accurate but incomplete. The longer reading ("treat me as one of your hired servants") has very strong support: Sinaiticus, Vaticanus, Bezae, 33, 700. The shorter text has P75, A, L, W, Theta, Psi, f1, f13 and the Byzantine majority. Metzger records that the committee preferred the shorter text despite the strength of the support for the longer one, judging the addition an assimilation to 15:19. Readers should not be told that only "some manuscripts" have it; see 15-S1.
- **1QSa.** Accurate. The Rule of the Congregation, 1QSa 2:3-9, bars from the eschatological assembly anyone "smitten in his flesh, crippled in feet or hands, lame, blind, deaf, dumb", and 1QM 7:4-5 makes a similar exclusion from the war camp. Naming the text is optional (14-C3).
- **14:26, CUV 「爱我胜过」.** Verified: the CUV reads 「若不爱我胜过爱自己的父母……」, the ESV has "hate", and Gen 29:31 reads 「失宠」 in the CUV and "hated" in the ESV. The draft is sound.
- **Theology of disability (14 meditation).** John 9:3 is used rightly: disability is not a punishment for sin. The draft does not overreach into promises of healing, and it does not treat Lele as a problem to be managed. Two cautions: the hisser is equated with the excuse-makers (14-S1), and the care line should not seem to echo the "send him away" remark it condemns (14-C6).

---

## Luke 14

### Must-fix

**14-M1. "The third Sabbath healing Luke records" is wrong.**
Location: 本章脉络, first bullet. zh: 「这是路加记下的第三次安息日医治（参6:6-11；13:10-17）。」 en: "the third Sabbath healing Luke records (see 6:6–11; 13:10–17)."
Problem: Luke records an exorcism in the Capernaum synagogue (4:31-37) and the healing of Simon's mother-in-law (4:38-39), both on the Sabbath (4:31). 14:1-6 is therefore the last of five Sabbath healings, and the third that provokes a dispute.
Fix:
- zh: `这是路加记下的最后一次安息日医治（参4:31-39；6:6-11；13:10-17），也是第三次因此引起争论。`
- en: `the last of the Sabbath healings Luke records (see 4:31–39; 6:6–11; 13:10–17), and the third to provoke a dispute.`

**14-M2. "Compel": Augustine's own use of state coercion is not plainly rejected.**
Location: 深读 14:15-24, point 5. zh: 「后人又用这个解释为强迫归信和迫害异端开脱。我们应当清楚地说：这是误用。」 en: "Later generations used the reading to excuse forced conversion and the persecution of heretics. We should say plainly: this is a misuse."
Problem: "This" reads most naturally as the later uses only, so Augustine's own appeal to the magistrate is left uncriticized. The brief requires a plain rejection of coercion, and it should rest on the gospel's own manner of appeal.
Fix (replace the two sentences):
- zh: `后人又用这个解释为强迫归信和迫害异端开脱。我们应当清楚地说：无论是奥古斯丁借官府的力量，还是后人的强迫归信，都是误用了这节经文。信心不能用刀剑逼出来；使徒传福音的样式是：「我们替基督求你们与神和好」（林后5:20）。`
- en: `Later generations used the reading to excuse forced conversion and the persecution of heretics. We should say plainly: both Augustine's appeal to the magistrate and the forced conversions that followed misuse this verse. Faith cannot be produced by the sword; the apostle's way is "We implore you on behalf of Christ, be reconciled to God" (2 Cor 5:20).`

### Should-fix

**14-S1. The hisser is equated with the guests who refused the feast (14:24).**
Location: 默想, paragraph 5. zh: 「如果我就是那个回头「嘘」的人……我其实就是那些推辞的客人」 en: "then I am one of the guests who made excuses"
Problem: In the parable the excuse-makers refuse the banquet altogether and are told "none of those men… shall taste my banquet" (14:24). Putting a believer who frowned at a noisy child in that group overreads the parable and implies loss of salvation. The closer parallels in this chapter are the guests guarding the best seats (14:7) and the host who invites only those who fit (14:12).
Fix:
- zh: `如果我就是那个回头「嘘」的人，或是心里也觉得「去副堂比较好」的人，我就像14:7那些拣择首位的客人，又像只请「合适」的人的主人（14:12）：我的安静和专心，在我心里比筵席上的人更要紧。`
- en: `If I am the one who turned around and hissed, or the one who quietly thought "the side room would be better," then I am like the guests of 14:7 who chose the best places, or the host who invites only those who fit (14:12): my quiet and my concentration matter more to me than the people at the feast.`

**14-S2. The meditation ending repeats 04 and conflicts with 02's reading of 2:7.**
Location: 默想, last paragraph, from 「可是这空座不是平白留下的」 / "But the room was not left there for nothing" to the end.
Problem: (a) The ending ("the Lord who gave his body for us", 22:19) repeats 04's closing prayer, which ends 「后来却为我舍了自己的身体」. (b) It uses 2:7 「客店里没有地方」 as an image of rejection, but 02 (深读 2:1-7, point 4) adopts Bailey's guest-room reading: no hostile innkeeper, and a family who took them in. The same book should not imply both readings. The brief assigns 14:22 「还有空座」 as the ending. Heb 13:12 appears in 2 Peter 02 and Revelation 14 only as a passing reference, not as a meditation ending, so it is free to use here.
Fix (replace from 「可是这空座……」 to the end):
- zh: `这空座也不是平白留下的。讲这个比喻的主，自己被人带到城外，「在城门外受苦」（来13:12）；他被推到一切席位之外，好让主人的屋子里坐得下贫穷的、残废的、瞎眼的、瘸腿的，也坐得下回过头「嘘」的人和八个月推说没空的人。「还有空座」：那空座，是被赶到城门外的主，替乐乐留着的。`
- en: `Nor was that room left there for nothing. The Lord who told this parable was himself led out of the city and "suffered outside the gate" (Heb 13:12); he was put outside every table so that the master's house would have room for the poor, the crippled, the blind and the lame, and for the one who turned and hissed and the one who for eight months has said she is busy. "Still there is room": the Lord who was put outside the gate is keeping it for Lele.`
(Check the ESV wording "suffered outside the gate" against Heb 13:12, which reads "So Jesus also suffered outside the gate". The fix also cuts about 250 bytes.)

**14-S3. Bailey on "compel" is stated as fact, and the biblical background is missing.**
Location: 深读 14:15-24, point 5. zh: 「贝利指出，在中东的待客习俗里……仆人必须拉着他的手，把他领进来。」 en: "Bailey points out that in Middle Eastern hospitality…"
Problem: This is the same modern-village argument that point 2 rightly hedges. Biblical background should carry the weight: Scripture itself shows hospitable "pressing" (Gen 19:3; Luke 24:29, where the Emmaus pair 「强留他」 / "urged him strongly").
Fix:
- zh: `贝利认为，在中东的待客习俗里，从城外被请来的陌生人会出于礼貌一再推辞，仆人得拉着他的手领进来。圣经本身也有这样恳切的「强留」：罗得「切切地请」两位天使（创19:3），以马忤斯的两个门徒「强留」耶稣（路24:29）。`
- en: `Bailey suggests that in Middle Eastern hospitality a stranger invited from outside the town would politely refuse again and again, so the servant had to take him by the hand and lead him in. Scripture itself shows this kind of urging: Lot "pressed them strongly" (Gen 19:3), and the Emmaus disciples "urged him strongly" to stay (Luke 24:29).`

### Consider

**14-C1. 14:5 witnesses and Metzger.** Add Alexandrinus and the majority text to "son", and attribute the judgment to the committee.
- zh: replace 「「儿子」有较早的蒲草纸抄本（P45、P75）和梵蒂冈抄本等支持」 with `「儿子」有较早的蒲草纸抄本（P45、P75）、梵蒂冈抄本、亚历山大抄本和多数后期抄本支持`; replace 「布鲁斯·麦慈格的经文注释认为」 with `布鲁斯·麦慈格的经文注释记录，编委会认为`.
- en: replace `"Son" is supported by early papyri (P45, P75), Codex Vaticanus and others` with `"Son" is supported by early papyri (P45, P75), Codex Vaticanus, Codex Alexandrinus and most later manuscripts`; replace `Bruce Metzger's textual commentary judges` with `Bruce Metzger's textual commentary records the committee's judgment that`, and adjust the rest of that sentence to fit.

**14-C2. 「这次是耶稣先开口」 / "This time Jesus speaks first."** Jesus also asked first in 6:9.
- zh: `这里和6:9一样，是耶稣先开口（14:3）。`
- en: `Here, as in 6:9, Jesus speaks first (14:3).`

**14-C3. Name the Qumran text.**
- zh: `死海古卷中的《会众规章》（1QSa 2:3-9）就说……`
- en: `The Rule of the Congregation among the Dead Sea Scrolls (1QSa 2:3–9) bars…`

**14-C4. Matthew 22.** The two-occasion view has a textual ground worth one clause: Luke sets the parable at a Pharisee's table on the journey, Matthew in the temple in the last week.
- zh: 「另一种看法认为……（达雷尔·博克等）」后加 `：两段的场合也不同，路加在路上一个法利赛人的饭桌旁，马太在最后一周的圣殿里。`
- en: after "(Darrell Bock and others)" add `; the settings also differ, Luke's at a Pharisee's table on the journey, Matthew's in the temple in the last week.`

**14-C5. 「教会的聚会是主的筵席」 / "The church's gathering is the Lord's feast."** As a flat identity this collapses the eschatological banquet (14:15) into the Sunday service.
- zh: `教会的聚会是主筵席的预尝，不是我们的礼堂；`
- en: `The church's gathering is a foretaste of the Lord's feast, not our auditorium;`

**14-C6. Care line.** "A professional therapy center" sits close to the condemned "send him to an institution". Make the difference explicit, and include the mother's own weariness.
- zh: `家长互助小组、专业的康复训练（这是帮助他，不是把他送走）……；如果她自己长期身心耗竭，也需要找人谈，必要时看医生。`
- en: `a parents' support group, professional therapy (to help him, not to send him away)…; and if she herself is worn out in body and mind, she too needs someone to talk to, and a doctor if need be.`

**14-C7. 14:27, the atoning cross.** Make the substitution explicit.
- zh: `他先背了那个为我们赎罪的十字架。`
- en: `he carries first the cross that atones for us.`

**14-C8. Length (target about 35 KB).** 14-S2 saves about 250 bytes. Further cuts:
- (a) Fold 深读 14:15-24 point 6 into the 要点 line ("…none of those first invited would taste it"), and delete point 6 in both languages (about 350 B).
- (b) Delete 「这一桌饭从一开始就不是单纯的款待。」 / "This meal was never simple hospitality." (about 90 B).
- (c) In the meditation, delete 「他到哪里，第一件事都是数椅子。」 / "Wherever he goes… count the chairs." The Sunday chair-counting already carries the image (about 180 B).
- (d) Shorten 深读 14:25-35 point 5 to one sentence on the salt.
With 14-M2 and 14-S3 adding about 400 B, these cuts reach about 35.2 KB.

---

## Luke 15

### Must-fix

**15-M1. Ambrose is described as assigning the three stories "to the three persons of the Trinity", but his third figure is the church.**
Location: 深读 15:8-10, point 3. zh: 「古代有些解经家把三个故事分别配给三一神：安波罗修……把妇人看作教会」 en: "Some ancient interpreters assigned the three stories to the three persons of the Trinity: Ambrose… the woman as the church"
Problem: The sentence contradicts itself, and it implies the church is a person of the Godhead.
Fix:
- zh: `古代有些解经家给三个故事里的人物各配一个意思：安波罗修在他的《路加福音注释》（7.208）里，把牧人看作基督，把妇人看作教会，把父亲看作父神。但比喻本身没有这样分配。`
- en: `Some ancient interpreters gave each figure its own referent: Ambrose, in his *Exposition of Luke* (7.208), took the shepherd as Christ, the woman as the church and the father as God the Father. But the parable itself makes no such division.`

**15-M2. 要点 / The point of 深读 15:25-32: "he bought it" can be read as the Father, or as the Son buying a welcome the Father would otherwise withhold.**
Location: zh: 「父的接纳是白白的，却是他用自己的命换来的。」 en: "the Father's welcome is free, and he bought it with his own life."
Problem: In English the nearest antecedent of "he" is the Father, which suggests the Father died (patripassian). Either way, saying the Son "bought" the Father's welcome suggests a reluctant Father won over, when the Father's love is the source of the atonement (Rom 5:8). Make the agent the Son, and make the cross the Father's love shown.
Fix:
- zh: `比喻里没有十字架，可是讲比喻的人正走向十字架：父的接纳白白地给了我们，代价却由子用自己的命付上；神的爱就在此显明了（罗5:8）。`
- en: `There is no cross in the parable, but the one telling it is on his way to the cross: the Father's welcome is given to us freely, and the Son pays its cost with his own life; in this God shows his love for us (Rom 5:8).`

### Should-fix

**15-S1. 15:21: the longer reading's support is understated, and "never spoken" rests on a text-critical choice.**
Location: 深读 15:11-24, point 4. zh: 「有些抄本在15:21也加上了这一句……和合本和英文标准版都没有。」 en: "Some manuscripts add that line in 15:21 too…"
Fix:
- zh: `西奈抄本、梵蒂冈抄本和伯撒抄本在15:21也有这一句；可是P75、亚历山大抄本和多数抄本没有。布鲁斯·麦慈格的经文注释记录，编委会虽然看重前者的分量，仍认为这是抄写的人从15:19补进来的；和合本和英文标准版都没有这一句。`
- en: `Codex Sinaiticus, Codex Vaticanus and Codex Bezae include that line in 15:21 as well, but P75, Codex Alexandrinus and most manuscripts lack it. Bruce Metzger's textual commentary records that the committee, despite the weight of the first group, judged that copyists supplied it from 15:19; neither the Chinese Union Version nor the ESV has it.`
Also soften 「他没有说出口」 to `照多数学者采用的经文，他没有说出口`, and "is never spoken" to `on the text most scholars adopt, is never spoken`.

**15-S2. Sirach: give its status and the verse numbers.**
Location: 深读 15:11-24, point 1. zh: 「犹太的智慧书《便西拉智训》第三十三章就劝人」 en: "The Jewish wisdom book Sirach (chapter 33) advises"
Problem: A Protestant reader may take this for Scripture. Background is fine, but it should be labeled.
Fix:
- zh: `主前二世纪的犹太智慧书、次经《便西拉智训》（33:19-23）就劝人`
- en: `Sirach, a Jewish wisdom book of the second century BC found in the Apocrypha (33:19–23), advises`

### Consider

**15-C1. 15:10.** 「经文没有说是天使在欢喜」 / "The text does not say the angels rejoice" overstates the point; angels may share the joy.
- zh: `经文不是单说天使在欢喜，而是「在神的使者面前」有欢喜。`
- en: `The text does not simply say the angels rejoice, but that there is joy "before the angels of God."`

**15-C2. Hedge the customs stated as fact.** Two places:
- 「仆人是赤脚的，儿子才穿鞋」 / "Servants went barefoot; a son wore shoes." zh: `许多人指出，仆人多是赤脚的，儿子才穿鞋`; en: `Many note that servants commonly went barefoot, while a son wore shoes`.
- The dowry sentence: 「没有证据」 → `没有清楚的证据`; "no first-century evidence" → `no clear first-century evidence`.

**15-C3. Harnack rebuttal, second bullet.** Luke has its own atonement texts. Optionally add 22:20 「用我血所立的新约」 and 22:37 (Isa 53:12) after 24:46-47 (one clause each), so the reply does not rest on the Bailey and Keller bullets alone.

**15-C4. Keller bullet.** Optionally anchor the inheritance point in the text: 15:12 「他父亲就把产业分给他们」 / "he divided his property between them" (both sons). That shows the remainder was already the elder son's.

**15-C5. Length (target about 35 KB).** 15-S1 and 15-S2 add about 350 B.
- (a) Meditation paragraph 4 repeats the coin sentence of 深读 15:8-10 point 5 almost word for word. Delete 「那块钱什么也没有做：它不会喊，也不会自己滚回钱袋里；」 / "The coin did nothing: it could not call out or roll back into the purse by itself;" and start from 「它不是在远方走丢的……」 / "It was not lost in some far country…" (about 250 B).
- (b) Shorten 深读 15:8-10 point 2 to its last sentence (about 300 B).
- (c) Cut 「晚上她还提了一袋橘子，送给楼下帮她找过的那一家。」 / "That evening she took a bag of oranges…" and the oranges clause in paragraph 3 (about 350 B).
These reach about 35.2 KB.

---

## Sound, keep

- 14: the reading of 14:26 as Semitic preference (Gen 29:30-31; Matt 10:37; 1 Tim 5:8), with the CUV/ESV difference explained honestly; the grace-and-cost section (Bonhoeffer accurately quoted: the grace cost God the life of his Son); the Lev 21 / Qumran / 7:22 / Mephibosheth background; 14:7-11 read as more than etiquette, through Phil 2:6-7; the both-views treatment of Matthew 22; the meditation's balance (the church may make arrangements, but to bring him in), John 9:3, the mother's own sin also covered by grace.
- 15: one parable in three parts (singular 15:3); Ezek 34:16 as background; both readings of the "ninety-nine righteous"; the open ending kept open; the four-point rebuttal of Harnack; the father who comes out to both sons; Bailey hedged in most places; the meditation's postnatal-depression care line, Zeph 3:17, and the 15:10 / Heb 12:2 ending as briefed.

Verdict: 14.md ready after must-fix items; 15.md ready after must-fix items.

## Applied (reviser)

- 14-M1: applied (last of the Sabbath healings, third to provoke dispute; 4:31-39 added), zh+en.
- 14-M2: applied (Augustine's appeal to the magistrate named as misuse; 2 Cor 5:20 CUV/ESV verbatim).
- 14-S1: applied (hisser likened to 14:7 guests and 14:12 host, not the excuse-makers).
- 14-S2: applied (2:7 and 22:19 ending replaced by Heb 13:12 / "Still there is room" ending for Lele).
- 14-S3: applied (Bailey hedged as "suggests"; Gen 19:3 and Luke 24:29 added, CUV/ESV verbatim).
- 14-C1: applied (Alexandrinus and later majority added; judgment attributed to the committee).
- 14-C2: applied ("as in 6:9").
- 14-C3: applied (1QSa 2:3-9 named).
- 14-C4: applied (settings differ clause).
- 14-C5: applied ("foretaste of the Lord's feast").
- 14-C6: applied ("to help him, not to send him away"; mother's own exhaustion and doctor).
- 14-C7: applied ("atones for us").
- 14-C8: applied (a) point 6 folded into 要点, (b), (c), (d); since additions outweighed the estimate, also cut: the meditation's repeated "not to fill up seats" line, "list of 14:13" sentence, 18:14 cross-reference, condensed 14:7-14 point 2 and meditation para 4 opening, the 9:54-55 sentence (now covered by 2 Cor 5:20), and shortened the 14:31 ESV quotation. Result 36.2 KB (in line with other Luke chapters).
- 15-M1: applied (no "Trinity"; 7.208 added).
- 15-M2: applied (Son pays the cost; Rom 5:8 as the Father's love shown).
- 15-S1: applied (Sinaiticus, Vaticanus, Bezae vs P75, Alexandrinus, majority; committee; "on the text most scholars adopt").
- 15-S2: applied (apocryphal, second century BC); verse numbers written as 第三十三章（19至23节） / "chapter 33, verses 19–23" because a bare 33:19 is parsed as Luke and fails the reference test.
- 15-C1: applied.
- 15-C2: applied (shoes hedged; "no clear evidence").
- 15-C3: applied (22:20 and 22:37 added, one clause each, CUV/ESV verbatim).
- 15-C4: applied (15:12 「把产业分给他们」 / "divided his property between them" anchors the inheritance point).
- 15-C5: applied (a), (b) (point 2 retitled 在家里失落 / "Lost inside the house"), (c). Result 36.2 KB; C3/C4 additions kept rather than cutting further substance.
- Checks: check_cuv_quotes flags only meditation dialogue; build OK; tests 37 passed; plans/books.json restored.

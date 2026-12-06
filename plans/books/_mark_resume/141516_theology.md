# Mark 14-16 — Theology review (Carson/Packer-style)

Reviewer: theology-reviewer (independent of the drafter). Files: `plans/books/mark/14.md` (35.0 KB), `15.md` (34.9 KB), `16.md` (33.4 KB).

## Checks run

- `python3 scripts/check_cuv_quotes.py` on all three files: the only flags are meditation dialogue and the Creed phrase 降在阴间. Every 「」 Scripture quotation is verbatim CUV.
- English quotations were checked against the repo's ESV by script. All Scripture quotations match.
- Spot-checked with `bible_lookup.py`: 41:14:50, 14:68, 15:24, 15:27, 15:28 (— / ***, as the brief says), 15:29, 16:4, 16:6, 16:8 (ESV note), 16:18, 16:20 (ESV `]]`), 1:1, 5:42; John 19:14, 39-40; Deut 15:11; 1 Cor 15:20.
- Every reference was resolved with `verse_refs.add_book_to_body` in memory. No files were written and no build was run, so `books.json` is untouched. All references resolve correctly. 约18:28；参19:14 stays in John. 诗22:24、27, 路24:11、25 and 林前15:3-5 behave. No 本书N:N, no LXX psalm numbers, and the non-biblical references (*Inst.* 2.16.10-12, *AH* 3.10.5, CCC 1376) use periods.
- Consistency checked against 00.md (Petrine tradition, Bauckham *inclusio*, ending paragraph, 1:10/15:38 *schizō*), John 18-19 (Carson on 18:28; 19:14 options) and Luke 23 (descent clause, curtain). Names match the Luke list (达雷尔·博克, 布鲁斯·麦慈格, 汤姆·赖特).

## Items the drafter asked me to verify

| # | Item | Result |
|---|---|---|
| 1 | Carson; Jaubert Tuesday supper; 安妮·饶贝尔 | Correct. Carson (Pillar *John*, 1991, on 18:28) takes "eat the Passover" as the festival meals (*chagigah* / Unleavened Bread), consistent with John 18 in this study. Annie Jaubert, *La date de la Cène* (1957): Tuesday-evening supper on the Jubilees/Qumran solar calendar. 饶贝尔 follows the established rendering of French *Jau-* (cf. 饶勒斯 for Jaurès); acceptable. See 14-C2 for a balancing clause. |
| 2 | Abba not baby talk, James Barr | Correct: Barr, "'Abbā Isn't 'Daddy'", *JTS* 39 (1988). |
| 3 | 14:62 blasphemy, Bock | Correct: Bock, *Blasphemy and Exaltation in Judaism* (1998). The claim to share God's throne (Ps 110:1 / Dan 7:13) plus the implied judgment of the leaders. The summary is fair. |
| 4 | 14:68 「鸡就叫了」 absent from ℵ and B | Correct (also L, W, Ψ\*, 579). Present in A, C, D, Θ and Byz. NA28 brackets it. The ESV prints it with a note. |
| 5 | Bethany as the only burial anointing "in Mark's account" | Sound. John 19:40 is a binding with spices, not an anointing in Mark's sense; the qualifier is right in both the 深读 and the meditation. |
| 6 | Calvin *Inst.* 2.16.10-12; 2.16.11 "never angry with his beloved Son" | Accurate. In 2.16.11 Calvin says God was never hostile or angry toward him ("How could he be angry toward his beloved Son, with whom his heart was well pleased?"), yet Christ "bore the weight of divine severity". 2.16.10-12 is the right span. See 15-C1 for keeping both halves of Calvin's sentence. Trinity guard (the Father never stopped loving the Son; Godhead not divided; the person forsaken is the incarnate Son as sin-bearer) is exactly right. |
| 7 | 15:28 in many printed CUV editions, paraphrased not quoted | Hedged correctly. The quoted 「他被列在罪犯之中」 is verbatim CUV Luke 22:37, so it is not a quotation of the missing verse. ℵ and B lack it, as do A, C and D. Parity wording: see 15-S1. |
| 8 | 15:25 vs John 19:14, three options | Correct. Carson on John 19:14 argues for approximate reckoning. The copying confusion of the numerals Γ (3) and Ϛ (6) was suggested by Eusebius and Jerome, so "a guess already made in antiquity" is accurate. Optional manuscript note: 15-C4. |
| 9 | Colwell, hedged | Acceptable ("can be definite"). One clause would prevent the converse-of-Colwell fallacy: 15-C2. |
| 10 | Curtain inner (most) / outer (some) | Fair. The scholars are more evenly divided than "most" suggests (Gundry, for example, argues for the outer curtain): 15-C5, optional. |
| 11 | 16 ending | Attributions sound. Hooker (BNTC 1991; *Endings*, 2003): deliberate ending. Metzger, France (NIGTC 2002), Wright (*RSG* 2003) and Gundry (1993): lost or unfinished. Farmer (*The Last Twelve Verses of Mark*, 1974; "for example" is fair, since he argued to reopen the question and leaned that way), Robinson, Lunn (2014) and Burgon (1871): original. Irenaeus *AH* 3.10.5 (3.10.6) quoting 16:19: correct. Eusebius (*Ad Marinum*) and Jerome (*Ep.* 120): correct. Freer Logion in W after 16:14: correct. **Shorter ending: one factual error (16-M1).** **CUV order at 16:4: correct.** The Greek is καὶ ἀναβλέψασαι θεωροῦσιν ὅτι ἀποκεκύλισται ὁ λίθος· ἦν γὰρ μέγας σφόδρα, and the CUV puts 「那石头原来很大」 first. But the theological point drawn from the order ignores the γάρ and is stated too strongly (16-S1). |
| 12 | 16:18 caution; 16:16 | Both sound. One overstatement in the caution paragraph (16-M2). Optional baptism clause (16-C4). |

---

## 14.md

### 14-M1 (must-fix). "The shortest sentence in the book" is false

**Location:** 深读 14:32-52, point 4. 「然后是全书最短、也最痛的一句：「门徒都离开他，逃走了。」（14:50）」 / "Then comes the shortest and most painful sentence in the book".

**Problem:** 14:50 has five Greek words (καὶ ἀφέντες αὐτὸν ἔφυγον πάντες). 15:24a καὶ σταυροῦσιν αὐτόν is shorter, and 15.md itself makes that point ("in a single clause").

**Fix:**
- zh: 「然后是全书里最简短、也最痛的句子之一：「门徒都离开他，逃走了。」（14:50）」
- en: "Then comes one of the barest and most painful sentences in the book: …"

### 14-C1 (consider). "Only Mark keeps Abba"

**Location:** 深读 14:32-52, point 2. 「只有马可保留了亚兰文「阿爸」」 / "Only Mark keeps the Aramaic 'Abba'".

**Problem:** Paul has it in the next sentence, so the claim is about the Gospels only.

**Fix:**
- zh: 「四卷福音书中，只有马可保留了亚兰文「阿爸」」
- en: "Of the four Gospels, only Mark keeps the Aramaic 'Abba'"

### 14-C2 (consider). Jaubert: balance

**Location:** 深读 14:12-31, point 1, calendar bullet.

**Problem:** As written, the bullet gives Jaubert the same standing as Carson's view. Her chronology needs the trials to stretch over Tuesday night to Friday, and most scholars have not accepted it. Add a few words, and offset them with the cut below.

**Fix:**
- zh: append 「；不过这样要把审讯拉长到几天，多数学者没有接受。」
- en: append "; but this stretches the trials over several days, and most scholars have not accepted it."
- Offset: in point 3, drop 「（「多人」的几种理解，见本研读约翰一书第2章）」 / "(for the readings of 'many,' see 1 John 2 in this study)". It is already covered by 10:45 in chapter 10.

### 14-C3 (consider). Parity: Calvin in the Supper list

**Location:** 深读 14:12-31, point 3. The en has "the Reformed (for example Calvin)"; the zh has 「改革宗主张」.

**Fix:** zh 「改革宗（例如加尔文）主张」, or drop "(for example Calvin)" from the en.

---

## 15.md

No must-fix items.

### 15-S1 (should-fix). 15:28: the zh says the CUV lacks the verse

**Location:** 深读 15:21-32, point 4. 「和合本这里的经文没有第28节，英文标准版也没有。」

**Problem:** The en says correctly "the Chinese Union Version text used here". The zh reads as a claim about the CUV as such, and a reader whose printed 和合本 has 15:28 will think it wrong. It then contradicts the next clause (「不少和合本印本也有这一节」).

**Fix:**
- zh: 「本研读所用的和合本经文这里没有第28节，英文标准版也没有。」
- en: no change.

### 15-C1 (consider). Keep both halves of Calvin's sentence

**Location:** the Trinity paragraph after the 15:34 bullets. 「加尔文也说，神从来没有恼怒他所爱的儿子（《基督教要义》2.16.11）。」

**Problem:** On its own, this can read as if it contradicts the previous bullet ("bore God's judgment and wrath"). Calvin holds both together in the same section.

**Fix:**
- zh: 「加尔文也说，神从来没有恼怒他所爱的儿子；可是基督作为担罪的人，承受了神严厉审判的全部重量（《基督教要义》2.16.11）。」
- en: "Calvin himself says God was never angry with his beloved Son, yet Christ as sin-bearer bore the full weight of God's severe judgment (*Institutes* 2.16.11)."

### 15-C2 (consider). Colwell: one clause against the converse fallacy

**Location:** 深读 15:33-39, point 5.

**Fix:**
- zh: after 「没有冠词也可以是确指的」 add 「（这条规则只说明没有冠词不等于不确指，并不能证明一定确指）」
- en: after "can be definite without the article" add "(the rule shows that the missing article does not make the noun indefinite, though it cannot prove it definite)"
- Offset for 15-C1/C2: cut 深读 15:1-20 point 4's last sentence, 「马可一再重复：被审问的、被戏弄的、被钉上十字架的，都是这位王。」 / "Mark repeats it again and again: the one tried, mocked and crucified is this king." The 要点 says the same.

### 15-C3 (consider). Citing a psalm by its opening

**Location:** 15:34, second bullet. 「当时的犹太人引一篇诗的开头，常常是指整篇诗。」 / "In Jesus' day, quoting the opening of a psalm often called the whole psalm to mind."

**Problem:** The zh 「常常是指」 states as a settled custom what is a reasonable inference. Evidence for citing by the opening words is real but limited.

**Fix:**
- zh: 「引一篇诗的开头，可以叫熟悉诗篇的人想起整篇诗。」
- en: "Quoting the opening of a psalm could call the whole psalm to mind for those who knew it."

### 15-C4 (consider). Manuscript support for the copying option

**Location:** 深读 15:21-32, point 3, after 「（古代已有人这样推测）」 / "(a guess already made in antiquity)".

**Fix:**
- zh: 「（古代已有人这样推测；约翰福音19:14也有几份抄本作「第三时」）」. Drop the inner quote marks if the checker flags them.
- en: "(a guess already made in antiquity; a few manuscripts of John 19:14 read 'third')"

### 15-C5 (consider). "Most" for the inner curtain; "many" for the mock coronation

**Location:** 15:38 bullet, 「多数释经者这样看」 / "Most interpreters take this view"; 15:16-19, 「许多人指出」 / "Many point out".

**Fix:** 「许多释经者这样看」 / "Many interpreters take this view"; and 「有人指出」 / "Some point out" for the Roman-triumph parallel (T. E. Schmidt, 1995, is the main proponent). Optional. Luke 23 also says 多数人, so leave both if you prefer consistency.

---

## 16.md

### 16-M1 (must-fix). Shorter ending: only one manuscript has it alone

**Location:** 深读 16:8-20, point 1, second bullet. 「有少数抄本在16:8后面只有一两句话……有几份抄本把较短的结尾和16:9-20都抄上。」 / "a few manuscripts have, after 16:8, only a sentence or two…"

**Problem:** Only one manuscript, the Old Latin Codex Bobiensis (k), has the shorter ending alone. The Greek witnesses (L, Ψ, 083, 099, 0112, 579) have it followed by 16:9-20.

**Fix:**
- zh: 「一份古拉丁文抄本（博比奥抄本）在16:8后面只有一两句话，说妇女们把这些事简要地告诉了彼得一伙的人，以后耶稣藉着他们把永远得救的福音传开了；另有几份希腊文抄本和古译本，把较短的结尾和16:9-20都抄上。」
- en: "one Old Latin manuscript (Codex Bobiensis) has, after 16:8, only a sentence or two saying that the women briefly reported these things to those around Peter, and that afterward Jesus sent out through them the proclamation of eternal salvation; several Greek manuscripts and early versions copy both the shorter ending and 16:9–20."

### 16-M2 (must-fix). "What it says is said elsewhere": not true of the poison line

**Location:** 深读 16:8-20, point 4. 「这一段的问题，不影响任何一条基督教的教义，因为它所说的，新约别处都说过。」 / "because what it says is said elsewhere in the New Testament."

**Problem:** Point 3 correctly says 「大多」 / "most". Drinking poison without harm (16:18) has no New Testament parallel, and it is the line that has cost lives.

**Fix:**
- zh: 「这一段的问题，不影响任何一条基督教的教义：它所教导的，新约别处都教导过；只有「若喝了什么毒物，也必不受害」这一句，别处没有对应的经文。」 (verbatim CUV 16:18)
- en: "The question over this passage does not affect any Christian doctrine: what it teaches is taught elsewhere in the New Testament, and only the line about drinking 'any deadly poison' without harm has no parallel elsewhere."

### 16-S1 (should-fix). 16:4: the γάρ, and the weight put on the order

**Location:** 深读 16:1-4, point 3. 「马可把「那石头原来很大」这句放在「已经滚开了」的后面（和合本把它挪到了前面）。许多人注意到这个次序：石头有多大，是在它已经滚开以后才说的。」 Also the meditation: 「可是在原文里，马可写这句话的次序很奇怪」 / "But Mark tells it in a strange order".

**Problem:** The order is verified. But the clause is ἦν γὰρ μέγας σφόδρα, "*for* it was very large": Mark's habit of adding an explanation afterward (5:42; 16:8 itself). Most commentators take it to explain the women's worry in v3, or how they could see, on looking up, that the stone had been moved. "Many notice" overstates the homiletical reading, and "strange" is not right for Mark's ordinary style. The devotional point can stay if it is offered as an observation rather than as exegesis. 16.md has room (about 1.6 KB under).

**Fix (深读):**
- zh: 「马可把「那石头原来很大」这句放在「已经滚开了」的后面，原文还有一个「因为」（和合本为了通顺把它放在前面，译作「原来」）。这是马可常用的补充说明（参5:42；16:8），多数释经者认为是在解释妇女们为什么担心，或为什么抬头一看就知道石头已经挪开。不过这个次序也值得留意：石头有多大，是在它已经滚开以后才说的。」 (Refs checked: 「（参5:42；16:8）」 resolves to Mark.)
- en: "Mark puts 'it was very large' after 'had been rolled back', and the Greek has 'for' (the Chinese Union Version, for smoothness, puts the clause first and renders the 'for' as 原来). This is Mark's habit of adding an explanation afterward (see 5:42; 16:8); most interpreters take it to explain the women's worry, or how they could tell on looking up that the stone had been moved. Still, the order is worth noticing: how big the stone was is told only after it has been moved."

**Fix (meditation):**
- zh: 「可是在原文里，马可写这句话的次序值得留意」
- en: "But notice the order in which Mark tells it"

### 16-S2 (should-fix). Meditation: "her husband is still here", and no resurrection hope for him

**Location:** Meditation. 「老伴还在这里，这块石头她也推不开；可是有一位不在这里了。」 / "Her husband is still here, and this stone she cannot move; but there is One who is not here."

**Problem:** He was a believer, and Scripture places him "with Christ" (Phil 1:23; 2 Cor 5:8). Saying he "is still here", at a Qingming grave where neighbours are burning paper money, blurs the very difference the son asks about. The scene also never says what Christ's resurrection means for this grave, which is the doctrinal heart of 16:6 at a graveside (1 Cor 15:20). One clause fixes both, and the ending on 16:6 stays.

**Fix:**
- zh: 「老伴的身体还躺在这里，这块石头她也推不开；可是有一位不在这里了。他复活了，成为「睡了之人初熟的果子」（林前15:20）；老伴的身体，也不会永远躺在这里。」
- en: "Her husband's body still lies here, and this stone she cannot move; but there is One who is not here. He has risen, 'the firstfruits of those who have fallen asleep' (1 Cor 15:20); her husband's body will not lie here forever either."

### 16-C1 (consider). Rolling stones were not common

**Location:** 深读 16:1-4, point 2. 「当时富人的石凿坟墓，墓门常用一块圆盘似的大石头挡住……要几个男人才推得动。」

**Problem:** Archaeologically (Amos Kloner's survey), most first-century tombs were closed with square block stones, and disc-shaped rolling stones were rare even among the wealthy. Mark's verb (κυλίω, "roll") implies a round stone here.

**Fix:**
- zh: 「马可用「滚」这个字，可见这是一块圆盘似的大石头，顺着凿好的槽滚动；这种墓门当时并不多见，多属富裕人家。」 Then keep 「约瑟滚过去的那块石头（15:46），三个妇女是推不开的。」
- en: "Mark's verb 'roll' points to a large disc-shaped stone set in a cut groove; such doors were uncommon, found mostly in wealthier tombs."

### 16-C2 (consider). The perfect participle

**Location:** 深读 16:5-8, point 2. 「许多人指出，「那钉十字架的」原文是完成时的分词，带着持续的意思」.

**Problem:** This is a true and common observation, but in a title-like substantival participle it is easily overread. A lighter hedge and Paul's parallel use make it stronger.

**Fix:**
- zh: 「有人指出，「那钉十字架的」原文是完成时的分词，保罗也用同样的形式（林前2:2；加3:1）：复活的耶稣，仍是那位被钉的耶稣。」
- en: "Some point out that 'who was crucified' is a perfect participle, the form Paul also uses (1 Cor 2:2; Gal 3:1): the risen Jesus is still the crucified Jesus."

### 16-C3 (consider). 5:42 is amazement, not fear

**Location:** 深读 16:5-8, point 6. 「人遇见神的作为，常常这样惧怕」, with 5:42 among the examples.

**Problem:** 5:42 has ἐξέστησαν ἐκστάσει, the same noun as 16:8's ἔκστασις, but it means amazement.

**Fix:** zh 「常常这样惧怕、惊奇」. The en "respond this way" can stay.

### 16-C4 (consider). 16:16 and baptism

**Location:** 深读 16:8-20, point 3, after 「（参约3:18）」.

**Problem:** The point "condemnation rests on unbelief" is right. A Packer-style reader would add one clause so that baptism is not made to look optional.

**Fix:**
- zh: 「……不是没有受洗（参约3:18）；这不是说洗礼可有可无，主吩咐信他的人受洗（太28:19）。」
- en: "…not the lack of baptism (see John 3:18); this does not make baptism optional, for the Lord commands those who believe to be baptized (Matt 28:19)."

### 16-C5 (consider, verify first). Ancient scribes felt the 16:4 order too

If you have the NA28 apparatus to hand: Codex Bezae (D), Θ and 565 move "for it was very large" to the end of v3. If confirmed, the 深读 could add 「（有几份古抄本把这句移到了第3节后面）」 / "(a few ancient manuscripts move the clause to the end of v3)". Do not add it unverified.

---

## What is sound and should be kept

- **Atonement:** stated plainly throughout. "This is my blood… for many" is tied to Exod 24:8, Jer 31:31, Isa 53:12 and 10:45 ("shed in the place of others"). 15:34 is "forsaken as the sin-bearer" (2 Cor 5:21; Gal 3:13), "so that those who trust him will never be forsaken". 15:30-32: he stayed on the cross to save others.
- **Trinity and Christology:** Gethsemane is guarded well (true human will; not a lesser god; one divine nature; the incarnate Son obeys in his human nature). The 15:34 paragraph is exemplary: the Father never stopped loving the Son, the Godhead not divided, the Son did not cease to be God, and the person forsaken is the incarnate Son.
- **14:21:** divine plan and human guilt held together.
- **14:62:** "I am", Ps 110:1 + Dan 7:13, and Bock, all accurate, without overreading ἐγώ εἰμι as the divine name.
- **Passover and the hours:** options stated symmetrically, with the evangelical harmonization first and properly credited to Carson.
- **Supper views:** symmetric labels, CCC 1376 correct.
- **15:44-45:** the Roman confirmation of death against the swoon theory. The curtain read from God's side ("from top to bottom"), with the 1:10/15:38 *schizō* link (verified: the only two uses of the verb in Mark).
- **16:6-7:** the crucified one is the risen one; "and Peter"; 10:32 / 14:28 "going before"; the 1 Cor 15:3-5 order.
- **16:9-20:** fair three-view presentation with accurate names, the right pastoral line (nothing built on these verses alone; Acts 28 and Matt 4:5-7; condemnation rests on unbelief).
- **Meditations:** 14 (魏姊妹): gospel-centred, she is accepted because he goes to die for her, without excusing her heart. 15 (丁弟兄): hiding named as sin, then Christ bearing shame, then acceptance not by courage, with a sensible professional-ethics boundary. 16 (贺阿姨): ends on 16:6 and worship, with no promise that the biopsy will be fine. With 16-S2 it will also carry the resurrection hope for the believing dead.
- **zh/en parity:** good throughout, except 15-S1 and 14-C3.

## Verdict

- **14.md:** ready after must-fix items (14-M1).
- **15.md:** ready. Apply 15-S1.
- **16.md:** ready after must-fix items (16-M1, 16-M2). Also apply 16-S1 and 16-S2.

Counts: 14.md: 1 must-fix, 0 should-fix, 3 consider. 15.md: 0 must-fix, 1 should-fix, 5 consider. 16.md: 2 must-fix, 2 should-fix, 5 consider.

Size: 14 changes are net neutral with the offset given. 15-C1/C2 add about 250 bytes, offset by the cut given. 16 has about 1.6 KB of headroom; M1, M2, S1 and S2 together add about 1.2 KB.

## Applied (reviser)

All must-fix and should-fix items are applied in both languages, with the reviewer's wording.
- 14: M1 (14:50 is "one of the barest"). C1, C2 (Jaubert balance, with the 1 John 2 pointer cut as the offset) and C3 (「改革宗（例如加尔文）」).
- 15: S1 (「本研读所用的和合本经文」). C1 (both halves of Calvin's 2.16.11), C2 (Colwell caveat, with point 4's last sentence cut as the offset), C3 (opening of a psalm) and C5 (「许多释经者」; 「有人指出」 on the mock coronation).
- 16: M1 (Codex Bobiensis alone; Greek manuscripts and versions with both endings), M2 (the poison line has no parallel; quoted verbatim from CUV 16:18), S1 (γάρ / Mark's explanatory habit in the 深读; meditation now says 「值得留意」 / "notice the order") and S2 (husband's body; 1 Cor 15:20, verified). C1 (rolling stones uncommon), C2 (perfect participle hedged, 1 Cor 2:2 and Gal 3:1), C3 (惧怕、惊奇) and C4 (baptism commanded, Matt 28:19).
- Not applied: 15-C4 (the John 19:14 "third hour" manuscripts were not verified here) and 16-C5 (unverified, as instructed).
- Checks: check_cuv_quotes flags only meditation dialogue and 降在阴间. Build and tests pass (37). books.json restored. Sizes: 14 = 35.1 KB, 15 = 35.1 KB, 16 = 34.8 KB.

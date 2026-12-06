# Mark 10-11 — Theology review (Carson/Packer-style)

Reviewer: theology-reviewer (independent of the drafter). Files: `plans/books/mark/10.md` (35.1 KB), `plans/books/mark/11.md` (34.4 KB).

## Checks run

- `python3 scripts/check_cuv_quotes.py` on both files: only the meditation dialogue, the prayer-card text and the slogans 家丑不可外扬 / 劝和不劝离 / 祝福大家 / 多祷告就好了 are flagged. All are speech, so this is fine. Every 「」 Scripture quotation is verbatim CUV, including the fragments 「喜乐的心乃是良药」 (Prov 17:22) and 「求你拯救」 (Ps 118:25).
- Every Mark verse quoted in both chapters was checked with `bible_lookup.py` (all of Mark 10 and 11; 1:2, 7, 10-11; 5:34; 6:17-18; 8:27, 31; 9:33; 12:35; 13:2; 14:24, 36, 58; 15:27, 29, 38), along with every cross-reference: Gen 1:27; 2:24; Lev 12:8; Num 19:2; Deut 24:1; 1 Sam 6:7; 2 Sam 7:12-13; Ps 75:8; Isa 51:17; 53:10, 12; 56:3-7; Jer 7:9-11; 8:13; 19:10-11; Hos 9:10; Mic 7:1; Zech 4:7; 14:4; Mal 3:1; Matt 6:15; 19:9; 20:30; 21:5, 13; Luke 16:18; 18:35; 19:46; John 2:13-22; 12:15; 20:16; Acts 12:2; 1 Cor 7:15; 13:2; Col 3:13; 1 John 5:14. All ESV quotations match the repo's ESV. Isa 53:10 "offering for sin" is right for this ESV edition; the 2016 ESV reads "offering for guilt", so do not "correct" it.
- References were resolved with `verse_refs.add_book_to_body` (in memory, no files written). One bad resolution was found in 11.md ::zh (must-fix 11-M1 below). Everything else resolves correctly.
- Pointers were checked: Luke 18 covers infant baptism, the needle-gate myth and Jericho. Luke 19 covers the entry and "den of robbers". 1 John 2 uses the same three labels (阿民念派和卫斯理宗 / 假设性普世救赎论 / 特定救赎论). 1 Corinthians 7 has WCF 24.5-6, Catholic (with the Pauline privilege), Piper and the abuse paragraph (Grudem 2019). Mark 00 lists 10:45 as a key verse, with *anti* and Isa 53.

## Items the drafter asked me to verify

| Item | Result |
|---|---|
| m. *Gittin* 9.10, Shammai / Hillel | Correct. Shammai: only for 'ervat davar (unchastity). Hillel: "even if she spoiled a dish". (Akiba: "even if he found another fairer".) |
| Perea under Antipas; John the Baptist trap, "many" | Correct and properly hedged. Perea was Antipas's tetrarchy. Mark 10:1 also names Judea, which does not affect the point. |
| Jewish vs Roman law on a wife's right to divorce | Correct as "generally". Josephus calls Salome's bill of divorce contrary to Jewish law (*Ant.* 15.259). Roman law let either spouse divorce. See consider 10-C2 (Herodias). |
| WCF 24.5-6, Catholic, Piper; points back to 1 Cor 7 | Accurate and consistent with 1 Corinthians 07. Small precision point: WCF speaks of "the innocent party" (10-C1). Piper's position paper (no remarriage while the former spouse lives) is stated correctly. |
| Four safeguarding points | 11.md has all four. 10.md has three and a half: the point "forgiveness does not restore an offender's office" is missing (10-S1). |
| ἀγανακτέω used of Jesus only at 10:14 | Correct. The verb is used elsewhere of the ten (Mark 10:41; Matt 20:24), of the onlookers at Bethany (Mark 14:4; Matt 26:8), of the chief priests (Matt 21:15) and of the synagogue ruler (Luke 13:14). |
| 10:24 CUV 「倚靠钱财的人」 vs ESV (ℵ, B) | Correct. ℵ B Δ Ψ omit the phrase; A C D Θ and the Byzantine text include it. |
| 10:45 λύτρον ἀντί, Isa 53:10, 12, substitution, "many" | Substitution is stated plainly and well. The Isa 53 echo is hedged ("many"), which is right, since Hooker and Barrett disputed it while France, Watts and others defend it. The "many" labels are consistent with 1 John 2. Small point on *anti* (10-C3). |
| Bauckham on Bartimaeus | Accurate. *Jesus and the Eyewitnesses* (2006), ch. 3 on names, suggests Bartimaeus was named because he was known as a disciple and eyewitness in the early church. "Argues ... may be one" is a fair summary. |
| 11:3 ESV "send it back" | Correct. The extra word is πάλιν ("back, again"), in the NA28 text (ℵ, D, L and others) and absent from the Byzantine text, which KJV/CUV follow ("he will send it here" = the owner). Optional: name the word (11-C6). |
| Early green figs (hedged) | Properly hedged. |
| Carson and two temple cleansings | Accurate. Carson, *The Gospel according to John* (Pillar, 1991), on 2:13-22, argues for two cleansings. Optional symmetry point (11-C5). |
| Only Mark has "for all the nations" | Correct (Matt 21:13; Luke 19:46 lack it). Note that the CUV of Isa 56:7 reads 「万民」, not 「万国」 (11-C3). |
| 11:23 temple mount ("some") | Properly hedged. A third option (Mount of Olives / Zech 14:4) could be added (11-C4). |
| 11:25 safeguarding | All four points are present. |
| 11:26 absent from ℵ and B, from Matt 6:15 | Correct (also absent from L, W, Δ, Ψ and others). |
| Money-changers, court of the Gentiles (hedged) | Hedged in the 深读. In the meditation it is stated as fact; that is acceptable (see 11-C7). |

Brief attributions relevant to 10-11 (Bauckham, Carson, Lane, France) are sound. Elsewhere in the brief, Lane and Hooker on the 16:8 ending and Gundry, Wright and Metzger on a lost ending are accurate in substance. Irenaeus's quotation of 16:19 is *AH* 3.10.5 in the older numbering (3.10.6 in some editions), as the brief already flags.

---

## 10.md

No must-fix items.

### 10-S1 (should-fix). Safeguarding: the "office" point is missing

**Location:** 深读 10:1-12, point 5. Sentence: 「施暴的人即使悔改了，也不因此就可以回到家里或接近孩子。」 / "and an abuser's repentance does not by itself give him a way back into the home or access to the children."

**Problem:** WORKFLOW's four points include "forgiveness does not restore an offender's office". An abusive husband may be a deacon or preacher, and in Chinese churches that is exactly where 家丑不可外扬 pressure is strongest.

**Fix:**
- zh: 「施暴的人即使悔改了，也不因此就可以回到家里、接近孩子，或恢复他在教会里的职分。」
- en: "and an abuser's repentance does not by itself give him a way back into the home, access to the children, or his office in the church."

### 10-C1 (consider). WCF "innocent party"

**Location:** 深读 10:1-12, point 4. Sentence: 「因配偶淫乱或无法挽回的故意遗弃而离婚的人，可以再婚」 / "one divorced because of a spouse's adultery or wilful desertion that cannot be remedied may remarry".

**Problem:** WCF 24.5 explicitly gives the right to "the innocent party". As written, the sentence could be read as covering the guilty spouse too. (1 Cor 07 uses the same wording, so this is optional. If changed here, change it there at a later pass.)

**Fix:**
- zh: 「因配偶淫乱或无法挽回的故意遗弃而离婚的无辜一方，可以再婚」
- en: "the innocent party, divorced because of a spouse's adultery or wilful desertion that cannot be remedied, may remarry"

### 10-C2 (consider). 10:12 and Herodias

**Location:** 深读 10:1-12, point 3. Sentence: 「许多人认为，这是因为马可的读者多半在罗马。」 / "many think this is because most of Mark's readers were in Rome."

**Problem:** A second common explanation is missing. Herodias, by Josephus's account (*Ant.* 18.136), left her first husband herself, and the setting is Antipas's territory. Some see 10:12 as touching her case.

**Fix:**
- zh: 「许多人认为，这是因为马可的读者多半在罗马；也有人认为这里暗指希罗底，据约瑟夫记载，她是自己离开前夫的。」
- en: "many think this is because most of Mark's readers were in Rome; others think it glances at Herodias, who by Josephus's account left her first husband herself."

### 10-C3 (consider). *anti* as a lexical point, not a bare assertion

**Location:** 深读 10:32-45, point 5. Sentence: 「这个短语里的介词（*anti*），意思是代替」 / "the preposition ... (*anti*) means 'in place of.'"

**Problem:** This is the right sense (BDAG: "in place of, instead of; in exchange for"), but WORKFLOW asks for Greek points to be given their grounds rather than bare assertion. A small change makes the case stronger.

**Fix:**
- zh: 「这个短语里的介词（*anti*）基本的意思是「代替」「交换」」. Drop the inner quote marks if the quote checker objects: 「基本的意思是代替、交换」.
- en: "the preposition (*anti*) has the basic sense 'in place of, in exchange for.'"

### 10-C4 (consider). "The same words" as 5:34

**Location:** 深读 10:46-52, point 5. Sentence: 「这和他对那个患血漏的女人说的一样（5:34）」 / "the same words he spoke to the woman with the flow of blood (5:34)".

**Problem:** Only the clause ἡ πίστις σου σέσωκέν σε is identical; "go your way" differs from "go in peace".

**Fix:**
- zh: 「「你的信救了你」这句话，他也对那个患血漏的女人说过（5:34）。」
- en: "'your faith has made you well' is what he also said to the woman with the flow of blood (5:34)."

### 10-C5 (consider). Were the callers the same people who rebuked him?

**Location:** 深读 10:46-52, point 3, 「旁边的人这时改了口」 / "those around him change their tune". Also the meditation: 「叫瞎子住口的人后来改了口」 / "the people who told the blind man to be quiet changed their words".

**Problem:** Mark does not say that "they" in 10:49 are the same "many" of 10:48. The inference is reasonable and common, but the 深读 states it as fact.

**Fix (深读 only; the meditation can stay):**
- zh: 「旁边的人（也许就是刚才责备他的人）这时改了口」
- en: "and those around him, perhaps the same people, change their tune"

### 10-C6 (consider). Rabbouni

**Location:** 深读 10:46-52, point 5. Sentence: 「「拉波尼」比「拉比」更亲切」 / "a warmer form of 'Rabbi'".

**Problem:** Commentators describe it as either more personal or more reverential ("my master"). A light hedge is safer.

**Fix:**
- zh: 「「拉波尼」常被看作比「拉比」更亲切、更恭敬的称呼」
- en: "often taken as a warmer, more reverent form of 'Rabbi'"

### 10-C7 (consider). Crisis line

**Location:** Meditation. Sentence: 「拨打当地的急救电话（中国大陆是120）」 / "call the local emergency number (120 in mainland China)".

**Problem:** The thought includes harm to the baby. Luke 09 lists 120 and 110; doing the same here would be consistent.

**Fix:**
- zh: 「（中国大陆是120、110）」
- en: "(120 or 110 in mainland China)"

---

## 11.md

### 11-M1 (must-fix). Reference resolves to the wrong book, and the zh claim differs from the en

**Location:** 深读 11:1-11, point 4. Sentence: 「马可在全书开头引过玛拉基书：「你们所寻求的主必忽然进入他的殿」（玛3:1；参1:2）。」

**Problem (two parts):**
1. The build rule makes the bare 「1:2」 after 「玛3:1」 inherit Malachi. Verified with `add_book_to_body`: the output is 「（玛3:1；参玛1:2）」, a wrong tooltip pointing to Mal 1:2.
2. The Chinese says Mark quoted the line "the Lord whom you seek will suddenly come to his temple". Mark 1:2 quotes only the first half of Mal 3:1 ("I send my messenger"). The English correctly says "Mark quoted Malachi, and Malachi goes on".

**Fix:**
- zh: 「马可在全书开头（本章参看可1:2）引过玛拉基书3:1的上半节；那节经文接着说：「你们所寻求的主必忽然进入他的殿」（玛3:1）。」 A simpler form also avoids the inheritance problem: 「马可在全书开头引过玛拉基书3:1的上半节（可1:2），那节接着说：「你们所寻求的主必忽然进入他的殿」（玛3:1）。」
- en: no change needed ("(Mal 3:1; see Mark 1:2)" resolves correctly).

### 11-S1 (should-fix). "In the Law", but 1 Samuel is not the Law

**Location:** 深读 11:1-11, point 2. Sentence: 「律法里献给神用的牲畜，也常是「未曾负轭」的（民19:2；撒上6:7）。」 / "Animals set apart for God in the Law were often ones on which 'a yoke has never come' (Num 19:2; 1 Sam 6:7)."

**Problem:** 1 Sam 6:7 is a Philistine act in a historical book, not Mosaic law. Deut 21:3 is the second legal text.

**Fix:**
- zh: 「旧约里分别出来归神用的牲畜，常是「未曾负轭」的（民19:2；申21:3；撒上6:7）。」 Checked: CUV 申21:3 also reads 「未曾负轭」, so the quote marks stand. The ESV of Deut 21:3 reads differently ("has not pulled in a yoke"), but the English quotation can stay because Num 19:2 carries it.
- en: "In the Old Testament, animals set apart for God's use were often ones on which 'a yoke has never come' (Num 19:2; Deut 21:3; 1 Sam 6:7)."

### 11-C1 (consider). Isa 56: the foreigners are brought to the holy mountain; the eunuchs are given a name

**Location:** 深读 11:12-21, point 4. Sentence: 「连「与耶和华联合的外邦人」和太监，他都要「领他们到我的圣山……」」 / "even 'the foreigner who has joined himself to the LORD' and the eunuch he will 'bring to my holy mountain...'"

**Problem:** In Isa 56:7, "these I will bring" refers to the foreigners of v6. The eunuchs receive "a monument and a name" in his house (v5). This is a small conflation.

**Fix:**
- zh: 「那里神应许，太监要在他殿中「有记念，有名号」，「与耶和华联合的外邦人」，他要「领他们到我的圣山，使他们在祷告我的殿中喜乐」（赛56:3-7）。」
- en: "where God promises the eunuch 'a monument and a name' in his house, and says of 'the foreigner who has joined himself to the LORD', 'these I will bring to my holy mountain, and make them joyful in my house of prayer' (Isa 56:3–7)."

### 11-C2 (consider). Zech 14:4: "the one who comes is the LORD himself" rests on a place name

**Location:** 深读 11:1-11, point 1. Sentence: 「许多人认为，马可点出橄榄山，是要读者想到这个应许：来的是耶和华自己。」 / "Many think ... the one who comes is the LORD himself."

**Problem:** The conclusion is theologically true in Mark (1:2-3), but drawing it from the place name alone is a lighter echo than "many" suggests.

**Fix:**
- zh: 「有人认为，马可点出橄榄山，是要读者想到这个应许；马可在开头已经说过，约翰预备的是主的道路（1:2-3）。」
- en: "Some think Mark names the Mount of Olives to bring this promise to mind; Mark has already said that John prepared the way of the Lord (1:2–3)."

### 11-C3 (consider). The CUV of Isa 56:7 reads 万民

**Location:** 深读 11:12-21, point 4, 「前半句引自以赛亚书56:7」 / "The first half comes from Isaiah 56:7"; also the zh note 「只有马可保留了」 「万国」.

**Problem:** A reader who opens Isa 56:7 in the CUV finds 「万民祷告的殿」 and may think the quotation is wrong.

**Fix:**
- zh: add 「（和合本以赛亚书作「万民」，原文是同一个词）」 after 「前半句引自以赛亚书56:7」. The Greek is πᾶσιν τοῖς ἔθνεσιν in both the LXX and Mark.
- en: no change needed.

### 11-C4 (consider). 11:23: a third reading

**Location:** 深读 11:22-26, point 2.

**Problem:** Some take "this mountain" to be the Mount of Olives itself, recalling its splitting in Zech 14:4. Adding it keeps the options symmetric.

**Fix:**
- zh: after the temple-mount sentence, add 「也有人认为是指他们脚下的橄榄山（参亚14:4）。」
- en: add "Others think of the Mount of Olives under their feet (see Zech 14:4)."

### 11-C5 (consider). Temple cleansing: the one-cleansing view has two forms

**Location:** 深读 11:12-21, point 3. Sentence: 「也有不少学者认为只有一次，约翰按主题把它放在前面」 / "many scholars think there was one cleansing, which John placed early for thematic reasons".

**Problem:** A minority of the one-cleansing view (e.g. J. A. T. Robinson) takes John's early date as historical and the Synoptic placement as dictated by their single-visit outline.

**Fix:**
- zh: 「……约翰按主题把它放在前面（也有少数人认为约翰的时间才是原来的，符类福音因为只记一次上耶路撒冷，所以放在最后）。」
- en: add "(a few think John's timing is the original and the Synoptics, which record only one Jerusalem visit, placed it at the end)."

### 11-C6 (consider). 11:3: name the word, and 11:16: a second reading

**Location:** 深读 11:1-11, point 2, and 深读 11:12-21, point 3.

**Fix (11:3):**
- zh: 「英文标准版所根据的经文多了一个词（*palin*，「回来」）」. Drop the inner 「」 if flagged.
- en: "has one more word (*palin*, 'back')".

**Fix (11:16):** after the shortcut sentence, add the cultic-vessel reading. Using the temple mount as a shortcut is forbidden in m. *Berakhot* 9.5.
- zh: 「（《密西拿·祝福篇》9.5也禁止这样做）；也有人认为「器具」是指献祭用的器皿，耶稣是用行动暂停圣殿的献祭。」 Remove 「」 around 器具 if flagged.
- en: "(m. *Berakhot* 9.5 forbids it); others take 'anything' (*skeuos*, 'vessel') of the cultic vessels, so that Jesus symbolically halts the sacrifices."

### 11-C7 (consider). Meditation: gospel ground and the court

**Location:** Meditation. Sentences: 「梁执事的会议、他的轻看和那张被压了六个礼拜的卡片，都能在这位主面前得赦免」 / "can all be forgiven before this Lord"; and 「这些桌子摆在外邦人唯一可以进来祷告的院子里」.

**Problem:** The forgiveness is tied to "this Lord" being destroyed. One clause could say why he was destroyed (in our place), which matches how the 10:45 section states substitution. The court sentence is fine: that Gentiles could go no further than the outer court is fact (the *soreg* inscription), and where the trade was set up is hedged in the 深读.

**Fix:**
- zh: 「……都能在这位主面前得赦免，因为他在十字架上是替他被拆毁的；」
- en: "...can all be forgiven before this Lord, because on the cross he was destroyed in Deacon Liang's place;"

---

## What is sound and should be kept

- **10:45:** substitution stated plainly ("takes the place of sinners, bears the punishment they deserve, buys us back"). The disciples' suffering is explicitly denied any atoning value ("only Jesus could drink, and only he drained it"). "Many" points back to 1 John 2 with the correct labels.
- **10:18:** handled correctly (neither a denial of deity nor an admission of sin).
- **Divorce section:** creation ordinance first; Deut 24 as a concession; Matthew's exception and 1 Cor 7:15 set out; the three church positions stated briefly with accurate attributions. The abuse paragraph puts safety first and explicitly answers 劝和不劝离. The pastoral line for the divorced is grace-based ("not second-class", "those who repent will surely be forgiven").
- **10:24:** textual note accurate and fairly used.
- **10:30:** "with persecutions" turned against the prosperity gospel. Bauckham represented accurately.
- **10 meditation:** the medical-care line is excellent ("being ill is not something to confess"), with the crisis line and the "you who said 别矫情" turn. The ending is on Christ who has passed through death and walks ahead.
- **11:12-25:** the fig-tree/temple sandwich read as an acted prophetic parable (Jer 8:13; 19:10-11), with the "not the season" problem answered properly and early figs hedged.
- **11:17:** the explanation of the "den of robbers" from Jer 7:9-11 is exactly right. The anti-Judaism guard (Jesus and the disciples were Jews; the church is included under the warning) is good.
- **11:24:** the warning against the prosperity gospel reading, with 1 John 5:14 and Gethsemane, is clear and pastoral.
- **11:25:** four safeguarding points complete. Forgiveness is not presented as earning God's forgiveness.
- **11:26:** textual note accurate. Carson cited correctly.
- **11 meditation:** ends on God's welcome (Isa 56:7) through the Son destroyed and raised, as the brief asks, not on a task.

## Verdict

- **10.md:** ready. No must-fix items; apply 10-S1 before publishing.
- **11.md:** ready after must-fix items (11-M1). Also apply 11-S1.

Counts: 10.md: 0 must-fix, 1 should-fix, 7 consider. 11.md: 1 must-fix, 1 should-fix, 7 consider.

## Applied (reviser)

All items applied to both languages unless noted.

- **10-S1:** office point added to the safeguarding sentence (zh/en).
- **10-C1:** "innocent party" added (1 Cor 07 not changed in this pass).
- **10-C2:** Herodias alternative added (Josephus).
- **10-C3:** *anti* "basic sense: in place of, in exchange for" (zh without inner quote marks).
- **10-C4:** only "your faith has made you well" said to match 5:34.
- **10-C5:** "perhaps the same people" hedge in the 深读; meditation unchanged.
- **10-C6:** Rabbouni hedged ("often taken as warmer, more reverent").
- **10-C7:** 120、110.
- To offset size in 10, I cut the clause "many take it of the suffering that will engulf him" after "baptize = overwhelmed" (10:38).
- **11-M1:** zh now reads 「马可在全书开头引过玛拉基书3:1的上半节（可1:2），那节接着说：「……」（玛3:1）」. Checked with add_book_to_body: it resolves to 可1:2 / 玛3:1.
- **11-S1:** 「旧约里分别出来归神用的牲畜」 with 申21:3 added (zh/en).
- **11-C1:** eunuch "monument and a name" kept separate from the foreigners brought to the mountain.
- **11-C2:** "some" plus the 1:2-3 link instead of "the LORD himself" from the place name.
- **11-C3:** zh note that the CUV of Isaiah reads 万民 (same word in the original).
- **11-C4:** Mount of Olives (Zech 14:4) added as a third reading of 11:23.
- **11-C5:** one-cleansing view split into the majority (thematic) and the minority (John's timing original), shortened.
- **11-C6:** *palin* named; m. *Berakhot* 9.5 and the cultic-vessel reading of 11:16 added.
- **11-C7:** "because on the cross he was destroyed in Deacon Liang's place" added.

Sizes: 10.md 35.5 KB, 11.md 35.5 KB. check_cuv_quotes: only speech and slogans are flagged. Build plus pytest: 37 passed; books.json restored.

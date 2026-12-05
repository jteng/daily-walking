# Mark 06 and 07: theology review

Reviewer: theology-reviewer (Carson/Packer-style lens; not those scholars). Files: `plans/books/mark/06.md`, `plans/books/mark/07.md`. No chapter files edited.

**Verdicts.** 06: **ready** (no must-fix; apply the should-fix items, no re-review needed). 07: **ready after must-fix items** (one must-fix).
**Counts.** 06: must-fix 0, should-fix 3, consider 5. 07: must-fix 1, should-fix 3, consider 6.

## Tools run

- `check_cuv_quotes.py 06.md`: one flag, 「做到暑假，我就关门。」 (meditation speech, not Scripture; fine).
- `check_cuv_quotes.py 07.md`: flags are meditation speech and slogans (fine) plus 7:21-22, which is verbatim CUV across the verse boundary (the checker cannot join 7:21 and 7:22). No real misquotes.
- Every CUV and ESV quotation in both files checked with `bible_lookup.py` (Mark 3-9, 13-15; Num 27:17; Ezek 34:5, 15; 36:26; Ps 23:1-2; Exod 3:14; 18:25; 20:12; 21:17; 30:19; 33:19, 22; 34:6; 1 Kgs 17:9; 19:2, 11; 22:17; Job 9:8, 11; Isa 29:13; 35:5-6; 43:10; Esth 5:3, 6; Lev 11:44-45; 18:16; 20:21; Gen 1:31; Matt 10:10; 13:55, 58; 14:1, 19; 15:24, 26; 20:2; Luke 4:22, 26; 9:3, 7; John 6:4, 10, 15; 8:41; 10:11; Acts 10:14-15; Rom 1:16; 8:22; 14:14; 1 Tim 5:8; Heb 9:10; Jas 5:14). All match, except the points under 06 S3 and 07 C5 below.

## Drafter's verification list

| Item | Result |
|---|---|
| 6:3 "son of Mary" readings | Both readings fairly hedged. A third reading is missing (06 C1). |
| 6:5 with Matt 13:58 | Correct, and well handled. |
| 6:8 staff | Matt 10:10 and Luke 9:3 do forbid a staff. The evangelical harmonization is missing (06 S1). |
| Herod "king"; *Ant.* 18.240-256 | Correct: Antipas, tetrarch 4 BC to AD 39, asked Gaius for the royal title at Herodias's urging and was banished (to Lugdunum, *Ant.* 18.252). |
| Herodias' first husband; *Ant.* 18.136-137 | Correct: Herod son of Mariamne II; Salome married Philip the tetrarch. Both views are labelled fairly. |
| Machaerus; *Ant.* 18.116-119 | Correct (18.5.2; Machaerus named at 18.119). |
| Num 27:17; LXX Joshua = Ἰησοῦς | Both correct, but "comes from" is too strong (06 S2). |
| Exod 18:25; hedged eucharistic echoes | Correctly hedged. 14:22 has took, blessed, broke, gave. |
| Lane on 6:48 "pass by" | Lane (NICNT, 1974) does read παρελθεῖν against the Exod 33-34 / 1 Kgs 19 theophanies. The "for example" form is safe. The LXX claim checks out: παρέρχομαι at Exod 33:19, 22; 34:6; 3 Kgdms 19:11; Job 9:11 (and Job 9:8 LXX "walking on the sea as on dry ground"). One CUV problem (06 S3). |
| Mishnah c. AD 200 | Correct (Judah ha-Nasi). Small hedge suggested (07 C1). |
| Josephus on korban; m. Nedarim | Correct. Josephus: *Ant.* 4.73 and *Ag. Ap.* 1.167. On releasing vows for parents' honour: m. Ned. 9:1 (R. Eliezer; the sages agree in matters between a man and his parents). Citations optional (07 C2). |
| 7:16 witnesses | Correct: absent from ℵ B L Δ* (and 28); present in A D W Θ f1 f13 and the Byzantine text. Metzger: likely added from 4:9 or 4:23. "Some of the earliest" is accurate. |
| 7:19b participle; CUV parentheses | Correct: the critical text has καθαρίζων (masc. nom.), which agrees with the subject of λέγει in 7:18. The TR's καθαρίζον lies behind the KJV (07 C3). The CUV parenthesis sits *inside* Jesus' closing 」 (07 C3). |
| *Ag. Ap.* 1.70 | The reference is right, but the claim is overstated (07 S1). |
| Syrophoenician as the only one to say "Lord" | **Wrong for the CUV text**: CUV 9:24 reads 「我信！但我信不足，求主帮助」 (TR κύριε). True only of the critical text and ESV (07 M1). |
| μογιλάλος | Correct: an NT hapax, and in the LXX only at Isa 35:6 (Aquila at Isa 56:10 and Symmachus at Exod 4:11 are not LXX). |
| στενάζω and Rom 8:22 | Correct: ἐστέναξεν / συστενάζει share a root. |
| Gen 1:31 echo in 7:37 | Possible (shared πάντα, ποιέω, καλ-), but a minority observation, so "many" is too strong (07 S2). |

### Spelling: 推罗 / 泰尔, 低加波利 / 低加坡里

The CUV XML uses **泰尔** for all 64 occurrences of Tyre and **低加坡里** for all three of the Decapolis (Matt 4:25; Mark 5:20; 7:31). Neither 推罗 nor 低加波利 occurs in it, so WORKFLOW's note "Write 推罗 (CUV)" is wrong about the XML. It is still the house rule, though, and 推罗 is the form most Chinese readers know from the traditional printed 和合本. Recommendation:
- **Tyre: 推罗 in prose** (house rule, consistent with Mark 00 and 03 and other books), and 泰尔 left untouched inside 「」. Because 07 quotes 「往泰尔、西顿的境内去」 and then says 推罗人 in the same paragraph, add a gloss at the first prose mention in 07: 「推罗（和合本马可福音作「泰尔」）」.
- **Decapolis: 低加坡里 in prose**, to match the CUV and Mark 05, which already uses 低加坡里 twice. Mark 00 line 68 has 低加波利 and the brief lists 低加波利; both should change to 低加坡里 (00 is the coordinator's call; flagged here). In 07 change 低加波利 to 低加坡里 in 本章脉络 (the 7:31-37 bullet) and in 深读 7:31-37 point 1 (「低加波利，正是……」); the meditation's last paragraph (「那天低加波利的众人」) also needs it.

### Brief attributions (sections relevant here, plus spot checks)

These are sound: Lane on 6:48; Kähler's "passion narratives with extended introductions"; Wrede 1901; Marcus and Theissen for Syria; Marxsen for Galilee; Lane and Hooker for an intended 16:8 ending; Metzger, Wright and Gundry for a lost ending; Farmer, Robinson and Lunn for 16:9-20. The Irenaeus reference is 3.10.5 in the ANF numbering and 3.10.6 in the Latin (SC) numbering; give both or name the edition.

---

## 06.md

### Should-fix

**06 S1. 6:8 staff: harmonizing view missing.**
Location: 深读 6:7-30, point 1. zh 「各卷的说法不同，重点却一样」 / en "The wording differs, but the point is the same".
Problem: The draft sets a well-known apparent contradiction side by side and leaves out the standard evangelical harmonization.
Fix (replace the sentence):
- zh: 「马太用的动词是『预备』（太10:9-10），所以有人认为，马太是说不要另外置办一根新拐杖，马可是说可以带着手里原有的那根；也有人认为各卷只是用不同的方式表达同一个吩咐。无论怎样，重点是一样的：」
- en: "Matthew's verb is 'acquire' (Matt 10:9–10), so some harmonizers take Matthew to forbid getting a new staff and Mark to allow the one already in hand; others think the Gospels simply put the same charge in different ways. Either way, the point is the same:"
(Then continue with 「轻装出门……」 / "travel light…". About 100 bytes net.)

**06 S2. "Like sheep without a shepherd": "comes from" overstates.**
Location: 深读 6:31-44, point 1. zh 「这句话出自摩西临死前的祷告」 / en "The words come from Moses' prayer before his death".
Problem: The phrase recurs in the OT (1 Kgs 22:17; Ezek 34:5; Zech 10:2), so Num 27:17 is the closest echo, not the single source. "Before his death" also needs softening: Moses prays after hearing he will die (27:12-14).
Fix:
- zh: 「这句话令人想起摩西得知自己将死时的祷告：……（民27:17；参王上22:17；结34:5）」
- en: "The words echo Moses' prayer after he learned he would die, … (Num 27:17; see also 1 Kgs 22:17; Ezek 34:5)"

**06 S3. Exod 34:6: the CUV has no "passed by" (zh only).**
Location: 深读 6:45-52, point 3, zh: 「后来『耶和华在他面前宣告』他的名（出34:6），在希腊文旧约里，『经过』和这里是同一个词」.
Problem: CUV 34:6 reads 「耶和华在他面前宣告说」 and leaves out the verb "passed" (Hebrew וַיַּעֲבֹר, LXX παρῆλθεν). A Chinese reader therefore finds no 「经过」 in the quoted verse that the sentence says shares the word. The English is fine.
Fix (zh): 「后来耶和华从他面前经过，宣告他的名（出34:6；和合本只译作「在他面前宣告」，原文和希腊文旧约都有「经过」）；在希腊文旧约里，这个「经过」和本章的「走过」是同一个词。」

### Consider

**06 C1. 6:3: a third reading.** After 「两种理解都只是推测」 / "both readings are guesses" (and changing "two" to "these"), add:
- zh: 「也有人注意到，马可全书没有称约瑟为耶稣的父亲，这和马太、路加所记童女怀孕并不冲突。」
- en: "Some also note that Mark never calls Joseph Jesus' father, which sits easily with the virginal conception recorded by Matthew and Luke."
Optionally add that a few manuscripts assimilate the wording to Matthew ("the son of the carpenter and of Mary").

**06 C2. 6:52 "the same word".** 3:5 has the noun πώρωσις and 6:52 the participle of πωρόω. Change zh 「就是……那个词」 to 「和3:5……的『心刚硬』是同一个字根」, and en "the same word" to "a form of the same word".

**06 C3. 「青草」这个细节只有马可记下.** Matthew also has grass (太14:19 「草地」). Only "green" (χλωρός) is unique to Mark, as the English says. zh: 「『青』这个细节只有马可记下（马太只说『草地』，太14:19）」.

**06 C4. John 6:15 "gives the reason".** John gives a reason for Jesus' withdrawal, which fits Mark's "made his disciples get into the boat" but is not said of it. zh 「约翰告诉我们原因」 → 「约翰福音透露了可能的原因」; en "John gives the reason" → "John suggests why".

**06 C5. Ezekiel's two shepherds.** In the point line (or point 1) you could add that Ezek 34 promises both God himself (34:15) and "my servant David" (34:23), and that the two promises meet in Jesus. This strengthens the deity-and-Messiah reading. Optional for length. Also optional: in point 4 (Josephus), mark that this Salome is not the Salome of 15:40 (zh 「不是15:40的那位撒罗米」).

### Sound and should be kept (06)
- 6:5 with Matt 13:58: no lack of power, no "faith-healing" causality.
- The Herod material: tetrarch/king irony, Josephus references, both views on "Philip", Mark's and Josephus's motives held together.
- John's road as a preview of Jesus' road: παραδίδωμι at 1:14 / 9:31, and the tomb.
- Eucharistic echoes correctly hedged.
- 6:48: two readings, symmetric, with the safeguard that neither makes Jesus indifferent.
- ἐγώ εἰμι: natural sense first, then the divine echo, which is not overread.
- The meditation's gospel ground (John 10:11, substitution, confession before action), the clear deity line (「亲自来作牧人的神」) and the safeguarding line.
- Language parity is otherwise good.

---

## 07.md

### Must-fix

**07 M1. "The only person in Mark to address Jesus as 'Lord'" is false in the CUV text the reader has.**
Location: 深读 7:24-30, point 4. zh 「许多人注意到，在马可福音里，她是唯一当面称耶稣为『主』的人。」 / en "Many note that in Mark she is the only person who addresses Jesus as 'Lord.'"
Problem: CUV 9:24 has 「我信！但我信不足，求主帮助」, following the TR's κύριε, which the critical text omits. The claim holds only for the earliest manuscripts and the ESV. Stated flat, the zh contradicts the reader's own Bible.
Fix:
- zh: 「许多人注意到，按最早的抄本，在马可福音里她是唯一当面称耶稣为『主』的人（和合本9:24的『求主帮助』，『主』字是后来的抄本才有的）。『主』这个称呼也可以只是『先生』的意思，但马可的读者会听出更多。」
- en: "Many note that, in the earliest manuscripts, she is the only person in Mark who addresses Jesus as 'Lord' (the CUV's 'Lord' at 9:24 follows later manuscripts). The word can simply mean 'sir,' but Mark's readers would hear more."

### Should-fix

**07 S1. *Against Apion* 1.70 overstated.**
Location: 深读 7:24-30, point 1. zh 「约瑟夫甚至说推罗人对犹太人最不友善」 / en "Josephus even calls the Tyrians the people most hostile to the Jews".
Problem: Josephus says that *all* Egyptians, and *among the Phoenicians* the Tyrians, are most ill-disposed toward the Jews. He does not call the Tyrians the most hostile people outright.
Fix:
- zh: 「约瑟夫说，腓尼基人当中，推罗人对犹太人最不友善（《驳阿比安》1.70）」
- en: "Josephus says that among the Phoenicians the Tyrians were the most hostile to the Jews (*Against Apion* 1.70)"
Also add the gloss from the spelling note above: zh first prose mention 「推罗（和合本马可福音作「泰尔」）」.

**07 S2. Gen 1:31 echo: "many" is too strong.**
Location: 深读 7:31-37, point 5. zh 「许多人听出创世记的回声」 / en "Many hear an echo of Genesis".
Problem: The clear allusion in 7:37 is Isa 35:5-6 (deaf hear, mute speak). The Genesis echo is a possible, minority observation, and the new-creation conclusion is presented as resting on it.
Fix:
- zh: 「众人的话直接呼应以赛亚书35:5-6；也有人从『都好』听出创世记的回声：……（创1:31）。以赛亚所应许的新创造，在耶稣的工作中开始了。」
- en: "The crowd's words echo Isaiah 35:5–6 directly; some also hear Genesis in 'all things well': … (Gen 1:31). The new creation Isaiah promised is beginning in Jesus' work."

**07 S3. Gentile identity stated as fact.**
Location: 本章脉络, last paragraph. zh 「接受外邦人的信心，医治外邦人的身体。接下来在8:1-10，他还要在外邦人的地方再一次分饼。」 / en "receives a Gentile's faith and heals a Gentile's body. Next, in 8:1–10, he will share out bread again in Gentile country."
Problem: Mark does not say the deaf man was a Gentile, and the Gentile setting of 8:1-10 is a majority view (the brief marks it as such), not a given.
Fix:
- zh: 「接受外邦人的信心，又在外邦人聚居的低加坡里医治病人。接下来在8:1-10，许多人认为他是在外邦人的地方再一次分饼。」
- en: "receives a Gentile's faith and heals a man in the largely Gentile Decapolis. Next, in 8:1–10, many take it that he shares out bread again in Gentile country."

### Consider

**07 C1. Mishnah and "all the Jews".** The Mishnah codifies rabbinic tradition, including later material, so not all of it is the Pharisees' tradition of Jesus' day. zh 「这些『古人的遗传』是口传的解释，后来大约在主后200年编成《密西拿》」 → 「这些『古人的遗传』是口传的解释，其中一部分后来收进大约主后200年编成的《密西拿》」; en "...some of which was later written down in the Mishnah around AD 200." Also soften 「不一定人人都照着行」 / "not everyone kept it" to 「可能是概括的说法」 / "is probably a generalization", since how widely lay hand-washing was practised is debated.

**07 C2. Citations for the Corban background (optional).** Add 「（《犹太古史》4.73；《驳阿比安》1.167）」 / "(*Antiquities* 4.73; *Against Apion* 1.167)" after the Josephus clause, and 「（9:1）」 / "(*Nedarim* 9:1)" after the Mishnah clause. You could also add that the Mishnah allows release in matters between a man and his parents, which shows Jesus' verdict was not foreign to later Jewish teaching either. Optional for length.

**07 C3. 7:19b precision.** (a) The KJV's "purging" follows the Textus Receptus's neuter καθαρίζον. Add to the second bullet: zh 「（钦定本所根据的抄本，这个分词的形式不同）」, en "(the KJV's Greek text has a different form of the participle)". (b) The CUV's parenthesis sits inside Jesus' quotation marks. 「也是把它当作说明」 is acceptable, but more exact is 「和合本用括号标出，当作解释的话」 / "the CUV marks the words off in parentheses as an explanation".

**07 C4. The point line on the new heart.** 「人需要的是神所应许的新心，这是耶稣用他的血带来的」 / "which Jesus brings by his blood". To be precise: the blood cleanses guilt and the Spirit gives the new heart, both under the new covenant. zh: 「人需要罪得洗净，也需要神所应许的新心；耶稣用他立约的血洗净我们的罪，又借着圣灵赐我们新心。」 en: "we need our sin washed away and the new heart God promised; Jesus cleanses us by his covenant blood and gives the new heart by his Spirit."

**07 C5. 1 Tim 5:8 ellipsis.** CUV reads 「人若不看顾亲属，就是背了真道」 with nothing omitted, so the zh 「……」 should be removed (write 「人若不看顾亲属，就是背了真道」). The ESV ellipsis is correct.

**07 C6. 7:34 sigh.** You could add one clause to keep the grief reading from looking like the only one: zh 「也有人认为这是祷告中的叹息（他正『望天』）」; en "others take it as the groan of prayer, since he was looking up to heaven". Keep the grief reading as the main one.

### Sound and should be kept (07)
- Exod 30:19-21 background; ritual rather than hygiene.
- Corban handled with appropriate hedges; the Chinese-church application of Corban is sharp and text-grounded.
- 7:16 note: accurate and calm.
- 7:19b: two readings, with the participle argument stated correctly.
- Food laws "not wrong" but signs until the time of reformation (Lev 11:44-45; Heb 9:10). This is a sound salvation-historical reading.
- The 7:21-22 vice list leading to the need for a new heart (Ezek 36:26) and the covenant blood (14:24).
- κυνάριον not overpressed; "first" with Rom 1:16.
- μογιλάλος / Isa 35:6: accurate and well used.
- The meditation's substitution line (「那些话，在十字架上已经有人替他担当了」), the medical-care line, the no-promise-of-cure line, and the eschatological hope grounded in Isa 35.
- Language parity is otherwise good.

**Verdict:** 06 ready (apply should-fix). 07 ready after must-fix items.

## Applied (reviser)

Both languages unless noted. Sizes after revision: 06 35.7 KB, 07 35.7 KB. check_cuv_quotes: only meditation speech, slogans, and the cross-verse 7:21-22 quote are flagged. Build + pytest: 37 passed. `plans/books.json` restored.

**06**
- S1 applied: the staff harmonization (the Matthew verb means "acquire", Matt 10:9-10) plus the alternative. In zh the verb is glossed without quote marks, because the CUV text of Matt 10:9 has 带, not 预备.
- S2 applied: "echo" in place of "comes from", "after he learned he would die", with 1 Kgs 22:17 and Ezek 34:5 added.
- S3 applied (zh): Exod 34:6 now notes that the CUV has only 「在他面前宣告」.
- C1 applied: the note that Mark never calls Joseph Jesus' father.
- C2 applied: "the same root" / "a form of the same word".
- C3 applied: only 「青」 is unique to Mark (Matt 14:19 has 草地).
- C4 applied: "John suggests why".
- C5 partly applied: the two Ezekiel promises (34:15, 34:23) are added to point 1. Not applied: the "Salome is not the one in 15:40" note, which would add length for little gain since 06 does not name Salome in Mark's own text.
- Book-wide decisions: 「夹心结构」 used in both places.

**07**
- M1 applied: "in the earliest manuscripts", with the note on CUV 9:24 「求主帮助」 and the "sir" sense.
- S1 applied: "among the Phoenicians" wording, and the gloss 推罗人（和合本马可福音作「泰尔」） at the first prose mention.
- S2 applied: Isa 35:5-6 is primary, and Gen 1:31 is reduced to "some".
- S3 applied: the chapter-shape paragraph now says the healing was in the largely Gentile 低加坡里, and that "many take" 8:1-10 to be in Gentile country.
- C1 applied: "some of which" went into the Mishnah, and "probably a generalization".
- C2 applied: the citations *Ant.* 4.73, *Ag. Ap.* 1.167 and *Nedarim* 9.1. The Mishnah reference is written with a period so the build does not link it as Mark 9:1.
- C3 applied: (a) the note on the KJV's Greek participle form; (b) "marks the words off in parentheses as an explanation".
- C4 applied: the point line now covers both the blood that cleanses and the Spirit who gives the new heart.
- C5 applied: the ellipsis is removed from the zh quote of 1 Tim 5:8.
- C6 applied: the prayer-groan reading is added as the secondary view.
- Book-wide decisions: 低加坡里 in prose (three places), 推罗 in prose with 泰尔 kept inside quotations. Neither file contains 「弥赛亚秘密」 or any name from the 0001_chinese §0 table except 威廉·莱恩 (06) and 犹太史家约瑟夫 (both), and both forms already match.
- Small trims were made in both files to hold size, with no change of substance.

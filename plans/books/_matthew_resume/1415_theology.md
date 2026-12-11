# Matthew 14–15 theology review

**Verdicts**
- **14:** ready after its must-fix item. 1 must-fix, 1 should-fix, 6 consider.
- **15:** ready after its must-fix items. 2 must-fix, 3 should-fix, 8 consider.

Neither chapter has a doctrinal error. These all hold:
- **Christ's deity in 14.** He walks on the sea as God does (Job 9:8; Ps 77:19). The draft treats *egō eimi* with restraint. Worship and "Son of God" come together at 14:33, and Ps 107:29 is applied to him.
- **Grace before demand.** In 14, Jesus takes hold of Peter before he rebukes him. In 15, the woman holds out empty hands to his mercy.
- **Substitution.** 14 states it plainly: "while we were still sinners, Christ died for us" (Rom 5:7-8). 15 states it more softly, through the torn curtain (15-M2).
- **"Jesus learned to drop prejudice."** 15 answers this properly (15:24 as a consistent mission; 8:10-11; Heb 4:15 with Luke 2:52).

Files: /home/user/daily-walking/plans/books/matthew/14.md and /home/user/daily-walking/plans/books/matthew/15.md (commit bf451b8).

I edited no content files. I built once to run the tests and to confirm the reference trap below, then restored plans/books.json with `git checkout`. The working tree now shows `plans/books/matthew/12.md` as modified. That change was already there before I started (the coordinator's revision); I did not touch it.

**Checks run**
- **`check_cuv_quotes.py`.** The only flags are dialogue and prayers. In 14: the fellowship brother's advice and 岳弟兄's prayer. In 15: 「你这是作什么孽！」, the clinic volunteer, the older cleaner, the doctor, and the mother's apology.
- **`bible_lookup.py`.** I looked up every cited verse, about 95 in all. All point where the drafts say. The CUV and ESV quotations match, including:
  - 2 Kgs 4:43
  - Job 9:8
  - Ps 77:19; 69:1; 18:16; 107:29
  - Num 15:39
  - Isa 29:13; 35:5-6; 25:6
  - Mark 6:20, 34, 52; 7:10, 19, 26, 28, 31
  - Rom 5:7-8
- **`verse_refs.add_book_to_refs`.** I ran it on every line of both files. One trap: 15-M1.
- **Build and tests.** `build_book_plan.py` reported 276 entries, and `pytest` passed 37 tests. plans/books.json is restored.
- **Size.** 14 is 36.4 KB and 15 is 37.0 KB. Trimming suggestions that are safe theologically are at the end.

---

## Answers to the drafter's questions

1. **Josephus and 14:5.**
   - *Ant.* 18.116-119 is correct. At 18.118 Herod fears that John's influence could lead to an uprising, so "close to the political motive Josephus records" is fair.
   - Reading 14:5 together with Mark 6:20 is a sound harmonization. Matthew's own 14:9 ("the king was sorry") already shows Herod's mixed mind, which supports it (14-C1).
2. **Tetrarch and king.** Correct. 14:1 has τετραάρχης and 14:9 has βασιλεύς. Mark calls him "King Herod" throughout (6:14).
3. **ἀναχωρέω.** Correct at 2:14, 4:12, 12:15 and 15:21, and also 14:13 itself.
4. **σπλαγχνίζομαι.** Correct. Of Jesus it occurs at 9:36, 14:14, 15:32 and 20:34. The fifth Matthean use, 18:27, is the king in the parable, so the draft's "for Jesus' heart" list is accurate.
5. **「拿过来给我」.** Correct: only Matthew has it (14:18). The Elisha parallel is right, but the citation should be 王下4:42-44 / 2 Kgs 4:42-44. "Twenty barley loaves" is 4:42 and the fulfilment is 4:44, while the draft cites only 4:43 (14-C2).
6. **"Besides women and children."** Correct: only Matthew has it (14:21; 15:38). Mark 6:44, Luke 9:14 and John 6:10 all count ἄνδρες, so the main point stands.
7. **Fourth watch, Job and Psalm, *egō eimi*.**
   - "Fourth watch, about three to six" is correct (Roman reckoning).
   - Job 9:8 is apt; the LXX reads "walking on the sea as on dry ground".
   - Ps 77:19 is CUV and English numbering (Hebrew 77:20).
   - *egō eimi* is handled well: the natural sense first, Exod 3:14 as an echo, and a pointer back to Mark 6.
8. **εἰ in 14:28.** Overstated (14-S1). A first-class condition assumes the premise for argument's sake; it does not mean "since". Matthew's own 4:3, 6 (the devil's "If you are the Son of God") uses the same construction and plainly does not mean "since".
9. **「甚大」 at 14:30.** Correct. ἰσχυρόν is absent from ℵ B* 073 33 and present in B¹ C D W Θ f1 f13 and the Majority text; NA28 brackets it. The ESV prints "the wind". "The sense is the same" is fair.
10. **εὐθύς and εὐθέως.** The drafter is right to want this softened. 14:27 has εὐθύς and 14:31 has εὐθέως: two forms of the same adverb, not "the same Greek word" (14-M1).
11. **ὀλιγόπιστος and διστάζω.**
    - ὀλιγόπιστος occurs five times in the NT: Matt 6:30; 8:26; 14:31; 16:8; Luke 12:28. The noun ὀλιγοπιστία is at 17:20; adding it is optional.
    - διστάζω occurs only at Matt 14:31 and 28:17. Correct.
12. **First "Son of God" address; Mark 6:52.**
    - This is the disciples' first such address. Satan (4:3, 6) and the demons (8:29) used the title earlier, and the draft rightly says "the disciples".
    - The two options on Mark 6:52 are stated fairly and evenly ("many commentators" / "some redaction critics"). 16:16 and 16:22 are good evidence for "real but incomplete".
13. **䍁子 and Gennesaret.**
    - 䍁子 is correct: Num 15:38-39 (κράσπεδον, *ṣîṣit*). Citing 15:38-39 rather than only 15:39 would be fuller. 9:20 is correct.
    - Gennesaret was a plain on the north-west shore between Magdala and Capernaum (Josephus, *J.W.* 3.516-521). Correct.
14. **Handwashing.** Correct: Mark explains it (7:3-4) and Matthew does not (15:2). This is consistent with 00.
15. **「摩西说」 and 「神说」.** Correct (Mark 7:10; Matt 15:4 ὁ γὰρ θεὸς εἶπεν).
16. **Isa 29:13.** Correct. Matthew follows the LXX closely (μάτην δὲ σέβονταί με … ἐντάλματα ἀνθρώπων). The MT has "their fear of me is a commandment taught by men".
17. **15:12-14.** Only partly unique (15-S1). 15:12-13 is Matthew's own, but the blind-leading-the-blind saying (15:14b) has a parallel in Luke 6:39 in another setting. The link to 13:29-30 is good: both use the same verb ἐκριζόω (13:29; 15:13).
18. **The vice list.** Correct.
    - Mark 7:21-22 has thirteen items and Matthew seven.
    - Murder, adultery (with πορνεῖαι), theft and false witness follow the sixth to ninth commandments in the Reformed and most-Protestant numbering. Catholic and Lutheran numbering makes them the fifth to eighth; a short qualifier is optional (15-C5).
    - The CUV XML prints 15:19 ending 「妄证、谤。」 (the XML lacks 讟), so the quotation matches the XML.
19. **Mark 7:19b.** The two options are fair. "Either way … 15:11" and Acts 10:15; Rom 14:14 are good.
20. **「迦南妇人」 and Rahab.** "By Matthew's day there was no Canaanite nation" is too flat (15-S2). Rahab of Jericho as a Canaanite in the genealogy (1:5; Josh 2:1) is right.
21. **4:24.** Correct: it lists demon-oppressed, epileptics and paralytics separately from diseases. "Matthew distinguishes" over-generalizes slightly, since 17:15-18 overlaps the two. The pastoral conclusion stands (15-C3).
22. **ἀπόλυσον.** The hedged reading, "grant her request and send her off", is held by a number of commentators. 15:24 does read like a reply to a request to help her. It is fairly presented.
23. **προσκυνέω.** Correct: προσεκύνησαν at 14:33 and προσεκύνει at 15:25. The ESV's "knelt" at 15:25 is noted rightly.
24. **碎渣儿.** Correct. Mark 7:28 has 「狗在桌子底下也吃孩子们的碎渣儿」; Matthew has 「它主人桌子上掉下来的」.
25. **The three readings.**
    - Chrysostom (*Homilies on Matthew* 52) does read the silence and the harsh words as delays that bring out the woman's faith for the disciples to see.
    - Calvin's *Harmony* on Matt 15:21-28 says Christ was trying and sharpening her faith.
    - Both attributions hold, and "the majority reading through the centuries" is fair.
    - The "learned to drop prejudice" reading is answered properly. One strengthening is offered at 15-C6.
26. **"Great faith" only for Gentiles.** True in substance, but 8:10 says "such faith" (τοσαύτην), not "great faith" (μεγάλη). Word it so it does not suggest the same phrase (15-C7).
27. **The crowd at 15:29-31.** Both options are fairly stated. Matthew himself says only "beside the Sea of Galilee" (15:29), and Mark 7:31 supplies the Decapolis.
28. **κόφινος and σπυρίς; Isa 25:6.**
    - "Larger" is not secure (15-S3). The σπυρίς was big enough to lower Paul from a wall in Acts 9:25, but the lexical size difference is debated. The firm point is that the words differ, and 16:9-10 keeps them distinct.
    - Isa 25:6 is correct and fairly hedged ("many think").
29. **Pastoral claims.**
    - **PTSD (14):** accurate. "May well be" is properly cautious, and trauma-focused therapy and medication are the standard treatments. It is not sin and not simply little faith; no one should push him to the river; there is a line on alcohol and suicidal thoughts.
    - **Self-harm (15):** accurate, and it follows coordinator decision 3. Not demons, not provocation, means restriction, tell someone today, a hotline, 120/110, no blame on the mother.
    - One consistency point is at 14-C5.

**Pastoral safety**
- **14 (岳弟兄).** Safe.
  - The brother's misuse of "little faith" is answered from the text itself. Jesus takes hold of Peter first, and the rebuke "is not a diagnosis of everyone who is afraid".
  - Rom 5:7-8 is a strong and plain cross entry. It honours Yue's courage without making it the ground of God's love.
  - The step is a hospital appointment, with his wife going too.
  - The ending on 14:33 makes worship possible before the fear is gone.
  - There is no promise of healing ("He does not say he is better").
- **15 (霍阿姨).** Safe:
  - There is no promise that her daughter will be healed.
  - The clinic volunteer is "not a bad person". The church's failure is likened to the disciples' "send her away" (15:23) gently, and the church is not condemned.
  - The care line is complete.

  The cross entry needs correcting (15-M2). One consideration on the object of faith is at 15-C8.

---

## Chapter 14 findings

**14-M1 — must-fix (factual).** Section 深读 14:22-33 §4.
- **The sentences:**
  - ::zh: 「英文标准版把「赶紧」和14:27的「连忙」都译作立刻，原文是同一个词」
  - ::en: "The ESV's 'immediately' here and in 14:27 renders the same Greek word"
- **Problem:** 14:27 has εὐθύς and 14:31 has εὐθέως. They are related forms, not the same word.
- **Fix (zh):** 「原文是同一个副词的两种形式（*euthys*、*eutheōs*）」
- **Fix (en):** "renders two forms of the same Greek adverb (*euthys*, *eutheōs*)"

**14-S1 — should-fix (grammar overread).** Section 深读 14:22-33 §3.
- **The sentences:**
  - ::zh: 「许多人认为，这里的「如果」在原文的语气里不是怀疑，而近于既然是你的意思。」
  - ::en: "Many take the 'if' in the Greek not as doubt but as close to 'since it is you.'"
- **Problem:** A first-class condition (εἰ + indicative) assumes the premise for argument's sake; it does not by itself mean "since". The same construction is in the devil's "If you are the Son of God" (4:3, 6). That Peter is not doubting comes from the context: he asks for a command.
- **Fix (en):** "The Greek 'if' assumes the point for the sake of the request; it does not in itself mean 'since' (the devil uses the same form in 4:3, 6). But the context suggests Peter is not doubting: what he asks for is a command."
- **Fix (zh):** 「原文这个『如果』是先假定这件事成立，本身并不等于『既然』（4:3、6魔鬼说『你若是神的儿子』，用的是同样的句式）；可是从上下文看，彼得不是在怀疑：他求的是一句吩咐。」

**14-C1 — consider.** Section 深读 14:1-12 §2. To support the harmonization, add that Matthew himself shows Herod's mixed mind: "the king was sorry" (14:9; zh 「王便忧愁」).

**14-C2 — consider (reference).** Section 深读 14:13-21 §2. The quotation is 4:43, but the sentence also cites 4:42 (twenty barley loaves) and points to 4:44. Write （王下4:42-44） / (2 Kgs 4:42–44).

**14-C3 — consider.** Section 深读 14:1-12 §4 and the chapter overview.
- **Problem:** "Jesus hears of John's death and withdrew" takes "heard this" (14:13) as the report of 14:12. That is the natural reading, but because 14:3-12 is a flashback some take it as Herod's opinion (14:1-2).
- **Fix:** Optionally add 「（也有人认为指14:1-2希律的话）」 / "(some take 'this' as Herod's remark in 14:1–2)". Or leave it.

**14-C4 — consider.** Section 深读 14:13-21 §3: "yet Matthew's readers would think of the Lord's Supper, of the manna…" Write 「许多人认为马太的读者会想到」 / "many think Matthew's readers would think of". The eucharistic echo is widely held but is an inference.

**14-C5 — consider (consistency of care lines).** Section 默想 / Meditation, the PTSD paragraph: "he must tell someone close to him at once and get medical help quickly."
- **Problem:** 12 and 15 add a hotline and the emergency number.
- **Fix:** For parity add 「也可以打当地的心理援助热线；如果有危险，立即拨打急救电话（在中国大陆是120）」 / "or call a local mental-health hotline; if he is in danger, call emergency services at once (120 in mainland China)".

**14-C6 — consider.** Section 深读 14:34-36 §2. Cite Num 15:38-39 for the command, rather than 15:39 alone. Optional.

---

## Chapter 15 findings

**15-M1 — must-fix (build trap).** Section 深读 15:21-28 §5, ::zh, third bullet: 「预先显出28:19的「万民」」.
- **Problem:** 出 directly before 28:19 is read as Exodus. I confirmed it: the built books.json carries 「预先显出28:19」 unprefixed, so the app's tooltip will show Exod 28:19.
- **Fix:** 「预先显出了28:19所说的「万民」」, or 「预先显出（28:19）「万民」的方向」.

**15-M2 — must-fix (cross entry conflates curtain and dividing wall).** Section 默想 / Meditation, the cross paragraph.
- **The sentences:**
  - ::zh: 「圣殿里那道幔子，隔开了至圣所，外邦人连里面的院子都不能进。……那位被弃绝的儿子用他的死，把神和外人之间的隔断除掉了。」
  - ::en: "That curtain shut off the Most Holy Place, and Gentiles could not even enter the inner courts. … By his death the rejected Son took away what stood between God and the outsider."
- **Problem:**
  - The inner curtain (most take 27:51 so) barred everyone from the Most Holy Place, Jews included, priests too, all except the high priest once a year (Heb 9:7).
  - The Gentile barrier was a different thing: the balustrade (*soreg*) in the courts, which Eph 2:14 echoes as the "dividing wall".
  - Set side by side, the two sentences make the curtain sound like the Gentile barrier.
  - That also weakens the gospel point: everyone, Jew and Gentile, was an outsider to God's presence, and Christ's blood opened the way for all (Heb 10:19-20). The same death also broke down the wall between Jew and Gentile (Eph 2:14).
- **Fix (zh):** 「圣殿里那道幔子隔开了至圣所，除了大祭司一年一次，连以色列人也不能进去（来9:7）；外邦人更被拦在外院，连里面的院子都不能进。幔子是从上到下裂开的，是神自己动手拆的：那位被弃绝的儿子用他的死，为所有站在外面的人开了一条进到神面前的路（来10:19-20），也拆毁了犹太人和外邦人中间隔断的墙（弗2:14）。从此……」
- **Fix (en):** "That curtain shut off the Most Holy Place from everyone, Israel too, except the high priest once a year (Heb 9:7); and Gentiles were kept further out still, barred even from the inner courts. It was torn from top to bottom: God himself tore it. By his death the rejected Son opened a way into God's presence for all who stood outside (Heb 10:19–20), and broke down the wall between Jew and Gentile (Eph 2:14). From then on…"
- **Note:** This also makes the substitution a little plainer (by his blood) without the retired formulas. If the brief's 06-07 note on 27:39-46 matters here: 27:51 is outside that range, so the entry is allowed.

**15-S1 — should-fix (factual).** Chapter overview and 深读 15:10-20 §2.
- **The sentences:**
  - ::zh (overview): 「只有马太记载的，有15:12-14」
  - ::zh (§2): 「下面三节只有马太记载」
  - ::en (overview): "found only in Matthew are 15:12–14"
  - ::en (§2): "The next three verses are found only in Matthew."
- **Problem:** 15:14b's proverb has a parallel in Luke 6:39 ("Can a blind man lead a blind man? Will they not both fall into a pit?").
- **Fix (zh):** 「15:12-14这一段只有马太记载（瞎子领瞎子的话，路加在另一个场合也有，路6:39）」
- **Fix (en):** "This exchange (15:12–14) is found only in Matthew, though the blind-leading-the-blind saying also appears in another setting in Luke 6:39."
- **Optional:** in §2 add that 「拔出来」 / "rooted up" is the same verb as in 13:29 (ἐκριζόω). It strengthens the drafter's link.

**15-S2 — should-fix (stated too flatly).** Section 深读 15:21-28 §1.
- **The sentences:**
  - ::zh: 「马太的时候已经没有迦南这个民族了」
  - ::en: "By Matthew's day there was no Canaanite nation"
- **Problem:** The name was archaic, but Phoenicians still sometimes called themselves Canaanites. A Phoenician coin legend names Laodicea "in Canaan", and Augustine reports that Punic-speaking country people in North Africa still called themselves *Chanani*.
- **Fix (zh):** 「『迦南人』在马太的时候已是古老的称呼（虽然腓尼基人有时仍这样自称）」
- **Fix (en):** "By Matthew's day 'Canaanite' was an old-fashioned name (though Phoenicians still sometimes used it of themselves)"

**15-S3 — should-fix (lexical overreach).** Section 深读 15:29-39 §2.
- **The sentences:**
  - ::zh: 「这一次是七个较大的「筐子」」
  - ::en: "this time seven larger ones"
- **Problem:** The size difference between κόφινος and σπυρίς is debated. A σπυρίς could be large (Acts 9:25), but "larger" is not secure. The firm point is that Jesus keeps the two words distinct (16:9-10).
- **Fix (zh):** 「第一次是十二个『篮子』，这一次是七个『筐子』，原文用的是两个不同的词（*kophinos*、*spyris*；保罗从城墙上被缒下去，用的就是后一种筐子，徒9:25）」
- **Fix (en):** "the first time twelve *kophinoi*, this time seven *spyrides*, a different word (the kind of basket used to lower Paul from the wall, Acts 9:25)"

**15-C1 — consider.** Section 深读 15:1-9 §3: "Matthew does not despise tradition (13:52)."
- **Problem:** 13:52 is about old and new treasure, not the elders' tradition.
- **Fix:** A closer support is 23:2-3 ("do and observe whatever they tell you") or 23:23 ("without neglecting the others"). Write （23:2-3） / (23:2–3), or both.

**15-C2 — consider.** Section 深读 15:21-28 §3. The reading "grant her request" for ἀπόλυσον is fair as hedged. You could add 「有些解经家认为」 / "some commentators take it" so it is not read as the draft's own conclusion.

**15-C3 — consider (precision).** Section 深读 15:21-28 §2: "Matthew distinguishes demon possession from illness, listing … separately (4:24)."
- **Problem:** Matthew does list them separately here, but in 17:15-18 the two overlap.
- **Fix (en):** "Matthew does not treat every illness as demonic; he lists them separately (4:24)."
- **Fix (zh):** 「马太并没有把一切疾病都当作鬼附，他把……分开来列（4:24）」
- **Note:** The pastoral sentence that follows should stay exactly as it is.

**15-C4 — consider.** Section 深读 15:21-28 §5, the "Testing her" bullet. Name the homily: 屈梭多模《马太福音讲道集》第52篇 / Chrysostom, *Homilies on Matthew* 52. Optional.

**15-C5 — consider.** Section 深读 15:10-20 §3: "the sixth to the ninth commandments".
- **Fix:** Add 「（照多数更正教会的算法）」 / "(in the numbering most Protestants use)". 15:4's "fifth commandment" carries the same caveat; one qualifier at its first mention covers both.

**15-C6 — consider (strengthening the answer).** Section 深读 15:21-28 §5, the paragraph answering "learned to drop prejudice". Add one clause: 15:24 says "I was sent". The limit is the Father's order of mission, which Jesus obeys, not a prejudice of his own; it opens to all nations after the resurrection (28:19).
- **Fix (zh):** 「『我奉差遣』说明这个次序是父的差遣，不是他个人的成见」
- **Note:** Mind the 出 trap from 15-M1 if 28:19 is added.

**15-C7 — consider.** Section 深读 15:21-28 §6: 「被耶稣称赞信心大的是两个外邦人」 / "the two people Jesus praises for great faith".
- **Problem:** 8:10 says "such faith", not "great faith".
- **Fix (en):** "the two people whose faith Jesus singles out for praise are Gentiles: this mother ('great is your faith') and the centurion ('with no one in Israel have I found such faith', 8:10)."
- **Fix (zh):** 「被耶稣特别称赞信心的，是两个外邦人：这个母亲（「你的信心是大的」）和那个百夫长（「这么大的信心」，8:10）」
- **Note:** The CUV 8:10 「这么大的信心」 helps the zh here.

**15-C8 — consider (the object of faith in the meditation).** Section 默想 / Meditation, the last two paragraphs.
- **Problem:** 霍阿姨 prays 「主啊，帮助我」 "not knowing … whom she was talking to". The ending then sets the Canaanite woman's "great faith" beside her. The draft is careful not to declare 霍阿姨's faith great, but a reader could take any desperate prayer to be saving faith. The Canaanite woman knew whom she was addressing: "Lord, Son of David".
- **Fix:** One clause in the Monday stairwell scene, where the older cleaner tells her who this Lord is, would give the prayer its object without preaching at her. For example: 「大姐说：『她喊的那一位，就是为我们这些外人死在十字架上的耶稣。』」

---

## Trimming suggestions for 15 (about 2 KB; none affect doctrine)

- **深读 15:10-20 §4.** Cut the two bullets to one sentence each, and keep the "Either way … 15:11" line and the Mark 7 pointer.
- **深读 15:1-9 §1.** Drop the second clause about Mark explaining handwashing (keep "Matthew does not explain"), since 00 already makes the point.
- **深读 15:29-39 §1.** Shorten the Isa 35:5-6 quotation to the first clause.
- **Meditation.** Shorten the registration-desk paragraph slightly. The volunteer's added 「这种事也要多祷告」 / "you should pray a lot" can go if needed. Keep the care paragraph and the corrected cross paragraph whole.

For 14, if trimming is needed, the 14:34-36 section's 要点 largely repeats §1-2.

---

## Sound and to keep

**Chapter 14**
- 14:5 read alongside Mark 6:20, with Josephus' political motive.
- The tetrarch/king observation.
- 「拿过来给我」 with Elisha.
- "Besides women and children".
- Job 9:8, Ps 77:19 and Ps 107:29 for the deity of the one who walks on the sea, with *egō eimi* held back carefully.
- The order "takes hold, then rebukes" (14:31).
- "Not a diagnosis of everyone who is afraid".
- διστάζω only at 14:31 and 28:17.
- Both readings of Mark 6:52 given evenly.
- "Out of the boat" self-help preaching answered by 4:6-7.

**Chapter 15**
- 「神说」 against 「摩西说」.
- The Isa 29:13 LXX point.
- The vice list mapped onto the commandments.
- Fair options on Mark 7:19b.
- The 4:24 caution against calling illness demonic.
- προσκυνέω linking 14:33 and 15:25.
- "Their masters' table".
- Three readings of Jesus' answer, with Chrysostom and Calvin correctly attributed.
- A sound Christological answer to the "learned prejudice" reading (Luke 2:52 with Heb 4:15).
- Isa 35 and Isa 25:6 for the mountain.

**Meditations**
- 14's Rom 5:7-8 cross entry and worship before the fear is gone.
- 15's gentle handling of the church's "come first".
- Complete care lines in both.
- No promise of healing in either.

**Verdict:** ready after must-fix items (14-M1; 15-M1, 15-M2). The should-fix items (14-S1; 15-S1, 15-S2, 15-S3) are also recommended before publishing, along with the trim of 15.

## Applied (reviser)

**14-M1** applied. 「原文是同一个副词的两种形式（*euthys*、*eutheōs*）」 / "two forms of the same Greek adverb".

**14-S1** applied as written. The zh sentence now also carries 「不是自己决定要在水上走」, and the old 许多人认为 sentence is gone.

**14-C1** applied. Added 「马太自己也写出希律的矛盾：「王便忧愁」（14:9）。」

**14-C2** applied: 王下4:42-44.

**14-C3** skipped, for space.

**14-C4** applied: 「许多人认为马太的读者会想到」.

**14-C5** applied. The hotline and 120 are added in zh and en.

**14-C6** applied: 民15:38-39.

**15-M1** applied: 「预先显出了28:19所说的「万民」」. No other bare reference after 出 remains.

**15-M2** applied as written. That adds 来9:7, 来10:19-20 and 弗2:14.

**15-S1** applied:
- §2 carries the full fix with 路6:39.
- The overview now says 15:12-13.

**15-S2** applied as written (zh: 「马太有意用这个名字」, to avoid repeating 古老).

**15-S3** applied as written.

**15-C1** applied: 23:2-3 replaces 13:52.

**15-C2** skipped (optional).

**15-C3** applied. The pastoral sentence is unchanged.

**15-C4** skipped (optional).

**15-C5** applied once, at the first mention of the fifth commandment (15:4): 「（照多数更正教会的算法）」 / "(in the numbering most Protestants use)".

**15-C6** applied: 「「我奉差遣」说明这个次序是父的差遣，不是他个人的成见，到复活以后才向万民敞开（28:19）。」

**15-C7** applied as written.

**15-C8** applied. It is one line from the older cleaner: 「大姐说：「她喊的那一位，就是为我们这些外人死在十字架上的耶稣。」」 The later prayer line now reads 「她想起大姐说的那一位」, replacing 「也不知道该对谁说」.

**Trims in 15:** the reviewer's list, plus the shorter point lines for 15:1-9, 15:21-28 and 15:29-39, and the two dropped sentences in 15:21-28 §2 and 15:29-39 §2.

**Trims in 14:** the 14:34-36 point line, the 16:14 sentence, two point-line opening clauses, and the Mark 6 shepherd pointer.

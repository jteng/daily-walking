# Matthew 18–19 theology review

**Verdicts**
- **18:** ready after its must-fix item. 1 must-fix, 2 should-fix, 6 consider.
- **19:** ready. 0 must-fix, 1 should-fix, 5 consider.

Neither chapter has a doctrinal error. These all hold:
- **Grace before demand.** In 18, "the order is that the master forgave first", and 18:35 is read as a warning and as the fruit of forgiveness, not as merit. In 19, salvation is "God's work from beginning to end" (19:26), and the step comes after Rom 8:3.
- **Substitution is plain in both meditations.**
  - 18 uses Col 2:14: the record of debt "nailed to the one who bore it in our place".
  - 19 uses Rom 8:3: "on the cross he became the offering for sin … in place of divided hearts".
- **Christ's deity.** 18:20 "Jesus puts himself in the place of God's presence" (the Shekhinah saying in *Avot*). 19 identifies Jesus with the "one who is good", and does so in the meditation, not as exegesis of 19:17.
- **Safeguarding in 18.** It is required in full, and it is present in full (see answer 12).

Files: /home/user/daily-walking/plans/books/matthew/18.md and /home/user/daily-walking/plans/books/matthew/19.md (commit a55f9f1).

I edited no content files. I built once to run the tests, then restored plans/books.json with `git checkout`. The working tree now shows `plans/books/matthew/14.md` modified. That is the coordinator's change, not mine.

**Checks run**
- **`check_cuv_quotes.py`.** The only flags are dialogue, prayers, and proverbs in quotation marks (「家丑不可外扬」, 「快点饶恕」, 「还没有成家」).
- **`bible_lookup.py`.** I checked every cited verse, about 110 in all. All point where the drafts say. Every CUV and ESV quotation matches, including:
  - Col 2:13-14, Rom 8:3, Rom 12:19 and 13:4
  - 1 Cor 5:11-13 and 7:7
  - 2 Thess 3:14-15
  - Deut 19:15, Gen 4:24 and 18:14, Job 42:2
  - Titus 3:5, Acts 3:21, Rev 21:12 and 14
  - Mark 10:15, 19, 21, 30, and Luke 15:4 and 18:22
- **`verse_refs.add_book_to_refs`.** I ran it on every line of both files. Every reference resolves to the intended book (参加6:1 is Galatians; 帖后3:15; 启21:12、14). There are no traps.
- **Build and tests.** `build_book_plan.py` reported 280 entries, and `pytest` passed 37 tests. books.json is restored.
- **Size.** 18 is 36.3 KB and 19 is 34.8 KB. 18 is slightly over target.

---

## Answers to the drafter's questions

1. **Fourth discourse; the link to 17:27.**
   - The fourth discourse closes at 19:1: correct.
   - The link to 17:27 is good, and stronger than the draft says. It is the same verb: σκανδαλίσωμεν at 17:27 and σκανδαλίσῃ at 18:6 (18-C1).
2. **18:3-4, and the child's status.**
   - The claim that "turn" and 18:4 are Matthew's own is correct and precisely worded. 18:3 as a whole has a parallel in Mark 10:15 and Luke 18:17, which receive the kingdom "like a child".
   - "Low status, not innocence" is sound.
3. **「小子」 = disciples.** Correct: 10:42; 18:6, 10, 14. 10:42 explicitly adds "because he is a disciple".
4. **18:8-9 and 18:6.**
   - Calling 18:8-9 hyperbole is sound.
   - The sentence "Here what causes stumbling includes … actions that make others stumble" stretches 18:8-9, where it is your own hand that trips you (18-C2).
   - Applying 18:6 to abusers and to cover-ups is a fair application. Abuse wrecks the faith of little ones.
5. **18:10 "angels."** The three options are fair.
   - CCC 336 is right: "Beside each believer stands an angel as protector and shepherd" (Basil), with Matt 18:10 in its footnote.
   - The departed-spirits reading is a real minority view. B. B. Warfield argued for it, as I recall, so leave it unnamed.
   - "Court language" for "see the face" is apt (cf. 2 Kgs 25:19).
6. **18:11.** Correct. It is absent from the CUV XML and the ESV, many printed CUV editions carry it, and it was taken from Luke 19:10. The draft does not quote it.
7. **Luke 15 and Matthew 18.** Correct. Luke's audience is the critics (15:2) and the sheep is ἀπολωλός, "lost". In Matthew the audience is the disciples and the sheep "went astray" (πλανηθῇ). "Perish" (ἀπόληται) in 18:14 is the Father's will, so the draft's link is right.
8. **"Against you" at 18:15.** εἰς σέ is absent from ℵ B f1 and some Coptic. NA28 brackets it. As I recall, the ESV does footnote "Some manuscripts lack *against you*". Keep it.
9. **「像外邦人和税吏」.**
   - 1 Cor 5:11-13 and 9:10-13 are apt.
   - 2 Thess 3:15 fits, because 3:14 is also a withdrawal of fellowship.
   - The phrase "the author of this book was himself 'Matthew the tax collector'" asserts authorship that 00 hedges (18-S2).
10. **18:18 pointing back to 16.** Fine. 16.md §3-4 sets out the readings.
11. **18:19-20 and *Avot*.**
    - The discipline-context reading is sound and properly hedged: "that is not wrong" for prayer meetings. πρᾶγμα in 18:19 can mean a legal "matter", which supports it.
    - The saying of R. Hananiah ben Teradion ("two who sit together and words of Torah pass between them, the Shekhinah rests among them") is *Avot* 3.2 in Danby and in Sefaria. Some printed editions number it 3.3, so adding 「（有些版本作3.3）」 / "(3.3 in some editions)" is optional.
12. **Safeguarding.** It is complete against the brief's checklist:
    - abuse and crime are never a private 18:15 matter;
    - the victim never has to face the abuser;
    - report to police and courts, with Rom 13:4;
    - no private handling and no hiding for face (家丑不可外扬);
    - a power imbalance changes the steps;
    - in §5 of 18:21-35, forgiveness is not reconciliation, does not withdraw a report or suit, and does not restore office or access, and the church must not pressure.

    One addition is optional (18-C4).
13. **77 or 490.**
    - The Greek ἑβδομηκοντάκις ἑπτά is identical to LXX Gen 4:24, where the Hebrew means 77. Correct.
    - The ESV claim needs fixing (18-M1). The project's ESV XML prints "seventy times seven" in the text and carries no footnotes.
    - As I recall, the published ESV prints "seventy-seven times" in the text with "Or *seventy times seven*" in the footnote. That is the opposite of the zh (「正文作七十个七次，小注作七十七次」), and the en ("seventy-seven (the ESV's footnote)") is also doubtful.
14. **Talents and denarii.** Correct.
    - One talent is about 6,000 denarii, so ten thousand talents is about 60 million denarii.
    - μύριοι is the largest Greek number word, and the talent the largest monetary unit.
    - A hundred denarii is about 100 working days, so "three or four months" is fair.
    - The CUV turns the sums into 「一千万银子」 and 「十两银子」 (18:24, 28), and the draft says so accurately.
15. **18:35.** Sound: a warning and fruit, not merit, and 18:34 is not softened. "The warning is real, for disciples too" is right.
16. **What forgiveness is not; Rom 12:19 with 13:4.** Well chosen. Rom 13:4 itself calls the magistrate "an avenger who carries out God's wrath" (CUV 「伸冤的」), so the two verses fit together exactly. The meditation slips against this pairing (18-S1).
17. **Medical injury in mainland China.** Stated accurately and generally:
    - A court-entrusted 医疗损害鉴定 (medical-injury assessment) decides fault.
    - Under the Civil Code (art. 1218), the medical institution bears liability for its staff's fault.
    - So the family sues the hospital, not the surgeon personally.

    That fact also strengthens the 1 Cor 6 answer (18-C5).
18. **「无论什么缘故」; 14:3-4.** Correct. κατὰ πᾶσαν αἰτίαν is Matthew's alone and matches the Hillel/Shammai dispute (m. Gittin 9.10). "Beyond the Jordan", that is Perea, was Antipas's territory, and 14:3-4 is right.
19. **"Commanded" vs "allowed"; Deut 24:1-4.** Correct (19:7-8), and Deut 24:1-4 is rightly read as regulation, not command.
20. **19:9b.** Correct. The CUV prints the clause and the ESV text lacks it. The clause is in B C* W and others, but the committee judged it assimilated from 5:32 (Metzger). The four readings of *porneia* are in 05.md §4, so that pointer holds.
21. **Origen and singleness.** Eusebius, *HE* 6.8.1-3, is correct. Origen himself later rejected the literal reading (*Comm. Matt.* 15.1-3), so "the church has always regarded that as a misunderstanding" is fair. Singleness as a gift (1 Cor 7:7), neither higher nor lower, with no pressure either way: sound.
22. **19:16-17.** Correct. The CUV follows the earlier text (ℵ B D L); the KJV's "Good Master … Why callest thou me good?" follows the Byzantine text, which assimilates to Mark. "Many think" is properly hedged.
23. **「又当爱人如己」.** Correct: it is only in Matthew (Mark 10:19 adds "Do not defraud"). It is true that the first table and "covet" are not listed. "The word that follows touches exactly those two places" is interpretive, and "many notice" is the right hedge.
24. **「少年人」 and 「还缺少什么」.** Both correct: νεανίσκος at 19:20, 22, and Luke 18:18 has ἄρχων. Only Matthew has the man ask; in Mark 10:21 and Luke 18:22 Jesus says "You lack one thing".
25. **τέλειος, counsels and diagnosis.**
    - τέλειος matches 5:48: correct.
    - The Catholic view is stated fairly. CCC 1973-1974 is accurate, and Aquinas' *ST* I-II q.108 a.4 is the counsels article.
    - Calvin (*Harmony*, on 19:21) does reject a two-tier reading and treats the command as a test fitted to this man. Carson (EBC) takes the same line.
    - The two readings are presented evenly.
26. **The elephant and the needle-gate.** b. Berakhot 55b is correct; also b. Bava Metzia 38b. Calling the needle-gate story late and unsupported is correct, and the point about the next verse is well made.
27. **Gen 18:14, Job 42:2, Joseph of Arimathea.** Gen 18:14 and Job 42:2 are apt echoes. 27:57's 「一个财主」 is a fine closing proof that God does what man cannot.
28. **παλιγγενεσία.** Correct: Matt 19:28 and Titus 3:5 only. Both options on "judging" are fair, though "Governing (many)" against "Judging (some)" is uneven only if names are added. Optional: Luke 22:30 is the parallel.
29. **19:30 and 20:16 as a frame.** Correct, and widely noted; the order is reversed at 20:16.

**Pastoral safety**
- **18 (龚姊妹).** Safe, with one correction (18-S1).
  - The lawsuit is affirmed as lawful and right.
  - "Forgiveness does not mean dropping the suit."
  - The elder's misuse of 1 Cor 6 is answered.
  - She has no obligation to meet him ("that is her freedom"). When she chooses to meet him, it is once, with her husband, and with no claim of reconciliation or future contact.
  - Her hatred is named as her sin without shrinking his wrong ("the parable does not say a hundred denarii is a trifle").
  - Col 2:14 is apt, since the χειρόγραφον is a certificate of debt and so matches the parable.
  - For the application reviewer: the surgeon's in-person apology is near the brief's "no in-person apology endings" rule. It is not the ending (the ending is 18:27), so theologically it is fine.
- **19 (翁弟兄).** Safe.
  - Not "sell all", and stated twice.
  - "Money itself is not sin."
  - The step comes after Rom 8:3 and is not for "earning eternal life".
  - The step is love of neighbour and honour of his father (cf. 15:4-6).
  - No prosperity promise. He sells at a loss.
  - The ending looks to Christ, not to his resolve.

---

## Chapter 18 findings

**18-M1 — must-fix (factual: ESV text and footnote).** Section 深读 18:21-35 §1.
- **The sentences:**
  - zh: 「（英文标准版正文作七十个七次，小注作七十七次）」
  - en: "The Greek number can be read as seventy-seven (the ESV's footnote) or as four hundred and ninety."
- **Problem:** The project's ESV XML prints "seventy times seven" in the text and carries no footnotes, so neither claim can be checked against it. As I recall, the published ESV reads "seventy-seven times" in the text, with "Or *seventy times seven*" as the footnote. Either way, the draft states as fact something it cannot support.
- **Fix (zh):** delete the parenthesis, or write 「（英文译本有的作七十七次，有的作七十个七次）」.
- **Fix (en):** "The Greek number can be read as seventy-seven or as four hundred and ninety (English versions differ)."

**18-S1 — should-fix (doctrinal nuance: handing vengeance to God is not sin).** Section 默想 / Meditation.
- **The sentences:**
  - zh: 「有时她祷告，最后一句就是：『主啊，你要替我们报应他。』」 and later 「我不再求神报应你了」 and 「想起那句『你要替我们报应他』，才发现自己也伸出了手」.
  - en: "Lord, you must pay him back for us" … "I am no longer asking God to pay you back."
- **Problem:** Rom 12:19, which the body itself cites, tells believers to *leave* vengeance to God, and the Psalms and Rev 6:10 pray for God's justice. Asking God to judge is not her sin. Her sin is the hatred: wishing his ruin and cursing him in her heart. As written, the meditation can teach readers that entrusting injustice to God is the same as the unforgiving servant's grip, and it clashes with §5 ("leaving vengeance to God").
- **Fix:** make her prayer and her renunciation about his ruin, not about God's justice.
  - Her prayer, zh: 「主啊，叫他身败名裂」
  - Her prayer, en: "Lord, ruin him"
  - What she gives up, zh: 「我不再求神叫你身败名裂了。公道的事，我交给法院，也交给主。」
  - What she gives up, en: "I am no longer asking God to ruin you. Justice I leave to the court, and to the Lord."
  - Adjust the "she too had reached out her hand" sentence to match.

**18-S2 — should-fix (consistency with 00 on authorship).** Section 深读 18:15-20 §2.
- **The sentences:**
  - zh: 「这卷书的作者自己就是『税吏马太』（10:3）」
  - en: "the author of this book was himself 'Matthew the tax collector' (10:3)"
- **Problem:** 00 leaves authorship open. Earlier reviews flagged the same issue in 10 (10-C1).
- **Fix (zh):** 「这卷书所归名的使徒，正是『税吏马太』（10:3）」
- **Fix (en):** "the apostle whose name this book bears was 'Matthew the tax collector' (10:3)"

**18-C1 — consider.** Section 本章脉络. Strengthen the 17:27 link by noting that it is the same Greek verb.
- **Fix (zh):** 「『触犯』和18:6的『跌倒』原文是同一个词」
- **Fix (en):** "'give offense' (17:27) and 'cause to sin' (18:6) are the same Greek verb"

**18-C2 — consider (overreading).** Section 深读 18:1-9 §3.
- **The sentences:**
  - zh: 「在这里，叫人跌倒的不只是自己的罪，也包括使别人跌倒的行为。」
  - en: "Here what causes stumbling includes not only one's own sin but also actions that make others stumble."
- **Problem:** In 18:8-9 it is "your hand" that causes *you* to sin.
- **Fix (zh):** 「放在18:6-7后面，许多人认为这里也提醒门徒：自己身上会绊倒别人的东西，同样要严肃对付。」
- **Fix (en):** "Placed right after 18:6–7, many take it to warn disciples that whatever in them trips others must be dealt with just as seriously."

**18-C3 — consider.** Section 深读 18:15-20 §4. Optionally add 「（有些版本作3.3）」 / "(3.3 in some editions)" after *Avot* 3.2.

**18-C4 — consider (safeguarding addition).** Section 深读 18:15-20 §5, the "Report to the police" bullet. For child abuse, add a clause saying church workers who learn of it should report it themselves, rather than leaving the child or family to do so. Mainland China has had a mandatory-reporting system for those in contact with minors since 2020. Optional, but it closes a real gap.
- **Fix (zh):** 「涉及儿童的，知情的教会同工应当自己报警，不要把这件事留给孩子或家人。」

**18-C5 — consider (strengthen the 1 Cor 6 answer).** Section 默想 / Meditation, the "said plainly first" paragraph.
- **Add the fact that the family sues the hospital,** which bears liability by law, not their brother personally. That makes it clearly not the brother-against-brother case of 1 Cor 6:1-8.
  - zh: 「何况被告是医院，不是这位弟兄本人」
  - en: "besides, the defendant is the hospital, not the brother himself"
- **Address 1 Cor 6:7** ("Why not rather suffer wrong?"), since a careful reader will raise it. Paul's call to suffer wrong concerns one's own rights in petty disputes. It does not require a family to give up the means of a disabled father's lifelong care.

**18-C6 — consider.** Section 默想 / Meditation, the Col 2:14 sentence. The ESV words "God forgave us all our trespasses" are from 2:13, so cite (Col 2:13–14) in en. The zh quotes only 2:14, so 西2:14 is fine there.

---

## Chapter 19 findings

**19-S1 — should-fix (precision).** Section 深读 19:13-22 §3.
- **The sentences:**
  - zh: 「耶稣列出的诫命是十诫的后半」
  - en: "The commandments Jesus lists come from the second half of the Ten"
- **Problem:** True of the five commandments taken from the Ten, but "Love your neighbor" (Lev 19:18) is also on the list. The draft then says it is added, so the list is not purely "the second half of the Ten". The fix is small.
- **Fix (en):** "Five of the commandments Jesus lists come from the second table of the Ten …; only Matthew adds …"
- **Fix (zh):** 「耶稣列出的五条出自十诫的后半……」

**19-C1 — consider.** Section 深读 19:23-30 §3. The options on "judging" are labelled "many" against "some". If names are wanted, France takes "governing"/"ruling". Luke 22:30 is the parallel. Optional.

**19-C2 — consider.** Section 深读 19:1-12 §6: 「后来的教会一直认为这是误解」 / "the church has always regarded that as a misunderstanding". You could add that Origen later rejected the literal reading himself (*Commentary on Matthew* 15.1-3), and that the Council of Nicaea (canon 1) barred self-made eunuchs from the clergy. That supports "always". Optional.

**19-C3 — consider.** Section 深读 19:1-12 §1. "The second [Shammai] held the grounds limited to sexual misconduct" is fair. You could cite m. Gittin 9.10 for the debate. Optional.

**19-C4 — consider (wording in the meditation).** Section 默想 / Meditation.
- **The sentences:**
  - zh: 「他是那位『只有一位是善的』神，成了人」
  - en: "He is the God of whom it is said, 'There is only one who is good,' become man."
- **Problem:** The doctrine is true, but it can read as exegesis of 19:17, which the body rightly does not claim.
- **Fix (en):** "The only One who is good came to us himself, as man."
- **Fix (zh):** 「那位独一的良善者，亲自成了人来到我们中间」

**19-C5 — consider.** Section 深读 19:23-30 §4. "This is not a return on investment" is good. Matthew lacks Mark's "now in this time" (Mark 10:30), so the hundredfold is less tied to this life than in Mark. That supports the anti-prosperity point. Optional.

---

## Sound and to keep

**Chapter 18**
- The discourse's order (humility, not causing stumbling, seeking the stray, discipline, forgiveness) and its reading: discipline aims to "gain your brother".
- The child as low status, not innocence.
- 「小子」 as disciples.
- Three fair readings of "angels" (CCC 336 correct).
- The 18:11 note.
- Luke 15 / Matthew 18 (lost / went astray).
- 18:15 "against you" and the steps tied to Deut 19:15.
- "As a Gentile and a tax collector" read through 9:10-13.
- 18:19-20 in the discipline setting, with the *Avot* Shekhinah saying and Immanuel.
- The safeguarding section, complete.
- 77 / LXX Gen 4:24.
- Accurate talent and denarius arithmetic.
- 18:35 as warning and fruit, not merit.
- The "forgiveness is not" list with Rom 12:19 and 13:4.
- In the meditation: the lawful suit, the freedom not to meet him, hatred named as sin, and Col 2:14 as the cross.

**Chapter 19**
- 「无论什么缘故」 and Hillel/Shammai.
- "Command" vs "allow".
- The safety paragraph on not staying in danger.
- 19:9b explained correctly.
- Singleness as a gift without rank or pressure.
- Origen.
- The 19:16-17 textual note.
- Matthew's additions (love of neighbour, 「少年人」, the man's own question).
- Counsels and diagnosis set out evenly (Aquinas, CCC 1973-1974; Calvin, Carson).
- The needle-gate myth answered.
- 19:26 with Gen 18:14 and Job 42:2.
- *palingenesia*.
- The 19:30/20:16 frame.
- The meditation's gospel-then-step order with Rom 8:3, and no "sell all".

**Verdict:** 18 ready after its must-fix item (18-M1), with 18-S1 and 18-S2 strongly recommended. 19 ready, with 19-S1 recommended.

---

## Applied (reviser)

**Chapter 18** (36,430 B). Every change was made in both zh and en.
- **M1:** 七十个七次 can be read as 77 or as 490, and English versions differ.
- **S1:** her prayer is now 「主啊，叫他身败名裂」 / "Lord, ruin him". Every echo is adjusted: the recognition scene, and the garden line 「我不再求神叫你身败名裂了。公道的事，我交给法院，也交给主。」. She renounces wishing his ruin, not God's justice. No 报应 / "pay back" wording remains.
- **S2:** 「这卷书所归名的使徒，正是『税吏马太』（10:3）」.
- **C1:** same Greek verb, 17:27 / 18:6, in 本章脉络.
- **C2:** the §3 overreading is softened to 「许多人认为这里也提醒门徒……」.
- **C3:** 《密西拿·先贤篇》3.2 (3.3 in some editions).
- **C4:** added after Rom 13:4: 「涉及儿童的，知情的教会同工应当自己报警，不要把这件事留给孩子或家人。」. No mainland-law specifics.
- **C5:** added the hospital-as-defendant clause, plus one line on 1 Cor 6:7: it is about one's own rights in petty matters, not a disabled father's lifelong care.
- **C6:** en cites Col 2:13–14.
- **Also, for the new brief notes:**
  - The final paragraph is rewritten as a scene: the ward window, then the master's compassion (18:27). This removes the 可是 + verse shape.
  - The 「不必先……才能」 sentence becomes 「这个次序是神定的：先是神免了她的债，然后才轮到她松开手」.
  - The surgeon's apology is left as it was, for the application reviewer.
- **Trims to offset the additions:**
  - the Mark 9 clause;
  - 「许多人留意到」 in 本章脉络;
  - the ESV footnote remark at 18:15;
  - the 18:11 tail;
  - the 18:15 "not to vent" sentence;
  - the 18:26 promise clause;
  - two 要点 lines;
  - the 18:10 summary.

**Chapter 19** (35,490 B). Every change was made in both zh and en.
- **S1:** 「耶稣列出的五条出自十诫的后半」 / "Five of the commandments … second table of the Ten".
- **C2:** Origen later rejected the literal reading himself (*Comm. Matt.* 15.1–3), and Nicaea canon 1 barred self-made eunuchs from the clergy.
- **C3:** 《密西拿·离婚书篇》9.10 / *m. Gittin* 9.10.
- **C4:** 「那位独一的良善者，亲自成了人来到我们中间」 / "The only One who is good came to us himself, as man."
- **C1 (partial):** added the Luke 22:30 parallel. France is not named, which keeps the many/some hedging.
- **C5:** Matthew lacks Mark's "now in this time", so the hundredfold is not tied to this life alone.
- **Checked against the new brief notes:**
  - The ending is Christ's own words (19:26).
  - There is no 「两千年前」 and no "does not wait" move.
  - The surgery booking is one phone call, not a clinic scene.

**Checks:**
- check_cuv_quotes: only dialogue and slogans are flagged.
- The build passes, and the new references resolve correctly.
- pytest: 37 passed.
- plans/books.json is restored.

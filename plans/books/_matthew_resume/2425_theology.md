# Matthew 24–25 theology review

**Verdicts**
- **24:** ready after its should-fix items. 0 must-fix, 3 should-fix, 4 consider.
- **25:** ready. 0 must-fix, 1 should-fix, 5 consider.

Neither chapter has a doctrinal error. These all hold:
- **Substitution is explicit in both meditations.**
  - 24 quotes 1 John 4:10: 「差他的儿子为我们的罪作了挽回祭」 / "the propitiation for our sins".
  - 25 quotes Gal 3:13-14: 「基督既为我们受了咒诅」, glossed as "took the curse on himself so that blessing would come to the undeserving".
- **Grace before demand.**
  - 24: she prays "you saw through me and still loved me" before the invitation.
  - 25: "Brother Yi had never received grace because he deserved it", and 「那碗面换不来什么」.
- **Works and grace in 25:31-46.** This is handled well, and as the Reformed position: works are evidence, not ground (§3).
- **Christ's deity.** It is kept at 24:36, which points back to Mark 13. 24:35 「我的话」 against Isa 40:8 is a good Christological point.
- **Historic orthodoxy on 25:46.** The historic view (eternal and conscious) is clearly stated as the church's majority position, and the labels match Mark 09.
- **Eastern Lightning.** It is described accurately, and the advice is sound.

Files: /home/user/daily-walking/plans/books/matthew/24.md and /home/user/daily-walking/plans/books/matthew/25.md (commit bf5cc42). I edited no files. I built once, then restored as instructed, and `git status` is clean.

**Checks run**
- **`check_cuv_quotes.py`.** Both files flag only dialogue, prayers and slogans. 25 also flags three glosses in 「」 (see 25-C5).
- **`bible_lookup.py`.** I checked every quotation, about 90 verses. All CUV and ESV quotations match, including:
  - Matt 24:3-51, 25:1-46, 26:2, 21, 50, 16:27;
  - Acts 1:7, Col 1:6, Rom 1:8, Isa 40:8, 1 John 4:10, 1 John 3:17, 1 Pet 4:10, Prov 19:17, Gal 6:10, Gal 3:13-14 (the ellipsis is correctly placed), Eph 2:8-10.
- **The identical praise.** 25:21 and 25:23 are word for word the same in the CUV and the ESV, as the draft says.
- **`verse_refs.add_book_to_refs`.** I ran it on every line. Every reference resolves to the intended book (可13:4；路21:7; 西1:6；参罗1:8; 参启1:7；徒1:11; 约一4:10; 参徒9:4-5; 加3:13-14). There are no traps.
- **Build and tests.** `build_book_plan.py` reported 290 entries, and `pytest` passed 38 tests. The build outputs are restored.
- **Size.** 24 is 36.1 KB, under the 36.4 KB limit, but the fixes below should be net-neutral; 25 is 35.1 KB.

---

## Answers to the drafter's questions

**Attributions on 24**
1. **France and Wright.**
   - Correct for France (NICNT, 2007): εὐθέως ("immediately"), Dan 7:13 as coming *to* the Ancient of Days, the angels as messengers, and vindication around AD 70.
   - France takes 24:36ff (and 25:31) as the future parousia, so "Both still believe Christ will return in person" is right for him.
   - Wright (*Jesus and the Victory of God*) is similar, and he affirms a future personal return elsewhere (*Surprised by Hope*). Correct.
2. **Carson, "most", and foreshortening.**
   - "Carson and most" for the future return in 24:29-31 is fair.
   - "Carson takes 'immediately' as prophetic foreshortening" is, I believe, not his view (24-S1).
3. **Carson on 24:34.** Correct as far as I can confirm (EBC): "all these things" means 24:4-28, fulfilled within that generation, and 24:36 turns to "that day". France differs as the draft says.
4. **Scofield.** Correct. The 1909/1917 note on 24:34 gives *genea* the primary sense "race, kind, family" and reads it as the preservation of Israel. The same note also allows "the generation that sees the signs", so 「提出过」 is fair.
5. **Walvoord, and Bock on Luke.** Both fine: Walvoord (*Matthew: Thy Kingdom Come*) and Bock (BECNT, Luke 21:32) take it as the generation that sees the end-time signs.
6. **Even-handedness.** Good overall. 24:21 sets out the three readings symmetrically. 24:29-31 has two readings, with names on both sides. The near-and-far reading is folded into the second option; that is acceptable, since Luke 21 holds the full treatment. "Most" for the future reading is defensible.

**Date-setting and Eastern Lightning**
7. **Korea, 1992.** Correct. The Dami Mission (Lee Jang-rim) predicted the rapture for 28 October 1992, and followers quit jobs and sold homes.
8. **Camping.** Correct: September 1994, then 21 May 2011. He also revised the date to 21 October 2011; that need not be added.
9. **Eastern Lightning.** Correct.
   - The 2012 Mayan-calendar leaflets led to mass arrests in China in December 2012.
   - Its name comes from 24:27.
   - Its claims are as stated: Christ returned in China as a woman, and *The Word Appears in the Flesh* is presented as newer than the Bible.
10. **The advice.** Sound and not alarmist: tell your pastor, do not go alone, do not share other believers' details, no need to argue, and call the police for coercion, threats or fraud. The pointer to Revelation 00 is right.

**Smaller factual claims**
11. ***parousia*.** Correct. In the Gospels it occurs only at Matt 24:3, 27, 37, 39. πλανάω four times in the discourse (24:4, 5, 11, 24) is also correct.
12. **「子也不知道」.** It is in ℵ* B D Θ f13, and it is omitted by the Byzantine majority (L W f1 and others). The KJV follows the omission in Matthew. "Some later manuscripts" understates this (24-C2).
13. **Eusebius, *H.E.* 3.5.3.** Correct.
14. **Josephus's preface.** Correct: *J.W.* preface §4 (1.12), the misfortunes of all since the world began. The wilderness figures are also right (*J.W.* 2.258-263; 7.437-438).
15. **The talent.** Correct: about 6,000 drachmae or denarii. At about 300 working days a year that is nearly 20 years. Taking "talent" (ability) from this parable is right.
16. **Burying a deposit.** Correct and suitably hedged as "later": b. *Bava Metzia* 42a (Samuel: money is guarded only in the earth). This is a useful contrast with Luke 19:20's cloth.
17. **Separation at night.** This comes from Jeremias (*Parables*), and it is often repeated and sometimes questioned. The draft states it as fact, so it needs a hedge (25-C3).

**25**
18. **"Brothers" (25:40).**
    - Carson, France, Gundry and Hagner as "broadly disciples": correct.
    - Luz as a survey: correct, and safe. His own position is more nuanced, so not naming it is wise.
    - Crediting the universal reading to "many church fathers" needs care (25-S1).
19. **Works and grace.** Excellent and precise:
    - κληρονομήσατε, inheritance;
    - prepared "from the foundation of the world", before any deeds;
    - "blessed by my Father";
    - the righteous surprised, with 6:3;
    - evidence, not ground, with Eph 2:8-10 including verse 10.

    One small overreading at 25:44 (25-C2).
20. **Fire prepared for the devil.** Sound and standard. "Hell was not originally prepared for human beings" is right, and the reality for humans in 25:41 and 46 is not softened.
21. **25:46.** Fair. It uses the same adjective (αἰώνιος), and the historic view is clearly stated as the majority view; the label 「有条件不朽论（又称灭绝论）」 matches Mark 09. Optional: 25-C4.

**Meditation cross entries**
22. **24: the kiss, 26:50 and 1 John 4:10.** 1 John 4:10 is excellent. The use of 「朋友」 now clashes with chapter 20 as revised (24-S2).
23. **25: Gal 3:13-14 with 25:41 and 25:34.** Sound.
    - The link is thematic: 25:41's κατηραμένοι and Gal 3's κατάρα. It moves rightly from "you cursed" to "Christ became a curse for us", and from there to the blessing of 25:34.
    - The care paragraph is accurate: training, pairs, 120 for unconsciousness or abnormal breathing, recovery position, no cash.

---

## Chapter 24 findings

**24-S1 — should-fix (attribution).** Section 深读 24:29-35 §1, the second bullet, last sentence.
- **The sentences:**
  - zh: 「卡森认为『立刻』是先知看远景时的说法。」
  - en: "Carson takes 'immediately' as prophetic foreshortening."
- **Problem:** As I recall Carson's EBC commentary, he does not use foreshortening here. He argues that the "distress" of 24:21 and 29 includes AD 70 but stretches across the whole period up to the parousia, so the return comes "immediately" after that whole tribulation. Foreshortening (telescoping) is the explanation of other interpreters, such as Blomberg and Ladd. Unless the drafter can check the page, do not tie it to Carson.
- **Fix (zh):** 「至于『立刻』，有人认为是先知看远景时把远近合在一起的说法；卡森则认为24:21-29所说的灾难包括主后70年，一直延续到主再来以前。」
- **Fix (en):** "As for 'immediately,' some see prophetic foreshortening; Carson instead takes the tribulation of 24:21–29 to include AD 70 and to run on until the Lord's return."
- **If bytes are tight:** 「有人认为『立刻』是先知看远景时的说法。」 / "Some take 'immediately' as prophetic foreshortening."

**24-S2 — should-fix (consistency with 20 on ἑταῖρε, and overreading).** 默想 / Meditation.
- **The sentences:**
  - zh: 「耶稣叫他：『朋友，你来要做的事，就做吧。』（26:50）他没有被骗，他的爱也没有冷。」
  - en: "Jesus said, 'Friend, do what you came to do' (26:50). He was not deceived, and his love had not gone cold."
- **Problem:** 20.md, as revised, now says that in Matthew 「朋友」 is spoken all three times to someone in the wrong and carries a warning. Reading 26:50 as a mark of unchilled love contradicts that. The meditation's point does not need the word: it rests on Jesus' knowing and yet giving himself up.
- **Fix (zh):** 「……（26:50）这称呼里有责备，却没有恨；他没有被骗，也没有躲开。然后，他让那些人拿住他，走上了十字架。」 Drop 「他的爱也没有冷」 here, or move it after the arrest.
- **Fix (en):** "… (26:50). There is rebuke in the word, but no hatred; he was not deceived, and he did not pull away. Then he let them seize him and went to the cross."

**24-S3 — should-fix (inference stated as fact).** 深读 24:15-28 §1.
- **The sentences:**
  - zh: 「可见最早的读者是守安息日的犹太信徒」
  - en: "which shows that his first readers were Sabbath-keeping Jewish believers"
- **Problem:** "Nor on a Sabbath" is often explained another way: Sabbath restrictions, shut gates and hostile neighbours would hinder flight whether or not the believers kept the Sabbath. "Shows" is too strong.
- **Fix (zh):** 「许多人认为，这反映最早的读者身处守安息日的犹太环境」
- **Fix (en):** "which many take to reflect a Jewish, Sabbath-keeping setting for his first readers"

**24-C1 — consider.** 深读 24:1-14 §4. Col 1:23 ("proclaimed in all creation under heaven") is stronger than 1:6 for the "some" view. Write （西1:6，23；参罗1:8） / (Col 1:6, 23; see Rom 1:8).

**24-C2 — consider (textual precision).** 深读 24:36-51 §1.
- **The sentences:** 「马太福音有些后来的抄本没有『子也不知道』」 / "some later manuscripts of Matthew lack 'nor the Son'".
- **Problem:** It is the Byzantine majority, and the KJV follows it in Matthew, which Chinese readers may meet.
- **Fix (zh):** 「后来的许多抄本（钦定本所根据的）」
- **Fix (en):** "many later manuscripts (followed by the KJV)"

**24-C3 — consider.** 深读 24:29-35 §2, the first bullet.
- **The sentences:** 「『这世代』在马太福音里一向指当时的人（11:16；12:41；23:36）」.
- **Problem:** The point is sound, and the list could include 12:39, 45 and 17:17. The CUV wording varies (「这世代」, 「这邪恶淫乱的世代」), so 「一向」 is fine. This is optional.

**24-C4 — consider (meditation, the last line).**
- **The sentences:** 「五常来的和吉林的，都在人子要差遣使者招聚的人中间」.
- **Problem:** This asserts that both are among the elect. Pastorally it is a gentle hope, not a doctrinal claim, but a softer form avoids presuming. For example: 「都是人子要从四方招聚的那些人所在的地方来的」, or keep the line and let the application reviewer judge. This is minor.

## Chapter 25 findings

**25-S1 — should-fix (attribution balance).** 深读 25:31-46 §2, the second bullet.
- **The sentences:**
  - zh: 「许多教父，以及后来的许多基督徒和天主教的社会训导……」
  - en: "Many church fathers, and many later Christians as well as Catholic social teaching…"
- **Problem:** Histories of interpretation (Sherman Gray, *The Least of My Brothers*, 1989; Luz) find that the restricted reading, Christians and especially missionaries, was common, perhaps dominant, among the fathers. The universal reading became dominant in the modern period. Some fathers did read it universally, Chrysostom in some homilies and the Cappadocians on the poor among them. So "many fathers" for the universal reading alone is unbalanced.
- **Fix (zh):** 「一些教父，以及近代以来的许多基督徒和天主教的社会训导……」
- **Fix (en):** "Some church fathers, and many Christians in the modern period as well as Catholic social teaching…"
- **Optional addition:** 「（不少教父读作门徒）」 / "(many fathers read it of disciples)" in the first bullet.

**25-C1 — consider.** 深读 25:1-13 §1. "Torches" (Jeremias) is properly hedged with 很可能 / "probably". Fine as it is.

**25-C2 — consider (overreading).** 深读 25:31-46 §4. The meditation repeats this claim.
- **The sentences:**
  - zh: 「问题是他们只肯伺候配得的人」
  - en: "their problem was that they served only those they thought deserving"
- **Problem:** The text does not give their motive; it says only that they did not serve "the least".
- **Fix (zh):** 「问题是他们没有在『最小的』身上看见基督；许多人留意到，人常常只肯伺候自己认为配得的人。」
- **Fix (en):** "their problem was that they did not see Christ in 'the least'; as many note, we tend to serve only those we think deserving."
- The meditation's use is fine as Brother Yi's own self-diagnosis.

**25-C3 — consider (a background claim stated as fact).** 深读 25:31-46 §1.
- **The sentences:** 「在巴勒斯坦，绵羊和山羊白天常常一起放牧，晚上牧人才把它们分开」 / "In Palestine … the shepherd separated them at night."
- **Fix (zh):** 「有学者指出（耶利米亚斯）……晚上常把它们分开」
- **Fix (en):** "Jeremias noted that … were often separated at night"
- Or simply soften it to 「有时」 / "at times".

**25-C4 — consider (optional anchor).** 深读 25:31-46 §5. After 「历代教会大多据此认为刑罚是永远、有知觉的」 you could add 「（如《威斯敏斯德信条》33.2）」 / "(e.g., Westminster Confession 33.2)". This is not needed if Mark 09 already cites it.

**25-C5 — consider (glosses in 「」).** These are flagged by check_cuv_quotes.
- 「最小的弟兄」 in the 要点 is not CUV wording; the CUV has 「我这弟兄中一个最小的」. Either quote the CUV or drop the 「」.
- 「为你们所预备的火」 is a deliberate counterfactual. Keep it, or mark it as 『』 inside the sentence. This is for the Chinese reviewer.

---

## Sound and to keep

**Chapter 24**
- The "keep in mind" frame: no timetable, from 24:4 to 24:45.
- One question or two, and *parousia* only in Matthew.
- πλανάω four times.
- Birth pains.
- Love grown cold as the quiet danger, with ἀνομία at 7:23 and 23:28.
- 24:14 as promise and commission, not a countdown.
- Eusebius on Pella.
- Josephus on the tribulation.
- The three readings at 24:21, set out evenly.
- The Eastern Lightning paragraph and the advice.
- France and Wright, and the Carson/most attributions on 24:29-31.
- The three views of "this generation", with Scofield, Walvoord and Bock correct.
- The 24:34/24:36 distinction.
- 24:35 against Isa 40:8.
- "Nor the Son" with ℵ and B.
- Date-setting history: Dami 1992, Camping, CAG 2012.
- The "opposite error".
- Noah's days as ordinary life.
- The wicked servant's "delayed" and the 23 woes.
- In the meditation: discernment against love, and 1 John 4:10.

**Chapter 25**
- The three parables summed up as readiness, faithfulness and mercy.
- The delay theme (25:5, 19).
- No over-allegorizing of the oil.
- Readiness cannot be borrowed.
- 「我不认识你们」 with 7:21-23.
- Watching as readiness, not sleeplessness.
- The talent arithmetic, and the identical praise.
- 「我知道你是忍心的人」 as the root, and the master's reply as concession.
- The rabbinic burial practice, correctly hedged as later.
- Outer darkness (8:12; 22:13).
- Gifts by faithfulness, with 1 Pet 4:10.
- The two "brothers" readings, with both sides held to mercy (Gal 6:10; 1 John 3:17; Acts 9:4-5).
- Works and grace (§3) in full.
- The fire prepared for the devil.
- 25:46 stated fairly with the historic view clear.
- Gospel and mercy not set against each other.
- In the meditation: the loophole exposed, the Gal 3:13-14 substitution, the accurate care paragraph, and the ending on 25:34 as free inheritance.

**Verdict:** 24 ready after its should-fix items (24-S1, 24-S2, 24-S3). 25 ready, with 25-S1 recommended.

# Matthew 20–21 theology review

**Verdicts**
- **20:** ready. 0 must-fix, 1 should-fix, 6 consider.
- **21:** ready after its two should-fix items and the size cut. 0 must-fix, 3 should-fix, 7 consider.

Neither chapter has a doctrinal error.
- **Substitution is plain in both meditations.**
  - 20 quotes 1 Pet 3:18, 「义的代替不义的」 / "the righteous for the unrighteous". It then says outright that he "bore the judgment sinners deserved", and that the last-hour workers receive "what he earned for them". That is a sound Reformed note of imputation.
  - 21 uses Heb 13:12, "his own blood". The Son is "thrown out … so that" both daughters are brought in. The exchange is implicit; 21-S2 makes it explicit.
- **Grace before demand.** In 20, the step (putting his name back down for baptism) follows from "That's the boss being good", not from making up for lost time. In 21, the step is a cry for mercy, then going to her sister.
- **The Son's equality.** 20:23 says the Son "willingly submits … this does not make him less than the Father". It is scoped to "the work of salvation", which is economic submission, not ontological. It is Nicene and needs nothing more.
- **21:43 safeguards.** They are in place: Rom 11:1, 11:29, 11:25-26; "must never be used against the Jewish people"; and the rebuke is aimed at fruitless tenants, not at a nation.

Files: /home/user/daily-walking/plans/books/matthew/20.md and /home/user/daily-walking/plans/books/matthew/21.md (commit fdcb00b). I edited no files. I built once, then restored with `git checkout -- plans/books.json study sitemap.xml && git clean -fdq study`. `git status` is clean.

**Checks run**
- **`check_cuv_quotes.py`.** Both files flag only meditation dialogue: 「便宜他了」, 「受洗的名，你还给我报上」, 「快涂你的葡萄」, 「妈妈，你是哪一个儿子？」 and similar. No misquotes.
- **`bible_lookup.py`.** I checked every cited verse, about 120 in all. All point where the drafts say, and every CUV and ESV quotation matches. This includes:
  - Matt 20:1-34 and 21:1-46 in full;
  - Deut 24:15, Lev 19:13, 1 Cor 3:8, Ps 75:8, Isa 51:17, Isa 53:11-12, Acts 12:2, 1 Pet 3:18;
  - Mark 10:34, 35, 46 and Luke 18:35;
  - Isa 62:11, Zech 9:9, 2 Sam 5:8, Ps 8:2, Ps 118:22-26, Isa 56:7, Jer 7:11, Jer 8:13, Luke 7:30, Isa 5:2, 7;
  - Mark 11:2, 11, 14, 15, 17, 20; Mark 12:8; Luke 20:15;
  - Heb 13:12-13, 2 Sam 12:5-7, Acts 4:11, 1 Pet 2:7, Rom 11:1, 25-26, 29, Isa 8:14-15, Dan 2:34-35;
  - the internal Matthew cross-references (2:3, 5:5, 6:23, 8:28, 9:27, 10:42, 11:29, 15:22, 16:21, 17:22-23, 19:27, 30, 22:12, 14, 25:21, 26:39, 50, 27:3, 38, 51, 56).
- **`verse_refs.add_book_to_refs`.** I ran it on every line of both files. Every reference resolves to the intended book:
  - 「参53:11」 becomes Isa 53:11.
  - 「参11:25-26」 becomes Rom 11:25-26.
  - 「参太10:42；25:21」 stays in Matthew.
  - The full names 以赛亚书/撒迦利亚书/耶利米书 are shortened correctly.

  There are no 但/书/约 traps.
- **Build and tests.** `build_book_plan.py` reported 288 entries, and `pytest` passed 38 tests. The build outputs are restored.
- **Size.** 20 is 35.9 KB. 21 is 36.5 KB, about 150 B over; see 21-S3 for the cut.

---

## Answers to the drafter's questions

**Chapter 20**
1. **Denarius and hours.** A denarius as a day's wage is standard. Deut 24:15 (same day, before sunset, "for he is poor") and Lev 19:13 (not overnight) are quoted exactly. The CUV hour names are right:
   - 巳初 ≈ 9 a.m. (the third hour)
   - 午正 = noon
   - 申初 ≈ 3 p.m.
   - 酉初 ≈ 5 p.m. (the eleventh hour)

   "Five times out" (dawn plus four) is correct.
2. **The evil eye.** 20:15 reads ἢ ὁ ὀφθαλμός σου πονηρός ἐστιν ὅτι ἐγὼ ἀγαθός εἰμι;, so "Is your eye evil because I am good?" is exact. 6:23 (ὁ ὀφθαλμός σου πονηρός) is the right cross-reference. Deut 15:9 would add OT weight (20-C3).
3. **ἑταῖρε.** It is correct that the vocative occurs only at 20:13, 22:12 and 26:50. In NA28, ἑταῖρος appears nowhere else in the NT; 11:16 has ἑταίροις only in the Byzantine text. But the draft's inference "not driving him away" does not hold (20-S1).
4. **The three readings and their labels.** They are fair and not slanted. The disciples reading is the one the immediate context most supports (19:27, the frame of 19:30 and 20:16), and "a good number" undersells it a little, though harmlessly. "Common among the church fathers" for Israel and the Gentiles is fair, and it fits Gregory's ages-of-the-world reading.
5. **Gregory, *Hom. in Evang.* 19.** Correct. It is his Septuagesima homily on 20:1-16. He reads the hours first as the ages of the world (Adam, Noah, Abraham, Moses, Christ to the end) and then as the stages of life, with the eleventh hour as extreme old age. "酉初就是老年" is accurate.
6. **Chrysostom, *Hom. Matt.* 64.** Correct. On 19:27-20:16 he warns against searching out every word of a parable, and he says it in connection with the grumbling, since no one in heaven grumbles.
7. ***y. Berakhot* 2.8.** Correct. It is R. Ze'ira's eulogy for R. Bun bar Hiyya: the labourer who did more in two hours than others in a day. The contrast the draft draws (merit there, grace here) is the standard and correct one. Some editions number it 2:8, 5c, and there is a parallel in Eccl. Rab. 5:11; adding these is optional.
8. **Rewards.** Well balanced. Rewards remain (1 Cor 3:8; 10:42; 25:21), while entry into the kingdom is not wages. The meditation's 10:42 paragraph keeps the balance.
9. **20:16 in the KJV.** Correct. "For many be called, but few chosen" is in the KJV/TR and was assimilated from 22:14; the CUV and the ESV omit it. A related point for 20:7 is in 20-C2.
10. **20:19.** Correct. 16:21 and 17:23 say "killed", and 10:38 and 16:24 are about the disciples' cross, so 20:19 is the first time Jesus says he himself will be crucified. Mark 10:34 has ἀποκτενοῦσιν, and Luke 18:33 also has "kill".
11. **The mother and Mark 10:35.** Sound. οἴδατε (20:22) is plural, and 20:24 says "the two brothers". "Many think" Matthew spares the apostles is properly hedged. 27:56 is right.
12. **Cup, 27:38, James and John.** Sound. Ps 75:8 and Isa 51:17 are apt. The 27:38 echo is excellent. Acts 12:2 is right. "John also suffered" stays modest and avoids legend; Rev 1:9 could be cited. Optional clarity point: 20-C5.
13. **20:23.** Doctrinally sound as written (see above).
14. **20:28 and Isa 53:11-12.** Correct. 53:12's 「担当多人的罪」 matches. λύτρον as the price of release is correct. Optional: name ἀντί (20-C4).
15. **Jericho.** Fair. Matthew and Mark have "leaving", Luke "approaching". The old and Herodian (new) Jericho harmonization is a standard evangelical option, and "the better-known one" goes back to Augustine. Pointing back to Mark 10 is right.
16. **Meditation.**
    - 1 Pet 3:18 carries substitution clearly: CUV 「代替」, and the gloss "bore the judgment sinners deserved".
    - Grace comes before demand. The baptism is not earned, and the "make up for it" impulse is shown to be wrong.
    - The alcohol line, 「长期酗酒的人突然停酒可能有危险，需要医生的帮助，不要一个人硬撑」, is accurate: severe withdrawal can cause seizures and delirium tremens, and it can be fatal. It is brief and not alarmist, it keeps to the no-clinic-scene rule, and it should stay.
    - Reading "bore the burden of the day" onto Christ is a homiletic move and theologically sound. It is placed in the meditation, not presented as exegesis. Keep it.

**Chapter 21**
1. **Isa 62:11, Zech 9:9 and the omission.** Correct.
   - 「要对锡安的居民说」 is Isa 62:11 word for word.
   - Matthew drops 「他是公义的，并且施行拯救」.
   - πραΰς links to 5:5 (πραεῖς) and 11:29 (πραΰς): exact.
2. **The two animals.**
   - On "sat on them": the second αὐτῶν taken as the cloaks is the view of Carson (EBC) and, I believe, France.
   - The critics' charge is stated fairly.
   - The "most" label overclaims (21-S3).
3. **σείω.** Correct. It is ἐσείσθη at 21:10 and ἡ γῆ ἐσείσθη at 27:51; 28:4 has it too. 2:3 uses a different verb (ἐταράχθη), and the draft rightly claims only an echo of "all Jerusalem" there, not the same word.
4. **Compression and "all the nations".**
   - The compression is described accurately, with Mark 11:11, 15 and Mark 11:14, 20.
   - The explanation for leaving out "for all the nations" is stated as fact and does not fit Matthew (21-S1).
5. **2 Sam 5:8 and Ps 8:2.**
   - Both correct: LXX αἶνον against MT עֹז, "strength".
   - Optional: LXX 2 Kgdms 5:8 reads "shall not enter the house of the Lord", which sharpens the temple link (21-C5).
6. **The two sons in the manuscripts.** The three forms are described accurately:
   - ℵ C W and others, followed by the CUV and the ESV;
   - B Θ f13 and others, with the order reversed and the answer "the last";
   - D and the Old Latin, with the absurd answer.

   NA27/28 prints the first form, and attributing that to Metzger is right. The reasoning given is weak (21-C1).
7. **μεταμέλομαι.** Correct. It is the same verb at 21:29, 21:32 and 27:3, and "not the same as full repentance" is the right distinction from μετανοέω.
8. **「先进」.** προάγουσιν, "go ahead of you", is correct, and the open-door reading is properly hedged. The exclusive reading could be named (21-C2).
9. **Thrown out, then killed.** The order is correct in all three Gospels: Mark 12:8 is "killed, then threw out"; Matt 21:39 and Luke 20:15 are "threw out, then killed". The Heb 13:12 link is hedged ("many think"). 2 Sam 12:5-7 is apt, and it is true that only Matthew has the hearers answer at 21:41.
10. **21:43.** Sound. France and Carson are rightly named for reading (a); 21:45 and ἔθνος in the singular are correctly used; the Rom 11 safeguards are complete. A third reading is optional (21-C6).
11. **21:44.** Correct. It is absent from D, 33, some Old Latin and syr^s. The CUV prints it, and the ESV prints it with a footnote. NA brackets it, and many suspect assimilation from Luke 20:18, though the wording differs. Isa 8:14-15 and Dan 2:34-35 are the standard echoes.
12. **"The only son who truly did his Father's will".** As worded, this contradicts 21:31 (21-S2).

---

## Chapter 20 findings

**20-S1 — should-fix (overreading ἑταῖρε).** Section 深读 20:1-16 §4, first bullet.
- **The sentences:**
  - zh: 「这是客气而带着责备的称呼，却仍是向他说话，不是把他赶走。」
  - en: "It is courteous and carries a rebuke, yet the master is still speaking to him, not driving him away."
- **Problem:** The draft's own cross-references cut against "not driving him away".
  - At 22:12 the man addressed as "friend" is bound and thrown out in the next verse (22:13). At 26:50 the friend is Judas.
  - In this parable the master's next words are 「拿你的走吧」 / "Take what belongs to you and go" (ὕπαγε, 20:14).
  - In all three places Matthew's ἑταῖρε is addressed to someone in the wrong, and it carries warning. The parable leaves the grumbler's end open; it does not soften it.
  - The meditation's line 「比喻没有说那些埋怨的人后来怎样了，家主却还在向他们说话」 is accurate and can stay.
- **Fix (zh):** 「这是客气的称呼，可是在马太福音里，三次都是对做错了的人说的，带着警告。」
- **Fix (en):** "It is a courteous address, but in Matthew all three times it is spoken to someone in the wrong, and it carries a warning."

**20-C1 — consider (precision).** 默想 / Meditation.
- **The sentences:** 「还称他们『朋友』」 / "and called them 'friend'".
- **Problem:** At 20:13 the master answers 「其中的一人」, one of them.
- **Fix (zh):** 「还称那人『朋友』」
- **Fix (en):** "and called the one who spoke 'friend'"

**20-C2 — consider (textual).** 深读 20:1-16 §2.
- **The sentences:** 「最后一班连这句话也没有」 / "The last group does not even hear that".
- **Problem:** The point holds for the CUV and the ESV, but the KJV/TR adds "and whatsoever is right, that shall ye receive" at 20:7. A reader with a KJV will find it there.
- **Fix (zh):** add 「（钦定本在20:7补了这一句，较早的抄本没有）」.
- **Fix (en):** add "(the KJV adds it at 20:7; earlier manuscripts lack it)".
- **Alternative:** if bytes matter, fold it into the existing KJV note in §7.

**20-C3 — consider (OT background).** 深读 20:1-16 §4, third bullet. Deut 15:9 is the closest OT use of the evil-eye idiom: a stingy, evil eye toward a poor brother. It fits a parable about pay for the needy; see also Prov 28:22.
- **Fix (zh):** 「（参6:23；申15:9）」
- **Fix (en):** "(see 6:23; Deut 15:9)"

**20-C4 — consider (substitution in the exegesis).** 深读 20:17-28 §7. The meditation carries substitution, but §7 could add the preposition in one clause.
- **Fix (zh):** 「『作多人的赎价』原文是『代替多人的赎价』（ἀντί）」
- **Fix (en):** "'for many' is ἀντὶ πολλῶν, 'in place of many'"

**20-C5 — consider (clarity on the cup).** 深读 20:17-28 §4.
- **The sentences:** 「可是他们喝的杯，不能替人赎罪；那杯只有耶稣能喝」 / "that cup only Jesus can drink".
- **Problem:** Make the distinction explicit: the disciples share his suffering, but not the wrath.
- **Fix (zh):** 「他们要分担的是他的苦难；神忿怒的杯，只有耶稣替人喝尽。」
- **Fix (en):** "They will share his suffering; the cup of God's wrath only Jesus drinks, in our place."

**20-C6 — consider (inference).** 深读 20:17-28 §1.
- **The sentences:** 「耶稣把门徒『带到一边』说这话（20:17）：他是自己走向耶路撒冷的。」
- **Problem:** Taking them aside shows private teaching, not willingness. The willingness comes from "going up" and from 20:28 ("to give his life").
- **Fix (zh):** 「他是自己上耶路撒冷去的（参20:28『舍命』）。」 and the matching en.

---

## Chapter 21 findings

**21-S1 — should-fix (disputed explanation stated as fact, and inaccurate).** 深读 21:12-22 §2.
- **The sentences:**
  - zh: 「外邦人的事，马太留到书末的大使命去讲（28:19）。」
  - en: "and saves the Gentiles for the Great Commission at the end of the book (28:19)."
- **Problem:** Why Matthew lacks "for all the nations" is uncertain. Suggestions include a focus on the "den of robbers" charge, or a temple that was destroyed or about to be. "Saves the Gentiles for the end" is also untrue of Matthew, which brings in Gentiles throughout: 2:1-12, 8:10-11, 12:18-21, 15:21-28, and 21:43 in this very chapter.
- **Fix (zh):** 「原因不能确定；外邦人的事，马太在书中别处讲得很清楚（8:11；28:19）。」
- **Fix (en):** "The reason is uncertain; Matthew makes the Gentiles' place plain elsewhere (8:11; 28:19)."

**21-S2 — should-fix (contradicts 21:31; make the substitution explicit).** 默想 / Meditation, the Heb 13:12 paragraph.
- **The sentences:**
  - zh: 「唯一真正遵行父命的儿子，被当作外人推出门外」
  - en: "The only son who truly did his Father's will was thrown out of the gate"
- **Problem:** At 21:31 Jesus himself says the first son 「遵行父命」, so "the only son who did the father's will" contradicts the parable it comes from. The truth intended, Christ's unbroken obedience, needs other wording. The same sentence can also state the exchange outright.
- **Fix (zh):** 「唯一从来没有说过『不』、也从来没有不去的儿子，替她们被当作外人推出门外，好叫……」
- **Fix (en):** "The only Son who never said no and never failed to go was thrown out of the gate as an outsider in their place, so that …"

**21-S3 — should-fix (label, and file size).** 深读 21:1-11 §2, and the whole file.
- **(a) The label.**
  - The sentences: 「照事情本来的样子记下（多数人）」 / "Recorded as it happened (most)".
  - Problem: "Most" overclaims across scholarship as a whole. Many critical commentators read Matthew as literalizing Zech 9:9, though not all of them think he *misread* it. The brief's "most" should not set the label.
  - Fix (zh): 「（许多人，尤其是福音派学者）」
  - Fix (en): "(many, especially evangelical scholars)"
  - The rebuttal sentence, "Matthew knew parallelism", can stay as the draft's judgment.
- **(b) The size.** 21 is 36,549 B, and the fixes above add about 150-250 B. Suggested cuts, about 340 B in total:
  - In 深读 21:12-22 §4, replace the pointer sentence 「为什么『不是收无花果的时候』……详见马可福音第11章。」 (148 B) and its en (149 B) with 「其余详见马可福音第11章。」 / "For the rest, see Mark 11." This saves about 230 B.
  - In 本章脉络, delete 「从21:23到22:46，是一连串在殿里的问答。」 and the en "From 21:23 to 22:46 …" (52 + 62 B).
  - If more is needed, the meditation's final sentence (171 + 221 B) repeats the stone-and-son identification made twice already. That is the application reviewer's call, because it carries the brief's 21:42 ending.

**21-C1 — consider (text-critical reasoning).** 深读 21:23-32 §3.
- **The sentences:** 「和合本和英文标准版跟随的写法意思最清楚，多数学者认为它最可能是原来的（麦慈格）」
- **Problem:** "Clearest sense" is not a text-critical argument; scribes tend to produce the clearer reading. Metzger's committee reasoned from the evidence and from how the other forms likely arose.
- **Fix (zh):** 「多数学者认为和合本和英文标准版所跟随的写法最可能是原来的，另外两种是抄写中产生的（麦慈格）。」
- **Fix (en):** "Most scholars think the form followed by the CUV and the ESV is the original, and the other two arose in copying (Metzger)."

**21-C2 — consider (balance).** 深读 21:23-32 §5. Name the other reading of προάγουσιν in one clause: "instead of you", with the door shut (Jeremias, as I recall; otherwise write "some").
- **zh:** 「也有人读作『而不是你们』」
- **en:** "others read it as 'instead of you'"

**21-C3 — consider (reference).** 深读 21:23-32 §6. The tax collectors' baptism is in Luke 7:29; 7:30 is the Pharisees. Cite 路7:29-30 / Luke 7:29–30.

**21-C4 — consider (parity and overclaim).** 深读 21:33-46 §1.
- **The problem:** en "Every detail comes from Isaiah's song" overclaims. The tenants and the journey abroad are not in Isa 5. The zh is right: 「这些细节」.
- **Fix (en):** "These details come from Isaiah's song of the vineyard."

**21-C5 — consider (background).** 深读 21:12-22 §3. LXX 2 Sam 5:8 reads "shall not enter *the house of the Lord*", which makes the healing in the temple a pointed reversal.
- **Fix (zh):** 「（七十士译本作『不能进耶和华的殿』）」
- **Fix (en):** "(the Septuagint has 'the house of the Lord')"
- Only add this if bytes allow.

**21-C6 — consider (optional third reading at 21:43).** 深读 21:33-46 §6. Some dispensational interpreters read ἔθνος as a future, believing generation of Israel. The brief lists two readings, and size is tight, so this is optional. If added, label it "some" and name no one unless you can check the source.

**21-C7 — consider (for the application reviewer; doctrinal coherence).** 默想 / Meditation.
- **The sentences:**
  - 「在园子的门口站了三十四年……却没有真的进去」 / "had never really gone in";
  - later, 「她在神家里的位置……是在这块石头上」 / "it rests on this stone".
- **Problem:** The first says she was never inside; the second implies she always was. Either is theologically possible, since a pastor's child can be unconverted or can be a believer who has drifted into self-righteousness. But the meditation should pick one, or soften "never really gone in" to 「心却没有真的进去」 / "her heart had never really gone in".

---

## Sound and to keep

**Chapter 20**
- The 19:27/19:30/20:16 frame.
- Exact hour names and the Deut 24:15 / Lev 19:13 background.
- The order of payment as the key to the story.
- The three readings of the grumblers, with a shared core.
- Gregory and Chrysostom correctly cited.
- The *y. Berakhot* 2.8 merit/grace contrast.
- The three "is not" bullets: rewards, wages, delay.
- The 20:16 KJV note.
- 20:19 as the first explicit crucifixion prediction.
- The mother and the plural "you".
- 27:38 right and left.
- The cup and its atonement limit.
- 20:23 with the Son not less than the Father.
- The anti-control application of 20:25-27.
- 20:28 with Isa 53:12.
- The Jericho harmonization.
- The Son of David recognized by the blind.
- 20:21/20:32 as the same question.
- Matthew-only compassion and touch.
- In the meditation: 1 Pet 3:18, the imputation line, the rewards paragraph (10:42), the accurate alcohol-withdrawal caution, and the white hair at the end.

**Chapter 21**
- Isa 62:11 with Zech 9:9, the omission, and πραΰς linked to 5:5 and 11:29.
- Hosanna from Ps 118:25.
- σείω at 21:10 and 27:51.
- The compression handled with a pointer back to Mark 11.
- 2 Sam 5:8 reversed.
- Ps 8:2 LXX against MT.
- The fig tree as an acted parable with Jer 8:13.
- The authority question as "no dodge".
- The manuscript forms described accurately.
- μεταμέλομαι at 21:29, 32 and 27:3, not full repentance.
- Luke 7:30.
- Isa 5 as background.
- The order "thrown out, then killed", hedged, with Heb 13:12.
- 21:41 with Nathan's parable.
- Ps 118:22-23 in Acts 4:11 and 1 Pet 2:7.
- 21:43 with France and Carson, 21:45, and the full Rom 11 safeguard.
- The 21:44 note with Isa 8 and Dan 2.
- In the meditation: Jesus' audience correctly identified as the chief priests and elders, her cry for mercy before any step, and the move to her sister.

**Verdict:** 20 ready, with 20-S1 strongly recommended. 21 ready after its two should-fix items (21-S1, 21-S2) and the size cut in 21-S3.

# Matthew 06–07 theology review

**Verdicts:** 06 is ready (0 must-fix, 4 should-fix, 6 consider). 07 is ready (0 must-fix, 4 should-fix, 6 consider). I found no doctrinal error in either chapter. I recommend applying the should-fix items before publishing. Files reviewed: /home/user/daily-walking/plans/books/matthew/06.md and /home/user/daily-walking/plans/books/matthew/07.md.

**Checks run:**
- `check_cuv_quotes.py` on both files: every flagged item is dialogue, a prayer, 家丑不可外扬 or a 论语 line. No CUV misquotes.
- Every cited verse was looked up with `bible_lookup.py`. All of them point where the draft says, and every English quote matches the ESV.
- Count of "Father in heaven" and "heavenly Father" in the ESV XML: 19 verses (5:16, 45, 48; 6:1, 9, 14, 26, 32; 7:11, 21; 10:32, 33; 12:50; 15:13; 16:17; 18:10, 14, 19, 35). Adding 23:9 gives 20, so "about twenty" is right.
- "Father" occurs 12 times in Matthew 6, so "more than ten" is right.
- Both chapters agree with 00.md §8 (6:13b, "verses the CUV adds") and with Luke 11.
- I did not run the build.

## Answers to the drafter's ten questions

1. **Catechism 2006–2011 and WCF 16.5–6.** Both citations point to the right passages: the Catechism's section on merit, and the WCF's denial of merit together with "accepted in Christ". However, the two summaries are not balanced. See 06-S1.
2. **Calvin, *Institutes* 3.20.3.** Correct. That section raises the objection that prayer is pointless since God knows our needs, and answers that God ordained prayer "not so much for his own sake as for ours". The reasons he gives include learning to seek and rely on him, laying our desires open before him, and receiving his benefits with thanksgiving. The summary is fair.
3. ***Epiousios*.**
   - Origen, *On Prayer* 27.7, says the word appears in no Greek writer and seems to have been formed by the evangelists. Correct.
   - Jerome's commentary on Matthew 6:11 reports *mahar* ("of tomorrow") in the Gospel "according to the Hebrews". Correct.
   - The Vulgate has *supersubstantialem* at Matthew 6:11 (and *cotidianum* at Luke 11:3). Correct.
   - Jeremias read it as tomorrow's bread, the bread of the age of salvation asked for today. That summary is fair.
   - One chronology problem: see 06-S2.
4. **Greek fathers and "the evil one".** The usual summary is accurate: the Greek fathers mostly read it as masculine ("the evil one"), the Latin fathers (Augustine among them) mostly as neuter ("evil"). The CUV has 那恶者 at 5:37 and 凶恶 at 6:13. The CUV also has 那恶者 at 13:19 and 那恶者之子 at 13:38, both τοῦ/ὁ πονηρός in Greek. Correct.
5. **The 6:13b doxology.**
   - It is absent from ℵ, B and D, and from f1 and most Old Latin witnesses. Correct.
   - Tertullian, Origen and Cyprian expound the prayer without it. Correct.
   - *Didache* 8.2 ends "for yours is the power and the glory for ever". Correct.
   - Metzger (*Textual Commentary*) does judge it composed to adapt the prayer for liturgical use, and he himself names 1 Chr 29:11–13 as a possible basis. Correct.
   - The Mass claim is accurate: in the present Roman Missal the people answer the embolism with "For the kingdom, the power and the glory are yours, now and for ever."
   - See 06-C1 on the wording 不必说哪一个错了.
6. **Didache.** 8.1: fast on Wednesday and Friday, not Monday and Thursday "with the hypocrites". 8.2–3: Matthew's form of the prayer, said three times a day. 9.5: only the baptized may eat the Eucharist, "Give not what is holy to the dogs". 1.1: "two ways". All correct.
7. **Hillel and Tobit.** b. Shabbat 31a and Tobit 4:15 are both correct. Tobit 12:8 does group prayer, fasting and almsgiving, so it supports the "three pillars" point. See 07-C2 on the date of the Hillel story.
8. **Confucius.** 「己所不欲，勿施于人」 is in 卫灵公 15.24, and also in 颜渊 12.2. 「己欲立而立人，己欲达而达人」 is in 雍也 6.30. The draft does not use Confucius as a foil, and Rom 2:14–15 is applied soundly. See 07-S3 on Lev 19:18.
9. **"Never says 'our Father'" with him included.** Accurate for the Gospels. 6:9 ("Pray then like this", addressed to "you") and John 20:17 support it. The ~20 count is confirmed above.
10. **Pastoral and safeguarding lines.** The safeguarding lines at 6:14–15 and 7:1 are sound and complete: reporting, no duty to stay in danger, forgiveness is not restoration, no cover-up. The 7:23 paragraph is pastorally right but narrows who the verse warns. See 07-S2.

---

# 06.md

## Should-fix

**06-S1: the reward views are not stated symmetrically.**
- **Location:** 深读 6:1-4 §3, in both languages: 「天主教神学讲在恩典基础上的功德，强调神自由地让人参与他恩典的工作（《天主教教理》2006-2011）……两种说法都承认，赏赐出于神的慷慨。」
- **Problem:** The Reformed summary states its key denial (works cannot merit eternal life). The Catholic summary leaves out the point WCF 16.5 actually answers: Catechism 2010 teaches that the justified, moved by the Spirit and charity, can merit "the attainment of eternal life". The "both agree" sentence then makes the two views sound closer than they are.
- **Fix (zh):** 「天主教神学讲在恩典基础上的功德：没有人能赚得最初的称义，但已蒙恩的人在圣灵感动下，可以为成圣和得永生积累功德（《天主教教理》2006-2011，特别是2010）；宗教改革的传统说，我们最好的行为也不能赚得赦罪和永生，只是信徒既在基督里蒙悦纳，他们的善行也在基督里蒙悦纳，神乐意奖赏（《威斯敏斯德信条》16.5-6）。两种说法都承认赏赐出于神的恩典，分歧在于这赏赐是否算作功德。」
- **Fix (en):** "Catholic theology speaks of merit grounded in grace: no one can merit initial justification, but the justified, moved by the Spirit, can merit growth in grace and the attainment of eternal life (Catechism 2006–2011, especially 2010). The Reformation tradition says our best works cannot merit pardon or eternal life; yet since believers are accepted in Christ, their good works are also accepted in him, and God is pleased to reward them (Westminster Confession 16.5–6). Both see the reward as flowing from God's grace; they differ on whether it is merit."

**06-S2: the eucharistic reading is older than the Vulgate (Chinese only).**
- **Location:** 深读 6:9-13 §4, zh 「耶柔米的拉丁文译本在马太这里这样译，一些教父由此联想到圣餐。」
- **Problem:** 由此 says the fathers drew the Supper reading from Jerome's translation. But Cyprian (*De dominica oratione* 18) and Tertullian took the bread spiritually or eucharistically more than a century before the Vulgate. The English ("and some church fathers connected it…") avoids the causal claim, so the two languages also differ here.
- **Fix (zh):** 「耶柔米的拉丁文译本在马太这里这样译；在他以前已有一些教父把这饼和圣餐或属灵的粮联想在一起。」
- **Fix (en):** "…so Jerome's Latin translation renders Matthew's word; even before him some church fathers connected the bread with the Lord's Supper or spiritual food."

**06-S3: 6:15 is softened.**
- **Location:** 深读 6:14-18 §1, zh 「一个人若一直拒绝饶恕，就显出他还没有明白自己蒙了多大的饶恕」; en "shows he has not grasped how much he has been forgiven".
- **Problem:** 6:15 and 18:34–35 are stronger than "has not grasped". A settled refusal to forgive shows that a person has not truly received God's forgiveness. The order (grace first) is rightly kept; the warning should keep its weight too.
- **Fix (zh):** 「……就显出他并没有真正领受神的饶恕（参18:34-35「从心里」）。这是严肃的警告，不是叫受伤的人立刻装作没事（见下一段）。」
- **Fix (en):** "…shows he has not truly received God's forgiveness (see 18:34–35, 'from your heart'). This is a solemn warning, not a demand that the wounded pretend all is well (see below)."

**06-S4: the cross in the meditation stops at shame.**
- **Location:** Meditation, zh 「他在众人面前担当了羞辱，好叫我们这些在人面前演惯了的人，可以在暗中重新叫一声父。」; en "He bore that public shame so that people like us … could again say 'Father' in secret."
- **Problem:** The cry of dereliction is set up but then explained only as public shame. The reason we may say "Father" is that the Son was forsaken in our place for our sin, hypocrisy included. This is one clause; it needs no blood formula, so it respects the retired-frames list.
- **Fix (zh):** 「他在众人面前担当了羞辱，又替我们被离弃，连我们的假冒为善也一并担当了，好叫我们……可以在暗中重新叫一声父。」
- **Fix (en):** "He bore that public shame and was forsaken in our place, our hypocrisy included, so that people like us … could again say 'Father' in secret."

## Consider

**06-C1: say plainly what most scholars judge about 6:13b.**
- **Location:** 深读 6:9-13 §7, 「和合本采用较长的读法，英文标准版采用较短的读法；不必说哪一个错了。」
- **Problem:** The sentence is defensible as a statement about translations (Luke 11 uses the same wording). But read as a statement about the text, it blurs the question of what Matthew wrote. Most textual scholars, evangelicals among them, judge the doxology not original.
- **Suggested wording (zh):** 「多数学者（包括福音派学者）认为这一句不是马太原来写的；但它的内容合乎圣经，用和合本的读者并没有被误导，教会念它也无妨。」
- **Suggested wording (en):** "Most scholars, evangelicals included, judge that Matthew did not write it; but its content is biblical, readers of the CUV are not misled, and churches may pray it."
- You may also add that the ESV prints it in a footnote.

**06-C2: Latin fathers.** In §6, after 古代希腊教父多读作那恶者, add 「拉丁教父（如奥古斯丁）多读作一般的恶」 / "the Latin fathers (e.g. Augustine) mostly read 'evil'." This balances the claim.

**06-C3: Pharisees and fasting (parity).** In 深读 6:14-18 §3, zh 法利赛人却「一个礼拜禁食两次」 makes the parable figure stand for all Pharisees; the en "a Pharisee could say" does not.
- zh: 「路加记一个法利赛人说『一个礼拜禁食两次』（路18:12）」.
- The en lacks 只 (the Law "only" prescribed the Day of Atonement). Add "only".

**06-C4: Didache 8.1.** The Didache's "hypocrites" almost certainly means non-Christian Jews. A clause such as 「那里的『假冒为善的人』大概指不信的犹太人」 / "its 'hypocrites' probably means non-Christian Jews" lets the remark "the days changed, but Jesus' point may have been missed" do its work without readers taking over the label.

**06-C5: Isaiah 26:20.** In 深读 6:5-8 §1, the inner room with a shut door echoes Isa 26:20 (「进入内室，关上门」), which many note. It adds weight from the Old Testament, which is preferable to other background.

**06-C6: houses in Galilee.** In 深读 6:19-34 §1, the line on mud-brick walls overstates: Galilean houses were mostly fieldstone (basalt) laid in mud mortar. Write 「土坯或泥浆砌的石墙」 / "walls of mud brick or mud-mortared stone".

**Size:** 06 is 36.7 KB. S1 and S3 add about 400 B. Possible cuts:
- the Didache three-times-a-day clause in §1 (it is in 00);
- 「也是夸张的说法：连自己也不必一直记着账」;
- the 26:44 example (7:7 is enough).

---

# 07.md

## Should-fix

**07-S1: "how the whole Bible reads" overclaims.**
- **Location:** 深读 7:24-29 §3, zh 「把耶稣的话和耶稣自己连在一起，是整本圣经的读法」; en "Joining Jesus' words with Jesus himself is how the whole Bible reads".
- **Problem:** The step from the rock to Christ is a legitimate canonical reading, but it is presented as settled across Scripture. The reason for it should be stated: the New Testament applies Isa 28:16 to Christ.
- **Fix (zh):** 「新约把以赛亚书这块『根基石』应用在基督身上（罗9:33；彼前2:6），所以许多人把耶稣的话和耶稣自己连在一起读；比喻本身强调的是听了就去行。」
- **Fix (en):** "The New Testament applies Isaiah's foundation stone to Christ (Rom 9:33; 1 Pet 2:6), so many read Jesus' words together with Jesus himself; the parable itself stresses hearing and doing."
- Check that 罗9:33 does not trigger the 来/加 build trap; it follows 「；」 inside brackets, so it should be safe.

**07-S2: the 7:23 pastoral paragraph narrows the warning.**
- **Location:** 深读 7:21-23 §4, zh 「这几节警告的是自信满满、拿服事作凭据的人；而一个说「主啊，我什么都拿不出来，只有你」的人，不是……那一种人。」
- **Problem:** The verse's stated ground is ἀνομία, 「作恶的人」 / "workers of lawlessness". It warns people who call Jesus Lord and go on unrepentant, not only people proud of their service. The comfort also rests on a spoken formula, and 7:21 itself says spoken words are not enough. The pastoral aim (to comfort the anxious) is right; it should be anchored in Christ's knowing and in a life turned toward him, not in a sentence a person says.
- **Fix (zh):** 「这几节警告的是拿服事作凭据、口里称主却一直活在不法中不肯悔改的人。一个人若单单投靠基督，虽然软弱跌倒，仍然回到他那里认罪悔改，他就不是耶稣说『我从来不认识你们』的那一种人。」
- **Fix (en):** "These verses warn those who offer their service as credentials, calling him Lord while living on in lawlessness without repentance. Someone who takes refuge in Christ alone and, though weak and stumbling, keeps returning to him in repentance, is not the kind of person to whom Jesus says, 'I never knew you.'"
- The rest of the paragraph can stay.

**07-S3: the Golden Rule needs its Old Testament root.**
- **Location:** 深读 7:7-12 §4, the 「律法和先知」 and 「别处的说法」 bullets.
- **Problem:** Hillel, Tobit and Confucius are cited, but not Lev 19:18 「要爱人如己」, which Jesus himself quotes in 22:39. That is the obvious Old Testament root, and Old Testament background should come first.
- **Fix (zh):** In the 「律法和先知」 bullet: 「耶稣后来引用利未记『要爱人如己』（利19:18；22:39），说爱神和爱人两条诫命是……」.
- **Fix (en):** "Jesus later quotes 'love your neighbor as yourself' (Lev 19:18; Matt 22:39) and says that on the two commandments…"

**07-S4: the cross in the meditation should say "for us".**
- **Location:** Meditation, zh 「神的审判全落在他身上」; en "God's judgment fell on him in full".
- **Problem:** For a plain gospel statement, it should say whose judgment.
- **Fix (zh):** 「我们该受的审判全落在他身上」
- **Fix (en):** "the judgment we deserved fell on him in full"

## Consider

**07-C1: count (parity).** In 深读 7:1-6 §4, zh 「主要有几种理解」 lists two readings, while the en says "two main understandings". Change zh to 「主要有两种理解」.

**07-C2: date of the Hillel story.** Add 「（这故事记在几百年后编成的塔木德里）」 / "(a story recorded in the Talmud centuries later)".

**07-C3: more than conscience.** Rom 2:14–15 is used well. After 「也亲自活出来了」 consider adding 「并且借着他的死和复活赐人新心，叫人能这样行」 / "and through his death and resurrection gives the new heart that can do it". This keeps the difference from Confucius rooted in grace, not only in Jesus' example.

**07-C4: the two-ways text.** In 深读 7:13-20 §1, Jer 21:8 is an ironic echo of Deut 30:15 in the setting of surrender to Babylon. Lead with Deut 30:15/19 and make Jer 21:8 the "see also": 「看哪，我今日将生命与福乐，死亡与祸患，陈明在你面前」（申30:15）.

**07-C5: the scribes' method.** In 深读 7:24-29 §4, 「文士讲律法，常引某某拉比怎样说」 rests on later rabbinic sources. Write 「从后来的拉比文献看，文士讲律法常引前人的说法」 / "judging from later rabbinic writings, scribes taught by citing earlier authorities".

**07-C6: Psalm 42:7 in the meditation.** Applying Ps 42:7 to the cross is devotional typology, which is fine. Jonah 2:3 has the same words and links to 12:40 (passing mention only, which the brief allows). Either can stand; no change needed.

## Size: 07 is 38.1 KB; it needs about 3.1 KB of cuts, plus room for S1–S3 (about 500 B)

Byte figures cover both languages together.

| Cut | Location | Saves |
|---|---|---|
| a | 7:13-20 §1: delete the Luke 13 sentence (「有人问耶稣……（见路加福音第13章）。」 / "When someone asked Jesus … (see Luke 13).") | ~320 B |
| b | 7:13-20 §3: delete 「树和果子、心和口，路加福音第6章已经讨论过；」 / "The tree and its fruit … Luke 6;" (the opening section already points to Luke 6) | ~150 B |
| c | 7:13-20 §2: delete the Acts 20:29 sentence | ~110 B |
| d | 7:21-23 §2: delete the Gal 4:9 and 25:12 sentences (Amos 3:2 and 2 Tim 2:19 suffice) | ~380 B |
| e | 7:21-23 §3: delete the last sentence (「7:22那些人的话，全是……」); §4 makes the same point | ~220 B |
| f | 7:24-29 §2: delete Prov 10:25 | ~225 B |
| g | 7:24-29 §4: delete 「登山宝训开头是门徒到他跟前来……发出呼召。」 / "The Sermon begins … calls everyone who hears it." | ~325 B |
| h | 7:24-29 §1: shorten the wadi sentence to one clause | ~150 B |
| i | Meditation: delete 「这样的沙土不一定是房子……最亲的人身上。」 / "Such sand need not be a flat … closest to them." (it generalizes; the application reviewer may prefer a different cut) | ~380 B |
| j | Meditation: shorten the list 「做丈夫的脸面……那份感恩」 to two items | ~150 B |
| k | 7:7-12 §2: delete 「饼和鱼是加利利最平常的饭食；」 / "Bread and fish were the plainest food in Galilee;" | ~95 B |

Cuts a–k total about 2.5 KB. Adding a trim of the 7:1-6 §4 closing sentence (「紧接着论断讲分辨……天真无知」, ~250 B) and the 7:28-29 phrase 「又说自己是末日决定……（7:22-23）」, which repeats 7:21-23 §2 (~200 B), reaches about 3 KB. The safeguarding lines at 7:1 and 7:13-20 §4 should not be cut.

---

## Sound; keep

- **Grace before command:** the order of grace and forgiveness at 6:14–15 (18:33 first), and the 「所以」 of 7:12 grounded in the Father's giving.
- **Christ the judge:** in 7:21–23 and 7:28–29, Jesus decides who enters on "that day" and puts "these words of mine" where God's word stands. Clear witness to his deity.
- **The Son gives his Father:** "never 'our Father'" with John 20:17. Accurate, and a fine christological point carried into the meditation's ending.
- **Prayer:** Calvin 3.20.3 is used correctly. Persistence is not forbidden (26:44; 7:7), and praying together is not banned.
- **Epiousios:** the three readings are fairly set out, with "in practice the readings differ little".
- **6:13b:** handled carefully, and no meditation rests on it.
- **7:6:** read as discernment, with the explicit line that it does not call any people "dogs".
- **Confucius:** neither a foil nor treated as equivalent; Rom 2:14–15 is applied well.
- **Unanswered prayer:** 「这不是说我求什么就得什么」 with Gethsemane is sound.
- **Safeguarding:** the lists at 6:14–15, 7:1 and 7:15–20 are complete and well placed; the faithful-leader balance (1 Thess 5:13; 1 Pet 5:3) is good.
- **Little faith (6:30):** treated pastorally. Prosperity teaching is excluded at 6:33. The care line on anxiety and the line on fasting with eating disorders are sound.
- **The 07 meditation:** the rock is Christ, not my effort; the developer and the bank get no policy commentary; the lawful-petition line is right.

**Verdict:** 06 ready; 07 ready (apply the should-fix items, and make the size cuts before publishing).
---

## Applied (reviser)

**06 (zh and en):**
- Should-fix: S1–S4 applied as worded.
  - S1: merit wording now names Catechism 2010 and WCF 16.5–6, with "differ on whether it is merit".
  - S2: the fathers' eucharistic reading is now older than the Vulgate; the zh 由此 is gone.
  - S3: "has not truly received God's forgiveness" (18:34–35), plus the solemn-warning line.
  - S4: "forsaken in our place, our hypocrisy included".
- Consider C1–C6 applied:
  - C1: most scholars judge 6:13b not original; ESV footnote; CUV readers are not misled.
  - C2: Latin fathers (Augustine) read "evil".
  - C3: "a Pharisee" in Luke 18:12, and en "only".
  - C4: Didache "hypocrites" probably means non-Christian Jews.
  - C5: Isa 26:20 added (CUV 「进入内室，关上门」 checked).
  - C6: mud brick or mud-mortared stone.
- Cuts:
  - Didache three-times-a-day clause.
  - 「连自己也不必一直记着账」.
  - The 26:44 example.
  - The meditation's generalizing sentence ("such people are not only in the front row…"), which also removes a reader-address device.
- Size: 37.0 KB.

**07 (zh and en):**
- Should-fix: S1–S4 applied.
  - S1: Isa 28:16 applied to Christ, with Rom 9:33 and 1 Pet 2:6.
  - S2: the 7:23 paragraph is reworded as suggested.
  - S3: Lev 19:18 with 太22:39. I wrote 太22:39 explicitly, because a bare 22:39 after 利19:18 would be read as Leviticus.
  - S4: "the judgment we deserved".
- Consider:
  - C1: 两种理解.
  - C2: Hillel story date added.
  - C3: new heart through his death and resurrection.
  - C4: Deut 30:15 now leads. The reviewer's suggested zh wording was not CUV; I used the looked-up CUV text 「看哪，我今日将生与福，死与祸，陈明在你面前」 / ESV "See, I have set before you today life and good, death and evil", with 30:19, Ps 1:6 and Jer 21:8 as see-also.
  - C5: "judging from later rabbinic writings".
  - C6: no change.
- Cuts a–k all made, plus the 7:1-6 §4 closing sentence and the 7:28-29 repetition.
- Also: changed 「可是第三天，坟墓空了」 / "But on the third day the tomb was empty" to 「可是坟墓没有留住他」 / "But the tomb could not hold him", to avoid the retired third-day tag.
- Size: 36.2 KB.

**Safeguarding:** the lines at 6:14-15, 7:1 and 7:13-20 §4 are kept unchanged.

**Checks:**
- check_cuv_quotes: only dialogue, prayers, 家丑不可外扬 and the 论语 lines are flagged.
- Build: 267 entries; 37 tests pass; plans/books.json unchanged after restore.

**Note for the application reviewer:** 06's meditation still has the character reading 6:5-6 aloud at the prayer meeting while the sermons are on Matthew 6. That is close to the "character meets this very chapter in church" device banned after Luke; I left the scene, since it was not in the theology review.

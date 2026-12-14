# Matthew 16–17 theology review

**Verdicts**
- **16:** ready. 0 must-fix, 1 should-fix, 6 consider.
- **17:** ready after its must-fix item. 1 must-fix, 1 should-fix, 5 consider.

Neither chapter has a doctrinal error. These all hold:
- **Christ's deity and Sonship.**
  - In 16, 16:16 is the Father's revelation (16:17; 11:25-27), and "Son of God" means more than royal sonship (3:17; 17:5).
  - In 17, the face shines from Jesus himself, not reflected like Moses'. The Father's voice comes, and "the sons are free" (17:26) rests on 17:5 and 12:6.
- **The cross.**
  - 16's "must" (16:21) and "Get behind me" are read as a call back to following, not dismissal.
  - 17 handles "ransom" carefully: "the temple tax itself is not atonement".
  - Both meditations carry the cross plainly: Rom 8:32 "gave him up for us all", and Gal 4:4-5 with 17:22-23, "what he paid was not a coin but himself".
- **Works.** 16:27 with Ps 62:12 is rightly glossed: "not salvation by works … deeds show whether a person truly belongs".
- **16:18 and the keys.** The four readings are fair and correctly attributed, and the closing 要点 is neutral. One balancing sentence is needed (16-S1).

Files: /home/user/daily-walking/plans/books/matthew/16.md and /home/user/daily-walking/plans/books/matthew/17.md.

I edited no content files. I built once to run the tests and restored plans/books.json with `git checkout`. The working tree now shows only `plans/books/matthew/18.md` modified. That is the coordinator's revision, not mine.

**Checks run**
- **`check_cuv_quotes.py`.** 16 raised no flags. 17 flags only Master Mao's and the clerk's dialogue.
- **`bible_lookup.py`.** I looked up every cited verse, about 100 in all. All point where the drafts say. The CUV and ESV quotations match, including:
  - Isa 38:10 (elided correctly), Ps 9:13, Isa 22:22, Rev 3:7, John 20:23, John 1:42, Eph 2:20, 1 Cor 3:11
  - Ps 62:12, Rom 8:32, 2 Cor 11:27
  - Exod 24:16, 34:29, 30:12-13, Neh 10:32, Deut 18:15, 32:5, Zech 4:7
  - Gal 4:4-5, 1 Cor 9:19, Rom 14:13
  - Mark 8:15, 17, 29; 9:7, 29, 32; Luke 9:20, 28, 31, 35
- **`verse_refs.add_book_to_refs`.** I ran it on every line of both files. Every reference resolves to the intended book. 「（出24；王上19:8…）」 has no verse, so it is not linked. There are no traps.
- **Build and tests.** `build_book_plan.py` reported 281 entries; `pytest` passed 37 tests. books.json is restored.
- **Size.** 16 is 36.5 KB (slightly over target) and 17 is 34.9 KB.

---

## Answers to the drafter's questions

1. **16:2b-3.** Correct. The verses are absent from ℵ B (also X f13, the Curetonian and Sinaitic Syriac, Sahidic, and Origen). Metzger's two options are right: an insertion from a source like Luke 12:54-56, or an omission by scribes in Egypt, where a red morning sky does not mean rain. "Similar saying" is the right word, since Luke's wording differs.
2. **Pharisees and Sadducees; "little faith".**
   - Pharisees and Sadducees appear together at 3:7 and 16:1, 6, 11, 12. Correct.
   - "Often at odds (22:23)" is supported only by implication. Acts 23:6-8 states the conflict outright (16-C1).
   - The ὀλιγόπιστος list (6:30; 8:26; 14:31; 16:8) is correct.
   - At 17:20, ὀλιγοπιστία is the reading of ℵ B D Θ f1 f13, and the CUV's 「信心小」 follows it. The Byzantine text and the KJV read ἀπιστία, "unbelief" (17-C3).
3. **Mark 8:17, 16:12 and 13:51.** Correct. Matthew drops "Are your hearts hardened?" and adds 「门徒这才晓得」 (συνῆκαν, 16:12), which fits 13:51. Matthew does keep a milder rebuke, "Do you not yet perceive?" (16:9, 11), so "Matthew leaves it out" is accurate as worded.
4. **Jeremiah, Pan, 26:63.**
   - Only Matthew has Jeremiah: correct.
   - The Pan grotto at Banias is properly hedged ("the text does not say").
   - At 26:63 the high priest uses both titles: correct.
5. **16:16 against 14:33; the blessing.** The 14:33 contrast is fair and hedged ("many commentators"). The claim "only here does Jesus pronounce [the confessor] blessed" needs precision, since Jesus pronounces others blessed at 5:3-11, 11:6 and 13:16 (16-C2).
6. **Bar-Jonah and 「属血肉的」.**
   - Bar-Jonah means "son of Jonah". John 1:42 reads 「约翰的儿子西门」, and "Jonah as a short form of John" is properly hedged with "many think".
   - 「属血肉的」 / "flesh and blood" means a merely human source, rather than "human cleverness" (16-C3).
   - The 11:25-27 link is apt.
7. **Πέτρος, πέτρα and *kēpā*.** Correct. The draft rightly does not lean on any stone/rock difference between Petros and petra. That distinction is Attic, not Koine.
8. **The four readings of "this rock".** All the attributions hold.
   - **(a) Peter as confessing apostle.** Carson (EBC) holds that the rock is Peter as confessor, with the apostles, and without successors; France (NICNT) and Blomberg (NAC) say the same. Oscar Cullmann argued it in *Peter: Disciple, Apostle, Martyr* (1952). He was an Alsatian Lutheran, and "the Lutheran scholar" is fair.
   - **(b) Peter's confession.**
     - **Chrysostom:** *Homilies on Matthew* 54.3 (NPNF numbering) says "upon this rock; that is, on the faith of his confession". "Often cited for this reading" is a careful hedge, since Chrysostom also exalts Peter elsewhere.
     - **Luther:** he read the rock as faith in Christ, or Christ himself, against the papal reading.
     - **Calvin:** in his commentary on Matt 16:18 and in the *Institutes* 4.6.6, the church is built on the faith and doctrine Peter confessed.
   - **(c) Christ himself.** Augustine does say this in *Retractationes* 1.21. Some editions number it 1.20.1. There he says he once followed Ambrose's hymn and took the rock as Peter, but more often as Christ, and "let the reader choose". "Sometimes" understates how often he gave this reading (16-C4).
   - **(d) Peter and his successors.** *Pastor Aeternus* (1870), chapters 1-2, is correct, and so are CCC 552-553 and 881.
   - **The 要点.** It is neutral.
   - **The paragraph after the readings.** It ends on a Protestant argument and needs one balancing sentence (16-S1).
9. **「教会」, ekklēsia, "gates".**
   - Among the Gospels, ἐκκλησία occurs only at Matt 16:18 and 18:17. Correct.
   - The LXX often uses it to render *qāhāl*. Correct.
   - "Gates of Sheol" (Isa 38:10) and "gates of death" (Ps 9:13) are correct. "Many take it" is a fair hedge; the other reading is hostile powers on the attack.
10. **The keys.** Isa 22:22 and Rev 3:7 are correct, and so is the steward imagery. Bind/loose as forbid/permit and condemn/acquit is correct. 23:13, 18:18 and John 20:23 are all apt.
11. **ἔσται δεδεμένον.** Properly hedged. The ESV footnote reads "Or *shall have been bound*".
12. **The traditions on the keys.**
    - Heidelberg Q83-85 (preaching and discipline) and WCF 30 (Of Church Censures) are correct.
    - "Later editions" of the Small Catechism is the right way to put the Lutheran Office of the Keys section, since it is not from Luther's own hand.
    - CCC 553 and 1444-1445 are correct. 1444 quotes *Lumen Gentium* 22 on the college of apostles "united to its head".
13. **16:23 and 16:27.**
    - σκάνδαλον as a stumbling stone set against the rock is a widely noted contrast (cf. Isa 8:14).
    - ὕπαγε σατανᾶ at 4:10 and ὕπαγε ὀπίσω μου at 16:23 are correctly linked. "Back behind me" as a follower's place is good, and 16:24 has ὀπίσω μου too.
    - Ps 62:12 is correct (LXX 61:13).
14. **16:28.** The pointer back to Luke 9 is fine.
15. **The transfiguration.**
    - Exod 24:16 is correct.
    - "Tradition Tabor" (from Origen and Cyril onward) and "Hermon, many" are fair.
    - "The face only in Matthew" is wrong (17-M1).
    - Exod 34:29 and 13:43 are apt.
    - On the voice at 17:5: only Matthew's transfiguration voice has "with whom I am well pleased" (Mark 9:7 and Luke 9:35 lack it). The draft's statement is accurate, and the Isa 42:1 and 12:18 echo is right.
16. **προσέρχομαι with Jesus as subject.** The verb occurs about 50 times in Matthew, and with Jesus as subject I find only 17:7 and 28:18. The claim holds and is a commonly noted feature (e.g. France).
17. **Epilepsy.** "Moonstruck" (σεληνιάζομαι) occurs only at 4:24 and 17:15. Correct. "The Bible does not say epilepsy is always demonic" is the right care line, and it matches 15-C3's precision. Deut 32:5 LXX (γενεὰ σκολιὰ καὶ διεστραμμένη) matches διεστραμμένη, and the golden-calf parallel is hedged with "some note".
18. **17:20.** Zech 4:7 is apt, and qualifying the saying by 26:39 is exactly right. The rabbinic idiom "uprooter of mountains" (b. Berakhot 64a) could be added, but this is optional.
19. **17:21 and Mark 9:29.** Correct. ℵ* B Θ and others lack 17:21. "And fasting" at Mark 9:29 is absent from ℵ* B. "No doctrine rests on this verse" is good.
20. **17:23 and παραδίδωμι.** Correct: Mark 9:32 "did not understand", against Matthew's "greatly distressed". The παραδίδωμι thread (26:2; 27:26) is correct.
21. **The temple tax.**
    - Exod 30:12-13 and Neh 10:32 are correct. The census half-shekel became an annual tax later, so "root" is the right word.
    - The tax was diverted to Jupiter after 70 (Josephus, *J.W.* 7.218). Correct.
    - The civil-tax minority view is fairly answered from τὰ δίδραχμα.
    - "Sons" is a plural υἱοί. Correct.
    - The σκανδαλίζω / σκάνδαλον link is correct.
    - A stater was a tetradrachm, and the ESV renders it "shekel" (the Tyrian shekel). Correct.
    - "Commanded, not narrated" is hedged with "some note".
    - The ransom picture is hedged, and the draft says plainly that the tax is not atonement. Good.
22. **Meditation facts.**
    - **The fishing ban:** the ten-year ban on the main stem of the Yangtze and on Dongting and Poyang lakes began on 1 January 2021. Correct.
    - **Pension subsidies:** subsidies for fishermen who gave up fishing (退捕渔民) to join basic old-age insurance exist widely. Eligibility hangs on being registered as a 退捕渔民, so "the licence was in my father's name" is a plausible obstacle.
    - **Finless porpoises:** more sightings in Dongting since the ban have been widely reported.
    - **Boats sunk as fish shelters:** I know of no such reports. See 17-S1.

**Pastoral safety**
- **16 (段弟兄).** No promise that the stall survives: "These words do not promise that the stall will survive", with 2 Cor 11:27. The protector-deity view is named and refused. The extra bowl is "not a bargain with the Lord". His answer to the street sweeper ("I don't know whether the stall will stay; I forgot who he is") is right. The lawful-channels line is present.
- **17 (毛师傅).** No money promise: "This does not mean a pension will turn up in a fish's mouth". The paperwork and appeal through proper channels are his to do. Grace comes first: he "no longer needs to prove who he is". The apology to the clerk is not the ending. The application reviewer may weigh it against the "no in-person apology endings" rule, but theologically it is fine.

---

## Chapter 16 findings

**16-S1 — should-fix (balance in the readings of "this rock").** Section 深读 16:18-20 §1, the paragraph after the four readings.
- **The sentences:**
  - zh: 「经文本身没有提到继承人。」
  - en: "The text itself says nothing of successors."
- **Problem:** The statement is true, but closing on it makes it the paragraph's last word and tilts the four symmetric readings toward the Protestant side. Catholic interpreters answer from the steward imagery the draft itself cites: Isa 22:22 describes an office that passes from Shebna to Eliakim.
- **Fix (zh):** 「天主教释经者则回应说，以赛亚书22章管家的钥匙本是一个代代相传的职分；新教释经者认为，经文本身并没有提到继承人。」
- **Fix (en):** "Catholic interpreters reply that the steward's key in Isaiah 22 belonged to an office that passed from one holder to the next; Protestant interpreters answer that the text itself says nothing of successors."

**16-C1 — consider.** Section 深读 16:1-12 §1: "The two parties were often at odds (22:23)."
- **Problem:** 22:23 shows the Sadducees' doctrine; Acts 23:6-8 shows the conflict.
- **Fix (zh):** 「（22:23；参徒23:6-8）」
- **Fix (en):** "(22:23; see Acts 23:6–8)"

**16-C2 — consider (precision).** Section 深读 16:13-17 §3.
- **The sentences:**
  - zh: 「耶稣也只在这里宣告认信的人有福」
  - en: "only here does Jesus pronounce him blessed"
- **Problem:** Jesus pronounces others blessed elsewhere (5:3-11; 11:6; 13:16). What is unique is a blessing spoken to one named person for his confession.
- **Fix (zh):** 「全书只有这里，耶稣指名宣告一个人有福」
- **Fix (en):** "only here in the book does Jesus pronounce a named individual blessed"

**16-C3 — consider.** Section 深读 16:13-17 §4.
- **The sentences:**
  - zh: 「『属血肉的』是指人的聪明」
  - en: "'Flesh and blood' means human cleverness"
- **Problem:** The idiom means a merely human source (cf. Gal 1:16), not only intelligence.
- **Fix (zh):** 「『属血肉的』是指人，人的来源、人的聪明都在内」
- **Fix (en):** "'Flesh and blood' means any merely human source"

**16-C4 — consider.** Section 深读 16:18-20 §1 (c).
- **The sentences:**
  - zh: 「奥古斯丁曾经这样解释」
  - en: "Augustine sometimes explained it this way"
- **Problem:** He gave this reading often, especially in his later sermons and tractates (e.g. *Tractates on John* 124.5).
- **Fix (zh):** 「奥古斯丁常常这样解释」
- **Fix (en):** "Augustine often explained it this way"
- **Also:** You may add "(1.20 in some editions)" after *Retractationes* 1.21.

**16-C5 — consider.** Section 深读 16:18-20 §1 (b). If a section number is wanted, Chrysostom's line is *Homilies on Matthew* 54.3 (NPNF): 「《马太福音讲道集》54.3」.

**16-C6 — consider (size).** 16 is 36.5 KB. Two cuts leave the doctrine untouched:
- The 16:1-12 要点 largely repeats §3.
- In §4 of 深读 16:18-20, the closing "All agree…" line duplicates the section 要点.

---

## Chapter 17 findings

**17-M1 — must-fix (factual).** Section 深读 17:1-13 §2.
- **The sentences:**
  - zh: 「只有马太写到他的脸。」
  - en: "Only Matthew mentions his face."
- **Problem:** Luke 9:29 also mentions his face: 「他的面貌就改变了」 / "the appearance of his face was altered". What is Matthew's own is that the face "shone like the sun".
- **Fix (zh):** 「只有马太说他的脸『明亮如日头』（路加只说他的面貌改变了，路9:29）。」
- **Fix (en):** "Only Matthew says his face 'shone like the sun' (Luke says only that its appearance was altered, Luke 9:29)."

**17-S1 — should-fix (factual, as the drafter suspected).** Section 默想 / Meditation.
- **The sentences:**
  - zh: 「那条船后来和几条老船一起，被拖到保护区的湖湾里沉下去，给鱼做窝。」 and the ending 「那下面，沉着他的老木船。」
  - en: "Later it was towed with a few other old boats into a bay of the reserve and sunk, to give the fish a place to shelter" and "down below lay his old wooden boat".
- **Problem:** I know of no reports that retired fishing boats were sunk in Dongting as fish shelters. As far as I know, the publicized practice under the ban was buying the boats back and dismantling them (拆解), with a few kept for display. Sinking painted, fuel-soaked wooden boats in a reserve would also cut against the ban's ecological aim. Unless the drafter has a source, change both places.
- **Fix, the sinking (zh):** 「那条船后来和别的渔船一起，被拖去拆了。拆船那天他去了，站在堤上，一句话也没说。」
- **Fix, the sinking (en):** "Later it was towed away with the other boats and broken up. He went to watch the day it was taken apart and stood on the dyke without a word."
- **Fix, the ending (zh):** 「那片水湾，正是他从前泊船的地方。」
- **Fix, the ending (en):** "That bay was where his boat used to moor."

**17-C1 — consider.** Section 深读 17:1-13 §2: "Jesus' glory shines from himself."
- **Problem:** The contrast is sound doctrine, but it is drawn by inference.
- **Fix (zh):** 「许多人注意到」
- **Fix (en):** "many note that"

**17-C2 — consider.** Section 深读 17:14-23 §3. For "moving mountains" as an idiom, the rabbinic phrase "uprooter of mountains" for a great teacher (b. Berakhot 64a) could stand beside Zech 4:7. Optional.

**17-C3 — consider (textual).** Section 深读 17:14-23 §3.
- **The sentences:**
  - zh: 「这里的『信心小』，和16:8的『小信』是同一组词」
  - en: "'Little faith' here belongs with 'little faith' in 16:8"
- **Problem:** The claim is true of the text the CUV and ESV follow, but the KJV reads "unbelief" here.
- **Fix:** A brief note avoids reader confusion.
  - zh: 「（英文钦定本所根据的抄本作『不信』）」
  - en: "(the manuscripts behind the KJV read 'unbelief')"

**17-C4 — consider.** Section 深读 17:24-27 §1: "Its root is in Exodus."
- **Problem:** Exodus describes a census payment. The annual tax developed later (Neh 10:32; m. Shekalim).
- **Fix (zh):** 「后来才成为每年的税」
- **Fix (en):** "it later became an annual tax"
- **Note:** The draft half-says this already with Nehemiah, so the change is small.

**17-C5 — consider.** Section 深读 17:24-27 §3: "'Sons' is plural … many think it includes the disciples."
- **Problem:** Some take the plural as part of the general comparison ("kings' sons") rather than a reference to the disciples.
- **Fix:** "many think" already hedges this. You could add 「也有人认为复数只是比方本身的说法」 / "others take the plural as part of the general comparison". Optional.

---

## Sound and to keep

**Chapter 16**
- 16:2b-3 with Metzger's two options.
- The Pharisee-Sadducee pairing.
- Matthew's "they understood" against Mark 8:17.
- Jeremiah, and the hedged Pan contrast.
- 16:16 set against Mark, Luke and 14:33.
- Bar-Jonah with John 1:42.
- Πέτρος / πέτρα / *kēpā* without over-reading.
- Four readings of the rock, each accurately attributed:
  - Carson, France, Blomberg, Cullmann;
  - Chrysostom, Luther, Calvin;
  - Augustine's *Retractationes*;
  - *Pastor Aeternus* and the CCC.
- A neutral 要点.
- ἐκκλησία, and the gates of Sheol and of death.
- Isa 22:22 and Rev 3:7.
- Bind and loose.
- The hedged future perfect.
- The Reformed, Lutheran and Catholic views of the keys, each correctly sourced.
- From rock to stumbling stone, with 4:10 and "behind me".
- 16:27 with Ps 62:12 and the works caveat.
- In the meditation: Rom 8:32 with 2 Cor 11:27, explicitly no promise.

**Chapter 17**
- The Sinai echoes (Exod 24:16; 34:29; Deut 18:15).
- Moses and Elijah, with the readings combined.
- 17:5 as the baptism voice word for word, plus Isa 42:1 and Deut 18:15.
- προσέρχομαι with Jesus as subject only at 17:7 and 28:18, a fine and accurate observation.
- 17:13 against Mark.
- The epilepsy care line.
- Deut 32:5.
- Mustard-seed faith resting on the One, qualified by 26:39.
- The 17:21 and Mark 9:29 textual note.
- παραδίδωμι.
- A careful temple-tax section: the two drachmas, Jupiter after 70, the plural "sons", σκανδαλίζω, the stater, "commanded, not narrated", and a ransom picture that is not atonement.
- In the meditation: Gal 4:4-5 with 17:22-23, "not a stranger but a son", and no money promise.

**Verdict:**
- **16:** ready, with 16-S1 recommended.
- **17:** ready after must-fix item 17-M1, with 17-S1 strongly recommended.

## Applied (reviser)

**16:**
- **S1:** the paragraph after the four readings of the rock now ends with both sides. The Catholic reply is that the Isaiah 22 steward's key was an office handed on; the Protestant answer is that the text names no successors.
- **C1:** 「（22:23；参徒23:6-8）」 / "(22:23; see Acts 23:6–8)". The build reads this as Acts.
- **C2:** "only here in the book does Jesus pronounce a named individual blessed".
- **C3:** 「属血肉的」 now means any merely human source.
- **C4:** Augustine "often" explained it this way, with *Retractations* 1.21 noted as 1.20 in some editions.
- **C5:** Chrysostom's *Homilies on Matthew* is now cited as 54.3.
- **C6:** cut the 16:1-12 要点 and the "All agree…" line on the keys. Size went from 36.5 to 36.2 KB.

**17:**
- **M1:** only Matthew says his face "shone like the sun"; Luke says only that its appearance was altered (Luke 9:29). I looked up that verse first.
- **S1:**
  - **Earlier paragraph:** the boat is now towed away with the other boats and broken up, and he watches it taken apart from the dyke.
  - **Ending:** "down below lay his old wooden boat" became "that bay was where his boat used to moor". The porpoise ending is unchanged.
  - No other echoes of the sunken boat remain. The only "沉"/"sank" left is the porpoise diving back under.
- **C1:** "many note that" Jesus' glory shines from himself.
- **C3:** added a note that the KJV's underlying text reads "unbelief". In zh I wrote 不信 without quote marks so the quote check does not flag it.
- **C4:** the temple tax's root is the census payment in Exodus, which later became an annual tax.
- **C5:** added that others take the plural "sons" as part of the general comparison.

Skipped: 17-C2 (optional); the m. Shekalim reference under 17-C4.

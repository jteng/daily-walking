# Matthew 08–09 theology review

**Verdicts:** 08 is ready after its must-fix item (1 must-fix, 4 should-fix, 6 consider). 09 is ready after its must-fix item (1 must-fix, 4 should-fix, 7 consider). Neither chapter has a doctrinal error. The deity of Christ (9:3, 26:65, "who is standing before them"), substitution (08 meditation: the bird that dies and the one that goes free; 09 meditation: Gen 22:8 with Heb 10:12, "mercy God himself paid for") and grace before any step all hold. Files reviewed: /home/user/daily-walking/plans/books/matthew/08.md and /home/user/daily-walking/plans/books/matthew/09.md.

**Checks run:**
- `check_cuv_quotes.py` on both files. The only flags are dialogue and prayers (「不用，不用」「我自己来」「主啊，你肯……」; 「你们还配来教会吗」 and the boy's lines). No CUV misquotes.
- I looked up every cited verse with `bible_lookup.py`. All point where the drafts say, and the English quotations match the ESV.
- I ran every reference line through `verse_refs.add_book_to_refs`. Each reference resolves to the intended book (路7:3、6; 林前15:20；罗8:23；启21:4; 何2:19；赛62:5; 可2:14；路5:27 etc.). No traps.
- Both chapters are consistent with 00: ten formula quotations with 8:17 among them; "Son of David" about ten times; authorship hedged in 09 (「如果这卷书确实和马太有关（见导读）」); Hos 6:6 twice; little faith (8:26).
- I did not run the build.

## Answers to the drafter's twelve questions

1. **4:23 / 9:35 inclusio; ten miracles in three groups.** Correct and properly hedged ("many note"). The Greek of the two verses is very close (4:23 adds "all Galilee" and "among the people"; 9:35 has "all the cities and villages"), so 「几乎一字不差」 is acceptable. One point of precision: the three groups are three groups of three *stories* (nine accounts). They contain ten miracles because 9:18-26 has two. See 08-C1.
2. **8:17 and Isa 53:4.** Matthew does render the Hebrew (ḥŏlāyēnû "sicknesses", makʾōbênû "pains") independently with ἀσθενείας / νόσους. The LXX, however, translates only the *first* noun as "sins": οὗτος τὰς ἁμαρτίας ἡμῶν φέρει καὶ περὶ ἡμῶν ὀδυνᾶται ("bears our sins and suffers pain for us"). "Renders them 'sins'" is inaccurate (08-M1). The two views of healing in the atonement are a sound core, but the first view needs to be stated more fairly (08-S2).
3. **Bornkamm 1948.** Correct: "Die Sturmstillung im Matthäus-Evangelium," *Wort und Dienst* 1 (1948); in English in *Tradition and Interpretation in Matthew* (1963). The draft states the thesis fairly. Matthew's order is also correct: the little-faith rebuke comes *before* the calming (8:26), whereas Mark has calming and then rebuke (Mark 4:39-40).
4. **Two demoniacs.** Augustine (*De consensu evangelistarum* 2.24.56) does argue that Mark and Luke name the more prominent one. The Deut 19:15 "two witnesses" reading is a real option. 「时候还没有到」 is Matthew-only: Mark 5:7 and Luke 8:28 lack it, as checked. One sentence overstates (08-S3).
5. **8:11-12 as an intra-Jewish prophetic warning.** Sound, and consistent with 00. The OT background via Ps 107:3 needs a correction (08-S1).
6. **9:8 "authority to men."** Both views are stated fairly. The synthesis ("belongs to the Son of Man … he proclaims that forgiveness through his disciples") is declarative, not priestly, and is Reformed-safe (cf. WCF 30.2). Keep it.
7. **Matthew/Levi.** The views are fair. 「税吏马太」 appears only in Matthew's list: Mark 3:18, Luke 6:15 and Acts 1:13 were all checked and none has "tax collector." "Most interpreters" is slightly strong (09-C2).
8. **Hos 6:6.**
   - Hebrew ḥesed: correct.
   - CUV 「良善」, ESV "steadfast love": correct.
   - LXX ἔλεος: correct.
   - The comparative "not…but" reading is correct and supported by the parallel line 「喜爱认识神，胜于燔祭」 and by 1 Sam 15:22.
   - Only Matthew quotes it, at 9:13 and 12:7: correct. Mark 12:33 is an echo, not a quotation.
   - "Go and learn": the formula (צא ולמד) is attested in *later* rabbinic writings, so it needs the same hedge applied in 07 (09-C1).
9. **"Sinners."** Both options are fair (the openly lawless, cf. E. P. Sanders; or also the ʿam hāʾāreṣ in Pharisaic eyes, cf. Jeremias). No names are needed.
10. **9:15 and 9:17.** "Taken away" as the first veiled hint of his death is right for Matthew and properly hedged. The second reading of 9:17 misidentifies what "both" refers to (09-S2).
11. **Mishnah *Ketubbot* 4.4 and 9:27.** The Mishnah citation is correct: even the poorest man must hire at least two flutes and one wailing woman for his wife's burial. 9:27 is the first time anyone addresses Jesus as Son of David (1:1 is a title; 1:20 is Joseph), so "first suppliant use" is correct. It could even be strengthened.
12. **Typology.**
    - Lev 14:4-7 is hedged ("many Christians have seen a picture"), and that is acceptable (08-C5).
    - Gen 22:8 with Heb 10:12 is classic typology (cf. John 1:29), and both quotations are exact CUV and ESV.
    - The 09 meditation states plainly that "God desires mercy" does not mean no sacrifice is needed. That move is theologically sound.

**The leprosy care line (08) is accurate:**
- Hansen's disease is curable.
- China provides multi-drug therapy (MDT) free through its national programme (WHO-supplied MDT).
- Patients become non-infectious soon after starting MDT; cured people do not transmit it.
- Handshakes and shared meals are safe.

The story details also fit:
- MDT reached China in the 1980s, with the national rollout around 1986.
- Two years of treatment matches the original WHO regimen of 24 months for multibacillary cases.
- Liangshan has many such villages, many now officially called 康复村.

## 08 findings

**08-M1 (must-fix). Location:** 深读 8:14-17 §3, 「希伯来文这两个词可以指疾病和痛苦；七十士译本却译成「罪」。」 / "the two Hebrew words can mean sickness and pain, while the Septuagint renders them 'sins.'"
- Problem: The LXX turns only the first noun into "sins" and renders the second line "suffers pain for us." Saying it renders "them" as sins is factually wrong.
- Fix: zh 「希伯来文这两个词可以指疾病和痛苦；七十士译本却把前一句译成「他担当我们的罪」，后一句译成「为我们受痛苦」。许多人注意到，马太没有跟七十士译本，而是贴近希伯来文。」 en "the two Hebrew words can mean sickness and pain, while the Septuagint turns the first line into 'he bears our sins' and the second into 'suffers pain for us.' Many note that Matthew does not follow the Septuagint here but stays close to the Hebrew."

**08-S1 (should-fix). Location:** 深读 8:5-13 §3, 「把人「从东从西，从南从北」招聚回来（诗107:3）」 / "gathering people 'from the east and from the west, from the north and from the south' (Ps 107:3)."
- Problem: Ps 107:3 (like Isa 43:5-6) is about gathering *Israel's exiles*. The draft's own 「招聚回来」 betrays this, but the text never says so. It implies that the psalm predicts the Gentiles' coming. The real force of 8:11 is that Jesus applies regathering language to Gentiles, a striking reversal. A minority (e.g. Davies and Allison) also argue that the "many" are diaspora Jews; this view should be named, since the draft cites a verse that supports it.
- Fix: zh 「先知早说过，神要「为万民」在山上设摆筵席（赛25:6）。诗篇和以赛亚书说神要把分散的以色列人「从东从西」招聚回来（诗107:3；参赛43:5-6）；耶稣在一个外邦军官面前用这句话，意思是来坐席的还有外邦人。多数人这样理解；也有学者（例如威廉·戴维斯和戴尔·艾利森）认为这里指分散在各地的犹太人。」 en "The prophets had said that God would make 'for all peoples' a feast on his mountain (Isa 25:6). The psalm and Isaiah speak of God gathering scattered Israel 'from the east and from the west' (Ps 107:3; see Isa 43:5–6); Jesus says it over a Gentile officer, so that Gentiles too will sit at the table. Most read it so; some (W. D. Davies and Dale C. Allison, for example) think the 'many' are diaspora Jews."

**08-S2 (should-fix). Location:** 深读 8:14-17 §4, the first bullet 「现在必定得医治：有些医治运动和成功神学（健康财富福音）认为……」, and the closing 「病没有好的人，不是信心不够。」 / "Those who are not healed do not lack faith."
- Problem 1: The first option merges two positions. Classic Pentecostal and holiness teaching holds that healing is "provided in the atonement" and may be sought by faith now. The prosperity extreme holds that healing is guaranteed and that failure means a lack of faith. Many Chinese believers sit in the first tradition, and putting it under 成功神学 caricatures it.
- Problem 2: The flat "do not lack faith" over-corrects. Matthew does link faith and healing (9:29; 13:58). The pastoral point is that one cannot *infer* a lack of faith from illness.
- Fix:
  - First bullet, zh: 「现在就可以凭信心支取：一些五旬节和医治运动的传统认为，医治已经包括在救赎里，信徒可以凭信心现在支取；极端的说法（常见于成功神学）更说只要信心足够就一定得医治，没有得医治就是信心不够。」 en "Available now by faith: some Pentecostal and healing-movement traditions hold that healing is included in redemption and may be claimed by faith now; an extreme form (common in the prosperity gospel) says that with enough faith healing is certain, and that those not healed lack faith."
  - Add a line showing what the two agree on, zh: 「两种看法都承认，医治的根源在基督的工作里；分别在于什么时候完全得着。」 en "Both agree that healing flows from Christ's work; they differ on when it is fully received."
  - Closing line, zh: 「不能因为病没有好，就断定一个人信心不够：保罗的刺没有挪去，提摩太常常患病，特罗非摩病了，保罗只好留下他（林后12:7-9；提前5:23；提后4:20）。」 en "No one may conclude from an illness that remains that the sick person lacks faith: Paul's thorn was not removed, Timothy was often ill, and Paul left Trophimus sick (2 Cor 12:7–9; 1 Tim 5:23; 2 Tim 4:20)."

**08-S3 (should-fix). Location:** 深读 8:28-34 §1, 「两种说法都不认为记载彼此矛盾。」 / "Neither view thinks the accounts contradict each other."
- Problem: As stated, this is true only if the "two witnesses" view also holds that there really were two men. Some scholars hold a literary-doubling view, e.g. that Matthew adds a second man to make up for omitting the Capernaum exorcism (Mark 1:23-28; Gundry; Davies and Allison consider it). That view does treat the number as Matthew's creation. The brief also lists "a literary pattern (some)," and the draft leaves it out.
- Fix: zh 「也有人注意到马太常写「两个」（9:27；20:30），认为马太看重律法所要求的两个见证人（申19:15），所以把两个人都记下来。按这两种理解，记载并不矛盾：有两个人，马可和路加只写了其中一个。另有学者认为「两个」只是马太的写作手法，例如补上他略去的迦百农那次赶鬼（可1:23-28）。」 en "Others note that Matthew often has 'two' (9:27; 20:30) and think he records both men because the Law requires two witnesses (Deut 19:15). On either reading the accounts do not conflict: there were two men, and Mark and Luke tell of one. Some scholars instead think the 'two' is a literary device of Matthew's, for example to make up for the Capernaum exorcism he omits (Mark 1:23–28)." (Check the trap: 可1:23 after 例如补上…（ is safe inside its own bracket.)

**08-S4 (should-fix). Location:** 深读 8:14-17 §2, 「从长大麻风的、外邦人、到一个女人：这三个在当时的会堂里都不能站在前面的人」 / "three people who could not stand at the front of a synagogue then."
- Problem: The claim is historically loose. Lepers were excluded altogether. Gentile God-fearers did attend synagogues, and women attended too. The person healed in the second story is the centurion's servant, not the Gentile himself. The point the draft wants is marginality in Israel's religious life.
- Fix: zh 「从长大麻风的，到一个外邦军官（和他的仆人），到一个女人：在当时以色列的宗教生活里，这三种人都站在边缘。」 en "A leper, a Gentile officer (and his servant), a woman: in Israel's religious life then, all three stood at the margins."

**08-C1 (consider). Location:** 本章脉络, 「第八、九章记了十个神迹，许多人把它们分成三组」 / "record ten miracles, which many group in three sets."
- Suggestion: add 「（九段记载，其中一段有两个神迹）」 / "(nine accounts, one with two miracles)" so that the 3+3+3 grouping adds up.

**08-C2 (consider). Location:** 深读 8:1-4 §1, 「耶稣从山上下来……第一个来到他面前的」 / "the first to reach him."
- Problem: Mark (1:40) and Luke (5:12) place this healing elsewhere. Matthew's order is at least partly topical, and many note that 8-9 are arranged by theme. The meditation already says 「马太把这件事放在……第一个位置」.
- Fix: in §1 write 「在马太的安排里，第一个来到他面前的」 / "In Matthew's arrangement, the first to reach him."

**08-C3 (consider). Location:** 深读 8:14-17 §1, 「马可和路加说有人「为她求」耶稣」.
- Problem: 「为她求」 is Luke 4:38's CUV wording; Mark 1:30 has 「就有人告诉耶稣」. The English is fine.
- Fix: 「马可说有人告诉耶稣，路加说有人「为她求」耶稣」.

**08-C4 (consider). Location:** 深读 8:1-4 §1, 「用的是马太常用来指敬拜的词」 / "the word Matthew often uses for worship."
- Problem: προσκυνέω also covers homage, and the leper may not yet grasp who Jesus is.
- Fix: add 「至少是深深的敬意；马太的读者会听出更多」 / "at least deep homage; Matthew's readers will hear more."

**08-C5 (consider). Location:** Meditation, Lev 14 paragraph.
- Problem: The rite takes place after the priest finds the man already healed (Lev 14:3). The atonement offerings proper follow in 14:10-20. Some typologists see both birds as Christ (death and resurrection) rather than the freed bird as the cleansed person. The current hedge ("许多基督徒在这里看见一幅图画") is adequate.
- Fix (optional): add 「（也有人把两只鸟都看作基督的死和复活）」 / "(others see both birds as Christ's death and resurrection)", or leave it as it is.

**08-C6 (consider). Location:** 深读 8:28-34 §1.
- Suggestion: cite Augustine as the brief's style requires: 奥古斯丁《福音书的和谐》2.24.56 / Augustine, *De consensu evangelistarum* 2.24.56. (The Chinese reviewer should confirm the title.)

## 09 findings

**09-M1 (must-fix). Location:** Meditation, 「他摸了长大麻风的人，那人就洁净了；他和税吏同桌，马太就跟了他。」 / "he sat at table with tax collectors, and Matthew followed him."
- Problem: This reverses the narrative. Matthew followed at the call (9:9), and the meal came afterwards (9:10).
- Fix: zh 「他摸了长大麻风的人，那人就洁净了；他呼召坐在税关上的马太，马太就跟了他，然后他又和税吏罪人同桌。」 en "He touched a leper, and the leper was clean; he called Matthew from the tax booth, and Matthew followed him; then he sat at table with tax collectors and sinners."

**09-S1 (should-fix). Location:** 深读 9:18-26 §1, 「管会堂的一开口就说：「我女儿刚才死了……」他求的不是医治，而是复活。」 / "My daughter has just died … He asks not for healing but for resurrection."
- Problem: A major evangelical harmonization point is missing. Mark 5:23 has 「快要死了」 and the news of death arrives later (Mark 5:35); Luke 8:42 likewise. Mark 05 and Luke 08 in this study do not address Matthew's form, so it falls to this chapter. The standard view, from Augustine (*De consensu* 2.28.66) to Carson and Blomberg, is that Matthew compresses: he gives the substance of the father's plea in its final form, including what the messengers soon reported.
- Fix: add zh 「马可和路加说他起初求的时候女儿「快要死了」，后来才有人来报她死了（可5:23、35）。奥古斯丁以来，许多人认为马太把整件事压缩了，直接写出父亲最后所求的。」 en "Mark and Luke say the girl was 'at the point of death' when he first asked, and that news of her death came later (Mark 5:23, 35). Since Augustine, many have taken Matthew to be compressing the account, giving the father's plea in its final form."

**09-S2 (should-fix). Location:** 深读 9:14-17 §3, 「也有人认为马太特意加上「两样」，是不愿让人轻看旧的」 / "Others think Matthew added 'both' so that the old would not be despised."
- Problem: Grammatically, "both" refers to the *new* wine and the *new* wineskins. Neither is "the old." The second reading as worded misreads the text. What interpreters actually argue is that Matthew's interest in *preservation* (nothing is lost) fits his concern for continuity with the Law (5:17; 13:52). The 要点 then builds on the misreading.
- Fix: zh 「也有人注意到，马太关心的是「保全」：在文法上「两样」是新酒和新皮袋，可是马太加上这句，显出他看重的是什么都不失落，这和耶稣说他来「乃是要成全」（5:17）、天国的文士「从他库里拿出新旧的东西来」（13:52）是一致的。」 en "Others note that Matthew's addition stresses preservation. Grammatically 'both' are the new wine and the new skins, but Matthew's interest is that nothing be lost, in keeping with Jesus' coming 'to fulfill' (5:17) and the scribe who 'brings out of his treasure what is new and what is old' (13:52)." The 要点's 「他不是来轻看旧约，而是来成全它」 can then stand as a summary of Matthew's theology rather than of the verse.

**09-S3 (should-fix). Location:** 深读 9:27-38 §1, 「以赛亚说，弥赛亚的日子「瞎子的眼必睁开」（赛35:5）」 / "Isaiah says that in the Messiah's day…"
- Problem: Isa 35:4-5 speaks of *God himself* coming to save: 「你们的神必来……他必来拯救你们。那时，瞎子的眼必睁开」. "The Messiah's day" weakens both the exegesis and the Christology that Matthew intends (cf. 11:5).
- Fix: zh 「以赛亚说，「你们的神必来……拯救你们。那时，瞎子的眼必睁开」（赛35:4-5）；耶稣后来也用这段话回答施洗约翰（11:5）。」 en "Isaiah says, 'your God will come … and save you. Then the eyes of the blind shall be opened' (Isa 35:4–5); Jesus later answers John the Baptist with this passage (11:5)."

**09-S4 (should-fix). Location:** 深读 9:1-8 §2, 「只有神能赦罪，这一点文士没有说错；他们看不见的，是站在面前的是谁。」 / "The scribes are right that only God can forgive sins."
- Problem: In Matthew the scribes say only 「这个人说僭妄的话了」. The "who can forgive sins but God alone" line is Mark 2:7 and Luke 5:21. Matthew's own answer is 9:6, 「人子在地上有赦罪的权柄」, which echoes Dan 7:13-14. Using Matthew's own line makes the deity claim plainer.
- Fix: zh 「在马可和路加，文士说「除了神以外，谁能赦罪呢？」（可2:7），这一点他们没有说错；他们看不见的，是站在面前的是谁。耶稣的回答是：「人子在地上有赦罪的权柄」（9:6；参但7:13-14）。」 en "In Mark and Luke the scribes add, 'Who can forgive sins but God alone?' (Mark 2:7), and in that they are right; what they cannot see is who stands before them. Jesus answers, 'the Son of Man has authority on earth to forgive sins' (Matt 9:6; see Dan 7:13–14)." Note the "Matt" in the ::en bracket after a Mark reference, and in ::zh 「（9:6；参但7:13-14）」 put the Matthew reference first.

**09-C1 (consider). Location:** 深读 9:9-13 §3, 「是当时拉比打发学生回去研读经文的说法」 / "was a way rabbis sent students back to study a text."
- Fix: hedge as was done in 07 (C5 there): 「从后来的拉比文献看，这是拉比打发学生回去研读经文的说法」 / "judging from later rabbinic writings, a way rabbis sent students back to study a text."

**09-C2 (consider). Location:** 深读 9:9-13 §1, 「多数释经者这样看」 / "Most interpreters hold this."
- Problem: Many critical scholars (Luz, Davies and Allison) doubt the identification.
- Fix: 「历代教会和许多释经者，包括多数福音派学者，这样看」 / "The church through the centuries and many interpreters, including most evangelicals, hold this." Optionally add that double names were common among Jews (Simon/Peter, Saul/Paul).

**09-C3 (consider). Location:** 深读 9:9-13 §3, bullet 「「不……乃……」」.
- Problem: Hos 6:6 has "and not" (wəlōʾ), not "not…but."
- Fix: rename the bullet 「「喜爱……不喜爱……」」 / "'Desire … not …'". A supporting fact worth adding: the LXX itself renders the line comparatively (ἔλεος θέλω ἢ θυσίαν, "mercy rather than sacrifice"), while Matthew keeps the Hebrew "and not." This strengthens the comparative reading.

**09-C4 (consider). Location:** 深读 9:14-17 §2, 「神称自己是他百姓的丈夫（何2:19；赛62:5）」.
- Problem: The verses that say this most directly are Hos 2:16 (「你必称呼我伊施（就是我丈夫的意思）」 / "you will call me 'My Husband'") and Isa 54:5 (「造你的是你的丈夫」).
- Fix: cite 何2:16、19；赛54:5；62:5 / Hos 2:16, 19; Isa 54:5; 62:5. Optionally add that "taken away" may echo Isa 53:8, linking it to 8:17: 「有人听出以赛亚书53:8「他……被夺去」的回声」.

**09-C5 (consider). Location:** Meditation, 「何西阿书说的「怜恤」，是神那种不放手的、信实的爱」 / "the 'mercy' of Hosea."
- Problem: The CUV's Hosea reads 良善.
- Fix: 「何西阿所说的（和合本在那里作「良善」）」, or 「马太引何西阿的「怜恤」」.

**09-C6 (consider). Location:** Meditation, 「他们不是坏人」 / "They were not bad men."
- Problem: Chapter 23 is severe on the Pharisees. The point intended is that they were respected, earnest people.
- Fix: 「他们不是人们眼中的坏人」 / "They were not bad men in anyone's eyes."

**09-C7 (consider). Location:** Meditation, 「在她心里，罪像脏东西一样会传染……在耶稣那里，传开的是怜悯」.
- Problem: Scripture does warn that bad company corrupts (1 Cor 15:33), and the meditation's own outcome keeps discipline.
- Fix (optional): a clause so the contrast is not read as denying sin's influence, e.g. 「罪的影响是真的，可是在耶稣那里，更有力量的是怜悯」 / "Sin's influence is real, but with Jesus what proves stronger is mercy." Leave this to the application reviewer if preferred.

## Language parity

Both chapters are closely parallel. The only differences:
- 08 §8:14-17 §1: the zh quote of Luke's wording is attributed to both Gospels (08-C3).
- 09: the en Hosea bullet mentions the ESV "steadfast love" and the zh does not. That is fine, since each body names its own version.

No claim appears in one language and not the other.

## Sound and to keep

- The 4:23/9:35 frame, "words then deeds," and authority as the thread of chapter 8.
- 8:3: Jesus touches before he speaks; uncleanness does not pass to him, cleanness passes from him; 「我肯」 answers 「若肯」.
- 8:4: the healing sits within the Law, linked to 5:17.
- 8:11-12: the intra-Jewish prophetic warning, applied first to those raised in the church.
- 8:17: Matthew follows the Hebrew (once M1 is fixed); "now a foretaste, fully at the resurrection," with 1 Pet 2:24 keeping sin central.
- The storm: Bornkamm properly hedged; the order of rebuke and calming; little faith is not no faith; Ps 107:29 and Jonah.
- 「时候还没有到」 as Matthew-only, and the frame "worship or send him away."
- 9:3 / 26:65 blasphemy link; both readings of 9:8 and the Protestant-safe synthesis.
- Hos 6:6: ḥesed and LXX ἔλεος, the comparative idiom with 1 Sam 15:22, twice in Matthew only.
- The fringe (Num 15:38-39) with 23:5; Mishnah *Ketubbot* 4.4; "not dead but sleeping" without denying her death.
- Num 27:17 and Ezek 34:5; "those who pray for laborers become the laborers."
- The 08 meditation: the leprosy facts are accurate, the stigma line is good, the visitors are not heroes, it ends on 「我肯」 (not the hand, not 8:17), and the hedged Lev 14 picture leads to the cross outside the city.
- The 09 meditation: "for sinners to receive mercy, a sacrifice is still needed"; "mercy God himself paid for"; discipline is kept (families told) without condemnation.

**Verdict:** 08 is ready after the must-fix item; 09 is ready after the must-fix item. Applying the should-fix items is recommended, and no re-review is needed if they are applied as worded.
## Applied (reviser)

**08** (zh + en): M1 (LXX Isa 53:4 wording); S1 (Ps 107:3 as Israel's regathering applied to Gentiles; Davies and Allison diaspora view noted); S2 (healing in the atonement: "available now by faith" view, shared ground paragraph, closing line on unhealed sickness with 2 Cor 12:7-9; 1 Tim 5:23; 2 Tim 4:20); S3 + C6 (Augustine cited as 《论福音书作者的一致》2.24.56 / *The Harmony of the Gospels* 2.24.56; literary-device view with Mark 1:23-28); S4 (margins wording); C1 (nine accounts, one with two miracles); C2 ("in Matthew's arrangement"); C3 (zh: Mark/Luke wording; en left as is per reviewer); C4 (homage wording); C5 (both birds as death and resurrection).
- Coordinator addition: meditation line echoing 27:39 (passers-by shaking their heads) replaced with "led outside the city, like the bird that is killed … followers fled (26:56)".
- Flag for application review (not rewritten): the meditation list 「因为一场病、一次坐牢、一段婚姻、一件不能提的事」 is close to 01's erased-name list.

**09** (zh + en): M1 (call of Matthew before the meal); S1 (Mark 5:23, 35 and Matthew's compression, Augustine); S2 (preservation wording); S3 (Isa 35:4-5 quoted, link to 11:5); S4 (Mark 2:7 and Matt 9:6 quoted, Dan 7:13-14; Matthew ref resolves first — checked in build); C1 (later rabbinic writings); C2 (church through the centuries, most evangelicals); C3 (bullet retitled 「喜爱……不喜爱……」 / "Mercy, and not sacrifice", with LXX/Greek comparative note); C4 (Hos 2:16, 19; Isa 54:5; 62:5; Isa 53:8 echo added); C5 (「马太引何西阿的「怜恤」（和合本在何西阿书作「良善」）」); C6 (not bad men in anyone's eyes); C7 (sin's influence real, mercy stronger).
- Coordinator additions: (2) the wall chart is gone — on Tuesday she passes the old grain station and remembers the children reciting the month's verse; no written object. (3) Key scenes moved outside: discovery in the lane behind the church at the corner of the wall; Sunday conversation on the street, loading boxes onto her electric tricycle; closing scene riding home past the grain station. The Wednesday 同工会 stays (meeting only). Discipline without suspension and the Hos 6:6 / Gen 22:8 ending kept. The "phone call never made" image (retired) became "never went back to find him".
- Checks: check_cuv_quotes flags only dialogue lines (both files) and the 08 LXX renderings (reviewer wording, not CUV); build and 37 tests pass; books.json restored. Sizes: 08 34.3 KB, 09 36.0 KB.

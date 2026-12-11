# Matthew 12–13 theology review

**Verdicts**
- **12:** ready after its must-fix item. 1 must-fix, 2 should-fix, 8 consider.
- **13:** ready after its must-fix item. 1 must-fix, 2 should-fix, 8 consider.

Neither chapter has a doctrinal error. These all hold:
- **Christ's deity.** 12:6 (the meeting place of God and his people is now this person), 12:8 (Lord of the Sabbath), and 12:41-42 (greater than temple, prophet and king).
- **Trinity.** The Spirit given to the Servant (12:18, 28) is handled well. One clarifying sentence is suggested at 12-S2.
- **Grace.** 12's meditation grounds forgiveness in "his body given and his blood poured out for many, not on her confessing every thought away". 13 says plainly that no one buys the kingdom (Isa 55:1).
- **Unforgivable sin.** It is grounded in refusing the only forgiveness, not in any limit on the atonement.

Files: /home/user/daily-walking/plans/books/matthew/12.md and /home/user/daily-walking/plans/books/matthew/13.md. I edited no content files. I built once to run the tests and then restored plans/books.json with `git checkout`. The working tree shows only `plans/books/matthew/10.md` modified, which was already modified before I started.

**Checks run**
- **`check_cuv_quotes.py`.** The only flags are dialogue:
  - 12: 「我是不是已经犯了那不得赦免的罪？」
  - 13: the son's line, the brothers' joke, the farmer's line.
- **`bible_lookup.py`.** I looked up every cited verse (about 110). All point where the drafts say. Every CUV and ESV quotation matches, including Esth 4:16 "three days, night or day", Isa 42:1, 4 (both versions), Luke 11:20 「神的能力」 / "finger", Mark 6:3 and 6:5, Phil 3:8, Isa 55:1, Heb 12:2 and Dan 12:3.
- **`verse_refs.add_book_to_refs`.** I ran it on every line of both files. Every reference resolves to the intended book: 何西阿书6:6 → 何6:6, 以赛亚书42:1-4 → 赛, 参可3:29, 罗15:12 after Matthew refs, 斯4:16；5:1, 可4:12 / 可6:3 / 可6:5. No traps.
- **Build and tests.** `build_book_plan.py` reported 274 entries. `pytest`: 37 passed. books.json restored.
- **Consistency with 00.** The formula-quotation numbering matches 00's list of ten: 12:17-21 is seventh and 13:35 is eighth. 13's remark that 13:14-15 is "not usually counted" matches 00's "some add 13:14-15".

---

## Answers to the drafter's questions

1. **"Hungry" in 12:1 and Deut 23:25.** Both correct. Mark 2:23 and Luke 6:1 lack 「饿了」; David's hunger (12:3) is in Mark 2:25 too, and the draft does not claim otherwise. Deut 23:25 is the right verse in CUV and ESV numbering (Hebrew 23:26). The "reaping" charge is an inference (m. Shabbat 7.2 lists reaping). It is fair as stated.
2. **12:5 and Num 28:9-10.** Both correct. 12:5-7 is Matthew-only. Num 28:9-10 adds two lambs to the daily two, so "double" is right. See 12-C4 for an optional Lev 24:8 link.
3. **Neuter comparatives.** 12:6 is μεῖζον, neuter, correct. Note that 12:41-42 have πλεῖον Ἰωνᾶ / πλεῖον Σολομῶνος: also neuter, but a different word. The draft only makes the claim at 12:6, so the text is fine. Do not add "μεῖζον" at 41-42.
4. **Hos 6:6.** Correct: it is quoted twice, only in Matthew (9:13; 12:7). Mark 12:33 is an echo by the scribe, not a quotation. "Steadfast love" (ḥesed) is correct.
5. **12:14 framing.** "They plot a killing on the Sabbath" is fair. They go out of the synagogue straight after the Sabbath healing, and ἀπολέσωσιν means destroy or kill. The irony is explicit in Mark 3:4, and Matthew leaves it implicit. No change needed.
6. **CD 11.13-14 and the rabbis.** The Damascus Document is cited correctly. "Later rabbis mostly allowed some way of rescuing it" is a little generous (12-C1).
7. **12:17-21.** All three parts hold:
   - It is the seventh formula quotation by 00's list.
   - It is the longest OT quotation in Matthew. By my count it is about 61 Greek words, against about 46 for 13:14-15.
   - It matches neither the MT nor the LXX. The LXX even adds "Jacob … Israel", which Matthew lacks.
8. **"My beloved".** Correct. Matthew has ὁ ἀγαπητός μου … εὐδόκησεν, echoing 3:17 and 17:5, against the MT's "whom I uphold, my chosen". The draft's bullet states the substitution accurately.
9. **12:21.** Correct. It follows LXX Isa 42:4 (ἐπὶ τῷ ὀνόματι αὐτοῦ ἔθνη ἐλπιοῦσιν) against the MT's "coastlands wait for his torah". Rom 15:12 (Isa 11:10 LXX, same verb) is an apt cross-reference.
10. **μήτι in 12:23.** Correct. μήτι formally expects "no", but here, as in John 4:29, it expresses hesitant wonder. The draft says the CUV "reads like" an affirmation without calling it wrong, which is right.
11. **Spirit and finger; "kingdom of God".** Spirit vs finger is correct (12:18 link fine; Exod 8:19 is an optional addition, 12-C5). The four "kingdom of God" verses are correct for the CUV and NA28. The ESV prints "kingdom of God" at 6:33, though, so the English claim "the first of the four places" is wrong for an ESV reader (12-M1).
12. **Son of Man and 1 Tim 1:13.** "Many think", with the veiled-glory explanation, is a standard reading and is fairly hedged; 1 Tim 1:13 ("acted ignorantly in unbelief") fits. Add one clause so no reader infers a rank between the Persons (12-S2).
13. **"This age or the age to come".** The Protestant reading is stated fairly. Catechism 1031 does use this verse: as I recall, it quotes Gregory the Great (*Dialogues* 4.39), who argues from Matt 12:31-32 that some sins can be forgiven in the age to come, with "cf. Mt 12:31" in the footnote. "Cites the verse" is accurate. Precision is optional (12-C3).
14. **Pastoral and clinical claims.** Accurate:
    - Scrupulosity is a recognised presentation of OCD.
    - CBT with exposure and response prevention, and medication (usually SSRIs), are first-line treatments.
    - "Not a failure of faith, not demon possession" is right.
    - The crisis line follows coordinator decision 3.
    - The intrusive-thoughts vs 12:34 distinction is pastorally right, but one sentence over-narrows 12:36 (12-S1).
15. **Three days and three nights.**
    - The saying of R. Eleazar ben Azariah (a day and a night make an *onah*; part of an *onah* counts as the whole) is in y. Shabbat 9.3, and commentators commonly cite it there, often with b. Pesahim 4a.
    - Esth 4:16 with 5:1 is right, and 1 Sam 30:12-13 ("three days and three nights" / "three days ago") is a good addition.
    - Labelling the Wednesday/Thursday view a minority is fair.
    - The tension with "the third day" is shown well (16:21; 17:23; 20:19; 27:63-64; Luke 24:21).
16. **12:47.** Absent from ℵ* B L (and Γ, some Syriac and Old Latin). "Some important early manuscripts … sense unaffected" is right, and the ESV does put it in a footnote. The zh omits that ESV detail, which is acceptable because zh readers have the CUV, which prints the verse.
17. **μυστήρια and Dan 2:28.** Correct. Daniel 2 (LXX and Theodotion) uses μυστήριον for Aramaic *rāz*, and the CUV quote of Dan 2:28 is exact.
18. **ὅτι vs ἵνα; 13:15.** The ὅτι / ἵνα contrast is right, but "Mark's word expresses purpose" is stated flatly, contradicting this study's own Mark 4, and "not what causes" slightly overreads (13-S1). "13:15 follows the LXX" is correct: the people closed their own eyes (indicative), against the MT's imperatives.
19. **The "understand" theme.** Correct. συνίημι occurs six times (13:13, 14, 15, 19, 23, 51), and the CUV has 明白 at each. Mark 4:20 lacks "understand" for the good soil, so the theme is Matthew's own.
20. **The two readings of the tares.**
    - The reading "the field is the world, not a text against discipline", held by Carson (EBC) and France (NICNT), is fairly stated.
    - Augustine against the Donatists is right.
    - The Calvin reference is right: *Institutes* 4.1.13 gathers the tares, the net and the threshing floor to show that the church will be mixed until the Judgment.
    - The two readings are presented evenly, and the 18:15-17 safeguard is present.
21. **Scofield on leaven.** Correct. The *Scofield Reference Bible* note says leaven is always evil and here means evil doctrine in professing Christendom.
22. **Ps 78:2, Asaph, numbering.**
    - Ps 78:2 is correct.
    - 2 Chr 29:30 has 「先见亚萨」 / "Asaph the seer", correct.
    - 1 Chr 25:1-2 (the sons of Asaph "prophesied") strengthens the point.
    - 「所以马太称他为先知」 presents an inference as Matthew's reasoning; soften it (13-C5).
    - The numbering is right.
23. **Treasure and pearl.** The main reading comes first and the minority is named. "No one can buy salvation" and "no universal duty to sell" are both sound, but the argument used against the minority reading is factually wrong (13-M1). See 13-C3 for keeping the radical claim intact.
24. **The value of pearls.** True, but Rev 21:21 is a canonical image rather than ancient evidence. Pliny (*Natural History* 9.106) ranks pearls first among valuables (13-C6).
25. ***thēsauros*.** Correct: 12:35 θησαυροῦ, 13:44 θησαυρῷ, 13:52 θησαυροῦ. Also note that οἰκοδεσπότης appears at both 13:27 and 13:52 (13-C7).
26. **13:52 as self-portrait.** "Some think" is properly hedged and consistent with 00's open authorship.
27. **13:55/58 vs Mark 6:3, 5.**
    - The carpenter's son / the carpenter, and did not / could not, are both correct.
    - The draft's Mark 6:5 quotation is cut before "except that he laid his hands on a few sick people". That is acceptable.
    - "Puts the weight on their unbelief" is fair, but Mark 6:6 also mentions unbelief. The real change is from "could not" to "did not" (13-C8).
28. **13:50 = 13:42.** Correct. They are identical in the Greek and in the CUV.

**Pastoral safety**
- **12 (尹姊妹).** Safe.
  - The unforgivable sin is defined by its context, deliberate and unafraid.
  - Her fear and her hatred of the thought are read as signs of a heart turned toward God, and 12:31a ("every sin … will be forgiven") is given its full weight.
  - The step is to tell her psychiatrist, not more confession or the pastor. Medication and therapy are called God's help.
  - Returning to the Supper is pastorally right, and the Supper words carry the cross plainly (26:26-28: "for many", "all"). The draft does not put Judas in the "all"; keep it that way.
  - The ending on 12:21 rests her hope on his name, not on a clean mind.
  - One caution for the application reviewer: on the bus home she "for the first time" did not re-confess, and the improvement comes quickly. Exposure and response prevention usually takes weeks, and the draft's next scene (the thought returns and she lets it pass) is the more realistic picture. Theologically it is fine.
- **13 (洪老板).** No prosperity promise:
  - He pays the farmer the full value, so he gets no windfall.
  - The giving ledger goes in a drawer.
  - The stall's future is left open.
  - The transactional faith is corrected by grace ("he had been doing business with God, and God had been giving himself away").
  - The Heb 12:2 entry is good, but says why Christ endured the cross only thinly (13-C9).

---

## Chapter 12 findings

**12-M1 — must-fix.** Section 深读 12:22-37 §2, ::en: "This is also the first of the four places where Matthew says 'kingdom of God' instead of 'kingdom of heaven' (see 12:28; 19:24; 21:31, 43)."
- **Problem:** The ESV, which the English body quotes, reads "kingdom of God" at 6:33. That is a text difference: NA28 has [τοῦ θεοῦ] in brackets, and the CUV has 「他的国」. So for an English reader 12:28 is not the first of four, and the claim is stated as flat fact.
- **Fix (en):** "This is also the first of the four places where Matthew clearly writes 'kingdom of God' rather than 'kingdom of heaven' (12:28; 19:24; 21:31, 43; at 6:33 some manuscripts, followed by the ESV, also have 'kingdom of God')."
- **Fix (zh, for parity):** after the list add 「（6:33有些抄本也作『神的国』，和合本作『他的国』）」.

**12-S1 — should-fix (overreading).** Section 深读 12:22-37 §6, ::en: "He rebukes words deliberately spoken and still thought right." ::zh: 「耶稣责备的，是定意说出来、自己还以为对的话。」
- **Problem:** 12:36 speaks of "every careless word" (ἀργόν), not only deliberate ones, so the sentence narrows Jesus' teaching to make the pastoral point. The pastoral point (that OCD intrusions are not "the abundance of the heart") is right and should stay. It does not need 12:36 to be narrowed.
- **Fix (en):** "In this passage Jesus is answering the Pharisees' deliberate verdict on the Spirit's work (12:24). Careless words matter too (12:36), but the remedy for every sin of the tongue is the forgiveness of 12:31a, received once and trusted, not endlessly re-confessed."
- **Fix (zh):** 「这里耶稣回应的，是法利赛人对圣灵作为定意下的断语（12:24）。随口的闲话也要交账（12:36），可是舌头上一切的罪，出路都是12:31上半节的赦免：领受了，就信靠它，而不是一遍遍再认。」

**12-S2 — should-fix (doctrinal clarity).** Section 深读 12:22-37 §4, the sentence beginning "Why can a word against the Son of Man be forgiven, but not one against the Spirit?" (zh 「为什么干犯人子可以得赦免，干犯圣灵却不能？」).
- **Problem:** The explanation is good, but a reader could infer that the Spirit is holier than or ranks above the Son. Packer would want this closed off in one clause.
- **Fix (en):** after the question add: "Not because the Spirit ranks above the Son (Father, Son and Spirit are one God), but because of what the hearer has seen and refused."
- **Fix (zh):** 「不是因为圣灵比子更大：父、子、圣灵是一位神；分别在于人看见了什么，又拒绝了什么。」

**12-C1 — consider (precision).** Section 深读 12:1-14 §4: "while later rabbis mostly allowed some way of rescuing it."
- **Problem:** The Tosefta (t. Shabbat 14.3) allows only feeding the animal where it lies. The Babylonian Talmud (b. Shabbat 128b) allows putting cushions under it so it can climb out.
- **Fix (en):** "later rabbinic rulings allowed feeding it where it lay or putting cushions under it so it could climb out (b. Shabbat 128b). Jesus' question assumes his hearers would simply lift it out."
- **Fix (zh):** 「后来拉比的规定，准许在坑里喂它，或垫上垫子让它自己爬出来（《巴比伦塔木德·安息日篇》128b）；耶稣的问话却假定听的人都会伸手把羊拉上来。」

**12-C2 — consider (grounding).** Section 深读 12:1-14 §3: "God instituted the Sabbath; only God can call himself its lord."
- **Problem:** The deity claim is right, but it is stated as a bare inference.
- **Fix:** Anchor it in the text. The Sabbath is "a Sabbath to the LORD your God" (Exod 20:10; zh 出20:10「向耶和华你神当守的安息日」), and to call himself its lord is to claim what belongs to God.

**12-C3 — consider (precision).** Section 深读 12:22-37 §4: "the Catholic Church cites the verse as one ground for purification after death (*Catechism* 1031)."
- **Fix (en):** "the *Catechism* (1031), quoting Gregory the Great, cites this verse as one ground for purification after death."
- **Fix (zh):** 「《天主教教理》1031条引大格列高利的话，用这一节作为……」

**12-C4 — consider.** Section 深读 12:1-14 §2. You could note that the priests also set out fresh bread of the Presence every Sabbath (Lev 24:8). That links 12:5 back to David's bread in 12:3-4. Optional.

**12-C5 — consider.** Section 深读 12:22-37 §2. You could add 「参出8:19」 / "see Exod 8:19" after "finger of God". The Exodus echo is why many think Luke's wording is the older form, and it explains why Matthew's "Spirit" is an interpretive choice rather than a contradiction.

**12-C6 — consider.** Section 深读 12:15-21 §4: "his justice wins precisely by not breaking the bruised reed" (zh 「他的公理正是借着不折断压伤的芦苇得胜的」).
- **Problem:** This slightly overreads ἕως ("until he brings justice to victory"). The text says his gentleness continues until justice triumphs, not that the gentleness is the means of the triumph.
- **Fix (en):** "his gentleness is not the absence of justice: he is bringing justice to victory, and on the way he does not break the bruised reed."
- **Fix (zh):** 「他的温柔不是没有公理：他正要叫公理得胜，一路上却不折断压伤的芦苇。」

**12-C7 — consider.** Section 深读 12:38-50 §1: "Jesus died on Friday and rose on Sunday."
- **Fix:** Because the minority view is presented, add the textual basis: "the day before the Sabbath" (Mark 15:42) and 27:62.
- **Fix (zh):** 「照多数人的理解，耶稣在星期五（安息日的前一日，可15:42）死，星期日复活」.

**12-C8 — consider (pastoral resource).** Section 深读 12:22-37 §5. If the series already uses it elsewhere, you might name the national psychological-assistance hotline 12356, which as I recall has run in mainland China since 2025, beside 120. Otherwise keep the coordinator's wording as it is.

---

## Chapter 13 findings

**13-M1 — must-fix (factual).** Section 深读 13:44-46 §4: "in Matthew's setting the 'kingdom of heaven is like…' parables all describe how people respond to the kingdom (see 13:23)." ::zh: 「在马太的上下文里，『天国好像……』的这几个比喻，说的都是人怎样回应天国（参13:23）」.
- **Problem:** This is not true of the chapter.
  - The weeds (13:24-30), the mustard seed and the leaven (13:31-33), and the net (13:47-50) describe the Son of Man's sowing, the kingdom's growth and the final judgment, not human response.
  - The argument for the main reading therefore rests on a false premise.
- **Fix (en):** "but the man 'finds' a treasure that was hidden, which fits a person discovering the kingdom rather than Christ purchasing it; and in Matthew it is disciples who leave everything for Jesus (4:20, 22; 19:27-29). So most interpreters take the first reading."
- **Fix (zh):** 「可是比喻里的人是『遇见』了藏着的宝贝，这更像人发现天国，而不像基督买赎；在马太福音里，撇下一切跟从耶稣的也是门徒（4:20、22；19:27-29）。所以多数释经者采取第一种读法。」

**13-S1 — should-fix (overreading; inconsistency with Mark 4).** Section 深读 13:1-23 §2:
- Statements at issue:
  - en: "Mark's word expresses purpose, Matthew's expresses cause: the parables are not what causes the failure to understand but a response to hearts already closed."
  - zh: 「马可用的是表示目的的词……比喻不是不明白的起因，而是回应他们已经闭上的心。」
- **Problem 1:** This study's Mark 4 says the meaning of ἵνα is debated (purpose, result, or fulfilment, three readings set out in Luke 8). Here it is stated flatly as "purpose".
- **Problem 2:** "Not what causes" overreads ὅτι. In Matthew the parables also carry judicial weight: "to them it has not been given" (13:11), and "even what he has will be taken away" (13:12). The pointer to "both are there" comes a few lines later, but this sentence denies one side.
- **Fix (en):** "Mark's *hina* ('so that') is often read as purpose (see Mark 4 for other readings); Matthew's *hoti* ('because') stresses cause. In Matthew the parables answer hearts already closed, and they also become God's judgment on that closing (13:12)."
- **Fix (zh):** 「马可的『叫』（*hina*）常被理解为表示目的（其他理解见本研读马可福音第4章）；马太的『是因』（*hoti*）强调原因。在马太笔下，比喻是回应他们已经闭上的心，同时也成了神对这闭塞的审判（13:12）。」

**13-S2 — should-fix (factual).** Section 深读 13:44-46 §1: "In a world without banks, people often buried valuables in the ground." ::zh: 「在没有银行的时代」.
- **Problem:** There were bankers, and Matthew mentions them himself (25:27 「兑换银钱的人」 / "bankers").
- **Fix (en):** "In a world where most people had no safe place for valuables, and war could come at any time, people often buried them (cf. 25:18, 25)."
- **Fix (zh):** 「那时一般人没有稳妥存放财物的地方，又常有战乱，人常把值钱的东西埋在地里（参25:18、25）。」
- **Optional source:** Josephus, *J.W.* 7.114-115, on treasure hidden underground against the chances of war.

**13-C1 — consider.** The 要点 box after 13:44-46: "And the treasure is Christ himself" (zh 「而那宝贝，就是基督自己」).
- **Problem:** The parable says the kingdom is like a treasure. Equating the two is a fair theological step, but say how it is made.
- **Fix (en):** "and the treasure is the kingdom present in Christ himself (Phil 3:8)".
- **Fix (zh):** 「而那宝贝，就是在基督里来到的天国，就是基督自己」.

**13-C2 — consider.** Section 深读 13:44-46 §2: "one is working someone else's field" (zh 「一个是在别人的地里干活」).
- **Problem:** The text does not say this. It is inferred from his needing to buy the field.
- **Fix:** add "probably" / 「大概」.

**13-C3 — consider (keep the radical claim).** Section 深读 13:44-46 §3: "Nor do they tell every believer to sell his property."
- **Problem:** This is right, but the parable does claim everything.
- **Fix (en):** add "yet nothing may be held above him (10:37; Luke 14:33)".
- **Fix (zh):** add 「可是任何东西都不能放在他以上（10:37；路14:33）」. Mind the reference order: put the Matthew reference first.
- **Also:** zh 「那个少年官」 mixes in Luke's "ruler" (Luke 18:18). Matthew says 「那少年人」 (19:20, 22).

**13-C4 — consider.** Section 深读 13:24-43 §2. Calvin's own commentary on Matthew 13 grants that "the field is the world" yet applies the parable to the church. Saying so would make the two readings look less opposed. Optional.

**13-C5 — consider.** Section 深读 13:24-43 §5: 「所以马太称他为先知」 / "so Matthew calls him a prophet".
- **Problem:** This presents an inference as Matthew's reasoning.
- **Fix:** Write "Asaph is called a 'seer' (2 Chr 29:30), and his sons 'prophesied' (1 Chr 25:2), so Matthew can call him a prophet." In zh: 「所以马太可以称他为先知」.
- **Optional:** a few manuscripts (ℵ* Θ f1 f13) read "through Isaiah the prophet" at 13:35. Mention it only if you want the textual note.

**13-C6 — consider.** Section 深读 13:44-46 §2: "Pearls were among the most precious things in the ancient world (see Rev 21:21)."
- **Fix:** Pliny, *Natural History* 9.106, is the ancient evidence: he ranks pearls first among valuables. Keep Rev 21:21 as the biblical image if wanted.

**13-C7 — consider.** Section 深读 13:47-58 §2. 13:52's "master of a house" (οἰκοδεσπότης) is the same word as the field's master in 13:27 (zh 「田主」). That is a small link within the discourse. Optional.

**13-C8 — consider.** Section 深读 13:47-58 §4: "Many note that Matthew's wording puts the weight on their unbelief."
- **Problem:** Mark 6:6 also names their unbelief. The difference is that Matthew writes "did not" where Mark writes "could not".
- **Fix (en):** "Matthew writes 'did not' where Mark has 'could not', and ties the few miracles directly to their unbelief."
- **Fix (zh):** 「马太没有用马可『不得』的说法，而直接把原因归于他们的不信。」

**13-C9 — consider (gospel plainness in the meditation).** 默想 / Meditation, the Heb 12:2 paragraph: "He gave up everything, not to earn something back from Mr. Hong; he gave himself freely…"
- **Problem:** The cross enters well as gift, but its saving purpose is unstated.
- **Fix:** One clause would make it plain, without the retired "he bore X's sins" formula. For example, "he gave his life as a ransom for many (20:28)" / 「他舍命作多人的赎价」. As a passing mention it is allowed under the used-verse rule.
- **Optional:** "the righteous for the unrighteous" (1 Pet 3:18).

---

## Sound and to keep

- **12:6.** The neuter is explained with both readings, landing on "this person, not that building".
- **12:18-21.** The analysis of the Isaiah quotation:
  - "whom I uphold, my chosen" against "whom I have chosen, my beloved";
  - the link to 3:17;
  - 12:21 following the LXX, and Rom 15:12.
- **12:23.** The μήτι explanation, without calling the CUV wrong.
- **12:31-32.** Context-based definition. Augustine and Calvin are pointed back to, not re-argued. "Refusing the only forgiveness there is" places the problem in the sinner, not in Christ's work.
- **Scrupulosity section.** Medically accurate and theologically careful: illness, not unbelief or possession; treatment alongside pastoral care; crisis line.
- **Three days.** Fair options with good OT evidence (Esther; 1 Sam 30:12-13) and Matthew's own "third day" texts.
- **13:13-15.** The LXX point and the six occurrences of συνίημι.
- **Tares.** Even-handed: Carson and France / Augustine and Calvin (*Institutes* 4.1.13), with the 18:15-17 safeguard.
- **Leaven.** The Scofield note is reported accurately and answered by context.
- **Treasure and pearl.** No buying of salvation (Isa 55:1), joy as the motive (Phil 3:8), and the minority Christ-reading turned devotional through Heb 12:2.
- **Both meditations.** Grace-centred and pastorally safe. 12 points to Christ's body and blood and to the Servant's name; 13 corrects transactional, prosperity-style faith without promising success.

**Verdict:** ready after must-fix items (12-M1; 13-M1). The should-fix items (12-S1, 12-S2, 13-S1, 13-S2) are also recommended before publishing.

**Applied (reviser).**
- **12:**
- M1 applied (the 6:33 note in zh and en).
- S1 applied with the reviewer's wording; the OCD / 12:34 distinction is kept.
- S2 applied (Trinity clause).
- C1 (b. Shabbat 128b), C2 (Exod 20:10), C3 (Gregory the Great / CCC 1031), C5 (Exod 8:19), C6 (ἕως wording) and C7 (Mark 15:42; written 参太27:62 / "see Matt 27:62" to avoid a Mark-inheritance trap) applied.
- C4 skipped for size.
- C8 skipped by coordinator decision (12356 unverified; the crisis wording stays as it was).
- Meditation: the bus scene is now one small step; the later Sunday is framed as several weeks into treatment; "all" now names Peter and "the other disciples" (Judas kept out).
- **13:**
- M1 applied ("finds" a hidden treasure; disciples leave everything, 4:20, 22; 19:27-29).
- S1 applied (*hina* often read as purpose, see Mark 4; *hoti* cause; parables also as judgment, 13:12).
- S2 applied (no safe storage and war; 25:18, 25).
- C1, C2, C3 (with 那少年人), C5 (1 Chr 25:2; the zh notes that the CUV's 「唱歌」 renders "prophesied"), C6 (Pliny, *NH* 9.106) and C8 applied.
- C9 applied as a passing ransom clause (20:28) in the Heb 12:2 paragraph.
- C4 and C7 skipped for size.
- Both files trimmed in 深读 to offset the additions: 12.md is 36.4 KB and 13.md 36.3 KB. `check_cuv_quotes` is clean apart from dialogue, the build and pytest pass (275 entries, 37 passed), and books.json is restored.

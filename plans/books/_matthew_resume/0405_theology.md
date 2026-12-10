I didn't write `plans/books/_matthew_resume/0405_theology.md`, because my reviewer rules don't allow writing files. Please save this reply there. I edited no files. I didn't run the build, so `plans/books.json` is untouched.

**Verdicts:** 04 is ready after must-fix items (1 must-fix, 5 should-fix, 7 consider). 05 is ready after must-fix items (1 must-fix, 5 should-fix, 7 consider). Both re-check quickly; neither needs a full re-review.

**Checks run:**
- `check_cuv_quotes.py` passes on both files. The only lines it flags are meditation dialogue and the 家丑不可外扬 proverb, which are not Bible quotations.
- Every quote and reference I looked up with `bible_lookup.py` is correct (4:2, 3, 16, 17, 24; 27:40; 16:21; Isa 9:2; 42:7; Ps 107:10; 2 Kgs 15:29; 5:3, 10, 22, 32, 39, 41, 43, 48; Deut 18:13; 8:20; 27:32, 35; Isa 61:1).
- I passed both bodies through `verse_refs.add_book_to_body`. Every reference resolves to the intended book. 以赛亚书9:1 and 耶利米书16:16 resolve correctly to 赛 and 耶, not to Joshua. There is no 本书N:N, and no bare reference after 太/可/路/约/但/来/加/得/多/书.

Line numbers below are file lines.

---

## 04.md

### Must-fix

**1. "Fourth" fulfilment contradicts 00's list of ten** (zh line 39, en line 120)
- zh: 「这也是第四次「要应验」（4:14）」. en: "This is the fourth 'might be fulfilled' (4:14)".
- Problem: 00 lists ten formula quotations and counts 2:17-18 among them, so 4:14-16 is the fifth. "Fourth" only works if you count the CUV word 应验 and leave out 2:17 「这就应了」. In the ESV, "might be fulfilled" appears only at 2:23 and 4:14, so the English claim is wrong as written.
- Fix zh: 「这是马太的第五处应验经文（4:14-16；见导读），而且又一次指向外邦人（参1:5；2:1；8:11）。」
- Fix en: "This is Matthew's fifth fulfillment quotation (4:14–16; see the Introduction), and once again it points toward the Gentiles (see 1:5; 2:1; 8:11)."

### Should-fix

**2. 27:40 is not "一字不差" in the CUV** (zh line 27)
- zh: 「这和旷野里的话一字不差」.
- Problem: the CUV has 「你若是神的儿子」 at 4:3 and 6 but 「你如果是神的儿子」 at 27:40. Only the Greek is identical (εἰ υἱὸς εἶ τοῦ θεοῦ). The English "the very words" is fine, because the ESV is identical in both places.
- Fix zh: 「这和旷野里魔鬼的话，在原文里一字不差。」

**3. The Moses parallel is misstated** (zh line 21, en line 102)
- zh: 「也像摩西一样禁食，然后上山把神的话交给百姓（5:1）」. en: "like Moses he fasts before going up a mountain to give God's word".
- Problem: Moses fasted on the mountain while receiving the law (Exod 34:28). He did not fast before going up.
- Fix zh: 「摩西在山上禁食四十昼夜，领受了神的话；耶稣禁食四十昼夜以后，也要上山把神的话交给百姓（5:1）。」
- Fix en: "Moses fasted forty days and forty nights on the mountain as he received God's word; Jesus, after his forty days and forty nights, goes up a mountain to give God's word to the people (5:1)."

**4. "Did not begin in Jerusalem" clashes with John's chronology** (zh lines 43, 75; en lines 124, 156)
- zh: 「耶稣没有从耶路撒冷开始」 and 「没有先进耶路撒冷」.
- Problem: John 2:13–3:24 has an early Judean ministry and a Passover visit "before John was put in prison" (John 3:24). Matthew 4:12 begins after the arrest. The usual evangelical harmonization is that the Synoptics start with the Galilean ministry after John's arrest. As written, the sentence sets Matthew against John.
- Fix zh, line 43: 「在马太的叙述里，耶稣公开传天国的道，不是从耶路撒冷开始，而是住进……」. Line 75: 「可是马太告诉我们，约翰下监以后，耶稣没有在耶路撒冷开始传道，而是退到加利利……」
- Fix en, line 124: "In Matthew's account Jesus did not begin his public preaching in Jerusalem." Line 156: "Yet Matthew tells us that after John's arrest Jesus did not begin preaching in Jerusalem; he withdrew into Galilee…"

**5. 「坐在黑暗里」: "sitting" is overread** (zh line 39, en line 120)
- zh: 「坐着，是动不了，只能等。」 en: "To sit is to be unable to move, able only to wait."
- Problem: Hebrew *yāšab* and Greek κάθημαι often simply mean "dwell", which is why the ESV has "dwelling". LXX Isa 9:1 itself has οἱ κατοικοῦντες for the second line. The picture of helplessness comes from the contexts of Ps 107:10 (prisoners in irons) and Isa 42:7 (prison), not from the verb. The echo is also fine and should stay hedged as it is.
- Fix zh: 「「坐」在希伯来人的说法里常常就是「住」；不过诗篇和以赛亚书42:7里坐在黑暗中的，是被铁链捆锁、关在监牢里的人：他们动不了，只能等。」
- Fix en: "In Hebrew idiom 'sit' often simply means 'dwell'; but those who 'sit in darkness' in Psalm 107 and Isaiah 42:7 are prisoners in irons, unable to move, able only to wait."
- The meditation can keep 郭师傅's experience unchanged.

**6. 4:24 caveat lacks the balance set in Mark 05** (zh line 59, en line 140)
- zh: 「今天，癫痫、精神疾病都需要医治，教会不该把病人当作被鬼附的。」
- Problem: as written, a reader could take it as denying demonic affliction today. Mark 05 §4 kept both sides.
- Fix zh: 「今天，癫痫和精神疾病需要医生的诊治；把病一概当作鬼附，会伤害人、耽误治疗。马太也把「被鬼附的」列出来，圣经认真看待邪灵；教会可以一面为人祷告，一面陪他看医生。」
- Fix en: "Today epilepsy and mental illness need medical care; treating illness as possession across the board wounds people and delays treatment. Matthew also lists 'those oppressed by demons': Scripture takes evil spirits seriously, and the church can pray for a person while helping them see a doctor."

### Consider

**7. Hedge the 4:8 / 28:18 link** (zh line 25, en line 106)
- Many note it, for example T. L. Donaldson, *Jesus on the Mountain* (1985), but Matthew does not draw the link explicitly. The brief asked for it to be hedged.
- zh: 「全书最后……」 → 「许多人注意到，全书最后，复活的耶稣也在一座山上……」
- en: "Many notice that at the end of the book…"
- Also, so that the eternal Son is not read as gaining authority only after the cross (compare 11:27; 9:6), change 「父赐给他的，是……一切权柄」 to 「父赐给这位受苦复活的弥赛亚的，是……」. en: "the Father gave the suffering and risen Messiah all authority…"

**8. Strengthen the temptation-order harmonization** (zh line 25, en line 106)
- The draft's 许多人认为 is fine. You could add that Luke links his scenes with plain "and" rather than sequence words, so he makes no claim about order.
- zh: 「路加只用「又」「就」连接，并没有说明先后」
- en: "Luke's connectives make no claim about sequence"

**9. Rabbi-choosing parity** (zh line 49, en line 130)
- zh 「当时的门徒自己去找拉比」 is absolute; en says "usually".
- Fix zh: 「当时一般是门徒自己去找拉比」.

**10. "Ten miracles"** (zh line 57, en line 138)
- The count depends on how 9:18-26 is counted.
- zh: 「十个神迹（一般这样数）」. en: "ten miracles, as usually counted".
- en "a league of ten Hellenistic cities" (line 144): a formal league is doubtful. Use "a group of ten".

**11. "His hour has not yet come"** (zh line 33, en line 114)
- This is John's idiom. Matthew's own is 「我的时候快到了」 (26:18).
- Either cite 26:18 or write 「受苦的时候还没有到」 / "the time for his suffering had not yet come".

**12. Make the cross concrete in the meditation** (zh line 79, en line 160)
- 「亲自走进了死亡最深的黑暗」 is true but abstract. Without repeating the retired "he bore X's sin" formula, you could tie it to Matthew's darkness.
- zh: 「后来，在遍地都黑暗了的那三个小时里（27:45），他为罪人流出立约的血，使罪得赦（26:28），又从死里复活。」
- en: "Later, in the three hours when darkness covered the land (27:45), he poured out his covenant blood for the forgiveness of sins (26:28), and rose from the dead."

**13. Occupational-disease line: the mines have closed** (zh line 81, en line 162)
- The line is accurate. But his mines are closed, and many such workers assume there is no one left to claim against.
- Add zh: 「矿已经关了、找不到用人单位的，也可以向当地卫生健康和医疗保障部门询问尘肺病人的救助政策。」
- Add en: "Where the mine has closed and no employer remains, local health and medical-insurance offices can explain the assistance available to pneumoconiosis patients."

---

## 05.md

### Must-fix

**1. Matthew's authorship stated as fact, against 00** (zh line 85, en line 194)
- zh: 「写下这句话的，正是曾作税吏的马太。」 en: "the man who wrote this had been a tax collector."
- Problem: 00 sets out the authorship options and hedges them. This states one view as settled.
- Fix zh: 「按早期教会一致的传统，写下这句话的，正是曾作税吏的马太（10:3）。」
- Fix en: "According to the early church's uniform tradition, the man who wrote this had himself been a tax collector (10:3)."

### Should-fix

**2. Catechism 1965-1974 is partly misrepresented** (zh line 19, en line 124)
- zh: 「今天天主教强调福音的新律法是给所有信徒的」.
- Problem: the Catechism still keeps the precepts/counsels distinction (1973-1974 on the evangelical counsels). It also says the counsels serve the perfection of charity to which all are called. The draft implies the distinction was dropped.
- Fix zh: 「今天的《天主教教理》仍保留诫命和劝谕之分，但强调福音的新律法是给所有信徒的，人人都蒙召追求爱的完全（1965-1974条）。」
- Fix en: "the *Catechism* still distinguishes precepts and counsels, but stresses that the New Law of the gospel is for all the faithful, all of whom are called to the perfection of charity (1965–1974)."

**3. Pennington attribution** (zh line 26, en line 132)
- Problem: Pennington (2017) specifically distinguishes *makarios* (Hebrew *ʾašrê*, "flourishing") from *eulogētos* (*bārûk*, a pronounced blessing), and reads the macarisms as wisdom-type descriptions of the flourishing life. As written, the sentence that follows, "Jesus' verdict", reads as his view.
- Fix zh: 「乔纳森·彭宁顿（2017年）认为，这个词和希伯来文的 *ʾašrê* 一样，说的是人真正的兴盛，和「称颂」（*eulogētos*）不同。许多解经家也强调，在耶稣口中，这不是祝愿，而是他对一个人在神面前光景的宣告。」
- Fix en: "Jonathan Pennington (2017) argues that the word, like the Hebrew *ʾašrê*, speaks of true human flourishing, distinct from *eulogētos*, 'praised, blessed by God.' Many also stress that on Jesus' lips it is not a wish but his verdict on a person's standing before God."

**4. Self-harm line is below the coordinator's standard** (zh line 56, en line 164)
- Problem: Coordinator decision 3 and Luke 04 / Luke 09 use a hotline and emergency numbers. The draft gives only "tell someone, seek counselling".
- Fix zh: 「若有人因罪疚想伤害自己，请今天就告诉一个可信任的人或你的牧者，也可以打当地的心理援助热线；如果现在就有危险，请立即拨打急救电话（在中国大陆是120）。」
- Fix en: "If guilt has brought anyone to thoughts of self-harm, please tell someone you trust or your pastor today, or call a local mental-health hotline; if you are in danger now, call emergency services at once (120 in mainland China)."

**5. The meditation's ending sounds universal and ambiguous** (zh line 108, en line 218)
- zh: 「好叫手里攥着很多、心里却很穷的人，和手里一直空空的人，一样承受他的国。」
- Problem: right after the chapter explains 虚心 as 灵里贫穷, "心里却很穷" / "hearts are poor" can be read as the blessed state. The sentence also seems to give the kingdom to everyone in both groups, whether or not they come to him.
- Fix zh: 「好叫手里攥着很多的人肯放下手来，和手里一直空空的人一样，空着手领受他的国。」
- Fix en: "so that those who clutch much, once they open their hands, and those whose hands have always been empty, might alike receive his kingdom as a gift."

**6. Retirement age is not realistic** (zh line 92, en line 202)
- Problem: women working at a 街道办 normally retire at 55. Under the 2025 reform this is rising gradually toward 58. Retiring at 60 only fits a senior (处级) official, and the brief's age of 60 does not fit 2026.
- Fix zh: 「上个月到了退休年龄」, with no age stated. en: "last month she reached retirement age".
- If she becomes about 55, the sister's 「九十年代……下岗」 needs checking for her age. The Chinese reviewer may decide.

### Consider

**7. Messianic Jewish view: say it is not a condition of salvation** (zh line 44, en line 151)
- Add zh 「（作为犹太人蒙召的生活方式，不是得救的条件）」 and en "(as a Jewish covenant calling, not a condition of salvation)". This keeps justification by grace clear.

**8. Oaths: add the Matthean datum** (zh line 65, en line 173)
- Jesus answered when the high priest put him under oath (26:63-64).
- zh: 「耶稣自己在大祭司「指着永生神」叫他说的时候，也作了回答（26:63-64）。」
- en: "Jesus himself answered when the high priest put him under oath 'by the living God' (26:63–64)."
- Check the CUV wording of 26:63 before putting it inside 「」.

**9. Wink's label** (zh line 75, en line 184)
- Wink's own term is "Jesus' third way" (*Engaging the Powers*, 1992), and he was himself a pacifist.
- zh: 「有创意的非暴力（温克称为「第三条路」）」. en: "Creative nonviolence (Wink's 'third way')".

**10. "Several lines come from Isaiah 61" is too strong** (zh line 28, en line 134)
- zh 「出自」 → 「呼应」. en "come from" → "echo".
- You could add 5:5 with Isa 61:7 (LXX "inherit the land").

**11. The "Lutheran reading" label is fair as hedged** (zh line 16, en line 121)
- Optionally add that Luther's own 1532 sermons stress the person/office distinction, which the draft already uses under the first of the 5:38-42 readings.
- zh: 「（后来的路德宗神学常这样读；路德本人的讲章更强调个人与职分之分）」
- en: "(common in later Lutheran theology; Luther's own sermons stress person and office)"

**12. 五福 parity** (zh line 26)
- The en text lists the five; the zh doesn't. Add 「（寿、富、康宁、攸好德、考终命）」.
- Optionally note that 〈洪范〉 pairs them with the 六极, which include 忧 and 贫. Those are exactly the people Jesus calls blessed.

**13. Notes for the application reviewer only**
- zh line 102: 「如果你也曾……这一节也是对你说的」 is close to the retired 「也许你也是这样」 formula.
- zh line 104: 「站在这真相里的人」 would be sharper as 「承认这真相、向神伸手的人」. Reaching empty hands at death is not the same as poverty of spirit.

---

## Sound; keep

**04:**
- Temptation order hedged with 许多人认为 and consistent with Luke 04.
- Deut 8:3; 6:16; 6:13 matched to Exod 16:3; 17:7; 32:4, with 有人注意到. Deut 6:16 itself names Massah.
- New Moses hedged and attributed to Allison.
- 4:10 / 16:23 / 27:40 line: the 27:40 wording note is a must-fix (item 2 above), but the theme is fine.
- ἀναχωρέω occurrences (2:14, 22; 12:15; 14:13; 15:21) and κατοικέω at 2:23 / 4:13 are accurate.
- Isa 9:1-2, 6-7 and 2 Kgs 15:29 are correct.
- Kingsbury with CUV 16:21 「从此」 matches 00.
- Luke 5 options are fair.
- 15:4-6 guardrail on leaving family.
- 4:24 separate listing, with the 17:15 caveat.
- No promise of healing (2 Tim 4:20; Rev 21:4); the occupational-disease, legal-aid and treatment line.
- The meditation is grounded in 4:16 and ends in adoration of Christ.

**05:**
- The five readings are fair. Schleitheim 1527 (art. 6 sword, art. 7 oath) is correct. Scofield/Chafer is accurately described; 刘易斯·薛弗 is for the Chinese reviewer to confirm.
- Aquinas: precepts and counsels are in ST I-II q.108.
- WCF 19.3-5 is the right reference; Moo's view comes from *Five Views on Law and Gospel* (1993). "Carson close to this" is suitably hedged.
- 5:17 πληρόω tied to the formula quotations.
- The not-anti-Jewish framing at 5:20.
- 5:32: the four views are accurate. Carson, Blomberg, Piper (betrothal) and Fitzmyer (1976, unlawful unions) are correctly placed. Wenham and Heth 1984, with Heth's change (2002), is correct. Catechism 2382-2386 is the right range.
- Safeguarding at 5:23-24, 5:28, 5:32 and 5:38-42 is complete and matches Mark 10 §5.
- The backhand slap is hedged. ἀγγαρεύω links 5:41 and 27:32. Exod 22:26-27 is correct.
- 5:48 *teleios* with Deut 18:13 (the LXX also has τέλειος). "Not sinlessness" is said, and the passage ends in the gospel ("he died for his enemies").
- The pencilled 5:3-4 note is verbatim CUV.
- 2 Cor 8:9 with 8:20 and 27:35.

**Verdict:** both 04 and 05 are ready after the must-fix items. The should-fix items are recommended before publishing.
---

## Applied (reviser)

**04 (zh and en):**
- Must-fix 1: changed to "Matthew's fifth fulfilment quotation (4:14-16; see the Introduction)".
- Should-fix:
  - 2: 27:40 is now "一字不差 in the original" (zh).
  - 3: Moses parallel corrected (Moses fasted on the mountain while receiving God's word).
  - 4: "In Matthew's account… not from Jerusalem", in §4:12-17's point line and the meditation ("after John's arrest").
  - 5: "sit" is now idiomatic "dwell"; helplessness comes from the contexts of Ps 107 and Isa 42:7.
  - 6: the 4:24 caveat is now balanced (medical care; Scripture takes evil spirits seriously; pray and see a doctor).
- Consider:
  - 7: the 28:18 link is hedged ("many notice"), and authority is "given to the suffering and risen Messiah".
  - 8: Luke's connectives make no claim about order.
  - 9: rabbi-choosing is now 一般.
  - 10: "ten miracles, as usually counted"; "a group of ten cities".
  - 11: "the time for his suffering had not yet come (see 26:18)".
  - 12: the meditation's cross is tied to 27:45, the three hours of darkness, as crucifixion bearing the judgment on sin. I avoided a blood-for-sinners sentence, per the coordinator's note from the 02-03 review.
  - 13: closed-mine assistance line added.
- Small trims for length: the Luke 5 parenthesis, the mountains aside, and the Allison sentence shortened.

**05 (zh and en):**
- Must-fix 1: authorship hedged ("according to the early church's uniform tradition… (10:3)").
- Should-fix:
  - 2: Catechism wording as suggested.
  - 3: Pennington wording as suggested.
  - 4: self-harm line with pastor, hotline and 120.
  - 5: the ending is now "those who clutch much, once they open their hands… receive his kingdom as a gift".
  - 6: 「上个月到了退休年龄」 with no number; the sister's lay-off is now 九十年代末 (plausible if she is in her early fifties).
- Consider:
  - 7: Messianic Jewish parenthesis added.
  - 8: 26:63-64 added; the CUV 26:63 wording was checked and is quoted verbatim, 「我指着永生神叫你起誓告诉我们」.
  - 9: Wink's "third way".
  - 10: 出自 → 呼应 / "echo" (the optional Isa 61:7 note was not added).
  - 11: Luther parenthesis added.
  - 12: the five blessings are listed in zh (the 六极 note was not added).
  - 13: left for the application reviewer. The 「如果你也曾……这一节也是对你说的」 formula was replaced with a narrative line about her own unseen pride. 「站在这真相里的人」 is unchanged.
- Small trims for length.

**Checks:**
- check_cuv_quotes: only dialogue, the 家丑不可外扬 proverb, and the pencilled 5:3-4 (verbatim CUV joined across verses) are flagged.
- Build: 266 entries; 37 tests pass; plans/books.json restored.
- Sizes: 04 is 37.1 KB, 05 is 37.8 KB.

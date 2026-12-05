# Mark 00 + 01 — Theology review (Carson/Packer-style reviewer agent)

Reviewer: theology-reviewer (independent of the drafter). Date: 2026-12-05.
Files: `plans/books/mark/00.md` (35,893 B), `plans/books/mark/01.md` (37,320 B).

Checks run:
- `python3 scripts/check_cuv_quotes.py` on both files. The only flags are non-Scripture text: 00 「离世以后」「彼得还在传道」 (Irenaeus and Clement, quoted as patristic phrases), 「好消息的开始」 (Priene), 「带着很长引言的受难记」 (Kähler), 「因为最短。」; 01 has three lines of meditation speech. All are fine as they stand. **Every CUV quotation is verbatim.**
- `python3 scripts/bible_lookup.py` on every quoted verse (Mark 1:1-45; 4:27, 38, 40, 41; 5:36; 8:18, 29, 31; 10:45; 12:6, 42; 13:10; 14:50-52; 15:16, 31, 38, 39; 16:7-8; Gen 22:2; Lev 13:45-46; 2 Kgs 1:8; Ps 2:7; Isa 11:6; 40:9; 42:1; 52:7; 53:11-12; 64:1; Jer 16:14-18; Ezek 36:26-27; Mal 4:5; Luke 4:43; Acts 4:13; 2 Tim 4:11; Jas 2:19). **Every ESV quotation matches.** One loose combination of Isa 40:9 and 52:7 in 00 is noted below.
- I ran a check build: all references resolve, including full-name prose references such as 玛拉基书3:1 → 玛3:1 and 耶利米书16:16 → 耶16:16. `books.json` was restored afterwards.

---

## 00.md — Introduction

### MUST-FIX

**00-M1. Marcus and Theissen do not argue for Galilee.**
- Location: 作者与写作背景 §5 / Author and Setting §5. ZH: 「也有学者（例如约珥·马库斯、格尔德·泰森）认为它写在叙利亚或加利利一带，离犹太战争更近。」 EN: "Some scholars (for example, Joel Marcus and Gerd Theissen) place it in Syria or near Galilee, closer to the Jewish War."
- Problem: Theissen (*The Gospels in Context*, 1991) puts Mark in southern Syria, near Palestine. Marcus (JBL 1992; Anchor Yale *Mark 1-8*, 2000) puts it in a Hellenistic city of Syria or the Transjordan region. The Galilee proposal comes from Willi Marxsen and Werner Kelber, not from these two. **The brief makes the same mistake** ("Galilee or Syria (Joel Marcus, Gerd Theissen)"); please correct the brief too.
- Fix: ZH 「也有学者（例如约珥·马库斯、格尔德·泰森）认为它写在叙利亚一带，靠近巴勒斯坦，离犹太战争更近。」 EN "Some scholars (for example, Joel Marcus and Gerd Theissen) place it in Syria, near Palestine, closer to the Jewish War."

**00-M2. "Nearly a third" understates the passion week.**
- Location: 全书结构, last paragraph / Structure, last paragraph. ZH 「最后一周占了全书将近三分之一的篇幅。」 EN "The last week takes up nearly a third of the book."
- Problem: Chapters 11-16 have 253 of Mark's 678 verses (37%). Without 16:9-20 it is 241 of 666 (36%). That is more than a third, and the larger figure actually supports the Kähler point.
- Fix: ZH 「最后一周占了全书三分之一以上的篇幅。」 EN "The last week takes up more than a third of the book."

### SHOULD-FIX

**00-S1. Wrede's thesis is slightly misstated.**
- Location: 怎样读这卷书 §7 / How to Read §7. ZH 「马可为了解释这个落差，就加上了这些保守秘密的命令」 EN "and Mark added these commands to secrecy to explain the gap."
- Problem: Wrede (*Das Messiasgeheimnis in den Evangelien*, 1901) placed the secrecy motif in the church's tradition before Mark. In his view Mark took the motif over and developed it; Mark did not invent it. The brief asks for Wrede's view "on its own terms", so this matters.
- Fix: ZH 「这些保守秘密的命令，是早期教会的传统为了解释这个落差而加上的，马可把它们写进了福音书。」 EN "the commands to secrecy arose in the church's tradition to explain the gap, and Mark took them up into his Gospel."

### CONSIDER

**00-C1. Isa 40:9 and 52:7 are merged in the English.**
- EN, Key Verses §1: "Isaiah speaks of the 'herald of good news' who says to Zion, 'Your God reigns' (Isa 40:9; 52:7)."
- In the ESV, Zion itself is the herald in 40:9 ("O Zion, herald of good news … 'Behold your God!'"). "Who says to Zion, 'Your God reigns'" comes only from 52:7. The ZH is fine because the CUV reads 40:9 as 「报好信息给锡安的」.
- Suggested EN: "Isaiah speaks of a 'herald of good news' (Isa 40:9) and of the one 'who brings good news … who says to Zion, "Your God reigns"' (Isa 52:7)."

**00-C2. Acts 4:13 in a literacy-class meditation.**
- Meditation: 「原是没有学问的小民」 / "uneducated, common men".
- Here ἀγράμματοι most likely means "without formal scribal training", not "unable to read". The meditation never says Peter was illiterate, but set in a literacy class it implies it. The meditation's point works either way.
- Optional addition: ZH 「（意思是没有受过拉比的训练）」 EN "(that is, without formal rabbinic training)". Otherwise leave as is.

**00-C3. Dating section: the post-70 view.**
- §4 gives two views. A large group of critical scholars, Marcus and Theissen among them, put Mark just after 70. The draft cites both men in §5, so one clause in §4 would be enough. This is not required, because Luke 00 and Acts 00 also give only the two views.
- If added, ZH 「也有学者（例如马库斯、泰森）定在70年以后不久。」 EN "Others (e.g. Marcus, Theissen) date it shortly after 70."
- On Lane: Hengel's date (c. 69, *Studies in the Gospel of Mark*, 1985) is certain. I recall that Lane (NICNT, 1974) dated Mark shortly after the Neronian persecution, in the mid-to-late 60s, but I cannot confirm his exact range. "In this period" is safe enough. Do not give Lane a precise year.

**00-C4. Bauckham's inclusio.**
- Attributing the argument to Bauckham is correct (*Jesus and the Eyewitnesses*, 2006, ch. 6), and so is the description (Simon named twice at 1:16, last at 16:7).
- The brief asked for "many take" wording. Adding that not everyone is convinced would be more balanced.
- ZH add 「许多人觉得这个看法有说服力，也有人认为证据不足。」 EN add "Many find this persuasive; others think the evidence is thin."

**00-C5. *kentyriōn* as a "Latin word".**
- ZH 「原文用的是拉丁词」. The word is a Greek transliteration of Latin *centurio*. Suggest 「原文用的是拉丁借词」, which matches the EN "Latin loanword".

**00-C6. Length (35.9 KB → about 35 KB).** Possible cuts:
- (a) How to Read §2-4 repeat Key Verses §1-3. Shorten §4 (Son of Man) to one sentence pointing to 8:31 and 10:45, since Dan 7 comes back in ch. 14.
- (b) Key Verses §1: drop the sentence on the two readings of "beginning" (about 150 B per language) or shorten it to one clause.
- (c) Meditation, paragraph 5 ("也许你和孙奶奶正相反…"): it can lose one of its three sentences.

---

## 01.md — Mark 1

### MUST-FIX

**01-M1. 1:36-37: the verb is confused, and one reference does not fit.**
- Location: 深读 1:35-45 §2 / Going Deeper 1:35-45 §2.
  - ZH 「「追」这个词有紧追不放的意思。在马可福音里，人找耶稣常常不是好事（3:32；8:11；11:18；14:1，原文都用这个动词）。」
  - EN "The verb rendered 'searched for' carries the sense of hunting someone down. In Mark, people 'seeking' Jesus is often not a good thing (3:32; 8:11; 11:18; 14:1, all with the same Greek verb)."
- Problem 1: Both texts read as if "this verb" (追, "searched for") means καταδιώκω. But καταδιώκω occurs only at 1:36 in the whole NT. The verb in 3:32, 8:11, 11:18 and 14:1 is ζητέω, the 「找」 / "looking for" of 1:37.
- Problem 2: In 8:11 the Pharisees seek a sign, not Jesus.
- Problem 3: The pattern has a clear exception at 16:6 (「你们寻找…耶稣」), where seeking Jesus is good.
- Fix, ZH: 「「追」（*katadiōkō*，新约只在这里出现）有紧追不放的意思。西门说「众人都找你」，这个「找」（*zēteō*）在马可福音里常常不是好事：家人来「找」他，要拉他回去（3:21、32）；宗教领袖「想法子」要除灭他、捉拿他（11:18；12:12；14:1，原文都是这个动词）。只有复活的早晨，妇女们「寻找」他，才得着好消息（16:6）。」
- Fix, EN: "The verb for 'searched for' (*katadiōkō*, found only here in the NT) carries the sense of hunting someone down. And the 'looking for' of Simon's report (*zēteō*) is often not a good thing in Mark: his family come 'seeking' him to take him home (3:21, 32); the religious leaders 'seek' a way to destroy and arrest him (11:18; 12:12; 14:1, all this verb). Only on Easter morning does seeking Jesus meet good news (16:6)."
- If space is tight, at least replace 8:11 with 12:12 and change "this verb" to "the verb 'looking for' in 1:37 (*zēteō*)".

**01-M2. Jer 16:16 is presented as a restoration text.**
- Location: 深读 1:16-34 §1. ZH 「「得人如得鱼」可能叫人想起耶利米书16:16，神要「召许多打鱼的」把百姓带回来。」 EN "'Fishers of men' may recall Jeremiah 16:16, where the LORD is 'sending for many fishers' to bring back his people."
- Problem: In context the fishers of 16:16, together with the "hunters", are agents of judgment: "for my eyes are on all their ways … I will doubly repay their iniquity" (16:17-18). Only the verses before them (16:14-15) promise a return. The draft's description of the OT text is not accurate. Other fishing images in the prophets also speak of judgment (Amos 4:2; Hab 1:14-17).
- Fix:
  - ZH: 「「得人如得鱼」可能叫人想起耶利米书16:16，神要「召许多打鱼的」；在那里打鱼的是来审判的（16:17-18），紧接在应许百姓归回的话以后（16:14-15）。耶稣的呼召却是把人从将来的审判中召出来，归向神的国。」
  - EN: "'Fishers of men' may recall Jeremiah 16:16, where the LORD is 'sending for many fishers'; there the fishers come in judgment (16:17-18), right after a promise of return (16:14-15). Jesus' fishers gather people out of the coming judgment into the kingdom."
  - Shorter option: drop the Jeremiah sentence.

**01-M3. 1:45 "changing places" is stated as fact.**
- Location: 深读 1:35-45 §5 and its 要点 / The point.
  - ZH 「这是一个预表：耶稣要取那被弃绝之人的地位，好叫被弃绝的人得以回来。」 and 要点 「自己却留在城外的旷野」
  - EN "It is a foreshadowing: Jesus will take the place of the outcast…" and The point "and took his place out in the wilderness."
- Problem: The reading is theologically rich and some good commentators hold it. But Mark gives the reason Jesus stayed outside: the crowds (1:45, "people were coming to him from every quarter"). Jesus was not shut out as unclean. To call it a foreshadowing outright states a disputed reading as settled. The 要点 / point then repeats it as fact.
- Fix, §5: ZH 「有些释经者在这里看见一个预影：耶稣要取那被弃绝之人的地位（参来13:12），好叫被弃绝的人得以回来。马可直接说的原因，是人从各处来就他。」 EN "Some interpreters see a foreshadowing here: Jesus will take the place of the outcast (see Heb 13:12), so that outcasts may be brought back. The reason Mark gives directly is the crowds coming from every quarter."
- Fix, 要点 / point: ZH 「他伸手摸了那不洁净的人，那人洁净了，耶稣却不能再明明地进城。」 EN "He touched the unclean man and made him clean, and then could no longer openly enter a town."

### SHOULD-FIX

**01-S1. 1:12-13: Matthew and Luke read into Mark; key OT background missing.**
- Location: 深读 1:9-15 §3.
  - ZH 「在旷野失败的是以色列，在旷野得胜的是神的儿子」 and 「两种读法都承认，这是神的儿子进入撒但的地盘，在那里站住了。」
  - EN "Israel failed in the wilderness, and the Son of God stood firm there" and "standing his ground". The same idea is in the 要点 「他在旷野站住了」 / "He stands firm in the wilderness".
- Problem: Mark does not say how the temptation ended. The Israel typology with victory is made explicit by Matthew and Luke through the Deuteronomy quotations. In Mark, the outcome is shown by what follows: demons obey him (1:24-27, 34) and the strong man is bound (3:27). Mark's own detail, angels serving him in the wilderness, closely echoes Elijah (1 Kgs 19:4-8: an angel feeds him in the wilderness, and he goes forty days and forty nights). Moses' forty days (Exod 34:28) is also relevant. The draft leaves out both.
- Fix: replace the forty-days sentence.
  - ZH 「四十天叫人想起以色列人在旷野四十年，也叫人想起摩西在山上四十昼夜（出34:28），和以利亚在旷野得天使供给、走了四十昼夜（王上19:5-8）。马可没有说试探的结果；可是接下来污鬼一见他就战惊（1:24、34），后来耶稣也说壮士已经被捆绑（3:27），可见他在旷野站住了。」
  - EN "The forty days recall Israel's forty years in the wilderness, Moses' forty days on the mountain (Exod 34:28), and Elijah fed by an angel in the wilderness before his forty days' journey (1 Kgs 19:5-8). Mark does not narrate the outcome; but the demons' terror at his coming (1:24, 34), and Jesus' later word about binding the strong man (3:27), show that he stood firm."
  - Delete the Israel-failed sentence or keep it with "as Matthew and Luke make explicit".

**01-S2. 1:31 ἐγείρω: the resurrection echo is overread.**
- Location: 深读 1:16-34 §3. ZH 「「扶她起来」的那个词，马可后来也用在复活上（16:6）；许多人认为马可有意这样写。」 EN "…and many think the echo is deliberate."
- Problem: ἐγείρω is a very common verb in Mark: 2:9, 11, 12; 3:3; 5:41; 9:27; 10:49; 13:8, 22. The echo is suggestive, not established. "Many" overstates.
- Fix: ZH 「「扶她起来」的那个词（*egeirō*）很常用，马可也用它说复活（16:6）；有些释经者认为这里有意叫人想到复活。」 EN "The verb for 'lifted up' (*egeirō*) is common, but Mark also uses it of the resurrection (16:6), and some interpreters think the echo is intended."

**01-S3. 1:41 variant: the explanation of the anger is presented as the only one.**
- Location: 深读 1:35-45 §4. ZH 「指耶稣对疾病和死亡的义怒」 EN "meaning Jesus' righteous anger at disease and death."
- Problem: Supporters of ὀργισθείς explain the anger in several ways: at the disease and the power of evil (the most common), at the man's "if you will", at the exclusion the disease imposed, or at the interruption. Also, the strong verb of 1:43 (ἐμβριμησάμενος, "sternly charged") is usually part of this argument.
- The facts are correct: D and Old Latin read ὀργισθείς; the UBS/Metzger committee chose σπλαγχνισθείς; NIV 2011 has "Jesus was indignant". The repo's `EnglishNIVBible.xml` is the 1984 text ("Filled with compassion"), so do not "verify" the NIV against that file.
- Fix: ZH 「……可能是原文（新国际版2011年修订版译作恼怒；参1:43「严严地嘱咐」也是很强的词），多数持这种看法的人认为，那是耶稣对疾病和罪恶权势的义怒。」 EN "…may be original (the 2011 NIV has 'Jesus was indignant'; compare the strong verb 'sternly charged' in 1:43); most who hold this view take it as Jesus' righteous anger at disease and the power of evil."

### CONSIDER

**01-C1. Ground "the Father's sending" in Mark's own wording.**
- The 要点 / point for 1:35-45 and the meditation rest on the "came out from God" reading of 1:38, which §3 has just called one of two readings. Mark does speak of the Son as sent: 9:37 「那差我来的」 / "him who sent me" and 12:6.
- Add to the end of §3: ZH 「马可在别处也说到父的差遣（9:37；12:6）。」 EN "Mark elsewhere speaks of the Father's sending (9:37; 12:6)."

**01-C2. 1:2-3 and the Trinity.**
- ZH 「等于说耶稣的来临，就是耶和华自己的来临」 / EN "the coming of Jesus is the coming of the LORD himself."
- The claim is sound and well supported (Watts; Marcus). But in Mark's wording God speaks to "you" ("before your face"), which separates the Sender from the One who comes. One clause would block a modalist misreading.
- ZH 「……就是耶和华自己的来临；而且在马可的引文里，是神对「你」说话，父差遣子，子来到。」 EN "…the coming of the LORD himself; and in Mark's wording God addresses 'you': the Father sends, the Son comes."

**01-C3. 1:8 "outpouring".** Ezek 36:26-27 speaks of "putting" the Spirit within. For "outpouring" add Joel 2:28 (CUV 珥2:28 「我要将我的灵浇灌凡有血气的」; ESV "I will pour out my Spirit on all flesh"), or change 浇灌 / "outpouring" to 赐下 / "gift".

**01-C4. 1:13 wild animals, a third reading.** Many read Ps 91:11-13 behind 1:13 (angels guard; treading on lion and serpent): protection in danger, which combines the two listed readings. Optional, one line.

**01-C5. 1:1 text.** Accurate as written: ℵ* omits; B, D, L, W have it; NA28 brackets it. Optionally add that a later corrector of Sinaiticus supplied the words, and that Θ, 28 and Origen also lack them. Low priority.

**01-C6. Meditation: "well pleased" now rests on believers.**
- ZH 「父对他说的那句「我喜悦你」，现在也临到一切信靠他的人身上」 / EN "the Father's 'with you I am well pleased' now rests on all who trust him."
- This is sound as union with Christ, but the Son's own sonship is unique. Add "in him" (Eph 1:6, CUV 「在爱子里」).
- ZH 「因着他，凡信靠他的人在爱子里也蒙父悦纳（弗1:6）。」 EN "Because of him, all who trust him are accepted by the Father in the Beloved (Eph 1:6)."

**01-C7. Meditation overstates 1:34.**
- ZH 「迦百农一夜之间，几乎每一家都有人得了医治」 / EN "In one night nearly every house in Capernaum had someone healed."
- 1:33-34 says the whole city gathered and he healed "many". Suggest ZH 「合城的人都聚在门前，许多人得了医治」 EN "the whole town had gathered at the door, and many were healed."

**01-C8. Length (37.3 KB → about 35 KB, about 2.3 KB to cut).**
- (a) Delete the 「本章讨论」 / "This chapter discusses" paragraph (about 0.65 KB for both languages). It repeats the 深读 headings, and Luke chapters do not have one.
- (b) Merge 深读 1:16-34 §4 (sundown) into §3 as one sentence (about 0.3 KB).
- (c) 1:1 §1: drop "Some think they were added later; others think a scribe…" down to one clause (about 0.25 KB).
- (d) Meditation, paragraph 5: cut the sentence beginning 「这样的骄傲会把人累垮…」 / "That pride can wear a man out…" (about 0.2 KB).
- (e) Meditation, paragraph 3 repeats §3's "the crowd's needs did not set his direction". Keep it in one place only (about 0.3 KB).
- (f) 1:41 §4: the M/S fixes above add text. Offset by dropping 「布鲁斯·麦慈格所在的」 / "on which Bruce Metzger served" → 「联合圣经公会希腊文新约的编委会」 / "the UBS committee", or simply "most textual critics".
- Together (a)-(e) save about 1.7 KB. Tightening paragraph 6 of the meditation gets the rest.

---

## Verified and sound (keep)

**Attributions and data the drafter asked about:**
- Papias (Eusebius *HE* 3.39.15), Irenaeus *AH* 3.1.1, Clement (*HE* 6.14.6-7): correct.
- Hengel's c. 69 (1985): correct. Lane in the second half of the 60s: safe as worded, but see 00-C3.
- J. A. T. Robinson's early date (*Redating the NT*, 1976): correct.
- Kähler's "Passionsgeschichten mit ausführlicher Einleitung" (1892/96): correct, and he said it of the Gospels generally. The hedge "As Martin Kähler put it" is right.
- Edwards, "Markan Sandwiches", *NovT* 31 (1989): 193-216: correct.
- Bauckham, *Jesus and the Eyewitnesses* (2006), 1:16 / 16:7 inclusio: correct. Bauckham, "Jesus and the Wild Animals (Mark 1:13)", in *Jesus of Nazareth: Lord and Christ* (1994): correct.
- Rikki Watts, *Isaiah's New Exodus in Mark* (1997): correct.
- Dodd ("has come", *Parables of the Kingdom*, 1935): correct. Ladd's already / not yet: correct.
- Priene calendar inscription, 9 BC, εὐαγγέλια of Augustus' birthday: correct.
- 1:41: D and Old Latin read ὀργισθείς; the UBS/Metzger committee chose σπλαγχνισθείς; NIV 2011 has "Jesus was indignant": all correct.
- 1:1: ℵ* omits; B, D, L, W include; NA28 brackets: correct.
- 1:2 Byzantine "in the prophets" / KJV: correct.
- Latinisms (κοδράντης 12:42, πραιτώριον 15:16, κεντυρίων 15:39, Mark alone among the Gospels): correct.

**Word data:**
- σχίζω only at 1:10 and 15:38 in Mark (σχίσμα in 2:21 is a different word): correct.
- φιμόω at 1:25 and 4:39: correct, and "muzzle" is a fair gloss (compare 1 Cor 9:9).
- ἐγείρω at 1:31 and 16:6: correct, but see 01-S2.
- καταδιώκω at 1:36: correct (an NT hapax), but see 01-M1.
- διακονέω at 1:13 and 1:31: correct.
- ἐκβάλλω at 1:12, 34, 39: correct.
- παραδίδωμι at 1:14; 9:31; 10:33: correct.
- Jesus praying alone three times (1:35; 6:46; 14:32-39), all at night: correct.
- εὐθύς eleven times in Mark 1 (NA28: 1:10, 12, 18, 20, 21, 23, 28, 29, 30, 42, 43) and about forty in the book: correct.

**Doctrine:**
- 00 on 10:45 states substitution plainly (ἀντί; Isa 53:12).
- 01 guards against adoptionism at the baptism and states the Trinity at 1:9-11.
- The meditation of 01 gives the gospel before the step: Christ's lived obedience for us, his sin-bearing on the cross, and the Father waiting.
- Both meditations end on Christ.
- Wrede is set out fairly beside the historical reasons for the secret, and the Synoptic pointer matches Luke 00.
- Chinese/English parity is good throughout. No claim appears in one language only, apart from the Isa 40:9 nuance in 00-C1.

**Corrections to the brief:**
- §2 "Place": "Galilee or Syria (Joel Marcus, Gerd Theissen)" should read "Syria near Palestine (Marcus, Theissen); Galilee is Marxsen/Kelber".
- Its other attributions checked here (Papias, Irenaeus, Clement, Kähler, Bauckham, Edwards, Metzger/1:41) are correct.

## Verdicts

- **00.md:** ready after must-fix items (must-fix 2, should-fix 1, consider 6).
- **01.md:** ready after must-fix items (must-fix 3, should-fix 3, consider 8).

## Applied (reviser)

Reviser: original drafter. Date: 2026-12-05. Both languages changed in parallel for every item.

**00.md**
- 00-M1: applied. Changed to "Syria, near Palestine" (zh 叙利亚一带，靠近巴勒斯坦). The coordinator had already corrected the brief.
- 00-M2: applied ("more than a third" / 三分之一以上).
- 00-S1: applied. The secrecy commands now arise in the church's tradition before Mark, and Mark takes them up.
- 00-C1: applied. The EN now quotes Isa 40:9 and 52:7 separately; the ZH was unchanged.
- 00-C2: applied. Added the gloss (that is, without formal rabbinic training / 意思是没有受过拉比的训练) to Acts 4:13.
- 00-C3: applied. Added one sentence for the post-70 view (Marcus, Theissen). Lane keeps no precise year.
- 00-C4: applied ("many find this persuasive; others think the evidence is thin").
- 00-C5: applied (拉丁借词).
- 00-C6: applied.
  - (a) How to Read §4 cut to one sentence.
  - (b) The "beginning" sentence cut to one clause.
  - (c) One sentence cut from meditation paragraph 5.
  - Also dropped the repeated 15:39 quotation in Key Verses §4, the 8:18 quotation in How to Read §5, and one sentence in Author §3.
- Size: 35,282 B.

**01.md**
- 01-M1: applied the full fix. *katadiōkō* (NT hapax) is now kept apart from *zēteō*. The references are now 3:21, 32; 11:18; 12:12; 14:1 (8:11 dropped), with 16:6 as the exception.
- 01-M2: applied the full fix. Jer 16:16 is now described as judgment (Jer 16:17-18), following the promise of return (Jer 16:14-15).
- 01-M3: applied. §5 now reads "some interpreters see a foreshadowing" (see Heb 13:12) and gives Mark's own reason. The 要点 / point was rewritten as suggested.
- 01-S1: applied. Added Moses (Exod 34:28) and Elijah (1 Kgs 19:5-8). The "Israel failed" sentence is gone. "Stood firm" now rests on 1:24, 34 and 3:27.
- 01-S2: applied (*egeirō* is common; "some interpreters").
- 01-S3: applied. Added the 1:43 "sternly charged" point; the explanation now reads "most who hold this view… disease and the power of evil".
- 01-C1: applied (9:37; 12:6).
- 01-C2: applied. Added "God addresses 'you': the Father sends, the Son comes."
- 01-C3: applied. Added Joel 2:28 for "outpouring".
- 01-C4: not applied. The Ps 91 third reading was left out to save space; the two listed readings stand.
- 01-C5: not applied. Low priority, and it would add length.
- 01-C6: applied ("accepted by the Father 'in the Beloved' (Eph 1:6)" / 「在爱子里」).
- 01-C7: applied ("the whole town had gathered at the door, and many were healed").
- 01-C8: applied.
  - (a) Removed the 本章讨论 / "This chapter discusses" paragraph.
  - (b) Merged the sundown point into §3.
  - (c) Cut the 1:1 variant explanation to one clause.
  - (d) Cut the 「这样的骄傲会把人累垮」 sentence.
  - (e) Kept the crowd's-needs line only in §3.
  - (f) "Metzger's committee" became "most textual critics" / 多数经文鉴别学者.
  - Further cuts: the KJV "in the prophets" sentence, the "God's reign (Isa 52:7)" clause, the Jas 2:19 quotation (reference kept), the 1:35 wilderness-echo sentence, the Zebedee sentence, and parts of meditation paragraphs 1-3, 5 and 7.
- Size: 36,195 B. It is still about 1.2 KB over 35 KB, because M1, M2, M3 and S1 added text.

**Checks:** check_cuv_quotes on both files flags only the same non-Scripture phrases as before (patristic, Priene and Kähler citations, characters' speech). The abbreviation-before-reference check shows only intended book abbreviations. Build plus pytest: 37 passed. plans/books.json was restored with git checkout.

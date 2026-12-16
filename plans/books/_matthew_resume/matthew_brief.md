# Matthew — Book Brief (planning only; delete this folder before the release commit)

Book: 马太福音 / Matthew, book 40, abbr 太, 28 chapters + 00 introduction.
Files: `plans/books/matthew/00.md` … `28.md`; `plans/books/matthew/book.json` exists.

**Publishing:** each pair (or batch) goes live as soon as it clears all three reviews: book-publisher commit, push, PR to `main`; the user merges (GitHub Pages deploys from `main`).

## 0. Read before drafting or revising

1. `plans/books/WORKFLOW.md` in full: section 6, Lessons learned, every "Meditation themes already used" list, every "After X" note (especially *Luke*, *Mark*, *After Mark*), *Retired frames*.
2. `plans/books/luke/00.md` (Synoptic problem, date options) and `plans/books/mark/00.md` (Papias, date): Matthew 00 points back to both. Two late Mark chapters (e.g. `mark/14.md`, `mark/16.md`) for length, meditation texture and safeguarding wording.
3. `scripts/build_book_plan.py` header (front matter, `::zh` / `::en`, body syntax).
4. This brief: section 3 for your chapter, section 4 (your row and its neighbours'), section 5, "Notes from reviews"; from batch 2 on, the finished meditations of earlier Matthew batches.
5. Where Mark or Luke already treats a point, the parallel chapter's 深读 (named in section 3): point back, do not re-argue.

## 1. Tools and rules for every agent

- `python3 scripts/bible_lookup.py 40:5:3,4` prints CUV | ESV. Look up every verse before quoting (41 Mark, 42 Luke, 23 Isaiah, 24 Jeremiah, 28 Hosea, 38 Zechariah).
- `python3 scripts/check_cuv_quotes.py plans/books/matthew/NN.md` lists 「」 text that is not verbatim CUV. Fix real misquotes; remove quote marks from glosses.
- Check with `python3 scripts/build_book_plan.py && python -m pytest tests/ -q`; restore `plans/books.json` only if your own build changed it. Only the book-publisher commits `books.json`; check the entry count after every publish.
- **No commits by drafters or reviewers.** The coordinator commits work in progress often; the `book-publisher` does the publish commit.
- Reviewers write full reports to `plans/books/_matthew_resume/NN_<theology|application|chinese>.md` (a pair may share, e.g. `0001_theology.md`) and reply with verdict and counts only; revisers append "Applied (reviser)". If a reviewer cannot write, the coordinator saves its reply there.
- Target ~35 KB per file; aim at 33 KB in the draft.

**References and the build.** `scripts/verse_refs.py` looks only at the characters right before the digits.
- **太 is Matthew's abbreviation and a common character** (太多、太久、太太、太阳、不太): a bare reference right after 太 is read as Matthew. Never write N:N directly after it.
- **Inside Matthew chapters a bare reference after 可/路/约/但/来/加/得/多/书 is read as that book** (不可、可见、道路、但是、来到、加上、得着、许多、读书). Put a word or bracket in between: 「许多人认为（5:17）」 is safe, 「许多5:17」 is not; 「保罗在3:5说」, 「可见本章第5节」.
- Parallels: 可N:N, 路N:N, 约N:N. A bare reference right after another book's reference in the same bracket inherits that book (「（可8:29；16:16）」 = Mark 16:16): put Matthew refs first or write 太16:16 / 本章16节. In ::en a bare ref after another Gospel's ref needs "Matt".
- **本书N:N is read as Joshua (书)**: write 本书第十六章18节 or a bare （16:18）.
- **LXX psalm numbers in words** (那里编为第一百零九篇). Non-biblical refs take a period: 《十二使徒遗训》8.2, 优西比乌《教会史》3.39.16, *Ant.* 17.174, 《密西拿·先贤篇》3.2. Sirach as 《便西拉智训》第五十一章.
- 1 John is 约一; after 一 repeat the Gospel's name before a John reference.

**CUV / ESV text** (looked up 2026-12-10; `***` = the ESV XML omits the verse; — = verse absent from the CUV XML):

| Ref | CUV XML | ESV XML | Note |
|---|---|---|---|
| 6:13b | prints 「因为国度、权柄、荣耀，全是你的，直到永远。阿们！」 | ends "deliver us from evil." | absent from ℵ B D, Origen, Tertullian; *Didache* 8.2 has "for yours is the power and the glory for ever"; most: early liturgical addition (Metzger), true praise (1 Chr 29:11) |
| 12:47 | prints | `***` | absent from ℵ* B L |
| 16:2b-3 | prints | prints (footnote) | absent from ℵ B f13 |
| 17:21 | prints 「若不祷告、禁食」 | `***` | from Mark 9:29 (see the Mark 9:29 note) |
| 18:11 | — | `***` | many printed 和合本 carry it (from Luke 19:10): say so hedged, do not quote it from the XML |
| 21:44 | prints | prints (footnote) | absent from D, some Old Latin |
| 23:14 | — | `***` | as 18:11 (from Mark 12:40); the XML has seven woes (23:13, 15, 16, 23, 25, 27, 29) |
| 24:36 | 「子也不知道」 | "nor the Son" | absent from many later mss and the KJV |
| 27:35 | 「就拈阄分他的衣服」 only | same | KJV adds the Ps 22:18 line (from John 19:24) |
| 27:49 | ends 「看以利亚来救他不来」 | same | ℵ B C add the spear-thrust (from John 19:34) |

Also: 6:33 CUV 「先求他的国」, ESV "kingdom of God" (text difference: do not call either wrong); 19:17 CUV 「你为什么以善事问我呢？」 (critical text; KJV follows Mark 10:18); CUV and ESV both have the short forms at 5:22 (no "without cause"), 5:44, 20:16, 20:22, 25:13 (KJV longer). No meditation rests on 6:13b, 12:47, 17:21, 18:11, 23:14 or 27:49b.

**CUV spellings** (from the XML):
- Genealogy: 「她玛氏」 (1:3; Gen 38:6 also 她玛: never 他玛), 「喇合氏」, 「路得氏」, 「乌利亚的妻子」 (1:6; in prose 「乌利亚的妻子（拔示巴）」 is fine), 耶哥尼雅, 撒拉铁, 所罗巴伯.
- Places: 伯利恒, 拿撒勒, 迦百农, 拉玛, 拉结 (2:18), 西布伦、拿弗他利 (4:13), 约旦河外, 低加坡里 (never 低加波利), 加大拉 (8:28; Luke 8 and Mark 5 have 格拉森: point back to Luke 08), 哥拉汛、伯赛大, 革尼撒勒, 伯法其, 伯大尼, 客西马尼, 各各他 「意思就是『髑髅地』」, 亚利马太 (27:57), 血田 (27:8).
- **Tyre**: prose 推罗; keep CUV 泰尔 inside quotations (11:21, 22; 15:21). **Samaria**: prose 撒玛利亚; 10:5 CUV 「撒马利亚人的城」 inside the quotation.
- **Caesar / Caesarea Philippi (coordinator to confirm):** the XML prints 「凯撒利亚‧腓立比」 (16:13) and 「凯撒」 (22:17, 21). Mark 08 prose wrote 该撒利亚腓立比 and 该撒; Acts prose has 凯撒利亚 (19×), Luke/Mark prose 凯撒 (37×). Proposal: 凯撒 and 凯撒利亚·腓立比 in prose (U+00B7; the XML's ‧ inside quotations) and retire WORKFLOW's "keep 该撒利亚" line.
- People: 希律王, 亚基老 (2:22), 分封的王希律 (14:1), 希罗底, 博士 (prose 东方的博士; never 三博士 as fact), 西门‧彼得 (16:16), 该亚法, 巡抚彼拉多 (Matthew has no 本丢), 巴拉巴 「一个出名的囚犯」, 「一个古利奈人，名叫西门」 (27:32), 抹大拉的马利亚, 「雅各和约西的母亲马利亚」 (ESV "Joseph"), 「西庇太两个儿子的母亲」 (no 撒罗米 in Matthew), 「税吏马太」 (10:3), 巴拉加的儿子撒迦利亚 (23:35).
- Counts: 天国 37 verses, 神的国 4 (12:28; 19:24; 21:31, 43); 大卫的子孙 11 (1:1, 20; 9:27; 12:23; 15:22; 20:30, 31; 21:9, 15; 22:42, 45); 应验 10 (1:22; 2:15; 2:23; 4:14; 8:17; 12:17; 13:35; 21:4; 26:54, 56) plus 2:17 and 27:9 「这就应了」; 小信 6:30; 8:26; 14:31; 16:8; 教会 16:18; 18:17.

## 2. Shared framework (00 sets it out; chapters point back)

**Author.** Anonymous in the text; the title is early and uniform. Matthew the tax collector (9:9; 10:3; Levi in Mark 2:14 / Luke 5:27). Papias (Eusebius, *HE* 3.39.16): "Matthew collected the oracles in the Hebrew language, and each interpreted them as he was able." Irenaeus *AH* 3.1.1 and Origen (*HE* 6.25.4) also put Matthew first, among the Hebrews. Options: (a) an earlier Hebrew/Aramaic work by Matthew (sayings or a first edition), our Greek Gospel later from him or his circle (many conservatives; check Carson and Moo); (b) "Hebrew dialect" = Jewish style of presentation (Josef Kürzinger; Gundry); (c) Papias was mistaken (many critical scholars). Our Greek Matthew does not read as a translation. Apostolic authorship: the early church uniformly, many evangelicals (Carson, Blomberg, Morris, Gundry; France cautiously); vs an anonymous Jewish-Christian scribe using a Matthean source (Davies and Allison, Luz). The book's authority does not rest on settling it.

**Date** (consistent with Luke 00 and Mark 00): (a) **before 70**: the temple stands in 5:23-24, 17:24-27 (after 70 the tax went to Jupiter Capitolinus, Josephus *J.W.* 7.218), 23:16-22, 24:15-20; John Robinson, Gundry (before 63), France (60s), Blomberg, Carson and Moo (60s plausible, check). (b) **after 70, usually 80s**: Markan priority with Mark c. 65-70; 22:7 「烧毁他们的城」; "their synagogues"; Davies and Allison (80-95), Luz (c. 80-90), Keener (70s, check), Hagner (around 70, check). 22:7 is also stock judgment imagery (Judg 1:8; Isa 5:24-25). A later date need not deny prediction.

**Place and readers.** Antioch of Syria (Streeter; John Meier with Raymond Brown, *Antioch and Rome*, 1983): most; Ignatius (*Smyrn.* 1.1 echoes 3:15) and the *Didache* (8.2; 7.1) fit Syria. Galilee or Syria-Palestine (Overman, Saldarini) and others: minorities (check names). Jewish-Christian readers (15:2 unexplained, cf. Mark 7:3-4), in tension with "their synagogues" (4:23; 9:35; 10:17; 12:9; 13:54), sent to all nations (28:19).

**Synoptic pointer.** One or two sentences back to Luke 00: on the two-source and Farrer-Goulder views Matthew used Mark (most of Mark reappears in Matthew); on the Griesbach view, and in Augustine's order (*De consensu evangelistarum* 1.2.4, check), Matthew is first. Matthew-only ("M"): magi, Egypt, Peter on the water, temple tax, 18:15-35, 20:1-16, 21:28-32, 25:1-13, 25:31-46, Judas's death, the guard, 28:16-20.

**Structure.** (a) **Five discourses** closed by 「耶稣讲完了这些话」 or a variant (7:28; 11:1; 13:53; 19:1; 26:1): 5-7, 10, 13, 18, 23-25 (or 24-25); B. W. Bacon's "new Pentateuch" (1930) is one reading of them; birth (1-2) and passion (26-28) frame. (b) **Three parts** at 「从那时候，耶稣就……」 (4:17; 16:21): Jack Dean Kingsbury (1975). Many combine.

**Key themes** (00 lists with one or two refs each): fulfillment (formula quotations; typology: 2:15, forty days, the mountain; Moses typology, 2:16 with Exod 1:22, 2:20 with Exod 4:19, Dale Allison, *The New Moses*, "many see"); **Immanuel** *inclusio* 1:23; 18:20; 28:20 (00's meditation frame; later chapters do not end on 28:20); Son of David, Son of Abraham (1:1; 8:11), Son of God (3:17; 14:33; 16:16; 27:54), worship (2:2, 11; 14:33; 28:9, 17); **kingdom of heaven** = kingdom of God (19:23-24): (a) reverent idiom avoiding the divine name (many, from Gustaf Dalman), (b) also a deliberate heaven/earth theme (Jonathan Pennington, 2007): same referent; God's reign come in Jesus (4:17; 12:28), hidden (13), coming in glory (25:31-34); **righteousness** (3:15; 5:6, 10, 20; 6:1, 33): mainly doing God's will, with gift in view (5:6), not set against Paul; **the church** (16:18; 18:17); **Jews and Gentiles**: particular (10:5-6; 15:24) then universal (2:1-12; 8:10-11; 15:28; 21:43; 24:14; 28:19), Rom 1:16; **law and gospel** (5:17-20); little faith (6:30; 8:26; 14:31; 16:8) and doubt that still worships (28:17); Hos 6:6 twice (9:13; 12:7).

**Not anti-Jewish (book-wide).** The most Jewish Gospel, by and for Jewish believers; 23 and 27:25 are intra-family prophetic speech aimed at leaders and at us. Name the history of misuse (the "Christ-killer" charge, pogroms) once in 00 and in 27, with *Nostra Aetate* 4 (1965) and Catechism 597-598 as Catholic statements, and the Reformed confession that our sins put him there.

**::zh names.** Reuse the Luke and Mark tables in WORKFLOW and existing forms: 卡森, 法兰士, 罗伯特·冈德里, 雷蒙德·布朗, 汤姆·赖特, 麦慈格, 迈克尔·利科纳, 约翰·温汉, 约翰·罗宾逊, 帕皮亚, 克雷格·基纳, 克雷格·布鲁姆伯格, 里昂·莫里斯, 格兰特·奥斯本, 约翰·斯托得, 约翰·派博, 约翰·尤达, 潘霍华《作门徒的代价》, 《天主教教理》, 《威斯敏斯德信条》, 《司可福串注圣经》, 游斯丁, 七十士译本, 英文钦定本. Chrysostom appears as 屈梭多模 (7 files) and 金口约翰 (3): the Chinese reviewer chooses one. New (proposed; full name at each chapter's first mention; Chinese reviewer confirms, theology reviewer verifies attributions):

| English | Proposed ::zh |
|---|---|
| W. D. Davies and Dale C. Allison | 威廉·戴维斯和戴尔·艾利森 (then 戴维斯和艾利森; James chapters use bare 戴维斯 for Peter Davids, so never bare 戴维斯 here) |
| Donald Hagner / Ulrich Luz / Jack Dean Kingsbury | 唐纳德·哈格纳 / 乌尔里希·卢茨 / 杰克·金斯伯里 |
| Jonathan Pennington / B. W. Bacon / Gustaf Dalman | 乔纳森·彭宁顿 / 本杰明·培根 / 古斯塔夫·达尔曼 |
| Josef Kürzinger / Oscar Cullmann / Albert Schweitzer | 约瑟夫·屈尔青格 (check) / 奥斯卡·库尔曼 / 阿尔伯特·史怀哲 |
| Ignatius of Antioch | 安提阿的伊格那丢 |
| Augustine, *De sermone Domini in monte* | 奥古斯丁《论登山宝训》 (check) |
| John Stott, *Christian Counter-Culture* | check the Chinese edition's title (《登山宝训》?) before using 《》; else 「斯托得论登山宝训的一本书（*Christian Counter-Culture*）」 |
| Lloyd-Jones, *Studies in the Sermon on the Mount* | 钟马田《登山宝训》 (check) |
| Lewis Sperry Chafer / Norman Geisler / Albert Mohler | 薛弗 (check) / 诺曼·盖斯勒 / 阿尔伯特·莫勒 |
| Gordon Wenham / William Heth | 戈登·温汉 / 威廉·赫斯 (distinguish from John Wenham, 约翰·温汉) |
| Colin Humphreys / Kepler | 科林·汉弗莱斯 / 开普勒 |

**Terms** (no quote marks in prose): 天国 (glossed once in 00 as 就是神的国); 登山宝训; 八福; 主祷文; 大使命; 五大讲论; 应验经文 (formula quotations); 以马内利; 十个童女的比喻 (25:1); 才干的比喻 (25:15 「按着各人的才干」; sums 五千、二千、一千); 娶亲的筵席 (22:2; prose 婚筵 is fine); 绵羊和山羊. Use the Mark 14 labels for the Supper views and the Luke 21 labels for the Olivet readings exactly.

## 3. Debated points by chapter (options, named representatives, symmetric labels)

"(check)" items are for the theology reviewer, who checks the brief too (the Luke and Mark briefs were wrong several times and the drafters right).

- **00:** framework above. Key verses proposal: 1:23, 5:17, 16:16-18, 28:18-20.
- **01:** genealogy vs Luke 3: point back to Luke 03 (Annius of Viterbo; Julius Africanus). Matthew: 1:1; 1:17 three fourteens (Ahaziah, Joash, Amaziah omitted at 1:8; a stylized list; David's name = 14 in Hebrew letters, "some see"); Jeconiah (Jer 22:30). **The four women** (她玛、喇合、路得、乌利亚的妻子): (a) Gentile or Gentile-linked: grace to the nations, toward 28:19 (many); (b) irregular unions in which God worked, preparing for Mary (many); (c) "sinners": weakest (Ruth is no sinner; Bathsheba is wronged by David, and naming her by Uriah keeps David's sin in view). Most combine (a) and (b). **1:16** feminine 「是从马利亚生的」 (ἐξ ἧς); the Old Syriac Sinaitic variant a minor reading (Metzger; check). **Virginal conception**: point back to Luke 01; Matthew's angle is Joseph (1:19; betrothal binding). **Isa 7:14** *ʿalmāh* / LXX *parthenos*: (a) direct prophecy of Christ only (E. J. Young, Motyer; check); (b) a sign in Ahaz's day with fuller fulfilment in Christ, read with Isa 8:8, 10; 9:6-7 (Carson, Blomberg, France; check); (c) Isa 7-11 as one messianic unit (many). 1:25: Mary's perpetual virginity (Catholic, Orthodox; Catechism 499-500, check) vs ordinary marriage afterwards (most Protestants); brothers per James 00.
- **02:** magi (Persian priestly caste; astrology neither endorsed nor the point). **Star**: (a) Jupiter-Saturn conjunction 7 BC (Kepler); (b) the comet of 5 BC in 《汉书·天文志》 (Colin Humphreys; check); (c) a supernatural light, since it "went before them and stopped" (2:9; many). Herod died 4 BC (Josephus *Ant.* 17.167; a 1 BC minority, check). **Massacre**: not in Josephus; Bethlehem was small (a handful to perhaps twenty boys, hedged); fits Herod (*Ant.* 17.174-179); Macrobius *Saturnalia* 2.4.11 only as late. Historical (most evangelicals) vs a theological story on Moses' pattern (many critical scholars; Raymond Brown, check): symmetric. **2:15 Hos 11:1**: Jesus as the true Son/Israel (typology; France, Carson, G. K. Beale 2012, check). 2:17-18 Jer 31:15 (with 31:16-17). **2:23** ("prophets", plural): (a) Isa 11:1 *nēṣer* "branch" (many); (b) Nazirite (Judg 13:5; but Jesus was not one); (c) "despised" (John 1:46; Isa 53:3; Carson combines (a) and (c)).
- **03:** 3:2 = 4:17; Pharisees and Sadducees paired; 3:11 fire (judgment, purification, or both). **3:15 「尽诸般的义」**: (a) identification with sinful Israel (many; retired as a meditation frame); (b) obedience to God's will and plan (France, Carson); (c) the start of the obedience counted for his people (some Reformed readings; hedge). Most combine. 3:17 「这是」 (public) vs 「你是」 (Mark, Luke).
- **04:** temptation: point back to Luke 04 (Matthew's order: temple second, mountain last; Deut 6-8). 4:12-16 Isa 9:1-2; 4:17 Kingsbury's marker; the call (torn nets are 1 Peter 05's).
- **05:** μακάριος "blessed / flourishing" (Pennington 2017) and 有福 as God's verdict, not folk 福气; gifts before demands (5:3, 10 frame). Luke 6: point back to Luke 06. **Views of the Sermon**: (a) a Lutheran reading: an impossible ideal that drives to Christ; (b) Anabaptist: literal rule now (Schleitheim, 1527); (c) classic dispensational: law of the coming kingdom (Scofield notes, Chafer; progressives differ); (d) medieval Catholic counsels of perfection (Aquinas on precepts and counsels; check); (e) Reformed and most evangelicals: kingdom ethics now, by grace, for the already blessed (Stott, Lloyd-Jones, Carson). Bonhoeffer as a voice. **5:17-20**: (a) moral law abides, ceremonial and civil fulfilled in Christ (WCF 19.3-5); (b) the whole Law fulfilled in Christ and reaching disciples through his teaching (Moo; check Carson); (c) Law still binding for Jewish believers (some messianic Jewish readings). 5:20: a new heart, not more rules. **5:32 / 19:9 exception**: point back to Mark 10 and 1 Corinthians 07; *porneia* as (a) sexual immorality, divorce and remarriage for the innocent party (Erasmus, Reformers, WCF 24.5-6; Carson, Blomberg); (b) betrothal unfaithfulness only (cf. 1:19; Piper); (c) unlawful (incestuous) unions (Lev 18; Acts 15:20; Fitzmyer, check); (d) separation without remarriage (much of the early church; Wenham and Heth 1984, Heth later changed, check; Catholic, Catechism 2382-2386). Safeguarding as Mark 10 §5. **5:33-37 oaths**: Anabaptist/Quaker refusal (Schleitheim art. 7) vs lawful oaths (WCF 22; Heb 6:13; Rom 1:9). **5:38-42**: (a) personal non-retaliation, the magistrate's sword remaining (Augustine, Luther, Reformed; Rom 13:4); (b) pacifism (Mennonite; Yoder); (c) creative nonviolence (Walter Wink, check). **Safeguarding (required)**: turning the cheek never means staying with an abuser or not reporting; report abuse and crime to police and courts (Rom 13:4); victims need not reconcile with the unsafe; forgiveness does not restore office or access; no hiding for face (家丑不可外扬). 5:48 τέλειος (whole, undivided).
- **06:** secret piety; Lord's Prayer vs Luke 11 (point back); 6:11 ἐπιούσιος (daily / for tomorrow / needful); 6:13 testing or temptation, evil or the evil one; **6:13b** (table); 6:14-15 (fruit of the forgiven, not merit; safeguarding line). Anxiety meditations exist (Philippians 4): none here.
- **07:** 7:1 judging (not a ban on discernment, 7:6, 15-20, or discipline, 18:15-17); 7:7-11; 7:12 Golden Rule (Confucius's negative form 「己所不欲，勿施于人」: "many note", not a foil); 7:21-23 (those who fear 7:23 are seldom its target); 7:24-27; 7:28-29.
- **08-09:** three groups of three miracles with discipleship between (many note). Leper (Lev 13-14; no Mark 1:41 variant here). Centurion vs Luke 7 (he comes vs sends elders: the agent counts as the sender, many); 8:11-12. **8:17** Isa 53:4 (healing secured at the cross, given fully at the resurrection, not guaranteed now; 3 John 00 used it). Storm (point back to Mark 04). **Gadarenes**: point back to Luke 08 (place-names) and Mark 05; two demoniacs (Matthew also has two blind men, 9:27; 20:30): Mark and Luke focus on the spokesman (Augustine; many) vs a literary pattern (some). Matthew/Levi (9:9). 9:13 Hos 6:6. Jairus (point back to Mark 05).
- **10:** **10:5-6** (and 15:24): salvation-historical order before 28:19, not ethnic exclusion. **10:23**: (a) judgment-coming in 70 (France; check Carson); (b) resurrection and vindication (some); (c) the parousia, mission to Israel continuing until then (some; check Gundry); (d) Schweitzer: Jesus expected the end and was mistaken (state on its own terms; answer: the discourse looks beyond the first trip, 10:18). 10:34-39 (not a licence to abandon dependants). 10:29-31 used (Philippians 01).
- **11:** John's question (Isa 35; 61). **11:12**: (a) "suffers violence, and the violent take it by force": the kingdom attacked (ESV; France, Hagner, check); (b) "forcefully advancing, and eager people lay hold of it" (CUV 「努力进入的，努力的人就得着了」; NIV 1984); (c) both (some). Do not call the CUV wrong; explain βιάζεται. 11:14 Elijah (point back to Mark 09). 11:25-27. 11:28-30 (Jer 6:16; 《便西拉智训》第五十一章; 11:28 used twice).
- **12:** Sabbath (point back to Mark 02-03, Luke 06); 12:6; 12:7; 12:18-21 Isa 42:1-4. **Unforgivable sin**: point back to Luke 12 and Mark 03 (the worry itself shows it is not committed); Matthew adds 「说话干犯人子的，还可得赦免」. **Jonah's three days and three nights**: (a) inclusive reckoning (Jerusalem Talmud *Shabbat* 9.3, R. Eleazar ben Azariah, check; Esth 4:16 with 5:1); (b) a Wednesday/Thursday crucifixion (minority; tension with "the third day"). Mark 03 ended on 3:34: no meditation on 12:48-50.
- **13:** Isa 6:9-10 (Matthew's ὅτι vs Mark's ἵνα: point back to Luke 08 and Mark 04). **Tares**, "the field is the world" (13:38): (a) the kingdom's present mix in the world, not a text against discipline (Carson, France, many moderns); (b) the visible church as a mixed body till the end (Augustine against the Donatists; Calvin, check): symmetric; 18:15-17 still stands. Mustard and leaven. **Treasure and pearl**: (a) Christ/kingdom as the treasure, "in his joy" (most); (b) Christ as the merchant buying his people (a minority): main reading first. 13:52 (Matthew's self-portrait: some).
- **14-15:** Herod and John, feeding (point back to Mark 06). **14:28-33** Peter (Matthew only); 14:33 worship vs Mark 6:52. Tradition (point back to Mark 07; Matthew lacks 7:19b). **Canaanite woman**: point back to Mark 07; Matthew's distinctives: 迦南妇人, 「大卫的子孙」, silence (15:23), **15:24 「我奉差遣不过是到以色列家迷失的羊那里去」** (with 10:6), 「你的信心是大的」 vs the disciples' 小信; Jesus testing her or voicing the disciples' view to overturn it (options); answer the "Jesus learned to drop prejudice" reading. 4000 (point back to Mark 08).
- **16:** 16:2b-3 (table); leaven = teaching (16:12). **16:18 「在这磐石上」** (Πέτρος / πέτρα; Aramaic *kêpā*): (a) Peter as the foundational apostle confessing Christ, with the apostles (Eph 2:20), without successors in that role (many Protestants: Carson, France, Blomberg, Cullmann); (b) Peter's confession (Chrysostom *Hom. Matt.* 54.3, Luther, Calvin: check each); (c) Christ himself (Augustine later, *Retractationes* 1.21, leaving both open; 1 Cor 3:11); (d) Roman Catholic: Peter and his successors (Vatican I, *Pastor Aeternus*, 1870; Catechism 552-553, 881, check). The readings overlap. **Keys / binding and loosing** (16:19; 18:18): forbidding/permitting and condemning/acquitting; ἔσται δεδεμένον "shall have been bound" (many take; hedge); Reformed: preaching and discipline (Heidelberg Q83-85; WCF 30); Lutheran Office of the Keys (check); Catholic (Catechism 553, 1444-1445, check). Keys are retired as a meditation image. 16:28: point back to Luke 09 / Mark 09.
- **17:** transfiguration (point back to Mark 09 / Luke 09). **Temple tax**: half-shekel (Exod 30:13); the stater pays for two; "the sons are free"; not giving offence; dating relevance; the miracle is commanded, not narrated (some note).
- **18:** child and little ones (point back to Mark 09); 18:10 angels (brief options). 18:12-14 lost sheep (to straying disciples; cf. Luke 15). **Discipline (18:15-20)**: 「告诉教会」; 「像外邦人和税吏一样」 (and how Jesus treated them, 9:10-13); 18:20 in its discipline context (cf. 《密西拿·先贤篇》3.2, check numbering). **Safeguarding (required)**: abuse and crime are never a 18:15 private matter: the victim never has to face the abuser; report to police and courts; no handling crimes privately or hiding them for face; a power imbalance changes the steps. **Forgiveness** (18:21-35): 77 or 70×7 (Gen 4:24); 10,000 talents unpayable; 「从心里」; not reconciliation with the unsafe, not withdrawing a report, not restoring office or access.
- **19:** divorce (point back to Mark 10; Hillel/Shammai there); eunuchs (19:10-12): singleness a gift, not superior, not a pressure (1 Corinthians 07); children (Mark 10:16 used); rich young man (point back to Mark 10 / Luke 18; 19:17 wording, table); 19:21 「完全人」 not a two-tier ethic (name Catholic counsels as an option); 19:28 「复兴的时候」.
- **20:** laborers: the grumblers (Pharisees / long-time disciples, 19:27 / Jewish-Gentile); grace not merit, rewards remain (25:21); not a wage lesson. 20:28 (point back to Mark 10); two blind men (Mark 10 on Jericho).
- **21:** 21:5 Zech 9:9 with Isa 62:11; two animals: reported as event (most) vs Matthew misreading parallelism (some critics): Matthew knew parallelism. Temple, fig tree (Matthew's compression; point back to Mark 11), 21:15-16 Ps 8:2 (LXX). **21:28-32** two sons. Tenants (point back to Mark 12, Luke 20). **21:43** (ἔθνει): (a) from the leaders to the renewed people of Jewish and Gentile believers (France, Carson; 21:45 the addressees); (b) classic supersession (historically common); with Rom 11:1, 25-29: God has not rejected his people. Never anti-Jewish.
- **22:** banquet (Luke 14: different occasion or variant); 22:7 (dating). **Wedding garment**: (a) righteousness given by the king (Isa 61:10; Reformed, many); (b) a life of repentance and good works (Rev 19:8 「圣徒所行的义」; many); (c) both (most). 22:10-12 used in Rev 19. 22:14. Caesar, resurrection, great commandment, David's son (point back to Luke 20, Mark 12).
- **23:** Moses' seat (23:2-3); 23:8-12 (not a ban on 牧师/老师 as job names, but on rank and control); 23:23; **23:35**: (a) Zechariah son of Jehoiada (2 Chr 24:20-22; last murder in the Hebrew canon's order; conflation or grandfather options); (b) the prophet Zechariah (Zech 1:1; Targum on Lam 2:20, check); (c) Zechariah son of Baris (Josephus *J.W.* 4.334-344; few). 23:37 hen used (Luke 13). **Not anti-Jewish (required)**: intra-Jewish prophetic critique (Amos; Qumran); aimed at religious leaders of every people, the church and the reader; sober tone; history of misuse; faithful-leader balance (1 Pet 5:2-3; 1 Thess 5:13).
- **24-25:** point back to Luke 21 (three readings and their representatives) and Mark 13 (13:14; 13:32 with Athanasius and Calvin). Matthew-specific: the double question (24:3); 24:14; 24:29-31 (France: the Son of Man's enthronement and the gospel's gathering vs most: the parousia). **24:34**: (a) contemporaries; "all these things" = 24:4-28, the parousia separated at 24:36 (Carson, France); (b) "this race" (Scofield note; some dispensationalists); (c) the generation that sees the signs (Walvoord; Bock on Luke). **24:36** "nor the Son": point back to Mark 13. Noah, "taken" (24:40; point back to Luke 17's Walvoord note). **Ten virgins**: oil = readiness / genuine faith / the Spirit (do not over-allegorize); 「我不认识你们」 (cf. 7:23). **Talents** vs Luke 19's minas (options); τάλαντον a large sum; 「我知道你是忍心的人」 (25:24) as the root; 25:21, 23. **Sheep and goats, "the least of these my brothers"**: (a) Jesus' disciples, especially his messengers (10:40-42; 12:48-50; 28:10; Carson, France, Gundry, Hagner: check each); (b) all the needy (much patristic and Catholic social teaching; Luz surveys; check others): symmetric; both require mercy to the poor (Gal 6:10; Prov 19:17); works as evidence of grace, not its ground (the sheep are surprised; 25:34 「创世以来为你们所预备的」). 25:46 (point back to Mark 09 for the conditionalism label).
- **26:** Bethany (point back to Mark 14; 26:6-13 used); thirty pieces (Zech 11:12; Exod 21:32; 26:15 used twice); Passover chronology and Supper views (point back to Mark 14, Luke 22; Matthew adds 「使罪得赦」, 26:28 used in 2 Peter 01); 26:31 Zech 13:7 (used in Mark 06); Gethsemane (the cup retired); 26:50 「朋友」. **26:52**: (a) no force for the gospel (all); (b) total pacifism (Anabaptist); (c) a personal rebuke, the state's sword remaining (Augustine, Lutheran, Reformed; Rom 13:4). 26:64 σὺ εἶπας; Dan 7:13 / Ps 110:1. Denials (point back to Mark 14, Luke 22).
- **27:** **Judas's death** vs Acts 1:18-19: (a) harmonized: hanged, the body later fell and burst; the priests bought the field with his money (Augustine, check *De consensu* 3.7; Carson, Blomberg); (b) two traditions not to be harmonized (many critical scholars); Papias's swollen-body fragment as late (check). Remorse without returning to Christ (27:4). **27:9 "Jeremiah"** (words mainly Zech 11:12-13; Jer 18-19; 32:6-15): (a) composite quotation under the major prophet's name, as Mark 1:2-3 (Carson, France, Blomberg); (b) Jeremiah heading a scroll of the Latter Prophets (b. *Baba Batra* 14b; check); (c) a slip (some); few mss read Zechariah or omit (Metzger: secondary). 27:19; 27:24 (Deut 21:6-9). **27:25 (required)**: the crowd's words, not God's curse on all Jews; never a basis for anti-Judaism; history of misuse; Jesus' blood 「为多人流出来，使罪得赦」 (26:28) as many readers' note, which must not soften the history; *Nostra Aetate* 4; Catechism 597-598; Reformed confession of our guilt. 27:46 (point back to Mark 15; used twice); curtain (Mark 15). **27:51-53**: (a) historical event (most evangelicals; check Carson, Blomberg), with John Wenham's punctuation proposal (full stop after 「坟墓也开了」; *JTS* 1981, check); (b) apocalyptic imagery (Ezek 37:12-13; Dan 12:2) not meant as report (Michael Licona, 2010; 2011 criticism by Norman Geisler and Albert Mohler; Licona later undecided, check): symmetric and careful; both affirm the bodily resurrection; genre judgments matter to inerrancy too; the church has generally read it as event. 27:54 (Mark 00 ended on 15:39). Guard (27:62-66).
- **28:** empty tomb (point back to Luke 24, Mark 16); 28:9 bodily; 28:10 used. **Guard story** (28:11-15): the stolen-body claim "to this day" (Justin, *Dialogue* 108); historical (most evangelicals) vs apologetic legend (many critical scholars): symmetric; the claim concedes the empty tomb. **28:16-20**: 28:17 used (Jude 01); 28:18 (Dan 7:14 LXX); μαθητεύσατε the main verb, "go" a participle with imperatival force (do not belittle "go"); **triune formula** (one name) vs Acts' 「奉耶稣基督的名」 (2:38; 8:16; 10:48; 19:5): (a) the same baptism, Acts naming Christ's authority (most); (b) later liturgy (some critical scholars); (c) an original "in my name" from Eusebius's short citations (Conybeare, 1901): no manuscript lacks the formula; *Didache* 7.1 (check). 28:19 「万民」.

## 4. Meditation assignments

Rules: open in the assigned scene; gospel ground before any step; speak to the reader who has failed; safeguarding or care line where marked; end on Christ and grace, never on a task. **Retired** (WORKFLOW): accusing inner voice; the phone as an image; 吃亏; sleeplessness openings; protector-deity Jesus, exams and interviews; "outside looking in"; "filled" endings; doxology endings; "came near"; hands-of-Christ endings; door; morning star; keys; "the Lord is faithful" / "he will surely do it" / 「这就够了」; "stopped for me"; "the bread still broken for me"; "among sinners" / Jesus in line at the Jordan. **After Mark:** no in-person apology endings; no "he bore X's sins" closing formula (name Christ, vary how the cross comes in); no listing sins before the blood; no 「第三天他复活了」 tag; no 「不必先……才能」; no spitting image; no phoning to apologize or asking someone to sit with me; no confessing to the pastor as the step; vary church-leader endings; at most one "for me / and me" ending per batch.

**Matthew verses already used in meditations** (no pivot or ending; a passing mention is fine): 3:17, 4:1, 5:5, 5:23-24, 8:17, 8:20, 9:36, 10:29-31, 11:28, 12:20, 12:40-41, 16:21-23, 17:5, 17:7-8, 18:15-17, 22:10-12, 26:15, 26:28, 26:29, 26:38, 26:39, 26:53, 27:40, 27:45, 27:46, 28:10, 28:17-20 (Jude 01); and Mark/Luke parallels used: feeding (Mark 6:37-39), 8:36 (= 16:26), 9:35-37 (= 18:1-5), 10:16, 10:37, 10:45 (= 20:28), Bartimaeus (= 20:30-34), temple cleansing, 12:6, 12:32-34, 13:33-37, the anointing (= 26:6-13), 14:24, 14:27, 14:50, 14:65, 14:71, Barabbas, 15:29, 15:31, 15:38, 15:39 (= 27:54), Joseph of Arimathea's courage, 16:3-6 (= 28:2-6), Levi's feast, the strong man, the hen (= 23:37), "still there is room", the lost sheep and coin, the hidden mina, Luke 23:47.

| Ch | Shape | Name | Scene | Pressure | Pivot | Ending (Christ) | Distinctive risk |
|---|---|---|---|---|---|---|---|
| 00 | adoration | 高弟兄 | Second engineer (轮机员) on an ocean freighter, nine months at sea, the only believer among twenty crew, weeks without network; reads Matthew after each watch; fears his faith shrinking without a church, his daughter growing up without him | separation for work | 1:23 「以马内利……神与我们同在」 | 28:20 「我就常与你们同在，直到世界的末了」 (the book's frame) | no doubters (Jude 01); no strange city (Hebrews 08); no storm rescue (Mark 04); no phone |
| 01 | story | 唐伯伯 | 75, retired village teacher, the only believer on the clan committee revising the 族谱 in a 江西 ancestral hall; elders want to drop a cousin in prison and an aunt who remarried; he must write the preface | clan face | 1:3-6 the four women | 1:21 「他要将自己的百姓从罪恶里救出来」 | Ruth no sinner, Bathsheba wronged: no "four sinful women"; no polemic against ancestors (1 Peter 03 nearby); no "book of life" ending (Rev 20) |
| 02 | short prayer | 傅老师 | County-town primary class teacher; a nine-year-old pupil killed at the school crossing by a drunk driver; she cannot pray or answer her class | grief, injustice | 2:16-18 Rachel 「不肯受安慰」 | 2:2 「那生下来作犹太人之王的」 with 27:37 「这是犹太人的王耶稣」: the King from cradle to cross (and risen) | lament without explanation; counselling and justice (police, courts) line; Rev 15 (father's grief) and Luke 24 (kindergarten) nearby: she is the teacher |
| 03 | one step | 彭弟兄 | 30, much-booked youth-camp speaker; this summer a younger speaker gets the main session, he a workshop; he counts registrations | ministry ambition | 3:11, 14 「给他提鞋也不配」「我当受你的洗」 | 3:15 「我们理当这样尽诸般的义」: the Son fulfils the righteousness I keep building | no "in line among sinners"; not John 3:30 (3 John 01); no follower counts on a screen; no curated image (2 Corinthians) |
| 04 | adoration | 郭师傅 | 63, retired miner with pneumoconiosis (尘肺) in a shrinking 山西 coal town; thirty years underground; closed shafts, young people gone | illness, regional decline | 4:12-16 | 4:16 「有光发现照着他们」: Jesus himself came there with the kingdom (4:17) | no promise of healing; occupational-disease (职业病) line; not the morning star |
| 05 | story | 严阿姨 | 60, retirement send-off at the 街道办; everyone says 「您真有福气」 (son abroad, pension, flat); that night she reads 5:3-4; her widowed sister, a quiet believer, is called 没福 | aging, status | 5:3-4 | 5:3 「天国是他们的」 (present tense), given by the One who became poor | 有福 ≠ 福气; no New Year 福 (2 John 00); no birthday or full-month banquet (Luke 20, 01) |
| 06 | short prayer | 廖姊妹 | Leads the Wednesday prayer meeting, admired for her prayers; alone she has not prayed in a year; a new believer asks her to teach her to pray | religious performance | 6:5-6 the Father 「在暗中」 | 6:9 「我们在天上的父」: the Son shares his Father (14:23 in the body) | door retired: do not end on the closed door; Mark 01 and 03 nearby: stress hypocrisy and the secret reward |
| 07 | one step | 任弟兄 | 38, paying the mortgage on a flat in an abandoned unfinished estate (烂尾楼); developer bankrupt; family in rented rooms | money, housing | 7:24-27 | 7:25 「因为根基立在磐石上」: Christ the foundation (1 Cor 3:11) | the rock is Christ and his word, not my effort; no policy commentary; lawful-petition line |
| 08 | adoration | 雷大爷 | 82, cured leprosy patient in a 凉山 麻风村, fingers lost; untouched by family for sixty years; a city church visits at 重阳 | illness, stigma | 8:2 「主若肯」 | 8:3 「我肯，你洁净了吧」 | end on 「我肯」, not the hand; not 8:17; volunteers not heroes |
| 09 | story | 戴姊妹 | Strict Sunday-school superintendent finds three youths smoking behind the church and wants them barred from fellowship | church conflict | 9:10-13 「你们且去揣摩」 | Hos 6:6 (9:13): the God who desires mercy provided the one sacrifice | Levi's feast retired: keep the scene at church; not the "physician" ending (Luke 05); no apology ending |
| 10 | short prayer | 莫弟兄 | 26, engineer accepted by a seminary; parents who sold their pigs for his university call it betrayal (白养你了) | family, vocation | 10:37-39 | 10:32 「我在我天上的父面前也必认他」 | not everyone must go to seminary; honour parents; 1 Peter 03 and 1 Corinthians 07 nearby |
| 11 | adoration | 常大伯 | 70, 贵州 rice farmer who still ploughs terraces with a buffalo; remembers yoking a young buffalo beside the old one; worn out since his wife's stroke | rural aging, weariness | 11:29-30 the yoke | 11:29 「我心里柔和谦卑」 | 11:28 used twice: pivot on 29-30; caregiving (2 Corinthians) nearby: keep the yoke central |
| 12 | one step | 尹姊妹 | 19, first-year student with obsessive-compulsive symptoms; a blasphemous thought in worship; confesses dozens of times a day, sure she has committed the unforgivable sin | mental health | 12:31-32 | 12:21 「外邦人都要仰望他的名」 (12:18-20 in the body) | OCD treatment line; the step is not more confession or the pastor; 12:20 only in the body |
| 13 | story | 洪老板 | Pearl wholesaler at the 诸暨 market for thirty years; his son wants him to sell up; he treats church as one more investment | business, joy | 13:44-46 | 13:44 「欢欢喜喜」: the joy of the finder, Christ the treasure (Phil 3:8) | main reading first; no prosperity; not selling all to earn salvation |
| 14 | short prayer | 岳弟兄 | 44, 安徽 riverside volunteer who jumped into a flood to pull out a child; both nearly drowned; now panics at rain and rushing water | trauma | 14:28-31 「主啊，救我！」 | 14:33 「你真是神的儿子了」: worship in the boat | the hand only in the body; trauma (PTSD) care line; Mark 04 typhoon nearby |
| 15 | story | 霍阿姨 | 52, migrant cleaner, not a church member; her daughter, 16, self-harms; at a city church's weekday clinic she is told to come to Sunday service first | family, outsider | 15:22-27 「主啊，帮助我！」 | 15:28 「妇人，你的信心是大的」 | never equate self-harm with demons; crisis line; the church's "come first" as 15:23, gently; Luke 09 nearby |
| 16 | one step | 段弟兄 | Runs a 豆浆油条 breakfast stall on an old street being cleared; three months' rent left; forgets ten years of answered prayer | livelihood | 16:8-10 「不记得那五个饼……吗？」 | 16:16 「你是基督，是永生神的儿子」 | no protector-deity; no "Lord is faithful"; 16:21-23 is 1 Peter 00's |
| 17 | adoration | 毛师傅 | 58, former 洞庭湖 fisherman, now a fishing-ban (禁渔) patrolman; his boat sunk as a fish shelter; muddled over pension paperwork | work transition | 17:24-27 「儿子就可以免税了」 | 17:27 「作你我的税银」: Christ pays with and for his own | the batch's one "for me" ending; no money promise; 17:5, 7-8 used |
| 18 | story | 龚姊妹 | Her father paralysed by a surgical error; the family is suing; the surgeon, a believer at her church, asks to meet | injustice, illness | 18:23-33 | 18:27 「主人就动了慈心……免了他的债」 | the lawsuit is lawful; full safeguarding; Philemon 18-19 and Luke 7:42 nearby |
| 19 | one step | 翁弟兄 | 29, 杭州 software engineer with stock options; keeps the commandments, tithes; plans by the share price; privately asks 「我还缺少什么？」 | wealth | 19:16-22 | 19:26 「在人这是不能的，在神凡事都能」 | not "sell all to be saved"; no needle gate; 1 Timothy's moving number nearby |
| 20 | adoration | 齐大爷 | 71, day labourer at a 零工市场 under a flyover since dawn; came to faith this year after decades of drinking; a member said 「临老才信，便宜他了」 | late conversion | 20:1-15 | 20:15 「因为我作好人，你就红了眼吗？」 | 吃亏 retired; grumbler offstage; not a wage lesson; Luke 23 thief nearby |
| 21 | story | 金姊妹 | 34, the pastor's elder daughter, always "yes"; her sister said "no", went to bars, came back and is welcomed; she feels unseen | church family | 21:28-32 | 21:42 「匠人所弃的石头已作了房角的头块石头」 | elder brother (2 Corinthians 02, Luke 15) nearby: keep yes-without-going; no church-leader ending |
| 22 | short prayer | 季姊妹 | 23, beauty-salon worker, two cosmetic procedures, saving for a third; compares her face with clients' | body image | 22:20-21 「这像和这号是谁的？」 | 22:21 「神的物当归给神」: she is God's, remade by Christ the image (Col 1:15) | not condemning procedures as such; eating-disorder line; no phone image; 22:10-12 used |
| 23 | one step | 郝姊妹 | 31, in a church where the founder is called 属灵父亲; her job, marriage and money need his 遮盖 | church power | 23:8-10 | 23:10 「只有一位是你们的师尊，就是基督」 | spiritual-abuse (属灵虐待) line and faithful-leader balance; 2 John 01 (high-control group) and 3 John 01 nearby |
| 24 | short prayer | 宁阿姨 | 66, retired community doctor; after 医闹, fake medicines and a colleague's corruption she trusts no one, even at church | cynicism | 24:12-13 「爱心才渐渐冷淡了」 | 24:31 「将他的选民，从四方……都招聚了来」 | three end-times meditations exist: no fear-of-the-end; no "Lord is faithful" |
| 25 | story | 易弟兄 | 47, volunteer at a church winter night shelter by the railway station; a drunk man vomits on him | mercy to the needy | 25:35-40 | 25:34 「你们这蒙我父赐福的，可来承受……为你们所预备的国」 | respect both readings of "brothers"; works as evidence; volunteer-safety line; not "unseen servants" (Romans) |
| 26 | adoration | 温弟兄 | 27, baptized eight months; told a drifting friend he would "never be like that"; at a company banquet, when the boss mocked Christians, he laughed along | overconfidence, face | 26:31-33 | 26:32 「但我复活以后，要在你们以先往加利利去」 | the denial is near Mark 14:71 and 1 Peter 00/05: pivot on the prediction and promise; no pressing drink (Titus 01); no apology ending |
| 27 | one step | 倪校长 | 55, middle-school principal; under pressure from influential parents she signed a decision blaming a bullied pupil; the family's appeal is on her desk | responsibility | 27:24 Pilate's water | 27:50 「耶稣又大声喊叫，气就断了」 (Heb 9:14 in the body) | no devotional twist on 27:25; not 27:51 or 27:54; the step is the school's proper review, not an apology; child-protection line |
| 28 | adoration | 麦弟兄 | 36, construction engineer posted to Central Asia for two years, a timid believer; wonders whether "all nations" could mean him | mission, migration | 28:18-20 | 28:18 「天上地下所有的权柄都赐给我了」 | not 28:20 (00) or 28:17 (Jude 01); no triumphalism; respect local law |

Shapes: adoration 8 (00, 04, 08, 11, 17, 20, 26, 28); story 8 (01, 05, 09, 13, 15, 18, 21, 25); one step 7 (03, 07, 12, 16, 19, 23, 27); short prayer 6 (02, 06, 10, 14, 22, 24). Never more than two in a row. Vary prayer openings (「主耶稣，……」 Hebrews 06, 07, 09; 「主啊，……」 Mark 08) and step shapes. Neighbouring pressures all differ; watch 03/06 and 21/23 (church roles) and 26/27 (workplace): keep settings apart.

## 5. Names and scenes used (running list: read before writing; add after)

Matthew assigned (one surname per chapter, none to reappear): 高弟兄 (00 ship), 唐伯伯 (01 族谱), 傅老师 (02 pupil killed), 彭弟兄 (03 camp speaker), 郭师傅 (04 miner), 严阿姨 (05 福气), 廖姊妹 (06 public prayer), 任弟兄 (07 烂尾楼), 雷大爷 (08 leprosy village), 戴姊妹 (09 smoking youths), 莫弟兄 (10 seminary), 常大伯 (11 buffalo), 尹姊妹 (12 OCD), 洪老板 (13 pearls), 岳弟兄 (14 flood), 霍阿姨 (15 daughter), 段弟兄 (16 stall), 毛师傅 (17 fishing ban), 龚姊妹 (18 surgical error), 翁弟兄 (19 stock options), 齐大爷 (20 day labour), 金姊妹 (21 pastor's daughter), 季姊妹 (22 salon), 郝姊妹 (23 spiritual father), 宁阿姨 (24 retired doctor), 易弟兄 (25 shelter), 温弟兄 (26 banquet), 倪校长 (27 principal), 麦弟兄 (28 Central Asia).

All 29 grepped in `plans/books/*/*.md` (老X/小X/X弟兄/姊妹/阿姨/伯伯/大爷/师傅/老师…) on 2026-12-10: unused. Reserve: 葛 欧 陶 柯 卓 俞 鲍 关 乔 庞 (grep first). Left out on purpose: 许 (徐), 邹 (周 in southern speech), 施 (石/史), 谢 (薛), 马 (马太/马可), 于, 白, 钱 (puns); 霍 is near 何/贺 in some accents: the Chinese reviewer may swap it for 葛.

Do not use (earlier books): 罗 侯 邵 康 田 吕 孙 杨 夏 孟 朱 程 叶 丁 梁 沈 潘 万 胡 袁 杜 姚 谭 苏 韩 方 李 范 魏 黄 林 贺 曹 王 宋 钟 褚 顾 郑 吴 何 董 薛 秦 邓 姜 陆 熊 冯 赵 周 蔡 崔 石 史 陈 刘; sound-alikes 蒋 江 卢 徐 汪 武 祝 骆 黎 盛. Given names 素珍, 秀兰, 小雅, 乐乐. Minor characters unnamed.

Scenes taken (avoid): every Luke and Mark scene in WORKFLOW's *Luke* and *Mark* entries; New Year wishes, unfilial at a funeral, investment fraud, hospital vows, job-form religion line, church stove, choir, wedding seating, group chats, pandemic livestream, strange city, dementia care, exams, a son's guilt toward an aged mother (Mark 04, 07), informing on a father (Rev 20), past abortion (Rev 12). Jobs used: 物流园, 区图书馆, 外贸跟单, philosophy lecturer, night guard, cardiology head, bridge engineer, delivery rider, croupier, software tester. Add Matthew's verses, endings and jobs here after each batch.

## 6. Batches (WORKFLOW section 6)

Two Opus drafters, two chapters each; while one batch is in review the next drafts; 3-5 agents at a time. Publish each pair as it clears all three reviews: book-publisher (quote check; build in a temporary `git worktree` of HEAD with unreviewed drafts deleted, copy `plans/books.json` back; tests; log rows; commit), push, PR to `main`, which the user merges.

| Batch | Files | Drafter A | Drafter B |
|---|---|---|---|
| 1 | 00-03 | 00, 01 | 02, 03 |
| 2 | 04-07 | 04, 05 | 06, 07 |
| 3 | 08-11 | 08, 09 | 10, 11 |
| 4 | 12-15 | 12, 13 | 14, 15 |
| 5 | 16-19 | 16, 17 | 18, 19 |
| 6 | 20-23 | 20, 21 | 22, 23 |
| 7 | 24-28 | 24, 25 | 26, 27, 28 |

Per pair: draft → theology → (application ∥ Chinese) → revise → re-review if large → book-publisher → push, PR. The batch-1 Chinese reviewer writes the settled name table into section 0 of `0001_chinese.md`; later drafters follow it. At release: version bump (`index.html` `#app-version`, `APP_SW_VERSION`, `sw.js` `CACHE_NAME`), tests, headless check, WORKFLOW *Matthew* / *After Matthew* entries, delete this folder.

## Status

| Ch | Draft | Theology | Application | Chinese | Published |
|---|---|---|---|---|---|
| 00 | | | | | |
| 01 | | | | | |
| 02 | | | | | |
| 03 | | | | | |
| 04 | | | | | |
| 05 | | | | | |
| 06 | | | | | |
| 07 | | | | | |
| 08 | | | | | |
| 09 | | | | | |
| 10 | | | | | |
| 11 | | | | | |
| 12 | | | | | |
| 13 | | | | | |
| 14 | | | | | |
| 15 | | | | | |
| 16 | | | | | |
| 17 | | | | | |
| 18 | | | | | |
| 19 | | | | | |
| 20 | | | | | |
| 21 | | | | | |
| 22 | | | | | |
| 23 | | | | | |
| 24 | | | | | |
| 25 | | | | | |
| 26 | | | | | |
| 27 | | | | | |
| 28 | | | | | |

## Notes from reviews (read before drafting later chapters)

(empty)

## Coordinator decisions (2026-12-10)
1. Prose spelling: 凯撒 and 凯撒利亚·腓立比 (CUV XML; Acts and Luke prose already use 凯撒). Mark 08 prose was changed from 该撒 to match; WORKFLOW updated.
2. Book frame approved: 00 pivots on 1:23 and ends on 28:20; 28 ends on 28:18.
3. Sensitive scenes approved with care: 02 (a child killed by a drunk driver: lament allowed, no explanation of why God allowed it); 12 (OCD and fear of the unforgivable sin: name OCD as an illness, encourage professional treatment alongside pastoral care, the worry itself shows the sin is not committed); 15 (self-harm: the crisis line wording used in Mark 10 — tell someone today, local mental-health hotline, emergency 120/110 in mainland China; no blame on the mother); 22 (cosmetic procedures: no shaming of the body); 23 (controlling "spiritual father": safeguarding — leaving a controlling group is not rebellion; report abuse); 26 (pivot on 26:31-33 as planned, not the denial).
4. Surnames as proposed; 葛 in reserve.
5. Chrysostom: 屈梭多模 (seven earlier books vs three for 金口约翰). W. D. Davies never bare 戴维斯 (write 戴维斯与艾利森 with full names at first mention, as the Chinese reviewer confirms). Stott / Lloyd-Jones titles: the Chinese reviewer confirms or the text gives the English title only.
6. Batches as proposed.

## Notes from reviews
- (00-01 theology) Brief corrections: the CUV word 应验 occurs in ten verses but 26:54, 56 introduce no quotation; scholars count ten formula quotations (1:22-23; 2:15; 2:17-18; 2:23; 4:14-16; 8:17; 12:17-21; 13:35; 21:4-5; 27:9-10). "Son of David" is used of Jesus about ten times (1:20 is Joseph). Pennington rejects the reverential-avoidance explanation. Carson on Isa 7:14 view (b) is unconfirmed. Davies and Allison and Luz think the author an unknown Jewish Christian; do not say they hold a Matthean source.
- (02-03 theology) Drunk-driving deaths in China are prosecuted by the state: the pressure on families is to sign a 谅解书. Use the 26:28 blood rather than "he bore X's sin" for forgiveness lines.
- (02-03 application) Retire for the rest of Matthew: the character privately reading "this very chapter" at night (00, 01, 03, 06 already); the formula 「也许你也是这样」 (01, 03, 06; Mark 08, 16); a blood-for-sinners sentence at the same point in every meditation — vary how the cross comes in. 27:42 and 28:6 do not carry Matthew endings. 按手 by a senior on a junior reads as rank in Chinese churches.

### Notes from 04-05 application review (2026-12-10)
- No more written-verse objects (wall text, scroll, card) carrying a meditation from batch 3 (08+) on.
- No church-platform pride (speaker, prayer leader, testimony) again until at least 21/23.
- No 「一个……一个……」 paired-people final image again in Matthew.
- No more miners (Mark 07, Matthew 04).

### Notes from 06-07 application review (2026-12-10)
- Cross entries used: 00/03 blood; 01 shame; 02 King on cross / death could not hold him; 04 darkness 27:45 + sealed tomb; 05 poverty, stripped garments 27:35; 06 mockery 27:43 + forsaken 27:46; 07 Ps 42:7 waves, storm-struck rock. From 08 on, avoid Matt 27:39-46 in meditations; prefer the Supper words, the curtain, Gethsemane obedience, an Isaiah 53 image, or none.
- No parent-to-child admission as the step in 08-11 (07 uses it).
- 05 and 06 are both church interiors; keep 09 from being a third (move scene outside the building if possible).
- Written prayer (06) used once; don't repeat in batch 3.
- Ps 42:7 used (07); chapter 14 must not use it or waves as a cross image.

### Notes from 08-09 application review (2026-12-10)
- Retire from 10 on: the reader-sorting paragraph ("some of you exclude / some of you are excluded", 01/08/09); adoration prayers beginning 「主啊，你……」 said by an old man at day's end (04, 08); endings in fading light on an old man's face or hands.
- Wednesday church meetings used (06); vary weekdays.
- Publishing check (coordinator): after every publish, count Matthew entries in the committed plans/books.json yourself (PR #56 shipped unreviewed 04-08 drafts).

### Notes from 10-11 application review
- Four chapters running (07, 08, 10, 11) ended with an unresolved burden + 「可是」 + the closing verse. Vary the final-paragraph shape from 12 on.
- Three of four adoration meditations so far are old men in poor inland/rural places (04, 08, 11). Drafters of 17 (毛师傅) and 20 (齐大爷) must keep setting, voice and closing image clearly distinct.
- Name ancestor incense (上香拜祖先) as the typical Chinese conflict where loyalty to Christ comes first (10:37).

### Notes from 12-13 application review
- Retire 「不配」 as the meditation's heart-word for a while (10, 11, 12 all used it).
- 12 and 13 both closed "not in X but in Y" + verse: vary the final sentence shape as well as the final paragraph.
- 20:28 appeared in 10 and 13 meditations: keep it out of 14-16.

### Notes from 14-15 application review
- Retire the "does not wait until… before" move (worship before the fear has gone; the Lord did not wait…) for the rest of Matthew: it is 「不必先……才能」 in another form.
- From 16 on, end on an act, a scene, or Christ's own words, without a 「她不知道……／可是」 lead-in (14 and 15 used unresolved + verse).
- A medical/clinic appointment was the step in 12, 14, 15: keep it out of the steps in 16-19 unless the chapter is about health.
- Accompaniment (wife, older co-worker) in 14 and 15: vary from 16.
- 08 used 「两千年前」 in its ending: not again.

## Paused (2026-12-12, at the user's request, until after Sunday)
Live on main (PR #63 merged, deployed): Matthew 00-15.
- 16-17: theology review done (1617_theology.md); reviser (16-17 drafter) was about to apply it. Then application + Chinese review.
- 18-19: theology review applied (1819_theology.md incl. Applied (reviser)); application review and Chinese review were started but cut off by the usage limit: rerun both.
- 20-28: not started (batches 6-7 per section 6).
- At completion: release (version bump, WORKFLOW Matthew lessons, delete _matthew_resume/, PR).

## Build change (from main, Dec 2026)
`build_book_plan.py` now also renders `study/` (static bilingual pages) and `sitemap.xml`. After any check build in the main tree, restore with:
`git checkout -- plans/books.json study sitemap.xml && git clean -fdq study`
Publish commits include `plans/books.json`, `study/`, `sitemap.xml` and `REVIEW_LOG.md` (built from a copy without unreviewed drafts).

### Notes from 18-19 application review
- Accompaniment (14, 15, 17, 18): none in 20-23.
- Health-related step or setting (12, 14, 15, 18, 19): keep 20-23 away from hospitals and clinics.
- Retire the "again and again / he will waver again" relapse line as a closing move.
- Retire the disciples' scattering/flight as a sign of grace until chapter 26.
- 16 and 17 end with the character speaking the key verse aloud: avoid in 20-22.
- 10 and 19 share a profile (young male engineer, rural parents, money, journey home): check new characters against both.

### Notes from 16-17 application review
- Retire an outburst (shout, snapping at family, slapping a counter) as the carrier of the sin for 20-28 (used 11, 14, 15, 16, 17).
- Dawn openings (11, 13, 16, 17): use other times of day in 20-23.
- Outsider asking 「你们那个……」 about Jesus: used once (17); not again.
- Gift to a poor elder as the step (13, 16): retired.
- A laugh "like the old days" (13): retired.
- Character speaking the key verse aloud as the last line: 16 only; at most one more in Matthew.

### Notes from 22-23 application review
- Retire the "Jesus said, that day…" lead-in to a final verse for 24-28 (20-23 all used it).
- No more young women in Changsha; no more accounting jobs.
- Mental illness (eating disorders 22, OCD 12, PTSD 14, self-harm 15) has had its chapters: in 24-28 only a passing care line where the brief marks one.
- Crisis-line wording identical everywhere: local hotline, plus 120 (and 110 where harm to others or a child is possible).
- Steps for an illness are disclosure and getting help, never willpower.
- After leaving control, show counsel without control (a trusted believer outside), not "answers to nobody".

### Notes from 20-21 application review
- Retire the narrated-recall close (「那天耶稣说」「在耶稣讲的故事里」「想起那天……的话」「耶稣早就说了」 + verse) for 24-28: end on an act, scene, dialogue or prayer.
- Retire 算账 / 记账 / "I did the sums" as the image of the heart's sin (13, 16, 19, 20).
- A church member's or relative's remark as the trigger: 19, 20, 21; none in 22-25.
- Parent-to-child admission: 07, 15, 21; none in 22-28.
- A short 「主啊，……」 cry as the whole prayer: 14, 15, 21; 22 and 24 use another form.
- Alcohol: 20 (recovery), 21 (bars). In 25 the man's drunkenness is circumstance, not the lesson; 26's banquet does not make drinking the sin; no pressing drink.
- Envy at a latecomer's welcome: 20 only.
- Sunday school as setting: 21 (and 09); not again.
- Vary closing vehicles and settings (train 19, car 21).

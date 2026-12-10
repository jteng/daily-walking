# Mark — Book Brief (planning only; delete this folder before the release commit)

Book: 马可福音 / Mark, book 41, abbr 可, 16 chapters + 00 introduction.
Files: `plans/books/mark/00.md` … `16.md`; `plans/books/mark/book.json` exists.

**Publishing:** the user wants each chapter on the live site as soon as it clears all three reviews. Each drafter's pair (or batch) is published when it clears: book-publisher commit, push, PR to `main`, merge (GitHub Pages deploys from `main`).

## 0. Read before drafting or revising

1. `plans/books/WORKFLOW.md` in full: section 6, Lessons learned, every "Meditation themes already used" list, every "After X" note (especially *Luke*), *Retired frames*.
2. Format and voice: `plans/books/luke/00.md` (Synoptic problem is set out there; Mark 00 points back rather than repeats), two late Luke chapters (e.g. `luke/18.md`, `luke/23.md`) for current length, meditation texture and safeguarding wording.
3. `scripts/build_book_plan.py` header (front matter, `::zh` / `::en`, body syntax).
4. This brief, section 5 (names and scenes used), and the finished meditations of earlier Mark batches.

## 1. Tools and rules for every agent

- `python3 scripts/bible_lookup.py 41:4:38,41` prints CUV | ESV. Look up every verse before quoting it (other books: their number, e.g. 42 Luke, 40 Matthew).
- `python3 scripts/check_cuv_quotes.py plans/books/mark/NN.md` lists 「」 text that is not verbatim CUV. Fix real misquotes; remove quote marks from glosses.
- Build and test to check, then restore: `python3 scripts/build_book_plan.py && python -m pytest tests/ -q`, then `git checkout plans/books.json`. Only the book-publisher commits `books.json`.
- **No commits by drafters or reviewers.** The coordinator commits work in progress; the `book-publisher` does the publish commit.
- Reviewers write full reports to `plans/books/_mark_resume/NN_<theology|application|chinese>.md` (pair reports may be one file, e.g. `0001_theology.md`) and reply with a verdict and counts only. Revisers append an "Applied (reviser)" section.
- **可 is Mark's abbreviation and a very common character.** A bare reference right after 可 (不可、可以、可见、可是、可能) is read as Mark (「可见3:5」 → Mark 3:5, wrong if another book was meant; and inside a Mark chapter it can double the book name). Put another word in between (「可见本章第5节」, 「保罗在3:5说」). Likewise 太 (Matthew: 太多、太久), 路 (Luke: 走路、道路), 约, 但, 来, 加, 得, 多.
- Matthew and Luke parallels in ::zh: 太N:N, 路N:N. A bare same-book reference right after another book's reference inherits that book: put Mark refs first or write 本章N节 / 可N:N. In ::en a bare ref after another Gospel's ref needs "Mark".
- **CUV / ESV versification and text.** The CUV XML prints 9:44, 9:46, 11:26 and 16:9-20; it has no 7:16 or 15:28 (shown as —). The ESV omits 7:16, 9:44, 9:46, 11:26, 15:28 and double-brackets 16:9-20. 9:29: CUV and ESV both "prayer" only (no "and fasting"). 1:2 CUV 「先知以赛亚书上」. 1:41 has a disputed variant (*orgistheis*, Codex Bezae): no meditation rests on 1:41.
- Spellings (CUV): 马可, 加利利, 迦百农, 伯赛大, 格拉森, 推罗、西顿 in prose (WORKFLOW rule; the CUV XML has 泰尔 in 3:8 and 7:24, 31 — keep 泰尔 inside quotations), 叙利腓尼基族, 低加坡里 (CUV spelling; never 低加波利), 该撒利亚腓立比, 耶利哥, 巴底买, 伯法其, 伯大尼, 客西马尼, 各各他, 亚利马太的约瑟, 抹大拉的马利亚, 撒罗米, 希罗底, 亚比亚他, 彼拉多, 巴拉巴, 古利奈人西门（亚力山大和鲁孚的父亲）. 撒玛利亚 in prose.
- Target ~35 KB per file; aim at 33 KB in the draft (Luke drafts ran 35-37 KB).

## 2. Shared framework (00 sets it out; chapters point back)

**Author.** Anonymous in the text; early tradition: Mark, Peter's interpreter. Papias (c. 100-130, via Eusebius, *HE* 3.39.15): the elder said Mark, Peter's ἑρμηνευτής, wrote accurately what he remembered, "not in order". Irenaeus *AH* 3.1.1; Clement of Alexandria (Eusebius *HE* 6.14.6-7) places the writing in Rome. Most identify him with John Mark (Acts 12:12, 25; 13:13; 15:37-39; Col 4:10; Philem 24; 2 Tim 4:11; 1 Pet 5:13 「我儿子马可」, "Babylon" = Rome for many). 14:51-52 as Mark's own "signature": a guess, labelled as one. Bauckham (《耶稣与目击者》) on Peter as the main eyewitness (the *inclusio* 1:16 / 16:7): "many take". Do not use the Mark deserter-restored story as a meditation (1 Peter 05 has it).

**Date.** (a) c. 65-70, after Peter's death or during Nero's persecution, before or around 70 (Irenaeus's "after the departure"; Hengel, France, Lane, Edwards; most); (b) late 50s / early 60s, if Luke used Mark and Luke-Acts is c. 62 (Robinson; some take Clement's "while Peter was preaching"). Mark 13 can be genuine prediction. Same options as Luke 00 and Acts 00; keep them consistent.

**Place and readers.** Rome (Latinisms: 12:42 κοδράντης, 15:16 πραιτώριον, 15:39 κεντυρίων; explains Jewish customs 7:3-4; translates Aramaic 5:41; 7:34; 15:34): most. Syria near Palestine (Joel Marcus, Gerd Theissen) or Galilee (Willi Marxsen, Werner Kelber): minorities. Readers facing suffering (8:34-38; 13:9-13).

**Synoptic problem.** Point back to Luke 00 (导读) in one or two sentences: Mark is first on the two-source and Farrer-Goulder views and third on the Griesbach view. No re-argument.

**Shape.** 1:1-13 prologue; 1:14-8:21 Galilee, "who is this?" (4:41); 8:22-10:52 "on the way" (ἐν τῇ ὁδῷ), framed by two blind men healed (8:22-26; 10:46-52), three passion predictions (8:31; 9:31; 10:33-34), each followed by misunderstanding and teaching; 11-16 Jerusalem. "Son of God" frame: 1:1 (variant), 1:11, 9:7, 15:39; heavens "torn" 1:10 and curtain "torn" 15:38 (σχίζω). Kähler's line: "passion narratives with extended introductions" (hedge "as Martin Kähler put it").

**Key themes** (00 lists with one or two refs; chapters pick up the relevant one): immediacy (εὐθύς, about 40 times); the kingdom come near and hidden (1:15; 4:11, 26-32); authority (1:22, 27; 2:10); the Son of Man who must suffer (8:31; 10:45; 14:21, 62); discipleship failure and grace (4:40; 8:17-21; 14:50; 16:7); fear and faith (4:40-41; 5:36; 16:8); the messianic secret (1:34, 44; 8:30; 9:9); Gentiles (5:1-20; 7:24-37; 13:10; 15:39); Markan sandwiches (3:20-35; 5:21-43; 6:7-30; 11:12-25; 14:1-11; 14:53-72).

**Messianic secret.** Wrede (1901): a later theological device vs most evangelicals and many others: historical reasons (avoiding a political messiah, 1:45; 6:45 with John 6:15; the Messiahship rightly understood only at the cross and resurrection, 9:9). State both; Wrede's view on its own terms.

**::zh name forms.** The full table settled by the Chinese reviewer is in `0001_chinese.md` section 0: follow it. Also: 亚历山大的革利免 (Clement of Alexandria; never 克莱门); 威廉·弗雷德 and 马丁·凯勒 always with full names; 詹姆斯·爱德华兹 always full. Book-wide terms (written without quote marks in prose, so the quote check does not flag them): Markan sandwich = 夹心结构 (never 三明治); messianic secret = 弥赛亚秘密 (no 的); 2:10 / Luke 5:24 already ends two meditations (Luke 05, Mark 02): no third; Ehrman's *Misquoting Jesus*: no Chinese book title (Chinese title unconfirmed), write 「他的一本畅销书（*Misquoting Jesus*，2005）」. Keep everything in the Luke name table in WORKFLOW's *Luke* entry (博克, 马歇尔, 费茨迈尔, 包衡, 法兰士, 麦慈格, 巴特·埃尔曼, 雷蒙德·布朗, 汤姆·赖特, 卡森, 犹太史家约瑟夫…). New for Mark (full name at each chapter's first mention; the Chinese reviewer confirms forms): 帕皮亚 (Papias), 威廉·莱恩 (William Lane), 詹姆斯·爱德华兹 (James Edwards), 罗伯特·格利克 (Robert Guelich), 克雷格·埃文斯 (Craig Evans), 罗伯特·冈德里 (Robert Gundry), 马丁·亨格尔 (Martin Hengel), 乔尔·马库斯 (Joel Marcus), 格尔德·泰森 (Gerd Theissen), 威廉·弗雷德 (William Wrede; reviewer may prefer 威廉·威雷德), 马丁·凯勒 (Martin Kähler), 罗伯特·斯坦 (Stein), 莫娜·胡克 (Morna Hooker), 文森特·泰勒 (Vincent Taylor). The theology reviewer verifies every attribution; no invented quotations.

## 3. Debated points by chapter (options, named representatives, symmetric labels)

- **00:** authorship, date, place, Synoptic pointer, shape, messianic secret (above); the ending debate named in one paragraph and treated in 16.
- **01:** 1:1 "Son of God" (absent from ℵ* and a few; present in most: B, D, L, W; NA28 brackets it): most read it. 1:2-3 composite quote (Exod 23:20 / Mal 3:1 + Isa 40:3) under Isaiah's name; Byzantine "in the prophets" (KJV). 1:10 heavens torn. 1:15 "at hand" (ἤγγικεν). 1:41 variant: name it in the 深读 only (Metzger; most keep "pity"). Demons silenced (1:25, 34).
- **02:** 2:10 Son of Man (Dan 7:13-14) and authority to forgive; 2:26 "in the time of Abiathar": (a) ἐπί = "in the passage about Abiathar" (cf. 12:26 ἐπὶ τοῦ βάτου; some), (b) Abiathar present, later the better-known priest (some harmonizers), (c) a slip by Mark or the tradition (many critical scholars; Ehrman tells how this verse shook his view of inerrancy). State them and why the verse does not touch Jesus' argument; do not press a verdict. 2:27-28 Sabbath.
- **03:** 3:20-35 sandwich; 3:21 οἱ παρ' αὐτοῦ "his family" (most) vs "his friends"; 3:28-30 unforgivable sin (point back to Luke 12; pastoral line for the anxious: the worry itself shows it is not committed); Jesus' brothers 3:31-35 (three views: follow James 00).
- **04:** 4:11-12 Isa 6:9-10 ἵνα / μήποτε (purpose vs result; point back to Luke 08); sower; seed growing secretly (4:26-29, only in Mark); 4:35-41 Ps 107:23-30, Ps 89:9 and Jonah 1: who stills the sea is the LORD. Do not allegorize the cushion.
- **05:** Gerasenes / Gadarenes (point back to Luke 08); "Legion" (Roman-occupation symbolism as a possible echo, hedged); the pigs (objections answered briefly); 5:21-43 sandwich; impurity (Lev 15:25; corpse impurity) — Mark does not stress it: say "many see"; σῴζω "made well / saved"; Talitha cumi.
- **06:** 6:3 "son of Mary" (unusual; some see a slur, hedge); brothers (James 00); 6:5 "could do no mighty work" (not a lack of power); Herod "king" (tetrarch, popular title); Josephus *Ant.* 18.5.2 (Machaerus); Herodias' first husband "Philip" vs Josephus's Herod (options); feeding: Num 27:17, Ezek 34, Ps 23 (green grass 6:39), Eucharistic echoes "many take"; 6:48 "meant to pass by them" (Exod 33:19-22; 34:6; Job 9:8, 11) and ἐγώ εἰμι (6:50).
- **07:** washing (7:3-4) and Corban (7:11); 7:19b "Thus he declared all foods clean" (Mark's comment; CUV 「这是说，各样的食物都是洁净的」; KJV "purging all meats"); Acts 10, Rom 14:14; Syrophoenician: "children first" (Rom 1:16), κυνάριον (do not overdo "puppies"); Ephphatha, Isa 35:5-6; 7:16 parity note.
- **08:** second feeding (separate event, Gentile setting, most conservatives vs doublet); 8:22-26 two-stage healing as acted parable of the disciples' half-sight (many); 8:27-33 Peter's confession and rebuke (Matthew's "rock" debate stays out); 8:31 δεῖ; 8:34-38 cross and shame. Peter's "far be it" is 1 Peter 00's meditation: not the meditation here.
- **09:** 9:1 (point back to Luke 09's options; Mark places it right before the transfiguration); transfiguration; Elijah and John (9:11-13; Mal 4:5); 9:29 "prayer" (and fasting is a later addition); 9:44, 46 CUV/ESV parity; Gehenna and "unquenchable fire" (Isa 66:24) — conscious punishment (most) vs conditionalism (「有条件不朽论（又称灭绝论）」, point back to Revelation 14); 9:42 and safeguarding (children).
- **10:** divorce 10:2-12 (no Matthean exception; WCF 24.5-6 in short form; abuse and desertion lines; pastoral care for the divorced, see 1 Cor 07); 10:18 "Why do you call me good?" (not a denial of deity); 10:25 (point back to Luke 18, no needle gate); 10:45 λύτρον ἀντὶ πολλῶν: substitution plainly (Isa 53:10-12), "many" (point back to 1 John 2 labels); Jericho "leaving" vs Luke's "drew near" (two Jerichos, or harmonizations, hedged).
- **11:** entry (Zech 9:9; Ps 118); fig tree sandwich 11:12-25 ("not the season for figs": acted parable of judgment on the temple, most; early figs claims hedged); 11:17 Isa 56:7 + Jer 7:11, court of the Gentiles; 11:23 "this mountain" (temple mount, some, hedged) and prayer not as a blank cheque (prosperity-gospel warning); 11:26 parity.
- **12:** tenants (Isa 5:1-7; Ps 118:22-23), "beloved son" (1:11; 9:7); Caesar and Sadducees (point back to Luke 20); Shema (Deut 6:4-5) and Lev 19:18; 12:35-37 Ps 110:1; widow (praise vs lament readings: point back to Luke 21).
- **13:** Olivet schools: point back to Luke 21 (three readings) in a sentence. Mark-specific: 13:14 "abomination of desolation" (Dan 9:27; 11:31; 12:11; "let the reader understand"): Zealot desecration of 67-68 / Titus 70 (Josephus), Caligula 40, a future figure (2 Thess 2:3-4): symmetric. 13:30 "this generation". 13:32 "nor the Son": the incarnate Son's human knowledge, without dividing the person or denying his deity (Chalcedon; Athanasius and Calvin as representatives, attributions verified). 13:10 gospel to all nations first. Three end-times meditations exist; do not rebuild them.
- **14:** Bethany anointing (same event as Matt 26 / John 12; different from Luke 7); Passover chronology (Synoptics vs John: John's "Passover" as the whole feast (Carson), calendar theories (Jaubert), or one account adjusted: options); institution and views of the Supper (Roman Catholic transubstantiation, Lutheran sacramental union, Reformed spiritual presence, memorial): symmetric labels, not the debate itself; 14:36 Abba; 14:51-52 young man (Mark himself? Amos 2:16?) options; 14:62 ἐγώ εἰμι, Dan 7:13 + Ps 110:1; cock crows twice (only Mark).
- **15:** 15:25 "third hour" vs John 19:14 "sixth hour" (options); 15:28 parity; 15:34 Ps 22:1: real dereliction of the sin-bearer (Calvin *Inst.* 2.16.10-12) and Ps 22 read whole: hold both; guard the Trinity (the Father never ceased to love the Son, the Godhead not divided); 15:38 curtain (inner or outer, options; from top to bottom); 15:39 anarthrous "a son of God" vs "the Son of God" (Colwell): Mark's frame favors the full sense; descent clause: point back to Luke 23.
- **16:** 16:8 ending: (a) Mark ended at 16:8 deliberately (many moderns: Lane? Hooker; check), (b) the original ending was lost (Metzger, N. T. Wright, Gundry; check), (c) 16:9-20 original (Byzantine-priority defenders: William Farmer, Maurice Robinson, Nicholas Lunn). Evidence: ℵ and B end at 16:8; Eusebius and Jerome note its absence; the shorter ending; the Freer logion (W); Irenaeus *AH* 3.10.5 (or 3.10.6; check) quotes 16:19. CUV prints 16:9-20; ESV double-brackets it. Pastoral: nothing taught from 16:9-20 alone (16:17-18 snake-handling and poison as a warning), and the passage gathers what other Gospels and Acts teach. 16:7 "and Peter": mention in the 深读 only.

## 4. Meditation assignments

Rules: open in the assigned scene; gospel ground before any step; speak to the reader who has failed; a safeguarding or care line where marked; end on Christ, never on a task. Avoid every retired frame in WORKFLOW (accusing voice, phone, 吃亏, sleeplessness openings, protector-deity, "outside looking in", "filled" / "satisfied" endings, exams, doxology endings, "came near", hands-of-Christ endings, door, morning star, keys, "the Lord is faithful" / "he will surely do it" / "that is enough", "stopped for me" (Luke 10), "the bread still broken for me" (Luke 22), "among sinners" endings).

Already used and not to be pivots or endings (a passing mention in the body is fine): Mark 1:15, 1:19, 2:5, 3:21, 6:3, 6:31, 6:34 (Matt 9:36), 8:36, 9:24, 9:34, 9:38, 10:16, 10:29-30, 10:37, 10:45, 14:26, 14:36, 14:50, 14:71, 15:15, 15:31, 15:34 (Matt 27:46); and every Luke pivot or ending with a Mark parallel: Levi's feast (2:14-17), the Gerasene going home (5:18-20), the boy with the spirit (9:14-29), the strong man bound (3:27), temple stones and "my words will not pass away" (13:1-2, 31), the resurrection-marriage question (12:18-27), Simon of Cyrene (15:21), the temptation's hunger, Jesus baptized among sinners (1:9), the Gethsemane cup, Peter's denials, Matt 28:10 "go and tell my brothers", John 21. Luke 23 ended on the centurion's "righteous man": Mark 00 ends on 15:39 (book frame); no later Mark chapter ends there.

| Ch | Shape | Name | Scene (Chinese church / family life) | Theme | Pivot | Ending (Christ) |
|---|---|---|---|---|---|---|
| 00 | adoration | 孙奶奶 | Rural grandmother, 68, learning characters in the church literacy class; picks Mark "because it is the shortest" and reads one verse a night with her finger | the gospel is news about a person, not knowledge for the learned (Acts 4:13 in the body) | 1:1 「神的儿子，耶稣基督福音的起头」 | 15:39 the Gentile soldier's 「这人真是神的儿子！」: the book's first line confessed at the cross |
| 01 | one step | 杨弟兄 | Bivocational preacher of a fast-growing county-town house church; every evening booked, phone never silent (do not use the phone as an image), praying has shrunk to grace at meals | driven by demand vs the Father's purpose | 1:35-38 prayer before dawn; 「众人都找你」 | 1:38 「我是为这事出来的」: the Son who came out for us |
| 02 | story | 胡弟兄 + four brothers | After a stroke he lives on the sixth floor with no lift; four men from the fellowship carry his wheelchair down to the small group every week; he is ashamed to be carried | carried by others' faith; the reader who carries and the one who cannot come | 2:3-5a 「耶稣见他们的信心」 | 2:10 「人子在地上有赦罪的权柄」: his deepest need met first |
| 03 | one step | 朱姊妹 | Coordinates Sunday school and the kitchen rota, at church every day the doors open; has not sat still with the Lord in months | doing for Jesus without being with him | 3:14 「要他们常和自己同在，也要差他们去传道」 | 3:34 he looked around at those who sat around him: 「看哪，我的母亲，我的弟兄」 |
| 04 | story | 夏弟兄 | Typhoon night in a coastal village; water comes into the ground floor, his elderly mother upstairs; afterwards the house and the boat are lost; no promise of protection | "do you not care?" when the Lord seems asleep | 4:38 「夫子！我们丧命，你不顾吗？」 | 4:41 「这到底是谁，连风和海也听从他了」 |
| 05 | short prayer | 杜姊妹 | Twelve years of chronic illness; spent savings on hospitals, 偏方 and a healing "master"; keeps it hidden; medical-care line; no promise of cure | coming to Jesus as one more failed remedy vs being met face to face | 5:26-28, 33 | 5:34 「女儿，……平平安安地回去吧」 |
| 06 | adoration | 韩姊妹 | Runs an after-school room for left-behind children (留守儿童) in a county town on a tiny budget; one volunteer, forty children | "you give them something to eat" and five loaves | 6:37-38 「你们给他们吃吧」「去看看」 | 6:39 the green grass (Ps 23:1-2): the Shepherd who makes them sit down |
| 07 | story | 吕伯伯 | Old man going deaf; cannot follow sermons or table talk, nods and withdraws; family impatient | Jesus takes aside, touches, sighs | 7:33-34 aside from the crowd, 「望天叹息」 | 7:37 「他所做的事都好」 (Isa 35:5-6): new creation |
| 08 | short prayer | 潘弟兄 | Came to faith at a healing meeting expecting a Jesus who removes trouble; a back injury ended his truck-driving work; feels Jesus failed (avoid money as the main pressure) | half-sight: a Christ without the cross | 8:24-25 「好像树木……随后又按手」 | 8:31 「人子必须受许多的苦……三天后复活」 |
| 09 | one step | 孟姊妹 | Serves alone in the toddlers' room that nobody wants; adults' ministry is the "real" work; child-protection line (9:42) | greatness as receiving the least valued | 9:35-36 he took a child in his arms | 9:37 「凡为我名接待一个像这小孩子的，就是接待我」 |
| 10 | short prayer | 袁姊妹 | Postpartum depression; relatives say 「别矫情」; in prayer she says only "Lord, bless everyone"; medical-care and crisis line | asking plainly when told to be quiet | 10:47-51 「要我为你做什么？」 | 10:52 「就在路上跟随耶稣」: the road to Jerusalem and the cross |
| 11 | one step | 梁执事 | Chairs the deacons; three-hour meetings on the building fund and rota, two minutes of prayer; a migrant-worker family left unnoticed | the house of prayer for all nations | 11:15-17 | 11:17 with Isa 56:7 「使他们在祷告我的殿中喜乐」: God's welcome through the Son (not the intercession ending) |
| 12 | story | 沈老师 | University lecturer, ten years at Sunday services, agrees with every sermon, never confessed Christ | near but not in | 12:32-34 「你离神的国不远了」 | 12:6 「末后又打发他去」: the beloved Son sent last |
| 13 | adoration | 万师傅 | Night guard at a residential compound; the four watches (13:35: evening, midnight, cockcrow, morning) | ordinary watchfulness; the four watches are the hours of the passion night (14:17; 14:72; 15:1) when the disciples slept | 13:33-37 | the Lord who kept watch through that night for sleeping disciples (no Gethsemane cup) |
| 14 | story | 魏姊妹 | Retired teacher in her 60s spends a month's pension on lilies for the Good Friday service; the committee says "could have given it to the poor" | love that looks like waste | 14:4-8 「她在我身上做的是一件美事……是尽她所能的」 | 14:8 anointed "beforehand for burial": he accepted it because he was going to die for her |
| 15 | one step | 丁弟兄 | Hospital department head, a believer for twelve years whom no colleague knows is a Christian (not the job-form line of Revelation 13) | the secret disciple who took courage | 15:42-43 「他放胆进去见彼拉多」 | 15:38 the curtain torn 「从上到下」: from God's side |
| 16 | adoration | 贺阿姨 | Climbs the hill at 清明 with her son to her husband's grave, worrying about everything ahead | stones I cannot move | 16:3-4 「谁给我们把石头……滚开呢？」「那石头原来很大」 | 16:6 「他已经复活了，不在这里」 |

Shape count: adoration 4 (00, 06, 13, 16), story 5 (02, 04, 07, 12, 14), one step 5 (01, 03, 09, 11, 15), short prayer 3 (05, 08, 10). Vary prayer openings (「主耶稣，……」 used in Hebrews 06, 07, 09). Watch: 04 and 06 both lake scenes in the text, keep their scenes apart (storm vs a classroom). 01, 03 and 11 are all church workers: vary the shape of their steps.

## 5. Names and scenes used (running list: read before writing; add after)

Mark assigned (one surname per chapter, none to reappear): 孙奶奶 (00 literacy class), 杨弟兄 (01 busy preacher), 胡弟兄 (02 carried after a stroke), 朱姊妹 (03 always serving), 夏弟兄 (04 typhoon), 杜姊妹 (05 chronic illness), 韩姊妹 (06 left-behind children), 吕伯伯 (07 going deaf), 潘弟兄 (08 back injury, healing-meeting faith), 孟姊妹 (09 toddlers' room), 袁姊妹 (10 postpartum depression), 梁执事 (11 deacons' meeting), 沈老师 (12 near the kingdom), 万师傅 (13 night guard), 魏姊妹 (14 lilies), 丁弟兄 (15 secret disciple), 贺阿姨 (16 清明).

Already used in other books (do not reuse as a meditation surname): 顾 姜 邓 曹 谭 蔡 姚 陆 秦 钟 褚 叶 苏 熊 范 崔 程 侯 董 薛 康 田 石 邵 罗 (Luke); 冯 宋 李 郑 林 吴 何 赵 黄 方 周 王 (Revelation and others); avoid 陈 and 刘; avoid sound-alikes 蒋/江 (姜), 卢 (陆). Given names 素珍, 秀兰, 小雅, 乐乐. Minor characters stay unnamed. Grep `plans/books/*/*.md` before adding any name.

Scenes taken elsewhere (avoid): every Luke scene in WORKFLOW's *Luke* entry (barrenness, Christmas delivery rider, unpaid wages, layoff at 35, casino, mother-in-law, church-hopping, rehab homecoming, schizophrenic son, fallen old man, amulet, inheritance flat, unbelieving grandfather's funeral, autism, lost ring, skeptical father, cancer thanksgiving, released prisoner, rebuked study leader, remarried widower, demolished church, business betrayal, father's debts, collapsed business); New Year wishes, unfilial at a funeral, investment fraud, hospital vows, job-form religion line, church stove, choir, wedding seating, group chats, pandemic livestream, a strange city, caring for parents with dementia, exams.

## 6. Batches (WORKFLOW section 6)

Two Opus drafters per batch. While a batch is in review, draft the next; keep 3-5 agents running. Publish each pair as soon as it clears all three reviews (user request), then PR and merge to `main`.

| Batch | Files | Drafter A | Drafter B |
|---|---|---|---|
| 1 | 00-03 | 00, 01 | 02, 03 |
| 2 | 04-07 | 04, 05 | 06, 07 |
| 3 | 08-11 | 08, 09 | 10, 11 |
| 4 | 12-16 | 12, 13 | 14, 15, 16 |

Per pair: draft → theology → (application ∥ Chinese) → revise → re-review if large → book-publisher (quote check, build in a temporary worktree of HEAD without unreviewed drafts, tests, log rows, commit) → push, PR, merge. After each batch, add to section 5 any new names, verses and endings actually used, and keep "After Mark" notes in RESUME.md for WORKFLOW at release.

## Notes from reviews (read before drafting later chapters)
- Mark 14:27 ("strike the shepherd", 06) and 14:65 (spat on, 07) are now meditation verses: not pivots or endings in 14.
- The sentence shape "he bore [this person's] sins on the cross" closes 01, 02, 04 and 06: vary how the cross is brought in (a scene from the passion, a verse, a question), and name Christ, not 「有人」.
- Endings on "for me / and me" are in 00, 01: vary. "He will finish what he has begun" is too close to the retired "he will surely do it".
- Confessing to the pastor as the step is in 04 and 05: vary.
- John 10:11 is John 10's pivot: not used.
- Write 七十士译本 (not 希腊文旧约) and 英文钦定本 (not 英王钦定本). 7:16: the repo's CUV XML lacks it, but many printed 和合本 editions carry 7:16 (「有耳可听的，就应当听！」): say so in a hedged way («不少和合本印本有这一节»), with ℵ and B lacking it.
- A son's guilt toward an aged mother is in 04 and 07: not again. 04-07 all end their story with a church leader (pastor, deacons): vary in 08-16.
- 本书N:N is read as Joshua (书): write 本书第N章N节 or a bare （N:N）.
- From the 08-09 application review: 14:24 (08) and 15:11, 13 (Barabbas, 09) are now meditation verses. Phrase shapes now overused: listing the character's sins before the blood (02, 08, 11); 「第三天他复活了」 tag (04, 08, 10); 「不必先……才能回到他面前」 (01, 06, 09, 11); the spitting image (07); phoning to apologize and asking someone to sit / be with me (03, 09). Jobs used: 物流园 (08), 物流公司会计 (10).

### From 12-16 application reviews
- In-person apology to the wronged person now closes 03, 06, 09, 13, 15 (14 rewritten so the other person comes to her): retire this beat for later books.
- 12 and 15 were too alike (respected man ~50 fearing colleagues; young person's direct question): 12 now turns in his notebook (judging idol), 15 on standing and authority (尊贵的议士), age 52; 12 is philosophy (14 literature).
- 13 ending 「为的是那些睡着的人」 echoes the "for me" endings; 16 must not end with a figure outdoors whispering 「主啊」 (13's shape).
- New meditation verses: Exod 12:42, Ps 121:4 (13); Heb 10:19 (15, if applied); 1 Cor 15:20, 15:3 (16).

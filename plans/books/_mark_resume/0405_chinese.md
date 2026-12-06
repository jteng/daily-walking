# Mark 04-05: Chinese review (chinese-reviewer)

Scope: the `::zh` body of `plans/books/mark/04.md` and `plans/books/mark/05.md`. I did not touch text inside Scripture quotation marks. Almost every item is a same-length replacement or a cut. Only 05-S5 and 04-C9 add a few characters. Each item has a one-line English summary. Where the meaning changes, the item also gives the English edit.

## 0. Consistency checks (all pass)

- Names follow `0001_chinese.md` section 0 and the brief: 约阿希姆·耶利米亚斯 (full name at first mention, same as the other twelve uses in the repo), 七十士译本, 格拉森, 低加坡里 (prose and quotation), 睚鲁, 撒但. 推罗 and 英文钦定本 do not occur in these chapters.
- 夹心结构 (05 本章脉络) and 弥赛亚秘密 (05 深读 5:13-20 point 4) are written without quotation marks. Both match 00 and 03.
- 他尔根 / 亚兰文意译本 matches 2 Timothy 03 and Ephesians 04.
- **《密西拿·婚书篇》 for Ketubbot: confirmed.** Ketubbot means the marriage contracts. 婚书 is the natural Chinese word for that document, and it stays distinct from 《密西拿·离婚书篇》 (Gittin, Luke 16) and 《密西拿·疑妻篇》 (Sotah). The citation 「4.4」 matches the repo's chapter.mishnah format (先贤篇5.21, 公会篇10.1). Keep it.
- References: I ran `scripts/verse_refs.add_book_to_refs` over both bodies. One bare reference gets the wrong book (04-M1). Every other bare reference resolves correctly.

---

## plans/books/mark/04.md

### must-fix

**04-M1. A bare 1:16 becomes Mark 1:16 at build** (深读 4:35-41, point 5)
- Original: 「「大大地惧怕」的原文说法，和七十士译本约拿书1:10水手的「大大惧怕」一字不差，和1:16也几乎一样；在约拿书里，那是对耶和华的敬畏（拿1:16）。」
- The bare 「1:16」 is not inside a parenthesised list, so the build prefixes 可 and the tooltip shows Mark 1:16. The sentence also cites 拿1:16 twice.
- Replacement: 「「大大地惧怕」的原文说法，和七十士译本约拿书1:10水手的「大大惧怕」一字不差，和拿1:16也几乎一样；在约拿书里，那是对耶和华的敬畏。」
- EN: the English has the same bug: "...in Jonah 1:10, and nearly so in 1:16; in Jonah..." becomes Mark 1:16 at build. Replace with "...in Jonah 1:10, and nearly so in Jonah 1:16; in Jonah..." and drop any trailing duplicate "(Jonah 1:16)".

### should-fix

**04-S1. A long 的-chain in the last paragraph** (默想, last paragraph)
- Original: 「也是那位在十字架上，为了夏弟兄，没有叫临到自己身上的风浪停下来的神的儿子。」
- Problem: the modifier runs about 25 characters before its noun. This is the most translated-sounding sentence in the chapter, and it sits at the climax.
- Replacement: 「也是那位神的儿子：在十字架上，他为了夏弟兄，没有叫临到自己身上的风浪停下来。」
- EN: none (same meaning). Fixes an English-order modifier at the climax.

**04-S2. 「是他要渡海」 reads like English cleft order** (深读 4:35-41, point 1)
- Original: 「是他要渡海，海那边是外邦人的地方（5:1）。」
- Replacement: 「要渡海的是耶稣自己；海那边是外邦人的地方（5:1）。」
- EN: none. Turns an English-style cleft into natural Chinese.

**04-S3. 「供大」 is not standard Chinese** (默想, paragraph 1)
- Original: 「靠它把两个孩子供大。」
- Replacement: 「靠它把两个孩子拉扯大。」
- EN: none. Replaces a non-standard phrase with an idiomatic one.

### consider

**04-C1.** 深读 4:3-9, point 1: 「马可的比喻收在一个丰收上」 → 「马可的比喻以丰收作结」. (EN: none. "收在……上" is an awkward pairing.)

**04-C2.** 本章脉络, paragraph 2: 「讲完了，他上船渡海」 → 「讲完了，耶稣上船渡海」. The last subject in that sentence is 「比喻」, so 他 has no clear antecedent. (EN: none.)

**04-C3.** 本章脉络, paragraph 3: 「本章要讨论的有：4:11-12引用以赛亚书6:9-10的意思；」 → 「本章要讨论的有：4:11-12引用以赛亚书6:9-10是什么意思；」. As written, the phrase can be misread as "the meaning that Isaiah is quoted for". (EN: none.)

**04-C4.** 深读 4:10-12, point 1: 「里面和外面，不在血缘或宗教身分，而在人是不是来到耶稣身边。」 → 「里面和外面的分别，不在血缘或宗教身分，而在人是不是来到耶稣身边。」 The original has no subject. (EN: none.)

**04-C5.** 深读 4:10-12, point 3, split the long subject: 「「叫」（*hina*）是表示目的、结果，还是应验以赛亚的话，路加福音第八章已经介绍过三种理解，这里不再重复。」 → 「4:12开头的「叫」（*hina*）表示目的、结果，还是表示应验以赛亚的话？路加福音第八章已经介绍过这三种理解，这里不再重复。」 In the same point, 「这意译本成书较晚，却保存了……」 → 「这译本虽然成书较晚，却保存了……」. (EN: none.)

**04-C6.** 深读 4:35-41, point 1: 「枕头不必寓意化；它是目击者记得的细节。」 → 「枕头不必解出什么寓意；那是目击者记得的。」 寓意化 is academic jargon, and the original repeats 细节 from the sentence before. (EN: none.)

**04-C7.** 深读 4:35-41, point 5: 「「还没有」：他们已经看见了这么多。」 → 「「还没有」：看见了这么多，他们还没有信心。」 The original fragment leaves the reader to finish the thought. (EN: none.)

**04-C8.** 默想, paragraph 9: 「都需要先看见船上的那一位。」 → 「无论是哪一种，都要先看见船上的那一位。」 This gives the sentence a subject. In paragraph 10, 「然后和他一起认罪」 → 「然后陪他一起向主认罪」. As written, it can sound as though the pastor is confessing his own sin. (EN: none. The English already has "before the Lord".)

**04-C9. Spiritual focus** (要点 after 深读 4:3-20). The 要点 speaks only to the sower's discouragement. The parable also tests each hearer (4:9, 23, 24), and many Chinese churches lean on revival-meeting emotion. Point 4 already says 「不是一时的感动」, so one short clause carries it into the 要点.
- Original: 「许多人不接受，并不表示神的国没有来。」
- Replacement: 「许多人不接受，并不表示神的国没有来；听道的人却要问：道在我心里有没有扎根结实？」
- EN: add after "...does not mean the kingdom has not come": "; but every hearer must ask whether the word has taken root in him."

### Keep

- 「神国的开头就是这样小：一个木匠，十二个普通人，一个将要被钉十字架的弥赛亚。」
- 「打了一辈子鱼的人也怕了，耶稣却在睡觉。」 and 「他对风和海说话，好像对一个被制伏的仇敌说话。」
- 「在船尾睡着的，是会累的人；向海说「静了吧」的，做的是耶和华的事。这是同一位。」: short, clear and Christological.
- The meditation's water rising step by step (第三级，第五级，第七级), the mother's hymn pausing and then going on, and the neighbour's boat left undamaged. The details feel true to life and are not sentimental.
- 「政府发了撤离通知，听从撤离不是小信；留下来硬撑，也不是信心大。」 This speaks well to the 硬撑 habit and to a misreading of faith common in Chinese churches.
- 「一位为我们沉到审判底下、第三天又从死里复活的主，不是一位不顾我们的主。」

**04.md verdict: 修改后可用** (1 must-fix, 3 should-fix, 9 consider)

---

## plans/books/mark/05.md

### should-fix

**05-S1. 「比附」 can be misread** (深读 5:1-12, point 1)
- Original: 「没有人比附在他身上的势力更强。」
- Problem: 「比附」 reads as one word ("to draw a forced analogy"), so the reader stumbles.
- Replacement: 「附在他身上的势力，比谁都强。」
- EN: none. Removes an accidental compound 比附.

**05-S2. Redundant 「确实……真的」** (深读 5:13-20, point 1)
- Original: 「第二，人人都确实知道鬼真的离开了。」
- Replacement: 「第二，这样一来，人人都看见鬼真的离开了。」
- EN: none. Cuts a translated "indeed ... really" doubling.

**05-S3. The Luke 7:50 parenthesis breaks the ending and is not exact** (默想, last paragraph)
- Original: 「可是她跪在床边问的那句话，他已经回答了（路加福音7:50，主对一个蒙赦免的女人也说了这句话），和那天在人群里说的一样：「女儿，你的信救了你，平平安安地回去吧！」」
- Problem: (1) The parenthesis interrupts the chapter's last sentence just before the climax. (2) Luke 7:50 has no 「女儿」 and its wording differs (「你的信救了你；平平安安回去吧！」), so 「也说了这句话」 is not exact. (3) The English ending makes the real point, "the word that means 'saved' as well as 'made well'", and the Chinese ending lacks it. The two languages are out of step.
- Replacement: 「可是她跪在床边问的那句话，他已经回答了，和那天在人群里一样；那里的「救」，不只是病好了，也是整个人蒙拯救：「女儿，你的信救了你，平平安安地回去吧！」」
- EN: drop the parenthesis "(the same words assure a forgiven woman in Luke 7:50, "Your faith has saved you; go in peace")" and keep "with the word that means 'saved' as well as 'made well'". The two languages then match. (Meaning: the Luke 7:50 cross-reference is removed in both.)

**05-S4. 衣服 / 衣裳: say it is the Greek word that matches** (默想, last paragraph)
- Original: 「兵丁「拈阄分他的衣服」（15:24）：马可在这里用的，正是那女人摸过的「衣裳」那个词。」
- Problem: in Chinese the reader sees 衣服 in 15:24 and 衣裳 in 5:27, so 「正是……那个词」 looks wrong unless the sentence says it means the original language.
- Replacement: 「兵丁「拈阄分他的衣服」（15:24）：这里的「衣服」，原文和那女人摸过的「衣裳」是同一个词。」
- EN: none. Clarifies that the match is in the Greek.

**05-S5. The 「大师」 is more than a scam** (默想, paragraph 7, point 2)
- Original: 「先收钱、包治好的「大师」要远离，有人借着「医治」骗钱，可以报警。」
- Problem: a 「大师」 who 「发功调理」 belongs to the qigong and folk-religion world many Chinese readers know. As written, the text treats it only as fraud. Her prayer says 「求你赦免我」, but the body never says what needs forgiving, so the call to repentance stays vague. In Chinese church life it matters to say plainly that this is seeking help from a power other than God, and that this needs confession, not only caution.
- Replacement: 「发功、调理的「大师」要远离：那不只是骗钱，也是向神以外的力量求帮助，需要向主认罪；有人借着「医治」骗钱，可以报警。」
- EN: replace the matching clause with: "Stay away from 'masters' who claim healing energy: it is not only fraud but seeking help from a power other than God, which needs confessing to the Lord; where 'healing' is used to take money, it can be reported to the police." (Meaning change: names the 大师 as a spiritual issue, which grounds 「求你赦免我」 in her prayer.)

### consider

**05-C1.** 深读 5:1-12, point 1: 「离湖相当远」 → 「离加利利海相当远」. The rest of the chapter and the CUV say 海. A sudden 湖 makes the reader wonder whether a different body of water is meant. (EN: "the lake" can stay.)

**05-C2.** 默想, paragraph 3: 「她信主是在第五年。」 → 「病到第五年，她信了主。」 The original leaves "the fifth year of what?" unclear. (EN: none.)

**05-C3.** 默想, paragraph 8: 「耶稣停下来找躲在背后的人，也看见了退半步的人；那个人也需要他的怜悯，也可以得着。」 Three 也 in a row weaken it. → 「耶稣停下来找躲在背后的人，也看见那个退了半步的人：退半步的人同样需要他的怜悯，他也同样乐意给。」 (EN: none.)

**05-C4.** 默想, paragraph 9: 「把实情告诉他」 → 「把实情告诉主」. The nearest noun before 他 is 那个女人. (EN: none.)

### Keep

- 「同样是怕，有人求耶稣离开，有人俯伏在他脚前。」: one line that carries the whole chapter.
- 「鬼要进猪群、众人要他离开，耶稣都准了；只有那个人的恳求，他「不许」。」: a strong contrast in plain Chinese.
- 「这不是不由自主的法力；他要的不只是医好一个身体，而是见这个人。」 法力 is well chosen for Chinese readers and draws a clear line between Christ and folk-religion ideas of power.
- 「她真是活过来了，有一个会饿的身体。」
- The meditation details (长袖、手心出汗、往后退半步、电线杆上的祖传秘方、医治聚会排长队) are true to county-town Chinese church life. 「祷告得像在试另一个偏方」 names a real temptation exactly.
- The care paragraph (「信就好了」 as a burden laid on the weak; keep seeing a doctor; report fraud) and the safeguarding line in 深读 5:1-12 point 4 are clear and not preachy.
- The prayer, ending with 「我是你的女儿吗？」, and the short line 「小组长没有往后退。」

**05.md verdict: 修改后可用** (0 must-fix, 5 should-fix, 4 consider). Net size change: about zero (S3 and S5 add about 25 characters, and the C items are length-neutral).

## Applied (reviser)

Date 2026-12-06.

**04.md**
- M1 applied: 拿1:16 / "Jonah 1:16", with the duplicate reference dropped. Both now resolve to Jonah at build.
- S1: superseded by application S3, which rewrote that clause as 「也是那位沉到审判的大水底下、又从那里上来的神的儿子。」 The long 的-chain is gone.
- S2 and S3 applied.
- C1-C7 applied.
- C8: the first half is applied (「无论是哪一种……」). The second half lapsed: the pastor scene was replaced (application S2) by Xia and his wife kneeling to confess together.
- C9 applied in both languages.

**05.md**
- S1 and S2 applied.
- S3 applied in both languages, with Luke 7:50 removed. The ::zh ending now reads 「……和那天在人群里一样；那里的「救」，不只是病好了，也是整个人蒙拯救：」.
- S4 applied, merged with application S3 (Isa 53:3).
- S5 applied in both languages.
- C1 and C2 applied; C2 also in the EN.
- C3: superseded by application C2: 「也许你也有一样藏起来的病；也许你就是那个往后退了半步的人。停下来寻找躲藏者的主，也不撇下退了半步的人。」
- C4 applied.

New meditation sentences (from the application review) are listed in the coordinator report for a recheck.

## Recheck (chinese-reviewer, 2026-12-06)

Scope: the ::zh 默想 of 04 and 05, especially the newly written passages, plus a spot-check of the earlier must-fix and should-fix items.

**Earlier items: all applied correctly.**
- 04-M1: the Chinese now reads 「和拿1:16也几乎一样」 and the English reads "nearly so in Jonah 1:16". Neither file has a bare 1:16 left.
- 04-S1/S2/S3 are in, now as 「沉到审判的大水底下、又从那里上来的神的儿子」, 「要渡海的是耶稣自己」 and 「拉扯大」.
- 05-S1 to S5 are all in. The Luke 7:50 aside is gone, and the ending now explains 「救」.
- `check_cuv_quotes` flags only the meditation's own speech and the prayer, as expected. 赛53:3 「好像被人掩面不看的一样」 and the 约3:16 clause match the CUV.

**New passages.** All of them read naturally. I found no translationese, and the call to repentance and the gospel ground are both clear.
- 04, the cross paragraph: 「丧命」/「灭亡」 links 4:38 to John 3:16 well. 「这样的主，不是不顾我们的主」 is a firm ending to the paragraph.
- 04, the wife's line 「那天晚上，我心里也怪过神」: true to life. It also moves the step away from the pastor without sounding preachy.
- 04, 「喊出来本身不是罪，喊声里的不信才是」: the line is clear and theologically precise.
- 05: the prayer, the 15:24 / 赛53:3 contrast (「躲着不叫人看见的是她，被人掩面不看的却是他」), the small-group hand that is not let go, and 「病到第五年，她信了主」 are all good. Keep them.

**Optional (consider only; no English change):**
1. 04 cross paragraph: 「一个固执不肯撤离、在黑暗里怀疑神管不管他的人，也在其中。」 Here 「在其中」 is a little loose → 「一个固执不肯撤离、在黑暗里怀疑神管不管他的人，也在这「一切信他的」里面。」
2. 05: 「耶稣要给她的更多：面对面来到他跟前。」 → 「耶稣要给她的更多：叫她面对面来到他跟前。」 This gives the gift a clear grammatical subject.
3. 05, the 「大师」 line: 骗钱 appears twice in one sentence. 「有人借着「医治」骗钱，可以报警。」 → 「被骗了钱，可以报警。」

**Verdict: 04.md 通顺可用; 05.md 通顺可用.** (0 must-fix, 0 should-fix, 3 consider)
- Coordinator applied all three recheck considers.

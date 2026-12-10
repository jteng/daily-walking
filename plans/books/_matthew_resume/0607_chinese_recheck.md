## 马太福音 06、07 发布前最终复查（::zh 正文）

**结论：06 修几处小问题后可以发布。07 修几处小问题后可以发布。** 两章都没有 must-fix。下面列出的问题都是 should-fix 级别，而且都很小，给出了中英文的原句和改写。

我没有编辑任何文件，也没有运行构建，所以 `plans/books.json` 没有动过。

### 1. 三份审阅的 should-fix 是否都已处理
- **神学审阅：** 06-S1 到 S4、07-S1 到 S4 都已按原措辞改好，中英两版都有。07-S3 写成「利19:18；太22:39」，前面加了「太」，这样书卷不会被认错。
- **应用审阅：**
  - 06-S1 已改：删掉了「讲道进度、当众读经」的写法，改成她早就会背的那节经文自己回到心里。
  - 06-C1、06-C2 已加进去。
  - 07-S1 已改成「倒下的不是他」，它取代了中文审阅的 07-C8，这样处理是对的。
- **中文审阅：**
  - 06-S1 到 S7、07-S1 和 S3 到 S6 都已改好。
  - 07-S1 关于路加福音第6章的那一处按协调者的决定没有加「本研读」。英文是 "On the measure, see Luke 6"，和中文一致。
  - 07-S2 那一整句（28:18）已删掉，所以这一条不用再处理。
  - 我检查过，删掉的地方都没有留下接不上的文字。

### 2. 检查结果
- **`check_cuv_quotes.py`：** 标出的只有「家丑不可外扬」、人物的对话和祷告、希列的话和两句《论语》，都在预料之中。新加的「倒塌得很大」「国度也是你的」「进入内室，关上门」「看哪，我今日将生与福，死与祸……」都和和合本一字不差。
- **`verse_refs.add_book_to_refs(line,'太','zh')`：** 我把两章 ::zh 逐行跑了一遍，每个出处都归到了正确的书卷：
  - 06：但6:10、可11:25、赛26:20、王上18:26、约20:17、结36:23、雅1:13、代上29:11、参太18:34-35、路18:12、利16:29、申15:9、箴28:22。
  - 07：林前5:12、雅4:12、箴9:8、利19:18、太22:39、申30:15，后面的「参30:19」也正确归到申命记；诗1:6、耶21:8，还有12:50、21:31-32、11:28-29。
- **《多比传》：** 两处（06 的「次经《多比传》12.8」，07 的「次经《多比传》4.15」）都留在书名号里，用点号写法，所以脚本不会把它们当成圣经出处。
- **删减留下的接缝：** 06 的提纲、6:1-4 第2点、6:9-13 第6点、6:14-18 第3点、6:19-34 第1点，07 的 7:13-20 第1点、7:21-23 第1点、7:24-29 第4点和默想，删减以后都读得通，没有留下断句或孤零零的参照。

### 3. 新改写的段落读起来怎样
- **06「他们已经得了他们的赏赐」回到心里的一段（第97行）：** 自然。「前面那一句」也对：这句在 6:5 末尾，正好在 6:6 前面。
- **06「弟兄姊妹的感谢本是真心的，阿们也没有错；错在她渐渐靠着这些活。」：** 自然、有力，应当保留。
- **07 孔子和罗马书第2章一段：** 「知道是一回事，做到是另一回事」很好。只有「放在……恩典上」搭配不自然，见下面 07-2。
- **07「倒下的不是他」：** 这句本身很好。问题在它前面那句是一逗到底的长句，见 07-1。
- **06 结尾和 07 的 7:23 牧养段：** 各有一处要改，见 06-1 和 07-3。

---

## 06：修几处小问题后可以发布

**06-1（should-fix）：结尾「儿子」所指不清，前一句也生硬（第109行）**
- 原句：「可是第一句话不必她们去想。那位独自上山祷告的儿子亲口把这句话给了她们。」
- 问题：
  - 华人教会不会只说「那位……的儿子」来称呼基督，一般说「子」「圣子」或「神的儿子」。读者可能一时不知道是谁的儿子。
  - 「不必她们去想」语序不顺。
- 改为：「可是第一句话不用她们自己去想：那位曾经独自上山祷告的神的儿子，已经亲口把它给了她们。」后面「只有他配称神为「我的父」……「我们在天上的父」。」不动。
- EN: no change; "The Son who went up the mountain alone…" already makes the referent clear.

**06-2（should-fix，只改英文）：英文丢了「报答」的意思（第203行）**
- 中文：「他要报答她的，不是口才，而是他自己。」
- 英文原句："What he means to give her is not eloquence but himself."
- 问题：6:6「必然报答你」的「报答」是这一段的线索，英文没有译出来。
- EN replace with: "What he will reward her with is not eloquence but himself."

**06-3（should-fix，只改英文）：英文与改过的中文不一致（第201行）**
- 中文已改为「她没有替自己找台阶下」，英文还是 "she did not want to lighten it"。
- EN replace "It is a heavy word, and she did not want to lighten it:" with "It is a heavy word, and she made no excuses for herself:"

**06-4（小修，只改英文）：参照写法不一致（第184行）**
- 中文写「本研读路加福音第12章」，英文是 "are discussed in Luke 12."
- EN replace with "are discussed in Luke 12 of this study." The chapter's 6:9-13 §1 already says "in Luke 11 of this study".

---

## 07：修几处小问题后可以发布

**07-1（should-fix）：默想第5段十字架那句是一逗到底的长句（第93行）**
- 原句：「……「你的波浪洪涛漫过我身」（诗42:7），我们该受的审判全落在他身上，人把他放进坟墓，看上去，就像耶稣自己说的那座房子：「倒塌得很大」。可是风雨过去，倒下的不是他。」
- 问题：
  - 十字架和埋葬两层意思挤在一句里，读者在手机上读会喘不过气。
  - 「看上去，」后面的逗号多余。
- 改为：「……「你的波浪洪涛漫过我身」（诗42:7），我们该受的审判全落在他身上。人把他放进坟墓，看上去就像耶稣自己说的那座房子：「倒塌得很大」。可是风雨过去，倒下的不是他。」
- EN: "…the judgment we deserved fell on him in full; When he was laid in the tomb…" → "…the judgment we deserved fell on him in full. When he was laid in the tomb…" (fixes the stray capital after the semicolon).

**07-2（should-fix）：孔子一段「放在……恩典上」搭配不当（第43行末句）**
- 原句：「耶稣不同的地方，在于他把这句话放在天父的恩典上，也亲自活出来了，并且借着他的死和复活赐人新心，叫人能这样行。」
- 问题：「放在恩典上」不是自然的中文搭配，应当说「建立在恩典上」。句中「了」和「并且」交错，节奏也乱。
- 改为：「耶稣不同的地方在于：他把这句话建立在天父的恩典上，自己也活了出来，并且借着他的死和复活赐人新心，叫人能这样行。」
- EN: no change ("grounds it in the Father's grace").

**07-3（should-fix）：7:23 牧养段第一句前后矛盾（第67行）**
- 原句：「牧养中常见的是：为7:23惧怕得睡不着的人，很少是这几节所警告的人。」
- 问题：「常见的是……很少是」前后打架。英文也是同样别扭的句子。
- 改为：「在牧养中常常看到：为7:23惧怕得睡不着的人，往往不是这几节所警告的人。」这段后面的部分很好，不用动。
- EN: "In pastoral care it is common that those who lie awake in fear over 7:23 are seldom the people it warns." → "Pastoral experience shows that those who lie awake in fear over 7:23 are seldom the people it warns."

**07-4（should-fix）：逗号连接两个独立句子，章号写法也不一致（7:21-23 第3点，第65行）**
- 原句：「……就是耶稣的家人（12:50），21章那个先说「不去」……」
- 问题：
  - 「（12:50）」后面是两个独立的句子，不能用逗号连接。
  - 马太本书的章节，02、03 和 06（「第十八章的比喻」）都用汉字数字。
- 改为：「……就是耶稣的家人（12:50）。第二十一章那个先说「不去」、后来却去了的儿子，……」
- 21:31-32 仍然会正确归到马太。
- EN: no change.

**07-5（小修，只改英文）：参照写法不一致（第128行）**
- 中文写「本研读路加福音第11章」，英文是 "are discussed in Luke 11."
- EN replace with "are discussed in Luke 11 of this study."

---

## 写得好、应当保留的地方
- **06：**
  - 那节经文在楼下回到心里的一段。
  - 「错在她渐渐靠着这些活」。
  - 「他要报答她的，不是口才，而是他自己」。
  - 结尾落在「我们在天上的父」上。
  - 「连我们的假冒为善也一并担当了」。
- **07：**
  - 「倒下的不是他」。
  - 「那栋楼成了他倚靠的磐石，也成了他的偶像；而它其实是沙土」：把罪说清楚了。
  - 「知道是一回事，做到是另一回事」：把基督教和道德修养分清楚了。
  - 7:23 段中「虽然软弱跌倒，仍然回到他那里认罪悔改」。

## 每个文件的结论
- `/home/user/daily-walking/plans/books/matthew/06.md`：修改后可用。改完 06-1 到 06-4 就可以发布。
- `/home/user/daily-walking/plans/books/matthew/07.md`：修改后可用。改完 07-1 到 07-5 就可以发布。

## English summary
- **Prior reviews:** every should-fix from all three reviews was applied or properly superseded. 07-C8 was superseded by application 07-S1, and the 28:18 sentence was deleted.
- **Checks:**
  - The CUV quote check is clean; it flags only expected items.
  - `verse_refs` resolves every reference in both chapters correctly.
  - Both Tobit citations stay in 《》 with dotted numbers.
  - No seams were left by the size cuts.
- **06 fixes:**
  - 06-1: the ending's 「那位……的儿子」 becomes 「神的儿子」 and the preceding line is smoothed (zh only).
  - 06-2: EN gets "reward her with".
  - 06-3: EN "made no excuses for herself", to match 找台阶下.
  - 06-4: EN "Luke 12 of this study".
- **07 fixes:**
  - 07-1: split the run-on cross/tomb sentence in zh; in EN, replace "; When" with ". When".
  - 07-2: 「建立在恩典上」 (zh only).
  - 07-3: the self-contradictory "it is common … seldom" opening of the 7:23 paragraph is fixed in zh and EN.
  - 07-4: replace the comma splice after (12:50) with a full stop, and write 「第二十一章」.
  - 07-5: EN "Luke 11 of this study".

## Applied (coordinator)
All should-fix replacements (06-1..4, 07-1..5) applied verbatim.

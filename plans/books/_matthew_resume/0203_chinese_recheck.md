## 马太福音 02、03 中文终审（发布前复核）

**结论：02 改一处后可以发布。03 改一处后可以发布。** 没有 must-fix。每章各有一处 should-fix，都是改写后新出现的重复。我没有编辑任何文件，也没有运行构建；`git status` 显示工作区是干净的，`plans/books.json` 没有动过。

### 1. 0203_chinese.md 中的 should-fix 都已处理

**02：** 第 1-7 条都已改好，见第 60、58、64/66、54、52、25、74 行。第 8 条由应用审阅的 02-S2 取代，第 91 行末句已包含同样的意思。consider 第 9-19 条也都已经改了。「放进了圣经」现在只剩默想里的一处，可以接受。

**03：** 第 1、3、4、5、6 条已改好，见第 90、92、90、53、30 行。第 6 条照神学审阅的意见保留了「21:23、32」。第 2 条由应用审阅的 03-S1 取代，第 88 行已经没有「不轻不重」和两个「你已经」。consider 第 7-15 条都已改了：伯拉纠、《巴比伦塔木德·婚书篇》96a、「离开罪，转向神」、「父母信主多年」都已经用上。

人名都符合第 0 节的定表：犹太史家约瑟夫、格雷格·毕尔、克里斯特·斯滕达尔、奥斯卡·库尔曼、屈梭多模、狄奥多田译本。

### 2. 新改写的段落读起来都自然
- **02 的「躲过了希律的刀……死也拘禁不住他」：** 「罪和死；死也拘禁不住他」用了顶真的写法，又呼应徒2:24，很好。
- **02 的「拉结末后的指望，要在这位王身上成就」：** 呼应耶31:17「你末后必有指望」，也没有对那个男孩的永远归宿作任何应许。
- **03 的地板祷告：** 已经没有按手，「今晚我坐在下面为你祷告，好吗？」口气谦卑。
- **03 新的末段：** 以 3:15 收尾，有力。
- **03 的「彭弟兄的嫉妒是罪；但他若向神承认，这罪也借着……血蒙了赦免」：** 先认罪再蒙赦免，次序清楚，也没有了「在血之下」这个翻译腔。
- 唯一的问题是下面两处重复。

### 3. 经文出处和引文检查
- **经文出处：** 对两章的 ::zh（也顺带对 ::en）运行了 `scripts/verse_refs.py` 的 `add_book_to_body`，没有发现陷阱。
  - 「马太引以赛亚书40:3」会转成「赛40:3」。
  - 「（诗2:7；赛42:1；创22:2）」「（可1:4；路3:3）」「（参罗5:19）」「其中6:1」→ 太6:1、「（3:15；5:6、10、20；6:1、33；21:32）」→ 都归到马太，全都正确。
  - 「（11:14；参17:12-13）」「（参8:10-11；27:54）」都归到马太。
  - 没有前面裸写书名的出处，也没有「本书N:N」。
- **引文：** `scripts/check_cuv_quotes.py` 只标出对话和祷告：02 有 9 处，03 有 2 处，都在预料之中。末段的 3:15 引文和第 91 行的诗13:1 都与和合本一致。

### 4. 中英文意思一致
两章的 EN 与 ZH 意思一致，包括 02-S1、S2、C2 和 03-S1、S2、S3、26:28 句。下面两处改动也要同步改 EN。

---

### 02：改一处后可以发布

**should-fix：默想末段（第99行），「逃过／躲过希律的刀」在同一段里说了两次。**
- 问题：「他接着写的，是那个逃过了希律刀剑的孩子」之后两句，又有新加的「他在伯利恒躲过了希律的刀」，中间还有「这位王没有再逃」。三处说的是同一件事，读起来像拼接没有修整。EN 也重复了 "escaped Herod's sword"。
- zh 替换：
  - 原句：「他接着写的，是那个逃过了希律刀剑的孩子。」
  - 改为：「他接着写的，是那个从伯利恒逃出来的孩子。」
- en 替换：
  - 原句："What he writes next is about the child who escaped Herod's sword."
  - 改为："What he writes next is about the child who got away from Bethlehem."
- 后面 02-S1 的那句保留不动，让「躲过了希律的刀」只在那里出现一次。

### 03：改一处后可以发布

**should-fix：默想第5段（第90行）和新末段（第94行）几乎一字不差地重复。**
- 问题：第90行说「他下水不是为了证明自己，而是为了把父的旨意一点不缺地成全」；第94行 03-S3 又说「不是为了证明自己，而是为了他要拯救的百姓，把父的旨意一点不缺地成全」。两句隔得很近，末段的力量被削弱了。应当保留末段（它多了「为了他要拯救的百姓」），把第5段缩短。
- zh 替换：
  - 原句：「那时天上的声音还没有响起；他下水不是为了证明自己，而是为了把父的旨意一点不缺地成全。」
  - 改为：「那时天上的声音还没有响起；他下水，不是为了证明自己。」
- en 替换：
  - 原句："The voice from heaven had not yet sounded; he went down not to prove himself but to fulfill his Father's will without leaving anything out."
  - 改为："The voice from heaven had not yet sounded; he did not go down to prove himself."
- 改动后，下一句「从约旦河到十字架，神所要求的义，他一样一样地做成了」可以直接接上，意思不受影响。

English summary: Both chapters pass after one small fix each, and there is nothing at must-fix level. 02: the "escaped Herod's sword" idea appears three times in the closing paragraph, so the first instance becomes "the child who got away from Bethlehem" (ZH 从伯利恒逃出来的孩子). 03: paragraph 5 repeats the new ending's "not to prove himself, but to fulfill his Father's will without anything lacking" almost word for word, so paragraph 5 is trimmed to "he did not go down to prove himself." All earlier should-fix items were applied or properly superseded. Reference and quote checks are clean, and EN matches ZH in meaning.

相关文件：
- /home/user/daily-walking/plans/books/matthew/02.md
- /home/user/daily-walking/plans/books/matthew/03.md
- /home/user/daily-walking/plans/books/_matthew_resume/0203_chinese.md
- /home/user/daily-walking/plans/books/_matthew_resume/0203_application.md

## Applied (coordinator)
Both should-fix replacements applied verbatim in zh and en.

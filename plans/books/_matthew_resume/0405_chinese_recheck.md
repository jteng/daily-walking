## 马太福音 04、05 中文终审（发布前复核）

**结论：04 改一处后可以发布。05 改一处后可以发布。** 两章都没有 must-fix，各有一处很小的 should-fix。我没有编辑任何文件，也没有运行构建，`plans/books.json` 没有动过。

另外，`git status` 显示 `plans/books/matthew/08.md` 有改动。这不是我改的，应当是另一个修订者正在处理的文件。

### 1. 审阅意见的落实情况
- **0405_chinese.md**
  - 04 第1-16条都已落实或被取代：参太2:15、*tote*/*palin*、摩西那句已断开、「另一方面」、「你们应当悔改」两处、「他自己就是那光」、U+00B7、阿拉伯数字章号等。第15条「百姓最先被掳走」随应用审阅 04-S2 删除，取代得当。
  - 05 第1-20条都已落实或被取代：「丰盛美好」「失去的亲人」、起誓句（中英文）、「次等信徒／若当中」、《威斯敏斯德信条》19.3-5 和 24.5-6、怜恤人一福（中英文）、「信得过的人」、（太8:20）。第6条由应用审阅 05-C2 取代，第17条由 05-C1 取代（先蹲后跪，是有意的转折），都处理得当。
- **0405_theology.md：** 04 的 1-6 和 7-13，以及 05 的 1-5 和 7-12，都在正文中找到了。05 第6条（不写年龄）也已落实。
- **0405_application.md：** B1/04-S2、04-S1、C1、C2、C4，以及 B2/05-S1、S2、S3、C1、C2、C3(a)-(c)，都已照原文落实，中英文一致。
- **协调者的四项决定都已体现：** 4:17 恢复了「你们应当悔改」；没有加悔改场景；结尾是「他自己就是那光」；热线写成一般说法。

### 2. 新改写的段落读起来都自然
**04**
- **老伴念经那一段：** 「他的眼睛这两年也花了……每天早上由老伴念一段圣经给他听」写得很自然，引出了「老伴又说」，比原来贴在墙上的字好。唯一的问题见下面的 should-fix。
- **黑暗和封不住的坟墓那一句：** 「没有一盏灯向他照过来，罪的审判全落在他身上……井口可以用水泥封住，他的坟墓却封不住」很有力。替代的意思清楚，又接回了矿井的意象。
- **压缩后的职业病段：** 通顺。只是「这篇默想」这个说法稍显跳出叙事，可以接受。

**05**
- **骄傲段：** 「幸亏我不像她」暗合路18:11。「嘴上说……心里却把……当作神更喜欢她的凭据」把成功神学式的心态点得很准。
- **空手段：** 读起来自然。
- **跪下的结尾：** 读起来自然。
- **林后8:9 那一句：** 「都因他的贫穷成为富足，一同领受他的国」，读起来自然。

### 3. 经文出处和引文检查
- **经文出处：** `verse_refs.add_book_to_body(…,'太','zh')` 两章都没有发现陷阱。
  - 04：「她念到马太福音4:15-16」→ 太4:15；「以赛亚书42:7」→ 赛42:7；「耶利米书16:16」→ 耶16:16；「（参1:5；2:1；8:11）」都归到马太；「参太2:15」正确。
  - 05：「申命记24:1」→ 申24:1；「（参18:33）」「（太8:20）」「见下文5:38-48」都归到马太。
- **引文：** `check_cuv_quotes.py` 标出的都是非经文的句子。
  - 04 标出 2 处，都是对话。
  - 05 标出的是对话、「第三条路」和「家丑不可外扬」。
  - 26:63「我指着永生神叫你起誓告诉我们」检查通过。

### 4. 中英文意思一致
除了下面 04 那一处，EN 都与 ZH 一致。

---

### 04：改一处后可以发布

**should-fix：默想第4段（第75行），老伴的话把神学审阅加上的限定丢掉了。**
- 问题：神学审阅 S4 曾把这里改成「约翰下监以后，耶稣没有在耶路撒冷开始传道」，以免和约翰福音早期在犹太的事工冲突。应用审阅 04-S2 重写了整段，又把它写回了没有限定的「耶稣开始传道，不是在耶路撒冷」。第43行和第124行的要点仍保留着「在马太的叙述里」的限定，所以这里也应当补上。
- zh：
  - 原句：「停下来说：耶稣开始传道，不是在耶路撒冷，而是去了加利利，」
  - 改为：「停下来说：约翰下监以后，耶稣开始传道，不是在耶路撒冷，而是去了加利利，」
- en：
  - 原句："and stopped: Jesus did not begin his preaching in Jerusalem but in Galilee,"
  - 改为："and stopped: after John's arrest, Jesus did not begin his preaching in Jerusalem but in Galilee,"

### 05：改一处后可以发布

**should-fix：本章脉络第一句（第8行），「一般」连用两次。**
- 问题：「一般称为登山宝训；一般认为，这个名称出自……」，全章第一句就重复用词，读起来生硬。
- zh：
  - 原句：「一般称为登山宝训；一般认为，这个名称出自奥古斯丁的《论登山宝训》。」
  - 改为：「通称登山宝训；这个名称一般认为出自奥古斯丁的《论登山宝训》。」
- en：不用改。

---

English summary:
- **04: pass after one fix.**
  - The rewritten wife-reads-aloud paragraph dropped the theology review's hedge "after John's arrest". zh: 「约翰下监以后，耶稣开始传道……」. en: "after John's arrest, Jesus did not begin his preaching in Jerusalem but in Galilee".
- **05: pass after one fix.**
  - De-duplicate 一般…一般 in the opening sentence: 「通称登山宝训；这个名称一般认为出自……」. No EN change.
- All should-fix items in the three reports were applied or properly superseded, and the coordinator's decisions (a)-(d) are reflected.
- The new rewrites read naturally. Reference and quote checks are clean, and EN matches ZH apart from the 04 line above.

相关文件：
- /home/user/daily-walking/plans/books/matthew/04.md
- /home/user/daily-walking/plans/books/matthew/05.md
- /home/user/daily-walking/plans/books/_matthew_resume/0405_chinese.md
- /home/user/daily-walking/plans/books/_matthew_resume/0405_application.md
- /home/user/daily-walking/plans/books/_matthew_resume/0405_theology.md

## Applied (coordinator)
Both should-fix replacements applied verbatim.

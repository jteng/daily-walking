## 马太福音 00、01 中文终审（发布前复核）

**结论：00 改两处后可以发布。01 改一处后可以发布。** 没有 must-fix。三处都是 should-fix：两处出在新改写的句子上，一处是标点。我没有编辑任何文件，也没有运行构建，`plans/books.json` 没有动过。

### 1. 审阅意见的落实情况
- **0001_chinese.md：** 都已落实或被取代。
  - 00 的 should-fix 1-7 都已改好，见第15、22、26/29、31、61、79行。consider 8-16 也都改了：§7 已断句；《我们的时代》已加上官方题名；「同一个短语（和合本的译法略有不同）」已加；彭宁顿那句已断开；应验经文的说明已移出括号；「并不取决于」「罗马城的朱庇特神庙」「本研读第5章」「第16章」「定了一个约」「翻译出来／用在」都已改。
  - 01 的 should-fix 1-3 都已改好：「人之口」；「在谱上」并入了应用审阅的 C3；离婚和坐牢分开写，照应用审阅的 S2。consider 4-13 也都改了：「在……看来」「第3章／第1章」「叫万民得福的那一位」「先有了准备」「这个审判」、亚萨／阿摩司注明了是诗人和先知、「约一年订婚」「最后晚餐的那一夜」「用它来分段」「却救不了一个家脱离罪」。
- **0001_theology.md：** M1-M3、S1-S10 和所列的 consider 都在正文中找到了。数目都已统一为「约十次」「十处应验经文」「四十一个名字」。
- **0001_application.md：** 00 的 S1、S2、C1、C2 和 01 的 S1-S3、C1-C3 都已照原文改好，两处删减也已落实。

### 2. 经文出处和引文检查
- **经文出处：** 对两章的 ::zh 运行了 `scripts/verse_refs.py`（`add_book_to_body`），没有发现陷阱。
  - 「（《致士每拿人书》1.1；参3:15）」→ 太3:15。
  - 「他两次引何西阿书6:6」→ 何6:6。
  - 「以赛亚书7:14」→ 赛7:14。
  - 「（9:13；12:7）」「（参1:16、17）」→ 马太；「对照可7:3-4」→ 马可；「该2:23……耶22:24」正确。
  - 没有加前缀的，只有标题和区间的后一半，例如「1:1–4:16」。
- **引文：** `scripts/check_cuv_quotes.py` 对 00 没有标出任何一处；01 只标出 4 处宗族对话和凡例，都在预料之中。

### 3. 中英文意思一致
除了下面 00 的第二条，EN 都与 ZH 一致。

---

### 00：改两处后可以发布

**should-fix 1：作者 §4 和 §5（第26、29行），『他们的』用了二级引号。**
- 问题：这两处的「他们的」不在别的引号里面，却用了『』。本项目只在嵌套时才用『』。原因是中文审阅的建议本身写在「」里，修订者照抄了内层引号。
- zh：两处都把「原文常把会堂称为『他们的』会堂」改为「原文常把会堂称为「他们的」会堂」。
- en：不用改。

**should-fix 2：默想第5段（第77行），新改写的句子和下一句重复。**
- 问题：应用审阅 S2 改成「他来，是要救他们脱离罪恶」，可是原来的「他与我们同在，是为了救我们」还留在后面。两句紧挨着，说的是同一件事。EN 也一样重复。
- zh：
  - 原句：「是神的儿子亲自成为人，来到他百姓中间；他来，是要救他们脱离罪恶。他与我们同在，是为了救我们。」
  - 改为：「是神的儿子亲自成为人，来到他百姓中间；他与我们同在，是要救我们脱离罪恶。」
- en：
  - 原句："it is the Son of God himself become man, come among his people, and he came to save them from their sins. He is with us in order to save us."
  - 改为："it is the Son of God himself become man, come among his people; he is with us to save us from our sins."
- 改后仍然只是转述 1:21，没有直接引用，符合应用审阅 S2 的用意。

### 01：改一处后可以发布

**should-fix：默想第8段（第100行），「他」指谁不清楚。**
- 问题：前一句刚说「唐伯伯知道，这百姓里也有他：一个三十年前在祠堂里一句话也没说的语文老师。」下一句接着说「他救人，不是把人从名单上删掉……」，读者会把这个「他」读成唐伯伯。这是全章最要紧的一句话，主语不能含糊。EN 已经写明是 "Jesus saves people"。
- zh：
  - 原句：「他救人，不是把人从名单上删掉，而是自己走进这份名单」
  - 改为：「耶稣救人，不是把人从名单上删掉，而是自己走进这份名单」
- en：不用改。

---

English summary:
- **00: pass after two small fixes.**
  - Change the top-level 『他们的』 to 「他们的」 in two places (lines 26 and 29). No EN change.
  - Merge the doubled purpose sentence in meditation ¶5 into 「他与我们同在，是要救我们脱离罪恶」. EN: "come among his people; he is with us to save us from our sins."
- **01: pass after one fix.**
  - In meditation ¶8, make 「他救人」 read 「耶稣救人」. Right after 「也有他」, the pronoun reads as Uncle Tang. EN already says "Jesus" and needs no change.
- Every should-fix and must-fix from the theology, application and Chinese reports was applied or properly superseded.
- Reference and quote checks are clean. Apart from the 00 ¶5 sync above, EN matches ZH.

相关文件：
- /home/user/daily-walking/plans/books/matthew/00.md
- /home/user/daily-walking/plans/books/matthew/01.md
- /home/user/daily-walking/plans/books/_matthew_resume/0001_chinese.md
- /home/user/daily-walking/plans/books/_matthew_resume/0001_application.md
- /home/user/daily-walking/plans/books/_matthew_resume/0001_theology.md

## Applied (coordinator)
All three should-fix replacements applied verbatim.

# 马太福音第10、11章中文复审

我复审了 HEAD bc98796 中的两章：
- /home/user/daily-walking/plans/books/matthew/10.md
- /home/user/daily-walking/plans/books/matthew/11.md

**结论**
- **10：改一处后通过。**
- **11：改三处后通过。**

## 1. should-fix 是否都解决了

上一轮的 should-fix 都已解决。
- **10 章：** S1 到 S10 都已采用，有的按我的写法改，有的照应用审阅改成等效的写法。
  - S9 的祷告改为「也学会用爱跟爸妈说话」，不再说「羞于孝敬」，问题解决了。
  - S10 删去了「在村子里……不孝」一句，「他」指谁的歧义也就没有了。
- **11 章：** S1 到 S6 都已解决，包括「用」「心」这个词、「交付了子」、为之句、七十士译本、「赚得救恩」、两面。

## 2. 新增句子

大多数新句子自然、有力，下面几句可以照原样保留：
- 10 章：「两样其实出于同一颗心：在乎的是自己站不站得住。」
- 10 章：「（纪念先人，也可以用不拜的方式）」
- 11 章：床边道歉，「她说不清话，只是把脸转了回来」。
- 11 章：小牛那一句，放在「柔和的心」之后，位置很好。
- 11 章：「熟悉福音，不等于悔改。」
- 11 章：「耶稣给的不是一份更轻的功德，而是他自己。」
- 11 章：新的结尾，「他跟着的，不是一个只会催他的主……」

## 3. 检查

- **`check_cuv_quotes.py`：** 只标出对白、祷告和俗语。新祷告的开头是「主耶稣」，也只是祷告，不需要处理。
- **`verse_refs`：** 两章的引用都解析到预期的书卷。可3:21 后面的（12:46-50）、赛53:5 后面的（11:27）、（7:13-14）都解析为太。没有陷阱，也没有错引。
- 下面每一处要替换的原句，都只在文件里出现一次。

---

## 第10章：改一处后通过

**10-R1（should-fix）一句里连用两个冒号**（默想「不配」段末）
- 原句：`要失丧的，也许是他心里那份好胜：总想用一个漂亮的决定，向爸妈、也向自己证明点什么。`
- 问题：前面「「为我失丧生命的，将要得着生命」：」已经用了一个冒号，这一句又用一个，违反定表。我上一轮的建议造成了这个问题。
- 改为：`要失丧的，也许正是他心里那份好胜。他总想用一个漂亮的决定，向爸妈、也向自己证明点什么。`
- EN：不用改。

（可改可不改：祷告里「也学会用爱跟爸妈说话」可以改为「也学会好好跟爸妈说话」，更口语。不改也可以通过。）

## 第11章：改三处后通过

**11-R1（should-fix）上文还没有讲到轭**（深读 11:28-30 第1点）
- 原句：`今天许多华人背的，也是这样的轭：`
- 问题：这一点讲的是「重担」，轭到第2点才讲。这里写「这样的轭」，前面没有着落。
- 改为：`今天许多华人背的，也是这样的重担：`
- EN（同步）："Many Chinese readers know such a yoke too:" 改为 "Many Chinese readers carry such a burden too:"

**11-R2（should-fix）「的」连用**（深读 11:28-30 第5点）
- 原句：`这是有帮助的讲道的比喻，但经文本身没有这样说。`
- 问题：我上一轮的建议改出了两个「的」。
- 改为：`这在讲道中是有帮助的比喻，但经文本身没有这样说。`
- EN：不用改。

**11-R3（should-fix）「这样说」指什么不清**（默想求助段）
- 原句：`他以前觉得这样说是没有信心；`
- 问题：中间插进了村医的话，「这样说」现在像是指村医说的话。原意是常大伯承认自己撑不住。
- 改为：`他以前觉得，说自己撑不住就是没有信心；`
- EN：意思不变。如果英文是 "he used to think saying so…"，可以照样写明 "admitting he could not cope"。

我没有改动任何文件，也没有 build，plans/books.json 没有动过。

---

**English summary:** All first-round should-fix items are resolved in both chapters, and the new meditation lines read naturally in Chinese. The quote check flags only dialogue and prayer, and verse_refs shows no traps or misquotes. 10 passes after one fix: the 好胜 sentence has two colons, so split it into two sentences (zh only). 11 passes after three fixes:
- 「这样的轭」 → 「这样的重担」; the en "such a yoke" becomes "such a burden".
- 「有帮助的讲道的比喻」 → 「这在讲道中是有帮助的比喻」.
- The ambiguous 「这样说」 → 「说自己撑不住就是没有信心」.

No files were edited and no build was run.

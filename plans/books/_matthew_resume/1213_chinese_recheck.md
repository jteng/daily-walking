# 马太福音第12、13章中文复审

文件：
- /home/user/daily-walking/plans/books/matthew/12.md
- /home/user/daily-walking/plans/books/matthew/13.md

**结论**
- **12：通过。** 下面只有一条可改可不改的建议。
- **13：改一处后通过。**

## 1. should-fix 是否都解决了

上一轮的 should-fix 都已解决。
- **12 章：** S1 到 S7 都改好了：
  - 「本研读」补上了。
  - 「自居……地位」。
  - 「已经被吸引，却还半信半疑」。
  - 「只有四次……这是第一次」。
  - 英文 OCD 和 scrupulosity 删去，加了「良心过敏」。
  - 「那个念头」。
  - 「冲着圣灵来的」。
  - consider 也多半采用了：「这个词」「炼狱」「教宗大格列高利」「重新认罪」「120、110」。
- **13 章：** S1 到 S4 都改好了：
  - 「本研读」四处都补上了。
  - 「放在基督以上」。
  - 结尾已改写，原来「不在……而是……」搭配不上的问题也就没有了。
  - 「三十多年」三处都改了。

## 2. 新增句子

- **12 章：**
  - 仆人一段很自然，经文和合本也对得上：「我要将我的灵赐给他」（12:18）、「所亲爱、心里所喜悦的」、「有许多人跟着他。他把其中有病的人都治好了」（12:15）。「不是为了在一旁抓人的错」这一句说得好。
  - 迈出一步的那一段：公交车上「只有这一回，可这是一小步」，团契散了以后对学姐说的那句话，都通顺自然。
  - 「怕自己领了，是吃喝自己的罪（林前11:29）」，引得自然，出处也解析正确。
- **13 章：**
  - 「这不是爱主，是拿主做生意。」有力。
  - 「天国也不是没有价钱：价钱是那一位付的」很好。
  - 「1993年那天的欢喜，也不是他挤出来的；是看见了宝贝，欢喜自己就来了。」自然。
  - 新结尾通顺有味道：哼诗歌，「捡了什么宝」，那个骑借来的自行车的人「又回来了」。

## 3. 检查

- **`check_cuv_quotes.py`：** 两章只标出对白。12 章新增的学姐那句也是对白，不用处理。
- **`verse_refs`：** 没有新陷阱。
  - 林前11:29 解析正确。
  - 12:18 和 12:15、12:34-35 都解析为太。
  - 参太27:62 仍然正确。
  - 13 章各处引用都和上一轮一样正确。

---

## 第12章：通过

可改可不改（consider）：
- 原句：`她没有再认一遍`
- 改为：`她没有再回头认罪`
- 理由：「认」单独用，容易读成「认出」。不改也通过。

## 第13章：改一处后通过

**13-R1（should-fix）「不卖给洪老板」**（默想「可是天国不是这样一笔买卖」段）
- 原句：`天国不卖给洪老板：`
- 问题：读起来像是天国卖给别人，只是不卖给他。原意是天国根本不卖。下文「天国也不是没有价钱：价钱是那一位付的」正好和这一句相对。
- 改为：`天国本来就不卖：`
- EN（同步）：`The kingdom is not for sale to Mr. Hong:` 改为 `The kingdom is not for sale at all:`

可改可不改（consider）：
- 原句：`变卖不是他付给天国的价钱，而是看见宝贝以后的欢喜。`
- 改为：`变卖不是他付给天国的价钱，而是看见宝贝以后，欢喜自然流露出来。`
- 理由：原句说「变卖……是……欢喜」，主谓不太搭。不改也通过。

我没有改动任何文件，也没有 build，plans/books.json 没有动过。

---

**English summary:** All first-round should-fix items are resolved in both chapters. The new zh sentences read naturally: the 12:15/12:18 Servant paragraph, the bus step, the request to the fellowship sister, the 1 Cor 11:29 line, the "the price was paid by him" sentence, the 1993 joy line and the new ending. The quote check flags only dialogue, and verse_refs shows no new traps.
- **12 passes.** One optional tweak: 「没有再认一遍」 → 「没有再回头认罪」.
- **13 passes after one fix:** 「天国不卖给洪老板：」 → 「天国本来就不卖：」, with en "not for sale to Mr. Hong" → "not for sale at all". There is also one optional 主谓 tweak.

No files edited, no build run.

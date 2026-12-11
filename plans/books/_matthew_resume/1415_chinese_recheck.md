# 马太福音第14、15章中文复审

两章都通过，15章还要改一处。我上一轮的 should-fix 都已改好，新增的中文也都自然。下面要替换的原句，在文件里都只出现一次。我没有改动任何文件，也没有运行 build。

## 检查结果

- **`check_cuv_quotes.py`：** 标出来的只有对白和祷告，不用处理。
  - 14章：团契弟兄的劝告；岳弟兄的新祷告。
  - 15章：「作啥孽」；大姐那句带『主』的话；其他人物的对白。
- **`verse_refs`：** 没有新的陷阱。
  - 14章「出3:14」之后、15章「了28:19」，都解析正确。
  - 15章「（10:6；见本研读第10章）」解析为太，正确。

## 第14章：通过

上一轮的 should-fix 都改好了：
- 两处补了「本研读」。
- 「两种写法」。
- 「这个词」。
- 「妇女和孩子也都坐在草地上」。
- 「他已经约好第二天上午……」。

我建议的 consider 也采用了：「这一章」「舒适区」「120、110」「这话」。

新增的句子都自然：
- 「所以，害怕还在的时候，也可以敬拜。」说得清楚，也有安慰。
- 祷告里「彼得往下沉的时候，你赶紧拉住了他」很好。
- 「他发火往往是怕，不是不爱」说得好。
- 新结尾以敬拜收尾，有力，也没有说他已经好了。

**可改可不改：** 结尾一段一连用了五个「还」：
- 原句：`祷告完了，他还坐在小板凳上`
- 改为：`祷告完了，他仍坐在小板凳上`

## 第15章：改一处后通过

上一轮的 should-fix 都改好了：
- 五处补了「本研读」。
- 15:24 那一句拆开了，「这扇门」也有了主语。
- 补上了句号。
- 「她也没有走。……只抓住一样：」。
- 「那张桌子」的歧义，已经改成在十字架那段末尾写「主人的那桌筵席」。

新增的句子都自然：
- 大姐用「咱们」，很像一位豫东大姐说的话。
- 劝父母「先不要责骂、不要追问，多听她说」，很好。
- 礼拜天晚上、礼拜一早上的顺序现在清楚了。
- 新结尾有「门徒要打发她走，耶稣没有」，与登记桌那一段前后呼应，很好。

**15-R1（should-fix）重复**（十字架那段末句）
- 问题：同一段前面已经说过「为所有站在外面的人开了一条进到神面前的路」，末句又出现「所有站在外面的人」。
- 原句：`从此，主人的那桌筵席，向所有站在外面的人敞开了。`
- 改为：`从此，主人的那桌筵席，向一切外人敞开了。`
- EN：可以不改。若要同步，"stands open to everyone who stood outside" 改为 "stands open to every outsider"。

**可改可不改：** 大姐那句话里有两个「就是」：
- 原句：`他死在十字架上，就是为咱们这样的人。`
- 改为：`他死在十字架上，为的就是咱们这样的人。`

**「她懂得的，比那个迦南妇人还少」要不要放回来：** 建议放回来，但只是 consider，不加也可以通过。
- 理由：这句话把默想和深读「她的信心大，不在于懂得多」连起来，也让「也只说得出这几个字」有了对比。
- 放在前一段不合适，因为那里已经有三个「不知道」。最好放在最后一段开头。
- 原句：`那天在推罗、西顿的境内，一个迦南妇人`
- 改为：`她懂得的，比那个迦南妇人还少。那天在推罗、西顿的境内，一个迦南妇人`
- EN（同步）：最后一段开头加 "She knew even less than the Canaanite woman did."

---

**English summary:** Both chapters pass. All earlier should-fix items are resolved and the new zh reads naturally. Both checkers are clean: the quote check flags only dialogue and prayer, and verse_refs shows no traps.
- **14 passes.** Optional: 「他还坐在」 → 「他仍坐在」 to cut a run of 还.
- **15 passes after one fix.** 「向所有站在外面的人敞开了」 repeats the phrase from earlier in the same paragraph, so write 「向一切外人敞开了」 (en optional: "every outsider").
- **15 optional:**
  - 为的就是咱们这样的人.
  - Restoring 「她懂得的，比那个迦南妇人还少。」 at the start of the last paragraph (en: "She knew even less than the Canaanite woman did."). I recommend it: it ties the meditation to 深读 「不在于懂得多」.

No files edited, no build run.

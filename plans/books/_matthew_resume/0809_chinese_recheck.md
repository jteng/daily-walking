## 马太福音 08、09 发布前最终复查（::zh 正文）

**结论：08 修几处小问题后可以发布。09 修几处小问题后可以发布。** 两章都没有 must-fix，下面每一条都是 should-fix，并给出了中英文的原句和改写。我没有编辑任何文件，也没有运行构建，`plans/books.json` 没有动过。

### 1. 三份审阅的 should-fix 是否都已落实
- **神学审阅：** 08 的 M1、S1–S4、C1–C6 都已改进正文，中英两版都有；09 的 M1、S1–S4、C1–C7 也都已改进正文，中英两版都有。
- **应用审阅：**
  - 08-S1 的清单已改为「化验单、精神科、疤、病名」，「一段婚姻」已删除，符合协调者的决定。
  - 08-C1、C2 已改。
  - C3 已按协调者的写法和中文 08-3/4 合并成一句。
  - 09-S1：执事先回家跟儿子谈。
  - 09-C1：礼拜三改成礼拜四，三处都改了。
  - 09-C2：「怕」这一句已改。
  - 09-C3：经文改为「十五年来每年都背」。
- **中文审阅：**
  - 08-1 到 08-6 都已改。
  - 08-C9 中「一段破碎的婚姻」已被应用审阅 S1 取代，这样处理是对的。
  - 09-1 到 09-11 都已改。
  - 09-C8 的认错句放在同工会发言的开头，不是结尾，符合协调者的决定。
- **只有一处没有同步：** 08 本章脉络的英文，见下面 08-1。

### 2. 引文和出处检查
- **`check_cuv_quotes.py`：** 标出的只有七十士译本的两句译文、默想里的对话和祷告，以及会上认错那一句，都在预料之中。
  - 「放在田野里」（利14:7）和下面我建议用的「耶稣转过来，看见她」「女儿，放心！你的信救了你」，我都在和合本里核对过，一字不差。
- **`verse_refs.add_book_to_refs(…,'太','zh')`：** 我把两章 ::zh 逐行跑了一遍，没有陷阱。
  - 08 这些出处都归到了正确的书卷：路7:3、6；参赛43:5-6；彼前2:24；林后12:7-9；提前5:23；提后4:20；可1:23-28。
  - 09 这些也都正确：可2:7 后面的「（9:6；参但7:13-14）」仍归马太；何2:16、19；赛54:5；赛62:5；可5:23、35；赛35:4-5 后面的 11:5 归马太。
  - 「何西阿书6:6」解析为何6:6。
- **测试：** 第10章那个失败的测试不在本批范围内，我没有管它。

### 3. 删减留下的接缝
- 删掉以赛亚书53:8、七十士译本的说明和以西结书34:5之后，09 的 9:14-17 第2点、9:27-38 第1点、第4点都读得通。
- 08 有一处接不上，见下面 08-3。

---

## 08：修几处小问题后可以发布

**08-1（should-fix，只改英文）：本章脉络末句的英文没有跟着中文改（第113行）**
- 中文现在是：「麻风、远处仆人的瘫痪、热病、风和海、污鬼，都听他的话；最后，一个城的人却请他离开。」
- 英文原句："Leprosy, paralysis at a distance, fever, wind and sea, and demons all obey his word; in the end, people refuse him."
- EN replace with: "Leprosy, a servant's paralysis at a distance, fever, wind and sea, and unclean spirits all obey his word; in the end, a whole city asks him to leave."

**08-2（should-fix）：「这位仆人」会被读成百夫长的仆人（8:14-17 第3点末句，第46行）**
- 原句：「这位仆人担当的，是罪，也是罪所带来的一切病苦。」
- 问题：这一章前面的「仆人」都是百夫长的仆人。英文用大写的 "Servant" 能区分，中文却分不出来。
- 改为：「以赛亚所说的这位受苦的仆人，担当的是罪，也是罪所带来的一切病苦。」
- EN: no change.

**08-3（should-fix）：「晚上」一段，8:16 的引文和后面的总结接不上（第44行）**
- 原句：「「他只用一句话就把鬼都赶出去」（8:16）。从长大麻风的，到一个外邦军官（和他的仆人），到一个女人：……」
- 问题：引文后面直接跳到对整组神迹的总结，中间少了一个转折。
- 改为：「到了晚上，「他只用一句话就把鬼都赶出去」（8:16）。回头看这一组神迹：从长大麻风的，到一个外邦军官（和他的仆人），到一个女人：在当时以色列的宗教生活里，这三种人都站在边缘，却成了这一组神迹的主角。」
- EN: "'He cast out the spirits with a word' (8:16). Looking back over this set: a leper, a Gentile officer (and his servant), a woman: …"（第143行，只在 "A leper" 前面加 "Looking back over this set:"）

---

## 09：修几处小问题后可以发布

**09-1（should-fix）：䍁子一段叙述次序颠倒（9:18-26 第2点，第64行）**
- 原句：「……一个不敢叫人看见的女人，只摸了他的䍁子，就得了医治；耶稣却告诉她，是她的信救了她，不是衣服有什么灵力。在马太笔下，耶稣「转过来，看见她」（9:22），叫她「女儿」。」
- 问题：
  - 文中先说耶稣「告诉她」，后说他「转过来，看见她」，次序反了。
  - 马太写的是耶稣说了话以后「从那时候，女人就痊愈了」。
- 改为：「……在这里，一个不敢叫人看见的女人，只摸了他的䍁子。在马太笔下，耶稣「转过来，看见她」，叫她「女儿」，对她说：「你的信救了你。」（9:22）救她的是她的信，不是衣服有什么灵力。」
- EN replace "…here a woman who dared not be seen touched only his fringe and was healed; but Jesus tells her it was her faith that saved her, not some power in the cloth. In Matthew, Jesus 'turned, and seeing her' (9:22) called her 'daughter.'" with: "…here a woman who dared not be seen touched only his fringe. In Matthew, Jesus 'turned, and seeing her' called her 'daughter' and said, 'your faith has made you well' (9:22): it was her faith, not some power in the cloth."

**09-2（should-fix）：「怜悯」和「怜恤」两个词让读者糊涂（9:9-13 第3点，「怜恤」一项，第42行）**
- 原句：「……马太引的是七十士译本的「怜悯」。」
- 问题：和合本在马太福音里译作「怜恤」。这里给「怜悯」加了引号，读者会以为这也是经文原话，两个词不知道是哪一个。
- 改为：「……马太跟七十士译本，用的是希腊文「怜悯」这个词（和合本在马太福音译作「怜恤」）。」
- EN: no change.

**09-3（should-fix）：「那个男孩的父亲」指谁不清，「一起去」去哪里也不清（默想同工会一段末句，第102行）**
- 原句：「散会以后，那个男孩的父亲，那位执事，走过来说，他想先回家跟儿子谈一谈，再请她一起去。」
- 问题：那里有三个男孩。「一起去」没有说去做什么。
- 改为：「散会以后，那位执事，就是那个十五岁男孩的父亲，走过来说，他想先回家跟儿子谈一谈，再请她一起来和孩子谈。」
- EN（第203行）："After the meeting the deacon, the father of the fifteen-year-old, came over and said he wanted to talk with his son at home first, and then ask her to join them."

**09-4（should-fix）：读者段第二句缺主语（第98行）**
- 原句：「我们说这是为了保护别人，可是像戴姊妹一样，里面常常是怕：……」
- 改为：「我们说这是为了保护别人；可是和戴姊妹一样，我们里面常常是怕：怕被带坏，怕丢脸，怕再一次失去在乎的人。」
- EN: no change.

**09-5（should-fix，只改英文）：英文没有跟着中文改**
- 第187行：中文已改为「县城一间教会」。EN "at this county-town church" → "at a county-town church".
- 第201行：中文写「后来真的「离开」了他们：他被人拿去，钉在十字架上」。EN "was later truly 'taken away';" → "was later truly 'taken away' from them, nailed to a cross;"

---

## 新改写的段落读起来怎样（这些地方保留）
- **08：**
  - 「一次住进精神科的经历、一块藏不住的疤，或者一个说出来就叫人往后退的病名」：自然，切合华人处境。
  - 利未记一段的合并长句，把罪和羞耻都点到了，可以发布。
  - 「你肯。我还缩着手的时候，你就肯了。」
  - 「今生不会长回来」。
  - 「人竟会宁愿保住猪群……祖传的规矩」。
- **09：**
  - 粮站一段（「十五年来，她每年都让主日学的孩子背这一句」）。
  - 同工会上的认错只有一句，放在发言开头，在面子文化里很有分量。
  - 「罪的影响是真的，可是在耶稣那里，更有力量的是怜悯」。
  - 「那句话她教孩子背了十五年，自己却刚刚才开始学」。

## 每个文件的结论
- `/home/user/daily-walking/plans/books/matthew/08.md`：修改后可用。改完 08-1 到 08-3 就可以发布。
- `/home/user/daily-walking/plans/books/matthew/09.md`：修改后可用。改完 09-1 到 09-5 就可以发布。

## English summary
- **Prior reviews:** all should-fix items from the three reviews are applied or properly superseded ("broken marriage" by application 08-S1). The one exception is the 08 chapter-intro EN line, which was never synced.
- **Checks:**
  - The CUV quote check is clean (LXX renderings, dialogue and the admission line only).
  - `verse_refs` resolves every ref in both chapters.
  - No seams from the 09 cuts.
- **08 fixes:**
  - 08-1: sync the EN intro line ("a whole city asks him to leave").
  - 08-2: zh 「这位仆人」 → Isaiah's suffering Servant, so it is not read as the centurion's servant.
  - 08-3: bridge the 8:16 quote to the margins summary (zh, plus "Looking back over this set:" in EN).
- **09 fixes:**
  - 09-1: reorder the fringe sentence so Jesus turns, sees and then speaks, quoting 9:22 (zh and en).
  - 09-2: 怜悯/怜恤 confusion (zh only).
  - 09-3: identify the deacon as the 15-year-old's father and say what "come with him" means (zh and en).
  - 09-4: add the missing subject in the fear sentence (zh only).
  - 09-5: EN "a county-town church"; EN add "from them, nailed to a cross".

## Applied (coordinator)
All should-fix replacements (08-1..3, 09-1..5) applied verbatim.

## 马太福音 04、05 中文审阅

**结论：04 修改后可用。05 修改后可用。** 两章都不需要重写，也没有阻碍发布的问题。神学审阅（0405_theology.md）的修改都已写进正文，我是在改过的文本上审阅的。
- **04：** should-fix 8 条，consider 8 条。
- **05：** should-fix 8 条，consider 9 条。

我没有改动任何文件，也没有运行构建，所以 `plans/books.json` 没有动过。下面所说的行号都是文件行号。

**已完成的检查：**
- **和合本引文：** 对两章运行了 `scripts/check_cuv_quotes.py`。
  - 04 只标出 2 处，都是默想中的对话。
  - 05 只标出 8 处：默想中的对话，以及「家丑不可外扬」（出现两次）。这些都不是经文。
  - 新加的 26:63「我指着永生神叫你起誓告诉我们」与和合本一致。
- **经文出处陷阱：** 用 `verse_refs.add_book_to_body(…,'太','zh')` 跑了两章的 ::zh 部分。
  - 以赛亚书9:1、42:7 和耶利米书16:16 都正确连到赛和耶。
  - 没有「本书N:N」，也没有七十士译本的诗篇编号。
  - 正文中出现在可/路/约后面的出处都是真正的书卷缩写。
  - **只有一处出错**，见 04 第1条。

---

## 0. 定表补充（接续 0203 §0 和 0001 §0）

| English | ::zh 定稿 | 说明 |
|---|---|---|
| Lewis Sperry Chafer | 刘易斯·薛弗 | 05 首次出现 |
| *Scofield Reference Bible* | 《司可福串注圣经》 | 与希伯来书、启示录一致 |
| Darrell Bock | 达雷尔·博克 | 与路加福音一致 |
| Schleitheim Confession | 《施莱特海姆信条》（1527年） | 与路加福音20章、雅各书5章一致 |
| Thomas Aquinas | 托马斯·阿奎那 | 与加拉太书一致 |
| Walter Wink | 沃尔特·温克 | 新出现 |
| Jonathan Pennington | 乔纳森·彭宁顿 | 与 00 一致 |
| John Stott / Martyn Lloyd-Jones / Bonhoeffer | 约翰·斯托得 / 钟马田 / 潘霍华 | 与其他书卷一致 |
| John Piper / John Howard Yoder / Joseph Fitzmyer | 约翰·派博 / 约翰·尤达 / 约瑟夫·费茨迈尔 | 与其他书卷一致。「约瑟夫·费茨迈尔」必须写全名，以免和犹太史家约瑟夫混淆 |
| Gordon Wenham / William Heth | 戈登·温汉 / 威廉·赫斯 | |
| Erasmus | 伊拉斯谟 | |
| *Book of Documents*, "Hongfan" | 《尚书·洪范》 | |
| Tiglath-pileser | 提革拉·毗列色 | 叙述中用 U+00B7 |
| Westminster Confession | 《威斯敏斯德信条》19.3-5 | **用点号**，与 06 的 16.5-6 一致；不写「19章3-5节」 |
| Catechism of the Catholic Church | 《天主教教理》1965-1974条 | 05、06 一致 |
| centuries | 主前八世纪、二世纪 | 00、01 都用汉字写世纪，可以保留 |
| Chapter cross-refs | 「路加福音第4章」「本研读第17章」 | 阿拉伯数字。只有章首的叙述句（「第三章末了……第四章一开始」）照 03 的写法，可以保留汉字 |

---

## 第4章（`/home/user/daily-walking/plans/books/matthew/04.md`）：修改后可用

### should-fix

1. **第19行，经文出处陷阱。**原句：「以色列也被称为神的儿子（出4:22；参2:15）。」
   - 问题：`verse_refs` 会把它解析成**出2:15**，也就是同一个括号里继承了前面的书卷，但这里要的是马太福音2:15。
   - 建议改写：「（出4:22；参太2:15）」
   - EN：没有影响（英文已写 Matt 2:15）。

2. **第25行，用和合本的字来比较连接词，结果说错了。**原句：「许多人认为马太保留了先后（「魔鬼就带他」「魔鬼又带他」，4:5、8），路加只用「又」「就」连接，并没有说明先后，是按他全书……」
   - 问题：和合本路加4:5、4:9 两处都是「魔鬼**又**领他」，没有「就」。马太在和合本里也是用「就」「又」。中文读者会觉得两卷用的是一样的字，这样的对比完全不成立。而且这句一逗到底，太长。
   - 建议改写：「许多人认为马太保留了先后：他用「就」（原文 *tote*，「然后」）和「又」（*palin*）把三次试探一个接一个连起来（4:5、8）。路加原文只用一般的连接词，并没有说明先后；他是照着全书走向耶路撒冷的方向来排列的（见路加福音第4章）。」
   - EN：没有影响。

3. **第21行，冒号连用。**原句：「许多人在这里看见两层：耶稣重走以色列在旷野四十年的路，也像摩西：摩西在山上……」
   - 建议改写：「许多人在这里看见两层意思。一层是耶稣重走以色列在旷野四十年的路；另一层是摩西：摩西在山上禁食四十昼夜，领受了神的话；耶稣禁食四十昼夜以后，也要上山把神的话交给百姓（5:1）。」

4. **第59行，神学审阅插入的那句话逻辑不顺。**原句：「马太也把「被鬼附的」列出来，圣经认真看待邪灵；」
   - 问题：前文刚说过他把两者「分开列出」，这里的「也」读起来像是在重复。
   - 建议改写：「另一方面，马太同样列出「被鬼附的」：圣经认真看待邪灵。教会可以一面为人祷告，一面陪他去看医生。」
   - 华人教会里一边是灵恩派动辄赶鬼，一边有民间信仰的驱邪背景，这里的平衡很要紧，应当保留。

5. **第43行（要点）和第79行（默想），「你们应当悔改」两次被删掉了。**原句：「开口说：「天国近了。」」；「开口说「天国近了」」
   - 问题：4:17 是本章的钥节，全章却没有一处讲到悔改；默想里的光只带来安慰，没有呼召人回转。这是属灵信息的缺口，不是篇幅问题。
   - 建议改写：
     - 要点：「……是光来到他们中间，开口说：「天国近了，你们应当悔改！」」
     - 第79行：「开口说「天国近了，你们应当悔改」」
   - EN：英文也要照样改：l.124 "…'Repent, for the kingdom of heaven is at hand.'"；l.160 同样补上 "Repent"。
   - **与应用审阅可能重叠：**郭师傅那句「神的光大概都照在大城市里了」其实是不信，默想是否要点明他为此回转，请协调者和应用审阅一起决定。

6. **第85行，「那位就是光的主」意思走样了。**
   - 问题：英文是 "the Lord who is himself the light"。中文写成「光的主」，意思变成「掌管光的主」，在民间信仰的语境里甚至像一位光明神。
   - 建议改写：「那位不嫌弃边地、亲自来住的主，他自己就是那光。」
   - EN：没有影响。

7. **第37行，标点。**原句：「提革拉‧毗列色」
   - 问题：这是叙述文字，按定表应当用 U+00B7（·），而不是 U+2027（‧）。
   - 建议改写：「提革拉·毗列色」

8. **第15、25、35、41、49、59行，跨章出处要用阿拉伯数字。**
   - 路加福音第四章 → 路加福音第4章（3处）
   - 马可福音第一章 → 马可福音第1章（3处）
   - 以赛亚书第九章 → 以赛亚书第9章（第15、37行，包括小标题「**3. 以赛亚书第9章。**」）
   - 第十七章 → 第17章
   - 第9行「第三章末了……第四章一开始」照 03 的写法保留。

### consider

9. **第53行（要点）。**原句：「但更先的是他的呼召和应许」
   - 问题：「更先」不是自然的中文。
   - 建议改写：「但在代价之前，先有他的呼召和应许。」

10. **第43行（要点）。**原句：「耶稣公开传天国的道，不是从耶路撒冷开始，而是住进……加利利」
    - 问题：「开始」和「住进」不对称。
    - 建议改写：「在马太的叙述里，耶稣不是在耶路撒冷开始公开传天国的道，而是先住进被藐视、被掳掠过、外邦人杂居的加利利，在那里开口。」

11. **第33行。**原句：「耶稣避开危险，不是怯懦，受苦的时候还没有到（参26:18）；马太一再显明，这些看似退让的路，正是神应许成就的地方。」
    - 问题：前半是一逗到底的句子；后半「路……是地方」搭配不当。
    - 建议改写：「耶稣避开危险不是怯懦，而是受苦的时候还没有到（参26:18）。马太一再让我们看见，这些看似退让的脚步，正走向神的应许成就的地方。」

12. **第25行末句。**原句：「魔鬼提供的是……；父赐给这位受苦复活的弥赛亚的，是经过十字架以后天上地下的一切权柄。」
    - 问题：「提供」带商业口吻，「经过十字架以后」位置别扭。
    - 建议改写：「魔鬼要给他的，是不经过十字架的万国；父却在十字架以后，把天上地下所有的权柄赐给这位受苦又复活的弥赛亚。」

13. **第39行。**
    - 原句「这可能出自他所用的经文版本，也可能叫人想起诗篇」，建议改为：「这可能是他所用的经文版本本来就这样写，也可能是有意呼应诗篇」。
    - 同一段的「常常就是住」，建议给「住」加引号：「常常就是「住」的意思」。
    - 「不过诗篇和以赛亚书42:7里」中的「诗篇」，建议改为「诗篇第107篇」。

14. **第37行和第63行，主语搭配。**
    - 「这两个支派在以色列的最北边」，建议改为「这两个支派的地业在以色列最北边」。
    - 「低加坡里是十座希腊化城市，多是外邦人」，建议改为「……城市，居民多是外邦人」。

15. **小处的通顺。**
    - 第51行：「西庇太并没有被丢下孤零零一个人」，建议改为「西庇太身边还有人，并不是孤零零被撇下」。
    - 第65行：「他的话是给这群……被他医治过的人的」，建议改为「他的话，就是讲给这群从四方来、被他医治过的人听的」。
    - 第75行：「最先被掳走人」，建议改为「百姓最先被掳走」。

16. **第15行，列举的标点。**
    - 建议改为：「四十昼夜、试探的次序、以赛亚书第9章，以及4:23和9:35的首尾呼应」。

---

## 第5章（`/home/user/daily-walking/plans/books/matthew/05.md`）：修改后可用

### should-fix

1. **第8行。**原句：「第五至七章……这个名称多半认为出自奥古斯丁的《论登山宝训》。」
   - 问题：「多半认为」没有主语；章号也应当用阿拉伯数字。
   - 建议改写：「第5-7章是马太五大讲论的第一篇（见导读），一般称为登山宝训；一般认为，这个名称出自奥古斯丁的《论登山宝训》。」

2. **第26行，「兴盛」在华人教会会让人想到成功神学（兴盛福音）。**原句：「说的是人真正的兴盛，和称颂（*eulogētos*）不同。」
   - 问题：这一章恰恰是在拆穿「福气」观念，用「兴盛」会自相抵触。另外，「称颂」的引号在改稿时丢掉了。
   - 建议改写：「说的是人在神面前真正的丰盛美好（flourishing），和「称颂」（*eulogētos*）不同。」
   - EN：没有影响。

3. **第30行。**原句：「也为失去的人哀哭」
   - 问题：华人教会常说「失丧的人」，指未信主的人，这里容易被误读。英文是 "those they have lost"，指已经去世的亲人。
   - 建议改写：「也为失去的亲人哀哭」

4. **第65行，句子有歧义。**原句：「这是否禁止法庭上的宣誓，重洗派、贵格会和多数传统看法不同」
   - 问题：读起来像三方彼此都不同意。
   - 建议改写：「这是否禁止在法庭上宣誓，重洗派和贵格会认为禁止，多数传统认为不禁止；见雅各书第5章。」
   - EN：l.173 改为 "Anabaptists and Quakers hold that it forbids oaths in court; most other traditions hold that it does not; see James 5."

5. **第63行，缺主语和条件。**原句：「离婚或再婚的弟兄姊妹不是次等的人；有自己的罪，悔改就必蒙赦免。」
   - 建议改写：「离婚或再婚的弟兄姊妹不是次等信徒；若当中有自己的罪，悔改就必蒙赦免。」
   - 同一段的「教会不可为「家丑不可外扬」劝受害人回去」，建议改为「教会不可为了「家丑不可外扬」劝受害人回去」，与第82行一致。

6. **第108行，动作用错了。**原句：「好叫手里攥着很多的人肯放下手来」
   - 问题：「放下手」是把手垂下来，不是把手松开。
   - 建议改写：「好叫手里攥着很多的人肯松开手，和手里一直空空的人一样，空着手领受他的国。」
   - EN：没有影响。

7. **第42、59行，体例。**
   - 「《威斯敏斯德信条》19章3-5节」改为「《威斯敏斯德信条》19.3-5」。
   - 「24章5-6节」改为「24.5-6」。

8. **第13、30、37、58、63、65、87行，跨章出处要用阿拉伯数字。**
   - 路加福音第六章 → 第6章（3处）
   - 第四章说 → 第4章说
   - 马可福音第十章 → 第10章
   - 哥林多前书第七章 → 第7章
   - 雅各书第五章 → 第5章

### consider

9. **第47行。**原句：「这是神差儿子来，「使律法的义成就……」」
   - 问题：主语和谓语都不清楚。
   - 建议改写：「这正是神差儿子来的目的：「使律法的义成就在我们这不随从肉体、只随从圣灵的人身上」（罗8:4）。」

10. **第19行。**原句：「……的劝谕，托马斯·阿奎那有系统的讲论；」
    - 问题：后半是个残句。
    - 建议改写：「……的劝谕，托马斯·阿奎那对此有系统的论述。」并在这里断句。

11. **第32行，「其余六福」只讲了五福，漏了「怜恤人」。**
    - 可以补一句：「怜恤人的必蒙怜恤（参18:33）」
    - EN：英文也要补 "the merciful receive mercy (see 18:33)"。
    - 同一句的「清心的人叫人想起「手洁心清」的人才能……」，读起来像花园小径句，建议改为：「「清心的人」叫人想起诗篇：只有「手洁心清」的人才能登耶和华的山。」

12. **第28行。**原句：「许多句子呼应以赛亚书第61章」
    - 问题：英文是 "Several lines"，中文的「许多」说过头了。
    - 建议改为「有几句呼应」。

13. **第75行，温克。**
    - 建议改为：「沃尔特·温克称之为耶稣的「第三条路」：不还手，却用这些举动揭露压迫者的不义」。

14. **第44行，括号里的「作为……」是翻译腔。**
    - 建议改为：「（这是犹太信徒蒙召的生活方式，不是得救的条件）」。

15. **短句通顺。**
    - 第37行：「叫人看见父，还是看见我」，建议改为「人看见的是父，还是我自己」。
    - 第49行要点：「门徒先是盐和光，然后才发光」（盐不会发光），建议改为「……然后才活出盐和光的样子」。
    - 第54行：「耶稣说的是把人看作没有价值的怒气」，建议改为「耶稣责备的，是把人看作一文不值的那种怒气」。
    - 第85行：「爱仇敌不是伤口已经没有了」，建议改为「爱仇敌，不是说伤口已经好了」。
    - 第85行：「律法说「却要爱人如己」」，建议改为「律法说要「爱人如己」」。这仍然是和合本原文的一部分，引文检查会通过。

16. **第56行。**
    - 「一个可信任的人」，建议改为「一个信得过的人」。
    - 协调者可以考虑写明全国统一的心理援助热线 12356，但需要先核实。

17. **第106行和第108行，前后动作不一致。**
    - 第106行严阿姨是「蹲下来」，第108行写「姐妹两个跪在长椅中间」。
    - 建议把第106行改为「也跪了下来」。跪下的动作本身有象征意味，值得统一。

18. **第108行，出处容易误读。**
    - 「（8:20）」紧跟在「（林后8:9）」后面，读者容易读成林后8:20。
    - 建议改为「（太8:20）」，英文改为 "(Matt 8:20)"。`verse_refs` 能正确处理这种写法。

19. **与应用审阅可能重叠的地方。**
    - 默想第102-104行已经把严阿姨的骄傲说得很清楚，但她的回转只是暗示（「低下头，接着擦」）。
    - 是否让她向主认罪，比如加一句短祷告，请应用审阅来决定。我这边不要求加长。

20. **年龄的可信度。**
    - 「上个月到了退休年龄」不写岁数，这样可以。
    - 妹妹小5岁，大约50-53岁，「九十年代末下岗」「四十八岁丧夫」「已领退休金」都说得通。
    - 「三十年来」大约是从妹妹下岗算起的27年，也可以接受。

---

## 写得好、应当保留的地方

- **04 第51行：**「网和船是饭碗，父亲是家」，以及「他要的是心里的第一位，不是对家人的冷漠」。这在孝道处境中说得清楚，分寸也合适。
- **04 第27行：**「耶稣在旷野不肯跳下殿顶，在十字架上也不肯下来。」
- **04 默想：**
  - 「记住这个黑」，以及冒顶后在黑暗中等候救护队的情节。
  - 「那光不是一种好运气，也不是一句安慰的话；那光是一个人。」
  - 「他所认识的那个黑，耶稣也认识，而且走得比他更深。」
  - 尘肺病维权、医疗和信靠神并行的那一段，很接地气。
- **05 第26行：**小标题「「有福了」不是福气」，以及用《尚书·洪范》的五福作清楚的对比，没有把两者混为一谈。
- **05 第56、63、78-83行：**
  - 「教会不可把情欲怪到女人的衣着上」。
  - 「家丑不可外扬」的处理，直接面对华人教会顾面子、遮掩家暴的问题。
- **05 默想：**
  - 「福禄寿，您都占全了」。
  - 对台上「分享神的祝福」的反省，切中华人教会里成功神学式的见证文化。
  - 「虚心不是要她修出来的美德，而是她迟早要面对的真相」，清楚划开了福音和儒家修身。
  - 妹妹那句「今天我又什么都没有了，你来吧」。
  - 结尾用林后8:9 和十字架上被拈阄分去的衣服来讲福音，很有力。

---

## English summary

- **04, ready after fixes.**
  - Changes that touch meaning:
    - zh 「参2:15」 resolves to Exodus; it must read 「参太2:15」.
    - The Luke-connective sentence quotes CUV characters that do not support the contrast. Luke 4:5 and 4:9 both have 又, and Matthew has 就/又. Recast it around Greek *tote*/*palin*.
    - 「那位就是光的主」 drifts to "lord of light"; it should read "he himself is the light".
    - 4:17's 「你们应当悔改」 is dropped in both the point summary and the meditation. Restore it in zh and in en (l.124 and l.160).
  - Mechanical fixes: one U+2027 dot in narrative needs U+00B7, and the cross-reference numerals need to become Arabic.
  - The remaining items are wording only.
- **05, ready after fixes.**
  - Changes that touch meaning:
    - 「兴盛」 evokes the prosperity gospel; use 「丰盛美好」.
    - 「失去的人」 could be read as "the lost"; write 「失去的亲人」.
    - The oath-in-court sentence is ambiguous in zh and en; en l.173 needs the clearer version.
    - "The other six" covers only five; optionally add the merciful, which needs an en change as well.
  - Wording fixes: 「放下手」 should be 「松开手」, plus the sentences that lack a subject.
  - Mechanical fixes: the WCF citation should use dots (19.3-5, 24.5-6), and the cross-reference numerals need to become Arabic.
- **Overlap with the application review:** whether Guo's unbelief and Mrs. Yan's pride should end in explicit repentance or prayer in the meditations.
---

## Applied (reviser)

**04: every item applied**
- #1: 参太2:15.
- #2: the connectives sentence now turns on *tote*/*palin*; the en is adjusted to match.
- #3: the colon-stacked sentence is split.
- #4: applied in zh; the en now opens "On the other hand".
- #5: 「你们应当悔改」 / "Repent" is restored in the 4:12-17 point line and in the meditation, zh and en. Per coordinator decision (a), there is no separate repentance scene.
- #6: the ending is 「他自己就是那光」, per coordinator decision (c). This supersedes application 04-C3.
- #7: U+00B7.
- #8: Arabic numerals throughout. 「第三章末了……第四章一开始」 is kept.
- #9: applied.
- #10: applied, combined with #5. To avoid saying 开口 twice, the final clause is 「是光来到他们中间，对他们说：……」.
- #11: applied. The reference list is also trimmed to 12:15, per application 04-C4.
- #12: applied.
- #13: applied.
- #14: applied.
- #15: Zebedee and the 4:23-25 point line are applied. 「百姓最先被掳走」 no longer applies, because application 04-S2 replaced that paragraph.
- #16: applied.

**05**
- #1: applied. 「第五章分成三段」 is now 「本章分成三段」.
- #2 and #3: applied.
- #4: applied in zh and en.
- #5: 次等信徒 and 若当中 are in. The 「为了」 sentence was removed entirely when application 05-C3(a) shortened the 5:32 safeguarding to a pointer to 5:38-48 point 3, which already has 为了.
- #6: superseded by application 05-C2. That rewrite drops the 「放下手」 clause altogether and puts the 2 Cor 8:9 gift ("成为富足") in the main clause.
- #7: WCF 19.3-5 and 24.5-6.
- #8: Arabic numerals.
- #9 and #10: applied. The Catholic bullet is also shortened, per application 05-C3(c).
- #11: the merciful line (参18:33) is added in zh and en, and the 清心 sentence is recast.
- #12, #13 and #14: applied.
- #15: all five applied. The en 5:13-20 point line now reads "then they live as salt and light".
- #16: applied, and the hotline is kept generic (coordinator decision d).
- #17: resolved by application 05-C1. Yan crouches first and kneels at the end, so the change of posture is now the deliberate turn, not an inconsistency.
- #18: (太8:20) / (Matt 8:20).
- #19: no prayer added, per coordinator decision (b). Her turn is carried by S1 (empty hands held out to God) and C1 (she kneels).
- #20: no change.

**Checks:** verse_refs resolves 参太2:15, 太12:15, 参太18:33, 太5:38-48 and 太8:20 correctly. check_cuv_quotes is clean apart from dialogue and non-Scripture lines. The build and tests pass, and plans/books.json is restored.

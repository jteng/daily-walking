# Mark 12-13: theology review (Carson/Packer-style)

Reviewer: theology-reviewer (independent of the drafter). Files: `plans/books/mark/12.md` (35.7 KB), `plans/books/mark/13.md` (35.7 KB). No content files edited and no build run, so `plans/books.json` is untouched.

**Verdicts:** 12: ready after must-fix items (1 must-fix, 2 should-fix). 13: ready after must-fix items (1 must-fix, 1 should-fix). Neither chapter has a doctrinal error in its gospel statements. The must-fix items are one doctrinal blur in the 12 meditation and one misstatement of kenotic Christology in 13.

## Checks run

- `check_cuv_quotes.py`: the only lines flagged are meditation dialogue (12: four lines of family talk; 13: 「你们保安就是拿钱睡觉的！」 and 「后面有人在打呼噜。」). Every 「」 Scripture quotation is verbatim CUV, including Exod 12:42 「这夜是耶和华的夜」, Ps 121:4, Rom 3:20, 1 Sam 15:22, Hos 6:6, Isa 40:8 and 2 Thess 2:4.
- Every reference was resolved with `verse_refs.add_book_to_body` in memory. All of them resolve to the intended book: no 可/太/路/约 traps, no 本书, and 「本章20节」 / 「本研读第八章」 are not parsed as references. Each was checked with `bible_lookup.py`: Isa 5:2, 7; Neh 9:26; Jer 7:25; Gen 22:2; Heb 1:1-2, 13; Ps 118:22-23; Acts 4:11; 1 Pet 2:7; Rom 11:1; Gen 1:27; Exod 3:1-6; Matt 22:35; Deut 6:4; Lev 19:18; 1 John 4:20; 1 Cor 8:6; Rom 3:20; Ps 110:1; Dan 7:13; 1 Tim 5:3-16; Mark 10:45; 15:20; Dan 9:27; 11:31; 12:11; Luke 21:20; 2 Thess 2:4; Isa 13:10; 34:4; Deut 30:4; Zech 2:6; Matt 24:36; John 21:17; Luke 2:52; Phil 2:7; Acts 1:7; Mark 6:48; 14:12, 17, 34, 37-41, 72; 15:1; 16:7; Exod 12:42. The ESV quotations match the repo's ESV.
- Pointers checked: Luke 20 has Tertullian (*On Idolatry* 15) and the three traditions on the state. Luke 21 has praise vs lament (Addison Wright, Joel Green), the three readings and the "this generation" options with Carson. Mark 02 has the Wenham ἐπί option with 12:26. Mark 00 has the *quadrans*. Mark 08 has Tacitus *Annals* 15.44. Revelation 00 has Eastern Lightning. All match what 12 and 13 say about them.

## Items the drafter asked me to verify

| Item | Result |
|---|---|
| Athanasius, *Orations against the Arians* 3 | Correct. *C. Ar.* 3.42-50 answers the Arian use of Mark 13:32: the Word knew, and the ignorance belongs to the flesh, spoken "humanly". |
| Calvin, *Harmony* on Matt 24:36 | Correct in substance: Christ, as man, did not know the day, and this takes nothing from his divinity. |
| Augustine, *De Trinitate* 1.12 | Correct. *De Trin.* 1.12.23: the Son "does not know" in the sense that he makes the disciples not know, i.e. does not reveal it. The objection from the angels clause is fair. |
| Kenosis "mostly rejected"; Trinity line | "Mostly rejected" is accurate. The reason given misstates kenoticism (13-M1). The Trinity line ("willing obedience of redemption, not a lower rank in being") is sound. It is limited to "on earth", so it does not take sides in the eternal-subordination debate. Keep it. |
| Josephus *War* 4 (high priest by lot) | Correct. *War* 4.147-157: the Zealots make the temple their stronghold and choose Phanni (Phannias) son of Samuel by lot, an unfit rustic. Bloodshed in the temple courts: 4.3, 4.5. Winter 67-68 is right. |
| Josephus *War* 6 (standards) | Correct. *War* 6.316: the standards are brought into the temple court, set up opposite the east gate, and sacrificed to. But see 13-S1 (flight). |
| Caligula, Theissen | Correct. Order of AD 39/40, delayed by Petronius, void at Caligula's death (Philo, *Legatio*; Josephus *Ant.* 18.261-309). Theissen (*The Gospels in Context*, 1991) argues that the apocalyptic tradition behind Mark 13 took shape in the Caligula crisis. "For example" is the right hedge. |
| Walvoord | Correct. A futurist and dispensationalist who links Matt 24:15 with 2 Thess 2:4. The name form 约翰·华尔伏 matches Luke 17 and 21. |
| Masculine participle | Correct. NA28 has τὸ βδέλυγμα (neuter) … ἑστηκότα (masculine). Matt 24:15 has the neuter ἑστός, so the masculine is Mark's own (optional, 13-C4). "Many take this to hint" is properly hedged. |
| 1 Maccabees 1 | Correct. 1 Macc 1:54 (Kislev, year 145 = December 167 BC), βδέλυγμα ἐρημώσεως on the altar; 1:45 stopped burnt offerings. |
| Carson on Matt 24 | Accurate. Carson (*EBC*, Matthew) holds that "all these things" (24:34) covers the distress of 24:4-28 and not the parousia, and that 24:36 starts the new subject of "that day". Mark has no "sign of your coming" in 13:4, which helps the argument. |
| Tacitus *Annals* 15.44 | Accurate: *primum correpti qui fatebantur, deinde indicio eorum multitudo ingens*. 13 gives no citation, which is acceptable because Mark 08 has it. Adding one is optional (13-C5). |
| Bauckham on 1 Cor 8:6 | Accurate (*God Crucified*, 1998; *Jesus and the God of Israel*, 2008). Paul splits the Shema, so that Jesus is the "Lord" the Shema confesses as one and is inside the divine identity, not a second god. |
| LXX Gen 22:2 | Correct: τὸν υἱόν σου τὸν ἀγαπητόν, ὃν ἠγάπησας, τὸν Ισαακ (also 22:12, 16). "Many note" is fair. |
| "Killed, then thrown out" = refused burial | Fair, and hedged with "some". But the meditation then reads "thrown out" as being led out to the cross, which is Matthew's and Luke's order, not Mark's (12-S1). |
| 12:41 / 13:3 sitting opposite | Correct: κατέναντι in both verses. |
| Widow foreshadowing 10:45 | Hedged ("some have noticed"), which is acceptable. ὅλον τὸν βίον can mean "her whole livelihood/life". 10:45 uses ψυχή, so keep the hedge (12-C3). |
| Ps 110 authorship hedge | Needs reshaping: as written it sounds like accommodation (12-S2). |
| 12:26 and the 2:26 Abiathar option | Consistent with Mark 02 (Wenham, 1950), hedged with 「有人认为」 / "Some think". Fine. |

---

## 12.md

### 12-M1 (must-fix). The meditation reduces the pulpit's Christ to "a remarkable man"

**Location:** 默想 / Meditation, paragraph 2. 「讲台上讲的道理，他样样赞同：人有罪，神是圣洁的，耶稣是一位了不起的人。」 / "He agrees with everything taught from the pulpit: we are sinners, God is holy, Jesus is a remarkable man."

**Problem:** The sentence says this is what the pulpit teaches. It makes the church's own confession of Christ sub-Christian, and it also weakens the point of the story. Shen's problem is meant to be assent without trust (notitia and assensus without fiducia), like the tenants who knew "this is the heir". It is not a low Christology. If he agrees only that Jesus is a great man, he is not "near" in the scribe's sense.

**Fix:**
- zh: 「讲台上讲的道理，他样样赞同：人有罪，神是圣洁的，耶稣是神的儿子，为罪人死在十字架上。」
- en: "He agrees with everything taught from the pulpit: we are sinners, God is holy, Jesus is the Son of God who died on the cross for sinners."

(Same length. The later sentence 「一个人可以认得耶稣、尊敬耶稣，却仍然拒绝他」 then lands with full force.)

### 12-S1 (should-fix). "Thrown out of the vineyard" read two ways

**Location:** 深读 12:1-12 point 4 (Mark's order = refused burial), against the 默想: 「这些年的骄傲和推托，正是他被丢在园外时所担当的罪」 / "The pride and putting-off of these years are the very sins he bore when he was thrown out of the vineyard". Also the paragraph that pairs 12:8 with 15:20.

**Problem:** In Mark the casting out comes after the killing, and the 深读 rightly says so. The meditation then makes the casting out the moment of sin-bearing, and it is Matthew and Luke who reverse the order (Matt 21:39; Luke 20:15), matching death outside the city (Heb 13:12). Pairing 12:8 with 15:20 as an echo is fine. Placing the atonement at the "thrown out" moment confuses the 深读's point.

**Fix:**
- 默想 zh: 「这些年的骄傲和推托，正是他被带出去钉十字架时所担当的罪」 / en: "are the very sins he bore when he was led out and crucified".
- Optional, to make the 15:20 echo explicit. Add to the end of 深读 point 4. zh: 「马太和路加的次序是先推出园外、后杀（太21:39；路20:15），正合耶稣在城门外受害（来13:12）。」 en: "Matthew and Luke have the reverse order, thrown out and then killed (Matt 21:39; Luke 20:15), which matches Jesus' suffering outside the gate (Heb 13:12)." About 170 bytes. Offset by trimming point 5 of the same 深读: drop 「几天以前，众人刚用这篇诗喊过「和散那」（11:9）。」 / "Only days before ... (11:9)."

### 12-S2 (should-fix). The Ps 110 hedge reads as accommodation

**Location:** 深读 12:35-44 point 1. 「有些学者对这篇诗的作者另有看法；耶稣的论证依照诗篇的标题和当时公认的理解。」 / "Some scholars take a different view of the psalm's author; Jesus' argument follows the psalm's heading and the shared understanding of his day."

**Problem:** Jesus' argument does not merely "follow" a convention. It depends on David being the speaker: the Greek αὐτὸς Δαυίδ appears twice, in 12:36 and 12:37. As written, the text hints that Jesus built on a premise that may be false. Both views should be stated, and the evangelical one with its reason.

**Fix (replaces the sentence; about +120 bytes each):**
- zh: 「耶稣的论证正建立在说话的是大卫本人上（原文12:36、37两次说大卫自己）。有些学者认为这篇诗写于大卫以后，或把标题读作献给大卫，认为耶稣是借用听众的前提；接受耶稣话语权威的人，则把他的论证看作对诗篇标题的肯定。」
- en: "Jesus' argument rests on David himself being the speaker (the Greek says "David himself" in both 12:36 and 12:37). Some scholars date the psalm after David or read its heading as "for David," and take Jesus to be arguing from his hearers' premise; those who take Jesus' words as authoritative see in his argument an endorsement of the psalm's heading."
- Offset: drop the last clause 「详见路加福音第二十章。」 / "See further Luke 20." if needed. The pointer is already given in 本章脉络.

### 12-C1 (consider). "Psalm 110" listed as particular to Mark

**Location:** 本章脉络. 「本章着重马可特有的地方：……诗篇110篇；」 / "what is particular to Mark: … Psalm 110;"

All three Synoptics have Ps 110. What is Mark's own is "David himself, in the Holy Spirit" (Luke: "in the Book of Psalms"). Fix: zh 「「大卫被圣灵感动」；」, en ""David himself, in the Holy Spirit";".

### 12-C2 (consider). 12:25 cited for "no more death"

**Location:** 深读 12:13-27 point 3. 「却不知道神能叫死人进入一个不再死亡的新世界（12:25；参路加福音第二十章）」 / "where there is no more death (Mark 12:25; see Luke 20)".

"Cannot die anymore" is Luke 20:36. Mark 12:25 has "neither marry … like angels". Fix: zh 「却不知道复活的人要像天上的使者一样，不娶也不嫁，进入一个新的世界（12:25；参路加福音第二十章）」; en "they do not know that those raised are like angels in heaven, neither marrying nor given in marriage, in a new world (Mark 12:25; see Luke 20)".

### 12-C3 (consider). Widow and 10:45

**Location:** 深读 12:35-44 point 4. 「这也预先指向耶稣：几天以后，他要舍命作多人的赎价（10:45）」 / "points ahead to Jesus: in a few days he will give his life as a ransom for many (10:45)".

The hedge 「有人注意到」 / "Some have noticed" governs the sentence, which is good. If length allows, make plain that this is an echo, not the meaning of the word: 12:44 has βίος, 10:45 has ψυχή. No change is needed.

### 12-C4 (consider). Overused phrase shape

**Location:** 默想, paragraph 7. 「你不必先成为一个像样的信徒才可以来」 / "you do not have to become a respectable believer first before you may come".

This is the 「不必先……才能」 shape that the brief flags as overused (01, 06, 09, 11). It is theologically sound and is left to the application and Chinese reviewers.

### Sound in 12; keep

Isa 5 contrasted with the parable (vines vs tenants). The patience of the owner. "Beloved son" tied to 1:11 and 9:7, with the LXX Gen 22 note properly hedged. "Last of all" with Heb 1:1-2. Rom 11:1 guarding against supersession. Both ends of πλανᾶσθε framing 12:24-27. ἐπὶ τοῦ βάτου explained, with the hedged 2:26 cross-reference. The Shema placed before the command, and Bauckham stated accurately. "Not far is not yet inside", with Rom 3:20, and the step named as turning to Jesus himself. The safeguarding line on 12:38-40, balanced with faithful elders. The widow pointer that bars pressing the poor. The ending on 12:6 as assigned, with the gospel plain: "through the son's death, God gives the inheritance freely to all who take refuge in him."

---

## 13.md

### 13-M1 (must-fix). Kenotic Christology misstated

**Location:** 深读 13:32-37 point 1, paragraph after the list. 「因为腓立比书2:7的「虚己」是「取了奴仆的形象」，不是不再是神。」 / "because the "emptying" of Philippians 2:7 is "taking the form of a servant," not ceasing to be God."

**Problem:** Kenoticists (Thomasius, Gess and later writers) do not say the Son ceased to be God. They say he laid aside "relative" attributes while remaining God. The rebuttal as written knocks down a position they do not hold. The real orthodox objection is that Phil 2:7 explains the emptying by an addition (taking the servant's form), not a subtraction, and that God's attributes cannot be separated from God himself (simplicity, immutability).

**Fix (about +60 bytes each):**
- zh: 「现代的虚己论认为子道成肉身时放下了全知等神的属性；历代正统神学（包括改革宗）大多不接受，因为腓立比书2:7用「取了奴仆的形象」来解释「虚己」：子是加上了人性，不是减去了神的属性，神的属性也不能和神自己分开。」
- en: "Modern kenotic Christology holds that in the incarnation the Son laid aside divine attributes such as omniscience; historic orthodox theology, including the Reformed, has mostly rejected it, because Philippians 2:7 explains the "emptying" as "taking the form of a servant": the Son added a human nature; he did not subtract divine attributes, which cannot be separated from God himself."

### 13-S1 (should-fix). The AD 70 reading leaves out its main difficulty

**Location:** 深读 13:14-23 point 3, second bullet. 「约瑟夫在第六卷记载，圣殿焚毁以后，罗马兵丁把军旗立在殿院里，向军旗献祭。路加写的是「耶路撒冷被兵围困」（路21:20）……」 / "in book 6 Josephus records that after the temple burned … (Luke 21:20) …"

**Problem:** 13:14-18 commands flight when the abomination is seen. Once the standards stood in a burnt temple, flight was impossible, which is the standard objection to taking *War* 6.316 by itself. The bullet also mixes the post-burning standards with Luke's siege, which came before them. As written, the AD 70 option is presented more neatly than the text allows, while the other options are given evenly.

**Fix (add at the end of the bullet; about +150 bytes each):**
- zh: 「也有人指出，军旗立在已焚毁的殿里时，再逃已经来不及了；所以持这看法的人，多把它看作从罗马军队围城到毁殿的整个过程。」
- en: "Others point out that once the standards stood in the burnt temple it was too late to flee; so those who hold this view usually take it of the whole Roman advance, from the siege to the destruction."
- Offset: 深读 13:1-13 point 4. Drop 「今天仍有信徒因信主被家人赶出家门，主早已说过。」 / "Believers today are still driven from home for following Christ; the Lord said so beforehand." The meditation does not depend on it.

### 13-C1 (consider). "Willingly did not know"

**Location:** 深读 13:32-37 point 1, first bullet, last sentence. 「同一位子，在他所取的人性里，甘心不知道父没有指定他在地上知道的事。」 / "the one Son, in the human nature he assumed, willingly did not know what the Father had not appointed him to know on earth."

"Willingly did not know" can sound like a chosen act of not-knowing, which edges toward either the Augustinian "does not make known" reading or kenosis. The willingness belongs to accepting the limits of his human nature. Fix: zh 「同一位子，在他所取的人性里真实地不知道，并且甘心接受这个限度，不去知道父没有指定他在地上知道的事。」; en "the one Son, in the human nature he assumed, truly did not know, and willingly accepted that limit, not knowing what the Father had not appointed him to know on earth."

### 13-C2 (consider). John 21:17 as the proof of divine omniscience

**Location:** same bullet. 「按神性说，子与父同质，彼得说「主啊，你是无所不知的」（约21:17）」 / "As God, the Son shares the Father's being, and Peter can say, 'Lord, you know everything' (John 21:17)".

Peter speaks of the risen Lord's knowledge of his heart. That is a fair supporting text but a thin proof of the divine nature. John 2:24-25 ("he knew all people … he himself knew what was in man") is closer to the point. Optional: replace with or add 「（参约2:24-25）」 / "(see John 2:24-25)".

### 13-C3 (consider). The meditation's evening failure is John's, not Mark's

**Location:** 默想 / Meditation, paragraph 6. 「晚上，同桌吃饭的犹大去出卖主」 / "In the evening, Judas, who ate at the same table, went to betray the Lord."

Mark never narrates Judas leaving the meal (John 13:30). In Mark, Judas next appears in Gethsemane (14:43). Mark's evening note is Jesus' announcement at table (14:18-20). Fix: zh 「晚上，主在席上说，同他吃饭的人中有一个要卖他」; en "In the evening, at the table, the Lord said that one who was eating with him would betray him". Related: in 深读 point 4 Mark does not name "midnight". "Many interpreters" is the right hedge. Optionally add 「（马可没有点明半夜，客西马尼那段在夜里）」 / "(Mark does not name midnight; Gethsemane is in the night)".

### 13-C4 (consider). Masculine participle: Matthew contrast

**Location:** 深读 13:14-23 point 2. If space allows, add 「（马太福音24:15用的是中性）」 / "(Matthew 24:15 has the neuter)". This shows the masculine is Mark's choice. The full book name resolves to 太24:15 at build, so there is no linking trap.

### 13-C5 (consider). Tacitus citation

**Location:** 深读 13:1-13 point 3. Optionally add 「（《编年史》15.44）」 / "(*Annals* 15.44)" after 「供出了许多人」 / "informed on many others", with a period as the house style requires. Mark 08 already cites it, so this is optional.

### 13-C6 (consider). Exod 12:42 typology

**Location:** 默想 paragraph 8. 「一千多年以后，在同一个节期的夜里，神的儿子醒着守了一整夜……」 / "More than a thousand years later … the Son of God kept watch the whole night through".

The reading of 「守望的夜」 is right (*lel shimmurim*). Applying it to Christ is typology, not exegesis of Exodus, and is acceptable in a meditation. If the application reviewer wants a lighter touch, begin with 「我们可以说，」 / "We might say that".

### Sound in 13; keep

βλέπετε through the discourse (13:5, 9, 23, 33), checked. ὠδῖνες as birth pains with Rom 8:22. δεῖ in 13:10 tied to 8:31. The Daniel and 1 Maccabees background, accurate. Four options on 13:14 with named representatives and symmetric labels (apart from 13-S1). Deut 30:4 and Zech 2:6 showing the Son of Man doing the LORD's gathering. Isa 40:8 with 13:31. The Carson point on 13:4 / 13:30 / 13:32, accurately summarized. On 13:32: one person and two natures, Athanasius, Calvin and Augustine correctly attributed, and the four Chalcedonian adverbs rendered correctly. The Trinity line. Acts 1:7 against date-setting. The Roman four watches (6:48) mapped onto 14:17, 14:37-41, 14:72 and 15:1. 16:7 left to the 深读. In the meditation: tiredness is not sin, a word about rest days owed by the employer, real fault owned and confessed to the injured man, and substitution stated plainly ("the judgment they deserved, he bore in their place"). The ending is the assigned one, with no Gethsemane cup.

---

## zh/en agreement

Both chapters match section by section. No claim is in one language and missing from the other. The fixes above are given in both languages.

## Size

Net changes if all must-fix and should-fix items are applied with the suggested offsets: 12 about +100 bytes per language, 13 about +60. Both stay near 35.7 KB.

## Verdict

- **12:** ready after must-fix items (12-M1; should-fix 12-S1, 12-S2 recommended before publishing).
- **13:** ready after must-fix items (13-M1; should-fix 13-S1 recommended before publishing).

## Applied (reviser)

Applied in both languages. Sizes after revision: 12 = 35.8 KB, 13 = 35.8 KB.

**12**
- 12-M1: Shen now agrees that "Jesus is the Son of God who died on the cross for sinners".
- 12-S1:
  - The meditation now says "led out and crucified".
  - The Matthew/Luke order and Heb 13:12 「在城门外受苦」 were added to 深读 point 4.
  - The 11:9 Hosanna sentence was dropped as the offset.
- 12-S2: the reviewer's Ps 110 sentence replaces the old hedge. The "See further Luke 20" pointer was dropped.
- 12-C1 and 12-C2: applied.
- 12-C4: the 「不必先……才」 shape is replaced by 「他的血足以洗净，连这十年的拖延也包括在内」 / "these ten years of delay included".
- 12-C3: no change needed.
- Further trims to offset the additions:
  - Mark's "they marveled" line and the Tertullian sentence (Luke 20 pointer kept).
  - The explanation that Scripture then had no chapter divisions.
  - The gloss on the word Shema.

**13**
- 13-M1: the reviewer's kenosis wording is applied. It now says "divine attributes" and "added, not subtracted; attributes inseparable from God".
- 13-S1: the flight objection was added to the AD 70 bullet. The "driven from home" line was dropped as the offset.
- 13-C1: applied ("truly did not know, and willingly accepted that limit").
- 13-C2: John 21:17 is replaced by John 2:25 「他知道人心里所存的」.
- 13-C3: the evening failure is now the Lord's announcement at table.
- 13-C4: applied ("Matthew 24:15 has the neuter").
- Not applied:
  - 13-C5: Mark 08 already cites Tacitus.
  - 13-C6: left to the application reviewer.
  - The optional midnight note in point 4: left out for length.
- Small trims elsewhere to offset the additions. "Two days later" now reads "two days after this discourse".

**Checks**
- check_cuv_quotes.py: only meditation dialogue is flagged.
- The build and 37 tests pass.
- plans/books.json was restored after the build.

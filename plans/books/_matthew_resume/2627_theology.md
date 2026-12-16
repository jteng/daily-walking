# Matthew 26–27 theology review

**Files:**
- /home/user/daily-walking/plans/books/matthew/26.md
- /home/user/daily-walking/plans/books/matthew/27.md

Both reviewed at ff78027. Neither file has changed since then; HEAD is now 30801ea. I edited no files.

## Checks run

- **CUV quote check (`scripts/check_cuv_quotes.py`):** every Scripture quote matches the CUV. The only flags are the meditations' dialogue, the prayer in 26, and the school documents in 27.
- **ESV quotes:** I checked every quoted English string against EnglishESVBible.xml. No real mismatches.
- **Cross-references (`bible_lookup.py`), all verified:**
  - Zech 11:12-13 and 13:7; Exod 21:32
  - Mark 14:4, 24, 25 and 62; John 12:4, 18:28 and 19:14; 1 Cor 5:7
  - Matt 28:7, 10 and 16; Isa 53:7 and 53:9; Dan 7:13; Rom 13:4; 1 Tim 6:13
  - Matt 20:13, 21:29, 21:32 and 22:12; 2 Cor 7:10; Acts 1:18-19
  - Jer 18:2-3, 19:1-2 and 19:11, 32:6-9; Mark 1:2-3
  - Deut 21:6-7; 2 Sam 1:16; Josh 2:19; Acts 4:27, 3:17 and 5:28; Matt 23:35-36
  - Ps 69:21, 22:8 and 22:1; Matt 4:3 and 4:6
  - Luke 23:46; John 19:30 and 10:18
  - Ezek 37:12-13; Dan 12:2; 1 Cor 15:20; Heb 9:14; Matt 27:65
- **2 Sam 1:16:** I looked it up, since the drafter had not. It is the right formula: "Your blood be on your head" (CUV 「你流人血的罪归到自己的头上」). Josh 2:19 is closer still (see C9).
- **Reference linking (`add_book_to_refs`):** I listed every link that is not to Matthew. Each resolves to the correct book. There are no wrong-book traps.
- **Cross-referenced study chapters:** all exist (mark/14, mark/15, luke/22, luke/23, hebrews/05, 1corinthians/10, 1corinthians/11, acts/01).
- **Consistency with other chapters:**
  - On Passover chronology, 26 matches mark/14 (Carson; Jaubert).
  - On Judas's death, 27 matches acts/01, though acts/01 names no scholars.
  - On ἑταῖρε, 26 and 22 say 「辜负了好意」 while 20.md says 「做错了的人…带着警告」. These fit together, but see C5.
- **Build and tests:** the build ran (580 pages, 290 entries) and 38 tests passed. I restored with `git checkout -- plans/books.json study sitemap.xml && git clean -fdq study`, and the working tree is clean.

## Must-fix

### M1. 27.md, 深读 27:1-10 §5, second explanation of "why Jeremiah"

- **zh:** 「这个说法需要查证。」
- **en:** "This needs checking."

**Problem:** The drafter's note-to-self is still in the published text. The claim itself is correct. b. Baba Batra 14b gives the order of the Prophets as "Joshua, Judges, Samuel, Kings, Jeremiah, Ezekiel, Isaiah and the Twelve", so Jeremiah does head the Latter Prophets. Using that order to explain Matt 27:9 is an old proposal; I believe John Lightfoot's *Horae Hebraicae* is the classic source, but verify before naming him.

**Fix:** Delete both sentences. Optionally add 「这是较早就有人提出的解释，接受的人不多」 / "an old proposal that has few followers today."

## Should-fix

### S1. 27.md, §5: the "slip" view is listed without evaluation

- **zh:** 「笔误：有人认为是作者或早期抄写者的记忆错误。」
- **en:** "A slip: some think the author or an early copyist misremembered."

**Problem:** The three views are set side by side as equals, and two different claims are run together:
- A copyist's error has no manuscript support. Metzger judges Ἰερεμίου "firmly established" and the variants to be later corrections, as the next sentence already says.
- An authorial error is not compatible with the truthfulness of Scripture. For a series with a high view of Scripture, the reader should be told this, and told which view evangelical exegetes generally take.

**Fix:**
- zh: 「有人认为是作者记错了；但抄本证据支持「耶利米」是原文，而相信圣经无误的释经者大多采用第一种解释。」
- en: "Some think the author misremembered; but the manuscripts support 'Jeremiah' as original, and interpreters who hold to Scripture's truthfulness generally take the first explanation."

Optional: the variants include "Isaiah" as well as "Zechariah" and omission.

### S2. 27.md, §4: attributing the harmonization to Augustine

- **zh:** 「奥古斯丁、卡森、布洛姆伯格等这样理解。」
- **en:** "Augustine, Carson, Blomberg and others read it this way."

**Problem:**
- I cannot confirm that Augustine held the hanging-then-falling harmonization, and the drafter did not source it. Augustine's *De consensu* 3.7 is about the Jeremiah question, not Judas's death.
- acts/01 names no one here.
- Carson's support for the harmonization is something I am fairly confident of, but not certain; Blomberg I am confident of.

**Fix:** Drop Augustine unless a citation is found.
- zh: 「许多福音派解经家（如布洛姆伯格）这样理解」
- en: "many evangelical interpreters (e.g. Blomberg) read it this way"

### S3. 27.md, 27:25: a major interpretation is missing

**Problem:** The section is careful and good. But it leaves out a widely held reading that also limits the verse's reach. Matthew has prepared for this cry at 23:35-36: "on you may come all the righteous blood… all these things will come upon this generation." Many commentators therefore read "and on our children" as fulfilled in the judgment of AD 70 on that generation, not as a curse on later generations. This strengthens the section's point against anti-Jewish misuse.

**Fix:** Add to the first bullet.
- zh: 「不少解经家把这句话和23:35-36「这一切的罪都要归到这世代了」连起来读，认为它指向主后70年临到那一代的审判，而不是世世代代的咒诅。」
- en: "Many commentators read it with 23:35–36, 'all these things will come upon this generation,' and see it fulfilled in the judgment of AD 70 on that generation, not as a curse on every generation."

### S4. 26.md, meditation: Christ's confession "for" Wen, and the atonement left unnamed

- **zh:** 「基督早已在公会面前，为他把该说的话说完了，也把该受的打受完了。」
- **en:** "Christ had long since said before the Council all that needed saying for him, and taken all the blows that needed taking."

**Problem:** The first clause makes Christ's confession a substitute for the disciple's confession. That sits badly with 10:32-33 ("whoever denies me before men, I also will deny"), and readers could hear it as saying that denial costs nothing. What the gospel says is that Christ was struck for the denial and so bore its guilt.

The second clause is right but vague. Neither the meditation nor the prayer names sin or forgiveness, although the chapter's own key text supplies both (26:28). Zech 13:7 itself makes the striking God's act: "Awake, O sword, against my shepherd."

**Fix:**
- zh: 「基督早已在公会面前作了真实的见证，被定了罪；那落在牧人身上的刀，是为温弟兄的不认而来的。他的血『为多人流出来，使罪得赦』（26:28）。」
- en: "Christ had already borne true witness before the Council and been condemned; the sword that fell on the shepherd fell for Brother Wen's denial. His blood was 'poured out for many for the forgiveness of sins' (26:28)."

In the prayer, change "so that those who denied you could be owned by you again" to "so that those who denied you could be forgiven and owned by you again" (zh 「好叫不认你的人得蒙赦免，可以被你认回来」).

### S5. 27.md, §1: the lexical point invites an overreading

- **zh:** 「这里译作「后悔」的字，不是马太在3:2、4:17所用「悔改」的那个字」
- **en:** "The word here is not the word for 'repent' that Matthew uses at 3:2 and 4:17"

**Problem:** This is true, but readers will infer that μεταμέλομαι is itself a word for a deficient, merely worldly regret. Matthew uses the same verb positively at 21:29 and 21:32: the son "changed his mind and went", and the leaders "did not afterward change your minds and believe" (CUV 懊悔). The difference lies in where Judas went, which the section rightly goes on to say, not in the word.

**Fix:** Add one clause.
- zh: 「这个字本身不一定是坏的，马太在21:29、32也用它指回转去信」
- en: "the word itself is not necessarily negative; Matthew uses it at 21:29, 32 of a change of mind that led to obedience"

## Consider

### C1. 26.md, §2 "三次祷告" (26:42 and 6:10)

- **zh:** 「这和他教门徒的祷告是同一个句子」

The Greek is identical (γενηθήτω τὸ θέλημά σου), but the CUV renders it differently in the two places (意旨成全 / 旨意行在地上). Write 「原文是同一个句子」 so Chinese readers are not puzzled. The en is fine.

### C2. 26.md, 26:30 Hallel

- **zh:** 「逾越节的筵席通常以诗篇113-118篇作结」
- **en:** "customarily closed with Psalms 113–118"

According to m. Pesahim 10.6-7, a later codification, the Hallel was divided: Ps 113 (or 113–114) was sung before the meal and the rest after it. Better: "closed with the second part of the Hallel (Pss 115–118)" (zh 「以「哈利路」诗篇的后半部（诗115-118）作结」).

### C3. 26.md, §4 "三次不认"

- **en:** "most think himself (as the ESV), some think Jesus"

The scholarly split is closer to even. "Many" is safer than "most" in both languages (多数人 → 许多人).

### C4. 26.md, the 26:57-75 point line

- **en:** "made the good confession"

This echoes 1 Tim 6:13, but that verse refers to Jesus' testimony before Pilate (27:11), not before Caiaphas. Either say "bore true witness" (zh already has 「作了美好见证」; consider 「作了真实的见证」), or move the echo to 27 §1 with the reference (提前6:13).

### C5. 26.md, §2 "朋友"

- **zh:** 「都是对一个辜负了好意的人说的」
- **en:** "each time to someone who has spurned kindness"

This is consistent with 22.md. 20.md phrases it as "said to one in the wrong, with a warning." Both are fine; optionally add 「带着警告」 / "with a note of warning" so the three chapters align.

### C6. 26.md, the passion predictions

- **zh:** 「第四次预言自己受难（16:21；17:22-23；20:18-19）」
- **en:** "the fourth time in Matthew" (same list)

"Fourth" is the standard count of the formal predictions. Since 17:9, 12 and 20:28 also point to his suffering, consider "the fourth formal prediction" (第四次明确预言).

### C7. 27.md, the meditation's voluntary reading of 27:50

- **en:** "Matthew writes that he let go his spirit: his life was not taken by Pilate but given by himself."

Here the meditation states as fact what §2 rightly hedges with "many interpreters think". ἀφίημι with "spirit" or "soul" can simply be an idiom for dying (cf. Gen 35:18 LXX). The theology is true, but it rests on John 10:18 and the "loud voice" more than on the verb.

Suggested: "Matthew writes that he let go his spirit; as he himself said, 'No one takes it from me' (John 10:18)." In zh: 「正如他自己说的：『没有人夺我的命去，是我自己舍的。』」

Also in the meditation, "hung there six hours" (挂在那里六个钟头) depends on Mark 15:25, and John 19:14 complicates it. Matthew gives only the 6th to 9th hour (27:45-46). Suggested: 「挂在那里，直到申初」 / "hung there until the ninth hour".

### C8. 27.md, 27:51-53

- **en:** "John Wenham proposed a full stop after 'The tombs also were opened'"

The ESV already prints a full stop there, so English readers will be puzzled. The substance of Wenham's proposal (*Easter Enigma*) is to read 52b with 53, so that the saints were raised after Jesus' resurrection. Suggested en: "John Wenham proposed reading 'many bodies of the saints… were raised' with 'after his resurrection'". The zh (CUV has a comma there) works as is.

For balance, consider adding why most take the event as history: Matthew sets it among reported events, and the guards "saw the earthquake and what took place" (27:54). The treatment of Licona, Geisler and Mohler is accurate. Licona did publicly say afterwards that he was undecided.

### C9. 27.md, 27:25 formula

- **zh:** 「（参撒下1:16）」

This is verified and apt. Josh 2:19 ("his blood shall be on our head") is the closest formula. Suggested: 「（参书2:19；撒下1:16）」 / "(cf. Josh 2:19; 2 Sam 1:16)". Acts 5:28 also shows the apostles did not treat the cry as a fixed curse.

### C10. 27.md, history of misuse

This section names only Catholic documents and then says Protestants "likewise confess". Honesty would name Protestant guilt as well, for example Luther's 1543 tract *On the Jews and Their Lies*. Suggested:
- zh: 「更正教也有自己的罪，例如路德1543年的反犹著作」
- en: "Protestants have their own guilt, such as Luther's 1543 anti-Jewish tract"

The *Nostra Aetate* §4 and Catechism 597–598 descriptions are accurate.

### C11. 27.md, dreams (27:19)

- **zh:** 「马太福音里神常常藉着梦说话……现在是一个外邦女人」

Matthew does not say this dream came from God, unlike 1:20 and 2:12-22. Hedge it: 「马太没有说这梦从哪里来，但在马太福音里，梦常是神说话的方式」.

### C12. 27.md, Ps 69:21

The ESV's "poison" hides the link to Matthew's "gall". In the en, consider "(LXX 'gall')". The zh 苦胆 already matches.

### C13. 27.md, suicide care line

This is careful and accurate. It does not pronounce on anyone's eternal state, and it commits them to a God "more just and more merciful". Optionally give mainland China's national psychological-assistance number, 12356. Please verify that it is in service before adding it.

### C14. Full-width-comma verse lists

These do not link the later verses:
- 「（耶19:1-2，11）」
- 「（1:20；2:13，19，22）」
- 26 「（28:7，10）」

Use 、.

### C15. 27.md, language parity

The en §2 "The guard" quotes Pilate's 27:65 ("make it as secure as you can") before echoing it. The zh echoes 「尽你们所能的」 without having quoted 27:65. Add 彼拉多说：「你们有看守的兵，去吧！尽你们所能的把守妥当。」（27:65）. Apart from this, zh and en say the same things throughout both chapters.

## 27.md length: suggested cuts in 深读

The file is 36,940 bytes. S1, S3 and S5 add roughly 600 to 700 bytes, so about 1,200 bytes need to come out. Byte counts below cover zh and en together:

1. §4, Papias sentence (zh 「另外，第二世纪的帕皮亚…较晚的传说。」 and the en sentence): about 255.
2. §3 hand-washing, the creed sentence (zh 「后来的教会在信经里每一次都说…正是这个洗了手的人。」 and en "The church has said in its creed… washed his hands."): about 274.
3. 27:54 §4, 「马太说说这话的不只是百夫长一个人，还有「一同看守耶稣的人」。」 and en: about 170.
4. §2 Pilate's wife, 「后来的传统给她起了名字，这不在圣经里。」 and en: about 117.
5. 27:11-26 §1, 「巴拉巴的事见本研读马可福音第15章。」 and en: about 90.
6. M1's "needs checking" sentences: about 48.
7. If more is needed, the Augustine *De consensu* sentence in §5: about 167.

Items 1 to 6 come to about 955 bytes. Adding item 7 gives about 1,120, which with the additions brings the file to roughly 36.3 to 36.4 KB. Measure after the edits are made.

## Answers to the drafter's flagged claims

### Matthew 26

- **(1) Fourth passion prediction:** acceptable. The usual count does not include 17:12; see C6.
- **(2) "Not during the feast":** fine as irony under providence.
- **(3) Zech 11:12-13 and Exod 21:32:** both verified. "Lordly price" as irony is right.
- **(4) Mark's "some", John's Judas, Matthew's "the disciples":** correct (Mark 14:4; John 12:4).
- **(5) Passover chronology:** fair, and consistent with mark/14. Carson (*John*, 1991) does take John 18:28 to refer to the festival meals.
- **(6) Only Judas calls Jesus Rabbi in Matthew:** correct (26:25, 49; compare 23:7-8).
- **(7) 「使罪得赦」 and 「同你们」:** both are absent from Mark 14:24-25, so "Matthew's alone" is correct. The 1:21 link is good.
- **(8) Hallel:** see C2.
- **(9) "I will strike" against Zech 13:7:** correct. The Hebrew has an imperative, and God's sword is the agent. Mark 14:27 also has "I will strike".
- **(10) 26:42 and 6:10:** identical in Greek; see C1.
- **(11) ἑταῖρε:** consistent; see C5.
- **(12) The three views of 26:52:** fair. Augustine's view is right: *Contra Faustum* 22.70 holds that Peter used the sword without lawful authority. So are the Anabaptist and Reformed positions.
- **(13) Isa 53:7:** verified.
- **(14) The adjuration is Matthew-only:** correct (compare Mark 14:61).
- **(15) σὺ εἶπας:** "affirmative with a reserve" is sound. Mark has "I am".
- **(16) Ps 110:1 with Dan 7:13, and 「后来」:** the combination is right, and 「后来」 does translate ἀπ᾽ ἄρτι, "from now on".
- **(17) The "Prophesy!" irony:** fine.
- **(18) Whom Peter cursed:** see C3.
- **(19) Inside and outside, and "good confession":** see C4.
- **Meditation cross:** see S4. Grace comes before the step (worship, then the visit to Qiao).

### Matthew 27

- **(1) μεταμεληθείς:** see S5. 2 Cor 7:10 is verified, and is apt since it uses the same root (ἀμεταμέλητον).
- **(2) Suicide and bereaved-family lines:** careful and accurate.
- **(3) Judas's death:** see S2 on Augustine. The Papias fragment is real; it survives through Apollinaris and describes Judas swollen. It can be cut (length).
- **(4) 27:9:**
  - The sources are correctly cited.
  - b. Baba Batra 14b is confirmed (M1).
  - Metzger is correctly reported.
  - Augustine *De consensu* 3.7 is correct.
  - The composite view is rightly attributed to Carson, France and Blomberg.
  - See S1 on the third view.
- **(5) Dreams:** the references are correct; see C11.
- **(6) Hand-washing and Deut 21:6-7:** correct, and the contrast is well drawn. σὺ ὄψῃ / ὑμεῖς ὄψεσθε is the same verb, so "the same phrase" (27:4, 24) is right.
- **(7) 27:25:**
  - 2 Sam 1:16 is verified.
  - *Nostra Aetate* §4 and Catechism 597–598 are accurate.
  - Acts 4:27 and 3:17 are verified.
  - The section guards well against anti-Jewish misuse; strengthen it with S3, C9 and C10.
- **(8) The reed, Ps 69:21, 4:3, 4:6 and Ps 22:8:**
  - The reed "in his right hand" is Matthew-only; Mark has them striking him with it.
  - "Almost word for word" Ps 22:8 is fair.
- **(9) ἀφῆκεν τὸ πνεῦμα:** hedged properly in §2; see C7 for the meditation. 「气就断了」 is described accurately.
- **(10) 27:51-53:**
  - Balanced.
  - The Wenham, Licona, Geisler and Mohler facts are right.
  - The "caution is needed" sentence protects inerrancy.
  - See C8.
- **(11) Joseph as a rich man, Isa 53:9:** "only Matthew calls him rich" is correct, and "many recall" is suitably hedged.
- **(12) 「预备日的第二天」 and the guard:** the day is the Sabbath, correctly. The guard story is Matthew-only, along with 28:11-15.
- **(13) The meditation:** "her sin Christ had already borne" and Heb 9:14 make the cross plain: substitution and cleansing come before the step. This is better than 26:28 here because of the water and blood contrast.

## Sound and to keep

**26:**
- 26:24, divine plan and human guilt in one sentence, without one lessening the other.
- "Rabbi" against "Lord".
- 「使罪得赦」 tied to 1:21.
- The Zech 13:7 reading of the shepherd struck under God's hand.
- 26:32's promise placed beside the warning.
- The fair three-view treatment of 26:52 and the 26:53-54 conclusion.
- The inside and outside contrast.
- The meditation's order of worship before action.

**27:**
- Judas against Peter: the difference is who returned to the Lord.
- The suicide care lines.
- The Deut 21 contrast and "water washes hands, not hearts".
- The 27:25 section's confession of the church's sin, with the statement that the cry is the crowd's words, not God's curse.
- "Either on us as guilt or poured out for us".
- The 27:51-53 balance.
- The bullying safeguarding paragraph.
- Heb 9:14 in the meditation.

## Verdict

- **26:** ready after should-fix S4. It has no must-fix items.
- **27:** ready after must-fix M1, with S1, S2, S3 and S5 to apply and the length cuts made. It does not need another theology review.

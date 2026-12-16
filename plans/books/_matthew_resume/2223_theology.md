# Matthew 22–23 theology review

**Files:**
- /home/user/daily-walking/plans/books/matthew/22.md
- /home/user/daily-walking/plans/books/matthew/23.md

Both reviewed at commit 6ada0f2. I edited no files.

## Checks run

- **CUV quote check (`scripts/check_cuv_quotes.py`):** the only flags are dialogue and prayers.
  - 22: the client's line and Ji's prayer.
  - 23: 属灵父亲, 灵里不对, 遮盖奉献, and the founder's lines.
  - Every 「」 Scripture quote matches the CUV.
- **`scripts/bible_lookup.py`, CUV and ESV:**
  - All of 22:2-46 and 23:1-39 checked.
  - Cross-references checked: Exod 3:6; Deut 6:5, 6:8; Lev 19:18, 11:4, 11:41; Num 15:38, 19:16; Ps 110:1; Gen 1:27; Isa 52:14, 53:2; Col 1:15, 3:10; Mark 12:34, 12:40; Luke 20:47; Amos 5:21, 24; Mic 6:8; 2 Chr 24:21-22; Zech 1:1; Jer 22:5; Eph 4:11; 1 Cor 4:15; 1 Thess 2:11, 5:12-13; Heb 13:17; 1 Pet 5:2-3; 2 Cor 1:24; Phil 2:6-8; 1 Tim 2:5; Rom 11:26.
  - All match, with one exception: the ESV wording of 23:37 (C5 below).
- **Reference traps (`verse_refs.add_book_to_refs`):**
  - No bare reference is pulled into the wrong book.
  - Full-width-comma lists do not link their second verse (C6).
  - 「关于23:14」 / "About 23:14" is linked to 太23:14, a verse the CUV XML does not have. I checked the frontend in index.html: it only logs a "Verse not found" console warning, and the tooltip returns early when the verse text is empty. So nothing breaks. This is the same pattern as the published 「关于18:11」 in 18.md, so it is acceptable as is.
- **Build and tests:**
  - `build_book_plan.py` built cleanly: 570 pages, 28 books, 285 entries.
  - Tests: 38 passed. One run failed earlier while the coordinator was working in parallel; the rerun was clean.
  - git status afterwards showed no dirty build artifacts from me, only others' work on 21.md. I did not run `git clean`, so as not to remove others' work.

## Flagged claims, answered

### Matthew 22

- **(1) Structure:** fine.
- **(2) 22:7 dating:** fine. The burning of the city is not used to date the Gospel after AD 70.
- **(3) 岔路口 / "main roads":** fine, and suitably hedged ("may be").
- **(5) Garment readings:** fair. "Most" for the "both" reading matches the brief, though see C3.
- **(6) Host-supplied garments:** rightly left without supporting evidence (2 Kgs 10:22 is sometimes cited, but it is thin).
- **(7) ἑταῖρε:** correct at 20:13, 22:12 and 26:50.
- **(8) 22:14:** rightly read as a warning, not a statement about how many are saved.
- **(10) Gen 1:27 echo:** sound. Tertullian already made the coin–image link.
- **(11) Early Christians and Caesar:** sound. Refusing to say "Caesar is Lord" is attested in the Martyrdom of Polycarp 8.2.
- **(12) "Like angels" and Rev 19:7:** fine.
- **(13) Exod 3:6:** see S1.
- **(15) The 613 commandments:** see S2.
- **(16) 总纲 / "hang":** correct. κρέμαται means "hang", and 22:40 is found only in Matthew.
- **(17) Point 5, active and passive obedience:** doctrinally sound.
- **(18) Ps 110:1 as among the most-quoted OT verses in the NT:** fine.
- **Meditation cross:** present, but thin on atonement (S3 and C1).

### Matthew 23

- **(1) Not anti-Jewish:** good. Jesus and his hearers were Jews, the prophets made the same critique, and Qumran is a parallel.
- **(2) Moses' seat:** the Chorazin seat is fine, and its date is disputed. The "insofar as faithful" reading is stated as settled (S4).
- **(3) Phylacteries and tassels:** correct (Deut 6:8; Num 15:38; Matt 9:20).
- **(4) καθηγητής:** correct that the word appears in the NT only at 23:10.
- **(5) Office titles:** balanced. The quotes from Eph 4:11, 1 Cor 4:15 and 1 Thess 2:11 are verified.
- **(6) Eight beatitudes against seven woes:** fine as an observation.
- **(7) The 23:14 note:** accurate. Most early and reliable manuscripts lack the verse, and it is generally thought to be borrowed from Mark 12:40 or Luke 20:47. The quoted CUV wording matches those verses exactly, so it should say where it comes from (C7).
- **(9) Gnat and camel:** see C2.
- **(10) Whitewashed tombs:** fine. Num 19:16 supports it, and the whitewashing custom is attested later in m. Shekalim 1.1.
- **(11) Zechariah:** the three views are fairly set out. 2 Chr 24:21-22 and Zech 1:1 are verified.
- **(12) AD 70:** Josephus *J.W.* 4.334-344 is correctly cited.
- **(13) Jer 22:5:** see C8.
- **(14) "Until" and Rom 11:26:** both views are fairly presented.
- **(15) Spiritual abuse:** strong, and balanced by the section on faithful leaders. 1 Thess 5:12-13, Heb 13:17, 1 Pet 5:2-3 and 2 Cor 1:24 are verified.
- **(16) Mediator phrasing:** see C4.
- **Meditation:** the cross (Phil 2:6-8, one mediator, his blood) comes before the step. The step is not framed as earning. The safeguarding lines (leaving is not rebellion; report abuse) are present.

## Findings (most serious first)

No must-fix items.

### S1. should-fix. 22.md, §2 "The God of the living"

- **zh:** 「神说这话的时候，三位先祖早已去世，神却没有说「我曾是」他们的神。」
- **en:** "When God said it, the patriarchs had long been dead, yet he did not say he "was" their God."

**Problem:** The argument rests on a verb tense. The Hebrew of Exod 3:6 has no verb at all ("I the God of your father…"), and Jesus' argument is covenantal: the living God has bound himself to these men. The tense point is overread, and readers who check the Hebrew will find it does not hold.

**Fix:** Drop the tense clause and keep the covenant point.
- zh: 「神说这话的时候，三位先祖早已去世，神仍称自己是他们的神。神既把自己的名与他们连在一起，死亡就不能断开这约的关系。」
- en: "When God said it, the patriarchs had long been dead, yet he still named himself their God. He had bound his name to them in covenant, and death cannot end that bond."

### S2. should-fix. 22.md, §3 "A lawyer's test"

- **zh:** 「当时的拉比数出律法里有六百一十三条诫命，常讨论哪些重、哪些轻」
- **en:** "The rabbis counted 613 commandments in the Law and debated which were heavy and which light"

**Problem:** This is anachronistic. The count of 613 is first attested in the Babylonian Talmud (b. Makkot 23b, attributed to R. Simlai, 3rd century). Distinguishing heavy and light commandments is attested earlier (e.g. m. Avot 2.1).

**Fix:**
- zh: 「后来的拉比数出律法里有六百一十三条诫命；耶稣的时代，教师们已经在讨论诫命哪些重、哪些轻」
- en: "Later rabbis counted 613 commandments in the Law; already in Jesus' day teachers debated which were heavy and which light"

### S3. should-fix. 22.md, meditation

- **zh:** 「可是神照着自己的形象造人，她的脸、她的身体，先印着的是神的像。」
- **en:** "But God made people in his own image; her face and her body bore God's image first."

**Problem:** As worded, the image of God sounds like physical appearance, as if her face is God's likeness. The imago Dei belongs to the whole person, made to know, reflect and belong to God. It includes the body but is not located in how the face looks. Pastorally, this also risks tying her worth to her face again.

**Fix:**
- zh: 「可是神照着自己的形象造人；她这个人，连同她的脸和身体，先是带着神的像、属于神的。」
- en: "But God made people in his own image; she herself, face and body included, bears God's image first and belongs to him."

### S4. should-fix. 23.md, §1 "Moses' seat"

- **zh:** 「耶稣叫人遵行他们所吩咐的，应当理解为：在他们忠实传讲摩西律法的范围之内。」
- **en:** "Jesus' command to do what they say should be understood as: insofar as they faithfully teach the Law of Moses."

**Problem:** This is the majority reading, and 16:12 and 15:6 support it, but it is presented as settled. Other evangelical readings exist:
- the command is ironic or concessive;
- "Moses' seat" means their custody of reading the Torah aloud, so the command is to obey Scripture as they read it, not their rulings.

**Fix:** Hedge the statement.
- zh: 「许多解经家认为，这应当理解为……；也有人认为这里带着讽刺，或指他们在会堂宣读的摩西律法本身」
- en: "Many take this to mean … ; others read it as irony, or as referring to the Law itself as they read it aloud in the synagogue"

### S5. should-fix (mild). 22.md, meditation cross

- **zh:** 「他在十字架上，被人打、被人吐唾沫，面目全非，是要把那破损的神的形象，在她身上重新造起来。」
- **en:** "On the cross, beaten and spat upon, disfigured, he was remaking in her the broken image of God."

**Problem:** The cross is present, but its purpose is given only as restoring the image. It does not say he bore her sin and guilt. The coordinator asked for the cross to be plain. Add one clause on substitution from the same Servant Song.

**Fix:** Add 「他为我们的过犯受害，为我们的罪孽压伤」（赛53:5）, in English "he was pierced for our transgressions; he was crushed for our iniquities" (Isa 53:5). Then: so that, forgiven, she is renewed in the image (Col 3:10).

Separately, for the application reviewer: "spat upon" is close to the brief's retired "no spitting image" item. Check whether it is intended here.

### C1. consider. 22.md, garment views list

- **en:** "most think the two cannot be separated" (the zh says the same).

**Problem:** "Most" is defensible and matches the brief, but "many" is safer, since the view that the garment is imputed righteousness is also widely held in Reformed exegesis.

**Fix:** Use 「许多人」 / "many".

### C2. consider. 23.md, gnat and camel

- **zh:** 「蠓虫和骆驼都是律法上不洁净的（利11:4，41）」
- **en:** "(Lev 11:4, 41)"

**Problem:** Lev 11:41 is about creatures that swarm on the ground. Lev 11:20-23, on winged swarming insects, fits a gnat better.

**Fix:**
- zh: 「（利11:4、20-23）」
- en: "(Lev 11:4, 20–23)"

This also fixes the comma-linking issue.

### C3. consider. 23.md, overview

- **zh:** 「这是马太福音第五篇大讲论之前的一段严厉的话」
- **en:** "This is a stern word before Matthew's fifth great discourse"

**Problem:** 00.md says the fifth discourse is 「23-25章，或24-25章」. Saying "before" quietly settles that question in favour of 24–25.

**Fix:**
- zh: 「有人把它算作第五篇大讲论的开头，也有人看为讲论之前的序言」
- en: "some count it as the opening of the fifth discourse, others as its prelude"

### C4. consider. 23.md, meditation

- **zh:** 「那个位置，基督已经用自己的血站上去了。」
- **en:** "Christ had already taken that place with his own blood."

**Problem:** The mediator image is right (1 Tim 2:5) but imprecise. Hebrews says Christ entered God's presence by his own blood and lives to intercede.

**Fix:**
- zh: 「基督已经用自己的血进到神面前（来9:12），如今长远活着为她代求（来7:25）。」
- en: "Christ has already entered God's presence by his own blood (Heb 9:12), and he always lives to intercede for her (Heb 7:25)."

### C5. consider. 23.md, en overview and §4

- **en:** "and you were not willing!" (23:37)

**Problem:** This is the ESV 2016 wording. The ESV text in this repo, which the app quotes from, reads "and you would not!"

**Fix:** Match the XML ("and you would not!") in both places, or accept the newer edition knowingly. The zh is correct.

### C6. consider. 23.md, verse lists with full-width commas

- **Locations:**
  - 「（摩5:21，24）」
  - 「（11:28，30）」
  - 「（利11:4，41）」, if kept

**Problem:** These do not link the second verse. The series uses 、.

**Fix:**
- 「（摩5:21、24）」
- 「（11:28、30）」

### C7. consider. 23.md, §2 "关于23:14"

- **zh:** 「说他们「侵吞寡妇的家产，假意作很长的祷告」」

**Problem:** The quoted wording is exactly the CUV of Mark 12:40 and Luke 20:47. Since the verse is absent from this text, cite where the words come from.

**Fix:** Add 「（参可12:40）」 after the quote, and "(cf. Mark 12:40)" in the en if it quotes the words.

### C8. consider. 23.md, §4

- **zh:** 「这让人想起耶利米对王宫的警告（耶22:5）。」

**Problem:** The CUV of Jer 22:5 reads 「这城必变为荒场」, while the ESV has "this house". A Chinese reader who clicks the link sees 城, not the palace. Context (22:1, 22:6) shows the royal house is meant.

**Fix:**
- zh: 「（耶22:1、5）」, optionally adding 「和合本作“这城”」
- en: "(Jer 22:1, 5)"

## Language parity

The zh and en bodies match on every point above. Every finding applies to both languages except C5, which is en only.

## Sound and to keep

**22:**
- The handling of the 22:7 date.
- The ἑταῖρε link across 20:13, 22:12 and 26:50.
- 22:14 read as a warning.
- The coin and Gen 1:27 image reading, plus Polycarp.
- The covenant point that God "bound his name to them".
- κρέμαται and 22:40 being found only in Matthew.
- The section on Christ's active and passive obedience.
- Ps 110:1 and Christ's deity.
- Grace before demand in the meditation: the prayer and the lunch come before the coin is returned.
- The eating-disorder care line, with no shaming of the body.

**23:**
- The section saying the chapter is not anti-Jewish.
- The 23:14 textual note.
- The fair treatment of the three Zechariah views.
- Josephus on the Zechariah son of Baruch killed in the Temple.
- The hen's wings as tears after woe.
- The balanced views of Rom 11:26.
- The spiritual-abuse and faithful-leader sections.
- The meditation's order: the cross and the one mediator before the step, with leaving not framed as rebellion and with reporting abuse included.

## Verdict

- **22:** ready after the should-fix items S1, S2, S3 and S5. None is a must-fix.
- **23:** ready. S4 is recommended; the C items are optional.

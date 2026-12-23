# Book Study — Authoring Workflow

The plan build also renders Chinese and English articles, the Book Study index,
and sitemap from `plans/books.json`. Include `study/` and `sitemap.xml` in the
publication commit. GitHub Pages publishes these when the release reaches `main`.
The **Verify Book Study publication** workflow checks generation and deployed files. To preview the same
articles locally, run `python3 scripts/build_study_pages.py /tmp/book-study-site`
and serve that directory with `python3 -m http.server -d /tmp/book-study-site`.


Every chapter of the Book Study plan goes through the same steps. Do not skip
the review step, and do not publish or merge a chapter that has open
`must-fix` findings.

## Running the workflow in Codex

The same gates apply to the introduction and to every chapter. Claude Code
uses its existing agent definitions and model choices below. Codex uses the
repository roles in `.codex/agents/` with these model and reasoning-effort settings:

| Role | Model | Effort | Responsibility |
| --- | --- | --- | --- |
| book-author | gpt-6.2-astra | medium | Draft and revise both languages |
| theology-reviewer | gpt-6.2-astra | high | Check doctrine, exegesis, references, quotations and parity |
| application-reviewer | gpt-6.2-astra | medium | Evaluate pastoral application |
| chinese-reviewer | gpt-6.2-astra | medium | Review Chinese prose and church usage |
| book-publisher | gpt-6.2-sol | low | Run release checks, build, test, log and commit |

The coordinating session assigns the five roles and merges each publication PR. When
spawning general-purpose agents, pass the role's model and effort explicitly.
Report unavailable settings before substituting a different configuration.
If the runtime cannot select a named role, start a separate general-purpose
agent for each role and have it follow the matching Markdown definition in
`.claude/agents/`. Use the same sequence: theology clearance, then separate
application and Chinese reviews, then the mechanical publisher after revisions.
If independent agents cannot run, stop and report the limitation.

For Codex, the coordinator saves reviewer reports when the review role is
read-only. Verify every quoted excerpt in both languages against its cited
verse in the XML, including partial verses. The CUV checker complements this
check. Pass the quotation evidence and review outcomes to the publisher.

For a partial release, compare the published Book Study entries with the
chapter sources before building. If the checkout contains other drafts, build
from a temporary copy with only previously published sources and the cleared
batch. Check that the generated plan adds only the approved entries. For a
new book, include its `book.json` metadata in the same commit as its first
chapter sources. Apply the release checks to a partial batch when requested.
**Merging.** Open the PR to `main` and merge it yourself without asking (`gh api -X PUT repos/<owner>/<repo>/pulls/<n>/merge`) once the chapters in it have passed all three reviews, the build and tests pass and the push succeeded. This applies to every publication PR, not only a book's release. If the merge is blocked or a check fails, stop and report instead of forcing it. Do not watch or poll the deployment after merging; the **Verify Book Study publication** workflow reports failures.

## 1. Draft

Write `plans/books/<book>/NN.md` (front matter, then `::zh` and `::en`
bodies; format documented at the top of `scripts/build_book_plan.py`).

Each chapter has:

- **本章脉络 / The Shape of the Chapter**: how the chapter divides.
- **3–5 深读 / Going Deeper sections**, each on one verse or short range, with
  numbered points (bold lead-in, then explanation), optionally closing with a
  `> 要点：` / `> The point:` line.
- **默想 / Meditation**: one or two questions.

Meditations have no fixed character or word limit. Prioritize faithful
interpretation, a fully developed personal reflection, natural prose, and a
well-grounded ending on Christ. Add sentences when they deepen the meditation,
clarify the passage, or make its movement to Christ more natural. Let each
reflection find its own length and keep every sentence purposeful.

**Universal, not regional.** The app is in Chinese, but its readers live in many places. From Genesis on (the user's decision after Genesis 00-02):
- Write the meditation as a first-person 我 reflection with no named character (like Philippians 2 and 1 Timothy 5). Build it on a struggle any reader knows (work, worth, loneliness, fear, guilt, grief), not on one Chinese custom, region, dialect or family structure, and end on Christ.
- In the study sections, add a Chinese-cultural comparison (folk religion, 孝道, 八字, 阴阳, 重男轻女 and the like) only where the biblical text itself directly addresses it, and keep it to one sentence. Otherwise leave it out.
- Chinese idiom and church usage stay; the aim is natural Chinese, not local colour.

Quote Scripture from 和合本 (`ChineseSimplifiedBible.xml`) in Chinese and the
ESV (`EnglishESVBible.xml`) in English.

## 2. Independent theological review (required)

Run the `theology-reviewer` agent (`.claude/agents/theology-reviewer.md`) on
the new or changed chapter files. It must be a separate agent from the one
that drafted the chapter, so the review is independent. It reviews as a
Reformed-evangelical scholar in the tradition of D.A. Carson and J.I. Packer:
doctrine, exegesis, facts, background, application, and Chinese/English
parity. It never edits files.

If an agent type isn't registered in the current session, start a
general-purpose agent and tell it to read and follow the matching file in
`.claude/agents/`.

## 3. Application and Chinese-language review (required)

After the theology review passes, run two more independent reviewers on the
chapter. They can run in parallel, and neither may be the agent that drafted
the chapter.

- **`application-reviewer`** (`.claude/agents/application-reviewer.md`):
  pastoral review in the tradition of Tim Keller and John Piper. It reads the
  overview, the 要点 / "The point" lines and the meditations, and checks that
  the application is grace-driven rather than moralistic, centered on Christ,
  aimed at God's glory, and reaches a real reader's heart and life.
- **`chinese-reviewer`** (`.claude/agents/chinese-reviewer.md`): reviews the
  `::zh` body for natural, fluent Chinese (no translationese), consistent
  terms, sound church usage (universal, not regional), and clear calls to repentance and
  faith, with a Reformed evangelical lens in the tradition of Stephen Tong
  (唐崇荣).

Neither reviewer re-checks exegesis or quotations, and neither may change
text inside Scripture quotation marks. If a change alters the meaning of a
sentence, make the matching change in the other language.

## 4. Revise

Apply every `must-fix` and `should-fix` finding from all three reviewers to both languages. For a
`consider` finding, apply it or note why not. If the revisions were large,
run the reviewer again on the changed sections.

Record the outcome in `plans/books/REVIEW_LOG.md`: chapter, date, verdict,
and a one-line summary of what changed. Log each reviewer's pass as its own
row, naming the reviewer (theology, application, Chinese).

## 5. Build and publish

Hand this step to the `book-publisher` agent (`.claude/agents/book-publisher.md`).
It runs on Sonnet and does only mechanical work: the quote check, the build,
the tests, appending the review-log rows you give it, and the commit. It never
edits chapter content, and it stops on any flagged quote or failure.

**Model choice.** Drafting and all three reviewers stay on Opus. A blind A/B test
on 2026-11-11 compared the two models on pre-review drafts of John 10, Acts 5
and Acts 7, scoring each review against the fixes the original reviews made:

| Role | Opus | Sonnet |
|---|---|---|
| Theology | 19/21 | 13/21 |
| Application | 7/8 | 5/8 |
| Chinese | 12/14 | 9/14 |

Sonnet also reported three wrong ESV quotations as verified. That is why
Sonnet is limited to the mechanical steps.

What the publish step runs:

```bash
python scripts/build_book_plan.py   # regenerates plans/books.json
```

Then commit the `.md` sources, `plans/books.json` and the review log entry
together.

Same-book references can be written bare in the sources (「（3:3、5）」, "(3:3, 5)");
the build adds the book name (「约3:3」, "John 3:3") so the app's verse tooltip
recognizes them. A bare reference right after another book's reference in a
list (「（林前9:1；15:8）」) keeps that book. Section headings are left as written.

The reviewers are models applying these teachers' published emphases, not the
people themselves. Before the plan is shared widely, a human reviewer (a
pastor or seminary New Testament teacher) should still read it.

## 6. Planning and pacing a whole book

Lessons from Revelation 6-22, where 17 chapters were drafted and reviewed at
once: about 10 Opus agents running in parallel hit the 5-hour usage limit three
times. Parallel drafters, unable to see each other's work, also repeated
meditation surnames, scenes and endings, and fixing that took extra review
rounds. Running everything in parallel does not lower total usage; it only
spends it faster.

**Plan the book first.** Before drafting, write a book brief (in a temporary
`plans/books/_<book>_resume/` folder) with:
- the shared interpretive framework, name forms and debated points by chapter;
- a meditation assignment for every chapter: theme, pivot text and ending,
  checked against the used lists below (first person, no named character;
  see *Universal, not regional*);
- one running list of meditation themes, pivots and endings, which every
  drafter and reviser reads before writing and adds to after;
- a status table (draft / theology / application / Chinese per chapter) and
  next steps, so a later session can resume.

**Work in batches of about four chapters.** Two drafters write two chapters
each. While one batch is in review, draft the next, so about three to five
agents run at a time. Each batch's drafters read the finished meditations of
the batches before them.

**Publish each batch when it clears all three reviews** (book-publisher:
quote check, build, tests, log rows, commit), so an interruption costs at most
one batch. Keep unreviewed drafts out of the published build (see *Batches*
below). Commit work in progress often; the cloud container can be reclaimed.

**Agents write reports to files.** Reviewers write their full report to the
resume folder and reply with a verdict and counts only; revisers append an
"Applied (reviser)" section. This keeps the coordinating session's context
small over a long run.

**If the usage limit hits,** stopped agents can be resumed with a message once
it resets; the resume notes say which reports are not yet applied. Delete the
resume folder before the release commit.

## Lessons learned (John, Acts, Romans, 1 Corinthians, 2 Corinthians, Galatians, Ephesians, Philippians, Colossians, 1 Thessalonians, 2 Thessalonians, 1 Timothy, 2 Timothy, Titus, Philemon, Hebrews, James, 1 Peter, 2 Peter, 1 John, 2 John, 3 John, Jude, Revelation, Luke, Mark, Matthew, Genesis)

**Tools.**
- `python3 scripts/bible_lookup.py 46:7:1,2` prints CUV | ESV for verses; use it before quoting anything.
- `python3 scripts/check_cuv_quotes.py plans/books/<book>/NN.md` lists 「」 text that is not verbatim CUV. Fix real misquotes. Remove the quote marks from glosses unless they mark a slogan or prayer.
- The CUV uses 「－」 as its dash (「耶和华－你神」). Verses joined in one quote keep the CUV's own punctuation at the boundary.

**References and the build.**
- A bare reference written right after another book's reference inherits that book (「（徒18:8；1:14）」 becomes 徒1:14). Put same-book references first in a list.
- A full Chinese book name before a reference is shortened to its abbreviation at build time (「申命记2:14」 becomes 申2:14), because the tooltip only matches abbreviations. Writing full names in the sources is fine.
- A bare reference right after a character that is also a book abbreviation is read as that book: 「记得11:11」 becomes Ruth (得), 「多5:3」 Titus. Put a non-abbreviation word before bare references (「保罗在11:11说」).
- The tooltip only knows the app's abbreviations: write 1 John as 约一, not 约壹. A bare reference right after another book's reference (「创1:1……1:18」) is read as that book; write 「本章18节」.
- CUV and ESV versification can differ (e.g. Rom 16:23–24). Check the tooltip target.
- Spell names and places as the CUV does (克劳第, 非罗罗古, 基利司布). Write 凯撒 and 凯撒利亚 (CUV XML) to match Acts; Caesarea Philippi is 凯撒利亚·腓立比.

**Lists.** A "- " list may follow its lead-in line directly (no blank line); the build splits the block into a paragraph and a list. Before 2026-11-12 such lists were rendered inline as " - " text.

**Chinese reviewer's recurring flags.** Avoid:
- translationese: 两者, 两个字, 作为…, 以…的身份, 对…来说;
- stacked 的, and several colons in one sentence;
- English apposition and the serial comma (「A、B、和C」);
- 它 chains, and ESV wording or English words inside ::zh;
- quote marks on non-CUV words.

Write 「这个词」, not 「这个字」, for a Greek word. Use 马丁·路德 with U+00B7.

**Theology reviewer.**
- Present debated readings as options. Label every side symmetrically and name representative scholars or traditions (Reformed / Arminian, Calvin / Wesleyan, Catholic Catechism references).
- Mark Greek points as "many take…", not as settled fact.
- State substitution and the ground of justification plainly. Guard the Trinity wherever the Son is said to submit.
- Do not overstate history (temple prostitutes, "Caesar is Lord", Roman adoption). Check every ESV quotation against the XML.

**Application reviewer.**
- Every meditation ends on Christ and grace, not on a task.
- Give the gospel ground before the command.
- Speak to the reader who has failed, not only the one succeeding.
- Avoid stock themes already used. Before drafting, list the meditation themes of the book so far and of the previous book.
- Flag meditations or applications that depend on one culture or region (see *Universal, not regional*).

**Safeguarding wording.** Wherever forgiveness, submission, reconciliation, not suing, or "not avenging yourself" comes up, say:
- reporting abuse or crime to the police or courts is right (Rom 13:4);
- victims need not stay in danger or reconcile with someone unsafe;
- forgiveness does not restore an offender's office or give him access to victims or children;
- the church must not hide abuse to save face (「家丑不可外扬」).

**Batches.** The build reads every `.md` in the book folder. When publishing one batch while later drafts sit in the same folder, move the unreviewed drafts out (e.g. to a scratch folder) for the publish step and put them back afterwards; never move files while a reviewer is reading them. Better: build in a temporary `git worktree` of HEAD with the unreviewed drafts deleted there, copy its `plans/books.json` back, and commit only `books.json` and the review log (used for Hebrews 6-10).

**Release.** When a book is complete:
- bump the version (`index.html` `#app-version` and `APP_SW_VERSION`, `sw.js` `CACHE_NAME`);
- run the tests and a headless check, then push;
- open the PR to `main` and merge it without asking (see *Merging* above).

**Meditation themes already used** (do not repeat):
- *Romans:*
  - ledger of sin; long-unbelieving family member; empty hands;
  - presenting tongue, eyes and phone; rejoicing in God himself;
  - hidden heart sins and confession; the fear list of 8:38–39; fear of not being elect;
  - monuments of zeal; renqing / owing God; vengeance;
  - honest taxes and putting on Christ; the weak/strong meal; prayer answered unexpectedly (Gethsemane);
  - thanking unseen servants.
- *1 Corinthians:*
  - partisanship around leaders; status and education; praying for illumination;
  - fruitless ministry; freedom from others' judgment; mourning over sin and the old leaven;
  - money disputes among believers; pressure to marry (催婚) and worth when single or divorced;
  - being "right" without love, and being known by God; a church reaching people unlike itself.
  - children's success as an idol (望子成龙); feeling too unworthy for the Lord's Supper, eating alone at church;
  - "only useful people matter" and feeling superfluous in the body.
  - loving the hardest person (read 13:4-7 with my name, then with Jesus'); words that once built me up, and "your sins are forgiven" as the source of speech.
  - grief and regret at a believer's death, from "if" (15:19) to "but in fact" (15:20); looking back over the whole letter, ending in a written prayer (Maranatha).
- Non-biblical chapter:verse references (e.g. 《十二使徒遗训》10:6) are linked by the build as same-book references. Write them as 第十章 / "chapter 10" or with a period (10.6).
- *Note:* chs. 7, 10, 11 and 12 all resolve on "I am not lacking / unworthy / superfluous"; vary the shape of later meditations.
- *2 Corinthians:*
  - the curated image and fear of losing face (cracked jar); despair beyond strength and not wanting to trouble others (with a crisis-help line);
  - welcoming back a repentant brother / the one who fell (elder brother, best robe); slow change, inspecting myself vs beholding Christ;
  - aging, fear of becoming a burden (拖累儿女), caring for parents and dementia (ends in a written prayer); labels from the past vs new creation;
  - a heart narrowed by church hurt (lament, safety, rumors); worldly vs godly grief, self-punishment, Peter by the fire;
  - fear of not having enough, giving in poverty; motives for giving (face, bargaining, guilt) ending on 9:15;
  - comparison and the Lord's commendation; divided devotion and "another Jesus" as a protector-deity;
  - living with a thorn that is not removed; self-examination toward assurance, ending on the benediction (13:14).
- *Galatians:*
  - "Christ plus..." as my ticket, ending on 5:1 freedom; regret over hidden or wasted years and a past opposing Christ (set apart before birth);
  - wearing different masks before different groups (Peter at Antioch), going back to the table; feeling cursed (bad fate, 八字, feng shui, "generational curses"), Christ became a curse;
  - relating to God as an employee with a performance review, a father who only checked grades vs Abba; the need to win in group-chat quarrels (5:26), apologizing;
  - weariness in long doing good, letting others carry part of the load, the cross as God's harvest.
- *Ephesians:*
  - a hard life and "every spiritual blessing" (Paul praising in chains, to the praise of his glory); praying for circumstances vs praying for eyes to know God, God's own inheritance;
  - dividing walls in the church (language congregations, generations, politics), praying together before the Father; knowing Christ's love as doctrine only, coming back at once after falling again;
  - speaking the truth in love vs keeping quiet to save face (以和为贵) or bluntness; what I fill my emptiness with at night (phone, drink), filled by Christ's Spirit;
  - the "evil day" as a returning temptation fought alone by willpower, standing in God's own armor (Isa 59), "It is written" (3:12), telling others and praying together.
- *Philippians:*
  - the "first day" of faith (or no datable day) and God completing the work, "Lord, that was you";
  - "for me to live is ____" and what makes death loss, Christ "far better";
  - feeling shortchanged (吃亏) and scorekeeping, Christ the one with the right to say "why me";
  - belonging nowhere (overseas, a lost job title), heavenly citizenship and the transformed body;
  - worries turned into written requests with thanksgiving, the garrison of peace.
- *Colossians:*
  - the ordinary person who brought the gospel (Epaphras) and kept praying, Christ who intercedes more surely (with a line for a messenger who later harmed me);
  - "how large is Jesus in my mind": the lab, office, kitchen and news as if they had nothing to do with him, all things "for him" (1:16-17), ending on reconciliation;
  - the restless search for "something more" (the next conference, method, breakthrough), "filled in him" (2:10) as rest;
  - a hidden, unseen life (caregiving, a back kitchen, hidden bitterness), "Christ who is your life" (3:3-4);
  - past conversations about faith with an unbeliever (silence, arguing, not listening), asking someone to pray, Christ's patience with me as an outsider, "Grace be with you" (4:18).
- *1 Thessalonians:*
  - dry Bible reading, reading without waiting for feelings, the word "at work" (2:13) because of the Word made flesh;
  - the idols I still turn back to for peace (they demand payment first), Jesus "who delivers us" while my back was turned (1:9-10);
  - giving people verses but not myself (too busy), one safe person to step toward, Christ "gave himself for me" (2:8);
  - faith shaken by suffering and hidden for shame, Jesus praying for Peter, the Lord who establishes the heart (3:3, 13);
  - comforting a grieving friend "with these words": words for Martha, tears with Mary, then "Lazarus, come out" (4:18; John 11);
  - fear of the day of the Lord and of being left behind, for the reader unsure they belong to Christ too, "he died for us" and "he will surely do it" (5:9-10, 24).
- *2 Thessalonians:*
  - being "in the know" about end-time claims and timetables, waiting for a person not a date (2:1, 2:16);
  - a list of abandoned good resolves, fulfilled "by his power" for his name's glory and according to grace (1:11-12);
  - loving the truth vs what I want to hear, the truth about myself I keep refusing to hear, "if the Son sets you free" (2:10; John 8:36);
  - writing off a fellow believer as an enemy, the risen Lord's "go and tell my brothers" (Matt 28:10; Heb 2:11), grace "with you all" (3:18).
- *1 Timothy:*
  - staying in a hard place when the trusted leader moves on (Timothy left at Ephesus), Christ who could have come down from the cross and stayed, with a word for one who already left;
  - the shape of my testimony: Christ's perfect patience, not my improvement (1:16), for the "too ordinary" and the "too dark" past, ending on the 1:17 doxology;
  - 找关系 / needing a go-between or a gift before God will hear, the one Mediator who is himself the gift, sent by "God our Savior" (2:3-6);
  - godliness as a checklist of habits vs the person in the 3:16 hymn, reading the six lines and choosing one;
  - being despised for youth / despising the young out of seniority, Christ despised in Nazareth (Mark 6:3; Isa 53:3), progress as his work;
  - the lonely widow whose prayer feels empty, Anna waiting and seeing Christ (Luke 2:36-38), Jesus making a home for his mother (John 19:26-27; Ps 68:6);
  - the number that keeps moving (salary, savings, flat), Christ who went out with nothing (John 19:23-24), God my portion (Ps 73:25-26; Heb 13:5).
- *2 Timothy:*
  - entrusting what I refuse to let go (children, health, wasted service, my own death) to the One who "is able to guard" (1:12), not because my faith is big;
  - Onesiphorus searching for the one in "chains" everyone stopped visiting, the lost sheep found (Luke 15:4-5; 19:10), with a safeguarding line for offenders;
  - despair over church decline and children leaving, "the word of God is not bound" because Christ is risen (2:8-9), with a line for the parent who feels they failed;
  - called unfilial at a funeral or ostracized at work, self-caused suffering separated out, ending on 1 Pet 4:14;
  - no one came at my hour of need, "but the Lord stood by me" (4:16-17), the forsaken Christ (Matt 27:46), "the Lord has not charged it against me", ending on the 4:18 doxology.
- *Titus:*
  - broken promises (a father's weekend, "I will always love you", a boss, a friend's loan) and my own, "God, who never lies" (1:2), forgiveness for my broken word, every promise Yes in Christ (2 Cor 1:20);
  - the sins my own culture treats as normal (inflated CVs, pressing drink, looking down on outsiders, polite untruths), "this testimony is true", Cretans at Pentecost (Acts 2:11), the Lamb's blood from every tribe (Rev 5:9);
  - what I wait for each day (weekend, payday, exams, the mortgage, retirement) vs the blessed hope, the great God who gave himself for us (2:13-14);
  - looking down on unbelievers, the Pharisee's prayer (Luke 18:11), "we ourselves were once" (3:3-5), mercy not withdrawn for tomorrow's pride, heirs together (3:7).
- *Philemon:*
  - a relationship I am afraid to go back to (a wronged family member, an unpaid loan, a church let down), "charge that to my account" (1:18-19), the Father who sent the Son to pay, with a line for the closed road back;
  - the person I find hard to "receive" (gossiping coworker, hurtful church member), being Onesimus before God first, received "in the Beloved" (Eph 1:6), with a safety line.
- *Hebrews:*
  - 00-05: see the Hebrews note under *Watch in later books* (Son who speaks, drifting, Gethsemane tears, rest, the dull hearer);
  - Abraham's long wait and a promise I'm tired of believing, God's oath "for the heirs" (6:17), ending on the anchor held in his hands (6);
  - spiritual carers who died, retired, moved or fell, Christ's permanent priesthood (7:23-25), with a safeguarding line, ending on the Ps 110:4 oath (7);
  - second-hand faith, alone in a strange city, God's repeated "I will" and the one Mediator (8);
  - serving harder at church as penance for an old wrong ("dead works"), restitution as the freedom of the forgiven (Matt 5:23-24), ending on 9:28 (9);
  - drifting from gathering after the pandemic livestream or out of shame, 10:26 answered for the one away for years, the bread and cup, one gentle step (10);
  - prayers not answered in my lifetime, God promised the city, the departed prayer partner (12:23), ending on 11:16 (11);
  - hardship read as 报应, a father who hit in anger named as wrong, LXX Isa 53:5 / Heb 12 "discipline", thanksgiving at Zion (12);
  - the unchanging Christ among changing leaders and my own faith, staying inside the camp for face, the raised great Shepherd, ending on the 13:20-21 doxology (13).
- *James:*
  - reading James as a medical report of failures, the brother who did not believe found by the risen Lord (1 Cor 15:7, no rebuke recorded), ending in adoration of "the Lord of glory" (2:1) (00);
  - blaming my sin on others, circumstances or "how God made me" (Adam, Gen 3:12), the two births (1:15, 18), the sinless Christ who took my sin, with a line for those truly sinned against, ending on the unchanging Father of lights (01);
  - partiality at the church door, wedding seating and small group, the man in filthy garments (Zech 3:3-4), the Lord who took the lowest place saying "Friend, move up higher" (Luke 14:10) (02);
  - sharp words at the family dinner table, "Father, forgive them" and 1 Pet 2:22-24, a line for one wounded by such words as a child, the renewed mouth that blesses God and his image-bearers, ending on Pentecost's "mighty works of God" (03);
  - putting off the good I know to do as if tomorrow were mine (4:13-17), Christ who never put off his Father's will (John 4:34; 10:18), new-morning mercies (Lam 3:22-23), ending "I do not know tomorrow, but I know you" (Ps 31:15) (04);
  - feeling my prayers do not count because I am not "righteous", Elijah under the broom tree (1 Kgs 19:4-5), praying in the Son's name, ending in adoration of 5:11 and waiting on the God of the early and late rain (05).
- *After James:* 4:6 "he gives more grace" and 「我的罪很多，他的恩典更多」 are used in James 00; 1 Cor 15:7 (James found by the risen Lord) is 00's scene; Luke 14:10 "Friend, move up higher" ends James 02; Pentecost's "tongues as of fire" against the tongue "set on fire by hell" is James 03's; Lam 3:22-23 ends James 04; Christ's intercession (1 John 2:1) was cut from James 05 to avoid Hebrews 05. Avoid exam/grade images (medical report used in James 00). In ::zh write 天特会议 / 第六会期, 《天特会议决议的解毒剂》 and Calvin's line 「叫人称义的只是信心，但叫人称义的信心不是孤单的」; write 交账 (not 交帐); 英王钦定本 (KJV), 英文标准版 (ESV). The CUV makes "the spirit" the subject of James 4:5 (a question): do not say it follows the ESV. James 5:20 in the CUV has no comma before 便是.
- *1 Peter:*
  - Peter's "Far be it from you" (Matt 16:22) against the cross that saved him, "What am I saying 'far be it' about?", ending on seeing the One we love unseen (1:8) (00);
  - inherited family ways (no apology, cold silence, 报喜不报忧) as "futile ways inherited from your forefathers", already ransomed, ending on the Lamb and 1:21 (01);
  - the pew-sitter who keeps faith inside the church, priesthood as mercy and an open door (2:10; 2:24-25), ending in adoration of the living stone (02);
  - delaying baptism under family pressure ("baptized means abandoning your ancestors"), the price he paid "to bring us to God" (3:18), safety and infant-baptism lines, a prayer that admits fear (03);
  - a grievance kept and retold, Ham vs Shem and Japheth (Gen 9:22-23), God clothing the first sinners (Gen 3:21), standing together clothed in Christ (Gal 3:27) (04);
  - giving up a ministry or a vow partway, Mark "my son" before "useful", God who "himself" mends torn nets (5:10; Mark 1:19), ending on the mender's hand (05).
- *After 1 Peter:* John 21's breakfast and three questions stay retired (2 Corinthians 7); Peter's denials are named in 1 Peter 00 and 05. Baptism as a meditation theme is 1 Peter 3's; Shem and Japheth (Gen 9:23) and Gen 3:21 are 1 Peter 4's; the torn net and Mark are 1 Peter 5's. Doxology endings remain retired (5:11 kept in the body). Col 3:23 is used in 1 Timothy 6 and 2 Thessalonians 3. In ::zh keep 交帐 inside CUV quotations of 1 Pet 4:5 (prose uses 交账); write 七十士译本 consistently; 凯伦·乔布斯 on first mention. Bare references after another book's reference in the same sentence can be misread: write 彼前5:1 / "1 Pet 5:1" when it follows a Gospel reference. Jobes on 3:19 could not be confirmed; Dalton and Schreiner are named instead.
- *2 Peter:*
  - ranking believers (apostles, preachers, "spiritual" members) and putting myself near the bottom or others behind me, "a faith of equal standing" (1:1) received by Christ's impartial righteousness, Simeon put first (still the Simon who needed grace), Luke 22:31-32, ending with the same Lord welcoming us at the door of the eternal kingdom (1:11) (00);
  - faith gone dull because forgiveness became "an old entry in a file" (1:9), Peter reminding them of the Father's "This is my beloved Son" (1:17), cleansing resting on the Son (Matt 26:28), John 6:37 for the doubter, ending "Rise, and have no fear… Jesus only" (Matt 17:7-8) (01);
  - Lot lingering in a compromise I grieve but don't leave (kickbacks, a wrong relationship, a habit), brought out by the LORD's mercy (Gen 19:16), a line for those trapped in someone else's harm, Zacchaeus's restitution after "I must stay at your house today" (Luke 19:5, 8), Christ judged outside the gate (Heb 13:12), ending on 2:9 "the Lord knows" and "will not leave me in Sodom" (02);
  - "how long?" over injustice and the one who hurt me (Rev 6:10-11), the fig tree "let it alone this year also" (Luke 13:7-9) as the patience that waited for me, Rom 3:25-26 for those who repent and trust, safeguarding with Rom 12:19 (宁可让步 left out) and 13:4, Luke 9:51, ending "the years of his patience included me" (03).
- *After 2 Peter:* Hands-of-Christ endings are now in 1 Peter 05, 2 Peter 00 and 01 (and were cut from 2 Peter 02): vary the ending image. Matt 17:7-8 "Jesus only", John 6:37 (2 Peter 01), Luke 13:6-9, Rev 6:10-11 and Luke 9:51 (2 Peter 03) are used. A faithful-pastor balance (1 Pet 5:2-3; 1 Thess 5:13) belongs wherever false teachers are the topic (2 Peter 2; watch Jude). In ::zh: 包衡 (Bauckham), 道格拉斯·穆尔 / 穆尔 (Moo), 施莱纳, 神化 (*theosis*) with 能 (*energeia*), 托名 for pseudonymity, 阿民念派和卫斯理宗, 亚目拉督派, 协同 (*concursus*, not 同工), CUV 「去世」 for *exodos* (not 出路), 爱席 (Jude 12), 耽延 (3:9). Do not write ESV words in ::zh, even in parentheses. Non-biblical references take a period (《以诺一书》20.2 / *1 Enoch* 20.2), and a bare reference after a Gospel reference in English needs the book name ("(Luke 19:5)"): both broke `test_en_own_book_references_exist`. Jude next: 2 Peter 00 and 02 already cover Jude/2 Peter dependence (Michael Green leans to 2 Peter priority), 2:4 / Jude 6 angels and 1 Enoch (quoting it does not make it Scripture), and Balaam.
- *1 John:*
  - joy drained from a church after a split (2:19), not pinning 2:19 on those who leave today ("perhaps I am the one who left"), bitterness or feeling more faithful as a stayer, ending on Christ's joy (John 17:13) and 1:3 fellowship (00);
  - prayer requests that are never about our own sins, fellowship "through a screen", one trustworthy confidant, full safeguarding (confidence cannot cover abuse), ending on the Samaritan woman "told me all that I ever did" (John 4:29, 39) (01);
  - Scripture always pre-chewed by famous preachers so the word cannot reach me, the anointing every believer already has (2:20, 27), John's touchstone (2:22-24; 4:2), ending on the Anointed One of Luke 4:18 (Acts 2:33) who came for the poor (02);
  - shutting the heart against endless needs (3:17), excuses vs real exhaustion (3:20; Mark 6:31), stopping when exploited is not hardness, Christ who grew tired yet saw and did not look away (Matt 9:36; Luke 7:13), ending on his heart opened at the cross (3:16) (03);
  - a cold, divided love for God and dreading "I love you, Lord", loving God's gifts more than God, Hosea 11:2-4, 8 ("How can I give you up?"), ending on the cords of kindness (04);
  - talking about a brother caught in dishonesty but never praying for him (5:16), discipline, restitution and reporting, Gal 6:1, Samuel's "far be it from me" (1 Sam 12:23), ending on Christ who keeps me (5:18; John 17:15, 20), not on his intercession (05).
- *After 1 John:* John 17:13, John 4:29/39, Luke 4:18, Luke 7:13, Matt 9:36, Mark 6:31, Hos 11, 1 Sam 12:23 and John 17:15/20 are now used in meditations. The 1:4 our/your joy variant, Cerinthus (Irenaeus 1.26.1; bathhouse 3.3.4), the Johannine Comma (Erasmus 1522) and CUV/ESV versification at 2:13-14 and 5:6-8 are covered in 1 John 00, 02 and 05. The 2:2 "whole world" readings are worded in 1 John 2 (阿民念派和卫斯理宗; 假设性普世救赎论, 亚目拉督、达文南; 特定救赎论/限定救赎论, 约翰·欧文; the last two within the Reformed churches). The 3:9 readings are worded in 1 John 3 (habitual, with the 5:16 tense caveat; particular sin, Augustine = sin against love; new nature, Luther; Wesley's "privilege" and 基督徒的完全（完全成圣）). Do not attribute the habitual view to Marshall (unconfirmed) or the sacramental "water and blood" reading to Augustine (unverified). Mark 1:41 has a disputed variant (*orgistheis*): use Matt 20:34 or Luke 7:13 for Jesus' compassion. Write the aorist as 不定过去时 in ::zh, not 过去式. Prose spells 撒玛利亚. Confession traditions are labelled in 1 John 1 (Catholic penance per Trent; Lutheran private confession and absolution; Reformed/evangelical). In ::zh, 「这一节和约翰福音1:1、20:28」 broke `test_zh_references_exist` (read as 约一20:28): repeat the book name before each Gospel reference after 一. For Jude: false teachers again need the faithful-pastor balance; 2 John 10-11 and 3 John (Diotrephes) if 2-3 John follow.
- *2 John:*
  - New Year good-luck wishes vs the future "will be with us" (1:3), the benediction sliding past me, mercy for the one who failed this year, "John does not promise everything as we wish", ending on lifting my head at the benediction (00);
  - a loved one in a group that denies Jesus is the Christ come in the flesh wants a meeting in my home, John 6:66-69 "to whom shall we go?", standing only by mercy (1:3), pastor and police line for high-control groups, ending in hope that they too will have the Father and the Son (1:9) (01).
- *3 John:*
  - I am one of Job's friends, explaining others' suffering (the "not enough faith" slogan), Job 4:7, 16:2, 42:5-8, Isa 53:4-6, 12 (wrong about why he was stricken, not whether), Matt 8:17 with healing at the resurrection, ending on God giving Job himself (00);
  - the Diotrephes in me (a ministry I think of as mine, who may speak in meetings, identity through position), *prōteuō* in Col 1:18, going back to the one I wronged with safety lines, ending on John 3:29-30, the friend of the bridegroom (01).
- *After 2-3 John:* Irenaeus quotes 2 John 11 in AH 1.16.3; AH 3.3.4 (Polycarp/Marcion) quotes Titus 3:10-11, not 2 John. Write 恩斯特·凯斯曼 (as in 2 Corinthians 00), 阿道夫·冯·哈纳克, 《使徒宪典》, 成功神学（健康财富福音）, 属灵虐待, 英文钦定本. 3 John 2 *euodoomai*: argue from the letter form and "as your soul", not the word's root (1 Cor 16:2 uses it of income). Wherever bad leaders are the topic, keep both the four safeguarding points and the faithful-leader balance (3 John 01). John 6:66-69, John 3:29-30, Job 42 and Isa 53:12 are now used in meditations; Isa 53:4-5 is also in Acts 28 and Hebrews 12. 2 John 01 and 3 John 01 both pivot on a disciple's confession from John's Gospel: vary the pivot in Jude.
- *Jude:*
  - cheap grace as 先上车，后补票 (planning to sin tonight and confess tomorrow; online sexual content, a weekend with a boyfriend or girlfriend), Bonhoeffer, 1 Pet 1:19, Rom 5:20 and 6:1-2, Titus 2:11-12, same-sex accountability and a line for the pressured, ending on 1 Cor 6:19-20 (bought, not a ride paid for) and the only Master (00);
  - mercy on a co-worker who says he can no longer trust the Bible (v22 after v21), face as my motive, Mark 9:24, Matt 28:17-20 (doubters stayed on the mountain), not quietly dropping him, ending in hope on 1:24 "blameless... with great joy" without promising he is kept (01).
- *After Jude:* Hegesippus (HE 3.20): Jude's grandsons were poor farmers who later led churches (not "no advantage"). 1 Enoch 1.9 says only "he comes"; Jude supplies "Lord". Jude 24 uses *phylassō*, not *tēreō*. Write 主的兄弟 (not 弟弟) until the three views are given, and follow James 00 for them. A Septuagint psalm number written as "120:3" is read as a same-book reference: write it in words (那里编为第一百二十篇第3节). Matt 28:17-20, Mark 9:24, 1 Cor 6:19-20, Titus 2:11-12 and Rom 5:20 / 6:1-2 are now used in meditations. "Came near" endings (Matt 17:7 in 2 Peter 01) and "the one who said it may have been me" openings (3 John 00, 01) are used: vary both in Revelation.
- *Revelation 00-05:* Book-wide ::zh names: 约翰·华尔伏, 《司可福串注圣经》, 毕尔, 包衡, 大卫·奥尼, 肯尼斯·詹特里, 格兰特·奥斯本 (full name at each chapter's first mention), 乔治·赖德, 安东尼·胡克玛, 威廉·亨德里克森, 罗兰·贝特纳（Loraine Boettner）, 多米田 (not 图密善), 理想派, 历史前千禧年派, 《尼西亚信经》, 本研读 (not 本书, which reads as Revelation itself), 释经者 (not 解经家), 不定过去时 with 现在式. The church-ages reading of chs 2-3 is treated in 01 (§1:9-11); 02 points there. The four schools and four millennial views are set out in 00; later chapters point back rather than repeat. Meditations used: 00 grandmother and 外孙 who each handle the book alone, 1:3 read aloud together, 19:10 / 22:8-9 and 7:14, ending on the morning star (22:16; no later chapter, esp. 22, may end on it); 01 hidden heart sins, John's own envy and ambition (Mark 9:38; 10:37), ending on the keys of Death and Hades (also Hebrews 02: no later chapter, e.g. 20:13-14, ends on them); 02 the church's tired 老黄牛, 1:5 present-tense 「他爱我们」 (its only meditation use; 00 has the 1:5 praise), John 13:1, ending on the tree of life; 03 self-sufficiency (求人不如求己, 不要欠人情), 3:18 gold bought with his payment, Isa 61:10, John 19:23-24, ending on 3:19 (no door / "shut out" endings); 04 illness, war-zone cousin and TV news under the throne, ending on the rainbow (Gen 9:16); 05 a small pressured church that wanted a lion and was given the slain Lamb, 5:12 sung, ending on the Lamb. Three end-times meditations exist (1 Thess 5, 2 Thess 00, Rev 00): do not rebuild them. Eastern Lightning (东方闪电／全能神) is handled in 00 with the pastor/police line; later chapters point back. Files ran ~38-41 KB after cuts; aim nearer 35 KB in the draft.
- *Revelation 06-22:* Add ::zh names: 大卫·齐尔顿 (not 奇尔顿), 约拿单·爱德华兹 (not 乔纳森; 00, 14, 20), 埃利奥特（E. B. Elliott）, 希坡律陀, 维克多利努, 哈尔·林赛, 肯尼斯·詹特里 (full name first, then 詹特里); call 00 导读 / "the Introduction". The recapitulation question is set out once in 06; 08 (trumpets) and 15 (bowls) point back ("导读和第6、8章"). 144,000 in 07 (schools named), 14:1-5 points back; 666/616 and WCF 25.6 (1903 PCUSA revision) in 13; Babylon views in 17, recapped in 18 (with Hendriksen's idealist line); the millennium in 20; conditional immortality as 「有条件不朽论（又称灭绝论）」 in 14, 20 points back; 22:18-19 in 22. Meditations (scenario, name, pivot, ending): 06 老冯 hides a failed business and gambling debts, Gen 3:8-9, Luke 23:30, ends Ps 32:7; 07 老宋 dies of heatstroke on a site, grieving family, 7:15-16, ends 7:17 tears; 08 李阿姨 never prays aloud, incense 8:3, Luke 1:10, ends her prayer in the smoke; 09 老郑 breaks hospital-bed vows (还愿), Luke 19:41-42, Rom 2:4, ends Mark 1:15; 10 林姊妹 tired Sunday-school teacher, bitter scroll, 1 John 1:7, ends 10:6-7 / Col 2:2; 11 小吴 mocked quality inspector and his own compromises, Mark 15:31, ends a written prayer and 11:15; 12 素珍 past abortion and the accuser, John 12:31, Mic 7:19, ends 12:10; 13 小何 job form's 宗教信仰 line, Luke 4:6-8, John 19:15, ends Luke 12:32; 14 赵妈妈 forty years lighting the church stove, Luke 23:42-43, Heb 6:10, ends John 19:30 and rest; 15 黄弟兄 choir tenor mute after his daughter's death, Ps 137:4, Mark 14:26, ends 15:4; 16 小雅 embarrassed by judgment before her roommate, the cup (Mark 14:36), ends John 18:11; 17 方姊妹 church-promoted investment fraud, golden cup, police and widows, ends 17:14; 18 unnamed manager who treats staff as costs, "human souls" (18:13), Exod 3:7, ends "my people" (18:4); 19 unnamed sister's borrowed banquet dress, "it was granted", Matt 22:10-12, ends Cana and Faithful and True; 20 deacon who denounced his father at fourteen, "another book", John 5:24, Heidelberg Q52, ends the Lamb's book of life; 21 秀兰 in a wheelchair, broken family, razed village, Gen 37:4 on the gates, Matt 5:5, ends 21:23-25 no night; 22 小周 cannot pray "Come", dry leader, 22:17 before 22:20, Num 6:25, ends 22:21. Lessons: parallel drafts clashed on surnames (five Chens, two Lius, two Xiulans): keep one name list and grep before naming; they also duplicated scenarios (13's false report repeated 11, its 财神 rite repeated 02; 06's closed factory repeated 04): assign scenarios per chapter and check across the batch. The 30-35 KB target still produced 36-38 KB. ESV has no 12:18 (its 12:17 ends "And he stood on the sand of the sea"): in ::en write "verse 18 in the Chinese Union Version", not "Revelation 12:18" (a test fails). The build reads a bare 1:13 after 「但7:13」 as Daniel: write 启1:13.
- *Luke:* ::zh names (full name at each chapter's first mention): 达雷尔·博克, 霍华德·马歇尔, 乔尔·格林 (always with 乔尔), 约瑟夫·费茨迈尔 then 费茨迈尔, 犹太史家约瑟夫 (never bare 约瑟夫), 理查德·包衡, 洛夫迪·亚历山大 (always with 洛夫迪), 迈克尔·戈尔德 (法勒－戈尔德假说), 马克·古德卡, 肯尼斯·贝利, 约翰·尤达, 约阿希姆·耶利米亚斯, 克莱恩·斯诺德格拉斯, 德里特, 法兰士, 约翰·华尔伏, 巴特·埃尔曼, 约翰·温汉, 迈克尔·利科纳, 阿道夫·于利歇尔, 《密西拿·某某篇》, 《尊主颂》, 《颂主曲》, 路加－使徒行传, 无染原罪, 格革撒; call 00 导读. Debated points: Synoptic problem 00; Quirinius 02; genealogy 03; Plain/Mount 06 (Carson and Bock hold one sermon); 16:1-13 views (Fitzmyer the steward's own commission, Derrett hidden interest, Bailey the master's generosity) and 16:19-31 intermediate state in 16; 17:21 without calling the CUV wrong, 17:34-35 (Walvoord reads "taken" as judgment) in 17; 18:14 with Trent in 18; Olivet views in 21; 22:19b-20, 22:43-44 and 23:34a variants in 22-23; 23:43 in 23; Western omissions in 24. Meditations (character, scene, pivot, ending): 00 老顾 retired bridge engineer's notebook of red-circled problems, 1:1-4, ends Simeon praising before every question is answered; 01 姜姊妹 childless at a full-month banquet (无后为大), 1:50, Hannah, ends Isa 53:10 offspring; 02 小邓 rider delivering ginger tea to his own church on Christmas Eve, 2:8, 2:20, 2 Cor 8:9, ends the manger sign; 03 老曹 subcontractor holding back wages before Spring Festival, 3:12-13, Jas 5:4, ends Jesus in line at the Jordan; 04 谭弟兄 laid-off tester and mortgage, 4:1-3, Rom 5:19, ends a prayer for today's bread; 05 小蔡 Macau croupier's birthday hotpot, Levi's feast, ends the physician who forgives (5:24, 32); 06 姚阿姨's ledger on her daughter-in-law, the levelled formula scoop (6:38), ends 6:35 and the cross; 07 陆弟兄 church-hopper scoring services, 7:32, ends "friend of sinners" and 7:42; 08 小秦 ex-meth user going home, 8:38-39, ends the Lord sent away who rose so tomb-dwellers go home; 09 老钟 and his schizophrenic only son, 9:38-40, ends Rom 8:32; 10 小褚 at a bus-stop fall, 10:29, 2 Cor 5:21, ends the Lord who stopped for him; 11 叶姊妹 at her mother's Ghost Festival altar, amulet, 11:20-22, Col 2:15, ends the stronger one; 12 苏弟兄 and the school-district flat inheritance, 12:13-15, ends the master who serves (12:37); 13 熊弟兄's vigil by his grandfather's coffin, 13:23-29, ends the hen's wings (13:34); 14 范姊妹 and autistic 乐乐, hissed at, 14:21, ends "still there is room"; 15 小崔's lost wedding ring and rage, 15:8-9, Heb 12:2, ends heaven's joy as his; 16 程弟兄 fishing with his half-blind father, 16:29-31, ends the risen Lord; 17 侯弟兄 cured of cancer, never went back to the prayer meeting, 17:15-17, ends at Jesus' feet; 18 老董 head bowed five years over a list, 18:13-14, John 17:1, ends a righteousness not his; 19 小薛 stopped leading Bible study, 19:20-21, ends the King on a borrowed colt; 20 康大伯's 80th birthday and two wives, 20:34-36, Rom 6:9, ends "all live to him"; 21 田长老 and the demolished 1994 church, 21:5-6, ends 21:33; 22 史弟兄 betrayed by his fellowship partner at the studio table, 22:21, 48, 22:27, ends the bread still broken for me; 23 邵弟兄 paying his father's hidden debts, Simon of Cyrene, 23:47, ends the Righteous One bore the cross alone; 24 罗弟兄 and wife walk home after Easter, closed kindergarten, 24:21, 26, ends 24:52 great joy. Lessons: the device "character meets this very chapter in church" was used in 01, 02, 05 and then banned; the step formula 「对他来说，今天这一步也许是：」 repeated (03, 06): vary it; money was the pressure in 02-04 in a row: assign pressures across the batch. Sound-alike surnames (姜/蒋/江, 陆/卢) were renamed before drafting: check by sound. A bare non-biblical reference (Sirach 33:19) is read by the build as Luke: write 第三十三章. Drafts still ran 35-37 KB. The brief's attributions were wrong twice and the drafters right: reviewers check the brief too. Parallel batches with about 4-5 agents still hit the 5-hour limit about once a day, and the uncommitted 18-21 drafts were lost when the container changed: commit WIP often.
- *Mark:* ::zh names and terms (full name at each chapter's first mention): 夹心结构 and 弥赛亚秘密 (no 的, no quote marks), 亚历山大的革利免, 乔尔·马库斯, 威廉·弗雷德, 马丁·凯勒, 格尔德·泰森, 安妮·饶贝尔, 詹姆斯·巴尔, 莫娜·胡克, 威廉·法默, 莫里斯·罗宾逊, 尼古拉斯·伦恩, 约翰·伯根, 七十士译本, 英文钦定本; prose 低加坡里 (CUV) and 推罗, with CUV 泰尔 kept inside quotations; Mishnah titles 《密西拿·许愿篇》, 《密西拿·婚书篇》, 《密西拿·祝福篇》, 《密西拿·离婚书篇》; Ehrman's *Misquoting Jesus* has no Chinese title (「他的一本畅销书」). The CUV XML prints 9:44, 9:46, 11:26 and 16:9-20 but lacks 7:16 and 15:28: say many printed 和合本 editions carry them, without quoting. Debated points: Mark's provenance and date 00 (Marcus and Theissen place it in Syria; Marxsen and Kelber in Galilee); 2:26 Abiathar 02; feedings as doublet (Vincent Taylor) or two events (Lane, Gundry) 08; 9:29 and 9:49 variants 09; 13:14 four readings and 13:32 "nor the Son" (Athanasius, Calvin, Augustine; kenosis answered from Phil 2:7) 13; Passover chronology (Carson; Jaubert) 14; 15:25 vs John 19:14 and 15:34 with Calvin *Inst.* 2.16.10-12 15; the ending (Hooker; Metzger, France, Wright, Gundry; Farmer, Robinson, Lunn, Burgon; only Codex Bobiensis has the shorter ending alone; 16:18 poison has no NT parallel) 16. Meditations (character, scene, pivot, ending): 00 孙奶奶 at a literacy class, 1:1, ends 15:39 in adoration; 01 杨弟兄 the busy preacher, 1:35-38, ends 1:38; 02 胡弟兄 carried after a stroke by four brothers, 2:3-5a, ends 2:10; 03 朱姊妹 always serving, 3:14, ends 3:34; 04 夏弟兄 in a typhoon, 4:38, John 3:16, ends 4:41; 05 杜姊妹's chronic illness and a healing 「大师」, 5:26-28, 33, 15:24, Isa 53:3, ends 5:34; 06 韩姊妹 and left-behind children, 6:37-38, 14:27, ends 6:39 and Ps 23; 07 吕伯伯 going deaf, 7:33-34, 14:65, ends 7:37; 08 潘弟兄's back injury and a healing-meeting promise, 8:24-25, 8:34, the cup of 14:24, ends 8:31; 09 孟姊妹 in the toddlers' room (district library), 9:35-36, Barabbas (15:11, 13), ends 9:37; 10 袁姊妹's postpartum depression (foreign-trade order coordinator), 10:47-51, the cup of 10:38, ends 10:52; 11 梁执事's deacons' meeting and a migrant family's prayer card, 11:15-17, 15:29, ends Isa 56:7; 12 沈老师 philosophy lecturer judging sermons in a notebook, 12:32-34, ends 12:6; 13 万师傅 night guard who dozed, 13:33-37, Exod 12:42, Ps 121:4, ends the coming master who kept watch; 14 魏姊妹's eighty lilies, 14:4-8, ends 14:8; 15 丁弟兄 cardiology head and secret disciple, 15:42-43, Heb 10:19, ends 15:38; 16 贺阿姨 at a 清明 grave, 16:3-4, 1 Cor 15:20, ends 16:6 「你不在坟墓里，你活着」. Lessons: a bare reference after 可/不可/可以/可见/可是 is read as Mark, so 「（玛3:1；参1:2）」 became Malachi 1:2 and a bare 1:16 in a Jonah aside became Mark: write the book. 「本书12:10」 is read as Joshua (书): write （12:10） or 本书第十二章10节 (also fixed in 2 Thessalonians 00). LXX psalm numbers in words (「117:22」 was read as Mark 117:22). Non-biblical references take a period (《密西拿》9.1). The brief misspelled CUV places (低加坡里, 泰尔) and misplaced Marcus and Theissen; reviewers check the brief. An agent's blanket `git checkout plans/books.json` once reverted the publisher's copy, and one publish built from a tree that still held drafts: restore books.json only if your own build changed it, and check the entry count after every publish. Reviewers could not write report files in some runs; the coordinator saved their replies.
- *Matthew:* ::zh names and terms (full name at each chapter's first mention): 克雷格·布鲁姆伯格 (not 布洛姆伯格), 布鲁斯·麦慈格 (not 梅茨格), 约翰·温汉 (not 温汉姆), 阿尔伯特·莫勒, 达雷尔·博克, 罗伯特·冈德里 (not 甘德里), 约翰·华尔伏 (Hebrews 08's 沃尔沃德 is inconsistent), 犹太史家约瑟夫, 《司可福串注圣经》, 英文钦定本, 英文标准版 (never ESV wording inside ::zh), 有条件不朽论（又称灭绝论） with 主张, 三一公式 / 施洗公式 (not 程式), 学校学生申诉委员会, 账 (not 帐); Greek words are 「这个词」, never 「那个字」; one foreign word per section at most (*anti* at 20:28, no Greek letters in ::zh). Meditations (character, scene, pivot, cross entry): 00 高弟兄 second engineer at sea, 1:23, blood; 01 唐伯伯 revising the 族谱, 1:3-6, shame; 02 傅老师 pupil killed at a crossing, 2:16-18, the King on the cross; 03 彭弟兄 camp speaker passed over, 3:11-15; 04 郭师傅 miner with pneumoconiosis, 4:16, darkness and tomb; 05 严阿姨 「您真有福气」, 5:3, poverty and garments; 06 廖姊妹 public prayer, 6:5-9, mockery and forsaken; 07 任弟兄 烂尾楼 mortgage, 7:24-27, waves and rock; 08 雷大爷 leprosy village, 「我肯」, Lev 14; 09 戴姊妹 smoking youths, Hos 6:6, Gen 22:8 and Heb 10:12; 10 莫弟兄 seminary against his parents, 10:32, Gethsemane and 20:28; 11 常大伯 buffalo yoke, 11:29, Isa 53:5; 12 尹姊妹 OCD, 12:21, the Supper and 1 John 3:20; 13 洪老板 pearl wholesaler, 13:44, Heb 12:2; 14 岳弟兄 flood rescuer's trauma, 14:30-33, Rom 5:7-8; 15 霍阿姨 daughter's self-harm, 15:22-28, the torn curtain; 16 段弟兄 breakfast stall, 16:8-16, Rom 8:32; 17 毛师傅 fishing-ban patrolman, 17:27, Gal 4:4-5; 18 龚姊妹 surgical error and the surgeon at church, 18:27, Col 2:14; 19 翁弟兄 stock options, 19:26, Rom 8:3; 20 齐大爷 day labourer, late convert, 20:15, 1 Pet 3:18, ends 「这个东家，不看头发」; 21 金姊妹 pastor's daughter, the yes-son, 21:42, Heb 13:12-13, ends calling her sister's childhood name; 22 季姊妹 beautician and an eating disorder, 22:21, Isa 52:14 and Col 1:15; 23 郝姊妹 属灵父亲 and 遮盖, 23:10, Phil 2:6-8; 24 宁阿姨 retired doctor grown cold, 24:12, 26:50 and 1 John 4:10, ends under the eaves on 24:31; 25 易弟兄 night shelter, 25:34-40, Gal 3:13-14, ends returning washed clothes; 26 温弟兄 laughed along at a banquet, 26:31-32, Zech 13:7 and 26:28, ends a friend throwing him the ball; 27 倪校长 private county school and a bullied pupil's appeal, Pilate's water, 27:50 and Heb 9:14; 28 麦弟兄 electrician at a Central Asian tunnel, 28:18, Rev 5:6, 9 and 28:5, ends on 「那钉十字架的耶稣」. Lessons: the brief's running "retired" list grew with each batch (narrated-recall closes "that day Jesus said"; 算账/记账 as the heart's ledger; 「不必先……才能」; a church member's remark as trigger; parent-to-child admissions; shop-feeding and doorway closes; gift to a poor elder; "the Lord is faithful"; Christ confessing or witnessing "for" us): drafters must read the notes and grep their draft before hand-over. Minor characters stay unnamed: banned surnames (蒋, 周, 马) crept back through them. Medical protagonists or backstory recurred (12, 14, 15, 18, 24): spread occupations across the book. Crisis wording is identical everywhere (hotline + 120; 110 only where others may be harmed); illness steps are disclosure, not willpower; mental illness gets passing care lines after its own chapters. Mainland plausibility: a publicly Christian principal fits a 民办 school, Lanzhou beef noodles are Hui and halal (write 小面馆), overnight shelters register with 街道 and 派出所. Theology repeatedly caught disputed points stated as fact (temple-cleansing chronology, "even most critical scholars accept the empty tomb", πορευθέντες as "as you go"): hedge and name both views. Publishing in pairs from a worktree with later drafts git-rm'd (glob 2[4-8].md; a brace glob did not expand) kept the site gap-free; verify every publish by rebuilding the commit and comparing books.json. Reviewer hand-backs were saved by the coordinator; one extract failed on an unfinalized output file and was saved by hand. The 5-hour limit stopped four agents at once twice: commit WIP before long waits.
- *Genesis 00-02:* The user chose these drafts over an earlier set and asked that meditations not be "too Chinese": Genesis meditations are first-person 我 reflections with no named character (like Philippians 2 and 1 Timothy 5), built on universal struggles and ending on Christ, and the study sections carry no Chinese-cultural notes (阴阳/盘古, 八字/择吉日, 孝道/奉养, 重男轻女 were removed). The Chinese reviewer checks natural Chinese only and does not add local colour. Meditations used: 00 repetitive work and a grievance against God, 1:1, Chesterton's "do it again", John 1:3, Heb 1:3 (the carpenter's hands); 01 measuring worth by usefulness, hurt and hurting, 1:27, Jas 3:9, 2 Cor 4:4-6 with Gen 1:3, Matt 27:9, Col 3:10, ends in adoration; 02 loneliness (single, widowed, far from home, unheard), 2:18 "not good" before sin, the last Adam alone (Matt 26:56), Heb 2:11, Eph 2:19, step: one true sentence to a fellow believer, ends on the two sleeps. 00 and 01 both touch work and usefulness: move away from them from chapter 3. Names: 约翰·柯林斯, 戈登·温汉, 布鲁斯·沃尔特克, 乔尔·巴登, 亨利·布洛谢, 梅雷迪思·克莱恩, 约翰·沃尔顿, 休·罗斯, 肯·汉姆, 彼得·恩斯, 马太·亨利, 安提阿的提阿非罗; 《埃努玛·埃利什》, 《阿特拉哈西斯》. The CUV XML's Gen 2:7 lacks 亚当 at the end (「有灵的活人， 名叫 。」): do not quote that tail.
- *Genesis 03-04:* Meditations used: 03 blame and self-justification, pivot 3:12-13, every excuse true but "I did it" said last and quietest; Adam guilty and defending himself vs Christ innocent and silent (1 Pet 2:24); step: move the quietest words to the front, confess with no "but"; ends in adoration on 3:15 (James 01 also builds on 3:12: do not reuse its excuse list or "pushed onto / took onto" line). 04 nursed anger, pivot 4:6-7, Matt 5:21-22, Heb 12:24 (blood that speaks forgiveness), step: tell God about the anger and name the person, care line for violence, ends on the lifted face of 4:7. Keep 1 Pet 2:22-24 out of later Genesis meditations. Names and terms set: 苏珊·福 (Susan Foh), 克劳斯·韦斯特曼, 亚瑟·平克 (A. W. Pink), 《吉尔伽美什史诗》, 盟约元首说 (not 联邦元首论), 始祖之罪 (not 祖传之罪), 互补派/平等派. Traps: write "Song 7:10" ("Song of Songs 7:10" resolves to Gen 7:10); 1 John is 约一; do not name the ESV in ::zh, cite the Hebrew; Hebrew glosses (活, 抬起来, 亵渎) take no 「」, but rephrase so an unquoted gloss is not misread (活字 reads as movable type).
- *Genesis 05:* Meditation: fear of death; pivot 5:24 (the refrain 「就死了」 broken; Enoch is not a promise to escape death); cross 2 Tim 1:10 (Heb 2:14-15 is the Hebrews 02 pivot and that meditation also uses Rev 1:18, 1 Cor 15:55, wills, "being forgotten" and "pretending not to fear": avoid them); step: walking with God includes telling him the truth, name the fear; care line for the grieving and newly diagnosed (1 Thess 4:13); ending John 14:3. Genealogy gaps: present Green/Warfield and closed-list readers fairly and do not settle it in a 要点. Totals to the flood: MT 1656, LXX 2242, SP 1307. The ESV XML misprints Gen 5:28 (122 for 182): do not quote it. Names: 威廉·亨利·格林, 詹姆斯·乌雪, 《苏美尔王表》; the source theory is 底本说; use 藉着 in prose.
- *Genesis 06:* Meditation: presuming on God's patience, God's quiet taken as consent (Eccl 8:11) and heard instead as invitation; 6:3 with 1 Pet 3:20; Rom 2:4 tied to blessings received; cross 1 Pet 3:18 (Peter's own Noah passage; 1 Peter 03 also uses it, so do not use "when I am ready" delay wording); step: do the postponed thing or say the withheld words (chapters 03-05 all end on telling God something: vary the step); care line for "too late" (2 Cor 6:2); ends on John 10:9 alone (no "standing in the doorway" close). Rev 09 already uses Rom 2:4 and 2 Peter 03 uses 2 Pet 3:9. Facts: LXX and Vulgate read "remain" at 6:3 ("strive" is the KJV tradition); not all Targums take the royal view (Pseudo-Jonathan names fallen angels); the ESV has "painful toil" only at 5:29. Names: 格雷戈里·博伊德, 开放神论, 威廉·邓布雷尔, 全然败坏.
- *Genesis 07:* Meditation: assurance, taking my own spiritual pulse; pivot 7:23 (saved by being in the ark, not by grip; "the ark carried them"); cross 1 Cor 1:30 and Ps 69:1 (NT applies Ps 69 to Christ: John 2:17; Rom 15:3); a doubter unsure of being in Christ is told not to look inward but to come to him now; step: read Isa 43:1-2 aloud when doubt comes; care line: doubt is not unbelief, talk with a pastor; ending John 14:19. Col 3:3 (Colossians 03 pivot) and John 10:28 (Colossians 02, 2 Peter 02, John 10) are taken. Flood extent: global (Whitcomb and Morris popularized flood geology; Price earlier) and regional (Ramm gave it an influential defence, not first), Walton/Longman reserved on universal human death: do not say "all views agree everyone outside the ark died". 7:13 names only the four men. Utnapishtim is made "like the gods". Names: 约翰·惠特科姆, 亨利·莫里斯 (not 利昂·莫里斯), 伯纳德·兰姆, 特伦佩·朗文, 乌特纳比什提姆, 埃亚神, 《创世记洪水》; narration 泛滥, CUV quotes keep 氾滥.
- *Genesis 08:* Meditation: feeling forgotten in a long wait; pivot 8:1 「神记念挪亚」; cross Luke 1:72 (God remembering his covenant in Christ) with Matt 27:46 framed as Jesus praying a lament psalm (now used in 2 Timothy 4 and here: do not use it a third time); step: under Ps 77:9's question write what God has done (Ps 77:11 uses the same verb as 8:1); short care line; ending Isa 49:15-16. Luke 23:42-43 is Revelation 14's centre and Ps 13 is in Matthew 2 and Hebrews 11. Facts: the noisy-humans motive is in Atrahasis, not Gilgamesh; the LXX dates (27th day at 7:11 and 8:4) make the flood exactly one year; 3:17 'arar vs 8:21 qalal; 8:20 is the first altar and burnt offering. Gen 30:22 CUV has 顾念, not 记念. Name: 乌拉尔图.
- *Genesis 09:* 1 Peter 04's meditation already pivots on 9:22-23 (covering shame, with 1 Pet 4:8, Gen 3:21, Gal 3:27): do not reuse it. This meditation: letting my guard down after faithfulness (9:20-21, Ps 30:6), the motive of seeking God mainly to escape trouble; cross Heb 7:26 and 1 John 2:1 (come back in confession and repentance); step: put one concrete safeguard in place; addiction care line; ending 1 Cor 1:8. Heb 12:2 (Luke 15, Matthew 13, 1 Thessalonians 01) and John 19:23-24 (1 Timothy 06, Revelation 03) are taken. Facts: the war-bow reading of the rainbow is not securely Kline's (27:3 is a hunting bow; use 48:22); Bassett and Bergsma/Hahn argue incest with Ham's mother only; Orthodox abstention from blood is canon law (Trullo 67). Names: 弗雷德里克·巴塞特, 约翰·伯格斯玛, 斯科特·哈恩, 保存之约, 东正教 (not 东方正教会).
- *Genesis 10:* Meditation: quiet contempt toward people of another people or language; pivot 10:32; cross John 11:52 kept to its wording (God's scattered children gathered; do not say Christ died for a particular unbelieving neighbour, say he calls him); step: learn a neighbour's name, listen, pray for them by name and for their people; confession placed before the step; ending Rev 7:9-10. Peleg is a root wordplay, not a homophone; do not credit Nimrod with Nineveh when the Asshur reading of 10:11 is presented; no modern-nation identifications (Kittim as 塞浦路斯岛, 古埃及). Names: 爱奥尼亚人, 乌鲁克, 阿卡德, 尼罗河; 工作场所 not 工作单位.
- *Genesis 11:* MT Shem to Terah is nine names (ten only counting Abram, or with the LXX Cainan); Haran is not the first son to die before his father (Abel, Lamech); the ch 5 refrain "and he died" is not on every entry; the southern Ur is the modern majority view, the northern Urfa the older tradition. Meditation: building a name for myself out of fear of being forgotten; pivot 11:4 vs 12:2; cross John 8:50 and John 19:19-20 (the charge in three languages told the truth); John 1:51 added at Jacob's ladder; the God who came down to inspect came down to save; the name is being called God's child (if I repent and trust him); step: one hidden good deed, or let a chance to promote myself pass (Matt 6:3-4 avoided: Matthew 06 pivots on 6:5-6); ending Rev 3:12. Names: 埃特曼安基, 伦纳德·伍利, 赛勒斯·戈登; 辅音 not 子音; 神看见的危险, not 神担心.
- *Genesis 12:* 12:16 says "many" camels; the camel argument is older critics', not Thompson/Van Seters (customs, Nuzi); Gal 3:16's wording matches 13:15 and 17:8 more than 12:7; 12:6 can be a later note under Mosaic authorship (point to the Introduction); the Introduction does not cover patriarchal historicity, so ch 12 has its own paragraph. Gal 3:14 (Galatians 03 pivot), John 14:6 (2 Thessalonians 02) and Matt 27:42 (Mark 00, Revelation 11) are taken. Meditation: fear driving half-truths; pivot 12:13; Prov 29:25; cross Matt 26:63-64 (keep his truthful answer and his dying for me as two acts, not a martyr for honesty); name the cost of truth; step: tell the rest of one half-truth, in full (not "without excuses", used in 03 and 10); care line for anyone pressured into deception or danger; ending Acts 3:25-26. Names: 肯尼斯·基钦, 托马斯·汤普森, 约翰·范塞特斯, 伊本·以斯拉, 斯宾诺莎, 英文修订标准版 (RSV, no Latin letters in ::zh).
- *Genesis 13:* 13:7 is 「当时」, 13:8 「你我不可相争」, 13:12 「直到所多玛」 (ESV "as far as"); the 3:6 echo is weak (6:2 「挑选」 shares bachar). Matt 4:8-10 is too close to Revelation 13 (Luke parallel); Matt 20:28 is the Matthew 20 meditation's cross; 2 Cor 8:9, Rom 8:32, John 13:3, Matt 8:20 are taken. The 13:14 promise is confirmation of 12:7, not a reward for generosity; do not say "always an altar" (none in Egypt). Meditation: grasping the best share, edging toward Sodom; pivot 13:10-11 vs 13:14; cross Luke 22:24-27 (Luke 22:20 cup is Hebrews 08's); step: let someone else choose first; ending 1 Cor 3:21-23 with Christ as my inheritance (do not imply God repays what I yield). Vary 「说穿了」 (used in 09, 12) and avoid repeating "bore the penalty of sin for me" verbatim (04, 12).
- *Genesis 14:* 14:22 CUV has the dash 「天地的主－至高的神耶和华」; LXX lacks YHWH there. Melchizedek: list three views (Canaanite priest-king, Christophany, Shem); Heb 7:3 argument from silence. Heb 7:25 (Hebrews 05 ending), Heb 6:19-20 (Hebrews 06), Ps 110:4 (Hebrews 07) are taken. Meditation: help with strings attached; pivot 14:22-23 after the blessing of 14:19-20; motive: wanting a security I can see and hold (not "I fear God will not give enough", too close to 13); cross Heb 7:27; step: decline one binding offer or begin clearing a debt that gives someone a hold; care line on threats/extortion; ending Luke 24:50-51. Names: 汉谟拉比, 哈比鲁人, 古城马里.
- *Genesis 15:* 15:1 CUV is 「亚伯兰，你不要惧怕！……」; firsts confirmed: "Fear not" (15:1), "the word of the LORD came" (15:1, 4), "Lord GOD" (15:2), "believed" (15:6), "cut a covenant" (15:18). State the NPP fairly (Wright: the resurrection verdict on Jesus applies to those in him) and ground imputation in Rom 4:5-6; the curse God bore is the one covenant-breakers deserved. Taken: Rom 4:5, Rom 4:24-25, Phil 3:9, 2 Cor 5:21, Gal 3:13, Heb 6:17-18, Luke 22:20. Avoid Romans 04's "weak faith, strong God" and Genesis 07's spiritual-pulse picture; answer weak faith from 15:8. Meditation: securing my standing by performance; pivot 15:6 with 15:17; cross Isa 53:11; step: each evening thank Jesus for one thing, then confess the day's sins; ending Jer 23:6 and 「主耶稣，你就是我的义」. "Empty hands" is retired (手里什么也没有 counts); 「信是领受的手」 as the Reformers' phrase is fine. Names: 马丁·塞尔曼, 帕尔默·罗伯逊, 努济.
- *Genesis 16:* 16:13 CUV is 「夏甲就称那对她说话的耶和华为『看顾人的神』」 (no 你是); 16:3 「给了丈夫」. Angel of the LORD: present the views, say "angel" is the Son's office not nature (Heb 1:5); name Gabriel in Luke 1. Safeguarding: God's word to Hagar was to her at that moment, not a rule for victims; ground it also in Deut 23:15; never ethnic readings of 16:12. Taken: Luke 19:5, 19:10, 7:13, John 4:29, 9:35, 20:16. Meditation: feeling unseen and making others unseen; pivot 16:13; cross Luke 13:12-16 (the Lord who sees, stared at on the cross; not "he bore my sin of..."); step: name to God where I feel unseen, then ask one overlooked person a real question and listen (now close to 10's step: avoid noticing/listening steps from here); ending Rev 22:3-4. Names: 《汉谟拉比法典》, 奥古斯丁《论三位一体》; heading style 「16:15-16与加4:21-31」.
- *Genesis 17:* El Shaddai first at 17:1; CUV 17:11 「证据」 = 9:13 「记号」 (same Hebrew); CUV Deut 10:16, 30:6 do not say "circumcise". Circumcision/baptism: follow the Colossians 02 wording, no verdict, each side with its own text (Col 2:11-12 households/sign; Col 2:12 through faith), Rom 4:11 common ground; Col 2:11 「基督……的割礼」 with both views (Lightfoot, Bruce). "That's just who I am" / label-vs-new-name is taken (Romans 06, James 01, 2 Corinthians 05, Genesis 11); Matt 1:21 ends Matthew 01; Rev 2:17 too close to 11's Rev 3:12. Meditation: naming myself by visible facts shrinks my expectation of God Almighty (17:1, 17:5, Ishmael prayer 17:18 and 「不然」); cross Col 2:11-12 with Isa 53:8 (gazar, not 17:14's karat); step: one "that very day" deed matched to the label; ending Luke 2:21. Names: 伊勒·沙代, 保罗·威廉森, 司布真, 托马斯·施莱纳 (当代), 拉丁文武加大译本.
- *Genesis 18:* CUV 18:27 「我虽然是灰尘」 (Hebrew "dust and ashes"); CUV Luke 1:37 does not echo 18:14 (link via LXX); 18:10 Hebrew has only "he said". Do not attribute "left off asking... left off granting" to Matthew Henry (unverified). The outcry tsa'aqah is 18:21 (18:20 za'aqah). Taken: Rom 8:34, 1 Tim 2:5, Luke 23:34, Heb 7:25. Meditation: people and places I have stopped praying for (hopelessness, secret wish for judgment, passivity); pivot 18:25 with 18:14, 18:27; "I am not Abraham... I lived in that city"; cross Luke 23:33, 41 (the Righteous One counted with the wicked); step: pray daily this week for one named person or place, asking one specific thing (not "begin with one name", Genesis 10's wording); safeguarding: praying for someone who hurt me is not contacting them; ending John 12:32 without promising an outcome. Names: 安德烈·鲁布廖夫, 《圣三一》圣像, 文士修正.
- *Genesis 19:* CUV 19:5 is 「任我们所为」 (「交合」 is Judg 19:22); CUV 19:29 「他记念亚伯拉罕」. Lev 18 has no father-daughter clause (cite 18:6); Hos 11:8 names Admah and Zeboiim, not Sodom (use Amos 4:11); Jude 7 "other flesh" has an angel reading (Jude 01); Judg 19: the Levite pushes the concubine out, 19:22-28. Sodom debate: Bailey vs Gagnon, then compassionate evangelical statement; no group labelled. Overlap with 2 Peter 02 (19:16) accepted only with a different pairing; avoid "not because I was firmer than Lot". Meditation: lingering inside and looking back (19:16, 19:26, Luke 17:32); cross Luke 12:50; step: remove one concrete thing today; care line for family sexual abuse; ending Isa 52:12-13. Names: 德里克·贝利, 罗伯特·加尼翁, 布赖恩特·伍德, 史蒂文·柯林斯, 巴布·埃德·德拉, 哈曼丘.
- *Genesis 20:* 20:7 and 20:17 are the first 「先知」/「祷告」 in Scripture (but Abraham interceded in ch 18); 20:17 first 「医」; 「不当行」 is CUV wording only at 20:9. Calvin Institutes 2.3.3 (bridling without inward cleansing); Sarah's renewed youth is Bava Metzia 87a. Meditation: relapse into a standing "arrangement" (20:13 with 20:11, 20:6); Rom 5:6; 2 Tim 2:12-13 quoted whole; ending 1 John 3:5. Examples as "if X, then I may" clauses, not ch 09's vice list; step: release the person who has carried my arrangement (not ch 12's half-truth, not ch 17's name-and-deed); care line from 20:16 「没有不是」 and 20:18. Now also avoid remove-one-thing and release-the-carrier steps.
- *Genesis 21:* CUV 21:33 is 「耶和华－永生神」 (with the dash); El Olam occurs only at 21:33 (Isa 40:28 is related, not identical); CUV 21:11 「很忧愁」; "where he is" (21:17) is ESV only. Kitchen on the Philistines: earlier Aegean group, perhaps called by the later name. Meditation: being cast out (21:17, 19: God hears the boy where he is; the well already there); cross John 1:11, Luke 4:29, John 1:12; ending John 4:14. Care line: driven or thrown out "was not my fault"; step: invite someone pushed out to a meal or sit with them (pastor first if they have harmed someone). Names: 伊勒·俄兰, 海上民族, 非各.
- *Genesis 22:* 13:16 is "dust" (sand first at 22:17); Rom 8:32 parallels Abraham with the Father (God gave up his own; the Son willingly), never "what God did not do to Isaac he did to his Son"; Heb 11:19 supports the resurrection type only. Fear and Trembling is pseudonymous (Johannes de Silentio); Josephus Ant. 1.13.2: Isaac 25. Taken: 1 John 4:9, John 10:17; John 1:29 (John 01), John 3:16 (Mark 04), 1 John 4:10 (Matthew 24), Mark 12:6 (Mark 12), Gen 22:8 (Matthew 09) are already meditation texts. Meditation: gripping a good gift; God is the treasure, not the safe-keeper; bereaved-parent care line with "the step can wait"; step: give the thing I grip to God's use once this week. Names: 克尔凯郭尔, 《恐惧与战栗》, 信心的骑士, 撒狄的墨利托, 德斯蒙德·亚历山大, 《创世记讲道集》. Now also avoid meal-invitation and give-to-God's-use steps.
- *Genesis 23:* 1 Chr 21:25 (600 shekels of gold) sits beside 2 Sam 24:24 (50 shekels); Joseph was buried at Shechem, not Machpelah; CUV 23:2 has no 「来」; Kiriath-arba "city of Arba" or "city of four". Reader speech 「他在主那里了」 in 「」 is allowed (Genesis 02 precedent) and is the checker's only flag. Taken: Matt 27:59-60, John 5:28-29; John 11:35, 1 Thess 4:13-14, Heb 11:16, John 11:25, 1 Pet 1:3 already meditation texts elsewhere. Meditation: grieving as a sojourner; avoid "he will not abandon me" (too close to the retired line); griever's step: ask someone to come with me for one thing I dread doing alone; step: visit or call someone grieving and simply stay. Names: 曼弗雷德·莱曼, 吉恩·塔克.
- *Genesis 24:* CUV 24:27 is 「至于我，耶和华在路上引领我」; CUV 24:67 「这才得了安慰」; CUV merges Hebrew/ESV 24:29-30 into 24:29. Abraham lived 35 years after this chapter (not "near death"). The servant did ask for a sign; his prayer rested first on chesed. Taken: John 1:17, John 10:4 (John 10:3 is John 10's); 1 Pet 1:8 (1 Peter 00), John 3:29 (3 John 01), Rev 19:7 used elsewhere. Meditation: guidance on the road; single-reader line; chose-wrongly line ("he can lead me on from the road I am on now"); step: pray in the servant's order, Scripture, a mature believer, then the next ordinary step without a sign. Now also avoid accompany-the-grieving and decision-process steps.
- *Genesis 25:* CUV 25:8 is 「寿高年迈，气绝而死，归到他列祖那里」 (「年纪老迈」 is 24:1, 35:29). William Klein holds corporate election; do not call him Wesleyan or say Arminians mostly hold corporate election (wording as 1 Thessalonians 01). Heb 12:17: rest the pastoral point on "desired to inherit the blessing"; answer the reprobate fear directly. Taken: John 6:27, John 6:51, Rom 8:29 (Ps 63:3 used in the step); Luke 4:3-4, Heb 12:2, 1 Pet 1:4 already meditation texts. Avoid "替我这个……的人担当了罪的刑罚" (Genesis 12 wording) and the "door not shut" frame (Genesis 06). Step: wait fifteen minutes and read Psalm 63 when an appetite presses. Names: 基土拉, 威廉·克莱因.
- *Genesis 26:* Chronology of 26:1-11 (before or after the twins) is debated; 26:5 links to 22:18 (obedience at Moriah, not merit); 26:3 is God's first own "I will be with you", 26:24 his first "God of your father Abraham". Reader speech 「这一点，我不再争了。」 is the checker's only flag. Taken: Luke 9:53, 56, Matt 5:5 (ending); 1 Pet 2:23 (Acts 06, Galatians 05), Matt 11:29 (Matthew 11). Avoid the "afraid I won't have enough" fear (Genesis 13), "为我这个常常……的人" (used in 13, 16, 24) and "credit taken by someone else" (04, 16). Step: lay down one claim rightly mine and say so plainly. Name: 《密西拿·订婚篇》. Now also avoid timed-wait and yield-a-claim steps.
- *Genesis 27-28 (process):* the study sections stay at 28,500-31,500 bytes and the meditation has no limit (see *Meditations have no fixed limit* above). Break a long meditation into short paragraphs, and put care lines before the step so that nothing stands between the reader and the ending on Christ.
- *Genesis 27:* The chapter does not record whether Rebekah told Isaac the oracle, or how much Jacob knew of it: say "the chapter does not record". Do not give von Rad the "arrow" image of the spoken blessing. Say 神的话, not 神谕 (used only for pagan oracles), and 摆布, not 摆弄, of people. Meditation: posing as someone else and scheming for blessing; pivot 27:18-20, 27, 35; cross Matt 26:4 (诡计 in both); Christ's righteousness is not a disguise; ending Rom 15:8 and "my own voice". God's promise to Jacob is not a promise that I will get what I want. Step: say my real purpose in the first sentence and leave the other free to refuse. ::zh names 格哈德·冯拉德, 安东尼·锡塞尔顿, 奥古斯丁《驳谎言》.
- *Genesis 28:* The vow's "if" is the ordinary form of a vow (Num 21:2; 1 Sam 1:11) and does not prove doubt. 28:22a: the stone marks a place of worship; God does not live in it. Rashi: the angels of the land do not go outside it (he names no border). 2 Cor 5:19: never suggest that Christ's forsakenness was only apparent. Meditation: the places where I assume God is absent, or would rather he were; pivot 28:15-16; cross 2 Cor 5:19; ending John 14:23 (keeping his word is fruit, not the price). Step: one small ordinary marker in that place. Now also avoid state-my-purpose and physical-marker steps.
- *Genesis 29:* Laban's deceit gained seven more years (fourteen in all, 31:41). "Hated" (29:31) means loved less (Deut 21:15); do not say nobody loved Leah, that Jacob failed to notice, or that her praise cured her longing (30:15, 20). "Beautiful" eyes is Targum Onkelos (《昂克罗斯他尔根》). Mark name puns as Hebrew (与原文「听见」一词谐音). Meditation: longing to be loved, counting what I have done to earn it, using God as a tool; pivot 29:31-35; cross Heb 7:14 with John 15:25; support Deut 7:8, John 17:24; ending John 15:9. Step: sing one hymn about who God is before seeking approval, then do the deed and not ask.
- *Genesis 30:* Isa 65:11 is about Israelites who forsook the LORD. 35:22 says "lay with". The removal of the marked flock (30:32-35) can be read as Laban's precaution or as cheating. Use 姊妹 in narrative, and 利用 (not 使用) of a person. Meditation: envy; pivot 30:1-2, 22; cross Matt 27:18; Rom 12:15; ending 2 Cor 5:14-15. Step: practical help so that the envied person's joy goes well. Do not open the invitation with "If I have never trusted him, today..." again (28 has it); do not end on my own resolve. Now also avoid sing-a-hymn and help-the-envied steps.
- *Genesis 31:* Write 神像, not 神, for the household gods in headings. The plural verb in 31:53 does not settle whether two gods are meant (20:13; 35:7). Laban did give each daughter a maid (29:24, 29); the text records no apology from him, which is not the same as saying there was none. Do not tie the idols' shame to the later purity law. Meditation: a real grievance and the speech I polish; pivot 31:40-42; cross Isa 49:4, John 8:46, John 18:23; Acts 17:31; ending Col 3:24. A step for someone wronged must never ask for silence afterwards or limit crying out to God; say that confessing my sin does not excuse theirs. Step: state one matter clearly to the person who can put it right.
- *Genesis 32:* Bethel was not the night Jacob left home (about 100 km away). Calvin: God fights against us with his left hand and for us with his right. John 19:24 cites Ps 22:18, not 22:14. Meditation: managing people and God; pivot 32:24-30; cross Ps 22:14; ending 1 Cor 13:12. Put all diagnosis and confession before the cross, and let what follows be assurance; a time of prayer is not the ground of confidence. Step: an hour (or less) of prayer along 32:9-12. Meditations of 5,500 Chinese bytes and more were improved by cuts: aim for complete, not long. Now also avoid state-one-grievance and hour-of-prayer steps.
- *Genesis 33:* The text does not say why Esau changed, or whether Jacob ever meant to go to Seir: keep verdicts conditional. 36:7 gives property as the reason for parting. Esau is a small window on mercy, never a figure of Christ. 亚马拿书信 (Amarna letters) needs a short gloss. Meditation: receiving undeserved kindness; pivot 33:4, 10; cross Eph 2:13 (addressed to Gentiles); ending Rom 15:7 with Luke 15:5. Step: accept one kindness with only a thank-you. Where a step or care line could be turned against someone controlled or abused, put the safeguard in the care paragraph before the step.
- *Genesis 34:* Dinah is never blamed; the CUV's 「行淫」 is explained at 34:2. Avoid 「因底拿而起」 and 「不动心」. Deut 22:28-29 is read with Exod 22:16-17, and Deut 22:23-24 needs its own sentence. Judith 9 praises Simeon only; *Jubilees* 30 praises both brothers. Christ's silence is no pattern for victims, and a survivor's own silence is not the silence confessed. Meditation: silence and rage before another's suffering; pivot 34:5, 31; Ps 50:21; cross John 18:8, Matt 27:14, 28-31; ending Ps 50:3 with Acts 10:42. Step: go back to someone I once turned away from. Now also avoid accept-a-kindness and return-to-the-one-I-ignored steps.
- *Genesis 35:* Rachel's death is never a punishment, and she did not die "on the road of obedience" but on the journey home to which God had called Jacob (31:3). God had said "dwell there" (35:1), and the text does not explain why they moved on. Heading term: 「以撒的后代」. Say that facing east puts the south on the right hand (Benjamin). Meditation: obedience used as a guard rail; pivot 35:18-19; cross Phil 2:8, Acts 2:24; ending Rom 14:8-9. A mourner's longing is not the sin; put "this is no sign of punishment" early, and give honest words for a relative who did not seem to believe. Step: say the dead person's name aloud with someone who knew them.
- *Genesis 36:* Give Paul's own point (Rom 9:11) and Mal 1:4, and leave Esau's own destiny open. Edom looted and handed over survivors (Obad 1:12-14). Idumea is south of Judea (犹太以南). Name 主的兄弟雅各 to distinguish James. Meditation: embarrassment on God's behalf, putting God under inspection; pivot 36:31; cross John 19:14; ending Luke 1:33, the list of kings that stops with him. Step: answer "how are you" with one honest sentence that names Jesus. Vary the invitation: 33-35 all used "first time or many times". Now also avoid say-the-name and name-Jesus-honestly steps, and endings "Lord Jesus, you are my ...".
- *Genesis 37:* Reuben did oppose them openly (37:21-22); what he failed to do was bring Joseph home. 42:21 says Joseph begged, not that he was still crying out while they ate. Lev 27:5 values vows, not a market. The robe was sent, not carried home by the brothers. Do not present Jacob's grief as God's repayment. Meditation: a lie that must be kept alive (savings in a tin); pivot 37:35; cross John 19:34-35, Acts 3:15, 19; ending John 20:19-20. Step: tell a mature believer, then give the deceived person back the truth; that is an exception to the retired apology step because the self-doubt was the injury. Name: 拉什班 (Rashbam).
- *Genesis 38:* Never blame Tamar, and do not make her risk a pattern; give her fault once in the study section and leave it out of the turn to the cross. Meditation: condemning in another what I have done (an envelope in my own handwriting); pivot 38:24-26; cross Acts 13:28, 30, Rom 3:22-24; ending Ruth 4:12 and Bethlehem. Step: do the overdue thing and say "the wrong is mine". A reader pressed by family needs a safe route and a ground of worth. Neighbouring meditations must not share a prop (both drafts used a drawer). Now also avoid hidden-guilt openings (37-39) and overdue-promise steps.
- *Genesis 39:* Joseph loses everything once in this chapter, not twice. She already blames her husband in 39:14. Explain Deut 22:24 whenever 22:26 is cited: silence is not proof of consent. The story is no evidence that reports of assault are usually false. Avoid 缘分 (fate): use 真心相爱. Meditation: adultery when no one is watching; pivot 39:9, 12 with Ps 51:4; cross John 8:28-29; assurance 1 Cor 6:11. Say that Christ's righteousness is counted to me, and give the tempted reader Christ's help as well as the fallen reader his pardon. Keep harmed readers and offenders in separate paragraphs. Step: arrange now to telephone a believer when temptation begins, before entering the room. Title: 《两兄弟的故事》.
- *Genesis 40:* The text records no prayer by Joseph, and the cupbearer was a prisoner, not a condemned man. His later memory of these dreams is what brings Joseph out (41:9-14). Name the CUV wording at 40:20 (提出监来) when explaining the Hebrew "lift up the head". Be sceptical of the cross typology. Meditation: my own trouble blinds me to other faces; pivot 40:7, 14; cross Luke 23:28, 42-43; ending Luke 24:17, 34, with the resurrection cry kept for the last line. Release depressed or exhausted readers from the step, and say that repeated prayer is not the sin. Step: thank the person who kept asking after me. Now also avoid call-before-temptation and overdue-thanks steps.
- *After Mark:* in-person apology to the wronged person closes Mark 03, 06, 09, 13 and 15 and is retired; "he bore X's sins" closings, listing sins before the blood, the 「第三天他复活了」 tag, 「不必先……才能」, the spitting image and phoning to apologize were each used several times in Mark and should not return. Mark 12 and 15 first had the same shape (respected man near fifty, a younger person's direct question): assign idols and turning points across the batch before drafting. Confessing to the pastor as the step (Mark 04, 05) and church-leader endings (04-07) were rewritten; vary them. Meditation verses now used: Mark 14:24, 14:27, 14:65, 15:11/13, 15:29, 15:24, John 3:16 (Mark 04), John 10:11 (cut), Isa 53:3, Exod 12:42, Ps 121:4, Heb 10:19, 1 Cor 15:20. 2:10 ends both Luke 05 and Mark 02. Jobs used: 物流园 (08), 区图书馆 (09), 外贸公司跟单 (10), philosophy lecturer (12), night guard (13), cardiology head (15).
- *Watch in later books:* Pastoral Letters: keep the 3:16 variant note (CUV 「神」 vs earliest "who") and complementarian/egalitarian labels as worded in 1 Timothy 2; "comparison" meditations are now in 2 Corinthians 10, so avoid reunion-comparison scenes. Jesus weeping at Lazarus's tomb (John 11:35) is now in Acts 8, 1 Corinthians 15 and 1 Thessalonians 4; 「这就够了」 / "that is enough" (1 Thessalonians 2) is close to the retired "filled" ending. "The Lord is faithful" endings are now in 1 Thessalonians 5 (5:24) and 2 Thessalonians (3:3); Romans 5:10 "while we were enemies" and "at least pray for them" are in Romans 12. Write 推罗 (CUV), not 泰尔, for Tyre, and 《威斯敏斯德信条》 with book-title marks. Use the CUV spelling 克劳第 for Claudius, and in Chinese 古德恩, 加芬, 终止论/延续论, 三分说/二分说. After 2 Timothy: the Gethsemane flight (Mark 14:50) is in 2 Thessalonians 3 and Acts 23 (and was cut from 2 Timothy 4); "the Lord stood by me" (Acts 23:11; 2 Tim 4:17) is now in Acts 23 and 2 Timothy 4; John 16:33 is John 16's anchor; "who brought me the gospel" is in Colossians 00 and Romans 16. Doxology endings are now in 1 Timothy 2 (1:17) and 2 Timothy 4 (4:18); 2 Timothy 00 and 02 both resolve on handing over what I try to hold up myself, so vary that shape. After Titus: temper and slow change with "he will not give up on me" is in 2 Corinthians 3 and was cut from Titus 2; "he will surely do it" endings are in 1 Thessalonians 5, 2 Thessalonians 3 and were cut from Titus 00; complementarian/egalitarian labels for the home are worded in Titus 2 (夫妻角色男女有别 / 不以性别区分). Write 东方闪电（自称全能神教会）, 英文钦定本, 七十士译本, and 为亡者祷告.
- *After Hebrews:* Chapters 6-13 use few tasks: 06, 07, 08, 09, 11, 12, 13 end in adoration, a promise or a doxology, and 10 alone ends on one step; later books can return to concrete steps. 「主耶稣，……」 closing prayers are in Hebrews 06, 07 and 09; 2:11 is now in 2 Thessalonians 3 and Hebrews 2 and 11; 7:25 "always lives to intercede" ends Hebrews 05; 13:7 is quoted in Hebrews 07, 08 and 13; the departed-carers scene is Hebrews 7's; moving to a strange city is Hebrews 8's. In ::zh write 前约 for the old covenant and 旧约圣经 for the Scriptures (旧约 alone reads as the Old Testament). Do not cite O'Brien's Hebrews commentary (withdrawn 2016). Write the incarnation as "became truly human" (2:14), not "took a body". A bare reference right after 但 is read as Daniel (「但10:26」 broke a test): write 不过10:26. Earlier Hebrews notes: Gethsemane's "loud cries and tears" (5:7) and "the high priest who once prayed with tears" are used in the Hebrews 2 meditation, so chapters 4-5 should not rebuild that scene; Heb 2:11 "not ashamed to call them brothers" is now in 2 Thessalonians 3 and Hebrews 2. Hebrews 00 and 02 both use 「如果我从来没有信靠他，今天就可以……」 and all of 00-02 end "today I can... then pray": vary the shape from chapter 3 on. Chapters 3-5 end "today / this week I can [task]," then Christ: for chapter 6 on, try one meditation ending in adoration of the high priest, or one with no task at all. "He will not give up on me / slow growth" (2 Corinthians 3) was cut from Hebrews 5; "work-group messages" in Hebrews 4 is close to the retired phone image, so do not build on it.
- *Retired frames:* the accusing inner voice ("you'll never change", quoted accusations) has been used in Romans 6, Romans 8, 2 Corinthians and Ephesians 3; the phone as an image in Romans 12 and Ephesians 5; 吃亏 in 1 Corinthians 6, Galatians 6 and Philippians 2; sleeplessness as the opening of a meditation in Romans 8 and Philippians 4; Jesus as a helper or protector-deity for my plans (2 Corinthians 11), with exam and interview examples (2 Corinthians 11, Ephesians 1); the inner circle / standing outside looking in (1 Corinthians 11–12, Philippians 3, Colossians 2); ending a meditation on "filled" (Colossians 00 and 02). Do not use them again.

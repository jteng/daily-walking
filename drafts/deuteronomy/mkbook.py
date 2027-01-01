import re
S='/tmp/claude-0/-home-user-daily-walking/38093b44-4b56-5411-91f8-c4acda45b760/scratchpad/'
o=open(S+'numbers/BOOK.md',encoding='utf8').read()
def sec(h):
    i=o.index('\n## '+h)+1; j=o.find('\n## ',i); return o[i:j if j>0 else None].strip()+'\n'
form=sec('Form').split('- Empty verses')[0].strip()
form=form.replace('a short or repetitive chapter (7, 17, 26, 29, 34) may be from 20,000','a short chapter (14, 16-20, 25, 34) may be from 20,000')
gen=sec('Steps and texts already used in Genesis'); les=sec('Lessons to keep'); lev=sec('Also used up in Leviticus').replace('Numbers that week','that book this week')
new=f'''# Deuteronomy: book plan and standing rules for drafters

Work folder (D): {S}deuteronomy. Write each draft ONLY at D/NN.md. Do not write in the repo, build or commit. Repo: /home/user/daily-walking. Put the chapter number in the name of any helper script you make.

## Read first
- `plans/books/WORKFLOW.md`: *Universal, not regional*, *Meditation length and shape*, and the Genesis to Numbers notes under Lessons learned (one line per chapter: guards, settings, pivots and endings already used).
- House models for tone, structure, depth and name forms: `plans/books/leviticus/00.md`, `19.md`, `26.md`, `numbers/00.md`, `06.md`, `14.md`, `27.md`, `35.md`, `exodus/20.md`, `21.md`, and every Deuteronomy chapter already in D. What Exodus, Leviticus and Numbers explained (the Ten Commandments, the calf, slaves, feasts, clean and unclean, tithes, the spies, Og and Sihon, cities of refuge) is pointed back to, not repeated: say what Deuteronomy adds or puts differently.
- `.claude/agents/theology-reviewer.md`, `application-reviewer.md`, `chinese-reviewer.md`. Write to pass them.

## Tools
- `python3 scripts/bible_lookup.py 5:C:V` (Deuteronomy is book 5; one verse per argument). Quote the CUV and ESV exactly. 「」 is for CUV words (dialogue and prayer are allowed). No ESV wording or English words inside ::zh.
- `python3 D/heb.py 6:4` shows the Hebrew with Strong numbers; `heb.py -s 157` lists the Deuteronomy verses with that number; `hebgen.py`, `hebex.py`, `heblev.py`, `hebnum.py` for the earlier books; `cnt.py N` counts in all five. Test every "same word" claim.
- `python3 scripts/check_cuv_quotes.py FILE` may flag only dialogue, prayer and marked literal renderings.
- `bash gv.sh "申6:4|Deut 6:4"` shows where the published books use a verse (it misses ranges).
- Reference traps: a bare reference inherits the last book named, so after another book's reference write 申1:4 / Deut 1:4. Use 、 in verse lists. Never write 但 or 拿 directly before a verse number. Write 约一 (never 约壹). Check with `scripts/verse_refs.add_book_to_refs(line, '申命记', 'zh')` and `(line, 'Deuteronomy', 'en')`.
- Hebrew verse numbers differ from the CUV and ESV at 12:32 (Hebrew 13:1), all of 13, 22:30 (Hebrew 23:1), all of 23, 29:1 (Hebrew 28:69) and the rest of 29. heb.py uses the Hebrew numbers: for 13:5 ask for 13:6, for 23:5 ask for 23:6, for 29:29 ask for 29:28. Never write Hebrew numbers in C:V form.

{form}
- Empty verses in the repo's CUV file, never use in `key:` (alone or inside a range), the build fails: 4:33, 13:13, 13:18, 15:5, 28:14, 28:59, 29:11, 30:10.

## How to read Deuteronomy in this series
1. The question: on the edge of the land Moses, who will not cross, sets before the children of those who fell the covenant the LORD made with them. Will they love and hold fast to the God who first loved them, and what will he do when they do not? It is preached law: words, memory, appeal to the heart.
2. Shape: 1:1-4:43 first address (what God has done); 4:44-28:68 second address (5-11 the heart of the covenant; 12-26 statutes; 27-28 blessing and curse); 29-30 third address (the covenant in Moab); 31-34 handing over, song, blessing, death. Another view compares ancient treaties (Hittite of the second millennium; Assyrian of the first): give it fairly and briefly, and do not rest the date on it alone.
3. Grace stands first: 7:7-8; 9:4-6; 10:14-15; chosen because loved, not because many or good. Obedience answers love and is not its price. "That it may go well with you" belongs to Israel's life in the land under that covenant: never a promise of health and money to believers today, nor a proof that the poor, sick or childless are cursed.
4. The book expects failure and looks beyond it: 4:25-31; 28-32; 30:1-10: God himself will circumcise the heart (30:6; 10:16; Jer 31:31-34; Rom 2:29).
5. The New Testament's own readings govern: Matt 4:1-11 (8:3; 6:13, 16); Mark 12:29-31 (6:4-5); Gal 3:10-14 (27:26; 21:23); Rom 10:5-13 (30:12-14); Acts 3:22-26 and 7:37 (18:15-19); Heb 12:18-29 (4; 9:19); Rom 10:19; 12:19; 15:10 and Heb 10:30 (32); 1 Cor 5:13 (expelling, not killing); 1 Cor 9:9 and 1 Tim 5:18 (25:4); Matt 19:3-9 (24:1-4); Matt 5:31-42; 2 Cor 8:15 and 1 Cor 8:4-6. Mark other links as syntheses. No allegory.
6. How the laws apply: given to Israel as a nation under God in that land, fulfilled in Christ; they still show what God loves and hates. The church is not that nation: no state, church, parent or person may carry out its penalties or wars. See Exodus 21 and Leviticus 19 for how the series reads case laws.
7. Hard matters stated honestly, neither excused nor sneered at: the ban on the peoples of Canaan (2:34; 3:6; 7:1-5; 20:16-18), above all the women and children; the death of enticers and the apostate town (13; 17); the captive woman (21:10-14); the rebellious son (21:18-21); the sexual laws (22:13-30); exclusion from the assembly (23:1-8); divorce (24); levirate marriage (25); Amalek (25:17-19); the curses, with siege and children (28:53-57). God gave such commands to Israel only, between Moses and Saul, for those he himself named (Deut 7; 20; 1 Sam 15:3; cf. Deut 13:15): never "only once", never a standing rule, and no one has it today. It came after long patience (Gen 15:16; Deut 9:4-5), and God threatened Israel with the same (8:20): give the main evangelical ways of reading it and their difficulties; do not decide what cannot be decided. Speak to readers who have lived through war, rape, violence at home, divorce, or the death of children.
8. Women and children: never let a law read as approval of what it restrains. Someone abused is believed, is not guilty, and may go to the police and leave.
9. Israel and the nations: never fault Jews as a people; no use of the land promises or of Amalek for or against any state or people today; the curses of 28 are never used to explain the sufferings of Jews.
10. The God of this book is one (6:4) and is the Father, Son and Holy Spirit whom the New Testament makes known: 1 Cor 8:6. Do not claim that 6:4 teaches the Trinity by itself.
11. Authorship, and the account of Moses' death in 34: refer to the Genesis Introduction; state the evangelical views of 34 briefly.

## Meditation plan (theme; pivot). Drafters may sharpen it; grep first
00 I know the words and they no longer reach my heart (30:14; 6:6). 01 I say that God hates me, because of what he let happen (1:27, 31). 02 a door God closes, and I call it unfair (2:5, 9, 19; or 2:7 nothing lacked). 03 asking, and being told "enough" (3:23-27). 04 a god I can picture and manage (4:12, 15). 05 I would rather someone else heard God for me (5:5, 24-27). 06 love with all the heart: I give God what is left over (6:5). 07 why me: looking in myself for the reason he loves me (7:7-8). 08 full, and I forget; "my own hand" (8:10-17). 09 I think I was given this because I am better than they (9:4-6). 10 a hard neck; what does God ask? (10:12, 16-18). 11 looking back at the old garden that I watered myself (11:10-12). 12 worship the way I like it (12:8). 13 someone I love draws me away from God (13:6). 14 set apart, and wanting not to look different (14:1-2). 15 the hard thought when someone asks to borrow (15:9). 16 appearing before God, and staying away from the feast (16:11, 14-16). 17 the king who must write his own copy: power without anyone above me (17:18-20). 18 I want to know the future (18:10-15). 19 a word that could ruin someone (19:15-19). 20 afraid, and sent home (20:3, 8). 21 hanged on a tree: the curse (21:22-23; Gal 3:13; check earlier use). 22 you may not look away (22:1-4). 23 no one turned away any more: outside the assembly (23:1-3; Isa 56:3-8). 24 a cloak given back before sunset (24:12-13). 25 two weights in my bag: I measure myself with one and others with another (25:13-15). 26 the words said with the basket: telling my life as his story (26:5-10). 27 saying Amen to a curse that is mine (27:26). 28 "if only it were evening": dread, without God (28:65-67). 29 the secret things (29:29). 30 not too hard, not far off (30:11-14). 31 the leader goes, and I am afraid (31:6-8). 32 forgetting the Rock (32:18). 33 the everlasting arms (33:27). 34 he saw the land and did not enter: buried by God (34:4-6).

{gen}
## Also used up in Numbers
- Settings: supper table with Bible; ticket queue; weekly planner; staff pass and tea at a window; father's nails; office money envelope; reading faces at worship; suppers for a sister, fish; felt figures and church children; a mother's funeral and a missed baptism; old friend over tea; grilled fish and noodles; siblings at a kitchen sink; house move; copied dissertation, letters, small-shop job; phone in bed; hill-walking in fog; paper with seven names, cousin who drinks; father and bicycle; dead mouse, lie to a frightened friend; bad-tempered answer after Bible study; neck injury; job with a lie; called-off wedding; window, folding clothes, a child's questions; Saturday supper downstairs; hymn starter; garden plots; river ferry; bridge painter; outing promised to a woman of 91; hand-copying the Bible, beaten boys; hay by lamplight, brother; trunk lid; swimming pool; felled tree and six moves; detective stories with a peg.
- Endings used: Matt 28:20; Hos 11:8-9; Luke 22:32; Mark 10:32; Matt 28:10; John 16:28; the Son who is still man; the living high priest; Rev 1:17-18.
- Worn phrases: 「求你赦免我」, 「我信他赦免了我」, 「向他认罪，信靠他，他必赦免你」, 「把自己交给他」, 「也许你……」, 「我对他说：『主耶稣，我……』」, 「他死了，又活了」, 「父爱我们，差他来，他也甘心来」, 「我说的不是你」, "that evening I prayed", "the night before he died", "I read it several times", "I sat there for a long time", a nod.

{les}
{lev}
- A chapter that touches death by accident, suicide, abuse or violence says plainly that God wants the reader to live and to be safe, and points to a person, the emergency number or a crisis line.

## Report (short)
Both sizes (`python3 sz.py NN`, `python3 han.py NN`), quote-checker output, new names, meditation theme / setting / pivot / cross / ending, claims written from memory that the theology reviewer should test, and anything in the brief you found wrong.
'''
open('BOOK.md','w',encoding='utf8').write(new); print(len(new))
f=open('FORMAT.md',encoding='utf8').read()
i=f.index('## Hebrew'); j=f.index('- Never write 但',i)
f=f[:i]+'''## Hebrew
`python3 heb.py 6:4` (in this folder) shows the Hebrew of a Deuteronomy verse with Strong numbers; `heb.py -s 157` lists every Deuteronomy verse using that number. `hebgen.py`, `hebex.py`, `heblev.py`, `hebnum.py` do the same for the earlier books; `cnt.py N` counts a number in all five. Test each "same word" or "same root" claim. heb.py uses Hebrew verse numbers, which are one higher than the English in all of 13 and 23 (12:32 = Hebrew 13:1; 22:30 = Hebrew 23:1), and one lower in 29 (29:1 = Hebrew 28:69).
'''+f[j:]
f=f.replace('(Genesis to Deuteronomy notes)','(Genesis to Deuteronomy notes)').replace('(Deuteronomy is book 4)','(Deuteronomy is book 5)').replace('Genesis, Exodus, Leviticus and Deuteronomy meditations','Genesis to Deuteronomy meditations').replace('但 directly before a verse number','但 or 拿 directly before a verse number').replace('(但34:7 is parsed as Daniel)','(但34:7 is parsed as Daniel, 拿35:19 as Jonah)')
open('FORMAT.md','w',encoding='utf8').write(f)

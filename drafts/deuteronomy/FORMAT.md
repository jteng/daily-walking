# Standing instructions for reviewers of Deuteronomy chapters
Folder: /tmp/claude-0/-home-user-daily-walking/38093b44-4b56-5411-91f8-c4acda45b760/scratchpad/deuteronomy (chapter files NN.md, briefs briefNNNN.md). Repo: /home/user/daily-walking. Read-only: edit nothing. Variety, name and term notes: plans/books/WORKFLOW.md (Genesis to Deuteronomy notes).

## Size
Study sections (everything but the two meditations) must stay under 31,500 bytes per chapter. Meditations: 800-1,300 Chinese characters, English in step, 8 to 16 short paragraphs (WORKFLOW 'Meditation length and shape'); never padded, cut before going over. One struggle, one turn from the chapter's own text, one ending on Christ; the gospel said plainly (his death for sinners, his resurrection, forgiveness for those who turn to him and trust him). A proposal that adds a sentence to a meditation must say what goes out in exchange. Where a meditation retells the chapter, repeats a confession or strings examples together, propose a cut.

## Report format, for each item
### N. must-fix|should-fix|consider: short title
Reason in one or two sentences.
- zh old: `...`
- zh new: `...`
- en old: `...`
- en new: `...`
Rules: each old string occurs exactly once in the file, copied verbatim, within one line. Omit any line that has no change; never write "(no change)". For a pure deletion, include a neighbouring phrase in old and keep it in new. Items must not overlap. Number items continuously. Verify any new CUV or ESV quotation with `python3 scripts/bible_lookup.py B:C:V` (Deuteronomy is book 5). British spelling in English narrative. End with a verdict and a two-sentence English summary for the review log.

## Application review
Overview, point lines and above all the meditation: grace-driven, Christ-centered, honest about sin, repentance and faith, reaching any reader anywhere, first person with no named character. Chinese and English must keep saying the same thing. Check overlap of theme, wording, step and ending with the published Genesis to Deuteronomy meditations and with the neighbouring drafts. Retired in this series: empty hands; "he bore X's sins" as the closing; "he will not give up on me / not forsake"; the accusing inner voice; doxology endings; "that is enough" endings; in-person apology; opening the invitation with "If I have never trusted him, today..."; ending on my own resolve. Put diagnosis and confession before the cross and assurance after it.

## Chinese review
The whole ::zh text: natural and fluent, not translationese; sound church usage; universal, not regional; names and terms as in published chapters (姊妹 in narrative, 藉着, 神的话 not 神谕, 摆布/利用 of people); CUV quotations exact (`python3 scripts/check_cuv_quotes.py FILE`); the gospel clear and urgent. Look for heavy 「的」 chains, stiff connectives, repeated 「不是……而是……」, over-long sentences, English syntax. Give en lines only where a change affects meaning.

## Final recheck (chinese-reviewer)
Compare NN.md with NN.v2.md (the version before the last two reviews). Look only for problems the revisions brought in or left: clumsy joins, repetition between neighbouring sentences, inconsistent terms, unclear pronouns, CUV misquotation, and places where the Chinese and English no longer say the same thing (check every changed sentence in both languages; British spelling outside ESV quotations). Report for each chapter under a heading `# NN` (two digits only), only what is really worth changing, items numbered continuously across both chapters, with a verdict for each.

## Theology review
Exegesis, doctrine, fairness on debated points, every quotation and cross-reference (CUV and ESV), Hebrew and historical claims, and whether the meditation's gospel is accurate and complete. You may have no source for claims written from memory: say which you judge from your own knowledge, and propose hedging or removal where you are not confident. Note any addition's effect on the study-byte cap. Say briefly what is sound and should be kept.

## Hebrew
`python3 heb.py 6:4` (in this folder) shows the Hebrew of a Deuteronomy verse with Strong numbers; `heb.py -s 157` lists every Deuteronomy verse using that number. `hebgen.py`, `hebex.py`, `heblev.py`, `hebnum.py` do the same for the earlier books; `cnt.py N` counts a number in all five. Test each "same word" or "same root" claim. heb.py uses Hebrew verse numbers, which are one higher than the English in all of 13 and 23 (12:32 = Hebrew 13:1; 22:30 = Hebrew 23:1), and one lower in 29 (29:1 = Hebrew 28:69).
- Never write 但 or 拿 directly before a verse number (但34:7 is parsed as Daniel, 拿35:19 as Jonah): use 不过 or reorder.
- The quote checker does not notice words taken from another verse: compare each quotation with its own reference.

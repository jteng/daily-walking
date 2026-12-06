# Philippians 01 — targeted revision (深读 1:12-18, points 2-3 + 要点) — Theology review

Reviewer: theology-reviewer (independent). Date: 2026-12-06.
Scope: `git diff plans/books/philippians/01.md` only (points 2 and 3 of 深读 1:12-18 / Going Deeper 1:12–18, and the 要点 / The point line).

Checks run:
- `python3 scripts/check_cuv_quotes.py plans/books/philippians/01.md`: only the two expected meditation lines are NOT FOUND. Every new CUV quotation (腓1:13, 1:14, 1:28; 提后2:9) is verbatim.
- `bible_lookup.py` / ESV XML: Phil 1:13, 1:14, 1:28, 2 Tim 2:9, Matt 10:28, 2 Cor 12:9 all checked. ESV quotations match. The 2 Tim 2:9 English quote drops the opening "for which", which is acceptable.
- Bible-reference trap: no bare `N:N` in the new text comes after 可/太/路/约/但/来/加/得/多/书. The 「（1:28）」 follows 」, and 「（参太10:28）」 is meant to link to Matthew. No build was run, and `books.json` was not touched.

## Verdict: ready (no must-fix; two should-fix items are small and recommended)

## MUST-FIX
None.

## Exegesis: what is sound
- **Praetorium:** the Rome/province alternatives are kept, which fits 00.md §3, where the place of writing is left open.
- **ἐν Χριστῷ (1:13):** "literally 'in Christ'" is accurate (φανεροὺς ἐν Χριστῷ γενέσθαι). The gloss "because of Christ / for Christ" is the standard reading, and nothing more is read into it.
- **ἐν κυρίῳ (1:14):** most commentators (e.g. Lightfoot, O'Brien, Fee, Silva) and ESV/NIV attach it to πεποιθότας. "Brothers in the Lord" would be redundant, and Paul elsewhere pairs πέποιθα with ἐν κυρίῳ (Phil 2:24; Gal 5:10; 2 Thess 3:4). The draft says 「更可能」 / "most likely", which is the right level of hedging, and it fairly notes that the CUV attaches the phrase to 弟兄. τοῖς δεσμοῖς μου (a causal dative, "by my chains") is also reflected correctly: the chains were the occasion and the Lord was the ground.
- **τολμᾶν / περισσοτέρως ... ἀφόβως:** 「越发放胆…无所惧怕」 / "much more bold ... without fear" is not overread.
- **Doctrine:** 「捆锁本身不会叫人勇敢；是他们在保罗的捆锁中看见了主的信实」 is God-centred and keeps courage grounded in the Lord, not in human example. Keep it.
- **2 Tim 2:9 "later":** the epistle is later on every dating in 00.md (Rome 60-62, Caesarea, Ephesus mid-50s), so the word is safe.
- **2 Cor 12:9 and Phil 1:28** are apt, and both are marked as 参 / "see" or framed as Paul's hope. They are not presented as exegesis of 1:14.
- **zh/en parity:** the claims match point for point, including the 要点 line.

## SHOULD-FIX

**S1. Matt 10:28 does not quite fit the "worst thing = prison" logic.**
- Location: point 3, bullet 「最坏的事也拦不住福音」 / "The worst did not stop the gospel".
- ZH: 「人所能做的最坏的事，既然拦不住神的道，惧怕也就失去了辖制人的力量（参太10:28）。」 EN: "If the worst people can do cannot bind God's word, fear loses its grip (see Matt 10:28)."
- Problem: the bullet makes prison "the worst", but Matt 10:28 is about being killed. Its logic is also "fear God rather than man", not "the word goes on anyway". The cross-reference therefore supports a slightly different point than the sentence makes.
- Fix: ZH 「人最多只能捆锁我们，甚至杀身体，却捆不住神的道；真正该敬畏的是神，惧怕人也就失去了辖制我们的力量（参太10:28）。」 EN "People can at most chain us, or even kill the body, but they cannot bind God's word; the one to fear is God, and so the fear of man loses its grip (see Matt 10:28)."

**S2. "All the rest" is narrowed more than the text allows.**
- Location: point 2, bullet 「谁知道了」 / "Who came to know".
- ZH: 「「其余的人」大概是指衙门里的官员和其他接触到他案子的人。」 EN: "'all the rest' probably means the officials and others who came into contact with his case."
- Problem: τοῖς λοιποῖς πᾶσιν is general ("everyone else"). Many commentators take it as a broad, somewhat hyperbolic phrase, not a defined group of officials.
- Fix: ZH 「「其余的人」是笼统的说法，可能包括衙门里的人、接触到他案子的人，以及更多听闻此事的人。」 EN "'all the rest' is a broad phrase; it may include officials, others connected with his case, and many more who heard about it."

## CONSIDER

**C1. Bullet 1 slightly overstates what 1:13 says, and bullet 2 then corrects it.** Bullet 1 says the soldiers 「一个一个地听见了福音」 / "soldier after soldier heard the gospel". What 1:13 says became known is that his chains were "for Christ". Bullet 2 already makes that distinction well. To align the two, write ZH 「…一个一个地知道了他为什么被锁，也听见了他所传的基督。」 EN "...soldier after soldier learned why he was in chains and heard about the Christ he preached."

**C2. 「叫人不能不问」 / "it left people asking"**: the Chinese 「不能不」 ("could not help but") is stronger than the English. For parity and modesty, write ZH 「叫人想要问：…」, or keep the English as it is.

**C3. 「仍然喜乐」 / "still joyful"**: 1:14 does not mention joy, but 1:18 and 2:17 support it. It is fine as it stands. You could add 「（参1:18）」 / "(see 1:18)" if you want it anchored.

**C4. Optional anchor for the ἐν κυρίῳ claim:** add 「（参2:24）」 / "(compare 2:24)" after the sentence on 在主里 / "in the Lord" to show that Paul uses the same pairing elsewhere.

## Keep
- The outward (1:13) and inward (1:14) framing, which is exactly what the user asked for.
- The three reasons in 1:14. The first, confidence "in the Lord", correctly comes first and makes God, not the example, the ground of courage.
- 「原文直译是「在基督里」」 / "literally 'in Christ'".
- The 2 Tim 2:9 quotation and the revised 要点 line.

Verdict: **ready** (S1 and S2 recommended).

## Applied
S1, S2, C1, C2 (zh 叫人想要问), C4 applied. C3 not applied.

# Research brief — proposal-lines-marathi

Keyword: proposal lines in marathi (anchor: same). Writer C. Written 2026-12-20.

## Phase 0 — first-party data
- Used: 48.3% of shared pages opened on a phone (2026-09-24). factsUsed = 1 (structural fail; no Propose Day or language data).

## Phase 1 — SERP (20 Dec 2026)
- serp-ddg.mjs failed earlier in the session; one WebSearch "proposal lines in marathi India" (US index). Top 10: tring.co.in propose-day-quotes-in-marathi; shabdkosh proposal; weddingwire wedding-day-quotes c4005; zee5 Marathi proposal scenes; eparlib.sansad.in PDF; shabdkosh propose; weddingwire propose-day-quotes c5631; Wikipedia ISO 639 omr; Indian Bank Marathi PDF; pmindia.gov.in.
- Read in full: Tring (Marathi body). Zee5 returned HTTP 503 (judged from snippet). The WeddingWire c2419 "Best Proposal Lines in Marathi" section (read for the Hindi row) analysed as the nearest on-intent list.

| Page | Structure | Format | Why it ranks | What it misses |
|---|---|---|---|---|
| Tring | Marathi intro, ToC, Propose Day quote lists, images, celebrity-video upsell | Devanagari only | Exact "in Marathi" match, long page | Machine-translated headings; unsourced origin and "1904–1960" claims; Propose Day greetings, not proposal lines; no Roman/gloss; no consent |
| WeddingWire Marathi section | 6 numbered lines | Diacritic romanisation only | Domain authority | No Devanagari, no English, one line ends in "propose day wishes" |
| Zee5 | TV scene round-up | — | Brand | No lines |
- Weak count: 10 of 10.
- Language decision: only 1 of the top 3 (Tring) has a Marathi body → English body with Devanagari + Roman + gloss.

## Phase 2 — gap
- Table stakes: Devanagari lines; a marriage line; romantic tone.
- Gaps closed: lines sorted by relation with तू/तुम्ही; gender notes; a table of which verb patterns change with gender (आवडतेस/आवडतोस with the person liked; पाहतो/पाहते with the speaker) and which never do (करशील, आठवण येते, आपण … राहूया); Maharashtrian detail (misal, katta, vada pav, patrika); dictionary words प्रीतिविवाह and प्रीतिकलह; a proverb from Date; consent lines (2, 4, 8, 12).
- Distinct from live propose-message-in-marathi (आपण/आम्ही), propose-day-quotes/wishes-in-marathi (तू/तुम्ही register) and how-to-propose-girl-in-marathi.

## Phase 3 — sources (fetched 20 Dec 2026)
1. Molesworth 1857, query आवड (dsal) — आवडभूत: "Relished, delighted in … Ex. हें घर मला मोठें आ॰ आहे".
2. Molesworth 1857, entry प्रीति (dsal) — प्रीतिकलह "A mock-dispute or quarrel; sham-contention with real love"; प्रीतिविवाह "A love-match, i. e. a marriage in which the fortunateness of the connection is not inquired into by the astrologer". No earlier post cites प्रीतिविवाह/प्रीतिकलह (grep "love-match", "प्रीतिविवाह" empty).
3. Date & Karve, Maharashtra Shabdakosh, आवड (dsal) — proverb "आवडीला मोल नाहीं आणि प्रीतीला तोल नाहीं". No earlier post cites date_query.
- Searched without result: findpapers "Marathi honorific address", "Marathi second person pronoun honorific plural"; Crossref "Marathi dative subject experiencer", "Marathi dative subjects agreement" (Wali 2004, Benjamins, paywalled); Europe PMC Marathi linguistic queries.
- Molesworth आवडणें and Date entries for आवडणें checked; Molesworth has no आवडणें headword.

## Notes
- Propose Day 2027 = Monday 8 Feb (python). No native-speaker review (stated). Ngram rewrites: core phrases reordered (लग्न करशील का माझ्याशी?) and the speaker-agreement example switched to पाहतो/पाहते because "माझ्याशी लग्न करशील का" and "मी तुझ्यावर प्रेम करतो" appear in earlier Marathi posts.

## Phase 8 remediation (20 Dec 2026)
- Phase 8 (20 Dec 2026): the one facts.md line the writer used was cut as a forced figure (orchestrator ruling), so factsUsed is empty and the 3-fact gate fails honestly; facts.md has no Propose Day or per-language data.
- Phase 8: the 'करशील never changes with gender' point was removed from the table, group 5 intro, key takeaways, FAQ, excerpt and meta description, because live how-to-propose-girl-in-marathi owns it ('The one tense that does not make you choose'); the table now sorts five patterns by what the verb agrees with.
- Phase 8 findpapers.mjs queries 'Marathi pronoun honorific' and 'Marathi gender agreement verb': Frontiers (banned), Brill and OUP chapters (closed), nothing open-access and allowed.
- Phase 8 overlap check against live propose-message-in-marathi, how-to-propose-girl-in-marathi, propose-day-wishes-in-marathi and propose-day-quotes-in-marathi: no shared line or table design; H2s renamed away from 'When a Marathi line… is the wrong choice'; ngram 0.
- Body words after Phase 8: 1692 (plain split).
- Phase 8 word checks (fetched 20 Dec 2026): Molesworth आवडभूत example, प्रीतिकलह, प्रीतिविवाह (p. 545); Date आवड proverb (म्ह॰ आवडीला मोल नाहीं आणि प्रीतीला तोल नाहीं, p. 283). All match. "Lines 2, 4, 8 and 12" corrected to 2, 4 and 12 (line 8 defers the answer but is not an exit).

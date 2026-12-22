# Research — chocolate-day-captions-marathi

Keyword: chocolate day captions in marathi · language: mr · writer A · 2026-12-23

## Phase 0 — first-party data
facts.md (vintage 2026-09-24) has no Chocolate Day, Marathi or caption data. No line genuinely answers a caption reader; factsUsed left empty (BRIEF §A, §3). Gate fails honestly (structural).

## Phase 1 — SERP
- `scripts/serp-ddg.mjs` → ConnectTimeout to html.duckduckgo.com (tried once).
- One WebSearch "chocolate day captions in marathi India" (2026-12-23, US index — not Google India).

| # | URL | Words / Devanagari chars | What it does | Why it ranks | Where it lags |
|---|---|---|---|---|---|
| 1 | tring.co.in/quotes/chocolate-day-quotes-in-marathi | ~2,600 / 11,600 | H1 "Chocolate Day 2025 Quotes, Status, Messages, Kavita in Marathi"; H2s for quotes, WhatsApp status, messages, kavita, shayari; FAQ; celebrity-video upsell | Only Marathi-script page; exact "marathi" match; long list | Says 2025; no "captions" section; no Roman or English gloss; lines read as translated English ("जीवन हे चॉकलेटच्या बॉक्ससारखे"); no sources; unsigned |
| 2–3 | linkedin profiles | — | off-intent | name match | off-intent (counted weak) |
| 4 | geeksforgeeks.org/?p=1123539 | 565 (chrome only) | English wishes 2024 | domain authority | English, 2024, no Marathi |
| 5–6 | helloswanky.com chocolate-day-shayari | ~8,000 / 17,400 | Hindi shayari by recipient; shop chrome | long list | Hindi, not Marathi; retailer |
| 7–8 | prabhatkhabar.com 2023 | ~1,500 | Hindi live-updates | news authority | 2023, Hindi |
| 9–10 | thequint.com 2021/2022 | ~390 | English wishes | news authority | stale, English |

Weak: 10/10 for a Marathi caption intent (only tring has Marathi; none has captions as such).

Table stakes: a list of Marathi lines in Devanagari; emoji-friendly short lines; date. Gaps closed: Roman + English for every line; word senses from dictionaries; captions grouped by the word they play on; spelling advice with a measured figure; tagging consent; who should not get a romantic caption; honest limits (no native review).

Fan-out sub-queries → H2s: what Marathi word for caption / which words (H2 1); list of captions (H2 2); Roman vs Devanagari spelling (H2 3); which caption for which photo (table); when/how to post on 9 Feb (checks); private alternative (templates); limits.

## Phase 3 — sources (all fetched 2026-12-23)
1. Berntsen, Marathi Teaching Materials (AIIS 1982–83) via DSAL: मथळा = "headline" (p. 113); गोडवा = "sweetness" (p. 38). DSAL front page confirms bibliographic data.
2. Molesworth 1857 via DSAL: गोडी (p. 245) senses 1 sweetness ... 5 "a liking, fondness, or taste for"; चव (p. 274) "taste, relish, perception (by the palate, the ear, or the understanding)"; proverb तापल्या पाण्यास चव येत नाहीं "Friendship &c. once destroyed cannot be renewed."
3. Kirov et al. 2024, Computational Linguistics 50(2):475–534 (aclanthology.org/2024.cl-2.2, full PDF read): Table 1 Marathi 1.5 distinct romanizations per word (words occurring >1 in Dakshina full-sentence romanized dev set); Table 16 best context-aware ensemble WER mr 9.7% (non-contextual 12.6%); "without a standard orthography in the Latin script ... extensive degree of spelling variation".
- Checked: none of these words/URLs used for the same point in Valentine-week posts (dsal word scan across all batches: मथळा, गोडी, गोडवा, चव unused; Kirov 2024 CL paper unused anywhere — the Kirov in rose-day-quotes-in-hindi is a different 2023 workshop paper).
- Rejected: Dakshina LREC 2020 (its 2.3-per-word figure already made the same point in valentine-b2/valentines-day-messages-in-marathi); PBML 2017 back-transliteration (same valentine post).
- findpapers queries: "Marathi English code-mixing social media", "Romanized Marathi transliteration", "Marathi romantic poetry love expression" — no OA peer-reviewed paper on Marathi romantic expression.

## Angle
Wins by being the only checked page with original Marathi Chocolate Day captions in Devanagari + Roman + English, built on dictionary-checked food words (गोडी, चव, गोडवा) and a measured Roman-spelling note.

## Overlap checks
priorOverlap read: chocolate-day-wishes-marathi (b1: तीळ/गूळ, relation groups), chocolate-day-quotes-marathi (b1: गोड, गूळ, पुरणपोळी, code points), chocolate-day-wishes-wife-marathi (b2: बायको/कुटुंब/डबा, time of day). Other Marathi caption posts' H2s read (valentine/hug/promise/kiss/teddy/propose captions): avoided photo-type grouping, pet-name grouping, register grouping and code-point tables. ngram.mjs: 0 shared 8-grams.

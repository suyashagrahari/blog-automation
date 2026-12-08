# Research brief — chocolate-day-quotes-english (row 28)

- Keyword / anchor: `chocolate day quotes in english`
- Phenomenon: readability and plain-language writing
- Written 2026-12-08. Searches used: 1 WebSearch (US-only tool, standard mode). DuckDuckGo fallback not run (BRIEF: bot-challenged); the result set was usable once the off-intent US National/World Chocolate Day pages were skipped.

## Phase 0 — first-party facts (facts.md, platform-wide; no Chocolate Day data exists)

1. 48.3% of shared pages are opened on a phone (27,725 of 57,456 views) — measured 2026-09-24 → first 150 words (line length).
2. Median gap between first save and last edit: 2.5 hours, sampled on /apology-dashboard, n=1,396 — measured 2026-09-24 → first 150 words (revise before sending).
3. 38.5% of creators password-protect their page (2,000 of 5,199) — measured 2026-09-24 → templates section.

Gate: 3 relevant, 2 in first 150 words. None is Chocolate Day data; the post says "all page types" / "platform-wide".

## Phase 1 — SERP (8 Dec 2026)

Top 10: 1 asianetnews web story (Chocolate Day 2025) · 2 thequint 2021 (AMP) · 3 thequint 2022 (AMP) · 4 floweraura wp-json (same post as 8) · 5 infinitylearn · 6 ibtimes National Chocolate Day · 7 ibtimes NCD 2021 · 8 floweraura blog · 9 republicworld World Chocolate Day · 10 intl.ibtimes NCD. Ranks 6, 7, 9, 10 are off-intent (US 28 Oct / 7 July days).

| # | Page | Length | Structure / answer position | Why it ranks | What it misses |
|---|---|---|---|---|---|
| 1 | asianetnews web story | ~200 words | 10 slides, one wish each; immediate | news authority; "English" label on every slide | 2025 year; word-for-word translations of Hindi shayari (one line is about wanting to "eat" the partner); no sorting, no sources |
| 2 | thequint 2021 | ~180 | intro, 4 blockquotes | authority, age, "Quotes in English and Hindi" in title | 2021; 4 lines; no recipients beyond lovers |
| 3 | thequint 2022 | ~230 | 5-para intro, 6 bullets | authority, intent match | 2022; "Linda Grayson", "Michael Levine", "Karl Petzke" lines unsourced |
| 4 | floweraura blog | ~1,300 | date, history, significance, English + Hindi quotes, gifts; quotes mid-page | commercial domain, TOC, breadth | 2025; "late 20th century" origin unsourced; Schulz line (unsourced per BRIEF) and Forrest Gump (copyright); 4 English quotes |
| 5 | infinitylearn | ~1,500 | essay intro, lead form, health claims, quotes, FAQ; buried | education domain, FAQ, length | says 9 Feb 2025 was Saturday (it was Sunday); unsourced antioxidant claims; copied quotes; long sentences |

Table stakes: 9 February date + Valentine Week position; English lines; partner lines; a few friend lines.
Gaps (observed on the 5 analysed): no page writes for second-language writers; no error fixes; no reply grammar; no readability/length guidance; no Hinglish→English pairing; no family/colleague sets; all 5 carry a stale year (2021/2022/2025); 3 of 5 print unsourced or copyrighted attributions.

Sibling overlap: chocolate-day-quotes shares 3 top-10 pages (two ibtimes, thequint 2021) — under the 4 threshold; this post's sub-intent (plain English for second-language writers) is distinct. happy-chocolate-day-reply owns reply etiquette; this post only gives the grammar point ("to you too" vs "to you also") and avoids a reply FAQ. valentines-day-quotes-in-english (Valentine b1) sorts by character length per platform; this post sorts by recipient and scores readability — different table design.

## Phase 2 — angle

Wins by being the only top-10 page that writes Chocolate Day quotes in English for second-language writers: 30 original lines by recipient, scored Flesch-Kincaid grade 1.9–2.8, 6 common mistakes fixed, 5 Hinglish→English pairs, tied to the 48.3% phone-open share.

Fan-out → H2s: lines by recipient; how readable; common mistakes; Hinglish pairs; plain-English rules; check your own line; card vs page; when plain English is wrong.

## Phase 3 — sources (all fetched 8 Dec 2026)

1. Kincaid, Fishburne, Rogers, Chissom (Feb 1975), *Derivation of New Readability Formulas…*, US Naval Technical Training, Research Branch Report 8-75 — https://archive.org/details/DTIC_ADA006655 (public-domain US government report, full djvu text read). Formula GL = .39(words/sentence) + 11.8(syllables/word) − 15.59; 531 Navy enlisted personnel; 18 passages. UCF STARS and apps.dtic.mil served Cloudflare challenges. Cross-checked against Ferkinhoff 1989 AFIT thesis (DTIC_ADA215555, not cited): Flesch RE = 206.835 − .846 SY − 1.015 ST.
2. Hesp et al. (2 Sep 2025), BMC Research Notes 18:382, PMC12406417 — full text read. Avoid common English metaphors/clichés ("the intended meaning may not be easily understood or translated into other languages and cultures"); "difficult" not "hard"; British English default in India; text for a 12-year-old native reader may not suit second-language readers. jcheck: BMC Res Notes 0 posts.
3. Meltzer, Barnes, Wehbe (17 Feb 2025), J Appl Res Intellect Disabil 38(1) e70021, PMC11832235 — full text read. 12 interviews; no single easy format suits everyone; reading level chosen by envisioned audience; Plain Language = everyday words, no jargon, active sentences. jcheck: 0 posts.
4. Crossley, Allen, McNamara (Apr 2011), Reading in a Foreign Language 23(1) — https://scholarspace.manoa.hawaii.edu/handle/10125/66657. ABSTRACT ONLY (PDF behind a bot check; abstract read via the DSpace REST API): Coh-Metrix L2 Reading Index classified simplified texts significantly better than traditional readability formulas.
5. Wiktionary "same to you" (cap-exempt) — usage note: answers a wish without repeating it. Hindi glosses checked on en.wiktionary: जान (life, soul), मीठा (sweet), फीका (flavourless, bland), तरफ़ (side), मुँह (mouth), ख़ुश (happy). "many happy returns" = birthday greeting (Wiktionary, not linked).

Searches tried (findpapers.mjs): "plain language readability comprehension randomized", "sentence length reading comprehension second language", "processing fluency readability", "plain language summaries understanding trial"; Europe PMC REST for plain language + second language / Flesch validity. Rejected: Q J Exp Psychol 2025 (SAGE), Frontiers items (banned), Oppenheimer 2006 (Wiley domain one slot left; not needed).

## Readability computation (own)

Script: Kincaid 1975 grade + Flesch Reading Ease (206.835 − 1.015 ASL − 84.6 ASW), vowel-group syllable rule plus a hand-checked dictionary.
| Set | Lines | Words/sentence | Syllables/word | Grade | Ease |
|---|---|---|---|---|---|
| Partner | 8 | 7.3 | 1.26 | 2.1 | 93 |
| Crush | 4 | 6.0 | 1.29 | 1.9 | 92 |
| Friend | 6 | 5.7 | 1.30 | 2.0 | 91 |
| Family | 6 | 7.8 | 1.31 | 2.8 | 88 |
| Colleague | 6 | 5.9 | 1.29 | 1.9 | 92 |
| Own 35-word literal wish | 1 | 35.0 | 1.54 | 16.3 | 41 |

## Brief claims checked

- Chocolate Day 2027 = Tuesday 9 Feb 2027; Rose Day Sun 7, Propose Day Mon 8 — confirmed by date computation.
- Nothing in the brief found false for this row.

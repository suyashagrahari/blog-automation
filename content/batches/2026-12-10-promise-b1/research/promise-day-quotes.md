# Research brief — promise-day-quotes (row 1)

Keyword: promise day quotes · anchor: promise day quotes · written 10 Dec 2026

## Phase 0 — first-party data
facts.md has no Promise Day or quote data. Used (paraphrased in body, verbatim in factsUsed): 48.3% phone opens; median first-save-to-last-edit gap 2.5 h (apology dashboard, n=1,396); 38.5% password share. Gate: 3 facts, 2 in first 150 words — passes on count, but all are platform-wide.

## Phase 1 — SERP (10 Dec 2026)
`node scripts/serp-ddg.mjs` returned "no results parsed" / connect timeout. Fallback: 1 Firecrawl search (location India, limit 10).

| # | URL | Type | Read |
|---|---|---|---|
| 1 | in.pinterest.com/anum18082016/promise-day | image board | skipped (off-format) |
| 2 | fnp.ae/quotes/promise-day | retailer quote hub | full HTML; quotes client-rendered, only counters readable |
| 3 | myflowertree.com/quotes/promise-day | retailer quote hub | full |
| 4 | giftalove.com/quotes/promise-day | retailer quote hub | full |
| 5 | oyehappy.com 50+ promise day quotes 2026 | retailer blog | full |
| 6 | timesofindia … happy-promise-day-2023 … (title 2026) | news | full |
| 7 | pinterest ideas video | image | skipped |
| 8 | instagram reel | video | skipped |
| 9 | indiacelebrating.com promise-day-messages | SMS list | read as reserve |
| 10 | pinterest pin | image | skipped |

| Page | Words | Structure / answer position | Why it ranks | What it misses |
|---|---|---|---|---|
| fnp.ae | ~1,100 (chrome) | H1 + counters; cards via JS | retailer authority, stickers | no readable lines, no date, no advice |
| myflowertree | ~1,530 | 10 one-liners at top, then promo | quick scannable lines | "Promise Day 2025"; generic "forever" lines; no sorting |
| giftalove | ~3,500 | intro, then H2 per recipient; 36 "I promise" lines | length + recipient coverage | H3 "Promise Day Quotes 2026"; 10 quotes credited to named people (only John Green with a book title; none with year/page), 2 "Unknown"; in-copyright novel lines (Green, Cass, Meyer); unsourced "Alexander Hamilton", "Stephen Richards", "Anthony Hitt" |
| oyehappy | ~1,140 | H2 per recipient | count title | 2026 in title; generic |
| TOI | ~2,700 | 50 lines, recipient groups | news authority; 2023 URL retitled 2026 | stale year; generic lines; no sources |

Table stakes: a long list of copyable lines, partner coverage (him/her/husband/wife), short lines for WhatsApp, the date. Gaps: no page sorts by WHAT is promised; none helps make a promise keepable; none sources famous quotes; all carry 2025/2026; none states originality. Weak in top 10: 9/10.

Fan-out: what to write in a Promise Day quote; short vs long; famous quotes (real?); classic line about keeping promises; when is Promise Day 2027; what not to promise; for new relationships; is it only for couples.

## Phase 2 — angle
Wins by being the only post that sorts Promise Day quotes by what is promised, all original, with a check-by date per kind, a study on how poorly readers detect broken written promises, and one verified public-domain verse.

## Phase 3 — sources (all fetched 10 Dec 2026)
- Chen & Houser 2017, *Experimental Economics* 20(2):396–419 (Springer, CC BY), Europe PMC PMC5425497 — full text read. Used: promise-coded messages 41% more likely to be trusted than empty talk; observers only slightly better than chance at predicting which messages are honoured. NOT used: message-length finding (already cited for that point in teddy-b1/teddy-day-quotes-her).
- Project Gutenberg eBook #10 (KJV, 1611) — Ecclesiastes 5:5 verified in pg10.txt. Public-domain primary text (satisfies the quote-row requirement).
- Wiktionary "promise" (raw entry) — etymology via Old French from Latin prōmittō "to send forth, to say beforehand"; verb sense "to commit to (some action or outcome)". Dictionary, cap-exempt.
- Dropped: Stanford Encyclopedia of Philosophy "Promises" (Habib 2008/2022) — read in full, but plato.stanford.edu reached 4 posts in this batch (over the domain cap of 3), so removed.
- findpapers / Europe PMC queries tried: "promise keeping trust cooperation", "specific promises credibility vague communication trust game", TITLE:promise AND trust/cooperation, JOURNAL:"Exp Econ" promise/commitment, "keeping promises"/"broken promises". No OA, non-banned couple-specific study on promise specificity found (Frontiers hits excluded by brief).

## Overlap checks
Read H2s and Promise Day sections of all 10 priorOverlap Valentine posts and teddy-b1/teddy-day-quotes (structure only). Woike & Kanngiesser 2019 (used in diy-love-coupons-for-him) avoided. ngram.mjs: 0 shared 8-grams after rewrites (template descriptions, a "five minutes" line another writer also used, several fact phrasings).

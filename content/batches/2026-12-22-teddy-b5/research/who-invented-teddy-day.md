# Research — who-invented-teddy-day ("who invented teddy day")

Writer A, 23 Dec 2026. Batch 2026-12-22-teddy-b5, PLAN row 2.

## Phase 0 — first-party data
facts.md has no Teddy Day / Valentine Week data; no line bears on the day's origin. factsUsed = [] (structural).

## Phase 1 — SERP
One WebSearch "who invented teddy day India" (US index), 23 Dec 2026. serp-ddg skipped per BRIEF cap note.

| Rank | Page | Read | Notes | Why it ranks | Misses |
|---|---|---|---|---|---|
| 1 | heritagetimes.in/?p=6525 | yes | ~450 words, historian byline; "People all over the world celebrate 10th February as Teddy Day", then the 1902 bear story | exact match, byline | Never answers who started the day; "all over the world" unsupported |
| 2 | history.com who-invented-the-teddy-bear | title | bear invention | authority | off-intent |
| 3 | zeenews | 404 | bear origin | — | — |
| 4 | fnp.com National Teddy Bear Day | yes | ~500 words, 9 Sept US day | retailer domain | Different day; attributes it to 1902 without source |
| 5 | webjosh.com | fetched 15 words (JS) | bear origin by title | — | — |
| 6 | boldsky.com Teddy Day 2023 | yes | one line on Valentine Week, then bear story | news domain | stale 2023, no founder, no sources |
| 7 | history.com/articles | title | bear | — | — |
| 8 | tes.com | not opened | — | — | — |
| 9 | thestatesman.com | 403 | bear as "emotional lifeline" by title | — | — |
| 10 | distractify.com | title | TikTok "why teddy bears were invented" | — | — |
Also fetched giftstoindia24x7 Teddy Day history (retailer, outside top 10): lists the 8 days, no origin.

Weak count: 8 of 10 (off-intent or unreadable). 9 of 10 answer the bear question or another day.

Gap: nobody states "no documented founder" up front or dates the custom's appearance.

## Phase 2 — angle
Only result answering the literal question first, then dating what can be dated (Ngram 2011 Propose Day; Wikipedia article 15 Feb 2026), with Singles' Day as a documented comparison of a founder-less commercial day.

## Phase 3 — sources
- Google Books Ngram JSON (English, smoothing 0, 1995–2022): Teddy Day 2005 0.05 / 2011 0 / 2016 0.24 / 2019 0.55 / 2022 1.67; Propose Day zero 1995–2010, 2011 0.05, 2016 0.05, 2019 0.10, 2022 0.46; Kiss Day 0.05 / 0.15 / 0.52 / 0.50 / 1.25. Hug Day, Promise Day too noisy (pre-2000 hits). en-GB corpus nearly empty.
- Li, Wang & Gu 2025, PLOS ONE, PMC12180630, full text via Europe PMC — Singles' Day date from four 1s; not traditional/official/popular before Alibaba 2009; "Jie" need not have authoritative origin; Erb 1985 Christmas 1891; n=686, >98% participated, ~80% almost every time.
- NPS Origin of the Teddy Bear (one line on 1902).
- Wikipedia "Valentine's Week": MediaWiki API, first revision 2026-02-15T11:49:39Z by AnkS ("New article"); History section cites only news coverage (Indian Express 2025, HT 2026, Deccan Herald); short description "Romantic celebration in India". Not linked (Wikipedia entity-only rule).

Tried and failed: Leipzig corpora API (connect timeout), Google Books volumes API (daily quota 429), theconversation.com Thanksgiving piece (404). findpapers queries: "invented tradition holiday commercialization", "White Day Japan chocolate gift reciprocity", "Valentine's Day India consumer culture youth", "commercial calendar holidays retail marketing"; Europe PMC: "invented tradition" Hobsbawm (hits SAGE/Elsevier-banned or off-topic). Lukose and Siddiqui (used in valentine-week post for the same point) deliberately not reused.

## Overlap
valentine-week (b1) has "Who started Valentine Week?" (Lukose, Siddiqui); rose-day-history has a claims-check H2. This post uses different sources and frames its claims list as "answers that fall short". 1902 story kept to one line. ngram.mjs: 0.

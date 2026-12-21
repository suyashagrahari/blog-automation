# Research brief: rose-day-quotes-tamil

Keyword / anchor: rose day quotes in tamil (PLAN row 120, writer I). Language: ta. Phenomenon: Tamil romantic poetry.

## Phase 0: first-party data
facts.md (2026-09-24 block) has no Rose Day, quote or language data. One line bears on how a quote is read: 48.3% of page views on a phone (27,725 of 57,456). factsUsed = 1; the 3-fact gate fails honestly (structural).

## Phase 1: SERP (21 Dec 2026)
- `node scripts/serp-ddg.mjs "rose day quotes in tamil" --region in-en --n 10` → "no results parsed". Not retried.
- One WebSearch, "rose day quotes in tamil India" (US index, not the Indian Google SERP).
- Inventory ranking_urls (older snapshot): rekhta top-sher (competitor), Pinterest pin, shayarii.com. Not fetched.

| # | URL | Read? | Structure / answer position | Why it ranks | What it misses |
|---|---|---|---|---|---|
| 1 | aigift.alibaba.com/quotes/rose-day-quotes | fetch failed | product/AI gift page | domain strength | off-intent; counted weak |
| 2 | geeksforgeeks.org/?p=1123788 | yes | resolves to home page | domain strength | no content; title says 2024 |
| 3 | thequint.com rose-day-2020 | yes | ~500 words, English wishes + image cards | news domain | 2020, no Tamil, no sources |
| 4 | helloswanky.com/blogs/quotes/tamil-quotes | yes | ~4,400 words, 9 H2 themes of general Tamil quotes | only Tamil-script page in the set | no rose, no Roman, no meanings, no authors; incoherent lines ("love and patience ... the three angles") |
| 5 | vedantu.com/blog/rose-day | yes | ~1,800 words: date, history, colours, wishes, gifts | domain strength, freshness label | headed 2026; unsourced "originated in Western countries", "officially recognized"; no Tamil |
| 6 | goodreads.com/quotes/tag/tamil | 202 empty | — | domain | not Rose Day |
| 7 | 1800flowers rose-quotes | not read (US florist, off-market) | — | — | — |
| 8 | thequint happy-rose-day 2021 | not read (same domain as #3) | — | — | stale year in title |
| 9 | indiacsr.in rose day messages | yes | ~2,300 words, "75+" English lines, headed 2025 | length | no Tamil, no sources |
| 10 | theecards.com rose-day-quotes | yes | ~8,000 words, 9 H2 groups of English quotes | volume + e-card product | no Tamil |

Weak: 9 of 10 (only helloswanky has Tamil script, and no Rose Day line).

## Phase 2: gaps
Table stakes: a list of short romantic lines, a date line, colour meanings. Gaps: Tamil-script Rose Day quotes; Roman + gloss; dictionary checks; Tamil-only wordplay; a sourced classic line; honesty that colour meaning is custom.
Fan-out: Tamil word for rose; Happy Rose Day in Tamil; quote for new love / long marriage / friend / self; is Bharathiyar free to quote; date of Rose Day 2027.
Angle: wins by being the only Tamil Rose Day page whose lines are original, sorted by rose part, printed script + Roman + English, built on Wiktionary-checked double meanings (மணம் scent/marriage, முள் thorn/clock hand, இதழ் petal/lip), with one Bharathiyar couplet sourced to Wikisource.

## Phase 3: sources
- Wiktionary ரோஜா, இதழ், மணம் (+ ~40 other words checked, listed in structuralLimitations). Tamil Lexicon (DSAL) unreachable all day: connect timeout.
- Tamil Wikisource, Kannan Pattu 16 "கண்ணம்மா - என் காதலி - 1", stanza 2: "சோலை மல ரொளியோ - உனது / சுந்தரப் புன்னகை தான்". Fetched via the MediaWiki API, copied as printed.
- Sivanarutselvi A (2022), "Love in the Poems of Bharathiyar", IRJT 4(S-11):224-229, doi 10.34256/irjt224s1132 — abstract only (Crossref); PDF served a loading page.
- Bharati's death date (11 Sep 1921) and "Kannan Pattu ... composed during 1912": en.wikipedia Subramania Bharati (read via API; not linked or listed: en.wikipedia at batch cap).
- findpapers.mjs queries: "Tamil love poetry akam flowers"; "flowers Sangam literature tinai landscape"; "Bharathiyar Kannan Pattu love poetry"; "Tamil romantic poetry". Results: Brill chapters (not OA), IJST, IJSR (banned), T&F GeoHumanities (banned), IRJT (used, abstract).

## Overlap
Read H2s/tables of hug-day-quotes-tamil, kiss-day-quotes-tamil, chocolate-day-quotes-tamil, valentines-day-poem-in-tamil, valentines-day-quotes-for-husband-in-tamil, and rose-b1 rose-day-quotes / -wishes / -quotes-with-images. None uses Bharathiyar, rose-part words or the மணம் pun. ngram.mjs: 0 shared 8-grams after rewrites.

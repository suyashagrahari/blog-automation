# Research — rose-day-meaning-in-hindi (row 25, writer E, 22 Dec 2026)

Keyword: what is rose day in hindi · phenomenon: festival explanation in Hindi · language: hi

## Phase 1 — SERP
- `scripts/serp-ddg.mjs` run once: parsed nothing.
- One WebSearch, "what is rose day in hindi India", 22 Dec 2026 (US index, not Indian Google).
- Top 3: navbharatlive (Hindi), navbharatlive (Hindi), indiatvnews topic (English) → 2 of 3 Hindi-script; amarujala (#4) Hindi too. Body written in Hindi per BRIEF §6.

| # | URL | Words | What it does | Why it ranks | What it misses |
|---|---|---|---|---|---|
| 1 | navbharatlive 868116 | 836 | Hindi: why Rose Day first; Nur Jahan; Queen Victoria; colour meanings | Hindi news authority, exact Q&A headings | No source for any origin claim; no date for 2027; no how-to |
| 2 | navbharatlive 1118895 | 876 | Hindi: Jahangir sent tons of roses daily; Victoria gave roses to Albert, "from then on 7 Feb" | Same | Invented-looking origin; no source; no consent note |
| 3 | indiatvnews topic | 1,554 | English headline list 2022–2026 | Topic-page authority | No explainer |
| 4 | amarujala 2026 | 1,332 | Hindi: Aphrodite/Venus, "popular in India after 1990" | Big Hindi daily | No source; 2026 date stale |
| 5 | thehansindia 2026 | 1,284 | English colour meanings | News authority | Stale year; colour meanings only |

Counts across the 3 Hindi pages: "रोज डे" 38, "रोज़ डे" 1, "गुलाब दिवस" 0; Nur Jahan in 2/3; Victoria in 2/3; 1990 in 1/3; source/स्रोत 0/3.
Weak count 10/10 (stale year, unsourced origin, or off-intent). Table stakes: date, meaning, who gives roses to whom, how to wish. Gaps: honest "no documented origin", claim check, Hindi name (गुलाब दिवस) with dictionary note, costs with dates, consent note, emoji guidance.

## Phase 2 — Angle
The only Hindi explainer that checks rather than repeats the Nur Jahan / Victoria / 1990 claims, with McGregor notes on दिवस and रोज़/रोज, Unicode 🌹 vs 🥀, and dated cost estimates.

## Phase 3 — Sources (fetched 22 Dec 2026)
- McGregor, Oxford Hindi-English Dictionary (DSAL): दिवस p.497 "a day; particular day, anniversary"; रोज़ p.872 "[P. roz] a day; daily"; रोज p.872 "Brbh. Av. weeping"; उपहार p.129 "a complimentary gift". (Precomposed ज़ U+095B needed for the रोज़ query.)
- Unicode emoji-test.txt (latest): 1F339 🌹 E0.6 rose; 1F940 🥀 E3.0 wilted flower; 1F490 💐 E0.6 bouquet; 1F33A 🌺 E0.6 hibiscus.
- Date: Python `datetime` — 7 Feb 2027 = Sunday (47 days from 22 Dec 2026; not printed).
- Peer-reviewed search: findpapers.mjs "Valentine's Day India youth", "Valentine's Day Hindu nationalism India", "Valentine's Day celebration consumption"; Crossref "Valentine's Day India", "…youth consumer culture", "…Hindu right opposition"; Europe PMC '"Valentine's Day" AND India AND OPEN_ACCESS:y' → only Frontiers/Elsevier (banned), SAGE (banned) or off-topic. Recorded as structural fail.
- Platts DSAL romanised "roz" query: no result (not used).

## Overlap
priorOverlap read: rose-color-meaning-hindi (colours, Platts गुलाबी), happy-rose-day-all-of-you-meaning-hindi (सब/सभी, group messages), rose-day-quotes-in-hindi (ishq/gul register). Also valentine-week-in-hindi (8-day list, Lokniti), propose-day-meaning-in-hindi, rose-day-history (b1; gulab = rose-water). None of their points, tables or sources reused. ngram.mjs: 0 shared 8-grams (Devanagari tokenised by the script into matra-split fragments; all hits rewritten).

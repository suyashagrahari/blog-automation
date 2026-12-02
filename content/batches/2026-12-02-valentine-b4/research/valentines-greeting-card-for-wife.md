# Research brief: valentines-greeting-card-for-wife (PLAN row 186)

- Target query: "valentine's day greeting card for wife" (anchor: "valentine's day for wife greeting card", SERP not measured, 1-search budget)
- Measured: 2 Dec 2026, WebSearch (US) x1. Pages fetched via ctx_fetch_and_index; r.jina.ai for 403/404 pages.

## Phase 1: SERP

| Pos | URL | Type / words | Answer position | Data and date | Format | Why it ranks | Where it lags |
|---|---|---|---|---|---|---|---|
| 1 | walmart.com/ip/574962015 | Product listing (American Greetings card), ~300 words of specs | n/a, pre-printed verse | $8.83, 4.6 stars from 13 ratings | Specs bullets | Retail authority, exact title match, transactional intent | No writing advice, no comparison, no sources |
| 2 | hallmark.com ... 899VEE9005 | Product page, nav-heavy | n/a | Snippet $8.99 | Product page | Hallmark authority; 8 of the top 10 are Hallmark wife-card URLs | Same as #1; no 2027 posting dates |
| 3 | hallmark.com ... 999VEE9045 | Product page (jina redirected to tracker; snippet only) | n/a | n/a | Product | Same as #2 | Same |
| 4 | hallmark.com ... 799VEE8975 | Product page (snippet only) | n/a | n/a | Product | Same | Same |
| 5 | hallmark.com ... 899VEE7174 | Product page (snippet only) | n/a | n/a | Product | Same | Same |
| 7 | theknot.com/content/happy-valentines-day-message-for-wife | Informational message list, published 2023-12-19 | "How to write a card" section first, then lists | None cited | Message lists by tone, quotes, poems, sample letter | Wedding-vertical authority | 3 years old, unsourced, sorted by tone not situation, no format/cost comparison, no mailing dates, no India |

Rest of top 10: 4 more Hallmark product pages. Lower results: cardfactory.co.uk, bluemountain.com and americangreetings.com ecards (403, snippet only; AG says ecards arrive instantly; Blue Mountain offers an AI message generator).

Weak count in top 10: 9 (all product listings, which give no guidance, comparison or sourced facts). Cannibalisation: at most 1 shared URL (The Knot) with any prior Valentine post's serp; below the 4-URL gate.

## Phase 2: gap

- Table stakes: what to write inside, sample lines.
- Gap: no page compares paper vs handmade vs digital for a wife; none cites research on handwritten vs typed; none gives US posting cut-off for Sunday 14 Feb 2027 (Presidents' Day Mon 15 Feb); no India price bands.
- Stale: The Knot page dated Dec 2023.
- Fan-out sub-queries: what to write; how long; handwritten vs typed; handmade worth it; cost; when to mail; using ChatGPT; bad handwriting; digital card when living together; is there a template.
- Angle: wins by being the only non-product result that weighs the three formats against handwriting research, including the null 2025 field result, using SubhSandesh's 88-word median letter and 2.5-hour edit gap.

## Phase 3: sources (all fetched)

1. Kim, Son & Nam 2019, Archives of Design Research 32(2), CC BY-NC, https://www.aodr.org/xml//19708/19708.pdf: 8 couples (avg age 24.6) compared a pen-and-paper Tele-Handwriter, shared canvas and IM; handwriting delivered effort and sincerity; intro notes handwriting is still preferred for love letters and greeting cards. Full text read. Used once before (b-rakhi-2027), not in batches 1-3 of Valentine.
2. Adena, Huck & Neyse 2025, Experimental Economics 28(4), CC BY, cambridge.org: past donors 19.3% (handwritten postcards) vs 18.7% (printed), not significant; N = 10,000 across two field studies. Full text read.
3. Yin, Jia & Wakslak 2024, PNAS 121(14), europepmc PMC10998586: AI messages made recipients feel more heard, but less heard when labelled AI. Abstract + full-text XML read. jcheck: PNAS 0 posts in b4.
4. USPS Mail & Shipping Services: First-Class letters from $0.82, 1-5 days (generic stat; swap-test risk with sibling card rows, recorded as a failure).

Search terms tried (Europe PMC REST and findpapers.mjs): "handwritten vs digital messages perceived effort", "handwritten note warmth recipient", handwriting AND (warmth OR effort OR authenticity), AI-generated message AND relationship AND effort, greeting card OR love letter, handmade AND love AND perceived, "effort heuristic", costly signal romantic. Most hits were Frontiers/SAGE (banned) or off-topic; Reif et al. 2025 PNAS (AI-use penalty, workplace) rejected on swap test.

First-party facts used: 88-word median miss-you letter (n = 214); 2.5-hour median first-save-to-last-edit (apology dashboard, n = 1,396); love-gf 29.7% of views; 48.3% phone opens; 38.5% password-protect.

Sibling/prior overlap checked: b1 valentines-day-cards (formats + AI section; no shared sources, different table and situations), b2 valentines-day-wishes-for-wife (situations avoided), b2 love letter (Hindi), b3 ideas-for-wife, b4 date-ideas-for-wife. b4 card siblings (husband, boyfriend, anonymous) not on disk at write time.

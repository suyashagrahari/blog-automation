# Research brief: valentines-card-for-boyfriend (PLAN row 184)

- **Keyword targeted:** valentine's day card for boyfriend
- **Anchor keyword:** valentine's day for boyfriend card (SERP not measured; one-search budget)
- **Measured:** 2 December 2026, 1 WebSearch (US). Top 5 read with ctx_fetch_and_index; theknot and adobe returned 403 directly and were read through r.jina.ai.

## Phase 0: first-party facts (facts.md, not regenerated)

| Fact (verbatim line in facts.md) | Where used |
|---|---|
| Median miss-you letter length: 88 words; the longest is 1,024 words, n=214 — measured 2026-09-25 | First paragraph; table benchmark column |
| 48.3% of shared pages are opened on a phone (27,725 of 57,456 views) — measured 2026-09-24 | Second paragraph (inside first 150 words); wrong-choice section |
| Median gap between a miss-you page's first save and its last edit: 2.6 hours, n=214 — measured 2026-09-25 | Handwriting section (draft and revise) |
| #3 page type: "I love you" page (/love-gf) — 1,182 created, 22.7% of all pages — measured 2026-09-24 | Wrong-choice section (template built for a girlfriend) |
| 214 "I miss you" pages created on /missyou-gf since 2026-07-28, ... | Caveat next to the table (two months of data) |

No Valentine's-specific usage data exists; none is implied.

## Phase 1: SERP

8 of the top 10 are retailer category or single-product pages (cardfactory ×2, lovepop, hallmark ×3, zazzle, boomf). The query is mostly transactional.

| # | Page | Covers | Why it ranks | Where it lags |
|---|---|---|---|---|
| 1 | theknot.com/content/happy-valentines-day-message-for-boyfriend | Lists of cute / first-Valentine / LDR messages, quotes, a sample letter and a limerick (published 2023-12-15) | Authority, exact title, long list with jump links | Stale; no card-size or length guidance; generic tips; fixed lines; no sources |
| 2 | cardfactory.co.uk boyfriend category | Product grid from £1.99, style filters | Exact-match UK category | No writing guidance at all |
| 3 | adobe.com/express … valentines-day | 80 generic messages, 3 tips ("be specific", "short but sweet") | Authority, fresh timestamp, copyable lines | Not boyfriend-specific; "short" has no number; clichéd lines |
| 4 | lovepop.com boyfriend category | Pop-up cards, FAQ (personalise for $5, "1–3 stamps") | Exact-match category, FAQ | No wording help; postage answer ignores the USPS rigid/square-card surcharge rule |
| 5 | hallmark.com product 699VEE8875 | One 5" × 7.25" card with a ~95-word printed sentiment | Brand authority | Single product; no help writing your own message |

Positions 6–10: two more Hallmark products, zazzle, cardfactory "for him", boomf; all product/category pages.

**Weak in top 10:** 8 of 10 (product pages with no writing guidance).
**Cannibalisation:** max 1 shared URL with any prior Valentine post's `batchMeta.serp` (theknot, adobe). Below the gate.

## Phase 2: gap and angle

- Table stakes: message ideas by tone/stage, a nod to personalising.
- Gap: nobody says how many words fit a given card, gives a short structure with per-line budgets, or warns that square and pop-up cards cost extra to post in the US.
- Fan-out sub-queries: what to write; how long should it be; how much fits a small card; what to write on a first Valentine's / long distance; handwriting / pen / mistakes; post or hand over; is a card or a page right.
- **Angle:** wins by being the only post that sizes the message to the paper (≈12 / 60 / 95 / 140 words for tag / A6 / 5 × 7 / A5 panels) with a four-line formula carrying a word budget per line, benchmarked against SubhSandesh's 88-word median miss-you letter (n = 214).

Overlap check: b1 `valentines-day-cards` (formats + stage lines, uses PNAS gratitude megastudy and "80–120 words fits a folded card"), b2 `valentines-day-love-letter-for-boyfriend` (5-part letter, length table), b3 `valentines-day-ideas-for-boyfriend`, b1 Kannada wishes, b3 Hindi messages, b4 siblings `valentine-week-day-wise-for-boyfriend`, `valentines-card-for-husband`, `valentines-greeting-card-for-wife`. No lines, list items, table design or sources reused; PNAS megastudy deliberately avoided because b1 makes the same claim with it.

## Phase 3: sources (all fetched)

| Source | What it supports | Notes |
|---|---|---|
| Hansom & Guerrero 2025, IJERPH 22(7):1056, PMC12294133 (europepmc.org) | 80 Navy partners; 20 min affectionate writing weekly × 3 weeks → less preoccupied attachment vs innocuous/no writing | Full text read via Europe PMC REST; CC BY; effect is on the writer; small specific sample |
| USPS DMM 101 (pe.usps.com) | Aspect ratio < 1.3 or > 2.5, clasps, rigid pieces, uneven contents → nonmachinable surcharge; letter max 11½ × 6⅛ × ¼ in | Undated page; read 2 Dec 2026; also used in 5 earlier Halloween posts (swap-test failure recorded) |
| W3C CSS Paged Media L3 (w3.org, cap-exempt) | ISO A5 = 148 × 210 mm | Reference instrument only; iso.org 403'd |

Searches tried (Europe PMC REST, findpapers.mjs): "expressive writing affectionate communication", "affectionate writing", "affectionate messages", "gratitude letter", "expressive writing" + couple/romantic, "handwritten" + recipient/warmth, "greeting card", "words of affirmation", gratitude + romantic partner. Rejected: PLOS ONE / Sci Rep / Behav Sci (FULL in b4), SAGE and Taylor & Francis titles (banned; includes Floyd's affectionate-writing trials), BMC Psychol love-language paper (used by sibling), Psych J 2024 (married-couple coping gratitude, off-subject).

## Method note for the word estimates

Usable panel = card minus 1 cm margins; lines = height ÷ 8 mm; words per line = width ÷ 2 cm (≈5 letters + space in medium handwriting). Tag 70×35 → 4×3 ≈ 12; A6 85×128 → 16×4 ≈ 64; 5×7 107×158 → 19×5 ≈ 95; A5 128×190 → 23×6 ≈ 138. Labelled EST in the body; not tested on physical cards.

## Brief claims checked

- Valentine's Day 2027 = Sunday 14 Feb (1 Jan 2027 is a Friday → 1 Feb Monday → 14 Feb Sunday): correct.
- 74 days from 2 Dec 2026: correct (29 + 31 + 14).
- No brief claim found false for this row.

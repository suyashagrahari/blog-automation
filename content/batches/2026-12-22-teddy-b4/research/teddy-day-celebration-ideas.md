# Research brief — teddy-day-celebration-ideas (row 21, writer E)

Keyword: teddy day celebration ideas · anchorKeyword: same · language: en · phenomenon: couple rituals and relationship satisfaction

## Phase 0 — first-party data
facts.md (current block, measured 2026-09-24) has no Teddy Day / Valentine Week data. Only one line genuinely bears on the long-distance plan: 48.3% of shared-page views are on a phone (27,725 of 57,456). factsUsed = 1 → recorded as a structural fail. `npm run facts` NOT run (BRIEF §3).

## Phase 1 — SERP (22 Dec 2026)
- `node scripts/serp-ddg.mjs "teddy day celebration ideas" --region in-en --n 10` → "no results parsed".
- One WebSearch: "teddy day celebration ideas India" (serves a US index). 17 results.

| # | URL | Words / structure | Answer position | Why it ranks | Where it lags |
|---|---|---|---|---|---|
| 1 | oneindia.com …valentines-week-2024-unique-ideas-to-celebrate-teddy-day… | ~550 words, 6 H2s (5 gifts + 1 restaurant promo) | ideas start after intro | exact-match title, news domain | 2024, gifts posing as celebration, no prices, no LDR |
| 2 | giftstoindia24x7.com/a/teddy-day-history-celebration | ~4,000 words over all of Valentine Week | Teddy Day section buried | length, retailer internal links | sells product, unsourced colour symbolism |
| 3 | cherishx.com/experiences/across-india/teddy-day | listing + ~300 words slang copy + FAQ | none | commercial landing page | no editorial plan, product prices only |
| 4 | indiatvnews.com …teddy-day-2024-five-innovative-ideas… | ~450 words, 5 H3 (picnic, teddy spa, fashion show, scavenger hunt, donations) | after one-para intro | news authority, "ideas to celebrate" phrasing | 2024, childish ideas, hospital donation advice unchecked, no costs |
| 5 | indiatvnews.com …teddy-day-2026-…5-creative-ways… | ~350 words, date + 5 ways | para 2 | news authority, date + ideas | 2026 date, generic, repeats hospital donation advice |
| 6 | orissapost.com/teddy-day-2025 | 5 gift ideas | — | regional news | gift list, stale |
| 7 | blog.swiggy.com (Babique) | gift / date / surprise / wishes | H2 2 | brand blog | sells soft toys, no budgets |
Others: sundayguardianlive x2 and apnlive (wishes), asianet x2 (galleries), telanganatoday (school report), mapsofindia, navbharatlive (date), fnp (National Teddy Bear Day — competitor, not cited), giftstoindia24x7 location listings.
Weak/off-intent in top 10: 8.

## Phase 2 — gap analysis
- Table stakes: a list of ideas (picnic, date night, surprise, donation, long-distance delivery), Feb 10 date, warmth framing.
- Gaps: no budget per idea; no hours for a working Wednesday; no same-city vs long-distance split; no book-by dates; no research; two pages tell readers to donate teddies to hospitals without noting that hospitals often refuse soft toys.
- Fan-out: cheap teddy day ideas; teddy day at home; teddy day long distance; teddy day with friends; how to make it a tradition; donating teddies.
- Angle: wins by sorting plans by budget, distance and evening hours with dated deadlines, correcting the donation advice with NHS guidance, grounded in couple-ritual research.

## Phase 3 — sources (all fetched 22 Dec 2026)
1. Crespo, Davide, Costa & Fletcher (2008) *Personal Relationships* 15:191–203 (Wiley) — 150 married couples, Portugal; ritual investment ↔ relationship quality and closeness; mediation significant for women not men. ABSTRACT ONLY (Crossref metadata); paywalled. Not used in any earlier post (grep).
2. Haase et al. (2023) *Annual Review of Developmental Psychology*, PMC11210602 — full text; positivity resonance as building block of relationship satisfaction; capitalization/responsiveness protect older couples from shared physiological stress. Used once before (halloween-b7, different occasion/point).
3. Sheffield Children's NHS FT, play-equipment donation guidelines — no second-hand toys in any condition (infection control); new soft toys only as presents, not ward use.
Rejected: savoring meta-analysis PMC12968602 (propose-day-journal-ideas makes the same point); PMC12070146 partnership-appreciation trial (5+ Valentine-week posts, same point); PMC13695652 holiday-labour study (6 posts, same point); Crespo-adjacent PAT/couple-time papers in SAGE (banned).
Searches tried (findpapers + Europe PMC REST): "couple rituals relationship satisfaction", rituals/couples title search, capitalization positive events couples, date night / couple time in Wiley family journals.

## Calendar checks (python)
2027-02-10 Wednesday; 2027-01-15 Friday; 2027-01-25 Monday; 2027-02-05 Friday; 2027-02-08 Monday; 22 Dec 2026 → 10 Feb 2027 = 50 days.

## Overlap control
priorOverlap read: teddy-day-ideas-him (6 do-together ideas incl. claw machine, clue hunt, rooftop picnic), teddy-day-ideas-boyfriend (8 time-slot plans, sunset table), teddy-day-gift-ideas (deadline-sorted gifts). None of their ideas, table columns or sources reused. Siblings (decoration, picnic, games, cake) not yet on disk when drafted; this post deliberately leaves picnics, games, decor and cakes to them. ngram.mjs: 0 shared 8-grams.

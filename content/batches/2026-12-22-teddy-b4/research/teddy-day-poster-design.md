# Research brief — teddy-day-poster-design

Keyword: **happy teddy day poster** · Row 14 · Writer C · 22 Dec 2026
Angle (PLAN): design a Teddy Day poster (school, office, shop window): hierarchy, sizes, free tools.

## Phase 0 — first-party data
No poster/event or Teddy Day data in facts.md. factsUsed empty (structural fail).

## Phase 1 — SERP
`serp-ddg.mjs`: first run returned results (only #10, shutterstock National Teddy Bear Day images, captured); re-run parsed nothing. ONE WebSearch "happy teddy day poster design India" (22 Dec 2026; US index).

| # | Page | Type | Read? | Why it ranks | What it misses |
|---|---|---|---|---|---|
| 1 | adobe.com/in/express Children's Day poster maker | tool (competitor) | yes, ~1,040 words | poster-maker intent, India locale | wrong occasion; no design reasoning |
| 2 | behance.net/mgbhargava | portfolio | 403 | — | — |
| 3 | canva.com India Republic Day posters | tool (competitor) | no | poster intent | wrong occasion |
| 4 | template.net Happy Teddy Day Flyer | template | yes, ~630 words | exact occasion | file formats only, no guidance |
| 5 | behance analytics | duplicate | — | — | — |
| 6 | asianet Teddy Day 2023 | wishes | read for sibling row | phrase | no poster content |
| 7 | sundayguardianlive ?p= | wishes | — | — | — |
| 8 | adobe.com holidays collection | template collection | no | — | — |
| 9 | apnlive | 403 | — | — | — |
| 10 | sundayguardianlive Top 50+ | wishes | read for sibling row | — | — |
Also: craftyartapp teddy-day-quote/2 (rank 14; template app, ~7,500 words of wishes).
Weak: 10 of 10 for a design how-to.

## Phase 2 — gap
Table stakes: ready layout, text + teddy image, sizes. Gap: reading order, hierarchy proportions, venue-specific sizes and letter heights, audience-appropriate wording (school/office/shop), contrast, placement and timing.
Fan-out: what to include; size; letter height; what people read first; school suitability; office wording; colours; where to hang; when; print cost.

## Phase 3 — research (fetched 22 Dec 2026)
- Konovalova & Petrova 2023, J Eye Mov Res, PMC10874607 (full text): 55 Russian participants; first fixation on text 86% (1,094/1,270), headline 88% of those. NOTE: its pun-rating finding is already used by chocolate-b1 chocolate-day-caption, so not cited for that here.
- Schmälzle et al. 2023, PLOS ONE, PMC10688884 (full text): 40 participants, 20 VR billboards; recognised 14.6 free-viewing vs 7.1 with trash-counting task.
- de Jong 2022/2024, Eye, PMC10764321 (full text): Snellen 1862; 5-arcmin letters; "arbitrarily assumed". 5-arcmin height computed: 1 m 1.45 mm, 3 m 4.36 mm, 5 m 7.27 mm.
- Contrast pairs computed by script (WCAG relative-luminance formula): 10.67, 5.62, 3.3, 2.23.
Dropped: W3C WCAG 1.4.3 thresholds (same URL/point already in propose-day-images-wife and chocolate-day-quotes-images); JEMR 2026 PMC13398171 (same point in promise-day-quotes-images, hug-day-quotes-images); FHWA MUTCD legibility index (site timed out); ISO 216 page (403).

## Checks
capcheck/jcheck clean for this slug. ngram: 0.

## Phase 8 remediation (23 Dec 2026)
- Cut Snellen/Eye 2022 (PMC10764321): diwali-b1 diwali-poster-ideas makes the same 5-arcmin / 4.4 mm point. Cut JEMR 2023 (PMC10874607): chocolate-day-caption and halloween-b3 use it for the same text-first/headline points.
- Added Erren & Bourne 2007, PLoS Comput Biol (PMC1876493; full text via Europe PMC REST): Rule 2 ten seconds, Rule 3 title as headline, Rule 7 white space, 24-pt floor, eye level. Added inkscape.org/about (vector, PDF export, GPL).
- FHWA MUTCD (2009 Part 2A) fetch timed out again; Instagram help page is script-rendered (4:5 size labelled our working size).
- Replaced office donation line and school FAQ (owned by sibling teddy-day-board-decoration).

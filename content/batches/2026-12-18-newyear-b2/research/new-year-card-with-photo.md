# Research — new-year-card-with-photo (writer H, 19 Dec 2026)

Keyword: new year card with photo. PLAN angle (photo choice, crop and resolution by card size, layout, privacy, wording) changed in emphasis: the Christmas b2 analog already covers single-photo pixels by card size, phone shooting tips, blink maths, location metadata and order dates, so this post centres on what is New Year-specific: a year-in-review grid (1, 4, 6, 9 or 12 photos), tile maths, face size, composition, midnight photos.

## SERP (WebSearch, US index, standard, 1 search, 19 Dec 2026)
Transactional SERP. No matching SERP in serps.md. Order is not a Google position.
1. partyideas.punchbowl.com/p/photo-new-years-cards
2. minted.com product (403)
3. photobox.co.uk/personalised-cards/new-year
4. photobox.co.uk/shop/cards/new-year-cards (same page)
5. shutterfly.com/ideas/tag/new-years-card (404)
6. photobox.co.uk (duplicate)
7. hallmark.com Fresh Starts flat photo card ($14.95 product)
8–10. minted.com products, zazzle.com product; also paperlesspost category, shutterfly cute-new-year-card.
Weak in top 10: 4 (duplicates, 403, 404).

## Pages read in full: 5
| Page | Length / structure | Direct answer | Formats | Why it ranks | What it misses |
|---|---|---|---|---|---|
| Punchbowl | ~420 words; H1 + product grid | "send a New Year photo card" | eCard grid | Domain, exact title | No how-to at all |
| Photobox (UK) | Shop page, ~600 words of copy among product tiles; H2s Create / Personalised / Buy | "show off just what a great year you've had" | Product tiles, delivery table | Exact-intent shop, UK domain | No guidance on photos, sizes or layout |
| Hallmark product | ~830 words incl. specs, returns | Product, $14.95 | Specs | Brand domain | Single product |
| Shutterfly cute-new-year-card | ~1,240 words; product grid + 5 FAQs | FAQ: candid smiles, bright lighting, props | FAQ schema | Domain, FAQ | No sizes, no grid maths, no privacy |
| Paperless Post category | ~680 words, 255 designs listed | none | Grid | Domain | No guidance |
Read in place of: Shutterfly cute-new-year-card for the tag page (404); Paperless Post for Minted (403).

## Gaps closed (what we add)
- One photo vs year-in-tiles decision (1, 4, 6, 9, 12).
- Computed tile sizes, pixel needs and crop loss for four grids on a 5 × 7 card (script below).
- Face-size limit in small tiles (about 4 mm for five people in a 1.42 in tile).
- Group composition from Robinson (1869), primary text; group attractiveness study (1,005 raters).
- Midnight/low-light fixes; five privacy crops (none of the five pages mention either).
- 10 original captions under 8 words (counted), incl. a 2028 leap-year line (29 Feb 2028 = Tuesday, computed).

## Computation (JS, 19 Dec 2026)
5 × 7 portrait, margin 0.25 in, gap 0.125 in. Tile = (5 − 0.5 − (c−1)·0.125)/c by (7 − 0.5 − (r−1)·0.125)/r.
2×2: 2.19 × 3.19 in → 656 × 956 px @300, 328 × 478 @150, crop from 3:4 = 8%.
2×3: 2.19 × 2.08 → 656 × 625; 328 × 313; 29%.
3×3: 1.42 × 2.08 → 425 × 625; 213 × 313; 9%.
3×4: 1.42 × 1.53 → 425 × 459; 213 × 230; 19%.
1,200 × 1,600 copy in a 2×2 tile: min(1200/2.19, 1600/3.19) = 502 ppi. 12 MP = 3,024 × 4,032.
Face size: 1.42 in / 5 people ≈ 0.28 in each; face ≈ half ≈ 0.14 in ≈ 3.6 mm (our estimate).

## Analog check: christmas-card-with-photo (Christmas b2, live)
Its table is single-photo pixels per card size (5×7, 4×6, 4×8, square, A6) with "Multiply the card's inches by 300" and a Nature Communications acuity study; also blink maths, phone tips, order dates, location metadata. This post has no single-photo size table, no acuity study, no blink maths, no EXIF/location advice, no order dates; resolution wording is per tile. The one shared number is the 12 MP = 3,024 × 4,032 dimension (an arithmetic fact). NY b1 new-year-card-ideas lists photo cards as an idea and covers USPS shapes: no overlap.

## Sources
1. Robinson HP. Pictorial Effect in Photography (London: Piper & Carter, 1869). https://archive.org/details/pictorialeffecti00robi (exempt host). Chapter "Portraiture — Groups — Proportion" read in full text file; quotes checked. Not used in any batch before.
2. Peng C, Mao Y, Pagliaro S, Roberts S, Livi S. Healthcare (MDPI) 2020;8(3):344. https://europepmc.org/article/PMC/PMC7551192 (CC BY, full text via NCBI). 1,005 Chinese participants; GA effect and cheerleader effect replicated; small effects. Used once before (valentine-b1, different point); not banned.
Wikipedia entity: Henry Peach Robinson (Q574144).

## Rejected
Ward et al. 2018 selfie nasal distortion (used for the same point in Halloween b4/b5); sharenting papers PMC11290302 / PMC11523799 / PMC10809786 (same privacy point in Halloween/Christmas caption posts); Amestoy 2010 mirror-image faces (Frontiers); Library of Congress photo care pages (403); archives.gov photo pages (banned/404); Apple Night mode guide (could not reach the page).

## Facts
None fit; factsUsed empty.

## Owner recheck
None (no platform rules or postal dates in this post).


## Remediation (Phase 8, 19 Dec 2026)

Fixed: table redesigned (dropped the 300/150 ppi + crop-loss design that mirrored Christmas b2's christmas-card-with-photo; now pixels, face width, people per tile); face size recomputed (5 across a 1.42 in tile = 2.4 mm, not 4 mm; face ~1/3 shoulder width, our approximation); crop losses 9/29/9/19% stated in text; midnight bullets and privacy list rewritten (Christmas b2 had flash-off, prop-it-up, darker-prints and house-number/school-badge points); 'from editing our own photos' removed; Peng: 'first reported in the US' (not in paper) replaced by Walker and Vul; Robinson 'same height' quoted exactly. Caption '366 days' replaced (sibling 2028 posts use it). Words 1,776 -> 1,784.

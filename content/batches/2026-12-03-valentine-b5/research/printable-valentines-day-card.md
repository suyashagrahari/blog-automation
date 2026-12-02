# Research brief — printable-valentines-day-card

- **Keyword:** happy valentines day card printable (anchor: happy valentines day card)
- **Row:** PLAN.json 210 · language en · templateUrls /happy-valentines-day, /happy-valentines-day-premium, /happy-valentines-day-ultra
- **Phenomenon searched:** print production basics (paper weight, bleed)
- **Measured:** 3 Dec 2026 · 1 WebSearch (US, standard) · 0 Firecrawl · no browser tools

## Phase 0 — first-party facts

No Valentine or printing data exists in facts.md. Used (verbatim in factsUsed):

1. Raksha Bandhan 2026 lead time (n = 89): 49.4% built on the day, 27.0% the day before. Labelled in prose as Raksha Bandhan data used as the nearest occasion analogue. Supports the print-by date for a Sunday Valentine's Day.
2. 48.3% of shared pages opened on a phone. Supports "when a link card works better".
3. Average 11.1 views per created page. Supports the reopen argument for a link card.

Two of these sit inside the first 150 words (word positions ~95 and 134). No table column carries first-party data: recorded as a failed audit item.

## Phase 1 — SERP (top 10 as returned)

1. adobe.com/uk/express/templates/card/valentines-day
2. adobe.com/ara/express/templates/card/valentines-day
3. adobe.com/express/templates/card/valentines-day
4. yahoo.com/lifestyle/20-free-printable-valentine-cards-140500927.html (Parade)
5. rd.com/list/printable-valentine-cards/
6. aol.com/20-free-printable-valentine-day-200906546.html (404 on fetch)
7. greenpeace.org.uk/print-valentines-day-card/ (403, also via r.jina.ai)
8. certtest.bart.gov/free-printable-valentine-card (spam on a hijacked test subdomain)
9. create.microsoft.com/en-us/template/valentine-cards-… (Word, two cards per page)
10. aol.com/20-free-printable-valentine-cards-162210004.html (Parade syndication, dated 10 Feb 2026)

Beyond 10: greetingsisland.com (competitor; only page naming paper, "8.5x11 or A4 cardstock", "A7 or similar" envelope, no gsm), printables.hp.com, gathered.how, smallpdf (404).

| # | Page | Format / length | Answer position | Tone | Why it ranks | What it misses |
|---|---|---|---|---|---|---|
| 1–3 | Adobe Express templates | Template gallery, ~3,600 words mostly nav/filters; dated 1 Dec 2026 | The gallery is the answer, above the fold | Product copy | Domain authority, 3 locale URLs, exact template intent, freshness | No print guidance (size, gsm, bleed, fold, envelope); pushes into editor; no ₹/India; no research |
| 4 / 6 / 10 | Parade on Yahoo + AOL | Listicle, 20+ H3s, image + link per card, ~2,000–2,400 words | Short intro, then the list | Chatty, second person | Syndication x3, authority, recipient spread | Dated Feb 2026; only links out; no paper, scale, bleed, envelope or postage; no India; no sources |
| 5 | Reader's Digest | "23 Free Printable Valentine Cards for 2026", H2 per design, ~2,000 words | Intro paragraph promises download-print-personalise | Light, pun-led | Authority, list format, internal links | Year-stamped 2026; "better than store-bought because free" with no production advice; no specs |
| 7 | Greenpeace UK | Printable cards with animal facts (snippet only) | n/a (403) | n/a | Distinctive angle, charity authority | Dead to us on 3 Dec 2026; nothing on printing |
| 9 | Microsoft Create | Single Word template page, ~900 words, generic Word FAQ | Template preview | Product copy | Authority, editable download, 2-per-page | No card-specific paper, scale, fold or envelope advice; US Letter assumed |

Term scan of the fetched pages (cardstock, gsm, lb, bleed, margin, envelope, sizes, $, ₹, years, research): no page states a gsm or lb weight, bleed, safe margin, scale setting or postage. **Weak count:** 6 of 10 (3 dated/year-stamped 2026, 1 dead, 1 spam, 1 duplicate 404).

Cannibalisation gate: 0 shared top-10 URLs with any Valentine post's batchMeta.serp in batches 1–5 on disk (checked by script, incl. priorOverlap posts).

## Phase 2 — gap

- **Table stakes:** a printable "Happy Valentine's Day" card, free framing, variety by recipient, print-and-fold simplicity. The post cannot supply downloadable designs (its main structural weakness against galleries).
- **Gap:** print production. Size-to-sheet-to-envelope pairing, gsm and lb (cover vs index), bleed and safe margin, actual-size scaling, scoring, inkjet red reproduction, US postage traps (A5 in C5 = large envelope $1.69; square = +$0.49), ₹/$ cost, print-by date for Sunday 14 Feb 2027, and when a link beats paper.
- **Stale data:** two pages print 2026.
- **Fan-out sub-queries → H2s:** what is a printable card; which size and envelope; which gsm; why reds print badly; bleed/margins/settings; cost and when to print; link card vs printed; when paper wins.
- **Angle:** see batchMeta.angle.

## Phase 3 — sources (all fetched and read)

| Source | Type | What it supports | Date |
|---|---|---|---|
| europepmc.org/article/PMC/PMC13207617 — Sarjanović & Možina, *J. Imaging* 12(5):193, CC BY 4.0, full text read | Peer-reviewed, open access | Inkjet without colour management: ΔE 25–68 on office, Xerox and knotweed paper, red almost absent; electrophotography ΔE 1.92–8.04; ΔE00 ≤ 2.5 proofing tolerance, < 1.0 imperceptible; office paper 76.9 g/m², 98 µm | 2026-04-30 |
| cl.cam.ac.uk/~mgk25/iso-paper.html — Markus Kuhn, Cambridge | Scholarly reference | ISO 216 A5/A6, ISO 269 C5/C6, 80 g/m² A4 = 5 g, reference-ream method for lb ↔ g/m² | created 1996-10-29, modified 2025-12-08 |
| pe.usps.com/text/dmm300/101.htm | Primary (regulator) | Letter max height 6-1/8 in; min 5 × 3-1/2 in; aspect ratio < 1.3 or > 2.5 = nonmachinable | no date |
| pe.usps.com/text/dmm300/Notice123.htm | Primary (price list) | 1-oz stamped letter $0.82; large envelope $1.69; $0.49 nonmachinable surcharge; effective 4 Oct 2026 | 2026-10-04 |

Calculated (not sourced): cover ream 20 × 26 in → 1 lb = 2.704 g/m²; index ream 25.5 × 30.5 in → 1 lb = 1.808 g/m²; C5 = 6.38 in tall; A7 aspect 1.38, A2 1.31, C6 1.42; A5 card on 300 gsm = 18.75 g.

Searches tried: findpapers "paper grammage stiffness bending printing", "inkjet print quality paper coating", "paperboard creasing folding cracking". Rejected: Materials (MDPI) packaging review PMC13362800 (about barrier coatings, not card printing); creasing papers (Elsevier / T&F / Wiley paywalled or banned publishers). India Post tariff pages 404; DuckDuckGo bot challenge blocked a bleed-standard search.

Capcheck run 3 Dec 2026: no banned URLs, no domains at cap for these sources; jcheck: J Imaging 0 posts.

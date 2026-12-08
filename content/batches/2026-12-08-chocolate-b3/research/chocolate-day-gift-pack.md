# Research brief — chocolate-day-gift-pack (PLAN row 103)

Keyword / anchor: `chocolate day gift pack` · Phenomenon: unit pricing and consumer value perception · Language: en · Written 9 Dec 2026.

## Phase 0 — first-party data
No Chocolate Day or gift-pack data exists in facts.md. Used (verbatim in factsUsed): 48.3% phone opens; Raksha Bandhan 2026 lead time (labelled nearest-occasion analogue, n = 89, in body prose); 38.5% password-protect; median 2.5 h first-save-to-last-edit (sampled on apology dashboard, labelled). Two sit in the first 150 words (48.3%, 49.4%). First-hand measurement added by us: listing analysis below (dated 9 Dec 2026).

## Phase 1 — SERP (1 WebSearch, "chocolate day gift pack India"; DDG kl=in-en fallback = bot challenge)
Top 10 = all Indian commerce: giftstoindia24x7 (ranks 1, 2, 3, 5 — same category template), indiamart (4), cherishx Mumbai (6), flipkart (7), giftstoindia (8), product pages (9+), manamchocolate (14). Distinct pages read in full (ctx_fetch_and_index + node fetch to scratch):

| Rank | Page | Format / length | Answer position | Why it ranks | What it misses |
|---|---|---|---|---|---|
| 2 | giftstoindia24x7 /g/chocolate-day | Category grid, ~990 words, filters, "9th Feb is Chocolate Day" heading | No answer, only products | Exact-match category, freshness, many internal links | No grams on any card, no unit price, no advice, no sources |
| 4 | indiamart chocolate-gift | B2B seller cards, ~1,680 words | None | Domain authority, breadth | Off-occasion items (Raksha Bandhan), inconsistent units (₹/piece, ₹/box), no comparison |
| 6 | cherishx Mumbai chocolate-day | 24 items ₹1,299–₹4,199, ratings 4.7 (399) | None | City intent, reviews | Chocolate quantity absent; price is for décor |
| 7 | flipkart /q/chocolate-day-gifts | Search grid + generic paragraph "updated 08-Dec-26", ~2,360 words | Generic paragraph | Authority, freshness stamp | 36/40 cards show ≥50% strike-through discount (median 58%); one gram figure on the whole page |
| 17 | giftstoindia hamper product page | Product page | Contents list | Linked from category | ₹799; contents 59.8 g + 3×11.9 g + 4×10.4 g + 4×21.5 g = 223.1 g; component page lists the small bars at 8.7 g (216.3 g); no per-100 g price |
| 14 (extra) | manamchocolate product page | Brand shop | — | Brand | Only page pairing "Net Weight" with every MRP (80 g ₹495 = ₹619/100 g; 125 g ₹995 = ₹796/100 g). Brand site: read, never cited |

Measured gap: 0 of 5 pages show price per 100 g / per gram; 0 cite a source; 0 mention net-quantity rules; 0 compare a pack with a plain bar. Weak count 10/10.

## Phase 2 — gap analysis
- Table stakes: price points, variety of pack types, delivery, Chocolate Day date. Included (date, price bands, order-by).
- Gaps closed: per-100 g and per-piece comparison; a worked real listing; what the label must declare (net quantity excl. box, quantity of each product, unit sale price, tolerances); why websites don't show unit price (FAQ Q37); free-item rule; discount scepticism; when a bar + card wins; honest downside section.
- Fan-out → H2s: cost per 100 g; is a hamper worth it (worked example); label rules; why pack price misleads (research); comparison table; bar vs pack; order-by date; card option; limits.
- Angle: see batchMeta.angle.

## Phase 3 — sources (all fetched and read)
1. Legal Metrology (Packaged Commodities) Rules, 2011, consolidated (consumeraffairs.gov.in PDF, fetched directly, pdftotext). Rules 2(f), 11(1), 6(1)(b), 6(11), 31, First Schedule Table I — quoted points verified in text.
2. DoCA FAQs on Packaged Commodities Rules (consumeraffairs.gov.in PDF, created May 2022). Q32–Q43 incl. Q37 "unit sale price is not required to be displayed on e-commerce websites"; Q40–42 free items excluded; Q43 ≤10 g exempt; "Unit sale price (w.e.f. 01.10.2022)".
3. Yao, Oppewal & Wang 2020, Journal of the Academy of Marketing Science 48(6):1075–1094 (Springer — allowed publisher), accepted manuscript on eprints.qut.edu.au, read in full (abstract, Study 1a method, Study 3, general discussion). Peer-reviewed, open copy.
4. NIST SP 1181-2025 Unit Pricing Guide (nvlpubs.nist.gov), read: "one of the best tools available to consumers…", 74% (FMI 2023) use unit pricing when available.

Search log for the phenomenon: Europe PMC REST ("unit price" consumer comparison; "unit pricing"; shrinkflation/package downsizing; title searches sorted by citations) — results dominated by alcohol minimum unit pricing and Frontiers titles (banned, e.g. PMC13771254 Front Public Health, skipped). findpapers.mjs (Crossref) — 1970s–80s paywalled marketing papers. OpenAlex OA search found Yao et al. 2020 (chosen). Corpus grep: Oppewal, shrinkflation, Unit Pricing Guide unused anywhere; nist.gov and consumeraffairs URLs not used in b3.

Discrepancy logged: b2 real-pic dates unit sale price to 1 Feb 2023 (advisory); rules text + FAQ say w.e.f. 1 Oct 2022 — post uses 1 Oct 2022.

## Phase 4–7
Body 1,776 words (FAQs excluded), 10 FAQs, 3 internal links (all three Chocolate Day templates by full name, couples caveat, Premium "her photo" caveat), 4 outbound links. Audit: 48 passed / 2 failed (first-party table column — structural; swap test — Legal Metrology rules shareable with gift-box/hamper siblings).

# Research brief: happy-kiss-day-text-png (row 8, writer B)

Keyword: "happy kiss day text png". Phenomenon: image transparency formats. Date: 24 Dec 2026. Kiss Day 2027 = Saturday 13 Feb (day 7 of the 8-day week).

## Phase 1: SERP
- serp-ddg was not re-run, because it parsed nothing earlier today. Instead: one WebSearch, "happy kiss day text png India" (US index).
- Top 10:
  1. indiatvnews 2026 wishes
  2. indiatvnews 2025
  3. thehansindia 2025
  4. asianetnews 2026 "50+ wishes"
  5. asianetnews 2022
  6. indiatvnews topic/images
  7. newsx 2026 (403, judged from its snippet)
  8. thequint (quotes-images)
  9. thequint amp 2021
  10. thequint 2023
- Read in full: indiatv 2026, asianet 2026. The others were judged from their snippets and site pattern.
- Weak: 10/10. All are wish lists or a topic index, and not one serves a PNG or explains transparency.
- asianet 2026 headlines Kiss Day as the "6th Day of the Valentine Week" (it is the 7th) and credits its images to Gemini. indiatv's images are Freepik.
- Gap: no page covers what makes a PNG see-through, how to make one, or whether red or pink text stays readable on a photo.

## Phase 2: angle
- Legibility, not just transparency. The post gives WCAG contrast ratios for 5 CSS named colours on 3 stand-in backgrounds, shows why an 8 px white outline fixes red lettering, and measures 4 file formats for the same text.
- It deliberately avoids happy-rose-day-text-png's design: that post used a transparency-loss test table, edge-pixel counts, "3 checks", a 5-step make-your-own, OFL and RFC 9649.

## Phase 3: sources (all fetched 24 Dec 2026)
- w3.org/TR/png-3 (REC 24 Jun 2025), §6.2: alpha sample stored beside the colour; 0 = transparent; intermediate = partial. The tRNS palette-alpha point is not cited, because rose made it.
- alvyray.com 7_alpha.pdf (Smith, Tech Memo 7, 1995, read in full): binary masking vs subtle matting; integral alpha credited to Catmull and Smith; code dated 28 Dec 1977. It is scholarly but not peer-reviewed.
- w3.org/TR/css-color-4 named colours: crimson #dc143c, deeppink #ff1493, hotpink #ff69b4, maroon #800000.
- w3.org WCAG22 Understanding 1.4.3: 4.5:1, or 3:1 for large text (18 pt / 14 pt bold); text inside pictures is exempt; hue is deliberately excluded.
- PMC11967997, Alabdulkader et al. 2025, IOVS 66(4):3 (ARVO, CC BY, peer-reviewed). Full text was read via Europe PMC; the PMC page shows a bot wall to scripts, but the URL is canonical.
  - 94 readers took part.
  - The red-on-green chart has 0.8% Michelson luminance contrast.
  - 4 readers with red–green colour-vision deficiency had poorer reading acuity and a larger critical print size on that chart.
  - The paper is cited nowhere else in the corpus.
- Rejected sources:
  - Yu 2022 J Vis: in 4+ Valentine posts.
  - Ohnishi 2020 i-Perception: SAGE.
  - Dobres 2016 Ergonomics: T&F.
  - Droulers 2026 wine labels: Elsevier.
  - Porter & Duff 1984: no fetchable copy (the Pixar URL serves HTML; ACM returns 403).
  - Google WebP FAQ: dropped. Its 26% claim was already in promise-day-images-whatsapp, and our own measurement covers the point.

## First-hand test (Pillow 13.0.0, 24 Dec 2026)
- Setup: "Happy Kiss Day" in Bradley Hand Bold at 150 px, on a 1080×360 canvas, crimson.
- Pixel coverage: 8.6% ink; 1.68% partial alpha (plain text) vs 24.26% (soft shadow).

| Version | RGBA PNG | 64-colour PNG | lossless WebP | JPG |
|---|---|---|---|---|
| Plain | 21 KB | 7 KB | 9 KB | 37 KB |
| Outline | 42 KB | 12 KB | 19 KB | 68 KB |
| Shadow | 59 KB | 10 KB (banded) | 48 KB | 33 KB |

- The 64-colour PNG kept tRNS transparency.
- Contrast ratios were computed with the WCAG relative-luminance formula. Backgrounds: #FFFFFF, #1A1A1A, #8B7355.

## Overlap checks
- ngram: 0 shared 8-word runs. Rephrasing was needed in the template lines, the date line and the IOVS intro.
- Siblings checked: rose-b5 text-png (structure and sources avoided), promise-b1 images-whatsapp (WebP 26% dropped). kiss-day-background-editing is planned in this batch but not yet written.
- capcheck: no domain at cap; support.google.com was avoided. jcheck: no journal at 3+.
- verify-batch: 48/2. The only flag is factsUsed 0, which is accepted as structural.

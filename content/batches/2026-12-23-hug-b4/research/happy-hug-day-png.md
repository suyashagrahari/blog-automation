# happy-hug-day-png — research notes (row 35, writer G)

Keyword: happy hug day text png · Phenomenon: graphic design for social images · 25 Dec 2026

## SERP
- serp-ddg (DuckDuckGo India) worked on this run.
- Top 10:
  1. pngtree happy-hugging-day
  2. freepik hug-day-png
  3. pngtree hug-day
  4. pngwing "happy hug day"
  5. vecteezy hug-day-stickers
  6. pngwing "hug Day"
  7. freepik photos
  8. pngegg
  9. pnghut
  10. imgbin
- pngtree, pngegg and pnghut returned 403.
- Weak count: 10/10. All ten are stock or free-PNG search pages.

## First-hand
1. **pngwing audit** (`scratchpad/happy-hug-day-png-dl.mjs` and `happy-hug-day-png-an.py`; results in `happy-hug-day-png-an.json`):
   - We downloaded all 58 non-thumbnail previews linked from the search page. Every one is named "png-transparent-…".
   - All 58 are Pillow mode P (palette) with no transparency entry, and none has a transparent pixel.
   - In every file, the 40×40 top-left corner is a white and #E6E6E6 checkerboard drawn into the image.
   - Every preview is 920 px wide.
   - 18 of the 58 file names contain "hug"; 8 contain "text".
   - Not tested: the download button, which runs through a script.
2. **Font test** (`scratchpad/happy-hug-day-png-stroke.py`):
   - Setup: "Happy Hug Day" rendered at 600 px wide in five macOS fonts.
   - Two measures: the share of ink left after 1–3 px of 4-neighbour erosion, and the share of alpha≥200 pixels among alpha≥16 pixels at half size.
   - 3 px erosion leaves: Snell 0.5%, Bradley 11.8%, Brush 30.0%, Arial Rounded 42.5%, Arial Bold 45.4%.
   - Half-size solid share: 36.1%, 60.8%, 65.7%, 75.1%, 72.7%, in the same font order.

## Sources (3 outbound + 3 template links = 6)
1. **Shaikh 2007, PhD thesis, Wichita State University** (hdl.handle.net/10057/1109). I read the full PDF.
   - 379 raters judged 40 typefaces on 15 semantic differential scales.
   - Script and handwriting faces rated the most soft, relaxed, happy and warm.
   - Perceived legibility (Table 16): script 0.098, sans serif 2.079.
   - Favourite and least-favourite votes (Table 20): Comic Sans was least favourite 40 times out of 180 votes and favourite 19 times.
   - Not used elsewhere in the corpus.
2. **Pillow handbook, Concepts page:** the definitions of modes P and RGBA. Not used elsewhere in the corpus.
3. **Piovesan, Sinico & Perondi 2023, Visible Language 57(2)** (University of Cincinnati), doi 10.34314/gqyvz646.
   - I read only the abstract. It reviews 34 studies covering 229 typeface qualities and 635 typefaces.
   - Used only as a pointer.

## Dropped
- Cheung et al. 2022, Vision (MDPI). teddy-b4's teddy-day-font-styles already uses it (via Europe PMC PMC9036256) for the same point: the picture matters more than the font.
- Twin sources and points avoided:
  - rose: W3C PNG-3, compositing, RFC 9649, the OFL, the 1080 four-file test, the dark-background check.
  - kiss: alpha memo, CSS colours, WCAG contrast, the 8 px outline, the 64-colour size test.

## Checks
- ngram 0.
- capcheck: no URL at cap. The doi.org link resolves to Visible Language (University of Cincinnati).
- jcheck: no journal flagged.
- verify: 1,563 words, 10 FAQs, 47/3. Accepted fails: factsUsed is 0, and the slug drops "text".
- Paragraph check: clean.

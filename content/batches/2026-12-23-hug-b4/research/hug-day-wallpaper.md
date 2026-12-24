# hug-day-wallpaper — research notes (row 34, writer G)

Keyword: happy hug day hd wallpaper · Phenomenon: personalisation of devices · 25 Dec 2026

## SERP
- `serp-ddg` (DuckDuckGo India) worked on this run. It had timed out for all five keywords earlier in the session. No WebSearch was used for this row.
- Top 10:
  1. wallpaperaccess /hug-day (403 to our fetcher)
  2. wallpapercave
  3. pinterest (excluded)
  4. wallpaperaccess /hug
  5. wallpapertag
  6. freepik
  7. pngtree
  8. zedge
  9. alphacoders
  10. magnific
- Weak count: 10/10. All ten are galleries or stock sites. None defines HD, gives file sizes that fit a phone, or credits the creator of each image.

## First-hand measurement
- `scratchpad/hug-day-wallpaper-dims.mjs` downloaded every /wp/ file linked from wallpapercave.com/happy-hug-day-wallpapers. All 41 downloads succeeded, and the script read width and height from each file's JPEG or PNG header.
- Results are saved in `scratchpad/hug-day-wallpaper-dims.json`:
  - 6 files are 1920×1080 or larger; 21 are 1280×720 or larger but below 1920×1080; 14 are smaller.
  - No file reaches 3840×2160. The largest is 2560×1600.
  - By shape: 35 landscape, 5 square, 1 portrait.
- To fill a 1080×2400 phone screen, the files need enlarging by 1.5× to 3.6×. The median by group is 2.0×, 2.7× and 2.9×. A median of about 28% of each image's width stays visible.
- On a 1920×1080 laptop, only the 6 HD files fill the screen without enlarging.
- The page is not linked from the post because it is a top-10 competitor.

## Sources (3 outbound + 3 template links = 6)
1. **ITU-R BT.709-6 (2015).** Read in the PDF: 16:9, 1 920 samples per line, 1 080 lines, square pixels.
2. **ITU-R BT.2020-2 (2015).** Read in the PDF: 7 680 × 4 320 and 3 840 × 2 160.
3. **Şenalp E. (2010), MSc thesis, Istanbul Technical University** (hdl.handle.net/11527/954; the link resolves to the POLEN repository). I read the full PDF. Table 5.10 covers 43 adolescents:
   - self-portrait: 5 girls, 1 boy (6)
   - a chosen picture of someone or something they care about: 11 girls, 16 boys (27)
   - the phone's own picture: 4 girls, 6 boys (10)
   - All 43 had customised their wallpaper.
   - Not found anywhere else in the batch corpus.

## Rejected
- **PMC8037488** (Sensors, MDPI): it is about customising suitcases, so it is off-topic.
- **Chai Wallpaper** (UMAP 2023, ACM): the abstract is too thin, and dl.acm.org is near its cap.
- **The Global Smartphone** (UCL Press): could not get the PDF (403, and OAPEN refused the API request).
- **ITU BT.1847**: 404.
- **Samsung India spec pages**: 404. Because of this, the 1080×2400 phone is presented only as an example screen.
- **Twin designs avoided**:
  - promise-b5's matching wallpapers for two phones, and its use of Apple HIG
  - rose's Apple/Pixel specs
  - kiss's statcounter and Android density figures
  - chocolate's widerscreen/dynamic colour

## Checks
- ngram: 0.
- capcheck: no flags.
- jcheck: no journal flagged.
- verify: 1,574 words, 10 FAQs, 47 passed / 3 failed (factsUsed 0 is an accepted fail; the slug drops "happy" and "hd").
- Paragraph check: clean.

# Research: happy-rose-day-text-png (row 34, writer G)

Keyword: happy rose day text png. Phenomenon: graphic design for greetings. Researched 23 Dec 2026.

## Phase 0
facts.md has no PNG or design data, so factsUsed is empty and the facts gate fails honestly.

## Phase 1: SERP
serp-ddg.mjs was tried once and hit a connect timeout. I then ran one WebSearch, "happy rose day text png", on 23 Dec 2026 against the US index.

| # | URL | What it is | Why it ranks | Where it lags |
|---|---|---|---|---|
| 1 | in.pinterest.com pin | Image pin | Domain authority | Login wall, no guidance |
| 2 | pngguru.in text-with-rose-symbol | Download page, "3000 x 3000 px PNG" | Exact-match title | Preview is a 500x500 WebP with the Alpha flag off; login needed; no licence; "All rights reserved" |
| 3 | pngguru.in silhouette-text-png | Download page | Exact match | HTTP 406 to automated fetch |
| 4 | pngguru.in tag page | Tag listing | Internal links | Thin |
| 5 | pngguru.in beautiful-text-on-red-rose | Download page | Exact match | Same as #2 |

The other five results were more pngguru pages, 3 allpngfree pages (HTTP 403) and a pngmagic page (1024x1024, uploaded 6 Feb 2026, behind an account prompt). Ten of the ten are weak for a how-to reader.

Table stakes: a downloadable transparent graphic. The post answers this with a make-your-own method rather than a file.

Gaps the post fills:
- the W3C rules for alpha transparency
- our measured four-file test
- a worked compositing example that explains pale fringes
- three checks for fake transparency, including the RFC 9649 Alpha flag
- five steps to make your own
- OFL FAQ 1.26 on AI design tools
- what to do when a site shows no licence
- the pixel count needed for print

## Own test (23 Dec 2026)
- Setup: the text was rendered with Swift and CoreGraphics in SnellRoundhand-Black at 170 pt, crimson sRGB (199,15,56), on a transparent 1080x1080 canvas. The outlined version adds a white stroke-only pass (kCTStrokeWidth 12) under the fill.
- Conversions: cwebp -lossless -exact for WebP, and macOS sips to JPEG at quality 85.
- Alpha was counted per pixel over all 1,166,400 pixels.

| File | Size (bytes) | Transparent / partial / opaque |
|---|---|---|
| Plain PNG | 92,432 | 1,103,294 / 11,828 / 51,278 (94.59% / 1.01% / 4.40%) |
| Outlined PNG | 119,121 | 1,019,094 / 7,920 / 139,386 (87.37% / 0.68% / 11.95%) |
| WebP lossless | 40,874 | VP8L alpha_is_used=1 |
| JPEG | 90,582 | sips hasAlpha: no; transparent areas came out white and the white outline disappeared (confirmed visually) |

PNG chunks in the outlined file: IHDR colour type 6, bit depth 8, then sRGB, eXIf, IDAT×4 and IEND.

Compositing example, using the W3C source-over formula at 50% alpha:
- Over (20,20,20): (110,18,38).
- Pre-flattened on white: (227,135,156).

Print: 1080 px at 300 dpi is 9.1 cm. An A5 width of 148 mm needs about 1,748 px.

## Phase 3: sources (fetched 23 Dec 2026)
- **W3C PNG Third Edition**, Recommendation, 24 Jun 2025 (w3.org/TR/png-3/):
  - lossless
  - alpha 0 means fully transparent, the maximum value means fully opaque
  - five image types
  - tRNS gives alpha per palette entry
  - PNG does not use premultiplied alpha, so an editor can easily change transparency
  - Table 21 predefined keywords include Author and Copyright
  - pHYs holds physical pixel dimensions
- **W3C Compositing and Blending Level 1**, Candidate Recommendation Draft, 21 Mar 2024: co = cs + cb x (1 - αs).
- **RFC 9649 WebP** (IETF, Nov 2024):
  - the VP8X Alpha (L) flag is set if any frame contains transparency information
  - VP8L alpha_is_used is a hint bit
- **OFL FAQ Q1.26**: OFL fonts may be used by AI-based design tools as long as the result is not intended to be a font, since graphical output counts as normal usage. The same URL is used in font-style, but only for Q1.1.1 and Q1.1.2, so this URL is now at its cap of 2.

## Rejected sources
- PMC13398171 (Možina 2026, J Eye Mov Res): already cited 3 times in other batches (promise-b1, teddy-b4, hug-b1) for the same point.
- OFL official text, "document created" clause: diwali-b2 already used it for the same point.
- fonts.google.com/faq: renders only with JS.
- allpngfree: returned 403 to every fetch, so its licence claim could not be verified.

## Overlap
rose-b1 rose-day-images cites copyright.gov, Creative Commons, PMC3234435 and Instagram help. This post uses none of them. The ngram check found 0 shared 8-grams.


## Phase 8 remediation (23 Dec 2026)
- Open-access scholarly source added: Jović, Žiljak Stanimirović, Mikota & Mandić (2026), "Design recommendations and future prospects for text legibility in augmented reality", Journal of Graphic Engineering and Design 17(3), University of Novi Sad (diamond OA, CC BY). https://jged.uns.ac.rs/index.php/jged/article/view/2719 — full PDF read. PRISMA review of 25 studies (20 HMD, 5 screen); most record legibility gains when text is separated from the background by a billboard or outline/drop shadow.
- Queries tried (findpapers.mjs + OpenAlex OA filter): "text legibility background complexity", "text readability over images", "text outline halo legibility", "greeting card design", "text legibility textured background", "legibility of text over photographs". Rejected: PMC13398171 (over-used), Gabbard et al. 2006 PRESENCE (MIT Press page 403), IEEE Access 2022 non-text images (off-topic), Heliyon/Frontiers hits (banned publishers).

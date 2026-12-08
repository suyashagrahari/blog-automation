# Research brief: chocolate-day-wishes-images (PLAN row 114)

- Keyword / anchor: chocolate day wishes images
- Angle (PLAN): make your own wish image that people can read on a phone: font size, contrast (WCAG), Devanagari, safe zones, alt text. Distinct from b1 chocolate-day-images (licences, phone photography) and b1 chocolate-day-quotes-images (WCAG 1.4.3 thresholds, per-chocolate colour table, 0.2° letter rule, Meta safe zones, W3C images tutorial).
- Phenomenon: text legibility and contrast on images.

## Phase 0: first-party data
facts.md has no Chocolate Day or legibility data. Used (platform-wide, relevant to designing for a phone): 48.3% phone views (27,725 of 57,456), 48.4% touch-device views, 2.5 h median first-save-to-last-edit gap (apology dashboard, n = 1,396). Gate passes with 3 facts, 2 in the first 150 words.

## Phase 1: SERP (1 WebSearch, 9 Dec 2026)
Query: "chocolate day wishes images 9 February India" (US-only tool; India terms added to avoid US National Chocolate Day). Set was India-intent; no DuckDuckGo fallback needed.

| Rank | Page | Date | Structure / format | Answer position | Why it ranks | What it misses |
|---|---|---|---|---|---|---|
| 1 | thequint.com, 50+ wishes | 8 Feb 2024 | Intro, H2, 50+ bulleted one-liners; lazy-loaded image placeholders | Date in sentence 1 | Authority, exact-match title, list length | Stale year; no image-making or legibility guidance; no Hindi; no sources |
| 2 | thequint.com, quotes/wishes/status | 9 Feb 2024 | Short intro, H2 groups (wishes, greetings, quotes, status) | Date in para 1 | Same domain, freshness then | Stale; generic lines; nothing on text size, contrast, older readers |
| 3 | sundayguardianlive.com | 9 Feb 2026 | One hero image, H2 groups by audience (couples, crushes, married, short texts) | Date in para 1 | Freshness, audience segmentation | 2026 date; one stock image; no guidance |
| 4 | newsable.asianetnews.com gallery | 9 Feb 2026 | Image gallery ("social media" credit) with 75+ wishes in captions | Date in para 1 | Gallery format, news authority | Unclear image licence; no readability or alt text |
| 5 | prabhatkhabar.com (Hindi) | 9 Feb 2023 | Devanagari shayari and wishes with brand names, stock images | Headline | Hindi intent | Stale; no Devanagari-on-image advice; no sources |

Ranks 6-10 (judged from titles/URLs, not read): The Quint 2021-era x2, Asianet 2022, India TV gallery 2026 (403 to a sibling fetcher), GeeksforGeeks 2024. Weak (pre-2026 year) count in top 10: 7; the other 3 say 2026. None of the five read mentions letter size, contrast, fonts, safe margins or alt text (dated observation, 9 Dec 2026). Competitors: none cited or linked.

## Phase 2: gaps
Table stakes: 9 February date / Valentine Week day 3; a long list of short wishes; images for WhatsApp/Facebook; audience grouping.
Gaps closed: letter size for phones and older readers in dim light; contrast and where to measure it; bold vs regular; Devanagari line spacing; status margins and a test method; alt text and repeating the wish as text; 2027 date; 8 original short wishes pre-broken into lines; 2 Hindi lines with transliteration and gloss.
Angle statement: see batchMeta.angle.

## Phase 3: sources (all fetched and read)
1. Peñaloza et al. 2025, IOVS 66(3):40 (ARVO, OA, CC BY-NC-ND) — https://europepmc.org/article/PMC/PMC11932422. 157 adults 18-84, MNREAD iPad, 2 vs 220 cd/m2. CPS 0.38 vs 0.15 logMAR (~1.7x); ages 60-80 mesopic-photopic difference 0.28 logMAR (~1.9x) vs 0.16 under 20. Full text XML read. Not in any corpus post.
2. Legge et al. 2026, PLOS ONE 21(3):e0345068 (OA, CC BY) — https://europepmc.org/article/PMC/PMC13012447. 22 young adults, five fonts; ACT Easy Bold slightly worse than Regular and least favoured; Regular and Courier best RA (0.48 logMAR) in simulated low vision. Latin fonts only. Full text XML read. Not in any corpus post.
3. W3C WCAG 2.2 Recommendation (12 Dec 2024) — https://www.w3.org/TR/WCAG22/#dfn-contrast-ratio. Contrast-ratio and relative-luminance definitions (used to compute the table), SC 1.4.3 thresholds, SC 1.1.1, SC 1.4.5. b1 quotes-images cites the Understanding SC 1.4.3 page (different URL) for thresholds; here the spec is used for the formula/computation.
4. Unicode Standard 18.0.0, ch. 12, §12.1.1 — https://www.unicode.org/versions/latest/core-spec/chapter-12/. Devanagari vowel signs above/below/left/right of consonant. Cap-exempt; b3 Malayalam sibling cites a versioned URL for chillu letters (different point).

Rejected: PMC11629835 (OPO 2024, smartphone viewing distance) — already used by Rose b2 rose-day-online-edit for viewing distance and font size; PMC7720185 (PNAS) — used by Rose b1 quotes-with-images; Clinical Ophthalmology polarity paper — Dove Medical Press (banned); W3C ilreq letter-spacing — used by Rose b2 name-and-photo for the same point; Instagram alt-text help page returned HTTP 400.
Search terms (findpapers + Europe PMC REST): "smartphone text size legibility reading older adults", "Devanagari legibility font size reading", "text contrast legibility background image readability", "contrast sensitivity aging reading small print smartphone", "(Hindi OR Devanagari) AND (reading speed OR print size OR legibility OR MNREAD)", "smartphone font size viewing distance", "critical print size digital". No open-access Devanagari legibility study on images was found.

## Computed table (WCAG 2.2 formula)
White text over black band blended in 8-bit sRGB; sample colours cream #F2E6D0, gold #D4AF37, pink #F4A6B8 (milk #7B4A2D, dark #3B2318 checked too). No band 1.23/2.10/1.91; 30% 2.56/4.14/3.79; 45% 3.98/6.09/5.68; 60% 6.64/9.24/8.76; 80% 13.55/15.63/15.27. Milk chocolate with no band: 7.34.

## Hindi checks
आख़िरी, टुकड़ा, मीठा, दिन, साथ, चॉकलेट, हिस्सा looked up on en.wiktionary.org (pages exist). No native-speaker review.

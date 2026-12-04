# Research brief — rose-day-quotes-with-images

- Keyword / anchor: "rose day quotes with images" (en). PLAN row 46.
- Angle (row): put a Rose Day quote on an image so it is readable on a phone — font size, WCAG contrast, placement, image sizes — with original quotes laid out as examples.
- Phenomenon searched: text legibility and colour contrast.
- Measured: 3 Dec 2026. 1 WebSearch (US, standard). No AI Overview exposed by the tool.

## Phase 1 — SERP (top 10)

| # | URL | Read | Weak | Note |
|---|---|---|---|---|
| 1 | geeksforgeeks.org/?p=1123788 | no (redirected to homepage) | yes | "40+ Happy Rose Day Quotes 2024"; stale year; by-recipient sections |
| 2 | thequint.com … happy-rose-day-wishes-quotes-images | yes | yes | 6 Feb 2021; 4 wishes, ~250 words |
| 3 | thequint.com … rose-day-2023-shayari-… | yes | yes | 7 Feb 2023; 10 bullets incl. unsourced famous attributions |
| 4 | thequint.com … rose-day-2020-… | yes | yes | 2020; same 4 wishes as #2, recycled |
| 5 | thequint.com … happy-rose-day-2022-… | yes | yes | 2022; 5 wishes + image/GIF block |
| 6 | 1800flowers.com/blog/flower-facts/rose-quotes | yes | no | 52 literary rose quotes with author/work, FAQ H2s; not Rose Day |
| 7 | weddingwire.in/wedding-tips/rose-day--c10957 | 403 | not judged | lists by wife/husband/friends (snippet) |
| 8 | aigift.alibaba.com/quotes/rose-day-quotes | no | yes | AI-generated marketplace listing |
| 9 | indiacsr.in/happy-rose-day-messages-quotes-wishes-valentines/ | yes | yes | "2025", 75+ lines, one "– Unknown" attribution |
| 10 | indiacsr.in/?p=142127 | no | yes | duplicate of #9 by post id |

Weak count: 8 of 10.

### Per page (top five read)

| Page | Main points | How written | Why it ranks | What it misses |
|---|---|---|---|---|
| Quint 2021 (#2) | Rose Day = 7 Feb; 4 wishes | 3 intro paras, blockquotes, ~250 words, answer below ad | authority, exact title | stale; no layout/legibility; recycled lines |
| Quint 2023 (#3) | colour meanings; gallery; 10 quotes | intro, images, bullets, ~300 words | authority, broad title | no sources; nothing on text-on-image |
| Quint 2020 (#4) | colour meanings; 4 wishes | ~250 words | authority, age | duplicate wishes; unverified "all around the world" |
| Quint 2022 (#5) | 5 wishes; GIF gallery | 1 para + bullets, ~200 words | authority, stuffed title | no guidance on images at all |
| 1800flowers (#6, in place of #1) | 52 literary rose quotes, FAQs | themed H2s, author + work, product cards, ~1,500 words | fresh (Jun 2026), attribution, FAQ | not Rose Day; no originals; no image help |

Table stakes: Rose Day = 7 Feb; a list of quotes; some images. The gap: none of the ten explains how to make the quote legible on a phone (size, contrast, line length, placement). Stale data: four of the top five are dated 2020–2023.

## Phase 2 — fan-out sub-queries → H2s
- How big should the text be? → font-size H2 (72 px on 1,080 px)
- What contrast? → WCAG 1.4.6 + J Vis H2
- Which colours work over a rose? → measured ratio table
- How many words per line? → PNAS H2 (13–26 characters)
- Where to place it / what size image? → placement H2
- Quotes to use → 12 originals, pre-broken
- Is an image or a page better / when is it wrong? → templates + limits H2s

Angle statement: wins by being the only top-10 page that makes the quote readable on a phone, with measured contrast ratios and a size/line-length rule grounded in WCAG and PNAS, plus 12 original pre-broken quotes, against SubhSandesh's 48.3% phone-open rate.

## Phase 3 — sources (all fetched 3 Dec 2026)
1. Atilgan, Xiong & Legge 2020, PNAS 117(48) — europepmc PMC7720185 — full text read. 30 normal + 10 low-vision readers, laptop/tablet/cellphone; 13 characters/line minimum for 80% of max reading speed (8 for low vision); mean critical count 12.8; MRS 300–306 wpm Times. Publisher: National Academy of Sciences (not banned). jcheck: PNAS had 1 post before this one.
2. Yu, Shamsi & Kwon 2022, Journal of Vision 22(10) — europepmc PMC9465940 — full text read. 14 adults, contrast 2.6–100%; lower contrast → longer fixations, more regressions, shorter saccades; 3 features explain 90% of reading-speed variance; cites Legge 1987 (speed falls rapidly below 10% contrast). Publisher ARVO. jcheck: J Vis 0 posts before.
3. W3C, Understanding SC 1.4.6 Contrast (Enhanced), WCAG 2.2 — 7:1 normal, 4.5:1 large (18pt / 14pt bold ≈ 24px / 18.5px); picture-with-significant-content exemption; relative luminance formula. Cap-exempt standards domain.
4. W3C, CSS Values and Units Level 3 (CRD 22 Mar 2024) — 1in = 96px, 1pt = 1/72in.

Rejected: Dobres et al. 2016 (Ergonomics — Taylor & Francis, banned); Applied Ergonomics papers (Elsevier, banned); Frontiers in Psychology mobile eye-tracking (Frontiers, banned); WCAG 1.4.3 contrast-minimum (already used by sibling rose-day-wishes-with-name-edit).

## First-party facts (facts.md, verbatim)
- 48.3% of shared pages are opened on a phone (27,725 of 57,456 views) — measured 2026-09-24
- 48.4% of views are on a touch device (phone or tablet) — measured 2026-09-24
- Average views per created page: 11.1 — measured 2026-09-24

None measures quote images or legibility; recorded as an honest audit failure on relevance.

## Own computation
Contrast ratios (WCAG relative luminance, sRGB): white/#D7263D 4.96; white/#8B0A1A 9.74; white/#F7B6C2 1.69; #4A0D17/#F7B6C2 9.13; #D4AF37/#D7263D 2.36; #D4AF37/#FFF8F0 2.00; white on red + 50% black (#6C131F) 12.00; + 60% (#560F18) 14.22; #4A0D17/#FFF8F0 14.65. Canvas maths: 24 CSS px × (1080/360…412) = 63–72 canvas px; 18.5 → 48–56.

## Overlap check
Siblings sharing intent read: rose-day-images (photo + licences + sizes), rose-day-wishes-with-name-edit (name on image, WCAG 1.4.3, Unicode), rose-day-status-quotes (WCAG visual-presentation), rose-day-captions-for-boyfriend, rose-day-quotes-in-english; prior: valentines-day-images-for-husband, free-valentines-day-images-license, valentines-card-inspiration-2027. No line, source URL or table design reused.

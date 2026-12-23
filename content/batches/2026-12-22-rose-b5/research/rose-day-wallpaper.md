# Research brief — rose-day-wallpaper

Keyword: rose day wallpaper (row 47, writer J). Phenomenon: personalisation of devices.

## Phase 0
facts.md has no Rose Day, device or wallpaper data. factsUsed empty (honest structural fail, per BRIEF).

## Phase 1 — SERP (one WebSearch "rose day wallpaper India", US index, 2026-12-23; serp-ddg skipped per BRIEF)

| # | URL | Type | Answer position | Why it ranks | Misses |
|---|---|---|---|---|---|
| 1 | template.net/wallpaper/rose | Template library + boilerplate FAQ (~1,170 words) | Gallery first | Exact "rose wallpaper"; big domain | Generic sizes "1080 × 1920 mobile, 1920 × 1080 desktop"; nothing Rose Day-specific |
| 2 | unsplash.com single red rose photo | Stock photo | — | Domain | 401 bot check — not readable |
| 3 | amarujala.com Rose Day 2019 wallpapers | Hindi gallery, 265 words, 7 images | Images | Exact phrase, Hindi news authority | Stale 2019; no sizes; no licence |
| 4 | template.net/editable/wallpaper/3 | Template list | — | Domain | Not Rose Day |
| 5 | indiatvnews.com/topic/rose-day | Topic index | — | Domain | No content |
| 6 | indiatvnews.com Rose Day 2026 gifts | News | — | Domain | Off-intent |
| 7 | unsplash.com plants close-up | Stock photo | — | Domain | Off-intent |
| 8 | template.net/wallpaper/flower/2 | Template list | — | Domain | Not Rose Day |
| 9 | wallpapers.com/valentines-day-roses-background | Image library (851) | Gallery | Exact-ish phrase | FAQ: 50 landscape vs 10 portrait on page; full size 3840x2160 but free downloads capped at HD 1280p; "personal use only" |
| 10 | template.net/wallpaper/flower | Template list | — | Domain | Not Rose Day |
Also read: template.net edit-online/296996 "Valentine's Rose Day Wallpaper" (one 9:16 pattern template, AI edit). LatestLY 2026 wallpaper page: 502.
Weak: 10/10.

## Phase 2 — Gap analysis
- Table stakes: downloadable images; mobile vs desktop sizes.
- Gaps: no device-exact resolution from an official source; no cost of generic sizes; no single file for phone + laptop; no couple / two-phone design; no privacy setting; no make-your-own from the real rose.
- Fan-out → H2s: what size for my phone/laptop (table); one file for both (master); why bother (attachment study); designs (4 H3); two different phones; how to set on iPhone + Focus; templates; limits.
- Angle: only page with sizes from makers' spec pages, the enlargement cost of 1080 × 1920, a phone+laptop master and a split-rose design checked across two phones.

## Phase 3 — Sources (fetched 2026-12-23)
- apple.com/in/iphone-17/specs: 6.3-inch, 2622x1206 at 460 ppi.
- store.google.com/in/product/pixel_10_specs: 6.3-inch, 20:9, 1080 x 2424 at 422 PPI.
- apple.com/in/macbook-air/specs: 13.6-inch 2560x1664 at 224 ppi; 15.3-inch 2880x1864 at 224 ppi.
- Gertz, Schütz-Bosbach & Diefenbach (2021), Multimodal Technologies and Interaction 5(11):67 (MDPI, peer-reviewed, OA, full text read): rubber-hand paradigm, n = 76 young adults, Germany; attachment to smartphone and self-incorporation vs neutral object; stronger with hedonic qualities and social-communication use; cites personalisation as a known attachment driver.
- support.apple.com iPhone guide "Change the wallpaper on iPhone" (iOS 27): Settings > Wallpaper > Add New Wallpaper; Set as Wallpaper Pair; Customize Home Screen (colour, photo, Blur); link Lock Screen to a Focus.
Not usable: Samsung Galaxy S25 spec page (script-rendered); support.google.com (batch cap); widerscreen.fi personalisation paper and MDPI Behav Sci wallpaper trial (already used in chocolate-b4 / propose-b4 wallpaper posts for their points).
Searches tried: smartphone wallpaper personalization lock screen; phone wallpaper photograph meaning; personalization mobile phone identity; smartphone extended self (Crossref + Europe PMC).

## Calculations (Python, 2026-12-23)
- 46 days from 23 Dec 2026 to Sun 7 Feb 2027.
- 1080×1920 → iPhone 17 enlarge max(1206/1080, 2622/1920) = 1.366 (36.6%); Pixel 10 1.262 (26.2%). 1920×1080 → MBA 13 1.541 (54.1%); MBA 15 1.726 (72.6%).
- 2,880 square master: visible width iPhone 17 1,325 px, Pixel 10 1,283 px; visible height MBA 13 1,872, MBA 15 1,864 → safe zone 1,280 × 1,860.
- Physical: iPhone 17 2622/460 = 5.70 in = 144.8 mm tall, 66.6 mm wide; Pixel 10 2424/422 = 5.74 in = 145.9 mm, 65.0 mm wide.

## Overlap check
propose-b4 propose-day-wallpaper (lock vs home, 5 steps, onlooker study, mood trial, iPhone spec support.apple.com/en-in/121029) and chocolate-b4 chocolate-day-wallpaper (1200 × 900 crop table, Android dynamic colour, colour codes, widerscreen personalisation): no shared H2, table columns, source or idea. ngram.mjs: 0 after rewrites.

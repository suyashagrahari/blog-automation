# Research brief — happy-promise-day-font-style (PLAN row 11, writer C)

Keyword: happy promise day font style · phenomenon: typography and legibility · date: 24 Dec 2026

## Phase 0 — first-party data
facts.md (2026-09-24 block) has no Promise Day or typography data. One line genuinely bears on screen legibility and is used: 48.3% of shared-page views on a phone. factsUsed = 1 → structural fail (brief: never force facts). Not run: `npm run facts`.

## Phase 1 — SERP
- serp-ddg.mjs "happy promise day font style" --region in-en → "no results parsed". Not retried.
- One WebSearch "happy promise day font style India" (US index), 24 Dec 2026. Top 10:
  1. indiatvnews.com — Happy Promise Day 2025 wishes/images
  2. apnlive.com ?p=445565 — 403
  3. befonts.com — Happy Day Display Font
  4. apnlive.com ?p=281785
  5. indiatvnews.com — Happy Promise Day 2026 quotes
  6. cherishx.com — Promise Day experiences (listing)
  7. creativemarket.com — Happy Day Font (listing)
  8. justcreative.com — 26+ Best Indian Fonts
  9. creativemarket.com — Happy Day (listing)
  10. d.sheep-mine.ts.net — spam mirror

| Page (read in full) | Main points | How written | Why it ranks | What it misses |
|---|---|---|---|---|
| indiatvnews 2025 | 5 wishes, images, statuses | List, answer = list, ~600 words, 2025 dated | Brand + exact phrase | No fonts, sizes, licences; stale year |
| befonts Happy Day | One display font, 137 glyphs | Listing page | "Happy … font" title match | Licence "Personal Use Only" not explained; no pairing/legibility |
| indiatvnews 2026 | Hinglish/English quotes by recipient, Freepik images | Long list | Fresh yearly page | No typography; prints 2026 |
| justcreative Indian fonts | 26+ "Indian-style" display fonts | Affiliate roundup | Font-intent authority | Not about Promise Day; no size/licence comparison; no readability evidence |
| sundayguardianlive 2026 (substitute for 403) | 50+ wishes, history | Long list | News authority | Unsourced "seven out of ten couples" claim; no font content |

Weak: 9 of 10 for the font intent.

## Phase 2 — gaps
Table stakes: Promise Day context and date, font suggestions, ready-to-use text. Gaps (0 of 10 cover): greeting vs promise type roles; phone vs print sizes; licence explained; generator "fonts" vs fonts; any legibility evidence; a pre-send test.
Angle: only page splitting the job between a script greeting and a typewriter/serif promise, sized for four formats, licence-checked at the font files, with eye-tracking evidence that pairings must be tested.

## Phase 3 — sources (all fetched 24 Dec 2026)
1. Možina et al. 2026, J Eye Movement Research (MDPI), PMC13398171 — full text: n = 90, pictogram complexity × serif/sans; reading time most sensitive; subjective suitability showed no differences. Peer-reviewed OA, on-subject (typography & legibility). Not in any earlier Valentine-week post.
2. github google/fonts Special Elite METADATA.pb — Apache 2.0, Astigmatic, added 2011-04-20.
3. github google/fonts Great Vibes METADATA.pb — OFL, Robert Leuschke, added 2012-03-29.
4. Apache License 2.0 — §2 grant wording; §4(a) licence copy on redistribution.
Dropped: SIL OFL official text (teddy-day-images-hindi, teddy-b3, already used the OFL "document created" clause for the same point). Google Fonts FAQ (JS-rendered, unreadable).
Searches tried (findpapers / Europe PMC): "script typeface legibility reading speed font", "font legibility letter recognition decorative typeface", "(typeface OR font) AND (script OR decorative) AND legibility". Rejected: Frontiers VR paper (banned), PMC13295811 (used by chocolate-day-stylish-name), PMC7963459 (kept in reserve).

## Twins checked
happy-rose-day-font-style, teddy-day-font-styles, happy-kiss-day-font-style: no shared sources, no font roster table, no listening test, different section order and closing (one face for long promises).

## Phase 8 review (24 Dec 2026)
- Cut the 48.3% phone-view facts.md line (counts SubhSandesh page views, not chat images/card photos). factsUsed = 0.
- Removed Možina et al. 2026 (PMC13398171): promise-b1/promise-day-quotes-images already used it for the same "judging by eye is a poor guide" point. Replaced with Choi & Hyun 2024, Scientific Reports (PMC11681221), full text read: 22,897 Fonts In Use cases, 9,655 single / 8,042 pairs / 3,089 triplets; light+bold pairing in all mediums tested; serif–serif and sans–sans pair more than random; script/decorative in specialised clusters. Found via findpapers.mjs "script typeface legibility"; unused elsewhere (grep).
- Generator-text section trimmed so the screen-reader/search point stays with sibling happy-promise-day-stylish-name.

# Batch report — 2026-12-02-valentine-b4 (Valentine's Day 2027, keywords 151–200)

**Status:** 50 blogs drafted, remediated, `verify-batch.mjs` → ✔ no problems. Audit 2,387 / 2,500 passed (113 open, all
structural with a named blocker). 1 post at zero failures. Nothing published.

## How this batch differs
Batch 4 keywords were date-idea, US-city, card, online-gift and surprise variants. 150 Valentine posts already exist
(b1–b3), so every row was given a narrow sub-intent in `PLAN.json` (`anchorKeyword` = batch-file keyword,
`keyword` = the query targeted). Rows 190 and 192 are `improve-existing` in the keyword file: they target
non-overlapping sub-intents (ordering safely; under ₹1,000) and the live posts
`online-valentine-gift-for-girlfriend` / `romantic-gift-for-boyfriend-on-valentines-day` remain the improve targets.

## Open items by checklist item
| item | posts | why it stays open |
|---|---|---|
| A table column uses first-party data | 38 | facts.md has no Valentine, city, card, gift or date-format data |
| Swap test | 27 | reference sources (calendars, carriers, RBI/NPCI, NOAA/NWS, FTC) kept counted by ruling; topic-specific open-access studies don't exist |
| Keyword in slug | 20 | PLAN slugs are locked once published — owner decision |
| Slug stop words | 16 | same |
| First-party facts in first 150 words | 5 | no relevant fact for word/calendar/clothing rows |
| Open-access scholarly source | 3 | only banned-publisher or off-topic papers found |
| Outbound links verified | 2 | publisher pages bot-checked; abstracts only |
| "Best" in metaTitle | 1 | part of the exact keyword |
| metaTitle length | 1 | 10-word question keyword |

## Fixes made in remediation (selected)
- what-comes-after-valentines-day: Singles Awareness Day founder corrected to Dustin Barnes (Wikipedia says Julian).
- galentines-day-origin: episode facts moved from Wikipedia to US Copyright Office records + NBC; unsupported credits/ratings cut.
- fort-worth: Stockyards rodeo has a Sunday 14 Feb matinee (draft said Fri–Sat only).
- rhode-island: Yawgoo price corrected ($60/$67 + $40 rental). las-vegas: Neon Museum and helicopter fares verified.
- valentine-week-prices-2027: weekly total ₹2,000–11,600; two (not three) zero-cost days.
- order-valentine-gift-online-safely: E-Commerce Rules amendment G.S.R. 789(E) (9 Sep 2026, in force 1 Jan 2027) verified in the Gazette PDF.
- Weak metaTitle differentiators replaced on 5 posts; grown-up-dates slug failure recorded honestly.

## Brief/plan claims the writers found false (corrected in posts)
Nepali BS dates for 7–12 Feb are Magh, not Falgun · the week is Magha Shukla only · Holi/Shivratri are March ·
no "1415 poem" by Charles d'Orléans · NMP date-night report is the 2023 edition · India Time Use Survey 2024 supersedes 2019 ·
CBSE and UP Board 2027 date sheets are already published · ₹1,000 = $10.76 (RBI, 2 Dec 2026), not ~$15 ·
Gino & Flynn 2011 and Flynn & Adams 2009 are Elsevier (banned), so their claims are not made.

## Caps
No URL over 2, no domain or journal over 3 (journals at 3: PLOS ONE, Sci Rep, Behav Sci, JPSP, Commun Psychol, IJERPH;
resolved via jcheck). No banned publisher.

## Owner items
1. **No Valentine-specific first-party data** — a prod probe of Feb 2026 love/date-invitation pages would close ~40 items.
2. **Slugs** — 20 rows miss words of the keyword, 16 contain stop words; rename before first publish or accept.
3. **Weak intent fit:** `valentines-date-night-top` (Google reads the query as "top date night ideas"); card and online-gift rows face shopping SERPs dominated by Hallmark/retailers.
4. **Refresh in January 2027:** city posts (venue schedules), `valentine-week-prices-2027`, shipping post-by dates.
5. **Native-speaker review:** Nepali, Hindi and French rows.
6. ICSE/ISC 2027 dates and India's customs gift allowance could not be fetched — posts say so.

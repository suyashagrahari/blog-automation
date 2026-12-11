# Research brief — when-is-hug-day-2027 (row 6, keyword "when is hug day 2027")

## Phase 0 — first-party data
No Hug Day data (templates new). For a "when" query the relevant first-party evidence is lead time: Raksha Bandhan 2026 (n = 89) lead-time lines, used as the nearest one-day-occasion analogue with both mandatory disclosures in the body (different occasion; small n). Plus the platform publish rate (90.9%).

## Phase 1 — SERP (11 Dec 2026)
`node scripts/serp-ddg.mjs "when is hug day 2027" --region in-en --n 10` (DuckDuckGo India-English). Google India not checked.

| # | URL | On intent? |
|---|---|---|
| 1 | daysoftheyear.com/days/hugging-day/ | no — National Hugging Day |
| 2 | nationaltoday.com/hug-day/ | yes |
| 3 | calendarena.com/india/hug-day/ | yes, thin |
| 4 | whatistheday.com/special-days/national-hugging-day | no — NHD |
| 5 | days.to/when-is/national-hugging-day | no — NHD |
| 6 | holidaycalendar.io/holiday/hug-day | yes |
| 7 | daysoftheyear.com/days/hug-day/ | yes |
| 8 | sync2cal.com/national-days/national-hug-day | no — NHD |
| 9 | cute-calendar.com/event/national-hug-day/47021.html | no — NHD |
| 10 | nationaldates.com/1695-hug-day.html | yes |

Weak: 6 of 10 (5 NHD + calendarena). The #1 result answers a different day.

### Top 5 on-intent pages read (11 Dec 2026)
| Page | Answer position | Format | Why it ranks | Misses |
|---|---|---|---|---|
| nationaltoday.com/hug-day | date in H1 | long brand/history page, FAQ | authority, exact date | no countdown, no week list with weekdays, misattributed Satir line |
| calendarena.com/india/hug-day | first table | 2026–2031 table with "days left" (64 on its crawl date) | exact-match title, multi-year table | days-left counter not anchored to a stated date; nothing else |
| holidaycalendar.io/holiday/hug-day | "Next celebrated Friday, February 12, 2027" | countdown widget, year-by-year list, origin card | structured, honest "not documented" origin | countdown is JS (no date-anchored figure in text); no full week with weekdays |
| daysoftheyear.com/days/hug-day | calendar widget | ideas, timeline, FAQ | authority | no weekday list for the week, no lead-time advice |
| nationaldates.com/1695-hug-day.html | H1 | short history + date table | clean date | thin; no week context |

Table stakes: date + weekday; Valentine Week order; 2028+ dates; not a holiday.
Gaps closed: countdown anchored to 11 Dec 2026 (with Friday milestones); full 2027 week with weekdays; NHD disambiguation with its 2027 weekday; why only the weekday changes (Gregorian, leap year 2028); when people actually prepare (first-party lead-time table); why anticipation matters (research); consent line.

## Phase 2 — angle
Wins by being the only result that anchors the countdown to a stated date, lists the week with weekdays and shows when people really prepare using SubhSandesh's Raksha Bandhan 2026 lead-time data (labelled analogue).

## Phase 3 — sources (fetched 11 Dec 2026)
1. Wagelmans & van Wassenhove 2025, Memory & Cognition (Springer), PMC12052915, CC BY, full text read — day-of-the-week effect, 1,742 French participants; weekend days named faster; Thursday slowest in lockdown. Phenomenon: calendar cognition / temporal landmarks.
2. Zimbatu, doctoral thesis QUT/Maastricht, DOI 10.5204/thesis.eprints.269798 — abstract only (repository 403; read via Crossref). Anticipation, large and small things to look forward to, sense of control, relational benefits.
3. Polegato & Bjerke 2019, Journal of Services Marketing (Emerald) — paywalled, abstract read via Crossref: anticipation of the event, not expectations, predicted satisfaction.
Date checks (computed, not cited): weekdays 7–14 Feb 2027; 63/49/42/22/11/7-day milestones; 12 Feb 2028 Saturday, 2029 Monday.
Searches tried and rejected: "anticipation savoring vacation happiness" (Nawijn 2010 — used in 10+ earlier posts); SCAN 2024 anticipatory experiences (used by valentine-b3 for the same point); Cognitive Science 2026 dread/savoring (used 12 times across batches); Frontiers fMRI anticipation (Frontiers banned).

# Research brief — hug-day-2027-date (row 11, keyword "hug day 2027 date")

## Phase 0 — first-party data
Long-distance row, so the miss-you segment lines apply (with their caveats): 47 city pairs from a 15-city picker (picker with defaults — variety only), 43.5% password share (most private segment), 28.0% set a reunion date. No time-zone or open-time data is logged.

## Phase 1 — SERP (11 Dec 2026)
serp-ddg.mjs: "no results parsed". One WebSearch, "hug day 2027 date India" (US index): calendarr.com/india/hug-day; awarenessdays national-hug-day 2024, (current), 2023, 2025, 2021; awarenessdays hug-holiday; dayspedia (gg, ci, gw) National Hugging Day. Weak: 9 of 10 (all off-intent except calendarr).
Because the US index was almost entirely off-intent, the on-intent pages read are those from the DDG India SERP of sibling rows plus calendarr.

| Page | Answer position | Time-zone content | Why it ranks | Misses |
|---|---|---|---|---|
| calendarr.com/india/hug-day | date at top | none | exact-match, India folder | no countries, no hours; unsourced "30%" health claim |
| calendarena.com/india/hug-day | table | none | multi-year date table | no country split; days-left not date-anchored |
| holidaycalendar.io/holiday/hug-day | top | countdown widget only | structured, "origin not documented" | no local times for diaspora |
| nationaltoday.com/hug-day | H1 | none | authority | US-centric; Satir misattribution |
| nationaldates.com/1695-hug-day.html | H1 | none | clean date | thin |

Table stakes: the date and weekday. Gap (none of the 10 covers it): local times in other countries, when Indian midnight lands, shared hours, DST traps (Sydney summer time; Vancouver's 2026 move to permanent UTC−7), send times for a virtual hug.

## Phase 2 — angle
Wins by being the only result that turns the date into shared hours for seven countries — when Indian midnight lands, how many hours of 12 February two people share, and the awake window — verified against IANA and BC's 2026 rule change, grounded in miss-you figures.

## Phase 3 — sources (fetched 11 Dec 2026)
1. IANA tzdb 2026f `europe` (London GMT until last Sunday of March = 28 Mar 2027).
2. IANA tzdb 2026f `northamerica` (US/Canada DST from Sun>=8 Mar = 14 Mar 2027; NY/Toronto −5, LA −8). Promise-b1 used this file for the Vancouver point; this post uses it for the DST start date and sources Vancouver to the BC release instead.
3. IANA tzdb 2026f `australasia` (Sydney AEDT +11 until first Sunday of April).
4. Government of British Columbia release 2 Mar 2026 — "Spring forward on March 8 will be the last time change".
5. Mohan et al. 2025, IJERPH (MDPI), PMC12652767, CC BY, full text — Kerala parent: daughter "in a time zone five and a half hours behind" calls in the evening. Phenomenon: time-zone coordination at a distance.
6. Wen et al. 2026, The Gerontologist (OUP), PMC13784745, CC BY review — time differences intensify transnational caregiving demands.
Computation: IST 00:00 Fri 12 Feb = 18:30 UTC Thu; overlaps = 24 − |offset gap|; awake windows = intersection of 07:00–23:00 local on both sides within both 12 Febs. Asia/Kolkata +5:30, Asia/Dubai +4, Asia/Singapore +8 confirmed in IANA `asia`.
Note: Node's bundled ICU here still reports America/Vancouver as GMT−8 for Feb 2027 — evidence that un-updated devices show the old offset.
Rejected: Human Nature 2022 "intergroup and long-distance relationships" (resource-sharing ties, not couples); JSPR long-distance texting (SAGE, banned); PLOS Mental Health Iranian LDR (used 8 times in earlier batches); Bascuñan-Wiley Qualitative Sociology (used by promise-b1 date post).

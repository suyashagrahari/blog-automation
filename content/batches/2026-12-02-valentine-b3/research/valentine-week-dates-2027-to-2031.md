# Research brief — valentine-week-dates-2027-to-2031 (PLAN row 147)

- **Target keyword (batchMeta.keyword):** valentine week list with date
- **Anchor keyword:** valentine week list with date (same; SERP measured)
- **Lane (PLAN angle):** every Valentine Week day's date and weekday for 2027–2031 in one table. b1 owns the 2027 list and the 14-Feb weekday table (2026–2036); b2 owns the February 2027 month calendar.
- **Measured:** 2 December 2026, 1 WebSearch (US) for the exact keyword, 19 results; top 10 opened by script (status, word count, headings, year mentions, weekday mentions, tables, FAQ schema, publish date).

## Phase 1 — SERP (top 10 as returned)

| # | URL | Status | Words | Year in title / body | Weekdays printed | Format | Why it ranks | Where it lags |
|---|---|---|---|---|---|---|---|---|
| 1 | geeksforgeeks.org/?p=1147205 | 200 but served the GfG homepage | — | unknown | unknown | — | domain authority | article body not served to our fetch; judged from the result only |
| 2 | thequint.com … valentines-week-list-2022 | 200 | ~470 | 2022 (15 mentions), pub 4 Feb 2022 | 0 | prose, no table, no FAQ | news authority, exact-match title | 2022 list, no weekdays, no sources |
| 3 | vedantu.com/blog/valentine-week | 200 | ~2,080 | 2026 (54), pub 28 Jan 2026 | 0 | 3 tables, FAQ schema, per-day H3s (7 Feb … 14 Feb), quotes, wishes, anti-week | freshest long page, table + FAQ, "which day is today" intent | 2026 only, no weekday column, no future year, copies the anti-week as fact-like |
| 4 | indiatvnews.com … valentine-day-week-2026 | 403 | — | 2026 (URL) | ? | — | news authority | unreadable; judged from URL/title; 2026 only |
| 5 | thequint.com … valentines-week-2024 | 200 | ~760 | 2024 (9), pub 6 Feb 2024 | 0 | prose | authority | 2024 list, no weekdays |
| 6 | indiatvnews.com … valentine-week-2018 | 403 | — | 2018 (URL) | ? | — | authority, age | 2018 list; unreadable |
| 7 | businesstoday.in … valentines-week-2025 | 200 | ~1,210 | 2025 (13), pub 6 Feb 2025 | 8 | 1 table with Date + Day of Week | only page with a weekday table | 2025 only |
| 8 | republicworld.com … valentine-week-2026-calendar | 200 | ~510 | 2026 (6), pub 30 Jan 2026 | 0 | prose, anti-week | freshness | 2026 only, no weekdays |
| 9 | freepressjournal.in … valentines-week-2025 | 200 | ~600 | 2025 (18), pub 31 Jan 2025 | 10 | prose with weekdays | exact-match H1 | 2025 only |
| 10 | zeenews.india.com … valentine-s-week-2026 | 403 | — | 2026 (URL) | ? | — | authority | unreadable |

**Observations (dated, measured 2 Dec 2026):** 9 of 10 carry a year in the title or URL — 2018, 2022, 2024, 2025, 2026; **none is 2027 or later**. Of the 7 pages we could open, 2 print a weekday next to each date (businesstoday, freepressjournal), both for 2025. None gives more than one year. None explains why weekdays shift or that 2029 jumps two weekdays. None names a festival clash in a future year. No primary sources on any page.

**Why they rank:** news-domain authority, exact-match titles, publication timed to late January/early February each year (a freshness spike). Vedantu adds length, tables and FAQ schema.

**Weak count:** 10 of 10 weak for a 2027-or-later list; 10 of 10 single-year.

**Cannibalisation gate:** top-10 URL overlap with prior posts' batchMeta.serp — b1 `valentine-week` 2 (vedantu, businesstoday), b1 `valentine-week-list-2027` 1, b1 `valentine-week-list-2027-7-to-21` 1, b1 `valentine-week-list-2027-image` 1. Max 2, below the 4-URL threshold.

**Prior-post overlap read (H2s + FAQs):** b1 `valentine-week-list-2027` (per-day H3s for 2027, start-time table with RB analogue), b1 `valentine-week-list-2027-7-to-21` (anti-week, ngram table), b1 `valentines-day-2027-day-of-the-week` (14-Feb weekday table 2026–2036 with Presidents' Day column; weekday restaurant table), b1 `how-many-days-is-valentine-week` (length table vs other festivals), b2 `february-2027-calendar-for-couples` (week-by-week Feb 2027, cluster table). This post avoids all of those designs: day × year grid (8 days × 5 years), a year-comparison table on weekend days / verified clashes / 13-Feb weekday, the "old list reuse" rule, and per-year H3s.

## Phase 2 — Gap

- **Table stakes:** the eight dates with day names; a one-line meaning of the week.
- **Gap:** no ranking page gives any year after 2026, any multi-year view, the leap-year explanation, or a rule for reusing an old list.
- **Stale data:** every list is for a past year (2018–2026).
- **Fan-out sub-queries:** valentine week list 2028 / 2029; what day is Rose Day 2028; do dates change every year; does leap year change valentine week; which days fall on weekends; clashes (Ash Wednesday, Lunar New Year); when does the Sunday pattern return.
- **Angle:** Wins by being the only post that lists every Valentine Week day's weekday for 2027–2031 in one grid, explains the 2029 two-weekday jump, maps which stale ranking lists still work for a future year, and ties the planning window to SubhSandesh's Raksha Bandhan 2026 lead-time data (49.4% built on the day, none more than 7 days ahead, n = 89).

## Calendar computation (done by us, 2 Dec 2026)

Computed with JavaScript `Date.UTC` (proleptic Gregorian):

| Day | Date | 2027 | 2028 | 2029 | 2030 | 2031 |
|---|---|---|---|---|---|---|
| Rose | 7 Feb | Sun | Mon | Wed | Thu | Fri |
| Valentine's | 14 Feb | Sun | Mon | Wed | Thu | Fri |

Feb 7→Feb 7 gaps: 2027→28 365 days (+1), 2028→29 366 days (+2, leap day 29 Feb 2028 sits between), 2029→30 365, 2030→31 365.
Spot checks: HKO conversion tables list 2028/2/7 Monday, 2029/2/7 Wednesday, 2030/2/7 Thursday, 2031/2/7 Friday, 2029/2/14 Wednesday, 2030/2/14 Thursday, 2031/2/14 Friday. timeanddate 2029 calendar: February starts Thursday → 7 Feb Wednesday. (timeanddate is in 8 b3 posts already, so it is a fact-check only, not linked.)
Repeat years (same 7 Feb weekday): 2027→2038, 2028→2033, 2029→2035, 2030→2036, 2031→2042. Past matches: 2018/2024 (Wed)→2029, 2019 (Thu)→2030, 2021 (Sun)→2027, 2022 (Mon)→2028, 2025 (Fri)→2031, 2026 (Sat)→2032.
Easter (Gregorian computus): 2027-03-28, 2028-04-16, 2029-04-01, 2030-04-21, 2031-04-13 → Ash Wednesday (−46 days): 10 Feb 2027, 1 Mar 2028, 14 Feb 2029, 6 Mar 2030, 26 Feb 2031 — matches timeanddate's Ash Wednesday table 2021–2031 exactly.
Lunar (HKO): LNY 2028 Wed 26 Jan (Lantern = 15th = Wed 9 Feb); LNY 2029 Tue 13 Feb; LNY 2030 Sun 3 Feb (Lantern Sun 17 Feb); LNY 2031 Thu 23 Jan (Lantern Thu 6 Feb).
Streak day 100 from Sun 7 Feb 2027 = Mon 17 May 2027. Days from 2 Dec 2026: 67 to Rose Day, 74 to Valentine's Day.

## Phase 3 — Sources

| Source | Subject test | Use |
|---|---|---|
| USNO, Leap Years — https://aa.usno.navy.mil/faq/leap_years (undated; cap-exempt) | yes — the Gregorian rule that drives the weekday shift | leap rule: divisible by 4 except centurial years not divisible by 400 |
| USNO, The Date of Easter — https://aa.usno.navy.mil/faq/easter (undated; cap-exempt) | yes — ecclesiastical computus | Easter = first Sunday after first ecclesiastical full moon on/after 21 March; never before 22 Mar or after 25 Apr |
| HKO, Gregorian-Lunar Calendar Conversion Table 2028 — T2028e.txt (undated) | yes — official calendar table | Lantern Festival (15th of 1st lunar month) = Wed 9 Feb 2028; weekday spot check |
| HKO, Conversion Table 2029 — T2029e.txt (undated) | yes | 1st lunar month begins Tue 13 Feb 2029; 14 Feb 2029 Wednesday |
| Monville & Dondelinger, RöFo, 24 Sep 2026 — europepmc PMC13808722 (peer-reviewed, OA CC BY-NC-ND; **abstract read only**) | yes — a widely repeated date found unverified and contradicted by calendar calculation | lesson: compute dates rather than copy them |

Tried and dropped: Zeller (1887) "Kalender-Formeln", Acta Mathematica 9 — Project Euclid blocked our fetch (Incapsula), so the formula paper is not cited. findpapers queries "day of the week calendar algorithm", "calendar calculation savant day of week", "doomsday algorithm mental calendar" returned no open-access paper about weekday computation itself. jcheck: RoFo 0 posts in b3.
Generic statistic: none. Wikipedia: 0 body links. Competitors: none cited.

## First-party facts used (facts.md, verbatim)
- Raksha Bandhan 2026 lead time … 49.4% built on the festival day itself, 27.0% the day before … — measured 2026-09-09 (labelled as nearest-occasion analogue, n = 89)
- Not one of the 89 Raksha Bandhan 2026 pages was built more than 7 days ahead … — measured 2026-09-09
- 48.3% of shared pages are opened on a phone … — measured 2026-09-24
- Median gap between a page's first save and its last edit: 2.5 hours — sampled on apology dashboard … — measured 2026-09-24

No Valentine-specific usage data exists; none is stated or implied.

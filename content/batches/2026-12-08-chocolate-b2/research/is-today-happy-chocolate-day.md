# Research brief — is-today-happy-chocolate-day (PLAN row 53)

Keyword / anchor: `is today happy chocolate day` · language en · category valentines-day
Phenomenon: time zones and when a calendar date begins around the world.
Written 2026-12-08.

## Phase 0 — first-party data
No Chocolate Day / Valentine data in facts.md. Used (verbatim in factsUsed):
- 48.3% of shared pages opened on a phone (2026-09-24) — bears on lock-screen timing of a midnight wish.
- Raksha Bandhan 2026 lead time, n = 89: 49.4% built on the day — labelled in prose as a different festival, nearest analogue.
- Median first-save-to-last-edit gap 2.5 h, sampled on /apology-dashboard (2026-09-24) — build the evening before.
Gate: 3 facts, 2 inside the first 150 words (word 94 and 141). The comparison table has no first-party column (structural; recorded).

## Phase 1 — SERP (searched 2026-12-08)
- 1 WebSearch "is today happy chocolate day": US results, off-intent (punchbowl 7 July / 28 Oct / 28 Dec, checkiday, nationaldaycalendar, goldbelly, wikipedia World Chocolate Day).
- DuckDuckGo html kl=in-en: bot challenge. A Bing/Mojeek fetch was permission-denied.
- India set inherited from `content/keywords/2026-10-21-valentine-week/keyword-inventory.csv` ranking_urls (lovlio.in, fnp.com, thursd.com), plus the two WebSearch results that actually answer the query. timeanddate.com/holidays/fun/chocolate-day = 404.

| # | URL | Length / structure | Answer position | Why it ranks | What it misses |
|---|---|---|---|---|---|
| 1 | punchbowl.com/holidays/chocolate-day | ~200 words, single card | Line 1, but says 7 July 2027 | Exact-match title "Chocolate Day", daily-holiday authority, freshness (rolls year) | Wrong day for Indian intent; no Valentine Week; no time zones; no sources |
| 2 | lovlio.in/blog/valentine-week-2027-days-dates | ~1,800 words; 8-row table then H2 per day with "When is X 2027?" H3 | Table in first screen, correct Tue 9 Feb | Intent match, 2027 freshness, table answer | No sources; "dates are the same every year" with no disambiguation; nothing on abroad/time zones; self-promotional template links |
| 3 | fnp.com/quotes/propose-day | Image-card quotes page | No date answer | Retailer authority, image SEO | Off-intent (Propose Day); 2026 image labels; no date, no sources |
| 4 | thursd.com/articles/valentine-week-rose-day-to-valentines-day | ~4,500 words, 21-min, H2 per day + FAQ | Lede gives week range 7–14 Feb 2027 | Depth, freshness (20 Sep 2026), India focus | Florist angle; no time zones or diaspora timing; long before Chocolate Day specifics |
| 5 | en.wikipedia.org/wiki/World_Chocolate_Day | ~300 words | Line 1: 7 July | Entity authority | Never mentions 9 Feb Valentine Week Chocolate Day; no timing |

Tone across them: third person, list/table first; none cites a source for any date.
Weak count: 5 of 7 top-10 URLs inspected answer a different chocolate day; 0 give a start time outside India.

## Phase 2 — gap analysis
- Table stakes: the date in sentence one (9 Feb, Tuesday in 2027); the 8-day Valentine Week list with weekdays; disambiguation from 7 July / 13 Sept / 28 Oct / 28 Dec.
- Gap: "today" depends on where you are — no ranking page converts 9 February into IST for the diaspora, explains why February offsets differ from summer ones, or notes British Columbia's 2026 switch to permanent UTC−7 (old converters and my own Node/ICU build still say UTC−8).
- Stale data: rankers print 2026 image labels (fnp); punchbowl pushes 7 July.
- Fan-out sub-queries → H2s: is it Chocolate Day today / Valentine Week 2027 dates; when does 9 Feb start in US/UK/UAE/Australia/Canada; why do February gaps differ; did Canada's time change; where does the day start first/end last; does all of India start together; which page to send; when a midnight wish is wrong.
- Angle: wins by being the only page that answers "today" by time zone, with IANA 2026f offsets including B.C.'s UTC−7, the 49-hour global window, and India's single-zone sunrise gap from CSIR-NPL research, framed by the 48.3% phone-open rate.

Overlap control: read H2s + FAQs of all 12 priorOverlap slugs plus b1 `when-is-chocolate-day-2027` and `chocolate-day-2027-date`; sibling `chocolate-day-feb-2027` not on disk yet. Also read valentine-b2 `valentines-day-2027-time-zones` (not in priorOverlap, but the nearest research overlap): it cites timeanddate (date line), 15 USC 260a, legislation.gov.uk, nsw.gov.au — none reused here. b1's NIST DST link and the gov.uk clocks page (4 prior posts, same UK-on-GMT point) deliberately avoided. No H2 wording, table design or FAQ repeated.

## Phase 3 — sources (all fetched and read 2026-12-08)
1. IANA tz database 2026f, `northamerica` — US rule Mar Sun>=8 (14 Mar 2027); Canada rule same; St John's −3:30; Regina CST no DST; Vancouver modelled −7 after B.C. law (Eggert note 2026-09-23 explains a temporary CLDR workaround).
2. IANA tz database 2026f, `europe` — Europe/London on EU rule since 1996: summer time from last Sunday of March (28 Mar 2027).
3. IANA tz database 2026f, `australasia` — Kiritimati +14 since Kiribati skipped Sat 31 Dec 1994; Pago Pago −11; NSW rule AN: DST ends first Sunday of April (4 Apr 2027); Brisbane/Perth no current DST; Dubai (asia file) +4 since 1920 — stated in body without its own link.
4. Government of British Columbia news release, 2 Mar 2026 — permanent DST, last change 8 Mar 2026, no change 1 Nov 2026, Pacific time = UTC−7.
5. Sharma L., De S., … Aswal D.K. (CSIR-NPL), "Necessity of two time zones: IST-I (UTC+5:30 h) and IST-II (UTC+6:30 h) in India and its implementation", Current Science 115(7):1252–1261, 10 Oct 2018 — peer-reviewed, open access, full PDF read: NPL generates IST at 82°33′E; Dong–Ghuar Mota sunrise gap "close to 2 h" at equinox; Dong winter sunrise 5:52 am; "chaibagaan time" in Assam; IST-II proposal covering 7 NE states + A&N.

Searches tried for the phenomenon: findpapers "Indian Standard Time two time zones India", "time zone standard time sunrise social jetlag", "daylight saving time transition circadian"; Crossref filtered to Current Science ISSN. Rejected: Journal of Health Economics (Elsevier), Chronobiology International (T&F), CMAJ DST paper (off-point).

## Dates computed (node, verified against IANA rules)
- 7–14 Feb 2027 = Sun…Sun; 9 Feb 2027 Tue = 63 days from 8 Dec 2026; 9 Feb 2026 Mon; 9 Feb 2028 Wed.
- India 9 Feb starts 18:30 UTC 8 Feb. Sydney +11 → 18:30 IST Mon; Dubai +4 → 01:30 IST Tue; London 0 → 05:30 IST; Toronto/NY −5 → 10:30 IST; Vancouver −7 → 12:30 IST; LA −8 → 13:30 IST; Perth +8 → 21:30 IST Mon; Auckland +13 → 16:30 IST Mon; Kiritimati +14 → 15:30 IST Mon; Pago Pago −11 ends 16:30 IST Wed 10 Feb → 49 h inhabited window.

## Brief claims checked
- Brief/row: "no DST in Feb for US/UK" — correct. Not in the brief: Canada's British Columbia changed to permanent UTC−7 in 2026; recorded.

# Research brief: valentines-day-2027-australia (PLAN row 64)

Keyword: `valentine's day 2027 australia` · measured 2026-12-01 · Firecrawl search, location Australia (0 WebSearch used)

## Phase 0: first-party data
facts.md has no Australian or Valentine's segment. Used, all disclosed as platform-wide or analogue:
- 48.3% of shared pages opened on a phone (first 150 words)
- Raksha Bandhan 2026 lead time, n = 89: 55.7% built on the day, 86.1% within 24 h (first 150 words, labelled as analogue)
- 38.5% of creators password-protect pages (interstate section)
Gate passes numerically; recorded as a conservative structural failure (nothing Australian).

## Phase 1: SERP (top 10 returned)
1 timeanddate.com/holidays/australia/valentine-day · 2 publicholidays.com.au · 3 twinkl.com.au · 4 holidays-info.com · 5 onlymelbourne.com.au · 6 publicholidaysaustralia.com.au · 7 drawnames.com.au · 8 countdowns-app.com · 9 calendarr.com · 10 valentinesday.com.au

| # | Page | Length / format | Answer position | Data and date | Why it ranks | Where it lags |
|---|---|---|---|---|---|---|
| 1 | timeanddate | ~600 words, quick-facts table, bullet customs | Date and "not a public holiday" in the first lines | None cited | Authority, observance table, summer note | No post dates, spend, sunset, heat; generic customs |
| 2 | publicholidays.com.au | ~400 words, 2027/2028 table | Sentence 2 | None | Exact-match domain | No planning, posting, state data |
| 3 | twinkl.com.au | Classroom resource page | Snippet: "not a public holiday" | None | Brand authority, 2027 title | Teacher resources; noindex meta; plain fetch empty |
| 4 | holidays-info.com | Table 2025-2031 + one line | Line 1 | None | Clean date table | Nothing beyond the date |
| 5 | onlymelbourne.com.au | Venue listings, ads | Date in description | None | Fresh 2027 title, local listings | Melbourne only, listings not answers; 403 to plain fetch (Firecrawl summary) |

Table stakes: date (Sun 14 Feb 2027), not a public holiday, what people do.
Gap: no page gives Australia Post send-by dates, Australian spending data, sunset times or heat guidance; 7 of 10 are date/calendar pages.
Stale data: none of the five cites any statistic at all.
Fan-out sub-queries: is it a public holiday; what day; last day to post a card; Priority vs Regular; average spend; popular gifts; sunset time; too hot for a picnic; interstate time zones; forgot to post.

Angle: wins by being the only post that turns Australia Post's business-day timetable into send-by dates by route, gives 14 Feb 2027 sunsets for all seven capitals, and cites the 2026 ARC-Roy Morgan state data.

Cannibalisation: b1 valentines-day-2027, -day-of-the-week and -uk recorded top-5s share 0 URLs with this top 10.

## Phase 3: sources (all fetched)
1. Fair Work Ombudsman 2027 public holidays (context source, the one allowed): no February holiday in any state; next after 26 Jan is WA Labour Day 1 Mar.
2. Australia Post, Send letters in Australia: business-day timetables, $1.85 + $1.30 Priority.
3. ARC-Roy Morgan Valentine's Day 2026 release (11 Feb 2026): 12%, $152, men $171 / women $123, flowers 40%, WA 15%, Tas 14%, Qld 58% / SA 49% dining out, $550m. Method note says Jan 2025: likely typo.
4. Toloo et al. 2014, Critical Care, PMC4056603 (peer-reviewed, OA, full text read): Brisbane summer heat-illness ED visits RR 4.98 at >=34°C heatwaves, 18.53 at >=37°C.
5. USNO one-day sun API, 14 Feb 2027, seven capitals (reference instrument, cap-exempt).
Tried and not used: BoM climate averages (404), Scamwatch romance-scam data (only 2022 figures surfaced), findpapers.mjs (Europe PMC JSON error).

## Send-by calculation
Arrival target Fri 12 Feb 2027 (last business day before Sunday). Business days counted back from the timetable's upper bound: 7 → Wed 3, 6 → Thu 4, 5 → Fri 5, 4 → Mon 8, 3 → Tue 9, 2 → Wed 10. No February public holidays (Fair Work).

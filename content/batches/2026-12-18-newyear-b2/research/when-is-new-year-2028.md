# Research — when is new year 2028 (writer E, 18 Dec 2026)

## SERP
Tool: one WebSearch (standard, US index), 18 Dec 2026, query = keyword. Order as returned, not Google positions. Not in the 15 Dec serps.md set.
Top 10: epochconverter.com/days/2028 · calendardate.com · calendar-12.com · outside.so · days.to · app.outside.so (duplicate) · almanac.com/content/when-new-years-day · worldtimeserver.com · almanac.com/calendar/date/2028-01-01 · outside.so/when-is (duplicate). Further: cityofgassville.gov calendar entry, whenisdate.com, drikpanchang, gifts.ie (retailer).
Weak in top 10: calendar widgets, an iPhone-app landing page twice, a day-page, duplicates.

## Pages read in full: 5

| Page | Length / structure | Answer position | Main points | Formats | Why it ranks | What it misses |
|---|---|---|---|---|---|---|
| calendardate.com/new_years_day_2028 | ~350 words; month grid + 3 short paras | Line 1 under grid: "Saturday, January 1st" | Gregorian start; "Federal holiday… offices, schools… closed"; generic customs | Calendar grid, days-to-go counter | Exact-match URL, old domain | No observed Friday, no source, no other new years |
| calendar-12.com/holidays/new_year/2028 | ~300 words; grid, "dates in following years" | Grid + "first Saturday of January" | Marks Dec 31 as observed (dotted), no explanation; a Kornfield quote | Grid, year table | Exact-match, structured | No rule or source for the Friday; nothing else on 2028 |
| outside.so/what-day-is/what-day-is-new-year-2028 | ~450 words + app promo | Para 1 | "379 days away", "public observance… offices, banks, postal service closed" | Key-facts table, widget promo | App site with thousands of templated pages | Generic; no observance rule; no other calendars |
| almanac.com/content/when-new-years-day (updated 17 Dec 2026) | ~1,600 words, 8 H2 | Para 2, for 2027 | Janus, 45 BC, Gregorian 1582, customs, foods, folklore | Date table, poems | Strong brand, history depth | **Its date table gives NYE 2027 as Tuesday and New Year 2028 as Wednesday: both wrong** (computed: Fri / Sat). Not about 2028 otherwise |
| whenisdate.com/when-is/new-years-day-2028 | ~700 words, generated | H1 + line 1 | Quick-facts table, ISO date, "confirm with official sources" boilerplate | Table, FAQ | Templated breadth | No facts beyond the date; boilerplate |

Counts (of the 5 read): Saturday 1 Jan in the first lines 4/5 (almanac wrong); Friday observance mentioned 1/5 (calendar-12, unsourced); leap year mentioned 0/5 in the body (search snippet only); other 2028 new years 0/5; 53 weekends 0/5; Lunar New Year China/Korea split 0/5.

## Gap analysis
- Table stakes: date + weekday up front; NYE date; federal status; a little why-January-1 history.
- Gaps closed: sourced Friday observance (OPM 2028 tab); script-checked weekdays; 366 days and 53 Saturdays/Sundays; first and last midnights (computed, tz 2026f); the Calendar Act 1750 as the primary reason Britain and its colonies start on 1 Jan; eight other 2028 new years with official or computed dates; China 26 Jan vs Korea 27 Jan split (USNO new moon 15:12 UT = 23:12 Beijing, 00:12 Seoul).
- Fan-out queries used as H2s/FAQs: day of week, federal day off, Monday off?, leap year, weekends, Lunar New Year 2028, Nowruz 2028, Rosh Hashanah 2028, Islamic New Year 2028, where 2028 starts first.
- Angle vs PLAN: kept. PLAN asked for "time to midnight in major cities": kept to first/last midnight plus two example cities, since the full world timetable is sibling new-year-countdown-2028's job.

## Computations (script, 18 Dec 2026)
- Weekdays (JS Date, UTC): 2027-12-31 Fri; 2028-01-01 Sat; 01-26 Wed; 01-27 Thu; 02-29 Tue; 03-20 Mon; 03-27 Mon; 04-13 Thu; 05-25 Thu; 09-11 Mon; 09-20 Wed; 09-22 Fri; 10-17 Tue; 10-18 Wed; 12-31 Sun. Weekday counts 2028: Sat 53, Sun 53, others 52.
- ICU/CLDR calendars (Node Intl): chinese 1/1 = 2028-01-26; dangi (Korean) 1/1 = 2028-01-27; hebrew 1 Tishri 5789 = 2028-09-21; islamic-umalqura and islamic-civil 1 Muharram 1450 = 2028-05-25; persian 1 Farvardin 1407 = 2028-03-20; ethiopic 1/1 = 2028-09-11 (2027-09-12).
- Python zoneinfo (system tz 2026f): equinox 02:17 UT = 05:47 Tehran (+0330), 22:17 EDT Sun 19 Mar; midnight 1 Jan 2028 in Pacific/Kiritimati = 10:00 UT Fri = 05:00 ET; Pacific/Pago_Pago = 11:00 UT Sat = 06:00 ET; Sydney 13:00 UT = 08:00 ET; Kolkata 18:30 UT = 13:30 ET. Span 25 h.

## Sources (all opened 18 Dec 2026)
1. OPM Federal Holidays — 2028 tab: "Friday, December 31 *" New Year's Day; footnote on Saturday holidays (5 U.S.C. 6103(b)); 2027 tab: Friday January 01. Official (cap-exempt host).
2. Calendar (New Style) Act 1750, legislation.gov.uk introduction + contents — primary statute text.
3. Hong Kong Observatory T2028e.txt — official conversion table (26 Jan = 1st Lunar Month; Wu-shen, Monkey).
4. USNO seasons API 2028 (equinox 03-20 02:17) and moon phases API (new moon 01-26 15:12) — official reference (cap-exempt).
5. Hebcal Rosh Hashana 2028 — calendar reference (begins sundown Wed 20 Sep, ends Fri 22 Sep).
6. Drik Panchang 2028 Diwali calendar (17/18 Oct), Gudi Padwa 2028 (Mon 27 Mar, Shaka 1950), Vaisakhi 2028 (Thu 13 Apr) — cap-exempt reference.
No peer-reviewed paper: findpapers queries "lunisolar calendar new year date", "Chinese New Year holiday timing calendar", "Nowruz Persian new year equinox" returned nothing that dates these new years; BRIEF 5 allows official references for calendar rows. Recorded as failed (structural).
Banned-list check: none of these URLs is in capcheck --list.

## What we add
- The only page of the five with a sourced observed Friday and correct weekdays checked by script.
- 53 Saturdays / 53 Sundays explained.
- A 5-row table of new years by calendar type and rule, plus four more in a list (eight in total besides 1 Jan; counted).
- The China/Korea Lunar New Year split, computed.
- Why 1 Jan: the 1750 Act's own words.

## Siblings and overlap
- new-year-2028-bank-holidays / is-new-years-eve-a-holiday (mine): this post gives only the US federal line and points out that rules differ; the country-by-country detail lives there.
- new-year-countdown-2028 (mine): this post gives only first/last midnight + two cities; the timetable lives there.
- Writer D's 2028 rows (wishes, quotes, greetings, messages, inspirational): they use 2028 facts as message material; this post is the date reference. Overlap in the leap-day fact is unavoidable (it is the defining 2028 fact); no lines shared.

## Templates
All three linked once in the time-zone section, tied to when the greeting lands: Midnight With You (countdown to their own midnight, wish jar, 3 photos, letter), Premium (8 photos on a flip calendar, 5–9 lantern plans, voice note), Ultra (two clocks for someone in another country; adds nothing in the same house). Wrong-choice section: group chat/family of 30; relatives who do not open links; needing a physical object.

## Autumn 2027 recheck list
OPM 2028 tab; HKO 2028 table; Korea's announced 2028 holidays (Seollal 27 Jan computed); USNO seasons and phases; Hebcal; Drik Panchang (Gudi Padwa, Vaisakhi, Diwali); Umm al-Qura / national announcements for 1 Muharram 1450; Enkutatash.

## Remediation (Phase 8, 19 Dec 2026)
- Re-opened: OPM 2028 tab (Fri Dec 31 *), HKO T2028e (26 Jan = 1st lunar month, Monkey), USNO seasons (Mar 20 02:17) and moon phases (Jan 26 15:12 UT), Hebcal (5789 from sundown Wed 20 Sep to Fri 22 Sep), Drik Panchang (Gudi Padwa Mon 27 Mar, Shaka 1950; Vaisakhi Thu 13 Apr; Lakshmi Puja Tue 17 Oct, Govardhan Wed 18 Oct). ICU calendars: Umm al-Qura 1 Muharram 1450 = Thu 25 May; Ethiopic Meskerem 1 = Mon 11 Sep 2028 (12 Sep 2027); dangi = Thu 27 Jan; Persian 1 Farvardin 1407 = Mon 20 Mar. Tehran 05:47, Seoul 00:12 recomputed (tz 2026f).
- legislation.gov.uk (Calendar Act) returned HTTP 202 to our client; 18 Dec read stands. Removed unsupported "most searched"; added Niue as last inhabited midnight alongside American Samoa. Recheck all in autumn 2027.

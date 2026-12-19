# Research — new year countdown 2028 (writer E, 18 Dec 2026)

## SERP
Tool: one WebSearch (standard, US index), 18 Dec 2026, query = keyword. Order as returned, not Google positions.
Top 10: time.now/countdown/2028 · time.now/countdown/2028/chadt · days.to/the-year/2028 · apps.apple.com (countdown app) · itime.day/holidays/new-years-eve/2028 · outside.so (days until New Year 2028) · onlinealarmkur.com/newyear/en · madegooddesigns.com (New Year Countdown) · saturdaygift.com/new-year-countdown · timeanddate.com/counters/newyearlocation.
Weak in top 10: the SERP is all live widgets. itime.day counts to 31 Dec 2028 00:00 UTC under a "New Year's Eve 2028" title (a year late for most searchers); onlinealarmkur still targets 2027; time.now labels Chicago "CDT" and Ceuta "CEST" in late December.

## Pages read in full: 5
days.to and timeanddate returned 403; saturdaygift returned 404.

| Page | Length / structure | Answer position | Main points | Formats | Why it ranks | What it misses |
|---|---|---|---|---|---|---|
| time.now/countdown/2028 | ~900 words incl. zone cards | Top (live counter) | Live counter "synced with atomic clock"; zone cards; "about 26 hours" sweep | Widget, cards | Exact-match URL | December zone labels wrong (CDT, CEST); no ET/UK timetable; no stream times |
| itime.day NYE 2028 | ~350 words | Top | "Neutral UTC countdown" | Widget | Exact-match title | Wrong target date for New Year 2028 |
| onlinealarmkur.com | ~450 words | Top | Settings, list of other new years | Widget | Tool page | Still set to 2027; no world timetable |
| outside.so | ~450 words | H1 answer: Saturday, January 1, 2028; 379 days | App widget, key-facts table | Widget, table | Exact-match H1 | No time zones, no "first/last" places |
| madegooddesigns.com | ~1,500 words | Top (live) | In-browser world table from UTC+14 to UTC−11; printable chain | Widget, tool, how-to | Rich tool | Table built for 2027 in-browser, not readable as text; misses UTC−12 and southern DST explanation |

## Gap analysis
No ranking page prints a readable 2028 timetable. Ours: 36 computed midnights (tz 2026f via Python zoneinfo) in ET and UK time, first (Kiritimati 5:00 a.m. ET Fri) to last inhabited (American Samoa 6:00 a.m. ET Sat) and Baker Island; why Brisbane is an hour after Sydney (official NSW list); Sydney 9 p.m./midnight shows in ET/UK; Times Square webcast window; 3 checks that catch the competitor errors above.

## Computation (tz 2026f, run 18 Dec 2026)
Midnight 1 Jan 2028 local → UTC/ET/UK for 39 zones; 36 distinct instants (Auckland/Samoa/Tonga coincide; Rio/Santiago coincide; Pago Pago/Niue coincide). 9 instants at :15/:30/:45 (Chatham, Adelaide, Darwin, Kathmandu, India, Kabul, Tehran, St John's, Marquesas). Summer time that night: Chatham +13:45, Auckland +13, Sydney +11, Adelaide +10:30, Santiago −3; Samoa, Tonga, Fiji on standard time.

## Sources (opened 18 Dec 2026)
- nsw.gov.au/about-nsw/daylight-saving — NSW, Vic, SA, Tas, ACT observe DST; Qld, WA, NT do not.
- europepmc.org/article/PMC/PMC11919531 — Martín-Olalla & Mira 2025, Royal Society Open Science (CC BY, full text read): Hudson 1895; practice limited to countries beyond 30° latitude. Not used elsewhere in any batch (grep).
- sydneynewyearseve.com — "Fireworks light the harbour at 9pm and midnight."
- timessquarenyc.org/nye/nye-live-webcast — webcast 6pm Dec 31 to 12:15am Jan 1; captioned/ASL YouTube link posted December 2026. Also read timessquarenyc.org NYE landing and FAQ pages (not cited).
- IANA time-zones page is banned this batch: tz database named in plain text only. govt.nz and dia.govt.nz DST pages returned empty/blocked; qld.gov.au and london.gov.uk pages 404.

## Analog and siblings
Analog new-years-eve-ideas-for-kids (NY b1): early midnights by US zone, countdown bags. Overlap is only the London-at-7-pm-ET fact; our ideas are adult/mixed-age and timetable-based. ngram 0 after rewording template lines and date phrases shared with when-is-new-year-2028.

## Templates
All three linked once: basic (waits for their 00:00), Premium (heart opens at midnight, stars, sparkler heart), Ultra (two countdowns, for someone far away; "adds nothing" in the same room stated).

## Autumn 2027 recheck
- Re-run the timetable with the tz release current in Oct 2027 (watch Pacific, Chile, Mexico, any US/EU DST law changes).
- Times Square webcast times for NYE 2027; TV schedules (ABC/NBC/Fox/CNN) once announced.
- Sydney 9 p.m. and midnight fireworks for NYE 2027.
- NSW DST dates for 2027–28 season (expected start Sun 3 Oct 2027).

## Remediation (Phase 8, 19 Dec 2026)
- Recomputed with tz 2026f (Python zoneinfo, all named zones): 37 distinct offsets at local midnight plus Baker/Howland (UTC-12) = 38 lines, 11 fractional. The draft omitted Yangon (+6:30) and Eucla (+8:45) and placed Vancouver at UTC-8; tz NEWS 2026b+ records British Columbia on permanent -07 and Alberta on permanent -06, so Vancouver moved to the Denver line and Calgary/Edmonton to Chicago's. 36 -> 38 in H1 body, H2, metaDescription, excerpt, takeaways.
- Re-opened: NSW daylight saving, PMC11919531 via NCBI (Hudson 1895, 30 degrees), Sydney NYE (9pm and midnight), Times Square webcast (6pm-12:15am; ASL link "posted in December 2026"). timessquarenyc.org at cap 3 (not over). Recheck all in autumn 2027 with the then-current tz release.

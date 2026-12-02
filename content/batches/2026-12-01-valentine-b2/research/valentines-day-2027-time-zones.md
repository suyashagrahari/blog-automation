# Research brief — valentines-day-2027-time-zones (PLAN row 68)

Keyword: `valentines day 2027 date` · Angle lane: when the day starts in each time zone; IST↔US/UK/AU/Gulf midnight table (b1 owns the bare date).

## Phase 0 — first-party facts (facts.md, not regenerated)
- 48.3% of shared pages opened on a phone (2026-09-24) — in first 150 words.
- Raksha Bandhan 2026 lead time, n = 89: 49.4% built on the day (2026-09-09) — in first 150 words, labelled as nearest-occasion analogue.
- 79 on-time Raksha Bandhan pages: 86.1% within 24 hours (2026-09-09).
- Miss-you pages: 47 city pairs incl. Mumbai–London (2026-09-25) — picker-with-defaults caveat stated in body.
- No per-time-zone data exists; the table therefore has no first-party column (audit failure, structural).

## Phase 1 — SERP (1 WebSearch, US, 2026-12-01; top 10 fetched by script)

| # | URL | Words | Answer position | TZ/IST/UTC/midnight mentions | Why it ranks | Where it lags |
|---|---|---|---|---|---|---|
| 1 | awarenessdays.com/…/valentines-day/ | ~1,850 | Top (date line) | 0 | Fresh 2027 date, FAQ, dates by year | UK-only; nothing for senders abroad |
| 2 | twinkl.com/event/valentines-day-2024-nz-2027 | 2 (empty shell) | n/a | 0 | Domain authority | 2024 slug; snippet flagged wrong weekday on a variant |
| 3 | calendardate.com/valentines_day_2027.htm | ~500 | H1 | 0 | Exact-match URL | Thin; mixes 2026/2027 |
| 4 | calendarlabs.com/holidays/us/valentines-day.php | ~1,600 | H2 | 0 | Calendar authority | "2026" ×77 vs 2027 ×39; US-only |
| 5 | calendar-12.com/holidays/valentines_day/2027 | ~490 | H1 | 0 | Exact-year URL | Date only |
| 6–10 | publicholidays, calendar-365, punchbowl (competitor), officeholidays, twinkl usa-2026 | 270–1,170 | Early | 0 | Exact match / multi-year tables | No time content; twinkl blocked |

Weak count: 10 of 10 have zero time-zone, IST, UTC/GMT or midnight mentions; 0 of 10 say where the day starts or ends.
Cannibalisation: 6 of top 10 shared with b1 `when-is-valentines-day-2027` serp; 3 with b1 `valentines-day-2027` → gate triggered, angle sharpened to time zones (recorded in structuralLimitations).

## Phase 2 — gap
- Table stakes: Sunday 14 Feb 2027; date fixed. (Stated in sentence one; multi-year tables left to b1.)
- Gap: global start/end (Kiritimati UTC+14 → American Samoa UTC−11, 49 h), IST conversions both directions, February DST state (US to 14 Mar, UK to 28 Mar, NSW to 4 Apr; QLD/WA/NT none), Gulf no-DST, Sydney–Brisbane split.
- Fan-out: what time Valentine's starts in India; where first; US/UK midnight in IST; India–Australia gap in Feb; is US on DST in Feb.
- Angle: wins by being the only post for the query that converts the day's start into IST with February-correct offsets, using the 48.3% phone-open share to argue the recipient's clock decides send time.

## Offsets computed (Node Intl / IANA tz, for 2027-02-14) and verified
IST +5:30; New York −5; Chicago −6; Los Angeles −8; Honolulu −10; London 0; Dubai/Muscat +4; Riyadh/Doha/Kuwait/Bahrain +3; Sydney/Melbourne +11; Adelaide +10:30; Brisbane +10; Perth +8; Kiritimati +14; Pago Pago −11. NY switches 14 Mar 2027; Sydney switches back 4 Apr 2027 (Intl check matches statutes).

## Phase 3 — sources (all fetched)
1. timeanddate.com/time/dateline.html — Kiritimati UTC+14, American Samoa UTC−11, three dates at once 10:00–10:59 UTC (undated).
2. law.cornell.edu 15 U.S.C. § 260a — DST from second Sunday of March.
3. legislation.gov.uk SI 2002/262 — summer time from last Sunday in March (in force 11 Mar 2002).
4. nsw.gov.au daylight saving — AEDT ends 3 am Sun 4 Apr 2027; QLD/WA/NT do not observe.
5. PMC8180357 (Contemp Fam Ther, 6 Jun 2021) — 31 National Guard couples; time-zone call coordination → stress; planning/routine → trust. Full text read (PMC via Firecrawl).
6. PMC12648802 (BMC Health Serv Res, 25 Nov 2025) — 10 Nigerian immigrants; "burden… especially with the time difference". Full text read.
Not reused: sibling's NIST/GOV.UK clock pages; b1's Cornell 5 U.S.C. § 6103 (different section). jcheck: both journals 0 posts (Europe PMC REST 503 for other lookups). Papers search: Europe PMC queries on "time zone"/"time difference" × long-distance/transnational/couples; SAGE (J Soc Pers Relat, Time & Society) and Frontiers hits excluded by rule.

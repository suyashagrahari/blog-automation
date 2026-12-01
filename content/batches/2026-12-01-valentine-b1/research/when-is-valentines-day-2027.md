# Research brief — when-is-valentines-day-2027

Keyword: **when is valentines day 2027** · PLAN row n=4 · cluster year-date · language en · run 2026-12-01

## Phase 0 — data gate

No Valentine's-specific usage data exists in facts.md (BRIEF §3). Facts that genuinely bear on a *date* query are
the planning-lead-time lines (Raksha Bandhan 2026, n = 89, used and labelled as the nearest occasion analogue) and
two platform-wide lines (phone-open share, /love-gf view share). Gate passes on 4 facts, but only the lead-time
lines are strongly relevant; the phone and love-gf lines are context for the planning section, not the date answer.

## Phase 1 — SERP (WebSearch, 1 Dec 2026, 1 search)

Results returned: awarenessdays.com (3 URLs), twinkl.com event pages (4 URLs), calendarlabs.com, calendardate.com,
calendar-12.com, calendar-365.com (2), punchbowl.com, publicholidays.com. Fetched with ctx_fetch_and_index.

| # | Page | Words (approx) | Answer position | Data / dates | Format | Why it ranks | Where it lags |
|---|---|---|---|---|---|---|---|
| 1 | awarenessdays.com/…/valentines-day/ | ~1,850 | H1 line 2: "Sunday 14 February 2027" | Search volumes (UK 368k/mo, US 1M/mo), weekday list 2026–2031, gov.uk bank-holiday link, Vatican News for the saint | Date card, FAQ, history H2s | Fresh ("checked 18 November 2026"), answer first, sourced, deep | UK-centric; no India status, no US Presidents' Day weekend link, no Valentine Week, no other love days (Qixi, Dwynwen, White Day, Brazil) |
| 2 | twinkl.com/event/valentines-day-2024-nz-2027 | n/a | — | — | — | Domain authority, many year-variant URLs | 403 (Incapsula) — judged from snippet only; URL slugs still carry "2024", search summary flagged conflicting weekdays across its variants |
| 3 | calendarlabs.com/holidays/us/valentines-day.php | ~1,600 incl. nav | H2 near top: "Sunday, 14th of Feb (2/14/2027)" | "45th day of 2027", history incl. Pope Gelasius 496 | Fact box, history prose | Exact-match H2, calendar-tool authority | Labels the day "National" (reads as a holiday); 77 occurrences of "2026" in nav; unsourced legends; no other countries' dates |
| 4 | calendardate.com/valentines_day_2027.htm | ~500 | First line under calendar | Month grid showing Ash Wed 10 Feb, Presidents Day 15 Feb, "75 days" countdown | Calendar grid | Exact-match URL/title, countdown | Thin; does not explain the Sunday + Monday-holiday long weekend it displays; no India/UK |
| 5 | calendar-12.com/holidays/valentines_day/2027 | ~490 | Grid + "second Sunday of February" | Weekday grid 2027–2031 | Grid | Exact-match URL | Thin, no sources, no context beyond the US |
| 6 | publicholidays.com/valentines-day/ | ~270 | Para 2 | 2025–2028 table | Table | Brand/topic authority | Thinnest; US only |

Dated observation (1 Dec 2026): all five readable pages print Sunday 14 February 2027 correctly. None of the five
gives the 2027 date of Qixi, St Dwynwen's Day or White Day, and none states India's holiday status. Weak count in
the top results: 4 of 6 (calendardate, calendar-12, publicholidays thin; twinkl unreadable with a 2024 slug);
calendarlabs carries the misleading "National" label.

## Phase 2 — gap

- Table stakes: the date + weekday, fixed-date explanation, next-years weekday list, holiday status, brief origin.
- Gap: (1) the other love days in 2027 with verified dates — Qixi falls Sunday 8 Aug 2027 (HKO lunar table: 7th
  lunar month begins 2 Aug), St Dwynwen Mon 25 Jan, White Day Sun 14 Mar, Dia dos Namorados Sat 12 Jun;
  (2) India's status from the DoPT 2027 OM (not in 17 gazetted or 32 restricted holidays; Basant Panchami RH falls
  Thu 11 Feb inside Valentine Week); (3) US Washington's Birthday Mon 15 Feb 2027 → a three-day weekend for
  Monday–Friday federal staff; (4) Lunar New Year Sat 6 Feb 2027 → 14 Feb is day 9 of the Year of the Goat;
  (5) US-India time gap 10.5 h until US DST starts Sun 14 Mar 2027.
- Stale data: calendarlabs' nav still on 2026 templates; twinkl slug "2024".
- Fan-out: what day of the week; is it a holiday (US/India/UK); is it always 14 Feb / why; Valentine Week 2027 dates;
  how many days left; which countries celebrate on a different day; when is Chinese Valentine's Day 2027; White Day;
  Brazil; Wales; what's next to it in the calendar.

**Angle:** This post wins by being the only page in the 1 Dec 2026 results that pairs the verified 14 Feb 2027 date
with government-sourced holiday status for the US and India and the verified 2027 dates of four other love days
(Qixi 8 Aug, Dwynwen 25 Jan, White Day 14 Mar, Dia dos Namorados 12 Jun), using SubhSandesh's Raksha Bandhan
lead-time data (49.4% built on the day, n = 89) to time the plan.

## Phase 3 — sources (all fetched 2026-12-01)

1. 5 U.S.C. § 6103 (Cornell LII) — https://www.law.cornell.edu/uscode/text/5/6103 — 11 legal public holidays;
   Washington's Birthday = third Monday in February (= Mon 15 Feb 2027); 14 Feb not listed. OPM's 2027 schedule
   (https://www.opm.gov/policy-data-oversight/pay-leave/federal-holidays/) confirms Mon 15 Feb but was NOT cited:
   siblings valentines-day-2027 and valentine-week-list-2027 already hold it at the 2-post URL cap.
2. DoPT O.M. No.12/2/2023-JCA dated 16.07.2026, forwarded by Department of Posts letter dated 08-09-2026 —
   https://utilities.cept.gov.in/dop/pdfbind.ashx?id=15435 — 17 gazetted + 32 restricted holidays for 2027;
   no gazetted holiday in February; Sri Panchami/Basant Panchami RH Thursday 11 Feb; Easter Sunday 28 Mar.
3. Hong Kong Observatory, Gregorian-Lunar Calendar Conversion Table of 2027 —
   https://www.hko.gov.hk/en/gts/time/calendar/text/files/T2027e.txt — 1st lunar month begins Sat 6 Feb 2027
   (Year of the Goat); 14 Feb = lunar day 9; day 15 = Sat 20 Feb; 7th lunar month begins Mon 2 Aug → 7th day =
   Sun 8 Aug 2027.
4. Museum Wales (Amgueddfa Cymru), "St Dwynwen's Day" — https://museum.wales/articles/1180/St-Dwynwens-Day/ —
   celebrated in Wales on 25 January; Welsh patron saint of love and friendship; 5th century; Llanddwyn church.
5. BBC News Brasil, republished by O Povo 12 Jun 2026 —
   https://www.opovo.com.br/agencia/bbc/2026/06/12/por-que-o-dia-dos-namorados-e-em-junho-no-brasil-e-em-fevereiro-no-resto-do-mundo.html
   — 12 June since 1948; eve of Santo Antônio (13 June, "santo casamenteiro"); created by ad man João Doria for
   the Exposição Clipper store to lift weak June sales; now Brazil's third-best retail date after Christmas and
   Mother's Day.
6. Yen et al., PLOS ONE 2025, "Suicide rates around Chinese and western valentine's days in Taiwan" —
   https://europepmc.org/article/PMC/PMC12527142 (peer-reviewed, CC BY, full text read) — 7th day of 7th lunar
   month = Chinese Valentine's Day, millennia-long history, observed similarly to 14 Feb in modern Chinese-culture
   societies; lists its Gregorian dates 2012–2022 (2 Aug to 28 Aug). Cited ONLY for the calendar facts; the
   paper's subject (suicide risk) is named neutrally in the post.

Verified but not linked: gov.uk/bank-holidays.json — no bank holiday in February 2027 in any UK nation.
White Day 14 March, began in Japan 1978 — Wikipedia (entity only, in sameAs, not body).
Korea's monthly "14th" days: no citable source found → cut from the post (PLAN angle mentioned it).
Searched (findpapers): "Valentine's Day White Day Japan chocolate gift giving", "Qixi festival Chinese Valentine's
Day", "Valentine's Day cross-cultural celebration romantic holiday", "Dia dos Namorados"; Europe PMC OA queries.
Ogasawara 1996 (Int J Japanese Sociology, Wiley) is paywalled — abstract only, not used.
Chaucer (gutenberg) returned HTTP 503 three times — not used.

## Brief checks
- Brief: Valentine's Day 2027 = Sunday 14 Feb, 75 days from 1 Dec 2026 — confirmed (OPM grid / computation / HKO).
- Brief Valentine Week weekdays — confirmed by computation (Rose Day Sun 7 Feb … Kiss Day Sat 13 Feb).
- Brief: not a public holiday in US/UK/India — confirmed at OPM / 5 U.S.C. § 6103, gov.uk JSON, DoPT OM.
- Sibling overlap: valentines-day-2027-day-of-the-week not on disk at write time; overlap count not measurable.

## Sibling check (2026-12-01)
valentines-day-2027 (same batch) already lists Valentine Week day by day and mentions White Day; this post compresses Valentine Week to one sentence and drops a White Day FAQ.

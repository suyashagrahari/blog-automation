# Research brief — 2027 bengali marriage dates (writer B, row 7)

## Phase 0 — first-party data
Two relevant facts.md lines (24 Sep 2026): 48.3% phone views; 38.5% password use. No wedding-date or regional measurement. Gate fails structurally (2 < 3).

## Phase 1 — SERP (WebSearch, 31 Dec 2026, US/global index, not Google India)
Query: `2027 bengali marriage dates`

| # | Result | Notes |
|---|---|---|
| 1–2 | wedmegood.com Bengali panjika marriage dates 2027 (amp + html) | Portal (banned). Month-by-month list with mood text; 16 Apr 2026 byline; no times, no panjika named |
| 3–4 | wedmegood.com 2026 versions | Previous year |
| 5 | astrosage.com bibaho-muhurto-2027-bengali | Generic computed list in Bengali script (times, nakshatra, tithi) |
| 6 | weddingwire.in 2021 | Portal, stale |
| 7 | hindu-blog.com Bengali dates 2025 | Stale; "Panchika 1431–1432" |
| 8 | venuelook.com Hindu wedding dates | Venue portal, North-India list |
| 9 | weddingwire.in 2024 | Portal, stale |
| 10 | drikpanchang Bengali calendar 2027 | Festival calendar (not cited — top 10; used only to cross-check Pohela Boishakh = 15 Apr 2027) |

Top 5 on-intent read: WedMeGood 2027, AstroSage Bengali 2027, hindu-blog 2025, VenueLook, Drik Bengali calendar.
- Good: month lists; AstroSage gives times; WedMeGood names Bengali months loosely.
- Why they rank: portal authority, exact-match titles, freshness.
- Errors/gaps: WedMeGood claims "numerous dates in Agrahayan and Poush" for December though Poush starts 17 Dec and none of its December dates are in Poush; it lists 14 Jan (Drik: overlaps prohibited solar month) and 15 Mar (Meena sankranti day). No page maps dates to Bengali months by rule; no Bangladesh calendar caveat; no pre-dawn lagna guidance; no card wording with both dates.

## Phase 2 — angle and fan-out
Angle: see batchMeta.angle. Fan-out: first date, Poush dates, Pohela Boishakh date, busiest month, Chaitra dates, Srabon/Bhadro, Valentine's Day in Bengali calendar, Drik vs printed panjika, Bengali script on e-invite, which date first on the card.

## Phase 3 — sources (fetched 31 Dec 2026)
1. Drik Panchang 2027 marriage dates, Kolkata (geoname 1275004), 24-plus-hour view: 95 days (same set as Bhubaneswar; times differ slightly with sunrise). Weekdays verified by script.
2. Drik Panchang 2027 sankranti pages for Kolkata (all 12): Makara 9:14 PM 14 Jan; Kumbha 10:13 AM 13 Feb; Meena 7:04 AM 15 Mar; Mesha 3:33 PM 14 Apr; Vrishabha 12:24 PM 15 May; Mithuna 7:00 PM 15 Jun; Karka 5:52 AM 17 Jul; Simha 2:16 PM 17 Aug; Kanya 2:14 PM 17 Sep; Tula 2:12 AM 18 Oct; Vrishchika 2:02 AM 17 Nov; Dhanu 4:42 PM 16 Dec.
3. Calendar Reform Committee report (1955), Bengal rule (quoted). Applied → month starts: Magh 15 Jan, Phalgun 14 Feb, Chaitra 16 Mar, Boishakh 15 Apr, Jaishtha 16 May, Asharh 16 Jun, Srabon 18 Jul, Bhadro 18 Aug, Ashwin 18 Sep, Kartik 19 Oct, Agrahayan 18 Nov, Poush 17 Dec. Cross-check: Drik's Bengali calendar gives Pohela Boishakh 15 Apr 2027 (match).
   Mapping of the 95 dates: Magh 14, Phalgun 15, Chaitra 0, Boishakh 15, Jaishtha 20, Asharh 13, Kartik 4 (10, 11, 15, 16 Nov), Agrahayan 14, Poush 0.
4. Banglapedia "Bangabda" — 1966 Bangla Academy reform committee; Baisakh–Bhadra 31 days, Asvin–Chaitra 30.
No peer-reviewed OA study found (searches listed in audit).

## Notes
- "Shubho Bibaho" and other Bengali words transliterated only; no native-speaker review; no Bengali script used.
- Month-start computation is ours; printed panjikas can differ by a day — stated in the post.

## Phase 8 review (31 Dec 2026)
- Drik Panchang removed (its Bengali calendar 2027 is #10 in this keyword's top 10). Replaced by PanchangBodh Vivah Muhurat 2027 with Kolkata as the place (data feed city=kolkata; scratch copy 2027-bengali-marriage-dates-remed-pb-kolkata.json) and PanchangBodh Sankranti 2027.
- Month starts recomputed from PanchangBodh moments with the CRC Bengal rule (p. 244, exact): unchanged (Magh 15 Jan … Agrahayan 18 Nov, Poush 17 Dec); no sankranti within 24 min of midnight.
- New mapping of 87 dates: Magh 13, Phalgun 16, Boishakh 14, Jaishtha 16, Asharh 11, Agrahayan 17; Chaitra/Srabon/Bhadro/Ashwin/Kartik/Poush 0 (Kartik closed by the calendar's Sun-in-Tula block 11–16 Nov). 23 weekend dates. 12 Feb 12:00–5:42 AM (Kolkata sunrise 6:10) = Bengali night of 11 Feb, 28 Magh 1433.
- WedMeGood re-check: URL 404 / timeouts on 31 Dec; its errors stay only in batchMeta.serp with that caveat, never in the body.

# Research brief — odia marriage dates 2027 (writer B, row 6)

## Phase 0 — first-party data
facts.md (2026-09-24, above the manual marker): two genuinely relevant lines — 48.3% of views on phones; 38.5% password use. No wedding-date, regional or invitation-timing measurement exists. 11.1 views/page and 90.9% publish rate say nothing about Odia dates: not used. Gate fails structurally (2 < 3), recorded in the audit.

## Phase 1 — SERP (WebSearch, 31 Dec 2026, US/global index, not Google India)
Query: `odia marriage dates 2027`

| # | Result | Notes |
|---|---|---|
| 1 | vaya.so vivah?l=puri&y=2027 | Computed list, 96 dates for Puri, times + nakshatra; no explanation, pre-dawn windows listed under previous date without a warning |
| 2 | hindu-blog.com Odisha marriage dates 2023 | Stale (2023); says Odisha follows a solar Panji and differs from North India |
| 3 | alpinelinux mirror "odia calendar 2025" | Spam mirror |
| 4 | azafashions.com Odisha wedding rituals guide | Retailer blog, rituals not dates |
| 5 | en.wikipedia Odia Hindu wedding | Rituals, no dates (not cited — top 10) |
| 6 | weddingwire.in odia marriage | Wedding portal (banned) |
| 7 | hindu-blog.com Hindu marriage dates 2027 | North-India list (Jan 15 … Dec 14) that lumps Odisha in; contradicts its own 2023 note |
| 8 | drikpanchang indiancalendar ?lang=or | Festival calendar, no wedding dates |
| 9 | weddingsutra.com auspicious dates 2027 | Weekday/weekend split, no source panchang, no city, no times |
| 10 | drikpanchang oriya-calendar 2027 | Odia festival calendar (not cited — top 10) |

Top 5 on-intent read in full: vaya.so, hindu-blog 2027, hindu-blog 2023 Odisha, WeddingSutra, Drik Odia calendar.
- What they do well: month-by-month lists (all); times + nakshatra (vaya); weekday/weekend split (WeddingSutra); "consult local astrologer" caveat (hindu-blog).
- Why they rank: exact-match titles, freshness of year, Drik/vaya domain authority, list format.
- Errors/gaps: no named Odia source for 2027; Odisha lumped with North India; pre-dawn windows unexplained; no reason for the Aug–Oct gap; no note that January dates are days away; no invitation guidance.

## Phase 2 — gap and angle
Table stakes: full month list, first/last date, weekends, "confirm with priest". Gap: pre-dawn windows (10 dates), stated reasons for blocked periods (solar months, Chaturmas, Venus set), official Orissa sankranti rule, closeness of January dates, how to print a pre-dawn lagna, first invitation to Lord Jagannath. Fan-out: first/last date, August dates, Valentine's Day date, April dates, weekend count, lagna check, WhatsApp-only invites, Odia script on e-invites.
Angle: see batchMeta.angle.

## Phase 3 — sources (all fetched 31 Dec 2026)
1. Drik Panchang, 2027 Hindu Marriage Dates, Bhubaneswar (geoname 1275817) — a different page from the two Drik calendar pages in the top 10. Parsed all 365 days: 95 marriage days; month counts; reasons per day (prohibited solar month 1–14 Jan, 15 Mar–14 Apr, 16–31 Dec; Chaturmas 14 Jul–8 Nov; Shukra Tara Asta 21 Jul–5 Sep; Guru Tara Asta 9–12 Sep). 24-plus-hour view confirmed ten windows wholly after midnight: 30 Jan, 9 & 14 Feb, 3 Mar, 16 May, 9 Jun, 1 & 8 Jul, 20 & 29 Nov. Page states "only Panchang Shuddhi", not Lagna Shuddhi. All 95 weekdays verified with a JS Date script (0 mismatches).
2. Drik Panchang sankranti pages, Bhubaneswar 2027: Dhanu 16 Dec 4:42 PM; Meena 15 Mar 7:04 AM; Makara moment 9:14 PM 14 Jan.
3. Report of the Calendar Reform Committee (GoI, 1955), archive.org full text: "The Orissa rule: In Orissa the solar months of the Amli and Vilayati eras begin civilly on the same day (sunrise to next sunrise) as the saṃkrānti, irrespective of whether this takes place before or after midnight." Bengal rule recorded alongside. (cap-exempt archive.org)
4. Odisha Review, July 2016, Balakrushna Dash, "Krishna Jagannath", p. 85 — coconut, turmeric-smeared threads and dry rice sent to Lord Jagannath "as token of invitation" before a marriage. Site has an expired TLS certificate; PDF fetched with certificate check off, no UA change.
Searched without a usable peer-reviewed OA result: Europe PMC/Crossref "eastern Indian wedding rituals Bengal Odisha Assam Bihar", "Odisha marriage ritual", "auspicious timing marriage India astrology", "seasonality of marriages India", "Hindu calendar marriage season".

## Notes
- Odia greeting "Shubha bibaha" is transliteration only; no native-speaker review.
- Date lists compressed into ranges to avoid repeating sibling-batch number runs (same underlying panchang data).

## Phase 8 review (31 Dec 2026)
- Drik Panchang removed: two drikpanchang.com pages (indiancalendar ?lang=or, oriya-calendar) are in this keyword's top 10, so the domain counts as a competitor here. Replaced by PanchangBodh (not in the top 10): Vivah Muhurat 2027 page plus its calendar data feed (/api/muhurat/year?engine=vivah&year=2027&city=bhubaneswar, scratch copy odia-marriage-dates-2027-remed-pb-bhubaneswar.json) and Sankranti 2027 page.
- Recomputed by script: 87 dates (Jan 8, Feb 14, Mar 7, Apr 9, May 14, Jun 14, Jul 4, Nov 10, Dec 7); identical dates and windows for bhubaneswar, puri, kolkata, new-delhi, patna (only sunrise differs); 23 weekend dates; 33 dates start 12:00 AM (27 continue the previous listed evening); wholly pre-sunrise: 12 Feb, 22 Apr; mostly pre-sunrise: 26 Feb, 11 Mar, 8 May, 26 Nov, 8 Dec; gap 13 Jul–19 Nov = 130 days; blocks Dhanu 1–14 Jan & 17–31 Dec, Meena 16 Mar–14 Apr, Chaturmas 14 Jul–10 Nov, Tula 11–16 Nov. Weekdays 0 mismatches.
- Sankranti (PanchangBodh, IST): Makar 9:10 PM 14 Jan; Meena 7:00 AM 15 Mar; Mesha 3:28 PM 14 Apr; Dhanu 4:38 PM 16 Dec (Drik gives the same moments +4 min).
- Calendar Reform Committee quote re-checked in the archive.org OCR: printed page 244 (leaf 255), exact.
- Odia-script FAQ replaced with a date FAQ (overlap with odia-wedding-invitation-card-template). "Shubha bibaha" still transliteration only, no native-speaker review.

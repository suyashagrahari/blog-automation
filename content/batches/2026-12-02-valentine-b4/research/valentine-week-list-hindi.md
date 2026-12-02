# Research brief: valentine-week-list-hindi

- Keyword (targeted): `valentine week list in hindi`. Anchor keyword: same.
- Row: PLAN.json #154, language `hi`. The body is in Devanagari, as BRIEF §6 requires.
- Measured: 2026-12-02. Searches: 1 WebSearch (standard, US index).

## Phase 1: SERP (top 10 as returned)

| # | URL | Lang / date | What it covers | Why it ranks | Where it lags |
|---|---|---|---|---|---|
| 1 | aajtak.in …valentine-week-list-2026…2451729 | Hindi, 2026-01-30 | The 2026 list (7–14 Feb) in the dek, then a paragraph per day on what to give | Very high authority, exact Hindi intent, answer in the dek | Covers 2026 only. No weekdays and no tithi. Opens with scene-setting ("फरवरी के महीने को प्यार का महीना"). Says "पूरी दुनिया में" with no source. No mention of Basant Panchami |
| 2 | en.wikipedia.org/wiki/Valentine%27s_Week | English, live page | An 8-day list with short history and culture notes | Entity authority, clean list | Not in Hindi. No year, no weekdays, no Hindu-calendar context |
| 3 | oneindia.com …full-list-2024… | English, 2024-02-06 | The 2024 list plus anti-Valentine days (Slap Day and the rest) | News authority, old URL | Stale. Lists the folklore days with no caveat. No 2027 dates, no tithi. The direct fetch returned 403, so it was read via r.jina.ai |
| 4 | dev.to/theunitedindian/valentine-week-40nm | ? | HTTP 404 on 2026-12-02 | Leftover ranking | Dead page |
| 5 | shinyu.ai/learn/february-love-days-list | ? | HTTP 404 | Leftover ranking | Dead page |
| 6 | navbharatlive.com …1542410 | Hindi, 2026-01-30 | Explainer on why the week has 7 days, with a one-line "psychology" note per day | Hindi news authority, byline | No 2027 dates, no weekdays, no tithi. Claims "सदियों पुरानी परंपराएं" with no source |
| 7–10 | dev.to 41en, geeksforgeeks ?p=, navbharatlive amp, thequint | judged from title only | English lists, or duplicates | n/a | — |

Weak count: 6 of 10 are weak (3 dead, 1 stale 2024 page, 1 off-intent GfG page, 1 undated English list). Only 2 of the 10 are Hindi pages, and both print 2026. None of the 10 titles says 2027. None of the 6 pages read gives a 2027 weekday per day or any tithi. AI Overview: not visible through WebSearch.

Cannibalisation: the most top-10 URLs this SERP shares with any prior post's `batchMeta.serp` is 2. That happens three times: b1 valentine-week-in-hindi, b1 valentine-week and b3 valentine-week-days-in-indian-languages. This is below the gate of 4.

## Phase 2: Gap

- Table stakes: the 8 named days with their Feb dates (7–14).
- Gap: a 2027 list in Hindi that gives the weekday plus the panchang tithi at sunrise plus the time each tithi ends. Also the Promise Day = Basant Panchami overlap compared with 2026 and 2028, which shows it is a one-off. Also a check that the list holds outside Delhi (Mumbai, Kolkata, Chennai, New York, San Francisco, London).
- Stale data: every ranking Hindi page prints 2026, and oneindia prints 2024.
- Fan-out sub-queries: the 2027 dates and weekdays; what a tithi is; the tithi on Valentine's Day; the Basant Panchami muhurat; whether the month is Magha or Phalguna (amanta vs purnimanta); whether the list holds abroad; whether the tithis are the same in every city; print vs phone.
- Angle: the post wins by being the only one that gives the weekday, the sunrise tithi and the tithi-end minute for all 8 days. Those times come from SubhSandesh's own computation, cross-checked against Drik Panchang and USNO.

## Phase 3: Sources (all fetched 2026-12-02)

1. Sewell & Dikshit, *The Indian Calendar* (1896). Public-domain text, full text read on archive.org (`indian-calendar-r.-sewell-sankara-balakrishna-dikshit`). It supports these points: a tithi is a 12° gain of the moon over the sun; a lunation has 30 tithis; the tithi current at sunrise is the day's tithi for civil purposes; 354 days hold 360 tithis, which is why some tithis are expunged (kshaya); the northern purnimanta month starts with the dark half and ends at full moon. Note: the archive.org scan carries a CC BY-NC-ND notice, so the post cites the book and links to it but reproduces nothing.
2. *Report of the Calendar Reform Committee* (GoI/CSIR, 1955), archive.org `dli.csl.963`, full text. It says tithis are "calculated for each locality", so the same tithi may not fall on the same day everywhere.
3. USNO moon-phases API: new moon 6 Feb 2027 15:56 UTC, first quarter 14 Feb 07:58 UTC, full moon 20 Feb 23:23 UTC. The domain is cap-exempt.
4. Drik Panchang month view, New Delhi, Feb 2027. This is the date reference and is cap-exempt. It gives the sunrise tithis (Pratipada through Ashtami) and these festivals: Mauni Amavasya 6 Feb, Chandra Darshana 8 Feb, Vasant Panchami 11 Feb, Ratha Saptami and Kumbha Sankranti 13 Feb, Bhishma Ashtami 14 Feb, Magha Purnima 20 Feb.
5. Drik Panchang Vasant Panchami pages: 2027 is Thu 11 Feb (muhurat 07:03–12:36; Panchami from 03:04 on 11 Feb to 03:18 on 12 Feb); 2026 was Fri 23 Jan; 2028 is Mon 31 Jan.

The following findpapers.mjs queries found no relevant open-access peer-reviewed paper: "Hindu lunisolar calendar tithi Gregorian", "Indian calendar panchang", "tithi lunar day Indian calendar" and "lunar calendar festival timing moon phase". The Crossref hits were paywalled books, SSRN preprints, or IJISRT, which is predatory and excluded.

## Own computation (first-hand)

Method: astronomy-engine 2.1.19 `SearchMoonPhase(k·12°)` for k = 0…8, plus New Delhi sunrise. The script is in the session scratchpad as `valentine-week-list-hindi-tithi.mjs`.

Tithi start times (IST): Pratipada 6 Feb 21:26 · Dwitiya 7 Feb 23:28 · Tritiya 9 Feb 01:07 · Chaturthi 10 Feb 02:20 · Panchami 11 Feb 03:05 · Shashthi 12 Feb 03:19 · Saptami 13 Feb 03:00 · Ashtami 14 Feb 02:07 · Navami 15 Feb 00:42.

Tithi lengths run from 26h02m (Pratipada) down to 22h34m (Ashtami). The sunrise tithi is the same on all 8 days in Delhi, Mumbai, Kolkata, Chennai, New York, San Francisco and London.

Cross-checks: the computed new moon matches USNO to the minute. The computed Panchami window (03:05–03:19) is within 1 minute of Drik's (03:04–03:18). All 8 sunrise tithis match Drik.

## Brief claims checked

- The angle says the week falls in "Magha/Phalguna". In fact all 8 days are Magha Shukla in both amanta and purnimanta reckoning. "Magha – Phalguna 2083" is only the header of Drik's February month view.
- "Basant Panchami on Promise Day (Thu 11 Feb 2027)": confirmed (Drik).
- "Valentine's Day 2027 = Sun 14 Feb; week 7–14 Feb": confirmed against weekday arithmetic and the Drik grid.

# Research brief: is-valentines-day-a-holiday (PLAN row 41)

- Keyword: `when is valentine's day 2027 holiday` (also measured: `is valentine's day a holiday`)
- Slug: `is-valentines-day-a-holiday` (checked free in Strapi, 2026-12-01)
- Lane: legal status of observances / public holiday law; country-by-country; restrictions
- Searches used: 3 of 3 (two SERP queries, one for the Pakistan court order)

## Phase 0: first-party data

facts.md has no Valentine's or holiday data. Used, with labels in the body:
1. Raksha Bandhan 2026 lead time (n = 89): 49.4% built on the day itself. Bridge: Raksha Bandhan is a restricted (optional) holiday on India's 2027 DoPT list, so it is the nearest no-day-off occasion we have data for.
2. Of 79 on-time rakhi pages, 86.1% within 24 hours.
3. 48.3% of shared pages opened on a phone.
Gate passes on count; relevance is analogue-level and is disclosed.

## Phase 1: SERP, measured 1 Dec 2026 (WebSearch, US)

Query `is valentine's day a holiday`:

| # | Page | Words / format | Where the answer sits | Why it ranks | Where it lags |
|---|---|---|---|---|---|
| 1 | regain.us "Is Valentine's Day A Holiday?" | Fetch returned empty; judged from title/snippet | Unknown | Exact-match title, brand authority | History-led per title ("exploring the history of February 14"); no law, no 2027 |
| 2 | timeanddate.com/holidays/us/valentine-day | ~1,000 words, quick-facts table, H2 "Is Valentine's Day a Public Holiday?" | Top: "Type: Observance" + one sentence | Authority, 2027 date box, direct answer | One line on status; no statute; no Monday 15 Feb holiday; country pages are thin clones |
| 3 | timeanddate.com/holidays/common/valentine-day | ~1,500 words, history H2s, list of alternative love days | Paragraph 4: "not a legal public holiday anywhere" | Global framing, 54-country count, Colombia date | Claim unsourced; no restrictions; mostly history |
| 4 | britannica.com/topic/Valentines-Day | 403 on fetch | n/a | Encyclopedic authority | History only (snippet); no holiday law or 2027 |
| 5 | calendarlabs.com/holidays/us/valentines-day.php | ~600 words + nav | Top: date, day 45 of 2027 | Correct 2027 date | Labels the day "National" (reads as a holiday); copied origin myths |

Also in top 10: party.alibaba.com (AI-generated Q&A), timeanddate country clones (Canada, India, Ukraine, Australia), rd.com (404), shutterfly glossary, aftership (403), ducksters, thesaurus.com spelling page.

Query `when is valentine's day 2027 holiday`: awarenessdays (3 dated URLs), twinkl (3 NZ/US event pages; two print the wrong weekday for 14 Feb 2027), calendarlabs, calendardate, calendar-365, calendar-12, punchbowl, publicholidays.com ("fairly major observance", US-only, correct Sun 14 Feb 2027 and Mon 14 Feb 2028).

Dated observation of the 10 pages we could judge: 0 name a statute or official holiday list; 0 mention Monday 15 Feb 2027 as a holiday; 0 cover restrictions; 1 labels the day "National"; 2 print a wrong 2027 weekday.

## Phase 2: gap and angle

- Table stakes: the date (Sun 14 Feb 2027), "observance, not a public holiday", a US answer.
- Gap: no page cites the actual 2027 lists; none explains observance vs public holiday as law; none notes the Monday 15 Feb holiday (US, Alberta, BC); none covers Pakistan/Malaysia restrictions; none covers who still works on a Sunday 14 Feb.
- Stale/wrong: Twinkl weekdays; calendarlabs "National".
- Fan-out: day off work? schools? banks/post? Monday 15 Feb? India? UK bank holiday? Philippines? why not federal? banned in Pakistan? can employer make me work?
- Angle (batchMeta.angle): only page answering from five governments' own 2027 lists + the Monday holiday + sourced restrictions, with Raksha Bandhan lead-time data on no-day-off occasions.

Siblings checked: when-is-valentines-day-2027 (bullets on US/India/UK status), valentines-day-2027, valentines-day-2027-day-of-the-week, valentines-day-2027-uk. No line or table design reused; this post's table is country x legal status x nearest Feb holiday x list contents.

## Phase 3: sources (all fetched 2026-12-01)

| Source | Type | Subject test | Used for |
|---|---|---|---|
| DoPT 2027 holiday O.M. (utilities.cept.gov.in PDF) | Government list | Yes | 17 gazetted / 32 restricted; VD absent; no Feb gazetted; Basant Panchami Thu 11 Feb; Raksha Bandhan RH Tue 17 Aug; no substitute for weekly-off clashes |
| alberta.ca general holidays | Government list | Yes | Family Day Mon 15 Feb 2027 |
| lawphil.net Proclamation 1427 | Executive order | Yes | 10 regular holidays; Feb entries only CNY 6 Feb, EDSA 25 Feb |
| Al Jazeera, 8 Feb 2018 | News | Yes | IHC order 13 Feb 2017; PEMRA 2018 broadcast ban; verdict pending |
| JIMK 26(2) 2025, Sarawak fatwa study | Peer-reviewed, OA | Yes | Sarawak fatwa 11 Aug 2008 (haram); national/state fatwas exist |
| Ius Novum 20(2) 2026, Poland holiday law | Peer-reviewed, OA (CC BY-NC-SA, cited only) | Yes (holiday law) | Sundays + 13 statutory days; unpaid release for non-statutory religious days |

Verified but not linked (caps/link budget): 5 U.S.C. § 6103 (11 holidays; Washington's Birthday third Monday in Feb), gov.uk bank-holidays.json (no Feb 2027 entries; St Patrick's 17 Mar NI), BC 2027 statutory list (Family Day 15 Feb), Ontario ESA guide (nine public holidays incl. Family Day).

Tried and dropped: mom.gov.sg and data.gov.sg (TLS blocked by local network filter), fairwork.gov.au (timeout), australia.gov.au (no list returned), u.ae (no 2027 list), Emerald Indonesia holiday-law paper (403), dawn.com (403), Europe PMC "valentine's day" title search (only Frontiers/Elsevier hits, banned).

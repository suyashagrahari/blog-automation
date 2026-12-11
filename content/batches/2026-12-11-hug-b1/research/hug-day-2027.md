# Research brief — hug-day-2027 (row 2, keyword "hug day 2027")

## Phase 0 — first-party data
facts.md has no Hug Day / Valentine-week segment. Lines that bear on a working-Friday Hug Day: phone-open share (48.3%), password share (38.5%), median edit gap (2.5 h, apology dashboard, n = 1,396). All three are platform-wide and labelled so in the body. Gate passes on relevance, not on Hug Day specificity.

## Phase 1 — SERP (11 Dec 2026)
Engine: `node scripts/serp-ddg.mjs "hug day 2027" --region in-en --n 10` (DuckDuckGo India-English; it returned results this time). Google India not checked.

| # | URL | On intent? |
|---|---|---|
| 1 | nationaltoday.com/hug-day/ | yes |
| 2 | daysoftheyear.com/days/hugging-day/ | no — National Hugging Day (21 Jan) |
| 3 | nationaltoday.com/national-hugging-day/ | no — NHD |
| 4 | whatistheday.com/special-days/national-hugging-day | no — NHD |
| 5 | daysoftheyear.com/days/hug-day/ | yes |
| 6 | calendarena.com/india/hug-day/ | thin date table |
| 7 | cute-calendar.com/event/national-hug-day/47021.html | no — NHD |
| 8 | awarenessdays.com/.../national-hug-day/ | no — NHD |
| 9 | holidaycalendar.io/holiday/hug-day | yes |
| 10 | nationaldates.com/1695-hug-day.html | yes |

Weak: 6 of 10 (5 off-intent NHD pages + calendarena's bare table).

### Top 5 on-intent pages read in full (fetched 11 Dec 2026)
| Page | Words | Answer position | Structure / formats | Why it ranks | What it misses |
|---|---|---|---|---|---|
| nationaltoday.com/hug-day | ~2,200 | H1 "Hug Day — February 12, 2027" | brand deals, platform guide, "Hug Day Hero", history, timeline, FAQ | domain authority, exact date in H1 | prints the "four hugs a day for survival" line as Virginia Satir's (unsourced, widely misattributed); says "hug" was first recorded in Old Norse ~450 years ago (Wiktionary: English *hugge* 1560, probably a conflation of *huck* + Old Norse *hugga*); US brand focus, no India context, no consent note |
| daysoftheyear.com/days/hug-day | ~2,400 | date in calendar widget at top | celebrate ideas (H3s), timeline, history, facts, FAQ | authority, fresh 2027 date, consent paragraph | health claims (oxytocin, immunity, blood pressure) unsourced inline; nothing on the weekday or working-day reality |
| calendarena.com/india/hug-day | ~620 | table at top | 2026–2031 date table | exact-match title "Hug Day 2027 and 2028" | no content beyond the table; mixes 2026 rows |
| holidaycalendar.io/holiday/hug-day | ~2,500 | "Next celebrated Friday, February 12, 2027" at top | origin card ("Founding entity: Not documented"), history chapters, timeline, "ask first" | best on-intent page: states no documented origin, includes consent | ties the day's rise to 1991 liberalisation and satellite TV without a citation; cortisol/oxytocin figures without links; no plan for a Friday |
| nationaldates.com/1695-hug-day.html | ~980 | H1 with 2027 date | history, celebrate H3s incl. "Ask Before Reaching Out", FAQ, date table | clean date + consent | generic primate/Harlow history; no India detail; no weekday-specific advice |

Table stakes: exact date + weekday, position in Valentine Week, "no clear origin", some benefits of hugging, celebration ideas, FAQ.
Gaps closed here: (1) Hug Day 2027 as a working Friday with an hour-by-hour evening plan; (2) consent including workplace; (3) touch research with sample sizes and limits instead of unsourced hormone claims; (4) India vs abroad (incl. Hindi झप्पी, clock ahead of Gulf/UK/US); (5) explicit National Hugging Day disambiguation; (6) no misattributed Satir line.

Fan-out sub-queries → H2s: where does Hug Day 2027 fall / who started it; what do people do (India, abroad); how to plan it on a Friday; does hugging help a relationship; how to ask for a hug; which page to send; limits.

## Phase 2 — angle
Wins by being the only top result that treats Hug Day 2027 as a working Friday, with a dated evening plan and consent note, grounded in SubhSandesh's phone-open and password figures, and honest that the day has no documented founder.

## Phase 3 — sources (all fetched 11 Dec 2026)
1. Zhaoyang & Martire 2019, Innovation in Aging (OUP), PMC6845267 — conference abstract (only abstract exists): 953 couples, mean age 71, NSHAP; affectionate-touch frequency predicted own relationship satisfaction, life satisfaction, mental health 5 years later; not physical health; no partner effect. Phenomenon: affectionate touch and relationship satisfaction.
2. Schneider et al. 2023, eLife, PMC10229112 (CC BY, full text read) — survey of 1,050; positive touch attitude + loneliness → more mental-health problems. Sibling hug-day-quotes-husband used this paper's within-person oxytocin/anxiety finding; this post uses a different finding. URL now at 2 posts (cap).
3. Wiktionary झप्पी — Hindi noun "hug" (cap-exempt reference).
Date checks (not cited): 12 Feb 2027 = Friday (computed; USNO rstt API day_of_week "Friday"); 63 days from 11 Dec 2026; National Hugging Day 21 Jan 2027 = Thursday.
Rejected: Packheiser 2024 (used by valentine-b1 and reserved for hug-day-meaning); Kocur PLOS ONE (PLOS ONE at cap, heavy prior use); Nawijn vacation-anticipation (heavily reused); SAGE/Elsevier hug studies (banned).

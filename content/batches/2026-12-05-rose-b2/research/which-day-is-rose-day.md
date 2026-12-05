# Research brief: which day is rose day

- Row: PLAN.json 82 · slug `which-day-is-rose-day` · language en · measured 2026-12-05
- Keyword and anchor: "which day is rose day"
- Phenomenon searched: commercialisation and spread of Valentine's Day in India

## Phase 0: first-party data
facts.md has no Rose Day or Valentine data. Used (verbatim in factsUsed):
- 48.3% of shared pages opened on a phone (measured 2026-09-24).
- Raksha Bandhan 2026 lead time, n = 89: 49.4% built on the day, 27.0% the day before, 6.7% four or more days ahead (labelled as the nearest occasion analogue).
- Of 79 Raksha Bandhan pages finished in time, 86.1% were built within 24 hours.
Two of these sit in the first 150 words. Weekday data is calendar arithmetic, so the table has no first-party column (recorded as a failure).

## Phase 1: SERP (1 WebSearch, US, 17 results + AI answer)
The AI answer: 7 February, first day of Valentine's Week; it also flags Red Rose Day (12 June) and World Rose Day (22 Sept).

| Rank | Page | Length / format | Answer position | Why it ranks | What it misses |
|---|---|---|---|---|---|
| 1 | holidayscalendar.com/event/rose-day | ~185 words, answer box + short H2s, no sources | Top: date + 2025/26/27 weekdays | Exact-intent answer box, aggregator authority | No week order, no years past 2027, admits it does not know the origin, colour/number meanings unsourced |
| 2 | news.yahoo.com "Today is: Rose Day" | ~150 words, syndicated from Checkiday | Para 1, no date | Yahoo authority, exact title | No year, no weekday, no origin; yellow = friendship stated as fact |
| 3 | timeanddate.com Red Rose Day | ~440 words, H2s + 2026–2035 table | n/a, wrong holiday (12 June) | Domain authority, year table matches "which day" | Not Valentine Week at all |
| 4 | checkiday.com Rose Day | ~490 words, fact box + prose | Top: "annually on February 7th", 2024–2028 | Structured date list, Yahoo's source | No weekdays, no reason for the 7th, florist/shayari sources, no India history |
| 5 | kidadl.com/special-days/rose-day | JS-rendered listicle (indexed sections only) | Short "What is Rose Day" | Domain authority, exact title | No year/weekday; Cleopatra/Victorian anecdotes as "history"; no sources |
| 6 (also read) | trvst.world Rose Day | ~1,300 words, key-info box, H2s, FAQ | Para 1 | Depth, 2027–2030 weekdays | Only to 2030; SAF 30% stat about Valentine's Day not Rose Day; no India research |
| 7 (also read) | thereisadayforthat.com | ~320 words, date list 2023–2027, week list | Top | Structured dates + week order | Nothing past 2027; no origin |

Ranks 8–10: alwaystheholidays (aggregator), floweraura (competitor florist post), vedantu (World Rose Day). Weak in top 10: 9 of 10.

## Phase 2: gaps
- Table stakes: 7 Feb up front; first day of Valentine Week; the following days; a year list.
- Gaps closed: weekdays 2027–2036 with leap-year jumps; full 2027 week with weekdays; why the 7th (count back from 14 Feb) with Chaucer quoted; "no documented origin" said plainly; India spread from a full-text study; holiday status for Sunday 2027; Rose Day vs Red Rose Day vs World Rose Day; next Sunday Rose Day = 2038.
- Deliberately excluded: colour meanings (8 colour rows in this batch), time-zone table (3 exist in batch 1).
- Angle: wins by being the only post that gives the weekday for every year to 2036, explains the 7th from a quoted primary text, and dates the spread in India from research, using Raksha Bandhan lead-time data as a planning deadline.

## Phase 3: sources (all fetched and read)
1. Siddiqui 2016, IJSSM 3(3):171–187, NepJOL, open access, full text read. Early-1990s liberalisation → Valentine's Day popular with young couples; TV/radio and card sales; 2009 attacks; 160 articles, 9 newspapers, Jan–Feb 2010; English 32% relationship / 25% entertainment / 22% business / 0% critical; Hindi 46% relationship / 3% critical; Urdu 33% critical. Note: the figure counts in the paper (76 + 61 + 22) sum to 159 against its stated 160; the post uses the paper's 160.
2. Donner & Santos 2016, Modern Asian Studies 50(4), Cambridge, open access, full text read. 1980s–90s reforms → consumer-oriented culture, growing middle class.
3. Chaucer, Parlement of Foules ll. 309–310, Skeat 2nd ed. 1899 (Gutenberg #43089, public domain); Skeat's notes gloss Seynt Valentyne as 14 February.
4. APEDA floriculture page (generic context statistic): liberalisation → export floriculture; 1,039.29k t cut flowers 2024–25; exports ₹818.05 crore 2025–26.

Searched but not used: Crossref and OpenAlex "Valentine's Day India", "Valentine week india", "valentine's day hindu right", "valentine's day south asia". Brosius 2011 (Springer, closed). Lukose 2005 (repository copy did not download). TIJER 2025 and IISTE 2016 skipped as predatory or low quality. Europe PMC "cut rose India Valentine export" returned nothing relevant.

Weekdays were computed with JavaScript Date (UTC) on 2026-12-05: 2027 Sun, 2028 Mon, 2029 Wed, 2030 Thu, 2031 Fri, 2032 Sat, 2033 Mon, 2034 Tue, 2035 Wed, 2036 Thu, 2037 Sat, 2038 Sun.

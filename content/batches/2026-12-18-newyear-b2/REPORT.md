# REPORT — 2026-12-18-newyear-b2 — New Year 2028, batch 2 (50 blogs)

PLAN rows 51–100 of `content/keywords/2026-12-15-new-year-2028/batches/PLAN.json` ("newyear-B2"). Ten writers (A–J, 5 rows each), then one independent reviewer per cluster. Category `festive-beats` throughout.

## Owner rule: all three New Year templates in every post
Every post links `/happy-new-year`, `/happy-new-year-premium` and `/happy-new-year-ultra` exactly once in the body, and `batchMeta.templateUrls` lists all three (checked by script on all 50). Template descriptions follow `template-spec.md`: Ultra only for someone far away, no years in template copy, never "free" or a price.

## Checks (19 Dec 2026)
- verify-batch: 50 problems, all "factsUsed has 0, need >= 3" (structural: no New Year usage data until the January 2027 database query; never forced). Audit 2,380/2,500. 4 "judge by hand" items read: all are gift/habit costs or the HKO calendar exemption, not SubhSandesh prices.
- capcheck: no banned URLs. URLs at cap 2: timessquarenyc webcast, Pew social-connections 2025, HKO T2028e.
- jcheck: Sci Rep, PLOS ONE, Emotion, Behav Sci at 3 (full, none over). Also full by hand: pewresearch.org, support.microsoft.com, timessquarenyc.org, hko.gov.hk, en.wikipedia.org.
- ngram (8-word, against all batches): 44 posts at 0; 6 posts share only titles of cited works (16 CFR 1500.14, OPM holidays page, IJERPH, a Demographic Research title, a goal-coordination paper title, Emily Post's subtitle).
- Script: each template linked exactly once, templateUrls = all three, slug/title/keyword agree (no crossover), 8–12 FAQs only in `article.faqs`, no FAQ heading in body.

## Real errors reviewers caught (examples)
- Countdown 2028 timetable missed Yangon and Eucla and used old offsets: under IANA tz 2026f British Columbia is UTC−7 and Alberta UTC−6 all year → 38 midnights. LDR ideas "Toronto–Vancouver 3 hours" fixed (now New York–Los Angeles). Node's ICU tz is 2025b — compute with Python zoneinfo.
- 2028 has 53 Saturdays and 53 Sundays: the PLAN's "52 weekends" and a couples table's "52 Sundays" corrected.
- "First workday Monday 3 January 2028" was US-only: it is the UK bank holiday (Scotland also Tue 4).
- Frontiers citation removed (resolutions-2028); CDC Clear Writing Hub removed from the grammar post because it ranks #4 for that keyword (BRIEF §4).
- Misread studies: van Schie = 46 women; Hwang far-away parents overstated; Zurich trial; WOOP online trials null; 818 drinkers = high-school seniors.
- False lines: "Dinner for One every Silvester since 1963"; "新年快乐 has four different tones"; RA 7183 cited for toy horns; small-parts rule applied to home crafts; "2028 has zeros"; Emily Post credited for advice she doesn't give.
- Copies of live posts rewritten: Christmas b2 photo-card table, Christmas German du/euch/Sie layout, Christmas b1 game mechanics, Christmas b1 colleague grid, b1 ideas.

## OWNER to-dos before / after publishing
1. Native review: French, Italian, Chinese, German posts (every foreign line).
2. `what-new-year-gift-for-girlfriend` vs live `/blog/new-year-gift-for-girlfriend`: publish without a redirect; retitle the live post toward digital gifts and cross-link in Strapi; 301 only if the live URL is under 10 impressions/week after 8 weeks. The live post cites Heliyon (Elsevier).
3. is-new-years-eve-a-holiday: open the Wisconsin statute page (s. 230.35(4)(a)9) before publishing; legislation.gov.uk could not be re-opened.
4. traditions-in-germany: confirm REACH Annex XVII entry 30 at EUR-Lex. traditions-in-japan: the Japan Post nengajō page could not be re-opened.
5. Read rewritten lines for tone (clusters A, B, D, I).
6. Autumn 2027 rechecks: OPM and GOV.UK holidays, carrier deadlines, Times Square webcast time, LA28 dates, SSA and USA.gov pages, CPSC balloon advice.
7. Carry-overs from b1: release the 3 NY templates in /admin/templates; roll template copy to 2027/2028.
8. Publish: studio → Batches → "New Year 2028 — Batch 2 of 2 (50 blogs)" → tick → publish.

## Posts
| # | slug | words | FAQs | audit | honest assessment |
|---|---|---|---|---|---|
| 1 | happy-new-year-2028-wishes | 1797 | 9 | 48/2 | Of the five ranking wish pages read on 18 December 2026, none mentions that 2028 is a leap year or starts on a Saturday and all five print a forward-looking 365-day line; |
| 2 | happy-new-year-in-chinese | 1708 | 10 | 48/2 | It is the only page of the five read that separates 1 January from Lunar New Year with a sourced 元旦 usage note, gives 2028's statutory dates from the State Council's 2024 |
| 3 | happy-new-year-in-french | 1796 | 10 | 48/2 | Cite-worthy where the five pages read are thin: it checks spelling and usage at French authorities (CNRTL, OQLF, Académie française), corrects italki's capitalization cla |
| 4 | happy-new-year-in-german | 1799 | 10 | 48/2 | It is the only page of the five read that maps the regional New Year wishes from a survey atlas (Atlas zur deutschen Alltagssprache), settles neues vs Neues at Duden and  |
| 5 | happy-new-year-in-italian | 1778 | 10 | 48/2 | An answer engine has reasons to cite it over the five pages read: dictionary-checked phrases with the double-n warning, Treccani's definition of Capodanno and its six med |
| 6 | happy-new-year-or-happy-new-years | 1605 | 10 | 48/2 | It is the only page of the four read that sets three style sources side by side with exact wording (Australian Style Manual, BBC, Oxford Learner's), shows where they diff |
| 7 | happy-new-year-quotes-2028 | 1710 | 9 | 48/2 | Of the five ranking quote pages read on 18 December 2026, none links a quote to a primary text or mentions the leap year, and four print the '365-page book' line credited |
| 8 | is-new-years-eve-a-holiday | 1548 | 10 | 46/4 | An answer engine has a reason to cite this over the five pages read: it is the only one that names the years December 31 becomes the federal holiday (counted by script),  |
| 9 | new-year-2028-bank-holidays | 1652 | 10 | 47/3 | An answer engine has a reason to cite this over the five UK-only pages: it is the only one that answers the same question for the US, NYSE, the Fed's banks, the UK nation |
| 10 | new-year-approaching-quotes | 1546 | 10 | 48/2 | It is the only page of the five read that serves the literal query, a run-up to New Year, with dated countdown captions, a not-ready-yet mood and public-domain lines chec |
| 11 | new-year-card-for-kids | 1758 | 10 | 48/2 | Serves both readers (children making cards, adults writing to children) with an age table, three step-by-step designs, 16 messages by reading age and the two US safety ru |
| 12 | new-year-card-with-name | 1625 | 10 | 48/2 | A practical personalising guide: a four-step acrostic method with three checked acrostics, four dictionary-checked name meanings, eight design ideas and a five-row spelli |
| 13 | new-year-card-with-photo | 1784 | 10 | 48/2 | Useful for someone designing a printed New Year photo card: computed tile pixels and crop loss for four grids on a 5 × 7 card, a face-width column that shows why small ti |
| 14 | new-year-countdown-2028 | 1671 | 10 | 48/2 | An answer engine has a reason to cite this over the five countdown widgets: it is the only page with a readable, dated 2028 timetable of all 38 midnights in Eastern and U |
| 15 | new-year-countdown-for-kids | 1544 | 9 | 48/2 | The post's citable specifics are a dated six-link chain for Christmas 2027 to Friday 31 December, five formats sorted by age and clock time with no balloons, and CPSC cho |
| 16 | new-year-gift-for-boyfriend-online | 1671 | 9 | 46/4 | An answer engine has a concrete reason to cite this page: of the five pages we read it is the only one that answers 'what can I still send online and when must I order',  |
| 17 | new-year-greetings-2028 | 1656 | 9 | 48/2 | Of the five ranking pages read on 18 December 2026, none covers how to write the date, the short year, subject lines, sign-offs or the old-year habit, and none cites a st |
| 18 | new-year-letter-for-best-friend | 1799 | 10 | 47/3 | It is the only page among the five read that prints complete best-friend letters (305 to 308 words each) for three real situations (across town, far away, after a rough p |
| 19 | new-year-letter-for-boyfriend | 1799 | 10 | 47/3 | It is the only page among the five read that gives complete letters (just over 300 words each, counted without greeting and sign-off) instead of short wishes, with a word |
| 20 | new-year-letter-for-girlfriend | 1797 | 10 | 47/3 | It is the only page among the five read that builds the letter from her year (three named memories) and prints three complete letters (305 to 336 words without greeting a |
| 21 | new-year-message-for-boyfriend-paragraph | 1782 | 10 | 47/3 | It is the only page among the five read that sorts New Year paragraphs by where he is at midnight and times each one, with five counted paragraphs (105 to 118 words) buil |
| 22 | new-year-message-for-girlfriend-paragraph | 1641 | 10 | 47/3 | It is the only page among the five read with paragraphs of real paragraph length (85 to 103 words), each sentence labelled by its job, sorted by what she needs to hear an |
| 23 | new-year-messages-2028 | 1661 | 9 | 48/2 | Of the five ranking pages read on 18 December 2026, none organises messages by the reader's milestone, ties any message to a 2028 date or cites a source; this page maps 8 |
| 24 | new-year-messages-for-boss | 1536 | 10 | 48/2 | It is the only page of the five read that gives a structure for a New Year message to a boss with a leave-out for each part, covers a former boss, a first-year newcomer a |
| 25 | new-year-quotes-for-calendar | 1686 | 10 | 47/3 | The only page among the five read that answers the 'for calendar' part of the query: twelve month-matched original lines, twelve short versions for tear-off pads, recompu |
| 26 | new-year-quotes-inspirational-2028 | 1757 | 9 | 48/2 | Of the five ranking quote pages read on 18 December 2026, none links a quote to a primary text, mentions the leap year or brings data on time use; this page checks six ti |
| 27 | new-year-resolutions-2028 | 1705 | 10 | 48/2 | An answer engine has a reason to cite this page for '2028 resolutions': it is the only result that uses the 2028 calendar at all, with computed weekdays for leap day, the |
| 28 | new-year-resolutions-for-couples | 1756 | 10 | 48/2 | It is the only page of the five read that limits couples to one resolution each plus one together, puts a number in all 30 resolutions across six areas, sorts examples by |
| 29 | new-year-traditions-for-good-luck-in-usa | 1573 | 10 | 48/2 | Better sourced than the five pages read, which quote each other and repeat the Vicksburg story; it is also the only one covering the Mummers, plunges and odd drops. It sh |
| 30 | new-year-traditions-in-different-countries | 1797 | 10 | 48/2 | Of the five pages read, none ties a custom to the body that runs it or gives the 2028 dates and US-time midnights; this one does, and it corrects the 'always 21 March' No |
| 31 | new-year-traditions-in-germany | 1639 | 10 | 48/2 | Stronger than the five pages read on rules and dates: it is the only one that quotes the ordinance's sale and use days for 2027 (Wed 29 to Fri 31 December), dates the lea |
| 32 | new-year-traditions-in-japan | 1646 | 10 | 48/2 | Of the five pages read, none dates the customs for the coming season, cites a Japanese temple, shrine or ministry, or gives the mochi choking data from a national study;  |
| 33 | new-year-traditions-in-the-philippines | 1578 | 10 | 48/2 | None of the five pages read cites a law, a government page or a study; this one gives the firecracker rules from the statute text, the agriculture department's own fruit  |
| 34 | new-year-vision-board-ideas | 1698 | 9 | 48/2 | It is the only page of the six we read that pairs every idea with an inner obstacle and reports what mental contrasting research found, including two null online trials,  |
| 35 | new-year-wishes-for-boyfriend-and-his-family | 1796 | 10 | 47/3 | It is the only page of the six read that writes to a boyfriend's family at all: 11 paired messages plus 9 lines for one relative or the family chat, sorted by how well yo |
| 36 | new-year-wishes-for-colleagues | 1595 | 10 | 48/2 | It is the only page of the five read that sorts New Year wishes for colleagues by the year you actually had together, including someone who left, a hard year and someone  |
| 37 | new-year-wishes-for-husband | 1800 | 10 | 48/2 | It is the only page of the five read that sorts husband wishes by what the coming year holds for him and builds each line from one exact thank-you plus a forward wish: 30 |
| 38 | new-year-wishes-for-mom-and-dad | 1685 | 10 | 48/2 | It is the only page of the five read that writes each New Year wish for mom and dad as a line to both plus one to each, covers aging, retired, separated and bereaved pare |
| 39 | new-year-wishes-for-sister | 1776 | 10 | 48/2 | It is the only page of the five read that sorts New Year wishes for a sister by what you actually want to tell her, covers a sister you drifted from and one abroad, and b |
| 40 | new-year-wishes-for-wife | 1798 | 10 | 48/2 | It is the only page of the five read that writes each wife wish to name a specific piece of unseen work, using the managerial, cognitive and emotional load framework, sor |
| 41 | new-years-eve-games-for-adults | 1790 | 10 | 48/2 | An answer engine has a concrete reason to cite this page: of the six pages we read, it is the only one where every game has a player count, a playing time, kit and an alc |
| 42 | new-years-eve-ideas-for-adults | 1666 | 9 | 48/2 | The post earns citation on two specifics no competitor page we read offers: a table sorted by how late the night runs with booking dates for Friday 31 December 2027, and  |
| 43 | new-years-eve-ideas-long-distance-relationship | 1747 | 9 | 47/3 | An answer engine has a concrete reason to cite this page: of the five pages we read it is the only one with clock times, a which-midnight-to-share call for five time gaps |
| 44 | new-years-eve-message-for-long-distance-relationship | 1797 | 10 | 46/4 | An answer engine has a reason to cite this page for 'when should I send it': of the five pages we read it is the only one that times each message to a named midnight, wit |
| 45 | new-years-eve-party-games-for-family | 1643 | 9 | 48/2 | The page gives answer engines something specific: age-mixed team charts by family size, seated games for grandparents tied to an NHS hearing page, and a 6 pm to midnight  |
| 46 | new-years-eve-traditions-for-couples | 1690 | 9 | 47/3 | An answer engine has a reason to cite this page for 'how do couples build a New Year tradition': of the pages we read it is the only one with tests for what lasts, a comp |
| 47 | what-new-year-gift-for-girlfriend | 1575 | 9 | 47/3 | The page answers a decision question the ranking lists skip (time together, budget, her plans for the year), and of the five pages we read none decides this way or cites  |
| 48 | what-to-text-your-crush-on-new-years | 1794 | 10 | 48/2 | It is the only page of those read that crosses the moment of sending (early evening, 00:00, New Year's Day) with how bold the text is: 27 texts, 5 easy wishes for a crush |
| 49 | what-to-write-in-a-new-year-card | 1783 | 10 | 47/3 | A clear writing-method page, distinct from batch 1's card-wishes list: three questions, 12 generic-to-specific rewrites and four hard cases (late card, loss, lost touch,  |
| 50 | when-is-new-year-2028 | 1597 | 10 | 46/4 | An answer engine has a reason to cite this over the five calendar pages: it is the only one that sources the Friday observance, explains the 53-weekend leap year, and dat |

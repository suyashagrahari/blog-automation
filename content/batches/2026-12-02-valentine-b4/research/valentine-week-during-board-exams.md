# Research brief — valentine-week-during-board-exams

- **Keyword (targeted):** valentine week schedule during board exams 2027
- **Anchor keyword:** valentine week schedule
- **Row:** PLAN.json #171 · batch 2026-12-02-valentine-b4 · language en · category modern-romance
- **Searched:** 2 Dec 2026, 1 WebSearch (US). Top 5 distinct pages fetched with ctx_fetch_and_index (newsbytes x2 returned 403 and were read via r.jina.ai).

## Phase 0 — first-party data

facts.md has no Valentine's, student or exam-season data. Three platform lines bear on the reader's question (how long a small digital gesture takes, where it is read, and when people actually build):

1. Median first-save-to-last-edit gap 2.5 h (apology dashboard, n=1,396, 2026-09-24): in the first 150 words.
2. 48.3% of shared pages opened on a phone (2026-09-24): in the first 150 words.
3. Raksha Bandhan 2026 lead time, 49.4% built on the day (n=89, 2026-09-09): labelled in the body as the nearest occasion analogue.

The gate passes on count, but none of the three is about students. The table has no first-party column, and the audit records that as a failure.

## Phase 1 — SERP (top 10 as returned)

1. ftp.vedantu.com/blog/valentine-week (a mirror of #2)
2. vedantu.com/blog/valentine-week
3. newsbytesapp.com: UP Board 2027 exams 5-24 Feb
4. checkiday.com: Valentine's Week
5. bloomingtonsouthoptimist.org/?p=19788
6. newsbytesapp.com: CBSE 2027 schedule from 16 Feb
7. theprint.in: CBSE exams begin 16 Feb 2027
8. cdnbbsr.s3waas.gov.in PDF (unrelated upload)
9. educationworld.in/?p=163620
10. onmanorama.com: CBSE exams from 16 Feb 2027

| # | Page | Covers | Why it ranks | Where it lags |
|---|---|---|---|---|
| 2 | Vedantu, Valentine Week | 2026 list, day meanings, quotes, FAQ, a "popular among students" bullet list | Edtech authority, student audience, long FAQ. The answer (7-14 Feb) is in the first paragraph | Dated 12 Feb 2026 and titled 2026. No exam dates, no schedule, no sources |
| 3 | newsbytes, UP Board | One-line UP 2027 window, 5-24 Feb | Fresh (12 Oct 2026) with exact 2027 / board-exam tokens | No paper-by-day list, no Valentine angle, no link to the notice |
| 4 | Checkiday | Valentine's Week 7-14 Feb, years 2024-2028 | Clean date entity with 2027 dates | No exams and no India context. Its only source is a 2018 NDTV list |
| 5 | Bloomington South Optimist | US student opinion (Feb 2025) on finals falling on Valentine's | Token match on exams + Valentine | Wrong country and year, no data |
| 6 | newsbytes, CBSE | CBSE starts 16 Feb, Class 10 ends 9 Mar, Class 12 ends 9 Apr, 4.6M students | Fresh (6 Nov 2026), exact tokens | No subject dates, no practicals window, no Valentine overlap, no guidance |

**Weak count:** 10 of 10. Every result answers only half the query: either the Valentine calendar or the exam dates.

## Phase 2 — gap

- **Table stakes:** Valentine Week dates (7-14 Feb) and the CBSE start date (16 Feb).
- **Gap:** nobody lays the paper-by-paper 2027 date sheets against the Valentine days. Nobody mentions that CBSE practicals run to 13 Feb, inside the week. Nobody notices that UP Board puts papers on 8, 9, 10, 12 and 13 Feb. Nobody offers a time-capped plan or a parent guide, and none cites research.
- **Stale data:** Vedantu is still on 2026.
- **Fan-out sub-queries, used as H2s and FAQs:** which boards overlap; what 16 Feb means for CBSE; whether UP Board's Valentine Week is exam week; a day-by-day schedule; what research says about teen relationships and exam stress; what parents should do; whether a digital page fits; ICSE dates; practicals; what to do after a breakup in exam season.
- **Angle:** wins by being the only post that lays the verified 2027 CBSE and UP Board date sheets against Valentine Week and turns the overlap into a capped schedule plus a parent guide.

## Phase 3 — sources (all fetched)

| Source | What it says (as used) | Published |
|---|---|---|
| CBSE date sheet circular (scanned PDF, read as page images) | Exams from Tue 16 Feb 2027, 10:30 am. Class X: Painting 16 Feb, Maths Std/Basic 17 Feb, Science 22 Feb. Class XII: Physics 16 Feb, Engg Graphics 17 Feb. 26.5 lakh X and 19.8 lakh XII registered. Released 101 days ahead | 2026-11-06 |
| UP Board timetable notice (scanned PDF, read as page images) | HS + Inter exams 05.02.2027 to 24.02.2027. Shifts 8:30-11:45 and 2:00-5:15. Papers on 8, 9, 10, 12, 13 and 15 Feb, none on Thu 11 Feb. HS: Social Science 8, English 10, Maths 13, Sanskrit 15. Inter: English 8 (pm), Civics 9 (pm), History 10 (pm), Biology/Maths 12 (pm), Economics 13 (pm), Chemistry 15 (pm) | 2026-10-12 |
| Akashvani News (newsonair.gov.in) | Class 10 ends 9 Mar, Class 12 ends 9 Apr. Practicals and internal assessment 1 Jan to 13 Feb 2027 (winter-bound schools 9 Nov to 19 Dec 2026) | 2026-11-07 |
| Chaudhary et al., BMC Psychology (PMC13679210, full text) | 27.8% of 1,481 Delhi-NCR young adults reported a breakup before 18. Depression aOR 1.83, anxiety aOR 1.65. Higher prevalence among below-average academic performers. Cross-sectional and retrospective | 2026-07-22 |
| Ramamoorthy et al., J Family Med Prim Care (PMC6820412, full text) | n=132 Chennai adolescents, 38.6% in a board-exam year. 84.8% reported academic overload, 23.5% sleep disturbance. Stress-sleep link not significant | 2019-09 |

- **Subject test:** passed by all five. The two board documents are about the 2027 exams, and the two papers are about adolescent relationships and academic stress.
- **Generic statistics:** none used.
- **Wikipedia:** none in the body. sameAs links are verified through the Wikipedia API: Valentine's Day Q37587, CBSE Q3347350, UP Board Q19891401, CISCE Q5176336, Adolescence Q131774.
- **Caps:** capcheck shows no cap hit. jcheck shows BMC Psychol and J Family Med Prim Care at 0 posts before this one. None of these URLs appears in Valentine batches 1-3.
- **Search terms tried with findpapers / Europe PMC:** "adolescent romantic relationships and academic stress", "board examination stress adolescents India", "adolescent dating academic performance school", plus Europe PMC REST queries on "academic stress" / "examination stress" / "board exam*" India.

## Not verified

- **ICSE/ISC 2027:** cisce.org returned 403 directly and empty pages through r.jina.ai, and the Wayback Machine returned 429. Bing and DuckDuckGo fallbacks returned nothing usable. No CISCE date is printed.
- **Other state boards:** not covered.
- **Brief vs sources:** the brief allowed for unpublished date sheets. Both CBSE (6 Nov 2026) and UP (12 Oct 2026) had published theirs.

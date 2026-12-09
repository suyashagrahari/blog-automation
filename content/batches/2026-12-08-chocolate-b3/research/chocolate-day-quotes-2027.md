# Research brief: chocolate-day-quotes-2027 (PLAN row 147)

Keyword / anchor: `chocolate day quotes 2027`. Angle (PLAN): quotes written for 2027 specifically, plus a measured count of top-10 quote pages that still carry old years. Phenomenon: freshness signals and dated content.

## Phase 0: first-party data
facts.md (2026-09-24 block) has no Chocolate Day data. Used: 48.3% phone views; Raksha Bandhan 2026 lead time (49.4% built on the day; n = 89); 79 in-time rakhi pages (55.7% on the day, 86.1% within 24 h). Both Raksha Bandhan disclosures (different festival; n = 89 small) are in body prose. No Chocolate Day usage is stated.

## Phase 1: SERP (9 Dec 2026)
- 1 WebSearch (US-only tool): off-intent, mostly US National / World Chocolate Day quote pages (ibtimes, quotefancy, bustle, yourtango, adobe) plus two 2026 February pages.
- 1 Firecrawl search, location India, limit 10 (2 credits), per WRITER.md. All 10 fetched by `chocolate-day-quotes-2027-serp.mjs` (HTTP 200); HTML read for title year, URL year, JSON-LD datePublished/dateModified, og:updated_time, dateline text, "9 February"/"Tuesday" mentions, and wish lines containing a year.

| Rank | Page | Length / format | Answer position | Freshness signals | Why it ranks | What it misses |
|---|---|---|---|---|---|---|
| 1 | oyegifts blog | ~7,000 words incl. nav; history + recipient-grouped wishes, emoji | History first; no date answer | No year in title; H2s say 2026; 11 wish lines end "Happy Chocolate Day 2026"; datePublished 2026-05-10 but dateModified 2026-01-27; 26 × "2027" all in site festival calendar | Length, recipient breadth, store authority | Stale year baked into lines; contradictory schema; Schulz-credited line; no sources |
| 2 | Pinterest board | Image board, 56 words | n/a | og:updated_time 2020-01-29 | Pinterest authority | 2020-era; no text |
| 3 | cutiepage.in | ~2,200 words, H2 Q&A, 29 wishes EN/Hinglish/Hindi, FAQ | First line: "Tuesday, 9 February 2027" | Published 2026-11-12, modified 2026-12-08 | Freshness, answer-first, 2027 title | Wishes generic (no 2027 detail in lines); no sources |
| 4 | fnp.sg | ~970 words incl. shop nav; 45 greetings | n/a | Title "Wishes 2026"; no schema dates | FNP domain authority | 2026, thin, sales-led |
| 5 | Times of India | Photo-story | n/a | Headline "2026"; URL has 2022; "This story is from February 09, 2022"; dateModified 2026-02-07 | News authority + headline refresh | Headline-only year swap; Schulz-credited line; no 2027 lines |
| 6 | aadoo.in | Image gallery, ~1,170 words | Intro names 9 February | Published 2026-12-02; 2027 title | Fresh 2027 title | Images, few text lines |
| 7 | wineandchampagnegifts | ~2,900 words, wish lists, "famous personalities" section | n/a | Title "Wishes 2026"; no schema dates | Exact-match title | 2026; misattributions |
| 8 | Pinterest pin | Pin | n/a | 2024-02-08 | Pinterest | 2024 |
| 9 | happyvalentinesday2027.com | ~3,400 words, 40+ sayings by mood/recipient | No date given | Published 2026-12-06; 2027 in title only | Exact-match domain/title | No 9 Feb or Tuesday; lines generic |
| 10 | Pinterest board | Board | n/a | og:updated_time 2025-08-24 | Pinterest | 2025 |

Counts: newest year 2027 = 3/10; names Tuesday 9 Feb 2027 = 2/10; old year (2020–2026) newest = 7/10; wish lines mentioning 2027 or Tuesday on the three 2027 pages (heuristic li/p/blockquote scan) = 0. Weak count (no 2027, or 2027 without the weekday) = 8/10.

## Phase 2: gaps
Table stakes: long copyable lists by tone/recipient; date and Valentine Week placement; year in title; status-length lines.
Gaps closed: lines that use 2027 details (Tuesday, Sunday-to-Sunday week, day 40, 2021-identical calendar); a measured old-year count with per-page freshness signals; headline-only year swaps called out; 3-edit method to make a reused quote fit 2027; a verified public-domain year-turning stanza; weekday timing advice.

Angle sentence: wins by being the only post whose lines are about 2027 itself and that measured 7 of 10 ranking quote pages still showing old years, grounded in the 48.3% phone figure.

Method distinct from sibling happy-chocolate-day-images-2027 (image upload years) and unique-quotes (cliché frequency). URL overlap with images-2027 serp: 3 (aadoo, two Pinterest), under the 4 threshold.

## Phase 3: sources (all fetched 9 Dec 2026)
1. Google Search Central, "Creating helpful, reliable, people-first content" (updated 2026-10-05): warning sign "Are you changing the date of pages to make them seem fresh when the content has not substantially changed?" Verified in page HTML.
2. Dhingra et al., "Time-Aware Language Models as Temporal Knowledge Bases", TACL 10:257–273 (MIT Press, 2022), aclanthology.org/2022.tacl-1.15 — peer-reviewed, open access; ABSTRACT ONLY read (PDF did not parse). Facts expire; LMs trained on snapshots; jointly modelling text with timestamp helps. Application to quote lists labelled as inference. aclanthology now at 3 posts (cap reached, not exceeded).
3. Tennyson, In Memoriam (Moxon, 1850), Project Gutenberg #70950 — public-domain primary text read in full; stanza "Ring out the old, ring in the new…" is section CIV in this edition (CVI in many others). Not used elsewhere in the corpus.

Tried and dropped: Westerman, Spence & Van Der Heide 2013 (JCMC, "Recency of Updates and Credibility") — OUP returned 403 and the PDF fetch was blocked, so not cited. findpapers queries: "publication date currency credibility of online information", "outdated information recency perceived credibility web", "website last updated date trust users" — mostly health-information quality papers (JMIR pair already used by images-2027; Frontiers banned).

Computed (not sourced): 9 Feb weekdays 2018–2034 (Tuesday in 2021 and 2027; Monday 2026); day 40 of year; 62 days from 9 Dec 2026; 2027 calendar = 2021 calendar.

Brief claims checked: none found false.

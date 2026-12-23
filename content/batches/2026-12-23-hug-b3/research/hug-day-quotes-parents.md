# Research brief: hug-day-quotes-parents (row 30)

- **Keyword:** hug day quotes for parents
- **Phenomenon:** adult children living away from parents (hostel, job, abroad)
- **Writer:** F
- **Date:** 23 Dec 2026

## Phase 0
facts.md has no Hug Day data and no data on parents as recipients, so `factsUsed` is empty. This is a structural gap. `npm run facts` was not run.

## Phase 1: SERP (23 Dec 2026)
serp-ddg.mjs parsed nothing on rows 26–27, so this row used one WebSearch: "hug day quotes for parents India".

Results:
1. indiatvnews 2026
2. Wikipedia National Hugging Day
3. Wikipedia Parents' Worship Day
4. quotedtale 140 Hug Day quotes
5. goodreads "A Hug a Day for Single Parents"
6. goodreads day-6 tag
7. template.net vector
8. aakash Parents' Day web story
9. goodreads hug-quote tag

| Page | Structure | Answer position | Why it ranks | Where it lags |
|---|---|---|---|---|
| indiatvnews 2026 | ~900 words: wishes lists, with a "Family" set of 5 lines | 4th list | Google News, fresh | 1 generic parent line; oxytocin claim given without a source |
| Wikipedia National Hugging Day | encyclopedia | lead | authority | covers the US 21 January observance |
| Wikipedia Parents' Worship Day | encyclopedia | lead | "parents" + 14 Feb match | not Hug Day |
| quotedtale 2027 | ~3,000 words, 140 quotes | first section | year in title, volume | romantic; famous-quote attributions without sources |
| aakash 2022 | web story, 10 Parents' Day lines | slide 1 | domain authority | July occasion |

**Gaps:**
- None of the 9 results gives a child living away a quote for their parents.
- No time-zone help.
- No Indian research on parents left behind.
- No consent note.
- No Hindi lines with Roman spelling.

**Fan-out → H2s:** quotes by distance; Hindi lines; a public-domain homecoming hug; research on parents left behind; call-time table; ask first; couple pages.

## Phase 2: angle
The only post giving Hug Day quotes for parents written from a child living away. It is sorted by distance (hostel, another city, abroad), and adds:
- Penelope's homecoming lines (public domain)
- a 2026 NIMHANS study of parents of emigrant children
- a call-time table computed with zoneinfo

## Phase 3: sources (fetched 23 Dec 2026)

1. **Dahiya R, Kumar R, Anand N, Sharma MK (2026).** BMC Research Notes 19:449, PMC13849745 (Springer Nature; full text read).
   - Sample: 64 parents aged 45–65 whose children emigrated. Haryana 48.4%, Karnataka 25.0%, Punjab 17.2%.
   - Empty nest for more than 5 years: 54.7%. Only one child: 26.5%.
   - Loneliness → distress: β 0.616 (55% of variance).
   - Loneliness → problematic series watching: β 0.458.
   - UCLA loneliness score: mothers 38.56, fathers 21.13 (p=.001).
   - Limitations: convenience sample; contact frequency not measured.
   - Not cited anywhere else in the corpus.
2. **Homer, Odyssey, tr. Samuel Butler (1900), Book XVII, Gutenberg #1727.** Penelope "wept as she flung her arms about her son … 'Light of my eyes,' … 'so you are come home again; I made sure I was never going to see you any more. To think of your having gone off to Pylos without saying anything about it or obtaining my consent.'"
   - A grep finds no "Light of my eyes" line anywhere in the corpus.
   - The Odyssey's only other use is a Halloween costume post.
3. **McGregor (DSAL).**
   - छुट्टी, p.346: leave; holiday, vacation.
   - घर, p.286: home; household; family.
   - दूरी, p.508: distance; separation.
   - याद, p.843: memory.
   - माता-पिता has no headword, so the Hindi lines use माँ-पापा.
4. **Times (Python zoneinfo, Fri 12 Feb 2027).** Columns are 7:30 am IST / 8 pm IST:
   - Dubai: 06:00 / 18:30
   - London: 02:00 / 14:30
   - Toronto and New York: Thu 21:00 / Fri 09:30
   - Sydney: 13:00 / Sat 01:30
   - Los Angeles: Thu 18:00 / Fri 06:30 (not used)

**Rejected:**
- PMC12327691 (Nepal parents of emigrants): PLoS One is at its 3-post cap in this batch.
- PMC12652767 (Kerala "Care Beyond Co-Residence"): already in hug-b1, hug-b2 and promise-b3, likely for the same call/care point.
- PMC12455820 (adult son migration, India): in diwali-shayari posts.
- PMC13636341: J Migr Health is published by Elsevier, which is banned.
- PMC13784745: already in 2 Valentine posts.
- PMC13476080: in 5 posts, including propose-day-quotes-for-parents.
- Luke 15:20: already used for the father-runs-to-son point.
- Ramayan: at URL cap.

## Overlap check
Compared against:
- propose-day-quotes-for-parents (three searcher types; why romance misfires)
- christmas-wishes-for-mom-and-dad
- new-year-wishes-for-mom-and-dad (519 older parents texts study)
- how-to-surprise-your-parents

Differences from those posts:
- Grouping by distance
- A time-zone table instead of a format table
- Different sources

Siblings hug-day-in-hostel and hug-day-messages-long-distance-friend are not on disk yet. My hostel set is 4 lines inside a parents post.

ngram: 0.

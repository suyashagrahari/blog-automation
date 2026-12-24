# Research brief — hug-day-wishes-papa (row 29)

Keyword: happy hug day papa · phenomenon: father–child physical affection · language hi · writer F · 23 Dec 2026

## Phase 0
facts.md has no Hug Day or father-recipient data, so `factsUsed` is empty (a structural gap). I did not run `npm run facts`.

## Phase 1 — SERP (23 Dec 2026)
serp-ddg.mjs parsed nothing on rows 26–27, so I ran one WebSearch: "happy hug day papa India".

Top results:
1. indiatvnews 2026
2. india.com 2026
3. thehansindia 2025
4. Wikipedia, National Hugging Day
5. holidaycalendar.io
6. partyvillas (Father's Day)
7. foxnews, "hugging saint"
8. tribune, Cow Hug Day
9. foxnews (amp duplicate)

The top 3 are English, not Devanagari, so the body is in English. Every Hindi line is given in Devanagari, Roman script and an English gloss, per the BRIEF hi-row rule.

| Page | Structure | Answer position | Why it ranks | Lags |
|---|---|---|---|---|
| indiatvnews 2026 | ~900 words: why, then romantic/cute/family lists | 1st list | Google News, fresh | unsourced oxytocin "love hormone" claim; 1 generic father line; nothing for a non-hugging dad |
| india.com 2026 | ~800 words of wishes | after intro | domain authority | romantic only |
| thehansindia 2025 | types of hugs + wishes | after intro | news authority | no father line |
| partyvillas 2026 | ~1,500 words, Father's Day English+Hindi | 1st H2 | "Papa" + Hindi match | June occasion; villa brand |
| Wikipedia National Hugging Day | encyclopedia | lead | authority | US 21 Jan observance, not Valentine Week |

Gaps:
- 0 of 9 results give a Hug Day wish for a father.
- None covers dads who never hug, the custom of touching a father's feet, or consent.
- None gives Hindi lines in Roman script.

Fan-out → H2s: Hindi wishes, English wishes, a dictionary table, the Ramayan feet-then-embrace passage, an Indian fathers study, ask-first scenarios, couple pages.

## Phase 2 — angle
This is the only page written for a father who never hugs:
- 8 Hindi wishes with Roman spelling and meaning, plus 8 English wishes
- a feet-first-then-hug bridge, sourced to Griffith's Ramayan
- Hindi words checked against McGregor
- one Indian fatherhood study

## Phase 3 — sources (fetched 23 Dec 2026)
1. **Lobo E, Jeong J, Babu GR, Mukherjee D, van Schayck OCP, Srinivas PN (2025)**, PLOS ONE 20(10):e0334717, PMC12548844 (full text read).
   - 10 low-income fathers in Bengaluru (MAASTHI cohort), with children aged 4–6, interviewed in Hindi and Kannada.
   - Fathers named provision as their primary role and worked long informal hours.
   - Fathers who had faced adversity aimed to be more emotionally present.
   - Quotes: "I want to be his friend" (Father_2); "We would like to be friendly with them" (Father_6).
   - This paper is not cited anywhere else in the corpus.
2. **Griffith, The Rámáyan of Válmíki** (Gutenberg #24869), Book II Canto III, "Dasaratha's Precepts": Rama touches the king's feet; "He raised him by the hand in haste / And his beloved son embraced,". This is the second post in the batch to cite this URL (the brother post uses Bharat/Śatrughna, a different point), so the URL is at cap 2.
3. **McGregor (DSAL)**:
   - झिझक, p.394: hesitation; shyness, reserve; ~ निकलना, "hesitation to vanish"
   - पैर, p.646: foot
   - पापा, p.623
   - आशीर्वाद, p.97
   - शर्म, p.945
   - बेटा/बेटी, p.746
   - पिता, p.629
   - The पापा URL itself is not linked, because it was already used in rose-day-wishes-papa.

Rejected:
- Luke 15:20 (KJV), the prodigal son: already used as "father runs to estranged son" in types-of-kisses-bible, the hug-b2 Malayalam post and the kiss-b1 Malayalam post. Same point, so not reused.
- PMC9513388 (Emotional constraint, father-son relationships): Frontiers, banned.
- PMC13561413 (intimacy with fathers, Int J Behav Dev): SAGE, banned.
- PMC13199690 (Am J Mens Health): SAGE, banned.
- PMC12819588 (Front Sociol): banned.
- PMC13770452: already used in chocolate-day-wishes-papa.
- PMC9727034: already used in rose-day-wishes-papa.
- Dueren PMC13716178: at URL cap.

Journal cap: PLOS ONE is now at 3 posts in this batch (brother, mother, papa), so row 30 will not use it.

## Overlap check
Compared against rose-day-wishes-papa (dad types, moments, Dutch survey, पापा dictionary) and chocolate-day-wishes-papa (fixer/worrier types, 22-country study, delivery-format table).
- Grouping differs: feet/hesitation/far rather than dad types.
- Table differs: a dictionary table.
- Sources differ.
- ngram: 0.

# Research brief: rose-day-wishes-in-hindi-for-family

- **Keyword / anchor:** rose day wishes in hindi
- **Row:** PLAN.json row 64, language `hi`, templateUrls /happy-rose-day, /photo-puzzle, /capsule
- **Measured:** 5 December 2026. 1 WebSearch (US, standard). Top 5 read with ctx_fetch_and_index plus a raw-HTML parse.

## Phase 0: first-party data

facts.md has no Rose Day, family-recipient or Hindi data. Used (verbatim in factsUsed):
- 48.3% phone opens (in the first 150 words)
- 96.3% romantic and everyday pages / 3.7% occasion-dated, 144 of 3,894 (in the first 150 words; also the reason the Rose Day page is called a couples' page)
- 38.5% password-protect
- Raksha Bandhan 2026 lead time, labelled in the body as "Raksha Bandhan 2026 data used as the nearest occasion analogue (n = 89)"

## Phase 1: SERP

| Rank | Page | Length / format | Answer position | Why it ranks | What it misses |
|---|---|---|---|---|---|
| 1 | aajtak.in, 2025 (Hindi) | ~250 words, 8 four-line shayari in blockquotes, no headings | the list is the answer, right after a 1-paragraph intro | AajTak authority; exact Hindi intent; title says "अपनों को" | all 8 lines romantic despite the title; register goes from आपका (line 1) to तेरी (line 8); 2 near-duplicates; typo "रोड डे"; no Roman, no meanings, no relations, no sources; dated 2025 |
| 2 | thequint.com, 2020 (English) | ~300 words, 4 image quotes | after a colour paragraph | authority, age; title names friends and family | 6 years stale; the "Hindi" captions sit on English quotes; yellow = friendship stated as fact; no Hindi text |
| 3 | aajtak.in, 2024 (Hindi) | ~410 words, the same 8 shayari | same as #1 | authority; second URL | recycled verbatim between 2024 and 2025 |
| 4 | geeksforgeeks ?p=1123788 | could not be read: 307 to the homepage | — | domain authority | title says 2024; English |
| 5 | vedantu.com/blog/rose-day (2026-01-28) | ~1,850 words, H2/H3, bullets, 5 FAQs, 10 gifts | the date sits near the top | breadth, 2026 freshness, FAQ block | 3 Hindi lines, all romantic; no Roman or meaning; origin presented as history with no source ("originated in Western countries", "officially recognized"); no family relations |
| 8 (read in place of #4) | riyabhorkar.com/rose-day-wishes (2026-01-28) | ~2,100 words, H3 per relation, wish formula | lists start after colour and formula sections | relation-by-relation structure | family lines in English only; 4 Hindi lines, all romantic, in तुम; no register advice; no sources |

Not read: ftp.vedantu (#6) is a mirror; indiatvnews topic page (#7) is a hub with no Hindi lines; oneindia (#9) returns HTTP 410; amarujala (#10) is a 2026 history gallery.
**Weak in top 10:** 8 of 10 (details in batchMeta.serp.weakCountTop10).

**Language decision:** 2 of the top 3 (both AajTak) are in Hindi script; 3 of the 5 pages read are written in English. The row angle asks for Devanagari, Roman and meaning, so the body is English and every wish appears in all three forms. This is recorded in structuralLimitations.

## Phase 2: gaps → post

- **Table stakes:** a copyable list of Hindi lines; Rose Day on 7 Feb; some colour mention.
- **Gaps closed:** lines written for each family relation (Maa, Papa, Didi, Bhai, Dadi/Nani, Dost, Teacher); a register rule per relation, sourced to Wiktionary usage notes for तू and आप; Roman transliteration plus English meaning; speaker-gender verb notes; यार's second sense ("paramour, lover") for an opposite-gender friend; Rose Day 2027 falling on a Sunday, with a teacher-timing note; a dated observation that the AajTak pages mix registers; an honest note that the SubhSandesh Rose Day page is built for couples.
- **Fan-out sub-queries → H2s:** which "you" to use; wishes by relation; why a moderate tone suits Indian parents; a table at a glance; Devanagari vs Roman for the diaspora; which page fits; when to skip a page.
- **Angle:** in batchMeta.angle.

## Phase 3: sources (all fetched)

1. **Wick et al. 2024**, J Res Adolesc (Wiley), PMC11606266, CC BY-NC, full text read: 377 dyads in Bengaluru; a "Balancing" factor aimed at moderation; humility "highly valued within the Indian context"; 84.4% of the adolescents were girls. Passes the subject test (Indian parents' emotion socialisation). jcheck: 0 posts.
2. **Huang et al. 2026**, Family Process (Wiley), PMC12916074, CC BY, full text read: N = 90; conflict was 1.65 for English-only parents vs 0.81 for bilingual parents; no link to positive relationship. The sample has no South Asian families (disclosed in the body). jcheck: 0 posts.
3. Wiktionary entries for तू, आप, आशीर्वाद and यार (cap-exempt dictionary).

Rejected: "More Than a Gesture: Familial Physical Affection in Indian Joint Families", because Marriage & Family Review is Taylor & Francis (banned). PMC13149158 is Frontiers (banned). Sci Rep PMC12804932 was skipped because Valentine batches leaned heavily on Sci Rep.
Search terms tried: "expressing affection to parents Indian families"; "verbal expression of love parents adolescents India collectivist"; Europe PMC REST queries on affection/India/family, emotion socialization India, expressions of love culture parents, familism India, emotional expressivity India.

## Overlap check

There are no batch-2 siblings on disk with this sub-intent. I checked the H2s, FAQs, tables and sources of the batch-1 Hindi posts (quotes-in-hindi, messages/wishes/quotes for girlfriend in Hindi, love-quotes-in-hindi, quotes for husband/wife in Hindi, hindi-wishes-long-distance-girlfriend), best-friend messages/quotes, and Valentine b1 valentine-week-in-hindi. No line, table design or source is reused. The husband post's aap/tum/tu section used Platts dsal URLs; this post uses Wiktionary usage notes and covers family relations only.

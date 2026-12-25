# Research: different-types-of-kiss-emoji (row 29, writer F)

Keyword: different types of kiss emoji. Phenomenon: differences in how people interpret emoji. Language: en.

## Phase 0
facts.md has no emoji usage data. The brief bars the emoji-test.txt figures (already in 51 posts) and Kirsch 2026 PMC7618825. factsUsed = 0, recorded as structural.

## Phase 1: SERP (25 Dec 2026)
One WebSearch run on the US index. serp-ddg timed out earlier in this session, so it was not retried.

| # | Page | Read? | Notes |
|---|---|---|---|
| 1 | tribuneindia.com 2019, Bobble AI most-used emoji in India | read | Reports tears-of-joy and blowing-a-kiss as the two most-used emoji in India. Treated as a competitor, not cited. |
| 2 | logos-world.net Kiss Emoji | read | Covers 5 emoji. Gives 💋 as U+1F484, which is wrong: that code point is 💄. Dates 😗 by its Unicode 6.1 code point, not its emoji version. No Hindi names, no research. |
| 3 | smartprix.com emoji guide | 403 | Judged from the snippet: a generic emoji guide. |
| 4 | 1000logos.net kiss emoji | 403 | Copy-paste list. |
| 5 | emojipedia.org 💏 plus its locale pages | not read | Competitor. Each page covers one emoji. |
| 6–10 | dictionary.com (403), saruwakakun, 1000logos copy-paste, emojipedia nl and hi | n/a | n/a |

Weak results: 7 of 10.

Gaps in what ranks:
- No page lists all nine emoji with their exact Unicode names and versions.
- One top result gives the wrong code point for 💋.
- No page gives the Hindi names.
- No page uses research on why people read the same emoji differently.

## Phase 2: angle
The post does not overlap with kiss-b4 happy-kiss-day-emoji. That post already covers emoji combinations, a partner-vs-elder table, the 104 ZWJ variants, the EEG study (PMC12954366), and the UTS #51 line "supported sequences may vary by platform". That line was dropped from this draft for that reason.

It also does not overlap with kiss-b2 types-of-kisses-writing, which already uses the Kutsuzawa valence scores (PMC8795184).

This post covers names and codes, a 5-row table of faces, the 4 non-face symbols, the Chen 2024 study's points on familiarity and platform, the UTS #51 "useful ambiguity" passage, CLDR Hindi names, the 3 common mix-ups, and relationship guidance.

## Phase 3: sources (all fetched 25 Dec 2026)
1. **Unicode emoji-sequences.txt, version 18.0 (2026-04-30).** Gives the E-versions for 1F617, 1F619 (E1.0) and 1F618, 1F61A, 1F63D, 1F48B, 1F48C, 1F48F (E0.6), and 1FAE6 (E14.0).
2. **UTS #51, version 18.0 (2026-08-28).**
   - "useful ambiguity" passage.
   - Emoji lack the grammar to replace written language.
   - Annotations are language-specific and are meant for search.
   - Version dates: Emoji 1.0 is 2015-06-09; Emoji 14.0 is 2021-09-14.
3. **CLDR Indic annotations chart.** Cross-checked against the cldr-json hi and en files. Hindi spoken names (tts) are quoted for 😗 😘 😚 💋 💏. English keywords are used for 😘 (muah, miss, romantic), 💑 (kiss) and 💄 (cosmetics, makeup).
4. **Chen, Yang, Howman & Filik 2024, PLOS ONE (PMC10866486), full text.**
   - N = 523 participants in the UK and China.
   - Point used here: familiarity mediated the effects only partially, and "None of the direct effects were mediated by platform".
   - Earlier uses: teddy-b2 and teddy-b5 cited the headline gender/age/culture finding. No other kiss-b5 post cites this paper.

Rejected:
- Kutsuzawa 2022 age-differences paper: Frontiers, which is banned.
- Wu 2024 WeChat intergenerational study: Frontiers, banned.
- Dubé 2024 PLOS ONE: halloween-b6 already used the exact romantic-partner point.
- Miller 2016, Emoji-Dis, Emoji-SP: over-used.
- PMC12954366: already used in kiss-b4.
- Huh 2025: over-used.
- Emojipedia and dictionary.com: competitors.

## Checks
- ngram: 0.
- verify-batch: only the factsUsed failure.
- capcheck: unicode.org is exempt; no banned URLs.
- jcheck: clean.

## Phase 8 (25 Dec 2026)
Chen et al. 2024 author first names corrected via Crossref (Yihua Chen, Xingchen Yang, Hannah Howman, Ruth Filik). Table rebuilt (English + Hindi CLDR names) and "which emoji for whom" section replaced with CLDR English keyword findings (germanic.html chart, read 25 Dec 2026) to stop mirroring kiss-b4 happy-kiss-day-emoji.

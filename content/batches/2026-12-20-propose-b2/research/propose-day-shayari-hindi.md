# Research brief — propose-day-shayari-hindi

Keyword: propose day shayari in hindi (PLAN row 52, writer H). Language: hi → English body, every line in Devanagari + Roman + English gloss (top 3 results use English or mixed bodies with Devanagari lines).

## Phase 0 — first-party data
facts.md (current block, 2026-09-24) has no Propose Day or language data. Only line used: 48.3% of shared-page views on a phone (line length). Gate fails honestly (1 fact).

## Phase 1 — SERP (20 Dec 2026)
- `serp-ddg.mjs` failed once (ConnectTimeout to html.duckduckgo.com); not retried.
- One WebSearch "propose day shayari in hindi India" (US index). Top 10: infinitylearn.com, paisawapas.com, poetistic.com, aajtak.in (2025 story), republicworld.com, indiacsr.in, tring.co.in, weddingwire.in (×3, quotes pages), helloswanky.com, thequint.com (2023).

| # | Page | Words | Structure / answer position | Why it ranks | Where it lags |
|---|---|---|---|---|---|
| 1 | infinitylearn.com/surge/topics/propose-day-shayari | ~2,600 | H2 per recipient (GF, BF, husband, Marathi), FAQ block; lines start after an intro | breadth + FAQ, edu-domain authority | titled 2025; no Roman or meaning per line; no metre/form; no consent |
| 2 | paisawapas.com/blog/propose-day-shayari-in-hindi-english | ~800 | 5 Hindi + 5 Marathi shayari, retail cross-links | yearly freshness edits | thin; no meanings; no Roman; no consent |
| 3 | poetistic.com/moods/propose-shayari | ~4,300 | anthology: Hindi, love, 2-line, status, captions, "izhar" section, FAQ | depth, internal linking | prints attributed shers by living poets (Waseem Barelvi, Zubair Ali Tabish — copyrighted) next to Ghalib; no originals; no consent |
| 4 | aajtak.in (Feb 2025) | ~1,200 | Hindi listicle of wishes/shayari | news authority | stale 2025; no Roman; no meaning |
| 5 | republicworld.com propose-day-quotes-in-hindi | ~600 | short Hindi quote list | domain authority | thin; no form/metre; no consent |

Weak in top 10: 9 (all list pages without form, metre, Roman+gloss or consent; weddingwire pages are off-intent quotes).

## Phase 2 — gaps
Table stakes: many lines, grouped by situation/recipient, 2-line options, a little context on the day. Gaps: no page explains what a sher or metre is in simple terms; none gives Roman + meaning for every line; copyrighted modern shers reprinted; no consent/no-pressure lines; no help writing your own. Angle: original shers + 4-liners in three scripts, a tap test for metre grounded in McGregor/Platts (बह्र = sea / metre), syllables counted per line, Shukla's evidence that ghazals were written in Hindi in the 19th century.

## Phase 3 — sources (all fetched 20 Dec 2026)
- McGregor, Oxford Hindi-English Dictionary (1993), शेर p. 955 (two headwords: tiger [P.]; poetry, a verse, a couplet [A. śiʿr]) and बह्र p. 717 (m. the sea; f. a metre; verse). DSAL, cap-exempt.
- Platts (1884) بحر p. 137: "Sea, gulf ... Metre, verse; flow, rhythm". DSAL.
- Ramchandra Shukla, Hindi Sahitya ka Itihas, आधुनिक काल / काव्य खंड / प्रकरण १ पुरानी धारा (hi.wikisource, PD): Lalitkishori (Sah Kundanlal, Lucknow) "भक्ति और प्रेम-संबंधी बहुत से पद और गजलें बनाई हैं", kavita-kal samvat 1913–1930. Other chapters of Shukla are cited in earlier batches for other points; this chapter is new.
- findpapers.mjs queries: "Urdu ghazal meter prosody", "Hindi Urdu poetry form couplet", "Hindustani poetry rhythm syllable weight" — only closed OUP / Routledge (banned) chapters; no open-access paper.

## Method notes
Syllables counted by script (`propose-day-shayari-hindi-syl.mjs`, one per vowel token aa/ee/oo/ai/au/a/e/i/o/u on the Roman line): 1: 15/16, 2: 15/16, 3: 15/15, 4: 15/14, 5: 16/15, 6: 16/17, 7: 15/17/16/16, 8: 16/17/16/15. Date by Python: 8 Feb 2027 = Monday, 50 days after 20 Dec 2026. Slug free in Strapi (checked 20 Dec 2026). ngram.mjs: 0 shared 8-grams after rewrites.

# Research — chocolate-day-stylish-name (row 46, writer J)

Keyword: happy chocolate day stylish name · anchor: same · language: en · written 2026-12-23

## Phase 0 — facts
facts.md (2026-09-24 block) has no Chocolate Day, name or typography data. No line genuinely answers "how do I style a name", so factsUsed = [] (BRIEF §3: never force). First-hand substitute: our own Node.js test of 5 copy-paste styles (NFKC result, Unicode block, UTF-8 bytes) run 2026-12-23 on the sample name "Riya".

## Phase 1 — SERP
- `scripts/serp-ddg.mjs` run once 2026-12-23: "no results parsed".
- DuckDuckGo HTML fallback via ctx_fetch: bot challenge.
- One WebSearch "happy chocolate day stylish name India" 2026-12-23 (US index, not Google India). keyword-inventory.csv has no row for this keyword.

| # | Page | Words (measured) | Main points / format | Why it ranks | What it misses |
|---|---|---|---|---|---|
| 1 | newsable.asianetnews.com Chocolate Day 2023 history/quotes | ~1,800 incl. chrome | Gallery of Getty photos + wishes; 2023 headline | News domain authority, "Chocolate Day" exact match | No name styling at all (font=0); stale 2023 |
| 2 | exchange4media.com International Chocolate Day | 403 | — | Ad-industry news | Off-intent; unreadable |
| 3 | indiacsr.in Chocolate Day date/history | ~1,950 | History of chocolate, significance, "facts" | Date/history match | No names/fonts; generic |
| 4 | newsable.asianetnews.com Chocolate Day 2025 wishes | ~1,160 | 10 wishes over photos | Domain authority | No styling; 2025 date |
| 5 | newsable.asianetnews.com 75+ Chocolate Day wishes | ~1,850 | 4 H2 lists of wishes; says "Chocolate Day 2026" | Volume of lines | No styling; no sources |
| 6 | iheartdays.com Chocolate Day in India 2027 | ~2,700 | Calendar page with one table | Date match | No styling |
Also in top 10: wincalendar (World Chocolate Day, July), india.entrepreneur (World Chocolate Day 2023), igp blog (retailer — competitor, not read), giftstoindia24x7 (listing). Weak tally: 10/10 off-intent for "stylish name".

Table stakes (from intent, since the SERP has none): show the name in fancy text ready to copy; several styles; date. Gaps: nobody tests whether fancy text survives (search, normalisation, fonts); nobody explains Hindi names; nobody gives a reason to pick one style over another; nobody gives the plain-text fallback.

Fan-out sub-queries → H2s: which styles exist and do they work (table); what happens to fancy text in apps (NFKC); which style suits whom (typeface-taste study); copyable lines (12); Hindi name (U1D400 chart note); making a name image (W3C 1.4.5); templates; when plain is better.

Angle: wins by being the only checked page that tests copy-paste name styles (NFKC, bytes, blocks), maps lettering to milk/dark chocolate via a 115-person typeface-taste study, and explains why Devanagari needs an image.

## Phase 3 — sources (all fetched 2026-12-23)
1. Sha et al. 2026, Behavioral Sciences 16 (MDPI), PMC13295811 — full text read via Europe PMC fullTextXML. N=115 formal experiment; rounded thin Yuan → sweet; bold Song/Calligraphic → bitter/spicy; "curvature-sweetness, angularity-non-sweetness" across Chinese and English. Limitation: packaging, expectancy only. jcheck: Behav Sci now 3/3 in this batch (crush, ex, this).
2. Unicode UAX #15 rev 58 (Unicode 18.0.0, 2026-08-12) — NFKC removes formatting distinctions (fi ligature, superscript, long s).
3. Unicode 18.0 chart U1D400.pdf — block note "To be used for mathematical variables where style variations are important semantically. For general text, use standard Latin and Greek letters with markup."; reserved holes point to Letterlike Symbols; glyph shapes not prescriptive.
4. Unicode emoji-test.txt v18.0 (2026-04-30) — 1F36B chocolate bar E0.6.
5. W3C WAI Understanding SC 1.4.5 Images of Text — essential presentation / logotypes exception.
unicode.org and w3.org are cap-exempt. Papers searched (findpapers + Europe PMC OA): "name letter effect" (only Frontiers/PLOS ONE/SAGE/T&F — all banned or capped), "typeface personality social media", "unicode fancy text screen reader accessibility", "font perception emotion text messages", OA title search typeface+emotion (found PMC13295811).

## Own test (2026-12-23, Node.js String.prototype.normalize)
bold 𝐑𝐢𝐲𝐚, bold script 𝓡𝓲𝔂𝓪, Fraktur ℜ𝔦𝔶𝔞, bold Fraktur 𝕽𝖎𝖞𝖆, double-struck ℝ𝕚𝕪𝕒, circled Ⓡⓘⓨⓐ → NFKC "Riya"; small caps ʀɪʏᴀ → unchanged. Bytes: 16/16/15/16/15/12/9 vs 4 plain. "Happy Chocolate Day" bold script = 70 bytes vs 19.

## Overlap
rose-b5 happy-rose-day-font-style (Shirani ACL 2020, UTR #25, RNIB, OFL, Google Fonts METADATA), teddy-b4 teddy-day-font-styles (OFL, Unicode 16 ch.22, PMC9036256, MDPI Sustainability), chocolate-b1 wishes-name (acrostics, name position) and wishes-name-photo (photo privacy) — none of their sources, tables or H2s reused; ngram 0.

# Research brief — valentines-day-captions-in-bengali (PLAN row 66)

Keyword: `valentine's day captions bengali` · Language row: bn · Phenomenon: Bengali language social media use
Measured: 2026-12-01 · Searches: 1 WebSearch (US) + 1 firecrawl_search (India)

## Phase 0 — first-party data
No Valentine, language or caption data in facts.md. Platform-wide lines used, each where it bears on the reader:
48.3% phone opens (short lines), 38.5% password-protect (not every line belongs on a public feed), love-gf 29.7% of views
(internal-link section). Gate met on count (3), weak on topical relevance — recorded in the audit.

## Phase 1 — SERP
US WebSearch: no Bengali caption pages (English roundups: boldsky, adobe express, theknot, romper, medium, elitedaily;
Indonesian liputan6, popbela; Mamata Banerjee/Tagore news on millenniumpost, oneindia). Analysed SERP = India (firecrawl).

| # | URL | Words | Format | Why it ranks | Where it lags |
|---|---|---|---|---|---|
| 1 | igp.com/blog/valentine-day-wishes-bengali | ~1,280 | Bengali-script wishes + quotes, 3 H2s | retailer authority, Bengali script, bilingual title | "২০২৫" in H1 (mod. 18 Feb 2025); wishes not captions; Tagore lines unsourced; no counts/translit/gloss; no FAQ |
| 2 | bengali.timesnownews.com 75+ wishes | ~1,660 | 13 Bengali H2 audience groups | news authority, refreshed 13 Feb 2026, segment breadth | wishes; no counts; no translit; no platform guidance; no sources |
| 3 | in.pinterest.com pin (2023) | 123 | image pin | Pinterest authority | no copyable text |
| 4 | bongquotes.com bengali-valentines-day-wishes | ~4,180 | long list + "Romantic captions in Bengali" H2 | only caption-labelled section; length | "captions" are 140–270 characters; 2020/2025; no counts, translit, sources |
| 5 | bengalimasti.com happy-valentine-day-bangla-sms | ~1,400 | status/SMS list | "status Bangla" match, short lines (median ~33 chars), Feb 2026 | "2026" H1; unsourced Tagore attributions; no counts/translit |

Rest of top 10: bangla.asianetnews (2026 wishes), instagram.com/popular aggregation, bangla.aajtak (2026), tipsinbangla (2026), pngmagic (images).
Weak count: 10/10 give no character count and no per-line transliteration + gloss; 6 of 7 fetched print 2025/2026, none 2027; 3 of top 5 quote Tagore with no source.
b1 overlap: 0 URLs. Top 3 are Bengali-script pages; body kept English per BRIEF §6 (not a hi row) with Bengali lines in script + Roman + gloss.

## Phase 2 — gap
- Table stakes: a list of Bengali Valentine lines grouped by audience/mood.
- Gap: nobody counts characters, and Bengali counts differently (code points vs visible blocks); nobody says how X weights Bengali; nobody gives transliteration + gloss; nobody sources Tagore; nobody has Banglish captions or 2027 dates (Valentine Week, Saraswati Puja 11 Feb 2027).
- Fan-out → H2s: why Bengali counts more than it looks; Instagram/X limits for Bengali; captions by length/mood; Banglish; Valentine Week 2027; script-vs-script comparison; word verification; when a caption is the wrong place.
- Angle: wins by being the only post with per-line code-point counts, the W3C/twitter-text explanation of Bengali counting (full 280 on X), transliteration + gloss, and sourced Tagore lines.

## Phase 3 — sources (all fetched 2026-12-01)
- W3C Bengali Script Resources, DNOTE 20 Mar 2026 — virama conjuncts (cap-exempt w3.org).
- docs.x.com Counting Characters — 280, NFC, emoji 2, "Other Unicode 2 (default)".
- github twitter-text config/v3.json — weight 100 for code points 0–4351 (contains Bengali 2432–2559). Contradicts a naive read of the docs table; post follows the config.
- developers.facebook.com IG User Media — caption 2,200 chars, 30 hashtags, 20 @ tags (updated 28 Sep 2026). Swap-test failure (b1 english quotes cites it).
- castledown.com Banglalish on social media (DAL 2025, CC BY-NC, peer-reviewed OA) — abstract only.
- bn.wikisource Gitabitan Prem 142 and Prem 62 — Tagore text, verbatim.
- timeanddate Vasant Panchami 2027 — Thu 11 Feb 2027 (date reference).
findpapers queries tried: "romanized Bengali social media", "Bengali Facebook users language choice", "Bangla English code-mixing social media", "Bengali script transliteration online". Europe PMC hits (BanglaMix, PolCSBD) are Data in Brief = Elsevier (banned); PLOS ONE hits are NLP benchmarks failing the subject test.

## Word checks
en.wiktionary, 2026-12-01: all content lemmas found. Cut/replaced: কাপ → পেয়ালা; দুজন/দুজনে cut; ভ্যালেন্টাইন → ভালোবাসা দিবস.
Counts: code points (NFC) in Node 22 / ICU 77; visible blocks = Intl.Segmenter graphemes. No native-speaker review.

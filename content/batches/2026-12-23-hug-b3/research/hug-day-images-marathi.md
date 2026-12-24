# Research brief — hug-day-images-marathi (row 13, writer C)

Keyword: hug day images in marathi · Phenomenon: Marathi visual greeting culture · Date: 23 Dec 2026

## Phase 0 — first-party data
No Hug Day / Marathi / Valentine data in facts.md; no line answers "how to make a Marathi Hug Day image" — factsUsed = []. First-hand substitute: HarfBuzz 15.2 shaping of ल श ५ ८ (and झ ञ १ ९ ल्ल श्र etc.) with --language=hi vs --language=mr in 6 OFL fonts from github.com/google/fonts (downloaded 23 Dec 2026), plus width of the greeting हग डेच्या उबदार शुभेच्छा (em, 1,000 units).

| Font (designer) | glyphs that change hi→mr | Marathi forms untagged | greeting width (em) |
|---|---|---|---|
| Noto Sans Devanagari (Google) | ल, श, ल्ल (3 incl. conjunct) | no | 8.67 |
| Mukta (Ek Type) | ल, श, ५, ८, ल्ल | no | 8.23 |
| Baloo 2 (Ek Type) | ल, श, ५, ८, ल्ल | no | 8.38 |
| Hind (ITF) | none | no (Hindi forms always) | 8.38 |
| Tiro Devanagari Marathi (Tiro Typeworks; J. Hudson, F. Ross, P. Hanslow; added 2022-03-30) | none needed | yes — confirmed by rendering (hb-view PNG compared with Noto hi/mr) | 8.86 |
| Martel (Dan Reynolds) — tested, left out of table | ल, श, ल्ल, श्र | no | 9.17 |
Table in post counts single letters only (Noto 2; Mukta/Baloo 4). Tiro DESCRIPTION: "favours traditional, vertical forms of many conjuncts as still found in Marathi literary publishing".

## Phase 1 — SERP
serp-ddg.mjs (in-en) parsed nothing; not retried. One WebSearch "hug day images in marathi India" (US index): thequint 2020 · wincalendar Hugging Day · helloswanky shayari (gift retailer) · tring Hindi quotes · indiatvnews 2024 · socialsamosa 2024 · indiatvnews 2025 · asianet 2026 50+ wishes · asianet 2022 · orami.co.id National Hugging Day.

| Page | Format | Why it ranks | Lags |
|---|---|---|---|
| thequint 2020 | ~490 w, 2 img; English+Hindi | domain | dated 2020, no Marathi |
| helloswanky | ~10,900 w incl. store chrome; 500+ shayari | long list | retailer, Hindi, no Marathi |
| tring | ~1,270 w, 41 img; Hindi quotes | image count | no Marathi, no date |
| indiatv 2024 | ~1,380 w, 18 img | domain | English only |
| indiatv 2025 | ~890 w, 13 img | domain | oxytocin claim, no study |
Weak 10/10 (none in Marathi; 3 off-intent). Gaps: Marathi formula and lines, Marathi letterforms, consent, make-your-own.

## Phase 2 — angle
Wins by being the only post that gives the Marathi greeting formula, 6 original Marathi lines, and a first-hand test of which fonts show Marathi ल/श with and without a language tag, plus peer-reviewed context on images in Indian WhatsApp groups.

## Phase 3 — sources
- Garimella & Eckles 2020, HKS Misinformation Review, doi:10.37016/mr-2020-030 (OA, full text read). Used ONLY for format split (text ~41%, images ~35%, video ~17%; Oct 2018–Jun 2019; >10 languages) and the meme definition. Same URL already used outside this batch by promise-b2/promise-day-images-2027 (13%, 34%, 30%) and propose-30/how-to-propose-a-girl-on-whatsapp-chat (5,000 groups, 5M messages) — those points deliberately not repeated. 0 uses in hug-b3.
- Wiktionary शुभेच्छा (Marathi noun f., "good wish, best wish", शुभ + इच्छा) — verification.
- DSAL Molesworth कूस p.178 (side of the body; कुशी), कट्टा p.127 ("About Kolhápúr", raised place by road); Berntsen कूस p.27 (X-च्या कुशीत "in X's arms"), उबदार p.15 ("warm") — verification.
- github.com/google/fonts/tree/main/ofl/tirodevanagarimarathi (per-font folder; the /ofl tree URL is at cap 2 in this batch).
- Not found as headwords (Molesworth/Berntsen/Vaze): गळाभेट, हार्दिक, मनापासून, शुभेच्छा (Molesworth). गळाभेट dropped; हार्दिक and मनापासून dropped after n-gram collisions with kiss-day-quotes-marathi.
- Scholarly searches with no usable hit on Marathi greeting culture: Europe PMC TITLE_ABS Marathi AND (reading OR chart OR script OR font OR text) OA (28 hits, none on greetings/typography); TITLE_ABS Devanagari AND (font OR legibility OR typography) OA (2 hits, OCR only). WebSearch "Marathi greetings politeness sociolinguistic study" → Rupkatha 2024 "mauli" address-term paper (not used: journal indexing status unverified; topic is address terms).
- Avoided overlap: promise-day-images-marathi (Unicode ch.12 allographs, Typotheque survey, eyelash ऱ, ळ), teddy-day-images-marathi (W3C deva-gap, ऊब/सोबत), hug-day-quotes-marathi (मिठी/आलिंगन/कव as dictionary topic), hug-day-shayari-marathi (ओढ/जवळीक/ऊब/सहवास), chocolate-day-wishes-marathi (शुभेच्छा via वाढदिवसाच्या example — example dropped).

## Phase 4 — lines (original)
6 lines: greeting; Shaniwar Wada first hug; local-train shoulder; Aai कुशीत + Pune traffic; friend कट्टा; consent line. Not translated from any sibling post. Native review still owed.

## Searches used
WebSearch 2 (SERP; Marathi sociolinguistics). serp-ddg 1 (empty). Europe PMC 2 queries. DSAL lookups ~14. Firecrawl not used.

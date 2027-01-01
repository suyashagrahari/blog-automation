# Research brief — nikah mubarak card in urdu (row 30, writer F)

Keyword: "nikah mubarak card in urdu" · intent: wording · 1 January 2027 · WebSearch served a US index.

## Phase 0 — first-party data
Three all-template facts: 48.3% phone and 90.9% published (both in the first 150 words), plus 38.5% password. Each is stated as site-wide.

## Phase 1 — SERP (9 results)
1 etsy market wedding_cards_in_urdu · 2 app.sitey.pk Nikah Mubarak wishes in Urdu · 3 honestweddingadvice.com (403) · 4 Wikipedia Eid Mubarak (off-intent) · 5 shaadilifafa.com · 6 vivahcollectionbc.com (updated 5 Dec 2026) · 7 multanmarriagebureau.com · 8 simplerishta.com · 9 Wikipedia Arif Jameel Mubarakpuri (off-intent).

| Page | Structure | Direct answer | Does well | Errors / gaps |
|---|---|---|---|---|
| sitey.pk | H2s by relationship, copy buttons | Yes | Urdu script + Roman + English per wish | App promotion; unsourced; no script or rendering advice |
| shaadilifafa.com | 26+ wishes + dua | Yes | Lots of Urdu script | Self-promotion; list-only |
| vivahcollectionbc.com | Greetings table, FAQ | Yes | Dua with hadith attribution, etiquette | English-led; little Urdu |
| multanmarriagebureau.com | 64 wishes + dua | Yes | Cites Abu Dawud 2130 / Tirmidhi 1091 | Volume over guidance |
| honestweddingadvice | — | — | — | 403 challenge |

Why they rank: exact-match wish lists with Urdu script and a lot of wishes. Gap: nothing on headline grammar, choosing a script, image rendering, or which event gets which headline.

## Phase 3 — sources (plain fetch)
1. Jaffar et al. (2026) BMJ Public Health, PMC12878351 via Europe PMC (exempt), full text read. n=19, Karachi. Reading comfort: Urdu 17, Roman Urdu 7, English 4 (more than one answer allowed). Texts were sent in English and Urdu; voice notes were recorded in Urdu. The journal is in DOAJ (OpenAlex is_in_doaj true). Caveat: a health study from Pakistan, not India.
2. Wiktionary Urdu entries (exempt):
   - مبارک: mubārik / mubārak, glossed blessed / happy / congratulation; related forms مبارک ہو and مبارک باد.
   - نکاح: (Islam) matrimony.
   - مبارکباد: interjection "congratulations".
3. Tried and dropped:
   - SpringerOpen APJSFLE 2022 (Pakistani congratulation strategies) and EURASIP 2017 (Urdu OCR): both returned a bot-challenge HTML page.
   - PLOS UICD: Europe PMC returned 500.
   - Data in Brief: Elsevier, banned.
   - Cogent Pakistani congratulations 2024: T&F, banned.

## Native script
Urdu script appears only for these items:
- Wiktionary-verified words: نکاح, مبارک, مبارک ہو, مبارکباد.
- The template's seal word نکاح, taken from the spec.

The 8 dua lines are original and in Roman Urdu only. There has been no native-speaker review. No dates appear and no scripture is quoted. The Quran advice is generic.

## Template facts (spec, 31 Dec 2026)
- Nikah template:
  - EN/Urdu pill.
  - Finale seal "نکاح".
  - Duas wall takes a name (up to 60 characters) and a message (up to 280), shown as typed, live at once, with hiding afterwards.
  - Fixed headings switch to Urdu; the user's own wording stays as typed.
- Other designs have English and Hindi headings only.
- Reception: guest PNG, no religious art.
- Premium: Rings or no ornament instead of Ganesha.
- Garden and Floral: Hindu art with a Shri Ganesh line on by default.

## Phase 8 review (2027-01-01, reviewer F)
- Re-verified by fetch: see the post's auditReport and honestAssessment. Cross-cluster H2/FAQ duplicates renamed; Premium ornament wording corrected to "any ornament other than Ganesha (Lotus, Rings, None)"; forced 90.9% figure cut where it did not answer the reader; unsourced generalisations softened.
- PMC12878351 Table 1 re-read: n=19; comfortable reading English 4, Urdu 17, Roman Urdu 7 (multiple choice). Wiktionary raw entries re-read for مبارک, مبارکباد (interjection), نکاح.
- 2027-01-01 orchestrator rule: PMC12878351 (Karachi hypertension WhatsApp study) REMOVED from body, sources and structuredData citation: medical/disease studies about a community may not be used in wedding-invitation posts. Replaced with a script test for mixed families and the Wiktionary نکاح نامہ note (same exempt domain, already cited). Scholarly OA item moved to failed. Do not re-add.

# Research — kiss-day-marathi-sms

Keyword: kiss day marathi sms · Row 10 · Writer B · 23 Dec 2026
Phenomenon: Marathi texting register

## Phase 0
facts.md (2026-09-24): no SMS/Marathi/Kiss Day data. factsUsed = 0 (structural).

## Phase 1 — SERP (23 Dec 2026)
serp-ddg.mjs timed out (once, this session). One WebSearch "kiss day marathi sms India" (US index).
Top 10: asianet 2022 gallery; thehansindia 2025; freepressjournal 2020 (SMS/WhatsApp + GIFs); giftstoindia24x7 Hinganghat (retailer); thehansindia relationship explainer; indiatvnews 2025; giftstoindia24x7 Barshi, Malegaon (retailer); indiatvnews 2026; apnlive. Weak 10/10: no Marathi SMS text; 3 retailer city pages.

## Phase 2 — gap / angle
Gap: no Marathi, no counts, no Romanagari guidance. Fan-out: Marathi characters per SMS; Roman vs Devanagari; why it split; Marathi SMS table; eyelash ra; woman's version.
Diffed against valentine-b3 captions-marathi (UAX 29 grapheme counts), valentine-b2 messages-marathi (Ravishankar: Romanagari definition + recall 69.58/75.27 — not reused), promise-b2 images-marathi (Unicode ch12 "eyelash RA commonly used in Marathi" + allographs — not reused; this post uses R5 vs R5a encoding cost), kiss-b1 quotes-marathi (मुका = kiss/dumb — not reused), kiss-day-sms-bangla (Bengali table points).
Angle: Marathi Kiss Day SMS with measured UTF-16 counts; eyelash-ra encoding cost; TS 23.038 Hindi table coverage for Marathi; Romanagari ambiguity traps.

## Phase 3 — sources (read 23 Dec 2026)
1. ETSI TS 123 038 V18.0.0 — Hindi tables A.2.6/A.3.6 parsed cell by cell: 0931, 0933 in locking; 0964/0965, 0966–096F, 0958–095F in single shift; 200D in neither; 13 national tables, none Marathi.
2. ETSI TS 123 040 V18.0.0 — 9.2.3.24.1: 67 UCS2 per segment.
3. Unicode 18.0 core spec ch.12 — R5 (RRA+virama → eyelash), R5a (RA+virama+ZWJ).
4. Ravishankar 2017, PBML 108 (ufal.mff.cuni.cz PDF, CC BY-NC-ND) — full text: s.6.2 word-final a three-way ambiguity; cliticised copula in Romanagari; Table 5 errors (29 ambiguous, 5 incomplete e.g. jevha).
Counts: kiss-day-sms-bangla-count.py on NFC strings; Devanagari 38–65 units; Romanagari 49–74 chars; वाऱ्याबरोबर 11 vs वार्‍याबरोबर 12.
Paper search: OpenAlex rate-limited ("Marathi SMS" etc.); Crossref "Marathi SMS", "Marathi code mixing", "Marathi transliteration texting" → Ravishankar; Europe PMC Marathi AND SMS (health only). Molesworth/Berntsen/Vaze: मुक्का, पापी not found (मुक्का is Hindi; idea dropped).

## Limits
No native review. Network use of national tables undocumented. TS 23.038/23.040 URLs at per-URL cap 2 in batch (with kiss-day-sms-bangla). Kiss Day 2027 = Saturday 13 Feb.

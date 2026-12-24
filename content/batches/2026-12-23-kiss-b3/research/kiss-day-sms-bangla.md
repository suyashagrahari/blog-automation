# Research — kiss-day-sms-bangla

Keyword: kiss day sms bangla · Row 7 · Writer B · 23 Dec 2026
Phenomenon: SMS character limits and Bengali script encoding

## Phase 0
facts.md (2026-09-24) has nothing on SMS, encodings, Kiss Day or Bengali. No line forced; factsUsed = 0 (structural fail, recorded).

## Phase 1 — SERP (23 Dec 2026)
serp-ddg.mjs timed out (tried once this session, row 6). One WebSearch "kiss day sms bangla India" (US index). No keyword-inventory row.

| # | URL | Content | Form | Why it ranks | Lags |
|---|---|---|---|---|---|
| 1 | newsable.asianetnews.com … kiss-day-2022 … | Celebrity quotes (Billie Holiday, Bergman, Beau Taplin, a McCartney lyric) + English wishes | Image gallery ~600 words | Domain | 2022; copyrighted modern lines; no Bangla; no SMS length |
| 2 | thehansindia.com … kiss-day-2025 … | English wishes 2025 | News list | Feb freshness | No Bangla; no counts |
| 3 | freepressjournal.in … kiss-day-2020 … sms | English messages + GIFs; flags Einstein misattribution | Short list | "SMS" in title | GIFs can't go by SMS; 2020; no Bangla |
| 4 | thehansindia.com relationship … 944111 | Kiss Day explainer (judged from snippet; result title mismatched) | Explainer | Domain | No SMS text |
| 5 | indiatvnews.com … kiss-day-2025 … | English wishes; same "trick designed by nature" line printed twice | News list | Domain | Duplicate; no Bangla |
Rest: asianet 2026 gallery (served Hug Day), aajtak 2024 (Hindi), indiatv 2026, giftstoindia24x7 listing (competitor), newsx 2026.
Weak: 10/10 — no Bangla SMS, no counting.

## Phase 2 — gap / angle
Table stakes: short sendable lines, date. Gap: no Bengali script; nobody counts characters or explains why a Bangla SMS splits; no consent lines. Fan-out: how many Bengali characters per SMS; Banglish vs script; why split; emoji cost; danda; link in SMS; old phones.
Diffed against propose-b4/propose-day-sms (H2s on 160/70, GSM-7 vs Unicode table, "plan for 70"): this post uses different sources (TS 23.038 v18 national tables in detail, TS 23.040 v18 for 67/part, Unicode U0980 chart, BRAC 2005/2006) and different points (vowel-sign code points, composition exclusions, danda absent from Bengali tables, link cost in UCS-2, 2006 history).
Angle: only post giving Bangla Kiss Day SMS with a measured UTF-16 count per line and the standards-based reasons a Bengali SMS splits.

## Phase 3 — sources (all fetched and read 23 Dec 2026)
1. ETSI TS 123 038 V18.0.0 (2024-05) PDF — Table 6.2.1.2.4.1 Bengali = 00000100; A.2.4/A.3.4 Bengali tables read cell by cell: no U+0964; 09DF, 09E6–09EF, A–Z in single shift; a–z, 09DC, 09DD in locking; 6.2.1.2.1: mixed languages → UCS-2 recommended.
2. ETSI TS 123 040 V18.0.0 (2024-05) PDF — 9.2.3.24.1: 153 (160−7) GSM chars, 67 ((140−6)/2) UCS2 per segment; 9.2.3.24.15/16 shift IEs, 1-octet data, ignored under UCS-2. 155-septet figure = our arithmetic (4-octet UDH).
3. Unicode 18.0 chart U0980.pdf — composition exclusions 09DC/09DD/09DF (NFC = decomposed); "For viram punctuation, use the generic Indic 0964 and 0965".
4. Rownok, Islam, Khan (2006), CRBLP BRAC University — full text: Citycell 3SM text→image Nokia-only; Aktel app on both ends; Avro key map; reordering, two-part vowels, ligatures. Scholarly paper (peer-review status not stated).
5. Rownok (2005) BSc thesis, BRAC — abstract/text: no Bangladeshi operator offered native Bangla support.
Counts: kiss-day-sms-bangla-count.py / -nlt.py (scratch), NFC strings, UTF-16 units. Lines 45–56 units; Banglish 48–65 chars.
Queries: OpenAlex "Bangla SMS mobile text messaging", "Bengali SMS Unicode"; Europe PMC "SMS" Bengali Unicode; findpapers "Romanized Bengali Banglish SMS texting". Romanised-Bengali papers (W14-5152, W16-5810, 2021.calcs-1.16) already carry Banglish points in Valentine posts — not reused.

## Limits
No native review. Network use of national tables unverified. Kiss Day 2027 = Saturday 13 Feb (Python).

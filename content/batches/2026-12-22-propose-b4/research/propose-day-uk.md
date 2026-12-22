# propose-day-uk — research brief (Phases 1–3)

Keyword: propose day uk · Row 47 · Writer J · 22 Dec 2026

## Phase 1 — SERP
- serp-ddg.mjs: connect timeout earlier this session (row 46); not retried.
- ONE WebSearch "propose day uk 2027 India" (US index): the engine rewrote the query to UK-India diplomacy; all 10+ results off-intent (pmindia.gov.in, gov.uk policy papers, pib.gov.in, mea.gov.in, digit.fyi, cgibirmingham.gov.in).
- Keyword absent from content/keywords/2026-10-21-valentine-week/keyword-inventory.csv.
- Bing fallback fetch (cc=gb): unrelated (Google Help, WordReference).
- Nearest on-intent page read in full: nationaltoday.com/propose-day — "Where: India", "only celebrated in India", no UK timing, no consent, business/sponsor blocks. calendarr.com/united-kingdom/propose-day: 404.

Weak: 10 of 10 off-intent for the exact query.

## Phase 2 — Gaps / angle
Table stakes (from general Propose Day pages): the date, what the day is, how to mark it.
Gaps closed: GMT conversion and UK–India send windows (computed, zoneinfo); bank-holiday check (gov.uk JSON: no Feb 2027 holiday in any nation); Shrove Tuesday 9 Feb 2027 = Chocolate Day (Easter 28 Mar from Good Friday 26 Mar − 47 days); explaining the 8-day week to a British partner; Britain's historical one-day custom (Chambers 1863); mixed-household share (ONS Census 2021, 5.7%); first-party Mumbai-London miss-you pairing and 43.5% password share; consent + workplace.

## Phase 3 — Sources
- Chambers, The Book of Days vol. 1 (1863), archive.org bookofdaysmiscel01cham_1 — 14 Feb entry quoting Misson: "the young folks in England and Scotland, by a very ancient custom, celebrate a little festival" (drawing names by lot). Public domain, read in OCR text.
- gov.uk/bank-holidays (JSON) — 2027 dates per nation; none in February.
- ONS, Ethnic group, England and Wales: Census 2021 (29 Nov 2022) — partnerships with differing ethnic groups 5.7% (1.4m) of multi-person households; Asian group 9.3% (5.5m), up from 7.5%.
- Peer-reviewed: none found (queries listed in batchMeta.structuralLimitations). Rejected: Ghosh 2022 (Frontiers), Population Studies 2023 (T&F), Tyler 2020 (off-subject).

Computed (Python zoneinfo, 8 Feb 2027): midnight IST = 18:30 GMT Sun 7 Feb; 07:00 IST = 01:30 GMT; 21:00 IST = 15:30 GMT; London 07:00 = 12:30 IST; 18:00 = 23:30 IST; 20:00 = 01:30 IST Tue. BST starts 28 Mar 2027.

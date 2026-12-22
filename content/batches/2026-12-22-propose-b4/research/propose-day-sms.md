# propose-day-sms — research brief (Phases 1–3)

Keyword: propose day wishes sms · Row 48 · Writer J · 22 Dec 2026

## Phase 1 — SERP
ONE WebSearch "propose day wishes sms India" (US index), 22 Dec 2026; serp-ddg timed out (row 46), not retried.

| Page | Read | Structure / answer | Why it ranks | Misses |
|---|---|---|---|---|
| asianetnews (2022) | full | photo gallery, 10 messages one per slide | news domain authority | no length, stale year, no SMS limits |
| thequint (2024) | full | "SMS" only in title; wishes/greetings/quotes lists | exact title words, authority | lines >160 uncounted; no encoding; thin consent |
| indiatvnews (2025) | full | bulk "Will you marry me?" wishes | authority, freshness | no length/consent |
| indiacsr (2024) | full | "50 Best Messages" | volume of lines | no counts or SMS guidance |
| zeenews (2019) | 404 | — | — | removed page |
| india.com (2024) | redirect | — | — | not readable |

Weak: 10 of 10 (all 2019–2025, none counts characters; Wikipedia/off-intent entries).

## Phase 2 — Gaps / angle
Table stakes: ready-to-send Propose Day lines for partner/crush/spouse.
Gaps closed: per-line counts; 160 vs 70 from the standard; extension characters doubling; curly apostrophe/emoji/₹ forcing Unicode (tested); Indian scripts (national shift tables exist, plan for 70); link length inside SMS; consent; timing on Monday 8 Feb 2027.

## Phase 3 — Sources
- 3GPP TS 23.038 v17.0.0 (ETSI TS 123 038, 2022-04), PDF read via pdftotext: 140 octets → 160 GSM-7 characters / 70 UCS2; extension-table use reduces displayable characters by one per instance; extension table € [ ] { } ~ ^ | \; national language shift tables for Bengali, Gujarati, Hindi, Kannada, Malayalam, Oriya, Punjabi, Tamil, Telugu, Urdu. (Also cited by promise-b2/promise-day-quotes-copy-paste for 160/70; distinct points added here.)
- Unicode GSM0338.TXT (v2.0, 2015-12-02): used for the counting script; U+0027 present, U+2019 and ₹ absent.
- Unicode FAQ UTF-16: one or two 16-bit code units per character.
- Read, not cited: Twilio "How long can a message be?" (same point already made in valentines-day-messages, halloween-paragraph-for-girlfriend). GSM 03.38 v5.0.0 PDF is encrypted (unreadable).
- No peer-reviewed source: candidates and queries in batchMeta.structuralLimitations.

Counting: python script (scratch propose-day-sms-count.py) — GSM-7 septets with extension x2; otherwise UTF-16 code units; segments 160/153, 70/67.
Results: 12 lines 86–130, all GSM-7, 1 segment. 130-char line: curly apostrophe → UCS2 130/70, 2 parts; + " 💍" → 133 units, 2 parts; "Happy Propose Day 💍" → 20 units, 1 part; "...pay the €" 27 visible → 28.

# Research — rose-day-poetry-urdu

Keyword: happy rose day poetry in urdu (ur). Row 6, writer B. Phenomenon: rose and nightingale (gul-o-bulbul) motif in Urdu poetry.

## Phase 0
facts.md (2026-09-24 vintage) has no Rose Day or per-language data. One line genuinely fits (48.3% of shared-page views on a phone) and is used once, near the templates section, for the "preview Nastaliq on a phone" advice. 3-fact gate fails honestly (structural).

## Phase 1 — SERP (2026-12-22)
- `node scripts/serp-ddg.mjs "happy rose day poetry in urdu" --region in-en --n 10` → "no results parsed" (DDG markup).
- One WebSearch "happy rose day poetry in urdu India" (US index, not Google India). Top 10 as returned: poetistic.com/moods/rose-shayari; rekhta.org/top-sher/aapki-baat-baat-phoolon-ki-rose-day; poetistic.com/dictionary/yaum-e-gulaab; aajtak.in Rose Day 2025 wishes; indiacsr.in Happy Rose Day 2025; apnlive.com; indiatvnews.com/topic/rose-day; rekhta.org/search/ai?q=rose; vedantu.com/blog/rose-day; business-standard.com Rose Day 2024.
- Fetched with a node script and measured (word count, script characters, year mentions, headings).

| # | Page | Words (raw text) | Urdu-script chars | Structure / answer position | Why it ranks | What it misses |
|---|---|---|---|---|---|---|
| 1 | poetistic rose-shayari | ~4,300 | 0 (Devanagari 10k) | H2 per mood (Hindi, love, 2-line, status, girlfriend) + FAQ; answer = lists from top | Big list, FAQ, "What is Rose Shayari" definition | No Nastaliq; modern copyrighted shers (Ahmad Faraz) reproduced; no sources for "why the rose" |
| 2 | rekhta Rose Day top-sher | ~3,800 | 0 in text (Devanagari/Roman) | Curated 20-odd shers with poet tags | Domain authority for Urdu poetry | Mostly modern poets (Faraz, Bashir Badr, Farhat Ehsas) — copyrighted; no explanation of gul/bulbul; competitor, not citable |
| 3 | poetistic yaum-e-gulaab | ~230 | 28 | Dictionary stub | Exact-match coined term | Thin; "yaum-e-gulab" is a coinage |
| 4 | aajtak 2025 wishes | ~1,350 | 0 | Hindi wishes, 2025 in title | News authority, freshness at the time | Dated 2025; Hindi not Urdu |
| 5 | indiacsr 2025 | ~2,250 | 0 | English messages | Volume list | 2025 year-stamps (15 mentions), no Urdu at all |
| (also) | aajtak 2026 shayari | ~1,400 | 0 | H3 per poet incl. Mir, Shakeel Azmi | Named poets | Modern copyrighted poets; Devanagari only |
| (also) | vedantu rose-day | ~1,800 | 0 | Date/history/colours/wishes | Broad coverage | Claims Rose Day "originated in Western countries" and was "officially recognized" — unsourced |

Weak tally: 7 of 10 (no Urdu script, stale year, or listing/thin).
Table stakes: a direct batch of shers; Roman transliteration; English meaning; some note on why the rose matters in poetry; FAQ.
Gaps closed: actual Nastaliq; original (not copied) verses; a scholarly explanation of gul-o-bulbul (Pritchett 1994); dictionary-checked word notes (Platts 1884: گل has 5 headwords incl. gil = mud; gulāb = rose-water; bulbul = a different bird in India); public-domain classical shers with dates instead of copyrighted modern ones; form guidance (sher vs qita vs nazm).

## Phase 2 — angle
Wins by being the only checked page with Rose Day verses in real Urdu script + Roman + English, grounded in a scholarly reading of the gul-o-bulbul motif and Platts' spelling notes; no first-party Rose Day data exists.

Fan-out: urdu word for rose; why rose and nightingale; sher vs nazm; date of Rose Day 2027; can I use these lines; Ghalib attribution; Roman Urdu; Nastaliq on WhatsApp; which page; is bulbul a nightingale.

## Phase 3 — sources (all fetched 2026-12-22)
- Pritchett, Nets of Awareness (UC Press 1994), full text at publishing.cdlib.org — read passages on the Anjuman-i-Punjab 1874 mushairahs ("the nightingale and the rose" complaint about Hali) and the Mir reading ("in the ghazal universe, the rose has ears (in the form of petals), but is deaf"). Different point from chocolate-day-shayari-urdu (which used it for Momin). Scholarly, open.
- Platts (1884) via DSAL: گل (p. 911, 5 headwords), گلاب (p. 912), بلبل (p. 164). Cap-exempt dictionary.
- Urdu Wikisource: Ishq Aurangabadi (author page: d. 1780), PD-old; Kishan Kumar Waqar ghazal dated 1878, PD-US. Couplets copied verbatim from wikitext.
- findpapers.mjs queries: "rose and nightingale gul bulbul Urdu Persian poetry"; "nightingale and rose motif Persian ghazal symbolism" → Crossref hits mostly paywalled chapters (OUP, Brill, De Gruyter); "A Persian Ghazal by Hafez and an Urdu Ghazal by Ghalib" (Luminos OA) download 404'd. Pritchett chosen.
- Rejected: rekhta / sufinama (competitor / in SERP); Ghalib via franpritchett (used by 2 earlier Urdu posts).
- Date check: Python datetime — 7 Feb 2027 is a Sunday, 47 days from 22 Dec 2026.

## Overlap check
Read H2s/tables of chocolate-day-shayari-urdu, teddy-day-shayari-urdu, propose-day-shayari-urdu, valentines-day-wishes-in-urdu. They organise by recipient/mood/role with Platts word tables; this post organises by poetic FORM (sher/qita/nazm) and the gul-o-bulbul motif, with a forms table. No shared PD verses (they used Ghalib 97/3-4, Momin, Bayan, Mir via franpritchett).

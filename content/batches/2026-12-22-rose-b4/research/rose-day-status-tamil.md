# Research — rose-day-status-tamil (row 16, writer D, 2026-12-22)

Keyword: rose day status tamil · anchor: rose day status tamil · language: ta

## Phase 1 — SERP
- `scripts/serp-ddg.mjs` → connect timeout to html.duckduckgo.com (not retried).
- One WebSearch "rose day status tamil India", 2026-12-22 (US index, not Google India). Top 10 (in order):
  1. dtnext.in Krishnagiri roses bloom (news) 2. magzter TNIE Ooty rose show 3. dtnext rose exports slide 4. magzter (dup)
  5. agritech.tnau.ac.in rose cultivation 6. magzter (dup) 7. kisandeals TN rose mandi prices 8. dtnext export slump
  9. kisandeals Katpadi price 10. zeenews Tamil Ooty rose show (HTTP 404).
- All 10 off-intent → weak 10/10. Fetched by node script: dtnext (540 words, 0 Tamil-script characters), possible11 (0), zeenews Tamil (404).
- Because no on-intent page ranked, table stakes taken from the status pages surfaced in sibling searches, read in full by script:
  | Page | Words | Structure | Answer position | Why it ranks | Where it lags |
  |---|---|---|---|---|---|
  | newsable.asianetnews.com 2024 "Romantic quotes, WhatsApp and Facebook status" | 574 | web-story slides, one quote per slide | none, straight into quotes | news-domain authority, "status" in title | English only, 2024 date, "Anonymous" and "Rumi" attributions unsourced, no lengths |
  | thequint.com Happy Rose Day 2024 wishes/status | 807 | H2 per format (wishes / WhatsApp status / quotes) | date in intro | authority, exact "WhatsApp status" H2 | English only, 2024, no Tamil, no counts |
  | thequint.com Rose Day 2023 shayari/status | 595 | images + status H2 | intro | authority | Hindi/English only, 2023 |
  | tring.co.in Marathi quotes (status H2) | 3,450 | ToC, quotes/wishes/status/shayari H2s | after preamble | long list | translated English quotes without attribution; Marathi not Tamil |
  | sakshipost Rose Day 2026 gallery | 650 | photo gallery | none | Telugu outlet authority | images only, 2026 date |
- Table stakes: a ready list of short status lines; the date; colour variants (red/yellow); something for friends.
- Gaps closed: Tamil script at all; Tanglish version for each line; lengths (visible vs code points) with a sourced reason; a for-family-viewers line; posting/rendering checks; honest note on status audience and expiry.

## Phase 2 — angle
This post wins by being the only page in the checked top 10 with Tamil-script Rose Day status lines, each with visible and code-point counts explained by Unicode's own Tamil example.

Fan-out: what to post; Tamil vs Tanglish; why counts differ; which line for friend/family; when is Rose Day 2027; how long status lasts; Tamil rendering problems; using the lines on a page.

## Phase 3 — sources (all fetched 2026-12-22)
1. UAX #29 rev. 49 (2026-09-01) — Tamil ni நி = U+0BA8 + U+0BBF as one extended grapheme cluster; extended clusters preferred for Tamil. (unicode.org, cap-exempt standard)
2. Unicode 18.0.0 core spec ch. 12 — Tamil two-part vowels ொ ≡ ெ + ா; single code point preferred in common use; split and reordered in rendering.
3. Chakravarthi et al. 2020, SLTU-CCURL (ACL Anthology, peer-reviewed workshop, OA PDF read) — 184,573 YouTube-comment sentences from 2019 trailers → 15,744 code-mixed; "Most comments were written in Roman script"; some in Tamil script with English.
- findpapers queries: "Tamil English code-mixed social media comments"; "WhatsApp status ephemeral self-presentation".
- Counts: Node.js Intl.Segmenter (grapheme) + code points over the 12 lines; mean 1.60 code points per visible character; decomposed vowels in line "சிவப்பு ரோஜா…" 49 → 51 code points, 30 visible unchanged.
- WhatsApp / Instagram help pages: HTTP 400 to fetcher → no limits printed; 24-hour status window attributed and flagged.

## Phase 0 — facts
No facts.md line answers a Tamil-length or status question; factsUsed empty (structural, per BRIEF).

## Overlap check
priorOverlap read (H2s, table, sources): rose-b3 rose-day-quotes-tamil (rose-part words, Bharathiyar), rose-day-wishes-boyfriend-tamil (pet names), rose-color-meaning-tamil (colour words). This post uses none of their sources, H2s or table design; no Bharathiyar quote. ngram.mjs run until 0–1 shared runs.

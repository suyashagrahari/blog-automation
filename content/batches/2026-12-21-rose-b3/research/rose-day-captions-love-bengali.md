# Research brief: rose-day-captions-love-bengali

Keyword / anchor: rose day captions for love bengali (PLAN row 107, writer A). Language: bn. Phenomenon: Bengali romantic expression on social media.

## Phase 0: first-party data
facts.md (2026-09-24 block) has no Rose Day, caption or language data. One line genuinely bears on how a caption is read: 48.3% of shared pages opened on a phone (27,725 of 57,456 views). factsUsed = 1; the "3 facts" gate fails honestly (structural).

## Phase 1: SERP (21 Dec 2026)
- `node scripts/serp-ddg.mjs "rose day captions for love bengali" --region in-en --n 10` → ConnectTimeoutError (html.duckduckgo.com). Not retried.
- One WebSearch, "rose day captions for love bengali India" (US index, not the Indian Google SERP).
- Inventory ranking_urls (older snapshot): rekhta.org top-sher (competitor), Pinterest pin (competitor), shayarii.com rose-day-shayari. Not fetched.

| # | URL | Read? | Structure / answer position | Why it ranks | What it misses |
|---|---|---|---|---|---|
| 1 | infinitylearn.com …/rose-day-messages/ | yes | Long English SMS messages after a lead form; no H2 per audience | Domain strength, long list | No Bengali, no captions, unsourced black-rose meaning |
| 2 | vedantu.com/blog/rose-day | yes | Date → "history" → colours → wishes; answer (date) early | Domain strength, freshness label "2026" | Prints 2026; claims Western origin and "officially recognized" with no source; no Bengali |
| 3 | tring.co.in/captions/rose-day-captions | yes | TOC + 8 caption groups, 150+ English lines | Volume, TOC jump links | No Bengali, no lengths, no sources |
| 4 | geeksforgeeks.org/?p=1123788 | fetched nav only | — (title "40+ Happy Rose Day Quotes 2024") | Domain strength | Stale year; judged from title |
| 5 | oneindia.com …/rose-day-wishes-c77.html | 403 | snippet: 50+ messages, 2025 | News authority | Stale year; no Bengali in snippet |
| 6 | viewsbangladesh.com …/rose-day-week-of-love-begins-today | yes | English news feature, 7 Feb 2026 | Only Bangladesh-relevant result | Unsourced Nur Jahan anecdote; no captions; no Bengali script |
| 7–10 | scoopwhoop tag, weddingwire.in listing, indiacsr, thequint | snippets | listings / wishes | — | No Bengali |

Weak count: 9 of 10 have no Bengali-script caption; 2 listing/tag pages; 5 print 2024–2026.

## Phase 2: gap analysis
- Table stakes: a numbered list of short romantic lines; the date; colour meanings.
- Gaps closed: Bengali script + Roman + gloss for every line; a dictionary check per content word; measured length per caption; the রোজ ডে / রোজ ("daily") homograph; three Bengali feeling-words with no English equivalent (আবদার, অভিমান, খুনসুটি); colour meanings labelled as custom.
- Fan-out: how to write Rose Day in Bengali; script vs Roman; why Bengali counts long; what আবদার/অভিমান mean; which colour; date; native-speaker check; page vs Instagram.
- Angle: wins by being the only Bengali Rose Day caption page built on the রোজ homograph and dictionary-checked feeling-words, with every caption measured in graphemes and code points against X's twitter-text weighting.

Prior-overlap distinctness: rose-day-quotes-in-bengali (Tagore + tumi/tui/apni), rose-day-wishes-for-girlfriend-in-bengali (pronoun table, WB vs BD), promise-day-captions-love-bengali (তুমি/তুই/ওগো, Samsad কথা, পানি/জল) — none uses the রোজ homograph, the feeling-word sort, or a length table. ngram.mjs: 0 shared 8-grams after rewrite.

## Phase 3: sources (all fetched 21 Dec 2026)
1. Samsad Bengali-English Dictionary via DSAL — রোজ p. 919 ("a day … daily, everyday"); also আবদার p. 118, অভিমান p. 67, শিশির p. 948, সুবাস p. 1019, কাঁটা p. 216, গোলাপ p. 324, লাল p. 928, হলুদ p. 1049, স্বর p. 1038. Not found as exact headwords: পাপড়ি, কুঁড়ি, গোলাপি, যুদ্ধবিরতি, বিকাল, মেসেজ → dropped from captions.
2. Samsad খুনসুটি p. 284 — "a bickering for pleasure; an amorous bickering for pleasure".
3. Samsad আবদার p. 118 and অভিমান p. 67 (linked separately in the table section).
DROPPED after the cross-batch check: docs.x.com counting guide, twitter-text v3 config and Unicode Blocks.txt — valentines-day-captions-in-bengali (2026-12-01-valentine-b2) already made the "Bengali code points weigh 1 on X" point from the same sources; the script-vs-Banglish section was also dropped (rose-b2 wishes-for-girlfriend-in-bengali has that H2). Replaced with a Samsad feeling-word table and a translate-or-not section.
Peer-reviewed search (none usable): findpapers "Bengali language social media romantic" (timed out); Europe PMC "Bengali AND (romantic OR love) AND (Facebook OR social media)" → Data in Brief (Elsevier) / Frontiers (both banned); Crossref "romanized Bengali social media code-mixed Banglish users script choice" → IEEE proceedings and De Gruyter J Intell Syst 10.1515/jisys-2017-0440 (HTTP 202/empty).
Instagram Help Centre hashtag page (help.instagram.com/351460621611097) rendered empty → no Instagram limit printed.

## Counts (rose-day-captions-count.mjs, Intl.Segmenter + twitter-text v3 weights)
Captions 1–12: graphemes/code points 26/41, 27/37, 34/52, 29/39, 33/47, 31/47, 26/40, 23/32, 34/50, 31/44, 33/50, 34/41 (X weight = code points for all). Roman: #1 42, #7 40, #3 54, #11 54. ক্ষ = 1 grapheme, 3 code points.

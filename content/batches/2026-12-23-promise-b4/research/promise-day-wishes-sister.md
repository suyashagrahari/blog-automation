# Research brief — promise-day-wishes-sister

Keyword: promise day wishes for sister · anchor: same · row 1 · writer A · 2026-12-23

## Phase 0 — first-party data
facts.md (measured 2026-09-24) has no Promise Day, Valentine-week or recipient-relationship data. No current line answers "what do I write to my sister"; none forced (brief §3). factsUsed = [] → structural fail recorded.

## Phase 1 — SERP (2026-12-23)
- `node scripts/serp-ddg.mjs "promise day wishes for sister" --region in-en --n 10` → ConnectTimeoutError to html.duckduckgo.com (run once, not retried).
- One WebSearch "promise day wishes for sister India" (US index — not an Indian SERP).

| # | URL | On-intent? | Read? |
|---|---|---|---|
| 1 | indiacsr.in/birthday-wishes-for-sister | No (birthday) | No |
| 2 | indiacsr.in/?p=147003 | No | No |
| 3 | thedailyguardian.com … sisters-day-2025 | No (Sister's Day) | No |
| 4 | business-standard.com … raksha-bandhan-2023 | No | No |
| 5 | sundayguardianlive.com/?p=169680 | Unclear | No |
| 6 | oneindia.com … raksha-bandhan-2025 | No | No |
| 7 | adobe.com/in/express … birthday/sister | No (listed competitor) | No |
| 8 | indiatvnews.com … happy-promise-day-2025 | Yes | Yes |
| 9 | tring.co.in … bhai-dooj-wishes-for-sister | No | No |
| 10 | indiatvnews.com … happy-promise-day-2026 (gf/wife) | Yes | Yes |
| + | indiatvnews.com … promise-day-2026-wishes-quotes | Yes | Yes |
| + | apnlive.com … happy-promise-day-2025 | Yes | 403 — snippet only |
| + | thequint.com … happy-promise-day-quotes-images-wishes | Yes | Yes |

Per page read:
| Page | Length / structure | Answer position | Tone & formats | Why it ranks | What it misses |
|---|---|---|---|---|---|
| indiatvnews Promise Day 2026 wishes & quotes | ~1,000 words; H2 lists: wishes, quotes, boyfriend, girlfriend, crush | List starts after 2 intro paras | 15-item bullet lists of 6–10-word lines; second person | Domain authority, Feb 2026 freshness, Google News | No family/sister section; no sources; generic "love" lines |
| indiatvnews Happy Promise Day 2026 (gf/wife) | ~1,200 words; Hindi (Roman only) + English lists | After intro | Long Hinglish lines from a man to a woman | Authority, Hindi long-tail | Roman only, no Devanagari; male-sender verbs only; nothing for siblings |
| indiatvnews Happy Promise Day 2025 | ~700 words; wishes + image gallery + statuses | After intro | 5 romantic one-liners | Annual republication | Stale year; no sister lines |
| thequint 2021 | ~250 words; 3 quotes | Immediately | Unsourced quotes | Old backlinks | 2021 title; no sister lines |
| apnlive 2025 (403) | snippet: wishes/messages/quotes | — | — | Authority | Judged from snippet only |

Weak count: 9 of 10 weak (6 off-intent, 1 unread, the rest romantic-only).

## Phase 2 — gaps
- Table stakes: a ready-to-copy list; Hindi lines; the date in one line.
- Gap: 0 of 4 Promise Day pages read had a sister line. No sender-gender note for Hindi verbs, no Devanagari, no sources, no advice on keepable promises, no split by sister situation (moved away, married/new mum, younger, didi).
- Fan-out: wishes for elder sister / younger sister / married sister / sister abroad; Hindi lines; can I wish a sister on a couples' day; what to promise a sister.
- Angle: wins by being the only post that writes Promise Day wishes for a sister, each built around one checkable promise and sorted by her situation, with a sibling study behind the sorting.

## Phase 3 — sources (all fetched 2026-12-23)
1. Jensen, Whiteman & Fingerman (2018) J Fam Psychol 32(3):385–395, PMC5922770 — full text (author manuscript). n = 273 young adults, 180 families, 340 sibling relationships, Philadelphia PMSA, 2008 and 2013 (mean ages 24.45 → 30.23). Conflict declined on average; closeness stable; those not coresiding at either wave declined in conflict and closeness; parents at T2: modest closeness decline, smaller conflict decrease; conflict declined more for siblings closer in age. Peer-reviewed, free to read. Not previously used in any batch (checked against all batch sources).
2. Jiang & Chen (2026) Nature Human Behaviour, PMID 43224078 — ABSTRACT ONLY (paywalled). 138 studies, 79,048 participants; r = 0.18; negativity > positivity in association with psychopathology. Not previously used.
3. Lamb, "Mackery End, in Hertfordshire" (London Magazine, July 1821), Gutenberg #10343 (E. V. Lucas ed.) — public domain; two lines quoted exactly; Lucas notes Bridget Elia = Mary Lamb. Not used in any earlier post.
4. McGregor (1993) via DSAL — झगड़ा p. 388; also checked सुलह 1031, वादा 913, दीदी 499, इतवार 104, पक्का 589, कपड़ा 165, पहनना 616, पूछना 640, चुनना 323, छोटा 349, साथ 1004. (फ़ैसला and चीज़ not found as headwords → lines rewritten to avoid them.) Dictionary — does not count as scholarship.

Searches tried for papers: Europe PMC OA "sibling relationship adult support contact closeness"; "sibling India relationship bond"; "TITLE:sister relationship support warmth"; "older sister caregiving role"; "sibling conflict rivalry forgiveness adults"; "sibling warmth/closeness/support"; Crossref via findpapers.mjs "sibling relationship quality emerging adulthood contact support". Most hits were disability/illness sibling studies (off-subject) or Frontiers (banned).

Overlap check: read H2s/tables/sources of 37 family-recipient Valentine-week posts (incl. hug/kiss/rose/chocolate/teddy/propose sister posts). None used Jensen 2018, Jiang & Chen 2026 or Lamb. Table design (situation → promise → study finding → check-by date) differs from every sister table seen. ngram.mjs: 0 shared 8-grams after rewrite.

## Notes
- Brief §0: WebSearch's summary claimed a 2026 roundup had a "family & friends" section; reading the page in full found none.

# Research brief: happy-hug-day-usa (row 46)

- **Keyword:** happy hug day in usa (anchor identical)
- **Phenomenon:** touch norms across cultures (applied: Indian-diaspora couples and families in the US)
- **Writer:** J · **Date:** 23 Dec 2026

## Phase 0
facts.md has no Hug Day, Valentine-week or US-sender data. One line genuinely bears on a remote hug: the /missyou-gf hug-tap count (1,434 taps; 138 of 214 pages, 64.5%). It is used once, labelled as a different page type, with the n = 214 / two-month / taps-not-people caveats. `npm run facts` not run. factsUsed = 1 → structural fail.

## Phase 1: SERP (23 Dec 2026)
`scripts/serp-ddg.mjs` → "no results parsed". One WebSearch: "happy hug day in usa India" (US index).

Top 10: wincalendar.com/in/Hugging-Day · newsable.asianetnews.com (National Hugging Day 2026 gallery) · 8 dayspedia.com locale copies of "National Hugging Day".

| Page | Structure / length | Answer position | Why it ranks | Where it lags |
|---|---|---|---|---|
| wincalendar | calendar widget + hashtag table | top: "Hug Day in India — 21 January" | exact "Hug Day" + country pages | conflates National Hugging Day with Hug Day; no 12 Feb; no text |
| asianet newsable (21 Jan 2026) | ~600-word gallery, 6 slides | lead: Jan 21, Zaborney 1986 | news domain, fresh | National Hugging Day only; one NIH-hosted stress study; no Valentine Week, no diaspora, no time zones |
| dayspedia (×8) | holiday card | n/a — HTTP 403 | many locale duplicates | judged from snippet only; nothing on 12 Feb |

Read in full: wincalendar, asianet. Dayspedia 403 (snippet only). Only 3 distinct sites exist in the top 10.

**Weak count:** 10/10 for this intent.

**Gaps closed by the post:** 12 Feb vs 21 Jan disambiguation; computed US-zone start / breakfast / evening / end times (zoneinfo); DST note (US DST starts 14 Mar 2027); working-Friday office etiquette with consent; original diaspora lines; research on Indian couples in the US; honest limits of a link.

**Fan-out → H2s:** is Hug Day a US day (vs National Hugging Day) · what time it starts/ends in US zones · when to send · lines for someone in India · hugging at a US office · H-1B/H-4 couples research · SubhSandesh pages · limits.

## Phase 2: angle
The only page for this query that answers the Indian 12 February Hug Day for people in the US, with computed per-zone times, office etiquette and the 2023 H-1B/H-4 couples study.

## Phase 3: sources (all fetched 23 Dec 2026)
1. **nationalhuggingday.com** (official site) — 21 January every year; founded 1986 by Kevin Zaborney; "it is advised to ask first before hugging and exchange consent". Used for disambiguation and the consent line. Not cited elsewhere in the corpus.
2. **Prasath, Bhat & Manyam 2023**, Int J Adv Counselling (Springer), PMC10173925 — full text read. N = 213 married Asian Indians, May 2020–Jul 2021; 147 H-1B, 66 H-4; 74.24% (49) of H-4 unemployed; moderate stress/depression, mild anxiety; well-being sole significant predictor of marital satisfaction; lit review cites Radhika 2016 on H-4 wives' loneliness. Limits: self-report, one spouse, social-media recruitment. Not in corpus.
3. **unicode.org Full Emoji List** (cap-exempt) — U+1FAC2 🫂 "people hugging", keywords comfort, embrace, farewell, friendship, goodbye, hello, hug, hugging, love, people, thanks.

Rejected: Suvilehto 2019 (PMC6501924) and SCAN 2025 (PMC12569768) — already used in Valentine-week posts for the same cross-cultural-touch point; EEOC harassment page — used for the same workplace point in valentine-week-at-office; migrationpolicy.org — 403; USCIS H-4 EAD page — 404; PLOS ONE at batch cap (jcheck).

Europe PMC queries tried for touch norms among Indian Americans: "Indian American / South Asian American acculturation romantic affection intimacy", "TITLE:touch AND culture", "touch countries cross-cultural", "hug greeting culture social". No on-subject OA paper beyond those rejected.

## Time computations (Python zoneinfo, IANA)
Hug Day 2027 = Friday; 21 Jan 2027 = Thursday; 51 days from 23 Dec 2026. IST midnight 12 Feb = Thu 1:30 pm ET / 12:30 CT / 11:30 MT & AZ / 10:30 PT / 8:30 Honolulu. 8 am IST Fri = Thu 9:30 pm ET … 6:30 pm PT. 9 pm IST Fri = Fri 10:30 am ET … 7:30 am PT. Day ends = Fri 1:30 pm ET … 10:30 am PT. US DST begins 14 Mar 2027.

## Checks
ngram 0 shared 8-grams; jcheck: PLOS ONE full (not used); verify-batch: only "factsUsed has 1, need >= 3" (structural).

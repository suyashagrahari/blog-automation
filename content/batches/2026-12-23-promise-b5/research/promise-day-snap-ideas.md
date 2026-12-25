# Research brief — promise-day-snap-ideas (row 46, writer J)

Keyword: promise day snap ideas · anchor: promise day snap ideas · phenomenon: ephemeral messaging · written 25 Dec 2026

## Phase 0 — first-party data
facts.md (generated 2026-09-24) has no Promise Day, Valentine-week or Snapchat data. No platform-wide line (phone share, password share, edit gap) answers a question about what to snap. factsUsed = 0 — structural fail, per BRIEF §3 ("never force facts").

## Phase 1 — SERP (25 Dec 2026)
- `node scripts/serp-ddg.mjs "promise day snap ideas" --region in-en --n 10` → ConnectTimeoutError (html.duckduckgo.com). Not retried.
- One WebSearch "promise day snap ideas India" (US index, not an Indian SERP). Firecrawl not used.

| # | URL | Type | Notes |
|---|---|---|---|
| 1 | india.com/festivals-events/promise-day-2021-5-gestures… | dead | redirects to india.com lifestyle index |
| 2 | cherishx.com/experiences/across-india/promise-day | listing | paid experiences |
| 3 | orissapost.com/?p=792821 | article | 5 romantic ways for a crush (Feb 2025) |
| 4 | blog.swiggy.com/?p=29191 | article/commercial | gift products (Instamart), 9 Feb 2026 |
| 5 | zeenews.india.com/…promise-day…2341084 | dead | HTTP 404 |
| 6 | indiatvnews.com 2025 wishes/images/status | article | stale |
| 7 | cherishx.com/experiences/pune/promise-day | listing | |
| 8 | cherishx.com/experiences/delhi-ncr/promise-day | listing | |
| 9 | giftstoindia24x7.com/a/promise-day--valentine-week | listing | |
| 10 | indiatvnews.com/topic/-valentine-week | index | |

Read in full (top-ranked readable editorial pages; #1 and #5 dead, listings skipped and counted weak):

| Page | Length / structure | Answer position | Data & dates | Why it ranks | Where it lags |
|---|---|---|---|---|---|
| orissapost (Feb 2025) | ~1,000 words incl. chrome; 5 numbered gestures | gestures start after intro | none | news domain, "crush" hook | no Snapchat, no sources, stale |
| swiggy blog (9 Feb 2026) | ~1,200 words; H2 date, 7 gift H3s, FAQ | date in 2nd H2 | none | brand authority, fresh | gift catalogue; 0 Snapchat/Instagram mentions |
| indiatvnews 2025 | ~930 words; wishes / images / status | lists immediately | none | news authority | WhatsApp/Facebook only; stale |
| indiatvnews 2026 (rank 11) | ~1,500 words; quotes, wishes, images, week list | lists immediately | none | freshness | no platform guidance |
| newsable 2022 (rank 12) | ~1,300 words; 5 promises gallery | immediate | none | news authority | generic, stale |

Weak count: 10 of 10 for this intent (none mentions Snapchat; 2 dead; 4 listings).

## Phase 2 — gaps
- Table stakes: the date (one line), concrete ideas, something for a partner and for a crush.
- Gap: nobody explains that snaps delete by default, how to keep the one snap that carries a promise (Save in Chat / Memories), who sees deletions, or offers original snap ideas at all.
- Fan-out: what to snap; how to save a snap; can they see if I delete; crush etiquette; streaks; what a promise should say; what to do after.
- Angle: only page sorting Promise Day snaps by how long they should last, using Snapchat's own save rules, plus a 4-week check-in.

## Phase 3 — sources (all fetched 25 Dec 2026)
1. Snapchat Support — save/delete chat messages (help.snapchat.com/…/7012392635156). Saved = grey, visible to all in chat; deletions visible; screenshots possible; saved messages may go after 180 days / 1 year of blocking. Unused before (grep 0).
2. Snapchat Support — save a Snap to Memories and Camera Roll (…/7012366807956). Three Save-button options; back up before logout/new device/uninstall. Unused before.
3. Brown, Bentley, Bakhshi, Shamma (2016), ICWSM 10(1):551–554, "Ephemeral Photowork" (ojs.aaai.org/…/14792). PDF read. 15 participants, 22–50, UK/Sweden/US, 5–10 days of screen+audio recordings; photo apps 8.4% of recorded use; photos as "quick social play and talk" not archive; 37-second example. Peer-reviewed proceedings, OA. Unused before. Does not measure Snapchat — said so in body.
- Rejected: Hofstetter et al. 2017 PNAS (hug-b1 hug-day-captions-instagram already used it for the same temporary-sharing point); Vanherle 2023 and the five Snapchat help pages used by rose-b5 rose-day-snap-ideas; Frontiers WeChat ephemerality paper (banned publisher).
- findpapers / Europe PMC queries tried: "ephemeral messaging Snapchat disappearing messages"; TITLE:"Snapchat"; "ephemeral" AND ("Snapchat" OR "disappearing messages"); "screenshot" AND ("Snapchat" OR "ephemeral"); Crossref ICWSM prefix 10.1609 "Snapchat ephemeral".

## Overlap checks
- priorOverlap promise-b1 ideas-husband / -girlfriend / -boyfriend: no Snapchat content; no shared H2s, tables or ideas. Two candidate ideas (two pairs of shoes; chapter read aloud) dropped after grep found them in promise-b2 captions-love and promise-b1 ideas-girlfriend.
- Twin rose-b5 rose-day-snap-ideas: different sources, structure (lifespan groups vs time of day), table columns and closing section.
- ngram.mjs: 0 shared 8-grams after rewrites.

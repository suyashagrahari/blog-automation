# Research — promise-day-video-status (row 1, writer A, 24 Dec 2026)

## Phase 0 — first-party data
facts.md (2026-09-24 vintage) has no Promise Day or video-status data. No platform-wide line answers "how do I make a video status" — factsUsed = 0 (structural fail, brief: never force facts).

## Phase 1 — SERP
- `scripts/serp-ddg.mjs` → "no results parsed". DuckDuckGo HTML via ctx_fetch → bot challenge.
- One WebSearch: "promise day video status India" (24 Dec 2026, US index). No keyword-inventory row to inherit.

| # | URL | On intent? | Words | Structure / answer position | Why it ranks | What it misses |
|---|---|---|---|---|---|---|
| 1 | tring.co.in/quotes/promise-day-quotes-in-hindi | No (Hindi shayari) | ~2,900 incl. chrome | H2 per recipient, image section | Hindi long-tail, site authority | No video, no how-to, no sources |
| 2 | apnlive.com proposal-video-viral | Off-intent | — | news | freshness | — |
| 3 | indiatvnews NCC Day 2025 status videos | Format analogue | ~580 | embedded clips + short lines, answer at top | 'WhatsApp video status' wording, authority | Other day; no length, rights or make-your-own |
| 4 | topindiannews Promise Day Today | Partly | ~840 | significance essay | freshness (2026) | No video, no sources |
| 5 | pro.imdb.com 'Promise' | Off-intent | — | — | — | — |
| 6 | digit.in Republic Day 2026 status video download | Format analogue | ~900 | embedded clips, steps to download/upload as status | 'status video download', freshness | No music-rights note, no making your own |
| 7 | tring.co.in/wishes/promise-day-shayari | No | — | shayari | — | — |
| 8–10 | scroll.in ×2 (off-intent), oneindia 2024 Promise Day wishes (~640 words, text only, dated 2024) | — | — | — | — | — |

Weak count: 10 of 10 (5 off-intent, 5 thin/format analogues). Table stakes: "how to set a clip as your status" steps, a few short lines. Gaps: making your own clip, length, music rights, who sees it, a dated 2027 calendar.

## Phase 2 — angle
Wins by being the only top-10 page that teaches making your own Promise Day video status: a 30-second beat sheet per promise type, 8 original lines, checked music rules (YouTube Audio Library help), a short-video study (Xie et al. 2025, n = 2,613) and a peer-reviewed WhatsApp-status privacy article (Aktaş 2023).
Fan-out: how long; what to film; what text; which music is safe; free tools; who sees it; when to post; status vs private message.

## Phase 3 — sources (all fetched 24 Dec 2026)
1. Xie, Lin & Bai (2025) Behav Sci 15(3):341 — https://europepmc.org/article/PMC/PMC11939820 — full text; IPSOS survey, 2,613 Chinese short-video users; intro: short-form videos typically 30–60 s. MDPI (CC BY). Unused elsewhere.
2. YouTube Help, Audio Library — https://support.google.com/youtube/answer/3376882?hl=en — copyright-safe, no Content ID claims, CC tracks need credit, no legal guidance off-platform.
3. Aktaş (2023) Eskiyeni 48:185–200 — https://dergipark.org.tr/tr/pub/eskiyeni/article/1225175 — DOAJ-listed, double-anonymous peer review, full Turkish PDF read; conceptual "relational screening" study; statuses shared for 24 h; disclosure escalates with frequent sharing. Used once before (rose-b1) for the phonebook-reach point — different point here.
Not usable / rejected: WhatsApp Help Center status-length page (HTTP 400 / script shell — 90 s listed in search snippet, printed as unverified); Instagram Help Story length (no official page surfaced; third-party pages disagree 15 vs 60 s); Menon 2022 Heliyon stories paper (Elsevier — banned); Lee/Gillath/Miller 2019 PLOS ONE (in 14 posts); Salisah et al. 2026 Jurnal Riset Komunikasi short-video sharing paper (N = 2; not in DOAJ); Johnson & Morley 2021 Cyberpsychology (not OA).
findpapers / Europe PMC queries tried: "WhatsApp status sharing motives", "ephemeral social media stories sharing", "short video sharing romantic relationship", "Instagram stories self-presentation couples", '"WhatsApp status" OPEN_ACCESS', '"Instagram stories" OPEN_ACCESS', 'TITLE:ephemeral social media', 'TITLE:"short video" sharing motives', relationship visibility / dyadic display, TikTok couple.

## Twins checked (structure, sources)
propose-day-video-status (propose-b4: 5-shot H3 list, YouTube Shorts help, whatsapp.com/status, e-journal.unair), chocolate-day-video-status (camera settings, melting paper), teddy-day-whatsapp-status-video (WhatsApp FAQ pages, Atlantis 4.65% study, timing/time-zone H2), rose-day-video-maker / rose-day-ai-video. This post shares none of their sources and uses a promise-type beat table and a privacy section built on a different point.

## Checks
capcheck: clean. jcheck: no journal at 3+. verify-batch: only factsUsed < 3 (structural). ngram: 0 shared 8-grams.


## Phase 8 remediation (24 Dec 2026)
- Aktaş 2023 (Eskiyeni, dergipark) dropped: rose-b1 rose-day-whatsapp-status already used it for the status-audience/privacy point. Replaced by Behler et al. 2026, Journal of Vision 26(6):12, PMC13326893 (eye-tracking, 22 recruited / 18 analysed adults, Newcastle, Australia; without audio viewers switch between captions and scene more often). Found via findpapers.mjs "subtitle presentation rate reading eye tracking".
- India Code copyright-section pages render by script (not usable); Google Photos help IDs guessed wrongly; not cited.
- Section order rebuilt (propose-day-video-status / chocolate-day-video-status mirroring); five on-screen lines replaced after grepping 2026-12 batches.

# Research brief — happy-hug-day-drawing (row 31, writer G)

Keyword: **happy hug day drawing easy** · anchor: same · language: en · category: valentines-day
Phenomenon: drawing and emotional expression · Date of work: 25 December 2026

## Phase 0 — first-party data
facts.md (current vintage, 2026-09-24) has no Hug Day, Valentine-week or drawing data. No platform line (phone share 48.3%, password 38.5%, edit gap 2.5 h) answers "how do I draw a hug". factsUsed = [] — accepted structural fail per BRIEF. First-hand substitute: our own step counts and first-try time estimates (labelled EST).

## Phase 1 — SERP
- `node scripts/serp-ddg.mjs "happy hug day drawing easy" --region in-en --n 10` → ConnectTimeout (html.duckduckgo.com). Not retried.
- One WebSearch "happy hug day drawing easy India" (US index), 25 Dec 2026.

| # | URL | On-intent? | Notes |
|---|---|---|---|
| 1 | easydrawingguides.com/how-to-draw-a-hug/ | Yes | 10 numbered steps, starts with a boy's face in profile, three "erase as necessary" steps for arms/hands, tag "intermediate" despite "really easy" title; printable colouring page upsell. Ranks: authority + exact title. Misses: Hug Day context, simpler kid option, overlap planning, faceless option, consent/classroom. |
| 2 | thehansindia.com Hug Day 2025 types of hugs | No drawing | Types of hugs and meanings, 2025 date. |
| 3 | easydrawingguides.com/?p=2606236 | Same tutorial | — |
| 4 | easydrawingguides.com web story | Same tutorial | slides of the same 10 steps |
| 5 | indiatvnews.com 2019 five ideas | No drawing | jadoo ki jhappi, trips; unsourced oxytocin claim |
| 6 | newsable.asianetnews.com 2025 7 ways | No drawing | surprise hug, cozy vibe, add a thought |
| 7 | india.com 2022 quotes/SMS | No drawing | — |
| 8 | designwizard.com National Hug Day template | Listing | — |
| 9 | giftstoindia24x7.com | Gift listing | — |
| 10 | tribuneindia.com National Hug Day archive | No drawing | — |

Read in full: #1, #2, #4, #5, #6. Weak count: 9 of 10 (only one site teaches a hug drawing, in three URLs).

## Phase 2 — gaps
Table stakes: step-by-step numbered instructions, materials (pencil, eraser, paper), colouring step.
Gaps closed: several poses graded by difficulty (kids to adults); a stated rule for overlapping arms; faceless couple option; arms-around-a-word card; public-domain reference art; evidence on colour and emotion; classroom consent (hug / high-five / wave).
Fan-out → H2s: easiest hug to draw; how to draw arms; for kids; couple without faces; what colours; what to copy; kids and classmates; sending to someone far away.

Angle: wins by being the only result that gives four hug drawings with counted steps and starting shapes, a planned-overlap rule replacing the top tutorial's repeated erasing, a public-domain 1662 etching to copy, and 2023 Journal of Vision colour data.

## Phase 3 — sources (all fetched and read 25 Dec 2026)
1. Damiano C et al. 2023, *Journal of Vision* 23(4):1, doi:10.1167/jov.23.4.1 — https://europepmc.org/article/PMC/PMC10080919 (ARVO, CC BY-NC-ND, full text). 46 OCAD art students + 45 U of Toronto non-artists; 1,092 abstract drawings of six emotions; 242 online raters. Colour > line for accuracy; non-artists' colour drawings more accurately read than artists'. Table 1 non-artists' joy: yellow 41.5%, pink 13.7%, black 0.0%. Peer-reviewed, OA, on-subject (drawing and emotional expression). Not previously used in any batch (grep for PMC10080919 / jov.23.4.1: 0 hits).
2. E. G. Lutz, *What to Draw and How to Draw It* (1913), Gutenberg #74518 — public domain (Lutz d. 1951). Quoted exactly: "Do not press hard on the pencil in making these construction lines, then they can be erased afterwards."; "Use pencil compasses for the circles, or mark them off with buttons or disks."; plate caption "Round Figures To draw these figures, first make circles…". Not previously used (grep 74518: 0 hits).
3. Met Collection API, object 375932 — Stefano della Bella, *Two Children Embrace*, ca. 1662, etching, 5.8 × 9 cm, isPublicDomain true. Image viewed. Not previously used.

Rejected: BMJ Paediatr Open 2026 (PMC13583843) — already used twice for the same anxiety point; Moffat 2026 (PMC13056352) and Long 2024 Nat Commun (PMC10853520) — already used for their main points; Frontiers papers (banned); Malatesta 2024 *Laterality* (T&F, banned).
Queries run (findpapers + Europe PMC REST): "drawing emotional expression adults mood", "drawing to express positive emotion", "children drawings of hugging affection", "drawing gift for another person audience effect", "drawing intervention emotion regulation", "family drawing distance between figures closeness", "children depict emotion in drawings", "doodling mood adults", TITLE-field queries on drawing + mood/emotion, art-making + mood, embrace/hug lateralization, children's drawing occlusion.

## Overlap checks
Same-format twins read (H2s, tables, sources): chocolate-day-drawing-easy, teddy-day-easy-drawing (bear/circles — avoided bears), rose-day-drawing-ideas, propose-day-drawing-easy, promise-day-drawing-for-kids, promise-day-doodle, hug-day-cartoon-images (ovals-overlap doodle and idea list — avoided). ngram.mjs: 0 shared 8-grams after rewrite.

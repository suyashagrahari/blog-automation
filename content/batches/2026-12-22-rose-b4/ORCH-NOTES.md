# Orchestrator notes — Rose / Chocolate / Teddy b4 + b5 (2026-12-22)

Request (owner, 2026-12-22): "now create rose day choclate day and teddy day create all remaning batch 4th and 5th so totaly you create 300 blogs make that and in each blog add there realted template link".

## Row selection
- 3 curation subagents, one per day, picked 100 rows each from the ac-<day>-* autocomplete harvests (+ PLAN ranks where
  not near-duplicate), checked against 164 rose / 152 chocolate / 151 teddy existing slugs (live 2026-12-20 + disk).
  rows.py in each <day>-b4 dir. build-plan.py (this dir) generates all six batches.
- Rose: b4 languages/regional/international/recipients; b5 how-to, formats, gifts, fun. 99 harvest + 1 PLAN.
- Chocolate: b4 kids/school/creative/DIY; b5 languages, relationships, questions. 16 PLAN rows (also in harvest).
- Teddy: b4 make/celebrate/format; b5 recipients and meaning. 3 PLAN rows.
- Borderline rows to watch in review: rose wishes-telugu/-malayalam (vs quotes pages), rose ai-image-prompts vs ai-video,
  happy-rose-day-in-advance vs next-day-wishes; chocolate school board/chart/poster trio, sad shayari vs emotional-quotes,
  handmade card vs gift-card; teddy images-girlfriend / captions-girlfriend (vs -love), who-invented-teddy-day (vs live
  teddy-day-meaning — keep to "no documented origin" + 1 line of bear history).
- Every row links all three tiers of its own day (verify.config mandatoryLinks).

## Writers (5 rows each, max 6 concurrent; resume a rate-limited one with SendMessage, never relaunch)
- Wave 1 launched 2026-12-22: rose-b4 A,B; chocolate-b4 A,B; teddy-b4 A,B. Queue order after: rose-b4 C.., chocolate-b4 C.., teddy-b4 C.. interleaved, then b5s.
- teddy-b4 B done (5): card/craft/scrapbook/canvas/bookmark. V&A + Behavioral Sciences FULL in teddy-b4. card-ideas uses 1 fact (phone share) — reviewer check not forced. bookmark research link weak (PMC7137728 n mismatch noted). serp-ddg parsed nothing; Met search v1 retired (use v1.1). rose-b4 C launched.
- chocolate-b4 A done (5): board/chart/poster/wall-magazine/border. PLOS ONE FULL, icco URL at 2. wall-magazine demand unproven (no competitor page). chocolate-b4 C launched.
- chocolate-b4 B done (5): fancy-dress/ramp/outfit/baby-photoshoot/room-decoration. outfit dropped a PLOS paper (now 3 URLs, 2 domains, an opinion section). CDC choking URL at 2. PMC13203665 banned for all (overused). teddy-b4 C launched.
- rose-b4 B done (5): poetry urdu, shayari odia/punjabi/gujarati/nepali. All 5 use the 48.3% phone line — reviewer check not forced. rose-day-shayari-nepali quotes Lekhnath (d.1966): publish on/after 1 Jan 2027 (owner follow-up). rose-b4 D launched.
- teddy-b4 A done (5): sewing/crochet/knitting patterns, jointed bear, repair. Reviewer: PMC11790931 used for SAME attention point in crochet + craft-ideas — reframe one; slug-keyword fail where 'free' dropped (PLAN-fixed, structural); bis.gov.in unreachable. chocolate-b4 D launched.
- rose-b4 A done (5): wishes urdu/odia/malayalam/telugu/punjabi-gf. Malayalam + Telugu sources thin (dictionary only). Fixed BRIEF §7 scratch path in all 6. teddy-b4 D launched.

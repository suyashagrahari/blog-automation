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

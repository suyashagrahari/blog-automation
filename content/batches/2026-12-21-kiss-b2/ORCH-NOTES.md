# ORCH-NOTES — 2026-12-21 kiss-b2 + rose-b3 + teddy-b3 (150 Valentine-week posts)

## Row selection (2026-12-21)
Source: valentine-week PLAN.json kiss-B1..B5, rose-B1..B5, teddy-B1..B5 (new-page rows only).
Checked against 2,974 live Strapi slugs (fetched 2026-12-20) + 2,282 on-disk blog files by content-token overlap,
then by hand. Rows whose sub-intent already has a live/on-disk post were dropped (e.g. kiss quotes by language/recipient
already live; rose quotes/status/colour-meaning general; teddy quotes, shayari, gift pages). Picked: Kiss 50 of ~70
uncovered (13 are types-of-kisses sub-intents — each owns one angle), Rose 50 of ~55, Teddy 50 of ~55.
Skipped on purpose: date / "kab hai" / "is today" rows (cannibalise live date posts), foreign-city gift-shopping rows
(teddy bear gift karachi / qatar / sri lanka / pakistan), sexual-slang kiss rows (rainbow kiss), K-pop "stayc edition".
Build: `build-plan.py` (writes PLAN.json, batch.json, BRIEF.md, scaffold copies for all three; day blocks in day-blocks.json).
Each batch dir has `existing-<day>-slugs.txt` (all earlier slugs for that day, disk or LIVE only).

## Writers / reviewers

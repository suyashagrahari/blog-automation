# ORCH-NOTES — US run 2026-12-26: 600 posts (birthday b1–b4, bouquet b1–b4, sorry b1–b4)

Branch: batch/2026-12-26-us-birthday-bouquet-sorry. Order: birthday → bouquet → sorry. ≤6 agents at once.
Keywords: content/keywords/2026-12-26-us-birthday-bouquet, content/keywords/2026-12-26-us-sorry.
Templates: 115 public routes on client origin/main app/(templates); 105 HTTP 200, 10 redirect (never link).
prompt.ts TEMPLATE_LINKS lacked 34 live templates (incl. /happy-birthday, /birthday-premium, /digital-bouquet, /sorry,
/sorry-premium) — added on this branch. verify-batch.mjs: per-batch CFG.maxLinks (default 4); these batches use 7.
Mandatory links: birthday = /birthday-gf /happy-birthday /birthday-premium /bouquet-gf /digital-bouquet;
bouquet = /bouquet-gf /digital-bouquet; sorry = /sorry /sorry-premium /apology-dashboard (condolence rows exempt).
Categories: milestone-birthdays / virtual-bouquets / say-sorry-beautifully.
caffeinate started by orchestrator (stop at the end).

## Log
- 2026-12-26: setup; spec agent + 3 row planners launched.

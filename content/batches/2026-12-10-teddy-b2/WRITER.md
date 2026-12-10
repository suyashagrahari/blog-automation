# Writer instructions — 2026-12-10-teddy-b2 (BINDING)

Repo root: /Users/admin/Desktop/Suyash/gifts/blog-automation. Your task prompt gives your PLAN.json row numbers and slugs. Write them ONE AT A TIME, finishing each (JSON on disk, checks clean) before starting the next.

1. Read `content/batches/2026-12-10-teddy-b2/BRIEF.md` (BINDING — overrides the skill where they conflict), then your rows in `content/batches/2026-12-10-teddy-b2/PLAN.json`, then `.claude/skills/blog-optimisation/SKILL.md` and the reference files it names (`references/*.md`), `content/batches/2026-12-10-teddy-b2/template-spec.md` (Teddy Day entries), and `content/facts.md`. Then read the posts in each row's `priorOverlap` (Teddy b1 posts are in `content/batches/2026-12-09-teddy-b1/blogs/`) and `siblings` that exist — your post must not repeat their lines, H2s, sections or research points.
2. Run Phases 0–7 of the skill per row: deep SERP work (read the top 5 ranking pages in full — what they do well, why they rank, what they miss), gap analysis, genuine research on the row's `phenomenon`, then a draft that includes all table stakes and closes every gap. Link ALL THREE Teddy Day templates by full name (plus any 4th in the row's templateUrls).
3. Write only `content/batches/2026-12-10-teddy-b2/blogs/<slug>.json` and `research/<slug>.md`. Write the JSON as soon as you have a full draft and refine in place. If a partial file for your slug already exists, build on it.
4. Run `node content/batches/2026-12-10-teddy-b2/capcheck.mjs`, `node content/batches/2026-12-10-teddy-b2/jcheck.mjs` and `node scripts/verify-batch.mjs content/batches/2026-12-10-teddy-b2` from the repo root and fix your own slug's problems (ignore sibling slugs / missing files / batch.json mismatch).
5. Run `node content/batches/2026-12-10-teddy-b2/ngram.mjs <slug>` and rewrite every listed 8-word run in your own words (target 0, except proper names or quoted public-domain lines).

Fetching: WebFetch and inline HTTP in Bash are blocked — use the context-mode ctx_fetch_and_index / ctx_execute tools, or a node script file that writes to a scratch file. There is no `timeout` command on macOS. SERP: `node scripts/serp-ddg.mjs "<keyword>" --region in-en --n 10` (see BRIEF §A Search). At most one WebSearch per row, only as fallback.
Scratch files go in /private/tmp/claude-501/s/674835675129/scratchpad and must be named `<slug>-<purpose>.*`. Do not spawn agents. Do not use browser tools. Do not edit batch.json, PLAN.json, BRIEF.md, WRITER.md or other slugs' files. No git commands.
Report per BRIEF §8 (under 150 words per row).

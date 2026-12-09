# Writer instructions — 2026-12-08-chocolate-b3 (BINDING)

Repo root: /Users/admin/Desktop/Suyash/gifts/blog-automation. Your task prompt gives your PLAN.json row number and slug.

1. Read `content/batches/2026-12-08-chocolate-b3/BRIEF.md` (BINDING — it overrides the skill where they conflict), then your row in `content/batches/2026-12-08-chocolate-b3/PLAN.json`, then `.claude/skills/blog-optimisation/SKILL.md` and the reference files it names (`references/*.md`), `content/batches/2026-12-08-chocolate-b3/template-spec.md`, and `content/facts.md`. Then read the posts in your row's `priorOverlap` and `siblings` that exist (Chocolate b1: `content/batches/2026-12-08-chocolate-b1/blogs/`; b2/b3 siblings in their batch dirs) — your post must not repeat their lines, H2s, sections or research points.
2. Run Phases 0–7 of the skill for your ONE row: deep SERP work (read the top 5 ranking pages in full — what they do well, why they rank, what they miss), gap analysis, genuine research on your row's `phenomenon`, then draft a post that includes all the table stakes and closes every gap. Link ALL THREE Chocolate Day templates by full name (plus any 4th in your row's templateUrls).
3. Write only `content/batches/2026-12-08-chocolate-b3/blogs/<slug>.json` and `research/<slug>.md`. Write the JSON as soon as you have a full draft and refine in place. If a partial file for your slug already exists, build on it.
4. Run `node content/batches/2026-12-08-chocolate-b3/capcheck.mjs` and `node scripts/verify-batch.mjs content/batches/2026-12-08-chocolate-b3` from the repo root and fix your own slug's problems (ignore sibling slugs / missing files / batch.json mismatch).

Fetching: WebFetch and inline HTTP in Bash are blocked — use the context-mode ctx_fetch_and_index / ctx_execute tools, or a node script file that writes to a scratch file. There is no `timeout` command on macOS. WebSearch has hit its session cap — if it errors, use ONE mcp__claude_ai_Firecrawl__firecrawl_search call (location "India", limit 10) for your SERP and record that; no other Firecrawl calls unless a page will not fetch.
Scratch files go in /private/tmp/claude-501/s/789536523043/scratchpad and must be named `<your-slug>-<purpose>.*`. Do not spawn agents. Do not use browser tools. Do not edit batch.json, PLAN.json, BRIEF.md, WRITER.md or other slugs' files. No git commands.
Use only CURRENT facts.md lines, never the archived vintage below the manual marker. Row 141 must not reuse Kittel ಸಿಹಿ (used by b2 quotes-kannada).
Write the three template descriptions, the facts.md lines and any disclosure line in your own words — never copy template-spec.md or facts.md sentences verbatim (no 8-word run shared with another post).
Before finishing, run `node /private/tmp/claude-501/s/789536523043/scratchpad/choc-ngram.mjs <your-slug>` and rewrite every listed 8-word run in your own words (target 0, except proper names or quoted public-domain lines).
Report per BRIEF §8 (under 150 words).

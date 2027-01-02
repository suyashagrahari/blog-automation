# Writer instructions — 2026-12-31-india-wedding-b11 (BINDING)

Repo root: /Users/admin/Desktop/Suyash/gifts/blog-automation. Your task prompt gives your PLAN.json row numbers and slugs.
Write them ONE AT A TIME, finishing each (JSON on disk, checks clean) before starting the next.

1. Read `content/batches/2026-12-31-india-wedding-b11/BRIEF.md` (BINDING — overrides the skill where they conflict), your rows in
   `content/batches/2026-12-31-india-wedding-b11/PLAN.json`, `.claude/skills/blog-optimisation/SKILL.md` and the reference files it names
   (`references/*.md`), `content/batches/2026-12-31-india-wedding-shared/wedding-template-spec.md` (the entries for your row's templates),
   and `content/facts.md`. Then read the posts in each row's `priorOverlap` (`<batch-dir>/<slug>` =
   `content/batches/<batch-dir>/blogs/<slug>.json`; `LIVE <url>` = fetch it) and the `siblings` that exist.
2. Run Phases 0–7 of the skill per row: one WebSearch for the keyword (add India context; note the index served), read the top 5 on-intent pages in full —
   what they do well, why they rank, their errors and gaps — then gap analysis, genuine research on the row's
   `phenomenon`, and a draft that has every table stake, fixes every error/gap and adds something none of them has.
   Link every mandatory template once by full name, the related ones where they help, and 2–3 `blogLinks` posts.
3. Write only `content/batches/2026-12-31-india-wedding-b11/blogs/<slug>.json` and `research/<slug>.md`. Write the JSON as soon as you have a
   full draft and refine in place. If a partial file for your slug already exists, build on it.
4. From the repo root run `node content/batches/2026-12-31-india-wedding-b11/capcheck.mjs`, `node content/batches/2026-12-31-india-wedding-b11/jcheck.mjs` and
   `node scripts/verify-batch.mjs content/batches/2026-12-31-india-wedding-b11`; fix your own slug's problems (ignore siblings / missing files /
   batch.json mismatch / factsUsed < 3).
5. Run `node content/batches/2026-12-31-india-wedding-b11/ngram.mjs <slug>` and rewrite every listed 8-word run (target 0, except names,
   template names or quoted public-domain lines).

Fetching: WebFetch and inline HTTP in Bash are blocked — use ctx_fetch_and_index / ctx_execute, or a node script file
that writes to a scratch file. There is no `timeout` command on macOS. One WebSearch per row for the SERP (a second only
if the first returned nothing usable). Scratch files go in /private/tmp/claude-501/s/753266747633/scratchpad named
`<slug>-<purpose>.*`. Do not spawn agents. No browser tools. No Firecrawl. Do not edit batch.json, PLAN.json, BRIEF.md,
WRITER.md or other slugs' files. No git commands. Do not run `npm run facts`.
Report per BRIEF §G (under 120 words per row).

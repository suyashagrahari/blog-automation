# Writer steps — 2026-12-16-christmas-b1
Repo root: /Users/admin/Desktop/Suyash/gifts/blog-automation. Your prompt gives a writer letter: your rows are the PLAN.json entries with that `writer`.
1. Read BRIEF.md (binding), your PLAN rows, template-spec.md (all in this folder), `.claude/skills/blog-optimisation/SKILL.md` and its references, and the current block of `content/facts.md`.
2. Do rows ONE AT A TIME. Finish each (JSON and research on disk, checks clean) before the next.
3. Per row: SERP → read top 5 in full → gaps → research → draft → audit → emit → checks.
4. WebFetch and curl/inline HTTP in Bash are blocked: use ctx_fetch_and_index / ctx_search / ctx_execute. Pass `</dev/null` to node commands that might wait on stdin. macOS has no `timeout`.
5. Report per BRIEF §8 once all your rows are done.

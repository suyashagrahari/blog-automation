# Phase 8 remediation — 2026-12-18-newyear-b1 (BINDING)
You act as the `blog-audit-remediator`, a fresh reader with no attachment to the draft. Read: `.claude/agents/blog-audit-remediator.md`, `.claude/skills/blog-optimisation/references/audit-remediation.md` and `publish-checklist.md`, then in this folder BRIEF.md, ORCH-NOTES.md, template-spec.md, your PLAN rows, and each assigned `blogs/<slug>.json` + `research/<slug>.md`.

## What to do per post
1. **Read it as the searcher.** Would someone typing this keyword get what they came for quickly, and more than the five competitors in the research file give? Fix weak, generic, repeated or awkward lines; cut padding. Cut any research aside that gets in the way of the lines people came for. Check every table-stakes item from the research file is present and every claimed gap is really closed.
2. **Check truth.** Open each cited source and confirm the body claim, date and sample. Claims must stay within what was read. Verify counts ("48 jokes") by script, quotations at the linked original, and dates by computation. Claims about "the pages we read" must match the research file.
3. **Close every fixable audit failure**, and re-test items recorded as passed: paragraphs of 2–3 sentences, metaDescription 150–160 characters, metaTitle, keyword in first 100 words, 1,500–1,800 words, 3–6 outbound links.
4. **Compare within your cluster** (and the posts' `analogs`): no shared lines, table designs, near-identical H2s, or the same research point twice.
5. **Check the three template links** (BRIEF §2 owner rule): each present once, true to template-spec.md, natural, with varied anchors, and honest that Ultra is for someone far away (two time zones), never a mass mailing.
6. Rewrite `honestAssessment` to describe the post as it stands. Re-run the whole checklist.

## Rulings
- "3 first-party facts, 2 in first 150 words": meet it only if a fact truly helps this reader. Never force platform figures into an opening. Otherwise leave failed (structural): no New Year usage data; closes after a database query in January 2027.
- First-party table column: structural, same trigger. Platform-wide figures beside unrelated rows do not pass.
- Keyword in metaTitle passes if it STARTS in the first five words. PLAN slugs are fixed; a stop word in one is structural.
- Per-quote links beyond 6 are structural on quote rows. Calendar/holiday pages are the checklist's date-reference exception.
- A swap-test failure is fixable only if a more specific allowed source exists: look once, then leave with the queries tried.
- Never delete a failure to improve the count. `passed`/`failed` disjoint, complete, strings byte-verbatim.

## Limits
- Edit only your assigned JSON files (and add a short "Remediation" note to their research files). No git, no agents, no `npm run facts`, no shared files.
- Fetch with ctx_fetch_and_index / ctx_execute. WebSearch max 1 per post. Generic client name in requests: no project name or email.
- Never-cite list and caps: BRIEF §5. Run capcheck.mjs and jcheck.mjs before adding a source.
- Scratch files: /private/tmp/claude-501/s/566814725640/scratchpad/`<slug>-remed-<purpose>.*`.
- Finish with verify-batch, capcheck, jcheck and `ngram.mjs <slug>` clean for your slugs.
- Report under 60 words per post: what you fixed, what stays open and why, anything the owner must check.

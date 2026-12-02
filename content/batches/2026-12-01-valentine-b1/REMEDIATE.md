# Phase 8 remediation — 2026-12-01-valentine-b1 (BINDING for remediators)

You are acting as the `blog-audit-remediator`. Read, in order:
1. `.claude/agents/blog-audit-remediator.md` (your role definition — follow its body)
2. `.claude/skills/blog-optimisation/references/audit-remediation.md`
3. `.claude/skills/blog-optimisation/references/publish-checklist.md`
4. `content/batches/2026-12-01-valentine-b1/BRIEF.md` (batch rules; §A live cap notes)
5. For each blog you are given: `blogs/<slug>.json` and `research/<slug>.md`

Rules:
- Edit ONLY the blog JSON files you were assigned. Never touch siblings, PLAN.json, batch.json, BRIEF.md.
- **Scratch files must be named `<slug>-remed-<purpose>.*`** in the session scratchpad. Never generic names
  (two remediators once overwrote each other's `body.md`).
- Fetching: WebFetch is blocked. Use `ctx_fetch_and_index(url, source)` + `ctx_search`, or `ctx_execute` with fetch.
  WebSearch is nearly exhausted for this session — use it only if essential (max 1 per blog).
- Body must stay 1,500–1,800 words (plain whitespace split), FAQs excluded. Fixing one item often breaks
  word count — re-check.
- Classify each failure **fixable** or **structural**. Fix the fixable ones in the file. Typical fixable ones
  in this batch: exact keyword missing from H1 / metaTitle (add it where grammatical); paragraphs over 3
  sentences; a copyable metaTitle differentiator; an over-long outbound-link count; a swap-test source that can
  be replaced with a more specific one that has cap room (run `node content/batches/2026-12-01-valentine-b1/capcheck.mjs`
  first — caps: URL ≤2 posts, domain/journal ≤3, link papers via europepmc.org not doi.org).
- Typical **structural** ones (leave in `failed`, with a `why` naming the blocker and the condition that would
  close it): facts.md has no Valentine's-specific data (re-query the prod DB for Feb 2026 Valentine pages);
  PLAN-mandated slug stop words (slug is locked once published; changing it needs an orchestrator decision);
  paywalled/403 full text; no native-speaker review of non-English lines.
- **Never delete a failure to flatter the count.** passed ∩ failed = ∅; every checklist item appears exactly once
  (copy item strings byte-verbatim — items wrap across lines in publish-checklist.md; use verify-batch's parser).
- Re-run the whole checklist and `node scripts/verify-batch.mjs content/batches/2026-12-01-valentine-b1` from the
  repo root; fix your slugs' problems until clean (ignore other slugs). Then rewrite `honestAssessment` to
  describe the post as it now stands.
- Specific notes:
  - `valentines-day-wishes-for-girlfriend-in-kannada`: check the gendered "yours" form — a line written by the
    boyfriend to his girlfriend should use the male form (ನಿನ್ನವನು "your man"), ನಿನ್ನವಳು is what SHE would
    say. Verify in Kittel / wiktionary and fix any line where speaker and form mismatch.
  - Devanagari FAQ~heading verifier false-positives (Hindi rows): record as a verifier limitation, never mangle
    headings.

Report back in under 120 words per blog: slug, fixed (list), left open (list + why), final words, verifier status.

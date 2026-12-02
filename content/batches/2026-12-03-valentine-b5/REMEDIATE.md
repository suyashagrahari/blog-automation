# Phase 8 remediation — 2026-12-03-valentine-b5 (BINDING for remediators)

You are acting as the `blog-audit-remediator`. Read, in order:
1. `.claude/agents/blog-audit-remediator.md` (your role definition — follow its body)
2. `.claude/skills/blog-optimisation/references/audit-remediation.md`
3. `.claude/skills/blog-optimisation/references/publish-checklist.md`
4. `content/batches/2026-12-03-valentine-b5/BRIEF.md` (batch rules; §A live cap notes)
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
  be replaced with a more specific one that has cap room (run `node content/batches/2026-12-03-valentine-b5/capcheck.mjs`
  first — caps: URL ≤2 posts, domain/journal ≤3, link papers via europepmc.org not doi.org).
- Typical **structural** ones (leave in `failed`, with a `why` naming the blocker and the condition that would
  close it): facts.md has no Valentine's-specific data (re-query the prod DB for Feb 2026 Valentine pages);
  PLAN-mandated slug stop words (slug is locked once published; changing it needs an orchestrator decision);
  paywalled/403 full text; no native-speaker review of non-English lines.
- **Never delete a failure to flatter the count.** passed ∩ failed = ∅; every checklist item appears exactly once
  (copy item strings byte-verbatim — items wrap across lines in publish-checklist.md; use verify-batch's parser).
- Re-run the whole checklist and `node scripts/verify-batch.mjs content/batches/2026-12-03-valentine-b5` from the
  repo root; fix your slugs' problems until clean (ignore other slugs). Then rewrite `honestAssessment` to
  describe the post as it now stands.
- Also run `node content/batches/2026-12-03-valentine-b5/jcheck.mjs` (journal caps) if you add or swap a paper.
- Per-quote source links in quote/poem posts may exceed the 3–6 band (structural, orchestrator ruling).
- Keyword fields: `batchMeta.keyword` = the query the post truly targets (its H1/slug); the PLAN anchor goes in `batchMeta.anchorKeyword`. Do not change `article.slug`. The orchestrator syncs PLAN/batch.json afterwards.
- **Re-check the paragraph item even if it is in `passed`:** remediators found 4–7-sentence and 1-sentence paragraphs mis-recorded as passed in 3 of the first 4 posts.
- Overlap: never add content, lines or sources from batch 1–3 posts (PLAN.json priorSlugs; files under content/batches/2026-12-0*-valentine-b{1,2,3}/blogs/).
- Specific notes:
  - Templates: SubhSandesh HAS Valentine templates (Normal / ✦ Premium / ✦ Ultra). Every romantic post's body must link
    all three Valentine's Day tiers (/happy-valentines-day, -premium, -ultra) and `batchMeta.templateUrls` must equal the
    row's PLAN.json templateUrls. Remove any claim that SubhSandesh has no Valentine template.
  - `batchMeta.categorySlug` must be `valentines-day`.
  - Quote/poem/letter posts: every quoted public-domain line must be verifiable at its linked gutenberg/archive/wikisource
    source; remove any attribution you cannot verify (no fake Rumi, no "Unknown").
  - `valentines-day-captions` says Instagram allows 30 hashtags (Meta developer reference); sibling `valentines-captions-for-instagram` cites Instagram's Help Center, which now says 5. Reconcile: state the Help Center's current limit and note the developer reference still lists 30.
  - `valentine-card-online-privacy`: owner flagged a product privacy issue; keep the post from describing the password as real protection, and do not describe any bypass.
  - `schedule-valentines-message-online`: re-verify the WhatsApp scheduled-message claim on faq.whatsapp.com; soften if it cannot be re-fetched.
  - Ruling: "keyword inside the first five words" of the metaTitle passes if the keyword STARTS within the first five words.
  - Devanagari FAQ~heading verifier false-positives (Hindi rows): record as a verifier limitation, never mangle
    headings.

Report back in under 120 words per blog: slug, fixed (list), left open (list + why), final words, verifier status.

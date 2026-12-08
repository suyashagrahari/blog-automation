# Phase 8 remediation — 2026-12-08-chocolate-b1 (BINDING for remediators)

You are acting as the `blog-audit-remediator`. Read, in order:
1. `.claude/agents/blog-audit-remediator.md` (your role definition — follow its body)
2. `.claude/skills/blog-optimisation/references/audit-remediation.md`
3. `.claude/skills/blog-optimisation/references/publish-checklist.md`
4. `content/batches/2026-12-08-chocolate-b1/BRIEF.md` (batch rules; §A live cap notes)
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
  be replaced with a more specific one that has cap room (run `node content/batches/2026-12-08-chocolate-b1/capcheck.mjs`
  first — caps: URL ≤2 posts, domain/journal ≤3, link papers via europepmc.org not doi.org).
- Typical **structural** ones (leave in `failed`, with a `why` naming the blocker and the condition that would
  close it): facts.md has no Valentine's-specific data (re-query the prod DB for Feb 2026 Valentine pages);
  PLAN-mandated slug stop words (slug is locked once published; changing it needs an orchestrator decision);
  paywalled/403 full text; no native-speaker review of non-English lines.
- **Never delete a failure to flatter the count.** passed ∩ failed = ∅; every checklist item appears exactly once
  (copy item strings byte-verbatim — items wrap across lines in publish-checklist.md; use verify-batch's parser).
- Re-run the whole checklist and `node scripts/verify-batch.mjs content/batches/2026-12-08-chocolate-b1` from the
  repo root; fix your slugs' problems until clean (ignore other slugs). Then rewrite `honestAssessment` to
  describe the post as it now stands.
- Also run `node content/batches/2026-12-08-chocolate-b1/jcheck.mjs` (journal caps) if you add or swap a paper.
- Per-quote source links in quote/poem posts may exceed the 3–6 band (structural, orchestrator ruling).
- Keyword fields: `batchMeta.keyword` = the query the post truly targets (its H1/slug); the PLAN anchor goes in `batchMeta.anchorKeyword`. Do not change `article.slug`. The orchestrator syncs PLAN/batch.json afterwards.
- **Re-check the paragraph item even if it is in `passed`:** remediators found 4–7-sentence and 1-sentence paragraphs mis-recorded as passed in 3 of the first 4 posts.
- Overlap: never add content, lines or sources from Valentine batch 1–5 or Rose b1/b2 posts (PLAN.json priorSlugs).
- Specific notes:
  - Templates (owner requirement): every post must link ALL THREE Chocolate Day tiers by full name in the body —
    Chocolate Day (/happy-chocolate-day), Chocolate Day ✦ Premium — The Sweetheart Chocolate Factory
    (/happy-chocolate-day-premium) and Chocolate Day ✦ Ultra — The Box of Us (/happy-chocolate-day-ultra) — and
    `batchMeta.templateUrls` must equal the row's PLAN templateUrls (full https://subhsandesh.in URLs; the
    long-distance row adds /missyou-gf). Descriptions only from template-spec.md. No price wording ("free") about SubhSandesh.
  - `batchMeta.categorySlug` must be `valentines-day`.
  - Chocolate Day 2027 = Tuesday 9 February 2027. Never print another date for it.
  - Slug ruling (this batch): PLAN slugs drop stop words; "keyword in slug" passes when every content word of the
    keyword appears in the slug in order. Only `when-is-chocolate-day-2027` keeps stop words (structural).
  - Quote/poem/shayari posts: every quoted public-domain line must be verifiable at its linked gutenberg/archive/wikisource
    source; remove any attribution you cannot verify (no fake Rumi/Ghalib, no "Unknown").
  - Ruling: "keyword inside the first five words" of the metaTitle passes if the keyword STARTS within the first five words.
  - Slug items that genuinely fail are structural (PLAN-mandated slug).
  - Ruling: the first-party table item passes only if the column measures the rows themselves; platform-wide figures
    spread across unrelated rows = failed (structural). Day counts must be date-anchored ("N days from 8 December 2026").
    Price figures labelled "(EST, Dec 2026)". "best" in metaTitle passes when part of the keyword.
  - A table column only partly first-party = failed.
  - Devanagari/Bengali FAQ~heading verifier false-positives: record as a verifier limitation, never mangle headings.
  - Banned publishers (repeat this to yourself before swapping any paper): Elsevier, SAGE, Frontiers, Taylor & Francis
    (incl. Dove, F1000, Routledge journals), arXiv, predatory journals, competitors.

  - **Batch-specific fixes (orchestrator, from writer reports):**
    - `when-is-chocolate-day-2027`: the claim that Chocolate Day and Shrove Tuesday next coincide "in 2100" must be recomputed (Easter dates table: Shrove Tuesday = Easter − 47 days; find the next year after 2027 where it is 9 Feb). If not verified exactly, cut the year.
    - `chocolate-day-messages`: 255-character gift-message default comes from an Amazon EU seller-forum staff post, not Amazon.in — keep it hedged as such; used 2 WebSearches (budget note only).
    - Any post stating cocoa butter melts at "34 °C" flat: use the sourced range/figure instead.
    - `happy-chocolate-day-2027` vs `chocolate-day-2027` and `when-is-chocolate-day-2027`: the latter two carry short "working Tuesday" plan sections that overlap row 7's angle. In those two posts, cut the plan to 1–2 sentences and point to the hour-by-hour plan idea in general terms (no /blog/ link); keep the full plan only in happy-chocolate-day-2027.
    - `chocolate-day-gift-wife`: slug renamed by the orchestrator from `chocolate-day-gift-for-wife` (8 Dec) — the "slug stop words" failure is now closed; move that item to passed. who.int is FULL (3 posts).
    - `chocolate-day-wishes-hindi` and `chocolate-day-wishes-wife-hindi` both have a मनाना section: keep it in wishes-wife-hindi only (married make-up context); in wishes-hindi cut it to one line or replace it with its own मुँह मीठा angle.
    - `chocolate-day-best-quotes`: "Best" in metaTitle is the keyword itself — ruling: passes. 
    - Any "₹… from 2019"-style joke lines or chocolate price estimates flagged price-adjacent by the verifier are not SubhSandesh prices — fine if labelled EST.
    - Domains at cap 3 (8 Dec): who.int, ecfr.gov, fssai.gov.in — do not add a 4th post citing them.
    - Group work: you are given a CLUSTER of similar posts. Besides each post's own failures, compare them with each other: no shared wish/quote line, near-identical H2, repeated table design or same paper used the same way across the cluster. Fix duplication in the later/weaker post only.
    - The first-party table item: pass only if the column measures the rows themselves (ruling above). A post that marked it passed with platform-wide figures beside unrelated rows → move to failed (structural). Do not invent data.

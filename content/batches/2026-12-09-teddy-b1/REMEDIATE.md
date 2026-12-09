# Phase 8 remediation — 2026-12-09-teddy-b1 (BINDING for remediators)

You are acting as the `blog-audit-remediator`. Read, in order:
1. `.claude/agents/blog-audit-remediator.md` (your role definition — follow its body)
2. `.claude/skills/blog-optimisation/references/audit-remediation.md`
3. `.claude/skills/blog-optimisation/references/publish-checklist.md`
4. `content/batches/2026-12-09-teddy-b1/BRIEF.md` (batch rules; §A live cap notes)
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
  be replaced with a more specific one that has cap room (run `node content/batches/2026-12-09-teddy-b1/capcheck.mjs`
  first — caps: URL ≤2 posts, domain/journal ≤3, link papers via europepmc.org not doi.org).
- Typical **structural** ones (leave in `failed`, with a `why` naming the blocker and the condition that would
  close it): facts.md has no Valentine's-specific data (re-query the prod DB for Feb 2026 Valentine pages);
  PLAN-mandated slug stop words (slug is locked once published; changing it needs an orchestrator decision);
  paywalled/403 full text; no native-speaker review of non-English lines.
- **Never delete a failure to flatter the count.** passed ∩ failed = ∅; every checklist item appears exactly once
  (copy item strings byte-verbatim — items wrap across lines in publish-checklist.md; use verify-batch's parser).
- Re-run the whole checklist and `node scripts/verify-batch.mjs content/batches/2026-12-09-teddy-b1` from the
  repo root; fix your slugs' problems until clean (ignore other slugs). Then rewrite `honestAssessment` to
  describe the post as it now stands.
- Also run `node content/batches/2026-12-09-teddy-b1/jcheck.mjs` (journal caps) if you add or swap a paper.
- Per-quote source links in quote/poem posts may exceed the 3–6 band (structural, orchestrator ruling).
- Keyword fields: `batchMeta.keyword` = the query the post truly targets (its H1/slug); the PLAN anchor goes in `batchMeta.anchorKeyword`. Do not change `article.slug`. The orchestrator syncs PLAN/batch.json afterwards.
- **Re-check the paragraph item even if it is in `passed`:** remediators found 4–7-sentence and 1-sentence paragraphs mis-recorded as passed in 3 of the first 4 posts.
- Overlap: never add content, lines or sources from Chocolate b1–b3, Valentine b1–5 or Rose b1/b2 posts (PLAN.json priorSlugs).
- Specific notes:
  - Templates (owner requirement): every post must link ALL THREE Teddy Day tiers by full name in the body —
    Teddy Day (/happy-teddy-day), Teddy Day ✦ Premium — The Teddy House
    (/happy-teddy-day-premium) and Teddy Day ✦ Ultra — Stuffed With You (/happy-teddy-day-ultra) — and
    `batchMeta.templateUrls` must equal the row's PLAN templateUrls (full https://subhsandesh.in URLs; the
    long-distance row adds /missyou-gf). Descriptions only from template-spec.md. No price wording ("free") about SubhSandesh.
  - `batchMeta.categorySlug` must be `valentines-day`.
  - Teddy Day 2027 = Wednesday 10 February 2027. Never print another date for it.
  - Slug ruling (this batch): PLAN slugs drop stop words; "keyword in slug" passes when every content word of the
    keyword appears in the slug in order. Only `when-is-teddy-day-2027` keeps a stop word (structural, PLAN-mandated).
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

  - **Batch-wide fixes (orchestrator, from Chocolate b1–b3 experience):**
    - Group work: you are given a CLUSTER of similar posts. Besides each post's own failures, compare them with each
      other AND with the nearest Chocolate posts (PLAN row priorOverlap): no shared wish/quote line, near-identical
      H2, repeated table design or same "downside/when not to use" section; the same research point made the same way
      in two posts → keep it in the post whose PLAN angle owns it, cut or reframe it in the other.
    - Cross-batch reuse: a source used in a Chocolate / Rose / Valentine post to make the SAME point → replace or
      reframe. If cutting it leaves fewer than 3 outbound links, add a cap-safe source of a different kind.
    - doi.org links hide the journal from jcheck — resolve them by hand when counting journal caps.
    - Price-adjacent ₹ flags are fine when they are teddy/gift estimates labelled "(EST, Dec 2026)".
    - Non-romantic rows (friends, family, kids) must say plainly the templates are built for couples.
    - Template-spec tier descriptions, facts.md lines and the Raksha Bandhan disclosure must be paraphrased per post.
    - Teddy history (Roosevelt 1902, Berryman, Michtom, Steiff) belongs in depth only to teddy-day-meaning; others ≤1 sentence.
    - "Teddy colour meanings" must be labelled unsourced folklore wherever they appear.
    - Overlap tool: `node /private/tmp/claude-501/s/789536523043/scratchpad/teddy-ngram.mjs <slug>` lists 8-word runs
      shared with any Teddy or Chocolate post (URLs and template names excluded). Target 0 per post; re-run at the end.
    - Live caps (9 Dec, after writers): FULL — journals PLOS ONE, Behavioral Sciences; domains en.wikipedia.org,
      bis.gov.in, myscp.onlinelibrary.wiley.com. Scientific Reports is OVER (4 posts: teddy-bear-messages,
      teddy-day-quotes-him, teddy-day-wishes-boyfriend, teddy-day-images) — the remediator for teddy-bear-messages
      replaces its Sci Rep 2013 paper (n = 18) with a cap-safe source; the others keep theirs.
    - teddy-bear-messages records the first-party table item as PASSED using "matching page-type count" per occasion —
      apply the ruling: it passes only if that column genuinely measures the rows from facts.md; otherwise move it to
      failed (structural).
    - teddy-bear-gift-girlfriend vs teddy-day-gift-girlfriend both discuss choosing a bear by feel/size/ISI: keep the
      detail in teddy-bear-gift-girlfriend (the buying guide) and cut it to one sentence in the gift plan.
    - Firecrawl credits are exhausted until 13 Dec and WebSearch is capped — do not search; work from the research brief.
